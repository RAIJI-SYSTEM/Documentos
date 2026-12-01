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

## 2. Validação local executada em 30/11/2026

| Etapa | Comando | Resultado |
|---|---|---|
| Lint | `npm run lint` | **0 erros**, 25 avisos |
| Testes + cobertura | `npm run coverage` | **238/238**, 98,50% linhas |
| Build | `npm run build` | **Sucesso**, 45 rotas |
| E2E | `npx playwright test` | **26/26**, 36,1 s |
| Mutação (evidência anterior) | `npx stryker run` | **79,44%** |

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
2. **Branch local não publicada** — o workflow, o E2E e o Stryker foram
   commitados localmente em `54d7140`, mas a branch `test/entrega-final` ainda
   não foi enviada ao GitHub.
3. **E2E e mutação são manuais**, não rodam em todo PR.
4. **Sem deploy** — o front não faz parte do compose/pipeline de deploy da AWS.
5. **Cobertura não inclui `src/app`/`src/features`** (decisão documentada).

## 5. Ações recomendadas

- Publicar a branch `test/entrega-final` (o commit local já contém `.github/`, `e2e/` e `stryker.conf.json`).
- Publicar a branch `test/entrega-final`.
- Rodar o E2E contra a URL de produção.
- Incluir front no compose de deploy.
- Zerar os 25 avisos de lint.
