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
| 8 | [Relatório de Regressão](08-relatorio-regressao.md) | Quebra proposital, falhas medidas e reversão |
| 9 | [Relatório de Incidentes](09-relatorio-incidentes.md) | Defeitos e riscos encontrados, severidade, status e correção |
| 10 | [Resumo de Teste](10-resumo-de-teste.md) | Consolidação dos resultados e decisão de saída |
| 11 | [Resumo Executivo de Qualidade](11-resumo-executivo.md) | Síntese para a banca |
| 12 | [CI/CD](12-cicd.md) | Pipeline do monólito, chat e front; deploy, guardian e rollback |
| 13 | [Custos e Riscos](13-custos-e-riscos.md) | Estimativa AWS e análise de riscos do projeto |
| 14 | [Matriz RACI por Etapa](../Documentos-Servicos/ENTREGA-GOVERNANCA-E-RASTREABILIDADE.md) | Responsabilidades por etapa, inferidas dos serviços e dos commits (consolidada) |
| 15 | [Resultados Parciais, Lições e Demonstração](15-resultados-parciais-licoes-demo.md) | Evolução, lições aprendidas, roteiro de demo e perguntas da banca |
| 16 | [Avaliação Técnica do Projeto](16-avaliacao-tecnica-do-projeto.md) | Diagnóstico do projeto por dimensão, notas e backlog priorizado |
| 17 | [Visão, Requisitos e Arquitetura](../Documentos-Servicos/AVXAE-CORE-MONOLITH/VISAO-E-REQUISITOS.md) | Síntese de visão, RF/RN, atores, requisitos funcionais e arquitetura (consolidada) |
| 18 | [Técnicas de Teste por Nível](18-tecnicas-de-teste-por-nivel.md) | Técnicas, critérios de dados e exemplos por nível |
| 19 | [Comparativo 1×N](19-comparativo-1xN.md) | Relatório dedicado de escalabilidade 1×N |
| 20 | [Análise de Gargalos (Grafana)](20-analise-gargalos-grafana.md) | CPU, memória, latência e explicação do gargalo |
| 21 | [Governança, Git Flow e Kanban](../Documentos-Servicos/ENTREGA-GOVERNANCA-E-RASTREABILIDADE.md) | Branches, commits por integrante, PRs/code review e Kanban (consolidada) |

> As evidências brutas (logs, HTML, JSON, XML) estão indexadas em [`evidencias/README.md`](../testes/README.md).

---

## Cobertura dos itens exigidos no enunciado

O mapeamento entre as exigências do enunciado e os arquivos entregues está no
documento **Entrega, Governança e Rastreabilidade** (seções 1.1 e 1.2).

---

## Números da entrega

Os indicadores consolidados — execuções, taxa de sucesso, cobertura, mutação,
regressão, carga e mensageria — estão na fonte única: **[Relatório Resumo de
Teste (documento 10)](10-resumo-de-teste.md)**.


## Como reproduzir

Os comandos por camada estão no **documento 03 (seção 5)** e os de carga no
**documento 06 (seção 10)**.
