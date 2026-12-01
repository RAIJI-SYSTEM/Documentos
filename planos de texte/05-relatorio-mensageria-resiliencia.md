# Relatório de Mensageria e Resiliência — Raiji

**Documento:** 05 · **Data:** 29/11/2026 · **Serviços:** Keycloak → RabbitMQ → Chat → Monólito

---

## 1. Arquitetura de eventos

```
Keycloak ──user.created/deleted──► raiji.users (topic) ──► chat.user-events ──► Chat
Monólito ──ride.synced────────────► raiji.rides (topic) ──► chat.ride-events ──► Chat
Chat     ──message.created────────► raiji.chat  (topic) ──► monolith.chat-messages ──► Monólito (push)
```

| Exchange | Produtor | Consumidor | Fila | DLQ |
|---|---|---|---|---|
| `raiji.users` | Keycloak (plugin SPI) | Chat | `chat.user-events` | `chat.user-events.dlq` |
| `raiji.rides` | Monólito | Chat | `chat.ride-events` | `chat.ride-events.dlq` |
| `raiji.chat` | Chat | Monólito | `monolith.chat-messages` | — |

Cada exchange tem um **DLX fanout** (`raiji.users.dlx`, `raiji.rides.dlx`) que roteia a mensagem rejeitada para a DLQ correspondente.

---

## 2. Política de tratamento de falhas (implementada)

Trecho de `MESSAGE-SERVICE/src/plugins/rabbitmq.ts`:

```ts
try {
  await consumer.handle(JSON.parse(msg.content.toString()), log);
  channel.ack(msg);
} catch (err) {
  if (err instanceof SyntaxError || err instanceof z.ZodError) {
    // payload inválido: não adianta repetir → DLQ
    log.warn({ err, routingKey: msg.fields.routingKey }, "evento inválido: enviado à DLQ");
    channel.nack(msg, false, false);
    return;
  }
  // falha temporária (Mongo fora, evento fora de ordem): reentrega em 5 s
  setTimeout(() => channel.nack(msg, false, true), RETRY_DELAY_MS);
}
```

| Situação | Comportamento | Garantia |
|---|---|---|
| Payload inválido (JSON/Zod) | `nack(requeue=false)` → DLX → DLQ | Não perde, não bloqueia a fila |
| Falha transitória (Mongo/broker) | `nack(requeue=true)` após 5 s | Retry sem perda |
| Evento de carona inexistente | `RideNotFoundError` | Retry controlado, sem log de erro duplicado |
| Broker indisponível na subida | Chat continua no ar, sem grupos/push | Degradação graciosa |
| Reconexão | `amqplib` recria exchanges/filas | Consumidor volta sozinho |

---

## 3. Evidência 1 — consumidor parado (retenção)

**Objetivo:** provar que uma mensagem publicada com o consumidor fora **não é perdida**.

```bash
docker stop raiji-chat
# publica user.created no exchange raiji.users
curl -u raiji:raiji123 -H 'Content-Type: application/json' \
  -X POST http://localhost:15672/api/exchanges/%2F/raiji.users/publish \
  -d '{"properties":{},"routing_key":"user.created",
       "payload":"{\"type\":\"user.created\",\"userId\":\"e2e-retido-<ts>\"}",
       "payload_encoding":"string"}'

docker exec raiji-rabbitmq rabbitmqctl list_queues name messages
```

**Saída real:**

```
com consumidor parado:
name              messages
chat.user-events  1
chat.user-events.dlq  0

após religar:
name              messages
chat.user-events  0
chat.user-events.dlq  0

usuário criado: 1
```

**Conclusão:** a fila reteve a mensagem; ao religar, o consumidor processou e criou o usuário. **Zero perda.**

---

## 4. Evidência 2 — payload inválido (DLQ)

**Objetivo:** provar o redirecionamento para a DLQ.

```bash
# evento sem o campo obrigatório userId
curl ... -d '{"properties":{},"routing_key":"user.created",
             "payload":"{\"type\":\"user.created\"}","payload_encoding":"string"}'
```

**Log do chat:**

```json
{"level":40,"err":{"type":"ZodError","message":"... path: [userId] ..."},
 "routingKey":"user.created","msg":"evento de usuários inválido: enviado à DLQ"}
```

**Estado das filas:**

```
chat.user-events       0
chat.user-events.dlq   1   ← mensagem retida para triagem
```

**Conteúdo recuperado da DLQ:**

```json
{"type":"user.created"}
```

---

## 5. Evidência 3 — reprocessamento

**Objetivo:** provar que a mensagem da DLQ pode ser corrigida e reprocessada sem perder o evento.

```bash
# 1) drena a mensagem inválida (triagem)
POST /api/queues/%2F/chat.user-events.dlq/get
     {"count":1,"ackmode":"ack_requeue_false","encoding":"auto"}
# retorno: {"type":"user.created"}

# 2) republica o evento corrigido
POST /api/exchanges/%2F/raiji.users/publish
     {"routing_key":"user.created",
      "payload":"{\"type\":\"user.created\",\"userId\":\"e2e-reprocess-<ts>\"}"}

# 3) verificação no Mongo
db.getSiblingDB('raiji').users.findOne({keycloakId:'e2e-reprocess-<ts>'})
```

**Saída real:**

```
usuário criado no chat:
{ _id: ObjectId(...), keycloakId: 'e2e-reprocess-1796002027', ... }

DLQ final: 0
```

**Conclusão:** o ciclo **falha → DLQ → correção → reprocessamento** funciona e é reproduzível.

