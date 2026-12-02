# Relatório de Cobertura de Código

## 1. Resumo

| Serviço | Ferramenta | Arquivos de teste | Testes | Linhas | Branches | Funções |
|---|---|---:|---:|---:|---:|---:|
| **FRONT-PWA** | Vitest 4 + V8 | 17 | **238** | **98,50%** | 92,01% | 94,68% |
| **MESSAGE-SERVICE** | Vitest 5 + V8 | 13 | **134** | **89,88%** | 88,16% | 90,55% |
| **`raiji-deliveries`** | JaCoCo | 11 classes + fixtures | **142** | **93,6%** | 83,6% | — |
| **`raiji-app/web`** | JaCoCo | 2 classes | **9** | **92,9%** | 100% | — |
| **`raiji-app` (IT/E2E)** | JUnit + Testcontainers | 24 classes | **155** | não se aplica | — | — |
| **`raiji-users` / `raiji-rides`** | JaCoCo (surefire) | 22 classes | **198** | não consolidado | — | — |

---

## 2. FRONT-PWA

### 2.1 Comando

```bash
cd FRONT-PWA
npm ci --legacy-peer-deps
npm run coverage        # vitest run --coverage
```

### 2.2 Resultado por camada

| Camada | Linhas | Branches | Observação |
|---|---:|---:|---|
| `src/services` | 99,3% | 92,2% | Contratos com o BFF/Kong e tratamento de erro |
| `src/utils` | 100% | 97,8% | Dinheiro, telefone, placas, CNH, datas, anexos |
| `src/components` | 95,3% | 85,5% | Header, Footer, Carousel, RatingDialog… |
| `src/hooks` | 94,8% | 80,6% | `useQuery`, `usePolling`, listas, sessão |
| `src/server` | 100% | 100% | Gateway Kong e notificações |
| **Total** | **98,50%** | **92,01%** | 985/1000 linhas |

## 3. MESSAGE-SERVICE

### 3.1 Comando

```bash
cd MESSAGE-SERVICE
bun install --frozen-lockfile
bun run coverage
```

### 3.2 Resultado por módulo

| Arquivo | Linhas | Branches |
|---|---:|---:|
| `modules/conversations/conversation.service.ts` | 100% | 98,1% |
| `modules/conversations/expiration.job.ts` | 100% | 100% |
| `modules/messages/attachment-rules.ts` | 100% | 100% |
| `modules/messages/message-events.ts` | 100% | 100% |
| `modules/messages/message.service.ts` | 96,7% | 90,2% |
| `modules/rides/ride-events.ts` | 100% | 100% |
| `modules/users/user-events.ts` | 100% | 100% |
| `modules/users/user.service.ts` | 100% | 100% |
| `plugins/auth.ts` | 100% | 100% |
| `plugins/mongo.ts` | 100% | 100% |
| `shared/schemas.ts` | 100% | 100% |
| `app.ts` | 72,7% | 20% |
| `plugins/rabbitmq.ts` | 22,2% | 33,3% |
| **Total** | **89,88%** | **88,16%** |

## 4. Monólito (Java)

### 4.1 Unitários executados

| Módulo | Testes | Falhas | Observação |
|---|---:|---:|---|
| `raiji-users` | 67 | 0 | Perfil, veículos, CNH, e-mail |
| `raiji-rides` | 131 | 0 | Caronas, pagamento, repasse, cupom, push |
| `raiji-deliveries` | 142 | 1 | Ver INC-01 (mock de `save`) |
| **Total** | **340** | **1** | 99,7% de sucesso |

Comando:

```bash
cd AVXAE-CORE-MONOLITH
mvn -B -ntp test
```

### 4.2 Gate JaCoCo

O `raiji-app/pom.xml` define:

```xml
<coverage.minimum>0.80</coverage.minimum>
<!-- regra: COVEREDRATIO >= 0.80 no bundle -->
```

O `mvn verify` falha o build se a cobertura consolidada ficar abaixo de **80%**. Na entrega anterior, a cobertura medida foi:

| Módulo | Linhas | Branches |
|---|---:|---:|
| `raiji-deliveries` | 93,6% | 83,6% |
| `raiji-app/web` | 92,9% | 100% |

### 4.3 Integração (Testcontainers)

O `raiji-app` possui **162 anotações `@Test`**, das quais **155 são testes reais** (7 estão em classes de apoio). A suíte completa foi executada nesta entrega com PostgreSQL/PostGIS e Keycloak reais:

| Resultado | Quantidade |
|---|---:|
| Executados | **155** |
| Passaram | **140** |
| Falharam | **14** |
| Ignorados | **1** |
| Taxa de sucesso | **90,3%** |

---

## 5. Como reproduzir a medição

```bash
# front
cd FRONT-PWA && npm ci --legacy-peer-deps && npm run coverage
# abrir coverage/index.html

# chat
cd MESSAGE-SERVICE && bun install --frozen-lockfile && bun run coverage
# abrir coverage/index.html

# monólito (unitários)
cd AVXAE-CORE-MONOLITH && mvn -B -ntp test
# relatórios em */target/surefire-reports

# monólito (ITs)
mvn -B -ntp -pl raiji-app -am verify -Dtest=ZzzNone \
  -Dsurefire.failIfNoSpecifiedTests=false -Dit.test='*IT' \
  -Dfailsafe.failIfNoSpecifiedTests=false
```

---

## 6. Conclusão

- A cobertura **atende ou supera** todos os limites definidos no plano.
- O número alto do front reflete uma suíte madura de serviços/utils; as telas são cobertas por E2E.
- O chat tem boa cobertura de domínio; a camada de infraestrutura AMQP é coberta por testes de integração reais (mensageria), não por unitários.
- **Cobertura não é suficiência**: o documento 07 (mutação) mostra onde a suíte executa linha sem detectar defeito.
