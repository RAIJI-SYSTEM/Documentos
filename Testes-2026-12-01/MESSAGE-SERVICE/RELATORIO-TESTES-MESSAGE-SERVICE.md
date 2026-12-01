# Relatório de Testes — MESSAGE-SERVICE

**Data:** 01/12/2026
**Serviço:** `MESSAGE-SERVICE` (Bun + Fastify 5 + MongoDB)
**Logs:** [`logs/`](logs/)

---

## 1. Ambiente

- Bun 1.4.5
- Fastify 5.12
- Vitest 5.1 + `@vitest/coverage-v8`
- MongoDB 8 em memória nos testes (`mongodb-memory-server`)
- StrykerJS 10.1.1
- Runtime Docker com `raiji-chat`, `raiji-chat-mongo` e `raiji-rabbitmq` **healthy**

---

## 2. Testes unitários e de integração (Vitest)

**Comando:**

```bash
bun run coverage
```

| Métrica | Resultado |
|---|---:|
| Arquivos de teste | **13** |
| Testes executados | **134** |
| Aprovados | **134** |
| Falhas | **0** |
| Duração | **14,02 s** |

### Cobertura

| Métrica | Resultado |
|---|---:|
| Linhas | **89,88%** (453/504) |
| Statements | **89,48%** (519/580) |
| Funções | **90,55%** (115/127) |
| Branches | **88,16%** (231/262) |

### Cobertura por área

| Arquivo/área | Linhas | Branches |
|---|---:|---:|
| `conversation.service.ts` | 100% | 98,1% |
| `expiration.job.ts` | 100% | 100% |
| `attachment-rules.ts` | 100% | 100% |
| `message-events.ts` | 100% | 100% |
| `ride-events.ts` | 100% | 100% |
| `user-events.ts` | 100% | 100% |
| `auth.ts` | 100% | 100% |
| `app.ts` | 72,7% | 20% |
| `rabbitmq.ts` | **22,2%** | 33,3% |

`rabbitmq.ts` tem baixa cobertura unitária porque o teste de `app` sobe o
serviço **sem broker** de propósito; o caminho real é coberto pela evidência de
mensageria e pelo E2E de chat.

**Evidência:** [`logs/vitest-coverage.log`](logs/vitest-coverage.log),
[`logs/coverage-summary.json`](logs/coverage-summary.json)

---

## 3. Teste de mutação (StrykerJS)

**Comando:**

```bash
npx stryker run
```

| Métrica | Resultado |
|---|---:|
| Escore total | **86,84%** |
| Mutantes mortos | 66 |
| Mutantes sobreviventes | 10 |
| Sem cobertura | 0 |
| Duração | 1 min 58 s |

### Por arquivo

| Arquivo | Escore | Mortos | Sobreviventes |
|---|---:|---:|---:|
| `attachment-rules.ts` | **100%** | 42 | 0 |
| `schemas.ts` | 80,00% | 8 | 2 |
| `storage.ts` | 66,67% | 16 | 8 |
| **Total** | **86,84%** | **66** | **10** |

**Evidência:** [`logs/stryker-mutation.log`](logs/stryker-mutation.log),
[`logs/mutation.json`](logs/mutation.json)

---

## 4. Typecheck

```bash
bunx tsc --noEmit
```

Resultado: **0 erros**.
**Evidência:** [`logs/tsc.log`](logs/tsc.log)

---

## 5. Smoke de mensageria AMQP (complementar)

Foi executado `./run-messaging.sh smoke` com 5 usuários por 20 s, contra o
RabbitMQ no IP do container.

| Métrica | Resultado |
|---|---:|
| Ações AMQP | **638** |
| Falhas | **2** |
| `publish ride.synced` | 134 (1 falha) |
| `publish user.deleted` | 130 (1 falha) |
| `publish user.created` | 131 (0) |
| `publish ride.created` | 42 (0) |
| `publish ride.participant_joined` | 38 (0) |
| Probe `raiji.chat` | 59 (0) |

As 2 falhas ocorreram no encerramento forçado do processo
(`GreenletExit`), não durante a execução normal. Por isso o smoke é
**inconclusivo** e não foi contabilizado como suíte aprovada.

**Evidência:** [`logs/messaging-smoke.log`](logs/messaging-smoke.log),
[`logs/messaging-smoke-stats.csv`](logs/messaging-smoke-stats.csv)

---

## 6. Conclusão

- **134/134** testes do chat aprovados, com **89,88%** de cobertura de linhas.
- Mutação **86,84%**, acima da meta de 80%; `attachment-rules.ts` com **100%**.
- Typecheck limpo.
- **Ponto de atenção:** `rabbitmq.ts` com 22,2% de cobertura unitária e smoke de
  mensageria inconclusivo.