---

## 6. Testes automatizados de mensageria

A suíte `load-tests/messaging_locustfile.py` publica eventos reais e mede vazão/latência:

| Classe | O que faz |
|---|---|
| `UserEventsPublisher` | `user.created` / `user.deleted` |
| `RideEventsPublisher` | `ride.*` (grupos de carona) |
| `ChatMessagePublisher` | `message.created` (push) |
| `ChatExchangeProbe` | ida e volta no `raiji.chat` |

**Resultado da execução de validação:** **202 amostras** (132 do chat + 70 do monólito), **0 falhas**.

| Suíte | Amostras | Falhas | O que mediu |
|---|---:|---:|---|
| Chat (`MESSAGE-SERVICE/load-tests`) | 132 | 0 | ingestão `user.*`/`ride.*` e probe do `raiji.chat` |
| Monólito (`AVXAE-CORE-MONOLITH/tests/load`) | 70 | 0 | publicação `ride.*`/`message.created` |
| **Total** | **202** | **0** | — |

```bash
cd MESSAGE-SERVICE/load-tests
./run-messaging.sh deps
./run-messaging.sh smoke     # 5 VUs, 20 s
./run-messaging.sh load      # 30 VUs, 120 s
```

> A suíte de carga mede **vazão e latência**; contrato, DLQ e retry são cobertos pelos testes Vitest (`user-events`, `ride-events`, `app`) e pelas evidências acima.

---

## 7. Testes de resiliência no código

| Teste | O que valida |
|---|---|
| `test/integration/app.test.ts` | Sobe o serviço **sem RabbitMQ**, responde `/health` e protege rotas |
| `test/integration/user-events.test.ts` | `user.created` idempotente, `user.deleted` em cascata, payload inválido lança erro |
| `test/integration/ride-events.test.ts` | `ride.*` idempotente e fora de ordem |
| `test/integration/message-events.test.ts` | Prévia de push correta por tipo de anexo |
| `test/integration/expiration.job.test.ts` | Job não roda em paralelo e registra falhas |

---

## 8. Monitoramento e runbook operacional

### 8.1 O que monitorar

| Métrica | Onde | Alerta sugerido |
|---|---|---|
| Profundidade de `chat.user-events` / `chat.ride-events` | RabbitMQ Management / Grafana | > 100 por 5 min |
| Profundidade de `*.dlq` | RabbitMQ / Grafana | > 0 |
| Consumidores conectados | `rabbitmqctl list_consumers` | 0 em uma fila com tráfego |
| Falhas de publicação | log do chat (`rabbitmq indisponível`) | qualquer ocorrência |
| Latência do probe `raiji.chat` | Locust / Grafana | p95 > 500 ms |

### 8.2 Runbook — DLQ

```bash
# 1) inspecionar sem remover
curl -u raiji:raiji123 -H 'Content-Type: application/json' \
  -X POST http://localhost:15672/api/queues/%2F/chat.user-events.dlq/get \
  -d '{"count":10,"ackmode":"ack_requeue_true","encoding":"auto"}'

# 2) drenar uma mensagem para triagem
curl -u raiji:raiji123 -H 'Content-Type: application/json' \
  -X POST http://localhost:15672/api/queues/%2F/chat.user-events.dlq/get \
  -d '{"count":1,"ackmode":"ack_requeue_false","encoding":"auto"}'

# 3) corrigir o payload e republicar no exchange de origem
curl -u raiji:raiji123 -H 'Content-Type: application/json' \
  -X POST http://localhost:15672/api/exchanges/%2F/raiji.users/publish \
  -d '{"properties":{},"routing_key":"user.created",
       "payload":"{\"type\":\"user.created\",\"userId\":\"<uuid>\"}",
       "payload_encoding":"string"}'

# 4) confirmar que a DLQ zerou e o dado foi criado
docker exec raiji-rabbitmq rabbitmqctl list_queues name messages
```

**Regra de ouro:** nunca drenar a DLQ em massa sem antes identificar a causa; mensagens inválidas repetidas indicam contrato divergente entre produtor e consumidor.

---

## 9. Estado do runtime em 30/11/2026

| Container | Status |
|---|---|
| `raiji-chat` | **Up (healthy)** |
| `raiji-chat-mongo` | **Up (healthy)** |
| `raiji-rabbitmq` | **Up (healthy)** |

O chat respondeu `{"status":"ok"}` em `/health` e registrou o consumo das filas
`chat.user-events` e `chat.ride-events`. Nesta rodada o stack foi subido e o
chat ficou saudável com Mongo/Rabbit; os cenários de falha anteriores não foram
reexecutados — a evidência permanece a das seções 3 a 5.

---

## 10. Limitações

1. **Sem outbox**: se o RabbitMQ cair entre o commit e o publish, o evento pode ser perdido (risco registrado no documento 13).
2. **DLQ sem reprocessador automático**: o reprocessamento é manual/operacional (runbook acima).
3. **Métricas de fila** vêm do exporter (5 s), não de instrumentação da aplicação.
4. **Carga de mensageria em host único**: mede vazão relativa, não capacidade de produção.

---

## 11. Conclusão

O comportamento esperado de um sistema distribuído está comprovado:

- **retenção** quando o consumidor está fora;
- **DLQ** para eventos inválidos;
- **retry** para falhas transitórias;
- **reprocessamento** manual seguro;
- **degradação graciosa** sem broker.

Isso atende aos critérios de saída da camada de integração/mensageria definidos no plano.
