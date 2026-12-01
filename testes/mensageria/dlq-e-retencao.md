# Evidência — DLQ, retenção e reprocessamento

**Execução:** 29/11/2026 · **Ambiente:** Docker Compose local (RabbitMQ 4)
**Serviço:** MESSAGE-SERVICE (chat) · **Exchange:** `raiji.users`

---

## 1. Estado inicial

```
$ docker exec raiji-rabbitmq rabbitmqctl list_queues name messages
name                  messages
chat.user-events      0
chat.user-events.dlq  0
chat.ride-events      0
chat.ride-events.dlq  0
monolith.chat-messages 0
```

---

## 2. Consumidor parado — retenção

```
$ docker stop raiji-chat
$ curl ... /api/exchanges/%2F/raiji.users/publish
  {"routing_key":"user.created",
   "payload":"{\"type\":\"user.created\",\"userId\":\"e2e-retido-<ts>\"}"}
{"routed":true}

$ docker exec raiji-rabbitmq rabbitmqctl list_queues name messages
name              messages
chat.user-events  1          ← retida
chat.user-events.dlq  0

$ docker start raiji-chat
$ docker exec raiji-rabbitmq rabbitmqctl list_queues name messages
name              messages
chat.user-events  0          ← consumida
chat.user-events.dlq  0

$ mongosh --eval "db.getSiblingDB('raiji').users.countDocuments({keycloakId:'e2e-retido-<ts>'})"
1                            ← processada sem perda
```

---

## 3. Payload inválido — DLQ

```
$ curl ... /api/exchanges/%2F/raiji.users/publish
  {"routing_key":"user.created","payload":"{\"type\":\"user.created\"}"}
{"routed":true}

# log do chat
{"level":40,"err":{"type":"ZodError","message":"... path: [userId] ..."},
 "routingKey":"user.created","msg":"evento de usuários inválido: enviado à DLQ"}

$ docker exec raiji-rabbitmq rabbitmqctl list_queues name messages
name                  messages
chat.user-events      0
chat.user-events.dlq  1      ← redirecionada

# conteúdo da DLQ
$ curl ... /api/queues/%2F/chat.user-events.dlq/get
  {"count":1,"ackmode":"ack_requeue_true","encoding":"auto"}
[{"payload":"{\"type\":\"user.created\"}"}]
```

---

## 4. Reprocessamento

```
# 1) drena a mensagem inválida
$ curl ... /api/queues/%2F/chat.user-events.dlq/get
  {"count":1,"ackmode":"ack_requeue_false","encoding":"auto"}
payload: {"type":"user.created"}

# 2) republica corrigida
$ curl ... /api/exchanges/%2F/raiji.users/publish
  {"routing_key":"user.created",
   "payload":"{\"type\":\"user.created\",\"userId\":\"e2e-reprocess-<ts>\"}"}
{"routed":true}

# 3) verificação
$ mongosh --eval "db.getSiblingDB('raiji').users.findOne({keycloakId:'e2e-reprocess-<ts>'})"
{ _id: ObjectId(...), keycloakId: 'e2e-reprocess-<ts>', ... }

$ docker exec raiji-rabbitmq rabbitmqctl list_queues name messages
chat.user-events.dlq  0      ← DLQ zerada
```

---

## 5. Conclusão

| Cenário | Resultado |
|---|---|
| Consumidor fora | Mensagem retida na fila (1) e processada ao religar (0) |
| Payload inválido | Redirecionado para `chat.user-events.dlq` (1) |
| Reprocessamento | Mensagem drenada, corrigida e republicada; usuário criado; DLQ zerada |

**Nenhuma mensagem foi perdida.**
