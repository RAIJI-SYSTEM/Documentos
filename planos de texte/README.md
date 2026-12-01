# Qualidade de Software — Projeto Integrador Raiji

**Sistema:** Raiji — plataforma de caronas e entregas (PWA + monólito + chat)
**Repositórios:** `AVXAE-CORE-MONOLITH`, `MESSAGE-SERVICE`, `FRONT-PWA`
**Branch de entrega:** `test/entrega-final` (integra os testes, a carga, a observabilidade e o E2E)
**Data de referência:** 29/11/2026

Este diretório reúne os artefatos de qualidade das **duas entregas** do Projeto Integrador (planejamento, execução, métricas e governança). Cada documento aponta para a evidência correspondente em [`evidencias/`](../evidencias/).

---

## Índice dos documentos

| # | Documento | O que entrega |
|---|---|---|
| 1 | [Plano de Teste](01-plano-de-teste.md) | Escopo, pirâmide, ferramentas, critérios de entrada/saída, ambientes, cronograma, riscos e matriz de rastreabilidade |
| 2 | [Casos de Teste](02-casos-de-teste.md) | Casos derivados das histórias, com IDs, pré-condições, passos e resultados esperados |
| 3 | [Relatório de Cobertura](03-relatorio-cobertura.md) | Vitest/JaCoCo por serviço, percentuais e lacunas |
| 4 | [Relatório E2E](04-relatorio-e2e.md) | Suíte Playwright, 26 execuções (desktop + mobile), fluxos cobertos |
| 5 | [Relatório de Mensageria e Resiliência](05-relatorio-mensageria-resiliencia.md) | DLQ, consumidor parado, retenção e reprocessamento (evidência real) |
| 6 | [Relatório de Carga e Escalabilidade](06-relatorio-carga-escalabilidade.md) | Locust 1×N, latência, gargalo explicado com métricas |
| 7 | [Relatório de Mutação](07-relatorio-mutacao.md) | StrykerJS no chat e no front, escore e mutantes sobreviventes |
| 8 | [Relatório de Regressão](08-relatorio-regressao.md) | Quebra proposital, 5/134 falhas (3,73%) e reversão |
| 9 | [Relatório de Incidentes](09-relatorio-incidentes.md) | Defeitos e riscos encontrados, severidade, status e correção |
| 10 | [Resumo de Teste](10-resumo-de-teste.md) | Consolidação dos resultados e decisão de saída |
| 11 | [Resumo Executivo de Qualidade](11-resumo-executivo.md) | Síntese para a banca |
| 12 | [CI/CD](12-cicd.md) | Pipeline do monólito, chat e front; deploy, guardian e rollback |
| 13 | [Custos e Riscos](13-custos-e-riscos.md) | Estimativa AWS e análise de riscos do projeto |
| 14 | [Matriz RACI por Etapa](../Documentos-Servicos/ENTREGA-GOVERNANCA-E-RASTREABILIDADE.md) | Responsabilidades por etapa, inferidas dos serviços e dos commits (consolidada) |
| 15 | [Resultados Parciais, Lições e Demonstração](15-resultados-parciais-licoes-demo.md) | Evolução, lições aprendidas, roteiro de demo e perguntas da banca |
| 16 | [Avaliação Técnica do Projeto](16-avaliacao-tecnica-do-projeto.md) | Diagnóstico do projeto por dimensão, notas e backlog priorizado |
| 17 | [Visão, Requisitos e Arquitetura](17-visao-requisitos-arquitetura.md) | Síntese de visão, RF/RN, atores, casos de uso e rastreabilidade |
| 18 | [Técnicas de Teste por Nível](18-tecnicas-de-teste-por-nivel.md) | Técnicas, critérios de dados e exemplos por nível |
| 19 | [Comparativo 1×N](19-comparativo-1xN.md) | Relatório dedicado de escalabilidade 1×N |
| 20 | [Análise de Gargalos (Grafana)](20-analise-gargalos-grafana.md) | CPU, memória, latência e explicação do gargalo |
| 21 | [Governança, Git Flow e Kanban](../Documentos-Servicos/ENTREGA-GOVERNANCA-E-RASTREABILIDADE.md) | Branches, commits por integrante, PRs/code review e Kanban (consolidada) |

