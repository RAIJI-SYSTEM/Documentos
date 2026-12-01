# Matriz RACI por Etapa — Projeto Raiji

**Documento:** 14 · **Data:** 29/11/2026
**Base de análise:** histórico Git dos três repositórios (`--all`, 166 commits) e inventário de serviços
**Repositórios:** `AVXAE-CORE-MONOLITH`, `MESSAGE-SERVICE`, `FRONT-PWA`
**Branch de referência:** `test/entrega-final`

---

## 1. Como a matriz foi construída

1. **Censo de commits** por autor e por repositório (`git shortlog`, `git log --name-only`).
2. **Classificação por área** a partir dos caminhos alterados (módulos Maven, `src/` do chat, `src/app`/`src/features` do front, `test/`, `.github/`, `observability/`, `load-tests/`).
3. **Leitura das mensagens de commit** (`feat`, `test`, `ci`, `fix`, `docs`) para identificar a atividade real.
4. **Atribuição de papéis** com base na autoria e na propriedade dos serviços.
5. **Validação cruzada** com os artefatos de teste produzidos na entrega final (documentos 01–13).

> **Premissa:** o agente `openCode` aparece como autor de commits de testes, cobertura, mutação, E2E e observabilidade. Ele representa **sessões assistidas de qualidade**; o **A** dessas atividades é sempre uma pessoa da equipe (Fabricio, Pablo ou Alan), nunca a ferramenta.

---

## 2. Censo de contribuição (evidência)

| Contribuidor | Monólito | Chat | Front | **Total** | **Sem merges** | Período | Áreas principais |
|---|---:|---:|---:|---:|---:|---|---|
| **Pablo Murilo** | 15 | 6 | 22 | **43** | 38 | 05/10 – 23/11 | Front/PWA, BFF, chat, integrações, pagamentos, board |
| **Fabricio S.** | 38 | 2 | 2 | **42** | 29 | 11/10 – 29/11 | Monólito (rides/users), CI/CD, deploy AWS, carga, docs |
| **Alan David** | 55 | 0 | 0 | **55** | 28 | 14/10 – 22/11 | Entregas/fretes, usuários/veículos, reservas; 27 merges de PR |
| **openCode (assistido)** | 18 | 5 | 3 | **26** | 26 | 25–26/11 | Testes, cobertura, mutação, E2E, observabilidade |
| **Total** | **126** | **13** | **27** | **166** | **121** | 05/10 – 29/11 | — |

### 2.1 Evidências por área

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

---

## 3. Papéis considerados

| Papel / coluna | Pessoa | Escopo principal |
|---|---|---|
| **Pablo** | Pablo Murilo | Front/PWA, BFF, chat, integrações, pagamentos, board |
| **Fabricio** | Fabricio S. | Monólito (rides/users), infraestrutura, CI/CD, deploy, carga, documentação |
| **Alan** | Alan David | Entregas, fretes, mural, usuários/veículos, reservas e seus testes |
| **Qualidade (assistida)** | openCode + revisor humano | Suítes de teste, cobertura, mutação, E2E, observabilidade |
| **Gestão** | Papel de gestão do projeto | Kanban, prazos, riscos, comunicação, apresentação |

> A coluna **Gestão** não tem autoria de código identificável no Git (board e prazos ficam no GitHub Projects). O nome do responsável deve ser preenchido pela equipe na versão de entrega.

**Legenda RACI:** **R** = executa · **A** = aprova e responde (um por linha) · **C** = consultado · **I** = informado.

---

## 4. Propriedade dos serviços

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

---

## 5. Etapa 0 — Iniciação e gestão contínua

| Atividade | Pablo | Fabricio | Alan | Qualidade | Gestão |
|---|:---:|:---:|:---:|:---:|:---:|
| Criar repositórios, branches e proteção | C | **A/R** | C | I | I |
| Definir Git Flow e convenção de commits | C | **A/R** | C | I | I |
| Manter board Kanban e cronograma | C | C | C | I | **A/R** |
| Code review e aprovação de PRs | R | **A** | R | C | I |
| Gestão de riscos e plano de contingência | C | R | C | C | **A** |
| Status semanal e comunicação | I | I | I | I | **A/R** |

