# Entrega, Governança e Rastreabilidade

**Data:** 30/11/2026
**Base:** enunciado da 2ª entrega, histórico Git dos três repositórios
(`--all`, 166 commits), Pull Requests no GitHub e documentos produzidos em
`planos de texte/` e `Documentos-Servicos/`.
**Branch de referência:** `test/entrega-final`

Este documento reúne, sem repetições, o mapa da documentação da entrega, o
checklist de exigências, a governança (Git Flow, Kanban, commits e code review),
a matriz RACI e a lista única de pendências.

---

## 1. Mapa da documentação

| Conjunto | Quantidade | Conteúdo |
|---|---:|---|
| `qualidade/` | **21 documentos** + índice | Plano, casos, cobertura, E2E, mensageria, carga, mutação, regressão, incidentes, resumos, CI/CD, custos, RACI, avaliação, visão/requisitos, técnicas, 1×N, gargalos, governança |
| `evidencias/` | **27 arquivos** | Logs, HTML/JSON/XML de testes, mutação, E2E, DLQ, carga, CI |
| `Modelo-C4/` | **38 `.drawio`** + análise | Arquitetura C4 (contexto, containers, componentes, código, dinâmicas, implantação) |
| `Modelo-C4-Mermaid/` | HTML navegável | Mesmo modelo C4 em páginas HTML/Mermaid |
| `Diagramas-Sequencia/` | **31 `.mmd`** + HTML | Sequências dos fluxos principais |
| `Modelo-Dados/` | **4 `.mmd`** + HTML | ER PostgreSQL, MongoDB/Keycloak/S3 |
| `projetos/` | **29 `.drawio`** | Modelo C4 completo + análise geral |
| `projetos/07-casos-de-uso/` | **42 requisitos** | Diagramas PlantUML/Mermaid + catálogo |
| `RELATORIO-TESTES.md` | 1 relatório | Primeira rodada de qualidade (cobertura, mensageria, escala, observabilidade) |

### 1.1 Documentos exigidos no enunciado

| # | Documento exigido | Arquivo | Status |
|---|---|---|---|
| 1 | Plano de Teste | `qualidade/01-plano-de-teste.md` | ✅ |
| 2 | Relatório de Cobertura | `qualidade/03-relatorio-cobertura.md` | ✅ |
| 3 | Relatório de Sistema/E2E | `qualidade/04-relatorio-e2e.md` | ✅ |
| 4 | Mensageria/Resiliência | `qualidade/05-relatorio-mensageria-resiliencia.md` | ✅ |
| 5 | Carga/Desempenho | `qualidade/06-relatorio-carga-escalabilidade.md` | ✅ |
| 6 | Comparativo 1×N | `qualidade/19-comparativo-1xN.md` | ✅ novo |
| 7 | Análise de Gargalos (Grafana) | `qualidade/20-analise-gargalos-grafana.md` | ✅ novo |
| 8 | Teste de Mutação | `qualidade/07-relatorio-mutacao.md` | ✅ |
| 9 | Regressão e Análise de Falhas | `qualidade/08-relatorio-regressao.md` | ✅ |
| 10 | Relatório de Incidentes | `qualidade/09-relatorio-incidentes.md` | ✅ |
| 11 | Resumo de Teste | `qualidade/10-resumo-de-teste.md` | ✅ |
| 12 | Pipeline CI/CD | `qualidade/12-cicd.md` | ✅ |
| 13 | Resumo Executivo | `qualidade/11-resumo-executivo.md` | ✅ |
| 14 | Custos e Riscos | `qualidade/13-custos-e-riscos.md` | ✅ |
| 15 | Casos de Teste | `qualidade/02-casos-de-teste.md` | ✅ |
| 16 | Técnicas por Nível | `qualidade/18-tecnicas-de-teste-por-nivel.md` | ✅ novo |

### 1.2 Documentos complementares

