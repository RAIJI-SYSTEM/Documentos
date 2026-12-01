# Qualidade e Cobertura — MESSAGE-SERVICE

**Data da execução:** 30/11/2026
**Ambiente:** Bun 1.4.2/1.4.5, Fastify 5, Vitest 5.1
**Evidências:** [`../_evidencias/chat-coverage.log`](../_evidencias/chat-coverage.log),
[`chat-tsc.log`](../_evidencias/chat-tsc.log)

---

## 1. Testes automatizados

Comando:

```bash
bun run coverage
```

| Métrica | Resultado |
|---|---:|
| Arquivos de teste | **13** |
| Testes executados | **134** |
| Aprovados | **134** |
| Falhas | **0** |
| Tempo | ~14 s |

Cobertura V8:

| Métrica | Resultado |
|---|---:|
| Linhas | **89,88%** (453/504) |
| Statements | **89,48%** (519/580) |
| Funções | **90,55%** (115/127) |
| Branches | **88,16%** (231/262) |

### Arquivos com melhor cobertura

| Arquivo | Linhas | Branches |
|---|---:|---:|
| `conversation.service.ts` | 100% | 98,1% |
| `expiration.job.ts` | 100% | 100% |
| `attachment-rules.ts` | 100% | 100% |
| `message-events.ts` | 100% | 100% |
| `ride-events.ts` | 100% | 100% |
| `user-events.ts` | 100% | 100% |
| `auth.ts` | 100% | 100% |

### Ponto de atenção

`plugins/rabbitmq.ts` tem **22,2%** de cobertura unitária. É esperado: o teste
`app.test.ts` sobe o serviço **sem broker** de propósito; o caminho real é
coberto pela evidência de mensageria e pelo E2E de chat.

---

## 2. Mutação

| Arquivo | Escore |
|---|---:|
| `attachment-rules.ts` | **100%** |
| `schemas.ts` | 80% |
| `storage.ts` | 66,67% |
| **Total** | **86,84%** |

O escore está acima da meta de 80% e é o melhor dos três serviços.

---

## 3. Regressão

| Métrica | Resultado |
|---|---:|
| Baseline | 134/134 |
| Quebra proposital (limite 10 → 20 MB + SVG) | **5 falhas / 134 = 3,73%** |
| Após reverter | 134/134 |

---

## 4. Typecheck

```bash
bunx tsc --noEmit
```

Resultado: **0 erros** (log em `_evidencias/chat-tsc.log`).

## 5. Conclusão

- **Ponto forte:** 134/134 testes, 89,9% de linhas, mutação 86,8% e regra de
  anexos com 100% de mutação.
- **Ponto de atenção:** `rabbitmq.ts` com baixa cobertura unitária e
  `app.ts` com 72,7% de linhas.
- **Ação:** adicionar testes de integração com broker real ou ampliar o teste
  de resiliência.