---

## 6. Etapa 1 — Planejamento e arquitetura de testes (1ª entrega)

### 6.1 Documentos e arquitetura

| Atividade | Pablo | Fabricio | Alan | Qualidade | Gestão |
|---|:---:|:---:|:---:|:---:|:---:|
| Documento de visão e requisitos | C | **A** | R | R | I |
| Diagramas C4 (contexto, containers, componentes) | C | **A** | C | R | I |
| Diagrama de casos de uso | C | **A** | R | C | I |
| Escopo de teste (in/out) | C | **A** | C | R | I |
| Pirâmide de testes e justificativa | C | **A** | C | R | I |

### 6.2 Ferramentas, critérios e casos

| Atividade | Pablo | Fabricio | Alan | Qualidade | Gestão |
|---|:---:|:---:|:---:|:---:|:---:|
| Selecionar stack de testes (Vitest, JUnit, Playwright, Locust, Stryker) | C | **A** | C | R | I |
| Definir infraestrutura de teste (Docker Compose, CI) | C | **A/R** | I | C | I |
| Critérios de entrada/saída por nível | C | **A** | C | R | I |
| Casos iniciais — autenticação/perfil | C | **A** | R | R | I |
| Casos iniciais — caronas/reservas | C | **A** | R | R | I |
| Casos iniciais — entregas/fretes | C | C | **A/R** | R | I |
| Casos iniciais — chat/front | **A** | C | C | R | I |
| Relatório de resultados parciais | I | **A** | C | R | I |

---

## 7. Etapa 2 — Desenvolvimento dos serviços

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

---

## 8. Etapa 3 — Execução, qualidade, carga e resiliência (2ª entrega)

### 8.1 Pirâmide e cobertura

| Atividade | Pablo | Fabricio | Alan | Qualidade | Gestão |
|---|:---:|:---:|:---:|:---:|:---:|
| Testes unitários/integração do monólito | C | **A** | R | R | I |
| Testes do chat | **A** | C | I | R | I |
| Testes do front | **A** | C | I | R | I |
| Relatório de cobertura (Vitest/JaCoCo) | C | **A** | R | R | I |
| E2E Playwright (desktop + mobile) | **A** | C | I | R | I |

### 8.2 Resiliência, carga e observabilidade

| Atividade | Pablo | Fabricio | Alan | Qualidade | Gestão |
|---|:---:|:---:|:---:|:---:|:---:|
| Testes de mensageria (AMQP, idempotência) | R | **A** | C | R | I |
| Simulação de falha, DLQ e reprocessamento | C | **A** | I | R | I |
| Testes de carga (Locust) | C | **A/R** | I | R | I |
| Comparativo 1 × N instâncias | C | **A** | I | R | I |
| Análise de gargalo no Grafana | C | **A** | I | R | I |
| Dashboards e alertas (Prometheus/Grafana) | C | **A** | I | R | I |

### 8.3 Métricas avançadas e governança

| Atividade | Pablo | Fabricio | Alan | Qualidade | Gestão |
|---|:---:|:---:|:---:|:---:|:---:|
| Teste de mutação (Stryker) | C | **A** | C | R | I |
| Análise dos mutantes sobreviventes | C | **A** | C | R | I |
| Quebra proposital + regressão | R | **A** | C | R | I |
| Pipeline consolidado (build, lint, testes, deploy) | C | **A/R** | I | R | I |
| Relatório de incidentes | R | **A** | R | R | I |
| Resumo de teste | C | **A** | C | R | I |
| Resumo executivo e custos/riscos | C | R | C | R | **A** |

---

## 9. Etapa 4 — Apresentação final

