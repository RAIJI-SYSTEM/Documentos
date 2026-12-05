# Relatório de Cobertura de Código

## 1. Resumo

Cobertura por serviço:

| Serviço | Ferramenta | Arquivos de teste | Testes | Linhas | Branches |
|---|---|---:|---:|---:|---:|
| **FRONT-PWA** | Vitest 4 + V8 | 23 | **293** | **94,40%** | 91,14% |
| **MESSAGE-SERVICE** | Vitest 5 + V8 | 26 | **244** | **94,99%** | 89,73% |
| **`raiji-deliveries`** | JaCoCo | 11 classes + fixtures | **132** | **85,44%** | 61,84% |
| **`raiji-app/web`** | JaCoCo | 2 classes | **12** | **100%** | 100% |
| **`raiji-app` (IT/E2E)** | JUnit + Testcontainers | 24 classes | **156** | não se aplica | — |
| **`raiji-users` / `raiji-rides`** | JaCoCo (surefire) | 30 classes | **227** | não consolidado | — |

---

## 2. FRONT-PWA

### 2.1 Resultado por camada

| Camada | Linhas | Branches | Observação |
|---|---:|---:|---|
| `src/services` | 92,4% | 90,1% | Contratos com o BFF/Kong e tratamento de erro |
| `src/utils` | 99,4% | 97,8% | Dinheiro, telefone, placas, CNH, datas, anexos |
| `src/components` | 89,9% | 81,5% | Header, Footer, Carousel, RatingDialog… |
| `src/hooks` | 100% | 93,5% | `useQuery`, `usePolling`, listas, sessão |
| `src/server` | 100% | 98,2% | Gateway Kong e notificações |
| **Total** | **94,40%** | **91,14%** | 1030/1091 linhas |

## 3. MESSAGE-SERVICE

### 3.1 Resultado por módulo

| Arquivo | Linhas | Branches |
|---|---:|---:|
| `modules/conversations/conversation.service.ts` | 100% | 98,1% |
| `modules/conversations/expiration.job.ts` | 100% | 100% |
| `modules/messages/attachment-rules.ts` | 100% | 100% |
| `modules/messages/message-events.ts` | 100% | 100% |
| `modules/messages/message.service.ts` | 96,7% | 91,8% |
| `modules/rides/ride-events.ts` | 100% | 100% |
| `modules/users/user-events.ts` | 100% | 100% |
| `modules/users/user.service.ts` | 100% | 100% |
| `plugins/auth.ts` | 100% | 100% |
| `plugins/mongo.ts` | 100% | 100% |
| `shared/schemas.ts` | 100% | 100% |
| `app.ts` | 100% | 100% |
| `plugins/rabbitmq.ts` | 74,8% | 73,2% |
| **Total** | **94,99%** | **89,73%** |

## 4. Monólito (Java)

### 4.1 Unitários executados

| Módulo | Testes | Falhas | Observação |
|---|---:|---:|---|
| `raiji-users` | 77 | 0 | Perfil, veículos, CNH, e-mail |
| `raiji-rides` | 150 | 0 | Caronas, pagamento, repasse, cupom, push |
| `raiji-deliveries` | 132 | 0 | Sem falhas nesta execução (ver INC-01) |
| **Total** | **359** | **0** | 100% de sucesso |

### 4.2 Integração (Testcontainers)

O `raiji-app` possui **162 anotações `@Test`**, das quais **155 são testes reais** (7 estão em classes de apoio). A suíte completa foi executada nesta entrega com PostgreSQL/PostGIS e Keycloak reais:

| Resultado | Quantidade |
|---|---:|
| Executados | **156** |
| Passaram | **155** |
| Falharam | **0** |
| Ignorados | **1** |
| Taxa de sucesso | **99,4%** |

---

## 5. Conclusão

- A cobertura **atende ou supera** os limites do plano, **exceto** a meta de 80% no monólito: a cobertura agregada é de 78,20% (gate atual de 78%).
- O número alto do front reflete uma suíte madura de serviços/utils; as telas são cobertas por E2E.
- O chat tem boa cobertura de domínio; a camada de infraestrutura AMQP é coberta por testes de integração reais (mensageria), não por unitários.
- **Cobertura não é suficiência**: o documento 07 (mutação) mostra onde a suíte executa linha sem detectar defeito.
