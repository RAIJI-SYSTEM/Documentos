# Checklist da 2ª entrega — o que está pronto e o que falta

**Data:** 30/11/2026
**Base:** enunciado da 2ª entrega + documentos gerados em `Documentos-Servicos/`.

Legenda: ✅ atendido · ⚠️ atendido com ressalva · ❌ não atendido/comprovado.

---

## 1. Demonstração do sistema

| Exigência | Documento/evidência | Status |
|---|---|---|
| Sistema em funcionamento | `DEPLOY-TRES-SERVICOS.md`, `smoke-test.log`, `docker-ps.txt` | ✅ local |
| Apresentação em ambiente de produção | — | ❌ (execução local) |
| Fluxos completos de utilização | `FRONT-PWA/E2E-SISTEMA.md`, `e2e-results.json` | ✅ local |
| Métricas e resultados | `README.md`, docs 03–11, 19–20 | ✅ |
| Validação das tecnologias | `VISAO-E-REQUISITOS.md`, C4, `16-avaliacao-tecnica` | ✅ |
| Custos e riscos | `planos de texte/13-custos-e-riscos.md` | ✅ |

## 2. Qualidade

| Exigência | Documento/evidência | Status |
|---|---|---|
| Plano de Teste | `01-plano-de-teste.md` | ✅ |
| Relatório de incidentes | `09-relatorio-incidentes.md` | ✅ |
| Relatório de resumo de teste | `10-resumo-de-teste.md` | ✅ |
| Técnicas por nível | `18-tecnicas-de-teste-por-nivel.md` | ✅ |
| Teste de sistema (Playwright) | `FRONT-PWA/E2E-SISTEMA.md` + `e2e-results` | ✅ local |
| Teste de mutação | `07-relatorio-mutacao.md` | ✅ |
| Escore de mutação | `07-relatorio-mutacao.md` (79,44% / 86,84%) | ✅ |
| Alteração proposital + regressão | `08-relatorio-regressao.md` (5/134 = 3,73%) | ✅ |
| Quantos casos falharam / % | `08-relatorio-regressao.md` | ✅ |
| Cobertura | `03-relatorio-cobertura.md` + `_evidencias/*-coverage.log` | ✅ |
| Análise estática | `AVXAE.../ANALISE-ESTATICA.md`, `FRONT.../ANALISE-ESTATICA.md`, `MESSAGE.../ANALISE-ESTATICA.md` | ✅ (PMD/ESLint/tsc) |
| Pipeline CI/CD | `*/PIPELINE-CICD.md` + `gh-runs-*.json` | ⚠️ existe, remoto falhando |
| Integrar testes às Actions | `.github/workflows/ci.yml` | ✅ monólito versionado; front/chat commitados localmente (54d7140 / 5ab29b9) — ⚠️ branch não publicada |

## 3. DevOps e governança

| Exigência | Documento/evidência | Status |
|---|---|---|
| Pipeline em funcionamento | `PIPELINE-CICD.md`, `gh-runs-*.json` | ⚠️ local ok, remoto failure |
| Deploy final dos 3 serviços | `DEPLOY-TRES-SERVICOS.md` | ⚠️ local, sem AWS |
| Git Flow | `KANBAN-E-CODE-REVIEW.md`, doc 21 | ✅ |
| Commits por integrante | doc 14, doc 21 | ✅ |
| Kanban exportado | — | ❌ (board não versionado) |
| Code review | `KANBAN-E-CODE-REVIEW.md` | ⚠️ há PRs, sem reviews registradas |
| Documento de visão | `VISAO-E-REQUISITOS.md` | ✅ |
| Documento de requisitos | `VISAO-E-REQUISITOS.md` | ✅ |
| Plano de gerenciamento do projeto | `PLANO-DE-GERENCIAMENTO-DE-PROJETO.md` | ✅ |
| Diário de bordo / decisões | `DIARIO-DE-BORDO.md` | ✅ |

---

## 4. Resumo

**Atendido:** todos os documentos nominais de qualidade, custos/riscos,
visão/requisitos, análise estática, cobertura, mutação, regressão, E2E local,
smoke e deploy local dos três serviços.

**Pendente para fechar 100%:**

1. Executar/deployar em produção ou homologação AWS e anexar URL/print.
2. Rodar o E2E contra a URL de produção.
3. Deixar o pipeline remoto verde e versionar os workflows de front/chat.
4. Exportar o board Kanban e registrar revisões nos PRs.
5. Incluir front/chat no compose de deploy.
6. Corrigir os 14 ITs e o 1 unitário vermelho.