> As evidências brutas (logs, HTML, JSON, XML) estão indexadas em [`evidencias/README.md`](../evidencias/README.md).

---

## Cobertura dos itens exigidos no enunciado

| Item do trabalho | Onde está |
|---|---|
| Visão, requisitos, arquitetura e diagramas | Doc 17 · Doc 01 §2 · `projetos/` (C4) · `projetos/07-casos-de-uso/` |
| Plano de Teste | Doc 01 |
| Ferramentas e tipos de teste | Doc 01 §4.3 e §5 |
| Casos de teste iniciais | Doc 02 |
| Evidências de execução e cobertura | Docs 03 e 04 · `evidencias/` |
| Seleção de dados e critérios por técnica | Doc 01 §4.3 e §5.3 |
| Relatório de resultados parciais e lições | Doc 15 |
| Demonstração do sistema | Doc 15 §4 · Doc 04 |
| Relatório de incidentes | Doc 09 |
| Relatório resumo de teste | Doc 10 |
| Teste de sistema (Playwright) | Doc 04 |
| Relatório de carga/desempenho | Doc 06 |
| Comparativo de escalabilidade (1×N) | Doc 19 |
| Análise de gargalos (Grafana) | Doc 20 |
| Técnicas de teste por nível | Doc 18 |
| Teste de mutação e escore | Doc 07 |
| Quebra proposital + regressão + % | Doc 08 |
| Pipeline CI/CD com testes | Doc 12 |
| Estimativa de custos e riscos | Doc 13 |
| Gestão de pessoas (RACI) | Doc 14 |
| Git Flow, Kanban e commits | Doc 21 |
| Resumo executivo | Doc 11 |

---

## Números da entrega

| Indicador | Resultado |
|---|---|
| Testes unitários/integração — FRONT-PWA | **238** (17 arquivos) — todos passando |
| Testes unitários/integração — MESSAGE-SERVICE | **134** (13 arquivos) — todos passando |
| Testes unitários — monólito (users/rides/deliveries) | **340** — 339 passando, 1 falha de teste |
| Testes de integração Java (`raiji-app`) | **155 executados** — 140 passam (90,3%), 14 falham por stubs de teste |
| Testes E2E — Playwright | **13 cenários × 2 dispositivos = 26 execuções**, todas passando |
| **Total de execuções** | **893** — 877 com sucesso (98,32%, excluindo 1 ignorado) |
| Cobertura de linhas — front / chat | **98,50%** / **89,88%** |
| Cobertura de linhas — `raiji-deliveries` | **93,6%** (medição JaCoCo da entrega anterior) |
| Mutação — front / chat | **79,44%** / **86,84%** |
| Regressão (quebra proposital) | **5 falhas em 134 testes = 3,73%**; revertido para 134/134 |
| Carga — 1×N (moderada) | 321 → 632 → 1.225 req/s; eficiência 1,00 / 0,98 / 0,95 |
| Mensageria | 202 amostras, 0 falhas; DLQ e retenção comprovadas |

---

## Como reproduzir

```bash
# 1) Front — testes + cobertura
cd FRONT-PWA && npm ci --legacy-peer-deps && npm run coverage

# 2) Chat — testes + cobertura
cd MESSAGE-SERVICE && bun install --frozen-lockfile && bun run coverage

# 3) Monólito — unitários
cd AVXAE-CORE-MONOLITH && mvn -B -ntp test

# 4) E2E (com o stack Docker no ar)
cd FRONT-PWA/e2e && npm ci && npx playwright install chromium
E2E_BASE_URL=http://localhost:3000 npx playwright test

# 5) Mutação
cd FRONT-PWA && npx stryker run
cd MESSAGE-SERVICE && npx stryker run

# 6) Carga / mensageria
cd MESSAGE-SERVICE/load-tests && ./run-scale.sh
cd MESSAGE-SERVICE/load-tests && ./run-messaging.sh smoke
```
