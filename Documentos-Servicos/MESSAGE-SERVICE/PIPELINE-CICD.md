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

## 2. Validação local

Os comandos e resultados da validação local de 30/11 estão no documento 12 (§8.1).

## 3. Situação no GitHub Actions

Consulta `gh run list` em 30/11/2026:

| Workflow | Branch | Conclusão | Data |
|---|---|---|---|
| CI | `test/evidencias` | **failure** | 27/11/2026 |
| CI | `test/evidencias` | **failure** | 27/11/2026 |

**As duas últimas execuções remotas falharam.** A branch `test/entrega-final`
não foi enviada ao remoto nesta rodada.

## 4. Lacunas e ações

As lacunas e as ações dos pipelines estão consolidadas no documento **Entrega, Governança e Rastreabilidade — Raiji** (§8).