| Documento | Arquivo | Status |
|---|---|---|
| Resultados parciais, lições e demonstração | `qualidade/15-resultados-parciais-licoes-demo.md` | ✅ |
| Avaliação técnica do projeto | `qualidade/16-avaliacao-tecnica-do-projeto.md` | ✅ |
| Visão, requisitos e arquitetura | `Documentos-Servicos/AVXAE-CORE-MONOLITH/VISAO-E-REQUISITOS.md` | ✅ |
| Matriz RACI, governança e checklist | **este documento** | ✅ |
| Relatório técnico da 1ª rodada | `RELATORIO-TESTES.md` | ✅ |
| Índice da pasta qualidade | `qualidade/README.md` | ✅ |

### 1.3 Evidências

| Conjunto | Arquivo/pasta |
|---|---|
| Índice de evidências | `evidencias/README.md` |
| Cobertura | `evidencias/cobertura/` |
| E2E | `evidencias/e2e/` |
| Java IT | `evidencias/java-it/` |
| Mutação | `evidencias/mutacao-front/`, `evidencias/mutacao-chat/` |
| Regressão | `evidencias/regressao/` |
| Mensageria/DLQ | `evidencias/mensageria/` |
| Carga | `evidencias/carga/` |
| CI/CD | `evidencias/ci/` |

### 1.4 Diagramas e modelos

| Conjunto | Pasta |
|---|---|
| C4 (draw.io) | `Modelo-C4/` |
| C4 navegável | `Modelo-C4-Mermaid/` |
| Sequências | `Diagramas-Sequencia/` |
| Modelo de dados | `Modelo-Dados/` |
| Requisitos funcionais | `../projetos/07-casos-de-uso/` |

---

## 2. Checklist da 2ª entrega

Legenda: ✅ atendido · ⚠️ atendido com ressalva · ❌ não atendido/comprovado.

### 2.1 Demonstração do sistema

| Exigência | Documento/evidência | Status |
|---|---|---|
| Sistema em funcionamento | `DEPLOY-TRES-SERVICOS.md`, `smoke-test.log`, `docker-ps.txt` | ✅ local |
| Apresentação em ambiente de produção | — | ❌ (execução local) |
| Fluxos completos de utilização | `FRONT-PWA/E2E-SISTEMA.md`, `e2e-results.json` | ✅ local |
| Métricas e resultados | `README.md`, docs 03–11, 19–20 | ✅ |
| Validação das tecnologias | `VISAO-E-REQUISITOS.md`, C4, `16-avaliacao-tecnica` | ✅ |
| Custos e riscos | `planos de texte/13-custos-e-riscos.md` | ✅ |

### 2.2 Qualidade

| Exigência | Documento/evidência | Status |
|---|---|---|
| Plano de Teste | `01-plano-de-teste.md` | ✅ |
| Relatório de incidentes | `09-relatorio-incidentes.md` | ✅ |
| Relatório de resumo de teste | `10-resumo-de-teste.md` | ✅ |
| Técnicas por nível | `18-tecnicas-de-teste-por-nivel.md` | ✅ |
| Teste de sistema (Playwright) | `FRONT-PWA/E2E-SISTEMA.md` + `e2e-results` | ✅ local |
| Teste de mutação | `07-relatorio-mutacao.md` | ✅ |
| Escore de mutação | `07-relatorio-mutacao.md` | ✅ |
| Alteração proposital + regressão | `08-relatorio-regressao.md` | ✅ |
| Quantos casos falharam / % | `08-relatorio-regressao.md` | ✅ |
| Cobertura | `03-relatorio-cobertura.md` + `_evidencias/*-coverage.log` | ✅ |
| Análise estática | `AVXAE.../ANALISE-ESTATICA.md`, `FRONT.../ANALISE-ESTATICA.md`, `MESSAGE.../ANALISE-ESTATICA.md` | ✅ (PMD/ESLint/tsc) |
| Pipeline CI/CD | `12-cicd.md` + `gh-runs-*.json` | ⚠️ existe, remoto falhando |
| Integrar testes às Actions | `.github/workflows/ci.yml` | ✅ monólito versionado; front/chat commitados localmente (54d7140 / 5ab29b9) — ⚠️ branch não publicada |

