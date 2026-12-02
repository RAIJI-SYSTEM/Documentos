# Entrega, Governança e Rastreabilidade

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

### 1.2 Fluxo de commits

Os commits seguem uma convenção por prefixo:

| Prefixo | Uso | Exemplo |
|---|---|---|
| `feat` | Nova funcionalidade | `feat(rides): API de publicação de caronas` |
| `fix` | Correção | `fix(observabilidade): corrige keycloak` |
| `test` | Testes | `test: suite Vitest com cobertura` |
| `ci` | Pipeline | `ci(cd): aplica correções do CD` |
| `chore` | Manutenção | `chore: atualiza bun.lock` |
| `docs` | Documentação | `docs: plano de teste` |

### 1.3 Branches de qualidade

As branches de qualidade separam pré-requisitos diferentes (banco em memória, Rabbit real e containers):

| Branch | Conteúdo | Motivo |
|---|---|---|
| `test/coverage-vitest-jacoco` | testes de cobertura | permite rodar cobertura isolada, sem infraestrutura |
| `test/mensageria-locust` | testes AMQP | depende de RabbitMQ e dos serviços no ar |
| `test/perf-escalabilidade` | escala 1×N + observabilidade | depende de containers/metricas |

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

### 4.1 Etapa 0 — Iniciação e gestão contínua

| Atividade | Pablo | Fabricio | Alan |
|---|:---:|:---:|:---:|
| Criar repositórios, branches e proteção | C | **A/R** | C |
| Definir Git Flow e convenção de commits | C | **A/R** | C |
| Manter board Kanban e cronograma | C | C | **A/R** |
| Code review e aprovação de PRs | R | **A** | R |
| Gestão de riscos e plano de contingência | C | **A/R** | C |
| Status semanal e comunicação | **A/R** | I | I |

### 4.2 Etapa 1 — Planejamento e arquitetura de testes (1ª entrega)

| Atividade | Pablo | Fabricio | Alan |
|---|:---:|:---:|:---:|
| Documento de visão e requisitos | C | **A** | R |
| Diagramas C4 (contexto, containers, componentes) | C | **A** | C |
| Diagrama de requisitos funcionais | C | **A** | R |
| Escopo de teste (in/out) | C | **A** | C |
| Pirâmide de testes e justificativa | C | **A** | C |
| Selecionar stack de testes (Vitest, JUnit, Playwright, Locust, Stryker) | C | **A** | C |
| Definir infraestrutura de teste (Docker Compose, CI) | C | **A/R** | I |
| Critérios de entrada/saída por nível | C | **A** | C |
| Casos iniciais — autenticação/perfil | C | **A** | R |
| Casos iniciais — caronas/reservas | C | **A** | R |
| Casos iniciais — entregas/fretes | C | C | **A/R** |
| Casos iniciais — chat/front | **A** | C | C |
| Relatório de resultados parciais | I | **A** | C |

### 4.3 Etapa 2 — Desenvolvimento dos serviços

| Atividade | Pablo | Fabricio | Alan |
|---|:---:|:---:|:---:|
| Monólito — segurança, usuários e veículos | C | **A** | R |
| Monólito — caronas, reservas e pagamentos | R | **A** | R |
| Monólito — entregas, fretes e mural | C | C | **A/R** |
| Chat, grupos e mensageria | **A/R** | C | I |
| Front/PWA e BFF | **A/R** | C | I |
| Infraestrutura (Kong, Keycloak, RabbitMQ, Postgres, S3) | R | **A** | I |
| CI/CD e deploy AWS | C | **A/R** | I |
| Integração ponta a ponta (PWA ↔ Kong ↔ serviços) | R | **A** | C |

### 4.4 Etapa 3 — Execução, qualidade, carga e resiliência (2ª entrega)

| Atividade | Pablo | Fabricio | Alan |
|---|:---:|:---:|:---:|
| Testes unitários/integração do monólito | C | **A** | R |
| Testes do chat | **A** | C | I |
| Testes do front | **A** | C | I |
| Relatório de cobertura (Vitest/JaCoCo) | C | **A** | R |
| E2E Playwright (desktop + mobile) | **A** | C | I |
| Testes de mensageria (AMQP, idempotência) | R | **A** | C |
| Simulação de falha, DLQ e reprocessamento | C | **A** | I |
| Testes de carga (Locust) | C | **A/R** | I |
| Comparativo 1 × N instâncias | C | **A** | I |
| Análise de gargalo no Grafana | C | **A** | I |
| Dashboards e alertas (Prometheus/Grafana) | C | **A** | I |
| Teste de mutação (Stryker) | C | **A** | C |
| Análise dos mutantes sobreviventes | C | **A** | C |
| Quebra proposital + regressão | R | **A** | C |
| Pipeline consolidado (build, lint, testes, deploy) | C | **A/R** | I |
| Relatório de incidentes | R | **A** | R |
| Resumo de teste | C | **A** | C |
| Resumo executivo e custos/riscos | C | **A/R** | C |

### 4.5 Etapa 4 — Apresentação final

| Atividade | Pablo | Fabricio | Alan |
|---|:---:|:---:|:---:|
| Roteiro e divisão da apresentação | **A/R** | R | R |
| Preparar e testar o ambiente de demonstração | R | **A/R** | I |
| Demonstrar o sistema (fluxos completos) | **A/R** | R | R |
| Apresentar métricas e relatórios | C | **A/R** | C |
| Arguição técnica | R | R | **A** |

## 5. Conclusão

O projeto adotou **Git Flow com Pull Requests**, commits distribuídos por
domínio e uma **matriz RACI** com responsável por etapa. O Kanban tem critérios
de saída definidos e as atividades estão atribuídas aos três integrantes.
