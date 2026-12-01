# Resumo Geral dos Documentos do Projeto — Raiji

**Data:** 30/11/2026
**Objetivo:** consolidar, em um único resumo, o conteúdo de todos os documentos existentes sobre o projeto, com números-chave, mapa de arquivos e pendências.

---

## 1. Visão geral do projeto

O **Raiji** é uma plataforma de **caronas e entregas** composta por três repositórios:

| Repositório | Papel | Stack principal |
|---|---|---|
| `AVXAE-CORE-MONOLITH` | Usuários, caronas, reservas, entregas, pagamentos, repasses | Java 21 · Spring Boot 3.5 · PostgreSQL/PostGIS · Keycloak · RabbitMQ |
| `MESSAGE-SERVICE` | Chat, grupos de carona, mensagens e anexos | Bun · Fastify 5 · MongoDB · S3 · RabbitMQ |
| `FRONT-PWA` | Web/PWA/Android, BFF e login OIDC | Next.js 16 · React 19 · MUI · Capacitor · Playwright |

**Infraestrutura:** Kong (entrada única), Keycloak (identidade), PostgreSQL/PostGIS, MongoDB, RabbitMQ, S3/RustFS, Prometheus/Grafana.

---

## 2. Mapa da documentação

| Conjunto | Quantidade | Conteúdo |
|---|---:|---|
| `Documentos/qualidade/` | **21 documentos** + índice | Plano, casos, cobertura, E2E, mensageria, carga, mutação, regressão, incidentes, resumos, CI/CD, custos, RACI, avaliação, visão/requisitos, técnicas, 1×N, gargalos, governança |
| `Documentos/evidencias/` | **27 arquivos** | Logs, HTML/JSON/XML de testes, mutação, E2E, DLQ, carga, CI |
| `Documentos/Modelo-C4/` | **38 `.drawio`** + análise | Arquitetura C4 (contexto, containers, componentes, código, dinâmicas, implantação) |
| `Documentos/Modelo-C4-Mermaid/` | HTML navegável | Mesmo modelo C4 em páginas HTML/Mermaid |
| `Documentos/Diagramas-Sequencia/` | **31 `.mmd`** + HTML | Sequências dos fluxos principais |
| `Documentos/Modelo-Dados/` | **4 `.mmd`** + HTML | ER PostgreSQL, MongoDB/Keycloak/S3 |
| `projetos/` | **29 `.drawio`** | Modelo C4 completo + análise geral |
| `projetos/07-casos-de-uso/` | **42 casos** | Diagramas PlantUML/Mermaid + catálogo |
| `Documentos/RELATORIO-TESTES.md` | 1 relatório | Primeira rodada de qualidade (cobertura, mensageria, escala, observabilidade) |

---

## 3. Resumo dos 21 documentos de qualidade

| # | Documento | Resumo |
|---|---|---|
| 01 | Plano de Teste | Escopo, pirâmide, ferramentas, critérios de entrada/saída, ambientes, cronograma, riscos e matriz de rastreabilidade |
| 02 | Casos de Teste | Casos derivados das histórias, com IDs, pré-condições, passos, resultados esperados e status |
| 03 | Cobertura | Front 98,5%, chat 89,9%, deliveries 93,6%; 155 ITs (140 passam) |
| 04 | E2E | Playwright: 13 cenários × 2 dispositivos = 26/26, login, navegação, chat e validações |
| 05 | Mensageria/Resiliência | Consumidor parado retém mensagem; payload inválido vai para DLQ; reprocessamento comprovado |
| 06 | Carga/Desempenho | Locust: 1×N, latência, saturação, gargalo e recomendações |
| 07 | Mutação | Stryker: front 79,44%, chat 86,84%; 72 e 10 sobreviventes analisados |
| 08 | Regressão | Quebra proposital: 5/134 falhas = 3,73%; reversão para 134/134 |
| 09 | Incidentes | 9 incidentes (0 críticos), severidade, causa, ação e status |
| 10 | Resumo de Teste | 893 execuções; 877 sucessos; 15 falhas; 1 ignorado; 98,32% |
| 11 | Resumo Executivo | Scorecard, conquistas, riscos e próximos passos para a banca |
| 12 | CI/CD | Pipeline do monólito, chat e front; deploy, smoke, guardian e rollback |
| 13 | Custos e Riscos | ~US$ 39–43/mês; análise de riscos e contingência |
| 14 | RACI | 50 atividades; papéis por etapa, inferidos dos commits |
| 15 | Resultados Parciais/Lições/Demo | Evolução, lições aprendidas, roteiro de demonstração e perguntas da banca |
| 16 | Avaliação Técnica | Notas por dimensão (média 4,1) e backlog priorizado |
| 17 | Visão/Requisitos/Arquitetura | Atores, RF/RN, casos de uso e arquitetura consolidados |
| 18 | Técnicas por Nível | Partição, valor-limite, tabela de decisão, integração, mensageria, E2E, carga, mutação |
| 19 | Comparativo 1×N | 321 → 632 → 1.225 req/s; eficiência 1,00/0,98/0,95 |
| 20 | Gargalos Grafana | CPU, memória e latência; gargalo no gerador de carga, não no chat |
| 21 | Governança/Git Flow/Kanban | Commits por integrante, PRs, branches, Kanban e convenções |