### 2.3 DevOps e governança

| Exigência | Documento/evidência | Status |
|---|---|---|
| Pipeline em funcionamento | `12-cicd.md` (seção 8.1), `gh-runs-*.json` | ⚠️ local ok, remoto failure |
| Deploy final dos 3 serviços | `DEPLOY-TRES-SERVICOS.md` | ⚠️ local, sem AWS |
| Git Flow | seção 3 deste documento | ✅ |
| Commits por integrante | seção 4 deste documento | ✅ |
| Kanban exportado | — | ❌ (board não versionado) |
| Code review | seção 5 deste documento | ⚠️ há PRs, sem reviews registradas |
| Documento de visão | `VISAO-E-REQUISITOS.md` | ✅ |
| Documento de requisitos | `VISAO-E-REQUISITOS.md` | ✅ |
| Plano de gerenciamento do projeto | `PLANO-DE-GERENCIAMENTO-DE-PROJETO.md` | ✅ |
| Diário de bordo / decisões | `DIARIO-DE-BORDO.md` | ✅ |

### 2.4 Status consolidado

**Atendido:** todos os documentos nominais de qualidade, custos/riscos,
visão/requisitos, análise estática, cobertura, mutação, regressão, E2E local,
smoke e deploy local dos três serviços. As pendências estão reunidas na seção 8.

---

## 3. Governança e Git Flow

### 3.1 Repositórios e branches

| Repositório | Branch principal | Branch de integração | Branch de entrega |
|---|---|---|---|
| `AVXAE-CORE-MONOLITH` | `main` | `develop` | `test/entrega-final` |
| `MESSAGE-SERVICE` | `main` | `develop` | `test/entrega-final` |
| `FRONT-PWA` | `main` | `develop` | `test/entrega-final` |

### 3.2 Fluxo adotado

```
main        ●──────────────●──────────────●
             \            /              /
develop       ●──●──●──●──●──●──●──●──●──●
                 \     /     \     /
feature/*         ●───●       ●───●
test/*            (cobertura, mensageria, performance, E2E)
fix/*             correções pontuais
```

| Branch | Papel |
|---|---|
| `main` | Produção/homologação |
| `develop` | Integração |
| `feature/*` | Desenvolvimento por história/issue |
| `test/*` | Qualidade (cobertura, mensageria, carga, E2E) |
| `fix/*` | Correções pontuais |

Todo merge entra por **Pull Request**. A branch `test/entrega-final` integra os
testes, a carga, a observabilidade e o E2E.

### 3.3 Convenção de commits

| Prefixo | Uso | Exemplo |
|---|---|---|
| `feat` | Nova funcionalidade | `feat(rides): API de publicação de caronas` |
| `fix` | Correção | `fix(observabilidade): corrige keycloak` |
| `test` | Testes | `test: suite Vitest com cobertura` |
| `ci` | Pipeline | `ci(cd): aplica correções do CD` |
| `chore` | Manutenção | `chore: atualiza bun.lock` |
| `docs` | Documentação | `docs: plano de teste` |

O histórico fica legível e rastreável por issue e por área.

### 3.4 Gates do pipeline

| Gate | Onde |
|---|---|
| Build + testes + cobertura (80%) | `AVXAE-CORE-MONOLITH/.github/workflows/ci.yml` |
| Typecheck + testes + cobertura | `MESSAGE-SERVICE/.github/workflows/ci.yml` |
| Lint + testes + build | `FRONT-PWA/.github/workflows/ci.yml` |
| Deploy + smoke + rollback | `deploy*.yml`, `guardian.yml`, `rollback.yml` |

Detalhes no documento 12 (`12-cicd.md`).

---

## 4. Contribuição por integrante

Censo obtido com `git shortlog -sn --all` e `git log --name-only`, sobre 166
commits dos três repositórios.

