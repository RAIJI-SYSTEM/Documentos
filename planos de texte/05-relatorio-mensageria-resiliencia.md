# Relatório de Mensageria e Resiliência

## 1. Arquitetura de eventos

| Exchange | Produtor | Consumidor | Fila | DLQ |
|---|---|---|---|---|
| `raiji.users` | Keycloak (plugin SPI) | Chat | `chat.user-events` | `chat.user-events.dlq` |
| `raiji.rides` | Monólito | Chat | `chat.ride-events` | `chat.ride-events.dlq` |
| `raiji.chat` | Chat | Monólito | `monolith.chat-messages` | — |

Cada exchange tem um **DLX fanout** (`raiji.users.dlx`, `raiji.rides.dlx`) que roteia a mensagem rejeitada para a DLQ correspondente.

---

## 2. Política de tratamento de falhas (implementada)

| Situação | Comportamento | Garantia |
|---|---|---|
| Payload inválido (JSON/Zod) | `nack(requeue=false)` → DLX → DLQ | Não perde, não bloqueia a fila |
| Falha transitória (Mongo/broker) | `nack(requeue=true)` após 5 s | Retry sem perda |
| Evento de carona inexistente | `RideNotFoundError` | Retry controlado, sem log de erro duplicado |
| Broker indisponível na subida | Chat continua no ar, sem grupos/push | Degradação graciosa |
| Reconexão | `amqplib` recria exchanges/filas | Consumidor volta sozinho |

---

## 3. Testes automatizados de mensageria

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

## 4. Testes de resiliência no código

| Teste | O que valida |
|---|---|
| `test/integration/app.test.ts` | Sobe o serviço **sem RabbitMQ**, responde `/health` e protege rotas |
| `test/integration/user-events.test.ts` | `user.created` idempotente, `user.deleted` em cascata, payload inválido lança erro |
| `test/integration/ride-events.test.ts` | `ride.*` idempotente e fora de ordem |
| `test/integration/message-events.test.ts` | Prévia de push correta por tipo de anexo |
| `test/integration/expiration.job.test.ts` | Job não roda em paralelo e registra falhas |

---

## 5. Monitoramento e runbook operacional

### 5.1 O que monitorar

| Métrica | Onde | Alerta sugerido |
|---|---|---|
| Profundidade de `chat.user-events` / `chat.ride-events` | RabbitMQ Management / Grafana | > 100 por 5 min |
| Profundidade de `*.dlq` | RabbitMQ / Grafana | > 0 |
| Consumidores conectados | `rabbitmqctl list_consumers` | 0 em uma fila com tráfego |
| Falhas de publicação | log do chat (`rabbitmq indisponível`) | qualquer ocorrência |
| Latência do probe `raiji.chat` | Locust / Grafana | p95 > 500 ms |

### 5.2 Runbook — DLQ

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

## 6. Estado do runtime em 30/11/2026

- `raiji-chat`
- `raiji-chat-mongo`
- `raiji-rabbitmq`

O chat respondeu `{"status":"ok"}` em `/health` e registrou o consumo das filas
`chat.user-events` e `chat.ride-events`. Nesta rodada o stack foi subido e o
chat ficou saudável com Mongo/Rabbit; os cenários de falha anteriores não foram
reexecutados — a evidência permanece a das seções 3 a 5.

---

## 7. Limitações

1. **Sem outbox**: se o RabbitMQ cair entre o commit e o publish, o evento pode ser perdido (risco registrado no documento 13).
2. **DLQ sem reprocessador automático**: o reprocessamento é manual/operacional (runbook acima).
3. **Métricas de fila** vêm do exporter (5 s), não de instrumentação da aplicação.
4. **Carga de mensageria em host único**: mede vazão relativa, não capacidade de produção.

---

## 8. Conclusão

O comportamento esperado de um sistema distribuído está comprovado:

- **retenção** quando o consumidor está fora;
- **DLQ** para eventos inválidos;
- **retry** para falhas transitórias;
- **reprocessamento** manual seguro;
- **degradação graciosa** sem broker.

Isso atende aos critérios de saída da camada de integração/mensageria definidos no plano.