---

## 4. Resumo dos documentos de arquitetura e diagramas

| Documento | O que mostra |
|---|---|
| C4 — Contexto | Usuários, sistemas externos e fronteiras do Raiji |
| C4 — Containers | PWA/BFF, Kong, monólito, chat, Keycloak, bancos, broker, S3 |
| C4 — Componentes | Módulos Maven, componentes do chat, BFF e listener do Keycloak |
| C4 — Código | Agregados de carona, encomenda, mural/frete, chat, usuários/empresas, banco e estados |
| C4 — Dinâmicas | 9 sequências: login, reserva, pagamento, chat, encomenda, push, CNH, repasse, usuário |
| C4 — Implantação | Docker local, AWS (EC2/ECR) e pipeline CI/CD |
| Modelo de dados | ER PostgreSQL (caronas/dinheiro e empresas/entregas), MongoDB/Keycloak/S3 |
| Casos de uso | 42 casos em 6 módulos, atores, herança, sistemas externos e catálogo |
| Diagramas de sequência | 31 fluxos detalhados entre os componentes |

---

## 5. Números-chave

| Indicador | Resultado |
|---|---:|
| Execuções automatizadas | **893** |
| Sucessos | **877** |
| Falhas | **15** (todas de teste/ambiente) |
| Ignorados | **1** |
| Taxa de sucesso | **98,32%** (excluindo 1 ignorado) |
| Cobertura de linhas — front / chat | **98,5% / 89,9%** |
| Cobertura — deliveries | **93,6%** |
| Mutação — front / chat | **79,44% / 86,84%** |
| Regressão | **5/134 = 3,73%** |
| E2E | **26/26** (desktop + mobile) |
| Carga 1×N (moderada) | **321 → 632 → 1.225 req/s** |
| Mensageria | **202 amostras, 0 falhas**; DLQ e reprocessamento |
| Commits | **166** (121 sem merges) |
| Custo estimado | **US$ 39–43/mês** |

---

## 6. Principais riscos e pendências

| Item | Situação |
|---|---|
| 15 falhas de teste (INC-01/02/09) | Stubs de CNH/Stripe e mock de `save`; não são defeitos de produção |
| Mutação do front 79,44% | 0,56 p.p. abaixo da meta de 80%; ações mapeadas |
| E2E em produção | Executado em ambiente local completo; suite aceita `E2E_BASE_URL` |
| Board Kanban | Modelo documentado; falta export/print do board |
| Outbox | Risco arquitetural alto; evento pode ser perdido se o broker cair |
| Front/chat no deploy | Fora do compose AWS; correção recomendada (INC-07) |
| TLS/SSH/segredos | Pendências de segurança para produção real |

---

## 7. Conclusão

A documentação do Raiji cobre **planejamento, arquitetura, execução, evidências, qualidade, gestão e operação**. Os artefatos estão organizados em `Documentos/qualidade/` (21 documentos), `Documentos/evidencias/` (27 evidências) e nos modelos C4, dados, sequência e casos de uso.

O projeto entrega **893 execuções automatizadas**, **98,32% de sucesso**, resiliência comprovada (DLQ/reprocessamento), curva 1×N medida e pipeline com deploy/rollback. As pendências são **conhecidas, localizadas e com plano de correção** — condição adequada para a apresentação final.