| Contribuidor | Monólito | Chat | Front | **Total** | **Sem merges** | Período | Áreas principais |
|---|---:|---:|---:|---:|---:|---|---|
| **Pablo Murilo** | 15 | 6 | 22 | **43** | 38 | 05/10 – 23/11 | Front/PWA, BFF, chat, integrações, pagamentos, board |
| **Fabricio S.** | 38 | 2 | 2 | **42** | 29 | 11/10 – 29/11 | Monólito (rides/users), CI/CD, deploy AWS, carga, docs |
| **Alan David** | 55 | 0 | 0 | **55** | 28 | 14/10 – 22/11 | Entregas/fretes, usuários/veículos, reservas; 27 merges de PR |
| **openCode (assistido)** | 18 | 5 | 3 | **26** | 26 | 25–26/11 | Testes, cobertura, mutação, E2E, observabilidade |
| **Total** | **126** | **13** | **27** | **166** | **121** | 05/10 – 29/11 | — |

**Leitura:** a contribuição é distribuída por domínio — Pablo no front/chat,
Fabricio no monólito/infra/CI, Alan em entregas/usuários. O front concentra-se
em Pablo e a camada de testes em sessões assistidas; a concentração é tratada
na seção 7.9.

### 4.1 Evidências por área

| Área | Commits que comprovam | Autor(es) |
|---|---|---|
| Monólito — caronas/reservas/pagamentos | `feat(rides): API de publicação de caronas` (21/10), `feat(S2-02..S2-06)` (01–03/11), `feat(payment)` (20/11) | Fabricio, Alan, Pablo |
| Monólito — entregas/fretes | `feat(entregas): ...` (15–22/11), `test(entregas)` (18–22/11) | Alan |
| Monólito — usuários/veículos | `feat(users): ...` (31/10–01/11), `Concluindo os 70% de testes no raiji-users` (20/10) | Alan |
| Chat | `initial models` (06/11), `integração com o monolito` (13/11), `grupo da carona/push` (22/11) | Pablo |
| Front/BFF | `making login page` (09/10), `integração com o backend` (13/11), `board functionality` (23/11) | Pablo |
| Infra (Kong/Keycloak/Rabbit/S3) | `implementando kong` (15/10), `adding keycloath dependencies` (09/11), `modifiying s3` (10/11) | Fabricio, Pablo |
| CI/CD e deploy | `feat(S1-03): pipeline CI/CD + deploy AWS` (01/11), `ci(cd): ...` (22/11) | Fabricio |
| Testes e cobertura | `test: suite Vitest com cobertura` (25/11), `test: cobertura JaCoCo` (25/11) | openCode |
| Carga e observabilidade | `test(load): Locust` (25/11), `feat(observabilidade): Prometheus+Grafana` (25/11) | Fabricio, openCode |
| E2E de reservas (backend) | `test(e2e): cobre fluxo de reservas` (04/11) | Fabricio |

> O agente `openCode` assina commits de testes, cobertura, mutação, E2E e
> observabilidade. Ele representa **sessões assistidas de qualidade**; o **A**
> dessas atividades é sempre uma pessoa da equipe, nunca a ferramenta.

---

## 5. Pull Requests e code review

### 5.1 Monólito

A consulta `gh pr list --state all` retornou **20 PRs** recentes, todos
`MERGED`. Exemplos:

| PR | Título | Autor | Reviews |
|---:|---|---|---:|
| #81 | testes e documentação de entregas | Alan | 0 |
| #80 | histórico e acompanhamento de entregas | Alan | 0 |
| #79 | ciclo de confirmação de entregas | Alan | 0 |
| #78 | estrutura de confirmação | Alan | 0 |
| #77 | testes e relatório de cobertura | Alan | 0 |
| #76 | endpoints de aceite/recusa | Alan | 0 |
| #75 | aceite e recusa de encomendas | Alan | 0 |
| #74 | estrutura de aceite e frete | Alan | 0 |
| #73 | testes da API e regras | Alan | 0 |
| #72 | API de solicitação e consulta | Alan | 0 |

### 5.2 Chat e integrações

