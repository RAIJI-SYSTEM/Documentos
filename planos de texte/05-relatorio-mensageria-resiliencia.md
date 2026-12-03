# Relatório de Mensageria e Resiliência

## 1. Objetivo

Verificar o contrato de eventos entre Keycloak, monólito e chat, a retenção com
consumidor parado, o redirecionamento para a DLQ e o reprocessamento.

## 2. Arquitetura de eventos

O chat troca eventos com o Keycloak e o monólito em três exchanges:

| Exchange | Produtor | Consumidor | Fila | DLQ |
|---|---|---|---|---|
| `raiji.users` | Keycloak (plugin SPI) | Chat | `chat.user-events` | `chat.user-events.dlq` |
| `raiji.rides` | Monólito | Chat | `chat.ride-events` | `chat.ride-events.dlq` |
| `raiji.chat` | Chat | Monólito | `monolith.chat-messages` | — |

Os exchanges `raiji.users` e `raiji.rides` têm **DLX fanout** (`raiji.users.dlx`, `raiji.rides.dlx`) que roteia a mensagem rejeitada para a DLQ correspondente; o `raiji.chat` não tem DLQ.

---

## 3. Política de tratamento de falhas (implementada)

Cada situação de falha tem um comportamento definido:

| Situação | Comportamento | Garantia |
|---|---|---|
| Payload inválido (JSON/Zod) | `nack(requeue=false)` → DLX → DLQ | Não perde, não bloqueia a fila |
| Falha transitória (Mongo/broker) | `nack(requeue=true)` após 5 s | Retry sem perda |
| Evento de carona inexistente | `RideNotFoundError` | Retry controlado, sem log de erro duplicado |
| Broker indisponível na subida | Chat continua no ar, sem grupos/push | Degradação graciosa |
| Reconexão | `amqplib` recria exchanges/filas | Consumidor volta sozinho |

---

## 4. Resultados

### 4.1 Testes automatizados de mensageria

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

---

### 4.2 Testes de resiliência no código

| Teste | O que valida |
|---|---|
| `test/integration/app.test.ts` | Sobe o serviço **sem RabbitMQ**, responde `/health` e protege rotas |
| `test/integration/user-events.test.ts` | `user.created` idempotente, `user.deleted` em cascata, payload inválido lança erro |
| `test/integration/ride-events.test.ts` | `ride.*` idempotente e fora de ordem |
| `test/integration/message-events.test.ts` | Prévia de push correta por tipo de anexo |
| `test/integration/expiration.job.test.ts` | Job não roda em paralelo e registra falhas |

---

## 5. O que monitorar

| Métrica | Onde | Alerta sugerido |
|---|---|---|
| Profundidade de `chat.user-events` / `chat.ride-events` | RabbitMQ Management / Grafana | > 100 por 5 min |
| Profundidade de `*.dlq` | RabbitMQ / Grafana | > 0 |
| Consumidores conectados | `rabbitmqctl list_consumers` | 0 em uma fila com tráfego |
| Falhas de publicação | log do chat (`rabbitmq indisponível`) | qualquer ocorrência |
| Latência do probe `raiji.chat` | Locust / Grafana | p95 > 500 ms |

## 6. Conclusão

Retenção, DLQ, retry e reprocessamento estão implementados e documentados. O
ponto em aberto é o **outbox**, que evitaria a perda de evento entre o commit e
o publish.
