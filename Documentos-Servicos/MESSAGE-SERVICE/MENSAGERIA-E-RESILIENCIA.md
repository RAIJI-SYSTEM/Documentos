# Mensageria e Resiliência — MESSAGE-SERVICE

**Data:** 30/11/2026
**Runtime verificado:** `raiji-chat` + `raiji-chat-mongo` + `raiji-rabbitmq`
**Evidências:** [`../_evidencias/docker-ps.txt`](../_evidencias/docker-ps.txt),
`testes/mensageria/dlq-e-retencao.md`, `planos de texte/05-relatorio-mensageria-resiliencia.md`

---

## 1. Arquitetura de eventos

| Exchange | Produtor | Consumidor | Fila | DLQ |
|---|---|---|---|---|
| `raiji.users` | Keycloak (plugin) | Chat | `chat.user-events` | `chat.user-events.dlq` |
| `raiji.rides` | Monólito | Chat | `chat.ride-events` | `chat.ride-events.dlq` |
| `raiji.chat` | Chat | Monólito | `monolith.chat-messages` | — |

O chat declara as DLXs (`<exchange>.dlx`) e usa:

- **payload inválido** (JSON/Zod) → `nack(requeue=false)` → DLQ;
- **falha transitória** (Mongo fora/evento fora de ordem) → reentrega após 5 s;
- **broker indisponível na subida** → a API continua no ar, sem grupos/push;
- **reconexão** → `amqplib` recria exchanges/filas.

---

## 2. Estado atual do runtime

| Container | Status |
|---|---|
| `raiji-chat` | **Up (healthy)** |
| `raiji-chat-mongo` | **Up (healthy)** |
| `raiji-rabbitmq` | **Up (healthy)** |

O chat respondeu `{"status":"ok"}` em `/health` e registrou o consumo das filas
`chat.user-events` e `chat.ride-events`.

---

## 3. Evidência de resiliência já registrada

| Cenário | Resultado |
|---|---|
| Consumidor parado | Mensagem retida em `chat.user-events`; após religar, processada |
| Payload inválido | `user.created` sem `userId` → `chat.user-events.dlq` |
| Reprocessamento | DLQ drenada, payload corrigido, usuário criado no Mongo, DLQ zerada |
| Serviço sem broker | `/health` 200 e rotas protegidas funcionando |

A evidência detalhada está em `testes/mensageria/dlq-e-retencao.md` e no
documento 05. Nesta rodada o stack foi subido e o chat ficou saudável com
Mongo/Rabbit; os cenários de falha não foram reexecutados.

---

## 4. Limitações

1. **Sem outbox** — se o RabbitMQ cair entre o commit e o publish, o evento
   pode ser perdido.
2. **DLQ sem reprocessador automático** — o reprocessamento é manual.
3. **Métricas de fila** vêm do exporter (5 s), não de instrumentação interna.

## 5. Conclusão

O comportamento esperado de um sistema distribuído está comprovado:
retenção, DLQ, retry, reprocessamento e degradação graciosa sem broker. O
ponto arquitetural em aberto é o **outbox**.
