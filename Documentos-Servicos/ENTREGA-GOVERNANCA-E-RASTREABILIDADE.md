# Entrega, Governança e Rastreabilidade

**Data:** 30/11/2026
**Base:** enunciado da 2ª entrega, histórico Git dos três repositórios
(`--all`, 140 commits dos três integrantes), Pull Requests no GitHub e documentos produzidos em
`planos de texte/` e `Documentos-Servicos/`.
**Branch de referência:** `test/entrega-final`

Este documento reúne, sem repetições, a governança (Git Flow, Kanban e commits)
e a matriz RACI.

---

## 1. Governança e Git Flow

### 1.1 Repositórios e branches

| Repositório | Branch principal | Branch de integração |
|---|---|---|
| `AVXAE-CORE-MONOLITH` | `main` | `develop` |
| `MESSAGE-SERVICE` | `main` | `develop` |
| `FRONT-PWA` | `main` | `develop` |

### 1.2 Fluxo adotado

| Prefixo | Uso | Exemplo |
|---|---|---|
| `feat` | Nova funcionalidade | `feat(rides): API de publicação de caronas` |
| `fix` | Correção | `fix(observabilidade): corrige keycloak` |
| `test` | Testes | `test: suite Vitest com cobertura` |
| `ci` | Pipeline | `ci(cd): aplica correções do CD` |
| `chore` | Manutenção | `chore: atualiza bun.lock` |
| `docs` | Documentação | `docs: plano de teste` |

## 2. Contribuição por integrante

Censo obtido com `git shortlog -sn --all` e `git log --name-only`, sobre 140
commits dos três integrantes.

| Contribuidor | Monólito | Chat | Front | **Total** | Áreas principais |
|---|---:|---:|---:|---:|---|
| **Pablo Murilo** | 15 | 6 | 22 | **43** | Front/PWA, BFF, chat, integrações, pagamentos, board |
| **Fabricio S.** | 38 | 2 | 2 | **42** | Monólito (rides/users), CI/CD, deploy AWS, carga, docs |
| **Alan David** | 55 | 0 | 0 | **55** | Entregas/fretes, usuários/veículos, reservas; 27 merges de PR |
| **Total** | **108** | **8** | **24** | **140** | — |

## 3. Kanban

### 3.1 Colunas e critérios

**Ferramenta:** GitHub Projects (board do repositório).

| Coluna | Critério de saída |
|---|---|
| **Backlog** | História priorizada e estimada |
| **A fazer** | Critérios de aceite definidos |
| **Em andamento** | Branch criada e desenvolvimento ativo |
| **Em revisão** | PR aberto, CI verde, revisor designado |
| **Concluído** | Merge na `develop`, critérios atendidos |

## 4. Matriz RACI por etapa

Legenda: **R** = executa · **A** = aprova e responde (um por linha) ·
**C** = consultado · **I** = informado.

### 4.1 Papéis considerados

| Papel / coluna | Pessoa | Escopo principal |
|---|---|---|
| **Pablo** | Pablo Murilo | Front/PWA, BFF, chat, integrações, pagamentos, board |
| **Fabricio** | Fabricio S. | Monólito (rides/users), infraestrutura, CI/CD, deploy, carga, documentação |
| **Alan** | Alan David | Entregas, fretes, mural, usuários/veículos, reservas e seus testes |
| **Qualidade (assistida)** | openCode + revisor humano | Suítes de teste, cobertura, mutação, E2E, observabilidade |
| **Gestão** | Papel de gestão do projeto | Kanban, prazos, riscos, comunicação, apresentação |

### 4.2 Propriedade dos serviços

| Serviço / módulo | Dono (A/R) | Apoio (R) | Consultado (C) | Informado (I) |
|---|---|---|---|---|
| Monólito — segurança/usuários/veículos | Fabricio | Alan | Pablo | Gestão, Qualidade |
| Monólito — caronas/reservas/pagamentos | Fabricio | Alan, Pablo | Alan | Gestão, Qualidade |
| Monólito — entregas/fretes/mural | Alan | Fabricio | Pablo | Gestão, Qualidade |
| Chat/mensageria | Pablo | Fabricio (carga), Qualidade (testes) | Alan | Gestão |
| Front/BFF | Pablo | Fabricio (Docker/carga), Qualidade (testes) | Alan | Gestão |
| Infraestrutura (Kong, Keycloak, RabbitMQ, Postgres, S3) | Fabricio | Pablo | Alan | Gestão, Qualidade |
| CI/CD e ambientes AWS | Fabricio | Qualidade | Pablo, Alan | Gestão |
| Observabilidade (Prometheus/Grafana) | Fabricio | Qualidade | Pablo, Alan | Gestão |

### 4.3 Etapa 0 — Iniciação e gestão contínua

| Atividade | Pablo | Fabricio | Alan | Qualidade | Gestão |
|---|:---:|:---:|:---:|:---:|:---:|
| Criar repositórios, branches e proteção | C | **A/R** | C | I | I |
| Definir Git Flow e convenção de commits | C | **A/R** | C | I | I |
| Manter board Kanban e cronograma | C | C | C | I | **A/R** |
| Code review e aprovação de PRs | R | **A** | R | C | I |
| Gestão de riscos e plano de contingência | C | R | C | C | **A** |
| Status semanal e comunicação | I | I | I | I | **A/R** |

### 4.4 Etapa 1 — Planejamento e arquitetura de testes (1ª entrega)