| Evidência | Onde |
|---|---|
| PR #2 — estrutura inicial do chat | `MESSAGE-SERVICE` |
| PRs de integração (chat/Kong, parte 2) | `AVXAE-CORE-MONOLITH` (commits de Pablo) |
| Merge de `test/coverage-vitest-jacoco` em `test/entrega-final` | Monólito e chat (Fabricio) |

### 5.3 Front

Nenhum PR retornado pela API (`gh pr list` vazio); o histórico é de commits
diretos.

### 5.4 Leitura

- O fluxo de **Pull Request existe** e foi usado no monólito e no chat.
- **Não há revisões formais registradas** (`reviews: []` em todos os PRs).
- O front não tem PRs registrados.
- A exigência de “code review para compartilhar conhecimento” está
  **parcialmente atendida**: há PRs, mas não há aprovação/revisão registrada.

---

## 6. Kanban

### 6.1 Colunas e critérios

**Ferramenta:** GitHub Projects (board do repositório).

| Coluna | Critério de saída |
|---|---|
| **Backlog** | História priorizada e estimada |
| **A fazer** | Critérios de aceite definidos |
| **Em andamento** | Branch criada e desenvolvimento ativo |
| **Em revisão** | PR aberto, CI verde, revisor designado |
| **Concluído** | Merge na `develop`, critérios atendidos |

**Campos do card:** título, descrição, responsável, data de início, data de fim,
progresso, labels (`feat`, `test`, `infra`, `bug`).

### 6.2 Board reconstruído

O board do GitHub Projects **não está exportado/versionado** no repositório.
Para não deixar a entrega sem evidência, a tabela abaixo reconstrói as
atividades a partir dos commits e PRs. Ela **não substitui** o print do board
oficial; serve como registro auditável do que foi feito.

| Coluna | Atividades | Responsável | Período | Status |
|---|---|---|---|---|
| Backlog | Histórias e requisitos funcionais | Equipe | 01/09–29/09 | Concluído |
| A fazer | Arquitetura C4, plano de teste, casos iniciais | Fabricio/Alan | 29–30/09 | Concluído |
| Em andamento | Monólito (users, rides, deliveries) | Alan/Fabricio | 10–23/11 | Concluído |
| Em andamento | Chat, grupos, anexos e eventos | Pablo | 06–22/11 | Concluído |
| Em andamento | Front/PWA, BFF, pagamentos e board | Pablo | 05/10–23/11 | Concluído |
| Em revisão | PRs de entregas, usuários, rides e chat | Alan/Pablo | 19–22/11 | Mergeados |
| Em revisão | Cobertura, mutação, E2E, mensageria e carga | Fabricio/Qualidade | 25–29/11 | Concluído |
| Concluído | Documentação final e evidências | Fabricio/Qualidade | 29–30/11 | Concluído (com ressalvas) |

**Pendência:** anexar o export/print do GitHub Projects com as colunas,
status, progresso, datas de início/fim e autor de cada card.

---

## 7. Matriz RACI por etapa

Legenda: **R** = executa · **A** = aprova e responde (um por linha) ·
**C** = consultado · **I** = informado.

### 7.1 Como a matriz foi construída

1. **Censo de commits** por autor e por repositório (`git shortlog`, `git log --name-only`).
2. **Classificação por área** a partir dos caminhos alterados (módulos Maven, `src/` do chat, `src/app`/`src/features` do front, `test/`, `.github/`, `observability/`, `load-tests/`).
3. **Leitura das mensagens de commit** (`feat`, `test`, `ci`, `fix`, `docs`) para identificar a atividade real.
4. **Atribuição de papéis** com base na autoria e na propriedade dos serviços.
5. **Validação cruzada** com os artefatos de teste produzidos na entrega final (documentos 01–13).

### 7.2 Papéis considerados

