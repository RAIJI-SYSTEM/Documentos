# Pipeline CI/CD — MESSAGE-SERVICE

**Data:** 30/11/2026
**Workflow:** `.github/workflows/ci.yml`
**Evidências:** [`../_evidencias/gh-runs-MESSAGE-SERVICE.json`](../_evidencias/gh-runs-MESSAGE-SERVICE.json)

---

## 1. O que o workflow faz

| Job | Gatilho | Passos |
|---|---|---|
| `quality` | PR, push `main`/`develop`/`test/**`, manual | Bun 1.4.2 → `bun install --frozen-lockfile` → `bunx tsc --noEmit` → `bun run coverage` → upload de `coverage/` e `reports/` |
| `mutation` | manual | Bun 1.4.2 → `bunx stryker run` → upload de `reports/mutation/` |

Artefatos: `chat-coverage/`, `chat-test-results/` e `chat-mutation/`.

## 2. Validação local executada em 30/11/2026

| Etapa | Comando | Resultado |
|---|---|---|
| Typecheck | `bunx tsc --noEmit` | **0 erros** |
| Testes + cobertura | `bun run coverage` | **134/134**, 89,88% linhas |
| Mutação (evidência anterior) | `npx stryker run` | **86,84%** |
| Runtime | `docker compose --profile chat up -d` | **healthy** com Mongo/Rabbit |

Logs em `_evidencias/`.

## 3. Situação no GitHub Actions

Consulta `gh run list` em 30/11/2026:

| Workflow | Branch | Conclusão | Data |
|---|---|---|---|
| CI | `test/evidencias` | **failure** | 27/11/2026 |
| CI | `test/evidencias` | **failure** | 27/11/2026 |

**As duas últimas execuções remotas falharam.** A branch `test/entrega-final`
não foi enviada ao remoto nesta rodada.

## 4. Lacunas

1. **CI remoto vermelho** — o workflow existe, mas não está verde no GitHub.
2. **Branch local não publicada** — o workflow e o Stryker foram commitados
   localmente em `5ab29b9`, mas a branch `test/entrega-final` ainda não foi
   enviada ao GitHub.
3. **Mutação manual** — não roda em todo PR.
4. **Sem deploy** — o chat não faz parte do compose/pipeline de deploy da AWS.
5. **Sem ESLint** — apenas typecheck.

## 5. Ações recomendadas

- Publicar a branch `test/entrega-final` (o commit local já contém `.github/` e `stryker.conf.json`).
- Publicar a branch `test/entrega-final`.
- Incluir o chat no compose de deploy.
- Adicionar ESLint ao job `quality`.
- Rodar mutação em PR de release.