| Atividade | Pablo | Fabricio | Alan | Qualidade | Gestão |
|---|:---:|:---:|:---:|:---:|:---:|
| Roteiro e divisão da apresentação | R | R | R | C | **A** |
| Preparar e testar o ambiente de demonstração | R | **A/R** | I | C | I |
| Demonstrar o sistema (fluxos completos) | R | R | R | C | **A** |
| Apresentar métricas e relatórios | C | R | C | R | **A** |
| Arguição técnica | R | R | R | C | **A** |

---

## 10. Concentração de conhecimento (bus factor)

| Repositório | Distribuição dos commits | Risco |
|---|---|---|
| **FRONT-PWA** | Pablo **81,5%** (22/27), Qualidade 11,1%, Fabricio 7,4% | 🔴 Bus factor 1 no front |
| **MESSAGE-SERVICE** | Pablo **46,2%** (6/13), Qualidade 38,5%, Fabricio 15,4% | 🟠 Dependência de Pablo |
| **AVXAE-CORE-MONOLITH** | Alan **43,7%** (55/126), Fabricio 30,2%, Qualidade 14,3%, Pablo 11,9% | 🟢 Distribuído |
| **Qualidade (testes/observabilidade)** | openCode assina **26 commits** de testes/cobertura/mutação/observabilidade; Alan e Fabricio também assinam testes das suas áreas | 🔴 Conhecimento de tooling não distribuído |

> Excluindo merges, a distribuição fica mais equilibrada: Pablo 31,4%, Fabricio 24,0%, Alan 23,1%, Qualidade 21,5% — mas o **front** e a **camada de testes** continuam concentrados.

### 10.1 Mitigações recomendadas

1. **Pair programming** no front (Pablo + Alan) e na camada de testes (Qualidade + Fabricio).
2. **Code review obrigatório** em PRs de teste e de front, com checklist.
3. **Documentar** os runbooks de carga, DLQ e observabilidade (já parcialmente nos documentos 05, 06 e 12).
4. **Rodízio** na apresentação: cada integrante apresenta a área de outro.
5. **Nomear formalmente** o responsável de Gestão na coluna RACI.

---

## 11. Resumo por entregável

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

---

## 12. Log de decisões

| Data | Decisão | Justificativa | Quem aprovou |
|---|---|---|---|
| 11/10 | Monólito modular em Java/Spring | Reuso do domínio e integração com Keycloak | Fabricio |
| 15/10 | Kong como entrada única | JWT, CORS e roteamento centralizados | Fabricio |
| 06/11 | Chat em Bun/Fastify + Mongo | Baixa latência e modelo de documentos | Pablo |
| 05/10 | Front em Next.js + BFF | Uma origem no cliente e SSR | Pablo |
| 22/11 | Deploy AWS (ECR + EC2 + Compose) | Custo baixo e reprodutibilidade | Fabricio |
| 25/11 | Vitest no front/chat e Stryker na qualidade | Stack nativa TS e mutação acessível | Fabricio |
| 25/11 | Playwright para E2E | Velocidade, trace e dois viewports | Fabricio/Pablo |
| 29/11 | Entrega com ressalvas (INC-01/02/09) | Falhas são de teste, não de produção | Equipe |

---

## 13. Observações e lacunas

| Observação | Impacto | Ação |
|---|---|---|
| A coluna **Gestão** não tem autoria no Git | RACI incompleto nominalmente | Preencher o nome do responsável |
| Alan concentra 27 merges de PR | Volume alto de integração manual | Automatizar merge/checagens |
| `openCode` é autor de 26 commits | Rastreabilidade de autoria | Registrar o revisor humano em cada PR |
| Não há commits de board/Kanban | Difícil auditar planejamento | Exportar o board ou registrar no README |
| Front com bus factor 1 | Risco de continuidade | Pair programming e revisão |

---

## 14. Conclusão

A matriz mostra uma equipe **funcionalmente distribuída por domínio** — Pablo no front/chat, Fabricio no monólito/infra/CI, Alan em entregas/usuários — com uma **camada de qualidade transversal** apoiada por sessões assistidas. O projeto tem boa cobertura de responsabilidades, mas apresenta **dois pontos de concentração** (front e testes) que devem ser tratados com revisão cruzada e rodízio antes da entrega final.
