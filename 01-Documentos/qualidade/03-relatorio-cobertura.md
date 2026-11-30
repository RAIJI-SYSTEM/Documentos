# Relatório de Cobertura de Código — Raiji

**Documento:** 03 · **Data:** 29/11/2026 · **Branch:** `test/entrega-final`

---

## 1. Resumo

| Serviço | Ferramenta | Arquivos de teste | Testes | Linhas | Branches | Funções |
|---|---|---:|---:|---:|---:|---:|
| **FRONT-PWA** | Vitest 4 + V8 | 17 | **238** | **98,50%** | 92,01% | 94,68% |
| **MESSAGE-SERVICE** | Vitest 5 + V8 | 13 | **134** | **89,88%** | 88,16% | 90,55% |
| **`raiji-deliveries`** | JaCoCo | 11 classes + fixtures | **142** | **93,6%*** | 83,6%* | — |
| **`raiji-app/web`** | JaCoCo | 2 classes | **9** | **92,9%*** | 100%* | — |
| **`raiji-app` (IT/E2E)** | JUnit + Testcontainers | 24 classes | **155** | não se aplica | — | — |
| **`raiji-users` / `raiji-rides`** | JaCoCo (surefire) | 22 classes | **198** | não consolidado** | — | — |

\* medição JaCoCo via CLI registrada no relatório da entrega anterior (`Documentos/RELATORIO-TESTES.md`); a suíte foi reexecutada nesta entrega (142 testes, 1 falha — ver INC-01).
\** os módulos não têm gate de cobertura próprio; a cobertura consolidada depende do `raiji-app` (gate de 80%).

**Evidências:** [`evidencias/cobertura/front-vitest.log`](../evidencias/cobertura/front-vitest.log), [`evidencias/cobertura/chat-vitest.log`](../evidencias/cobertura/chat-vitest.log), `FRONT-PWA/coverage/`, `MESSAGE-SERVICE/coverage/`.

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

### 2.3 Thresholds

O `vitest.config.ts` exige **70%** de linhas/statements/funções e **65%** de branches. O resultado supera todos com folga.

### 2.4 Lacunas

- `src/app` (rotas Next) e `src/features` (telas) ficam **fora da cobertura unitária** por decisão de projeto: são exercitados pelo E2E e pelos testes de carga.
- Componentes com menor cobertura: `Carousel` (80,6%), `useIncrementalList` (69,2%), `useSession` (funções 50%).

### 2.5 Arquivos com menor cobertura (front)

| Arquivo | Linhas | Branches | Lacuna principal |
|---|---:|---:|---|
| `components/Carousel.tsx` | 80,6% | 64,3% | Navegação por teclado/swipe |
| `hooks/useIncrementalList.ts` | 69,2% | 42,9% | Fim de lista e erro |
| `hooks/useSession.ts` | 100% | 100% | Funções 50% (logout/refresh) |
| `components/AdSlot.tsx` | 100% | 88,9% | Fallback sem anúncio |
| `services/chat.ts` | 100% | 90% | Erros de rede |

> Cobertura medida em 29/11/2026 com `@vitest/coverage-v8`; relatório completo em `FRONT-PWA/coverage/index.html`.

---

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

### 3.3 Análise crítica

1. **`rabbitmq.ts` com 22%** é esperado: a cobertura unitária não abre conexão real com o broker (o `app.test` sobe o serviço *sem* RabbitMQ de propósito). O caminho real é validado pelos testes de mensageria com Locust/pika (documento 05) e pelo E2E de chat.
2. **`user.model.ts` com 0%** — o modelo é um resquício não utilizado (o modelo efetivo é `models/user.model.ts`); candidato a remoção.
3. **`app.ts` com branch 20%** — a composição condicional (broker opcional) é exercitada em dois cenários, mas não em todas as combinações.

### 3.4 Thresholds

O `vitest.config.ts` exige **70%** de linhas/statements/funções e **60%** de branches — atendido.

---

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

**Falhas por classe e causa:**

| Classe | Falhas | Causa raiz |
|---|---:|---|
| `DriverVerificationApiIT` | 6 | O fake de OCR não devolve o campo `validade`; o serviço rejeita a CNH |
| `ReservaE2EIT` | 5 | Cascata da mesma falha: motorista nunca fica `APPROVED` |
| `StripeRefundApiIT` | 2 | O fake de estorno não registra a chamada (`CALLS` vazio) |
| `ApiCatalogIT` | 1 | `POST /api/users/me/driver` responde 409 (CNH não aprovada) |
| **Total** | **14** | 12 por stub de CNH; 2 por stub de Stripe |

**Diagnóstico:** nenhuma falha é de código de produção; são **stubs de teste desatualizados** em relação às regras atuais (validade obrigatória da CNH e auditoria de estorno). Estão registradas como INC-02 e INC-09.

Evidência: [`evidencias/java-it/it-full.log`](../evidencias/java-it/it-full.log).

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

**Thresholds que reprovam o build:** JaCoCo 80% (`raiji-app`), Vitest front 70/65, Vitest chat 70/60.

---

## 6. Conclusão

- A cobertura **atende ou supera** todos os limites definidos no plano.
- O número alto do front reflete uma suíte madura de serviços/utils; as telas são cobertas por E2E.
- O chat tem boa cobertura de domínio; a camada de infraestrutura AMQP é coberta por testes de integração reais (mensageria), não por unitários.
- **Cobertura não é suficiência**: o documento 07 (mutação) mostra onde a suíte executa linha sem detectar defeito.
