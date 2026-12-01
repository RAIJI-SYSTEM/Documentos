# Pipeline CI/CD — FRONT-PWA

**Data:** 30/11/2026
**Workflow:** `.github/workflows/ci.yml`
**Evidências:** [`../_evidencias/gh-runs-FRONT-PWA.json`](../_evidencias/gh-runs-FRONT-PWA.json)

---

## 1. O que o workflow faz

| Job | Gatilho | Passos |
|---|---|---|
| `quality` | PR, push `main`/`develop`/`test/**` | Node 22 → `npm ci --legacy-peer-deps` → `npm run lint` → `npm run coverage` → `npm run build` |
| `e2e` | manual (`workflow_dispatch`) | Node 22 → instala Playwright/Chromium → `npx playwright test` com `E2E_BASE_URL` |
| `mutation` | manual | Node 22 → `npx stryker run` → upload do relatório |

Artefatos: `front-coverage/`, `front-e2e-report/` e `front-mutation/`.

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