| Papel / coluna | Pessoa | Escopo principal |
|---|---|---|
| **Pablo** | Pablo Murilo | Front/PWA, BFF, chat, integrações, pagamentos, board |
| **Fabricio** | Fabricio S. | Monólito (rides/users), infraestrutura, CI/CD, deploy, carga, documentação |
| **Alan** | Alan David | Entregas, fretes, mural, usuários/veículos, reservas e seus testes |
| **Qualidade (assistida)** | openCode + revisor humano | Suítes de teste, cobertura, mutação, E2E, observabilidade |
| **Gestão** | Papel de gestão do projeto | Kanban, prazos, riscos, comunicação, apresentação |

> A coluna **Gestão** não tem autoria de código identificável no Git (board e
> prazos ficam no GitHub Projects). O nome do responsável deve ser preenchido
> pela equipe na versão de entrega.

### 7.3 Propriedade dos serviços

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

### 7.4 Etapa 0 — Iniciação e gestão contínua

| Atividade | Pablo | Fabricio | Alan | Qualidade | Gestão |
|---|:---:|:---:|:---:|:---:|:---:|
| Criar repositórios, branches e proteção | C | **A/R** | C | I | I |
| Definir Git Flow e convenção de commits | C | **A/R** | C | I | I |
| Manter board Kanban e cronograma | C | C | C | I | **A/R** |
| Code review e aprovação de PRs | R | **A** | R | C | I |
| Gestão de riscos e plano de contingência | C | R | C | C | **A** |
| Status semanal e comunicação | I | I | I | I | **A/R** |

### 7.5 Etapa 1 — Planejamento e arquitetura de testes (1ª entrega)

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

### 7.6 Etapa 2 — Desenvolvimento dos serviços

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

### 7.7 Etapa 3 — Execução, qualidade, carga e resiliência (2ª entrega)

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

### 7.8 Etapa 4 — Apresentação final

| Atividade | Pablo | Fabricio | Alan | Qualidade | Gestão |
|---|:---:|:---:|:---:|:---:|:---:|
| Roteiro e divisão da apresentação | R | R | R | C | **A** |
| Preparar e testar o ambiente de demonstração | R | **A/R** | I | C | I |
| Demonstrar o sistema (fluxos completos) | R | R | R | C | **A** |
| Apresentar métricas e relatórios | C | R | C | R | **A** |
| Arguição técnica | R | R | R | C | **A** |

### 7.9 Concentração de conhecimento (bus factor)

| Repositório | Distribuição dos commits | Risco |
|---|---|---|
| **FRONT-PWA** | Pablo **81,5%** (22/27), Qualidade 11,1%, Fabricio 7,4% | 🔴 Bus factor 1 no front |
| **MESSAGE-SERVICE** | Pablo **46,2%** (6/13), Qualidade 38,5%, Fabricio 15,4% | 🟠 Dependência de Pablo |
| **AVXAE-CORE-MONOLITH** | Alan **43,7%** (55/126), Fabricio 30,2%, Qualidade 14,3%, Pablo 11,9% | 🟢 Distribuído |
| **Qualidade (testes/observabilidade)** | openCode assina **26 commits**; Alan e Fabricio também assinam testes das suas áreas | 🔴 Conhecimento de tooling não distribuído |

> Excluindo merges, a distribuição fica mais equilibrada: Pablo 31,4%,
> Fabricio 24,0%, Alan 23,1%, Qualidade 21,5% — mas o **front** e a **camada de
> testes** continuam concentrados.

**Mitigações recomendadas:**

1. **Pair programming** no front (Pablo + Alan) e na camada de testes (Qualidade + Fabricio).
2. **Code review obrigatório** em PRs de teste e de front, com checklist.
3. **Documentar** os runbooks de carga, DLQ e observabilidade (já parcialmente nos documentos 05, 06 e 12).
4. **Rodízio** na apresentação: cada integrante apresenta a área de outro.
5. **Nomear formalmente** o responsável de Gestão na coluna RACI.

### 7.10 Resumo por entregável