| Atividade | Pablo | Fabricio | Alan | Qualidade | Gestão |
|---|:---:|:---:|:---:|:---:|:---:|
| Documento de visão e requisitos | C | **A** | R | R | I |
| Diagramas C4 (contexto, containers, componentes) | C | **A** | C | R | I |
| Diagrama de requisitos funcionais | C | **A** | R | C | I |
| Escopo de teste (in/out) | C | **A** | C | R | I |
| Pirâmide de testes e justificativa | C | **A** | C | R | I |
| Selecionar stack de testes (Vitest, JUnit, Playwright, Locust, Stryker) | C | **A** | C | R | I |
| Definir infraestrutura de teste (Docker Compose, CI) | C | **A/R** | I | C | I |
| Critérios de entrada/saída por nível | C | **A** | C | R | I |
| Casos iniciais — autenticação/perfil | C | **A** | R | R | I |
| Casos iniciais — caronas/reservas | C | **A** | R | R | I |
| Casos iniciais — entregas/fretes | C | C | **A/R** | R | I |
| Casos iniciais — chat/front | **A** | C | C | R | I |
| Relatório de resultados parciais | I | **A** | C | R | I |

### 4.5 Etapa 2 — Desenvolvimento dos serviços

| Atividade | Pablo | Fabricio | Alan | Qualidade | Gestão |
|---|:---:|:---:|:---:|:---:|:---:|
| Monólito — segurança, usuários e veículos | C | **A** | R | I | I |
| Monólito — caronas, reservas e pagamentos | R | **A** | R | I | I |
| Monólito — entregas, fretes e mural | C | C | **A/R** | I | I |
| Chat, grupos e mensageria | **A/R** | C | I | I | I |
| Front/PWA e BFF | **A/R** | C | I | I | I |
| Infraestrutura (Kong, Keycloak, RabbitMQ, Postgres, S3) | R | **A** | I | I | I |
| CI/CD e deploy AWS | C | **A/R** | I | C | I |
| Integração ponta a ponta (PWA ↔ Kong ↔ serviços) | R | **A** | C | C | I |

### 4.6 Etapa 3 — Execução, qualidade, carga e resiliência (2ª entrega)

| Atividade | Pablo | Fabricio | Alan | Qualidade | Gestão |
|---|:---:|:---:|:---:|:---:|:---:|
| Testes unitários/integração do monólito | C | **A** | R | R | I |
| Testes do chat | **A** | C | I | R | I |
| Testes do front | **A** | C | I | R | I |
| Relatório de cobertura (Vitest/JaCoCo) | C | **A** | R | R | I |
| E2E Playwright (desktop + mobile) | **A** | C | I | R | I |
| Testes de mensageria (AMQP, idempotência) | R | **A** | C | R | I |
| Simulação de falha, DLQ e reprocessamento | C | **A** | I | R | I |
| Testes de carga (Locust) | C | **A/R** | I | R | I |
| Comparativo 1 × N instâncias | C | **A** | I | R | I |
| Análise de gargalo no Grafana | C | **A** | I | R | I |
| Dashboards e alertas (Prometheus/Grafana) | C | **A** | I | R | I |
| Teste de mutação (Stryker) | C | **A** | C | R | I |
| Análise dos mutantes sobreviventes | C | **A** | C | R | I |
| Quebra proposital + regressão | R | **A** | C | R | I |
| Pipeline consolidado (build, lint, testes, deploy) | C | **A/R** | I | R | I |
| Relatório de incidentes | R | **A** | R | R | I |
| Resumo de teste | C | **A** | C | R | I |
| Resumo executivo e custos/riscos | C | R | C | R | **A** |

### 4.7 Etapa 4 — Apresentação final

| Atividade | Pablo | Fabricio | Alan | Qualidade | Gestão |
|---|:---:|:---:|:---:|:---:|:---:|
| Roteiro e divisão da apresentação | R | R | R | C | **A** |
| Preparar e testar o ambiente de demonstração | R | **A/R** | I | C | I |
| Demonstrar o sistema (fluxos completos) | R | R | R | C | **A** |
| Apresentar métricas e relatórios | C | R | C | R | **A** |
| Arguição técnica | R | R | R | C | **A** |

### 4.8 Concentração de conhecimento (bus factor)

| Repositório | Distribuição dos commits | Risco |
|---|---|---|
| **FRONT-PWA** | Pablo **81,5%** (22/27), Qualidade 11,1%, Fabricio 7,4% | 🔴 Bus factor 1 no front |
| **MESSAGE-SERVICE** | Pablo **46,2%** (6/13), Qualidade 38,5%, Fabricio 15,4% | 🟠 Dependência de Pablo |
| **AVXAE-CORE-MONOLITH** | Alan **43,7%** (55/126), Fabricio 30,2%, Qualidade 14,3%, Pablo 11,9% | 🟢 Distribuído |
| **Qualidade (testes/observabilidade)** | openCode assina **26 commits**; Alan e Fabricio também assinam testes das suas áreas | 🔴 Conhecimento de tooling não distribuído |

## 5. Conclusão

A documentação do Raiji cobre **planejamento, arquitetura, execução,
evidências, qualidade, gestão e operação**, com os artefatos organizados em
`qualidade/` (21 documentos), `evidencias/` (27 evidências) e nos modelos C4,
dados, sequência e requisitos funcionais.

A governança mostra **Git Flow com Pull Requests**, commits distribuídos por
domínio e uma matriz RACI com 50 atividades. A entrega tem resiliência
comprovada (DLQ/reprocessamento), curva 1×N medida e pipeline com
deploy/rollback; os números ficam no documento 10.

As pendências e riscos estão registrados nos documentos 09 (incidentes) e 13
(custos e riscos) — condição adequada para a apresentação final. Os dois pontos
de atenção são a **concentração de conhecimento** no front e na camada de
testes.
