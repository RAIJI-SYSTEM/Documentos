# Técnicas de Teste por Nível

## 1. Unitário

| Técnica | Como foi aplicada |
|---|---|
| **Partição de equivalência** | Uma entrada representativa de cada classe válida/inválida |
| **Valor-limite** | Abaixo, no limite e acima |
| **Tabela de decisão** | Uma combinação por regra |
| **Teste de exceção** | Entrada nula, vazia, tipo errado, formato inválido |
| **Teste de estado** | Transições válidas e inválidas |

**Critério de dados:** menor conjunto que exercita a regra; valores de fronteira explícitos; nenhuma dependência de rede/banco.

**Ferramentas:** JUnit 5 + Mockito + AssertJ (Java), Vitest (TS).

---

## 2. Integração

| Técnica | Como foi aplicada |
|---|---|
| **Caixa-preta sobre API** | Entrada → status + corpo + efeito no banco |
| **Contrato de resposta** | Campos obrigatórios e formato |
| **Idempotência** | Repetir a operação e comparar estado |
| **Isolamento de acesso** | Usuário B tenta acessar recurso de A |
| **Estado do banco** | Asserção no repositório após a chamada |
| **Testcontainers** | Infra real e efêmera |

**Critério de dados:** criar o agregado mínimo + um ator de outro tenant/usuário para provar isolamento; massa criada e destruída por execução.

**Ferramentas:** RestAssured + Testcontainers (Java), Fastify `inject` + MongoDB Memory Server (chat), MSW/fixtures (front).

---

## 3. Mensageria e resiliência

| Técnica | Como foi aplicada |
|---|---|
| **Injeção de payload inválido** | JSON malformado ou campo obrigatório ausente |
| **Indisponibilidade do consumidor** | Parar o chat e publicar evento |
| **Reentrega / retry** | Falha transitória (Mongo fora) |
| **DLQ** | Evento inválido vai para `<fila>.dlq` |
| **Reprocessamento** | Drenar DLQ, corrigir e republicar |
| **Idempotência de evento** | Repetir o mesmo evento |

**Critério de dados:** payload válido, sem campo obrigatório, com tipo errado e reentrega; usar um `userId`/`rideId` que não colida com a massa.

**Ferramentas:** Locust + pika, RabbitMQ Management API, `rabbitmqctl`.

---

## 4. Sistema / E2E

| Técnica | Como foi aplicada |
|---|---|
| **Fluxo do usuário** | Jornada real no navegador |
| **Smoke de rotas** | Percorrer rotas e coletar erros de console |
| **Dois viewports** | Desktop + mobile |
| **Validação de formulário** | Submeter sem dados e verificar bloqueio |
| **Sessão e autorização** | Acessar rota protegida sem/login |

**Critério de dados:** massa semeada estável; usuário `teste`; nenhum dado sensível real; `E2E_BASE_URL` parametrizável.

**Ferramenta:** Playwright.

---

## 5. Carga e desempenho

| Técnica | Como foi aplicada |
|---|---|
| **Carga fechada** | N usuários fixos com espera |
| **Saturação** | Sem espera, até o limite |
| **Comparação 1×N** | Mesma carga com 1, 2 e 4 réplicas |
| **Locust distribuído** | 8 processos para vencer o gerador |

**Critério de dados:** massa sintética (50 passageiros + 20 motoristas), requisições idempotentes/descartáveis.

**Ferramenta:** Locust (+ pika para AMQP).

---

## 6. Mutação e regressão

| Técnica | Como foi aplicada |
|---|---|
| **Mutação** | Operadores de literal, condicional, aritmético e regex |
| **Escore** | `mortos / (mortos + sobreviventes)` |
| **Quebra controlada** | Alterar regra e medir detecção |
| **Regressão** | Rodar suíte completa e medir falhas |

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
