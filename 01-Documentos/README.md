# Documentação do Projeto Raiji

**Sistema:** plataforma de caronas e entregas (PWA + monólito + chat)
**Data:** 29/11/2026

Este diretório reúne a documentação do Projeto Integrador, separada por finalidade.

| Pasta/arquivo | Conteúdo |
|---|---|
| [`qualidade/`](qualidade/README.md) | **17 documentos de qualidade** (plano, casos, cobertura, E2E, mensageria, carga, mutação, regressão, incidentes, resumo, CI/CD, custos, RACI, avaliação técnica, visão/requisitos) |
| [`qualidade/14-matriz-raci-por-etapa.md`](qualidade/14-matriz-raci-por-etapa.md) | Matriz RACI por etapa, baseada nos serviços e commits |
| [`qualidade/16-avaliacao-tecnica-do-projeto.md`](qualidade/16-avaliacao-tecnica-do-projeto.md) | Diagnóstico técnico com notas e backlog priorizado |
| [`qualidade/17-visao-requisitos-arquitetura.md`](qualidade/17-visao-requisitos-arquitetura.md) | Visão, requisitos e arquitetura consolidados |
| [`evidencias/`](evidencias/README.md) | Logs, relatórios HTML/JSON/XML e comandos reproduzíveis |
| [`RELATORIO-TESTES.md`](RELATORIO-TESTES.md) | Relatório técnico da primeira rodada de qualidade (cobertura, mensageria, escala, observabilidade) |
| [`Modelo-C4/`](Modelo-C4/) | Fontes Mermaid do modelo C4 |
| `../projetos/07-casos-de-uso/` | Diagrama único com os 42 casos de uso + versões por módulo |
| `../projetos/` | Modelo C4 completo (29 diagramas) e análise geral |

---

## Números principais

| Indicador | Resultado |
|---|---:|
| Execuções automatizadas | **893** |
| Taxa de sucesso | **98,32%** (877/892, 1 ignorado) |
| Cobertura de linhas (front / chat) | **98,5% / 89,9%** |
| Mutação (front / chat) | **79,4% / 86,8%** |
| E2E (desktop + mobile) | **26/26** |
| Regressão (quebra proposital) | **5/134 = 3,73%** |
| Carga 1×N (moderada) | **321 → 632 → 1.225 req/s** |

---

## Por onde começar

1. **Banca/avaliação:** [`qualidade/11-resumo-executivo.md`](qualidade/11-resumo-executivo.md) e [`qualidade/15-resultados-parciais-licoes-demo.md`](qualidade/15-resultados-parciais-licoes-demo.md).
2. **Planejamento:** [`qualidade/01-plano-de-teste.md`](qualidade/01-plano-de-teste.md), [`qualidade/02-casos-de-teste.md`](qualidade/02-casos-de-teste.md).
3. **Evidências:** [`evidencias/README.md`](evidencias/README.md).
4. **Gestão:** [`qualidade/14-matriz-raci-por-etapa.md`](qualidade/14-matriz-raci-por-etapa.md), [`qualidade/13-custos-e-riscos.md`](qualidade/13-custos-e-riscos.md).
5. **Diagnóstico técnico:** [`qualidade/16-avaliacao-tecnica-do-projeto.md`](qualidade/16-avaliacao-tecnica-do-projeto.md).

---

## Reprodução rápida

```bash
# stack local
cd ../AVXAE-CORE-MONOLITH && docker compose up -d

# testes
cd ../FRONT-PWA && npm ci --legacy-peer-deps && npm run coverage
cd ../MESSAGE-SERVICE && bun install --frozen-lockfile && bun run coverage
cd ../AVXAE-CORE-MONOLITH && mvn -B -ntp test
cd ../FRONT-PWA/e2e && npm ci && npx playwright install chromium && npx playwright test

# mutação
cd ../../FRONT-PWA && npx stryker run
cd ../MESSAGE-SERVICE && npx stryker run
```
