# Técnicas de Teste por Nível — Raiji

**Documento:** 18 · **Data:** 30/11/2026
**Objetivo:** detalhar as técnicas aplicadas em cada nível, os critérios de seleção dos dados e os exemplos reais do projeto.

---

## 1. Unitário

| Técnica | Como foi aplicada | Exemplo real |
|---|---|---|
| **Partição de equivalência** | Uma entrada representativa de cada classe válida/inválida | MIME de imagem, documento e áudio vs. SVG/HTML (`attachment-rules`) |
| **Valor-limite** | Abaixo, no limite e acima | Anexo de 9,9 / 10 / 10,1 MB; assentos = capacidade (`CapacityLockApiIT`) |
| **Tabela de decisão** | Uma combinação por regra | `CnhDecision`: válida, vencida, suspensa, nome divergente, fonte indisponível |
| **Teste de exceção** | Entrada nula, vazia, tipo errado, formato inválido | `ZodError`, `ResponseStatusException`, 409/415 |
| **Teste de estado** | Transições válidas e inválidas | Carona `PLANNED → IN_PROGRESS → FINISHED`; encomenda `PAID → PICKED_UP → DELIVERED` |

**Critério de dados:** menor conjunto que exercita a regra; valores de fronteira explícitos; nenhuma dependência de rede/banco.

**Ferramentas:** JUnit 5 + Mockito + AssertJ (Java), Vitest (TS).

---

## 2. Integração

| Técnica | Como foi aplicada | Exemplo real |
|---|---|---|
| **Caixa-preta sobre API** | Entrada → status + corpo + efeito no banco | `POST /api/rides` → 201 + `PLANNED` + vaga criada |
| **Contrato de resposta** | Campos obrigatórios e formato | `/api/me` com `sub`, `email`, `realmRoles` |
| **Idempotência** | Repetir a operação e comparar estado | `user.created` repetido; `PUT /account-type` |
| **Isolamento de acesso** | Usuário B tenta acessar recurso de A | Conversa de terceiro → 404; veículo de outro → 403 |
| **Estado do banco** | Asserção no repositório após a chamada | Reserva criada, vaga decrementada, auditoria registrada |
| **Testcontainers** | Infra real e efêmera | PostgreSQL/PostGIS + Keycloak reais (`raiji-app`) |

**Critério de dados:** criar o agregado mínimo + um ator de outro tenant/usuário para provar isolamento; massa criada e destruída por execução.

**Ferramentas:** RestAssured + Testcontainers (Java), Fastify `inject` + MongoDB Memory Server (chat), MSW/fixtures (front).

---

## 3. Mensageria e resiliência

| Técnica | Como foi aplicada | Exemplo real |
|---|---|---|
| **Injeção de payload inválido** | JSON malformado ou campo obrigatório ausente | `user.created` sem `userId` → DLQ |
| **Indisponibilidade do consumidor** | Parar o chat e publicar evento | Fila retém a mensagem; ao religar, processa |
| **Reentrega / retry** | Falha transitória (Mongo fora) | `nack(requeue=true)` após 5 s |
| **DLQ** | Evento inválido vai para `<fila>.dlq` | `chat.user-events.dlq` |
| **Reprocessamento** | Drenar DLQ, corrigir e republicar | Usuário criado, DLQ zerada |
| **Idempotência de evento** | Repetir o mesmo evento | `user.created` e `ride.*` idempotentes |

**Critério de dados:** payload válido, sem campo obrigatório, com tipo errado e reentrega; usar um `userId`/`rideId` que não colida com a massa.

**Ferramentas:** Locust + pika, RabbitMQ Management API, `rabbitmqctl`.

---

## 4. Sistema / E2E

| Técnica | Como foi aplicada | Exemplo real |
|---|---|---|
| **Fluxo do usuário** | Jornada real no navegador | Login OIDC → homepage → chat → mensagem |
| **Smoke de rotas** | Percorrer rotas e coletar erros de console | 9 rotas, 0 erro |
| **Dois viewports** | Desktop + mobile | Chrome + Pixel 7 |
| **Validação de formulário** | Submeter sem dados e verificar bloqueio | Nova viagem/encomenda sem rota |
| **Sessão e autorização** | Acessar rota protegida sem/login | `/perfil` → `/login`; logout limpa sessão |

**Critério de dados:** massa semeada estável; usuário `teste`; nenhum dado sensível real; `E2E_BASE_URL` parametrizável.

**Ferramenta:** Playwright.

---

## 5. Carga e desempenho

| Técnica | Como foi aplicada | Exemplo real |
|---|---|---|
| **Carga fechada** | N usuários fixos com espera | 50 usuários/instância, 50–200 ms |
| **Saturação** | Sem espera, até o limite | 100 usuários/instância, 0–5 ms |
| **Comparação 1×N** | Mesma carga com 1, 2 e 4 réplicas | 321 → 632 → 1.225 req/s |
| **Locust distribuído** | 8 processos para vencer o gerador | 12.390 → 11.470 → 11.283 req/s |

**Critério de dados:** massa sintética (50 passageiros + 20 motoristas), requisições idempotentes/descartáveis.

**Ferramenta:** Locust (+ pika para AMQP).

---

## 6. Mutação e regressão

| Técnica | Como foi aplicada | Exemplo real |
|---|---|---|
| **Mutação** | Operadores de literal, condicional, aritmético e regex | `>` → `>=`, remoção de `^`/`$` |
| **Escore** | `mortos / (mortos + sobreviventes)` | Front 79,44%; chat 86,84% |
| **Quebra controlada** | Alterar regra e medir detecção | Limite 10 → 20 MB + SVG permitido |
| **Regressão** | Rodar suíte completa e medir falhas | 5/134 = 3,73% |

**Critério de dados:** código de regra pura (sem I/O) para mutação; quebra realista para regressão.

**Ferramentas:** StrykerJS, Vitest.

---

## 7. Critérios de seleção dos dados (resumo)

| Técnica | Critério |
|---|---|
| Partição de equivalência | Uma entrada por classe válida e inválida |
| Valor-limite | Limite − 1, limite, limite + 1 |
| Tabela de decisão | Uma combinação por regra, incluindo impossíveis |
| Exceção | Nulo, vazio, tipo errado, formato inválido |
| Integração | Agregado mínimo + ator de outro tenant |
| Mensageria | Válido, incompleto, tipo errado, reentrega |
| E2E | Massa semeada estável, sem dado real |
| Carga | Massa sintética dimensionada |
| Mutação | Código puro, sem I/O |

---

## 8. Rastreabilidade

| Nível | Onde está |
|---|---|
| Unitário | `*/src/test`, `test/unit` |
| Integração | `raiji-app/src/test/java/com/raiji/it`, `test/integration` |
| Mensageria | `load-tests/messaging_locustfile.py`, `test/integration/*-events` |
| E2E | `FRONT-PWA/e2e/tests` |
| Carga | `*/load-tests` |
| Mutação | `stryker.conf.json` |
| Regressão | `Documentos/qualidade/08-relatorio-regressao.md` |

> Este documento complementa o Plano de Teste (01) e os Casos de Teste (02).