| Entregável | A | R principal | C | I |
|---|---|---|---|---|
| Plano de Teste | Fabricio | Qualidade | Pablo, Alan | Gestão |
| Casos de Teste | Fabricio/Alan/Pablo (por domínio) | Alan, Qualidade | Fabricio | Gestão |
| Relatório de Cobertura | Fabricio | Qualidade, Alan, Pablo | — | Gestão |
| Relatório E2E | Pablo | Qualidade | Fabricio | Gestão, Alan |
| Mensageria/DLQ | Fabricio | Qualidade, Pablo | Alan | Gestão |
| Carga/Escalabilidade | Fabricio | Fabricio, Qualidade | Pablo | Gestão, Alan |
| Mutação | Fabricio | Qualidade | Pablo, Alan | Gestão |
| Regressão | Fabricio | Qualidade, Pablo | Alan | Gestão |
| Relatório de Incidentes | Fabricio | Qualidade, donos | Pablo, Alan | Gestão |
| Resumo de Teste | Fabricio | Qualidade | Pablo, Alan | Gestão |
| CI/CD | Fabricio | Fabricio, Qualidade | Pablo | Gestão, Alan |
| Custos e Riscos | Gestão | Fabricio, Qualidade | Pablo, Alan | — |
| RACI | Gestão | Fabricio | Pablo, Alan | Qualidade |
| Apresentação | Gestão | Todos | — | — |

### 7.11 Log de decisões

O registro cronológico de decisões está no **Diário de Bordo e Registro de
Decisões** (seção 2). O RACI mantém apenas a propriedade e as
responsabilidades, não o log.

## 8. Pendências e ações para a entrega

| Item | Situação | Ação |
|---|---|---|
| Deploy/URL de produção | Execução local, sem AWS | Deployar em produção ou homologação e anexar URL/print |
| E2E em produção | Rodado em ambiente local completo; suíte aceita `E2E_BASE_URL` | Rodar contra a URL publicada |
| Pipeline remoto | Existe, remoto vermelho; workflows de front/chat commitados localmente (54d7140 / 5ab29b9) | Deixar o pipeline verde e publicar a branch |
| 15 falhas de teste (INC-01/02/09) | Stubs de CNH/Stripe e mock de `save` | Corrigir os fakes; não são defeitos de produção |
| Board Kanban | Modelo documentado; board não versionado | Exportar print/CSV do GitHub Projects |
| Code review | PRs usados, sem reviews registradas | Registrar revisor e aprovação nos PRs |
| Front sem PRs | Histórico de commits diretos | Abrir PR para as mudanças de front |
| Front/chat no deploy | Fora do compose AWS (INC-07) | Incluir no compose de deploy |
| Outbox | Evento pode ser perdido se o broker cair | Outbox transacional/reconciliação |
| TLS/SSH/segredos | Pendências para produção real | ALB/ACM e security group restrito |
| Mutação do front | Abaixo da meta de 80% (doc. 07) | Casos de valor-limite já mapeados |
| Concentração de merges | Alan concentra 27 merges de PR | Automatizar merge e checagens |
| Autoria `openCode` | 26 commits de qualidade assinados pela ferramenta | Registrar o revisor humano em cada PR |
| Bus factor | Front e camada de testes concentrados | Pair programming, review cruzado e rodízio |
| Coluna Gestão | Sem autoria identificável no Git | Preencher o nome do responsável na matriz |

---

## 9. Conclusão

A documentação do Raiji cobre **planejamento, arquitetura, execução,
evidências, qualidade, gestão e operação**, com os artefatos organizados em
`qualidade/` (21 documentos), `evidencias/` (27 evidências) e nos modelos C4,
dados, sequência e requisitos funcionais.

A governança mostra **Git Flow com Pull Requests**, commits distribuídos por
domínio e uma matriz RACI com 50 atividades. A entrega tem resiliência
comprovada (DLQ/reprocessamento), curva 1×N medida e pipeline com
deploy/rollback; os números ficam no documento 10.

As pendências são **conhecidas, localizadas e com plano de correção** (seção 8) —
condição adequada para a apresentação final. Os dois pontos de atenção são a
**concentração de conhecimento** no front e na camada de testes, tratada com
revisão cruzada e rodízio.
