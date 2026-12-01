# Relatório Técnico de Testes e Observabilidade — Projeto Raiji

**Autoria:** equipe de desenvolvimento (sessão de implementação assistida)  
**Data:** 26/11/2026  
**Repositórios:** AVXAE-CORE-MONOLITH, MESSAGE-SERVICE, FRONT-PWA  
**Branches entregues:** `test/coverage-vitest-jacoco`, `test/mensageria-locust`, `test/perf-escalabilidade`  
**Público-alvo:** professores avaliadores e integrantes do projeto

---

## 1. Sumário executivo

Este trabalho adicionou ao projeto Raiji uma **estratégia de qualidade em quatro camadas**, sem alterar o código de produção:

1. **Cobertura de código** com Vitest (TypeScript) e JaCoCo (Java), cobrindo regras de negócio, serviços, rotas, componentes e módulos que estavam sem testes.
2. **Testes de mensageria** com Locust + AMQP (`pika`), validando o contrato de eventos entre Keycloak, monólito e microsserviço de chat.
3. **Testes de escalabilidade** com Locust, comparando 1 × N instâncias e calculando eficiência de escala.
4. **Observabilidade** com Prometheus + Grafana + `node-exporter` + um exporter próprio, centralizando métricas de serviços, containers, bancos, filas e host.

Resultados principais:

| Indicador | Resultado |
|---|---|
| Testes unitários/integração executados | **523** — soma das suítes por branch (134 chat + 238 front + 142 deliveries + 9 app web) |
| Cobertura de linhas — MESSAGE-SERVICE | **89,88%** |
| Cobertura de linhas — FRONT-PWA | **98,50%** |
| Cobertura de linhas — `raiji-deliveries` | **93,6%** (antes: 0 testes; medido via JaCoCo CLI) |
| Comparativo 1×N (chat) | **313,6 → 633,0 → 1.212,8 req/s** (N=1/2/4), 0 falhas |
| Eficiência de escala | **1,00 / 1,01 / 0,97** |
| Mensageria | 202 amostras nas execuções de validação (132 chat + 70 monólito), **0 falhas** |
| Serviços observados | **5** (monólito, chat, front, Kong, Keycloak) |

Nenhum arquivo `.env` real foi versionado — apenas `.env.example`.

---

## 2. Contexto e problema

O Raiji é um sistema distribuído com três repositórios que conversam por HTTP (via Kong) e por eventos (RabbitMQ):

- **AVXAE-CORE-MONOLITH** (Java/Spring Boot): domínio de caronas, usuários, entregas, pagamentos e notificações.
- **MESSAGE-SERVICE** (Bun/Fastify/TypeScript): chat, anexos em S3, grupos de carona e consumo de eventos.
- **FRONT-PWA** (Next.js/React): PWA, BFF para o Kong e experiência do usuário.

Antes deste trabalho, a qualidade era desigual:

- o chat e o front **não tinham suíte automatizada**;
- o módulo `raiji-deliveries` tinha **zero testes** para 38 classes;
- o monólito só expunha `health` do Actuator; não havia métricas, histórico ou dashboards;
- não havia **prova de capacidade** (1 × N) nem explicação objetiva de gargalos.

O problema, portanto, não era apenas “faltar teste”: era **faltar evidência** de que o sistema funciona, escala e pode ser operado.

---

## 3. Objetivos

1. Garantir **regressão zero** nas regras críticas (autenticação, encomendas, pagamentos, chat, anexos).
2. Validar **contratos** entre serviços (HTTP e eventos AMQP).
3. Medir **capacidade e escalabilidade** com carga controlada.
4. Tornar o sistema **observável** (métricas, dashboards, alertas, causa raiz).
5. Manter **reprodutibilidade** (containers, seeds, scripts e documentação).
6. **Não alterar** o código de produção — apenas adicionar testes, ferramentas e configuração.

---

## 4. Estratégia adotada

A pirâmide, as camadas e a justificativa da stack estão no **Plano de Teste
(documento 01, seções 4 e 5)**. Esta seção registra apenas o que era específico da
primeira rodada.

### 4.1 Pirâmide de testes

```
                 ┌──────────────────────────┐
                 │  E2E / Testcontainers    │  (já existente; executado)
                 │  Keycloak + PostGIS      │
                 ├──────────────────────────┤
                 │  Integração              │  rotas + banco em memória
                 │  (Fastify inject /      │  MongoDB Memory Server
                 │   JaCoCo + Mockito)      │
                 ├──────────────────────────┤
                 │  Unitários               │  regras puras, validações
                 └──────────────────────────┘
        + Camadas transversais: mensageria, carga, observabilidade
```

### 4.2 Separação por branches

| Branch | Conteúdo | Motivo |
|---|---|---|
| `test/coverage-vitest-jacoco` | testes de cobertura | permite rodar cobertura isolada, sem infraestrutura |
| `test/mensageria-locust` | testes AMQP | depende de RabbitMQ e dos serviços no ar |
| `test/perf-escalabilidade` | escala 1×N + observabilidade | depende de containers/metricas |

> Em AVXAE e MESSAGE-SERVICE a branch de performance nasceu da branch de mensageria, por isso **não contém** os testes de cobertura. No FRONT-PWA a branch de performance nasceu da cobertura e contém ambas. Essa separação evita misturar pré-requisitos (banco em memória × Rabbit real × containers). **Os 523 testes não rodam juntos em uma única branch**: 134+142+9 estão na branch de cobertura; 238 do front estão na cobertura e também na perf do front.

---

## 5. Arquitetura e fluxos cobertos

```
PWA (Next.js) ── BFF /api/raiji · /api/chat ──► Kong :8000
   │                                              │
   │                                   ┌──────────┼───────────┐
   ▼                                   ▼          ▼           ▼
Keycloak (OIDC)                    Monólito     Chat        RustFS/S3
                                   (Postgres)   (Mongo)
                                       │           │
                                       └─ RabbitMQ ┘
                              raiji.users · raiji.rides · raiji.chat
```

Fluxos testados/validados:

1. **Autenticação**: PWA → Keycloak (PKCE) → tokens; chat e monólito validam JWT.
2. **API**: PWA/BFF → Kong → monólito → Postgres.
3. **Chat**: PWA/BFF → Kong → chat → Mongo + S3 (links assinados).
4. **Eventos**:
   - Keycloak publica `user.created/deleted` → chat cria/remove usuário;
   - monólito publica `ride.*` → chat cria/atualiza grupos;
   - chat publica `message.created` → monólito envia push (FCM).
5. **Operação**: `probe-exporter` → Prometheus → Grafana → alertas.

---

## 6. Stack tecnológico — o que cada tecnologia é e o que faz no projeto

Esta seção separa duas coisas que costumam ser confundidas numa avaliação:

- **Tecnologias do sistema em teste** — o que já existe no Raiji e é exercitado pelos testes.
- **Tecnologias adicionadas nesta entrega** — o que foi incluído apenas para testar, medir e observar, **sem alterar o código de produção**.

Todas as versões abaixo foram lidas diretamente dos arquivos do projeto (`pom.xml`, `package.json`, `Dockerfile` e `docker-compose.yml`) na data deste relatório.

### 6.1 AVXAE-CORE-MONOLITH (Java / Spring)

Build Maven multi-módulo com seis módulos: `raiji-common`, `raiji-security`, `raiji-users`, `raiji-rides`, `raiji-deliveries` e `raiji-app` (aplicação executável que agrega os demais).

| Tecnologia | Versão | O que é | O que faz no projeto |
|---|---|---|---|
| **Java** | 21 (LTS) | Linguagem e runtime | Base de todos os módulos; compilação em `eclipse-temurin:21`, com records, `switch` pattern matching e `var` |
| **Spring Boot** | 3.5.0 | Framework de aplicação | Faz o *bootstrap* do `raiji-app`, injeção de dependência, configuração por perfil e servidor Tomcat embutido |
| **Maven** | 3.9 | Build e gestão de dependências | Compila os módulos na ordem correta; `surefire` roda unitários, `failsafe` roda integração, `jacoco` mede cobertura |
| **Spring Web (MVC)** | — | Camada HTTP | Expõe os `@RestController` (caronas, usuários, entregas, pagamentos, perfil) |
| **Spring Data JPA + Hibernate** | — | Persistência ORM | Mapeia entidades para o PostgreSQL e gera consultas/repositórios |
| **Hibernate Spatial** | — | Extensão geoespacial do Hibernate | Persiste e consulta pontos/rotas no **PostGIS** (origem, destino, trajeto) |
| **Bean Validation (Jakarta)** | — | Validação declarativa | Valida payloads de entrada (`@NotBlank`, `@Positive`, etc.) antes da regra de negócio |
| **Spring Security OAuth2 Resource Server** | — | Segurança de API | Valida o JWT emitido pelo Keycloak via `jwk-set-uri` e aplica papéis (`realm_access.roles`) |
| **Spring AMQP** | — | Integração com RabbitMQ | Publica `ride.*` em `raiji.rides` e consome `message.created` de `raiji.chat` para disparar push |
| **Flyway** | — | Migração de banco | Versiona o schema de cada módulo no PostgreSQL (scripts SQL versionados) |
| **PostgreSQL + PostGIS** | 17 / 3.6 (`postgis/postgis:17-3.6-alpine`) | Banco relacional com extensão geoespacial | Guarda usuários, caronas, entregas, pagamentos e coordenadas/rotas |
| **Stripe Java SDK** | — | SDK de pagamentos | Cobrança, estorno e webhook (`StripePaymentGatewayImpl`, `StripeRefundGatewayImpl`, `StripeWebhookController`) |
| **Google Auth Library (FCM)** | — | SDK do Firebase Cloud Messaging | Envia push de chat e de status de carona/entrega (`FcmSender`) |
| **AWS SDK v3 (S3)** | — | Cliente S3 | Armazena imagens de CNH do motorista (`S3CnhImageStorage`) |
| **Spring Boot Actuator** | — | Endpoints operacionais | Expõe **apenas** `/actuator/health` (é o alvo da sonda do exporter) |
| **Keycloak** | 26.0.5 | Provedor de identidade (OIDC) | Login (PKCE), emissão de JWT, papéis e ciclo de vida de usuários |
| **Keycloak SPI (plugin Java)** | — | Extensão do Keycloak | `RaijiEventListenerProvider` publica `user.created`/`user.deleted` no exchange `raiji.users` via `RabbitEventPublisher` (AMQP) |
| **RabbitMQ** | 4.0-management | Broker de mensagens | Transporta eventos entre Keycloak, monólito e chat; exchanges `raiji.users`, `raiji.rides`, `raiji.chat` e DLQs |
| **Kong** | 3.7 | API Gateway | Ponto único de entrada HTTP (`:8000`): `/api` → monólito, `/chat` → chat, `/realms` e `/resources` → Keycloak, buckets → RustFS; valida JWT e aplica CORS |
| **MongoDB** | 8 | Banco de documentos | Persistência do chat (conversas, mensagens, anexos) |
| **RustFS** | 1.0.4 | Armazenamento compatível com S3 | S3 local de desenvolvimento para anexos do chat; em produção usa o S3 da AWS |
| **JUnit 5 + Mockito + AssertJ** | — | Framework de testes Java | Base dos testes unitários; `Mockito` isola dependências e `AssertJ` dá asserções legíveis |
| **Testcontainers (Keycloak)** | — | Containers efêmeros em teste | Sobe Keycloak real para os testes de integração/E2E do monólito |
| **RestAssured** | — | Cliente HTTP de teste | Valida as rotas REST ponta a ponta nos testes de integração |
| **JaCoCo** | 0.8.12 | Cobertura de código JVM | Gera relatórios e aplica o gate de 80% no `raiji-app` |

### 6.2 MESSAGE-SERVICE (chat)

| Tecnologia | Versão | O que é | O que faz no projeto |
|---|---|---|---|
| **Bun** | 1.4.2 (`oven/bun:1.4.2-alpine`) | Runtime e gerenciador de pacotes | Executa TypeScript direto (`bun src/server.ts`), sem etapa de build; roda os testes |
| **TypeScript** | 7 | Tipagem estática | Define contratos de modelos, serviços e rotas em tempo de compilação |
| **Fastify** | 5.12 | Framework HTTP | Servidor do chat; plugins, hooks, validação e `app.inject` nos testes |
| **fastify-plugin** | 6 | Utilitário do Fastify | Encapsula `auth`, `mongo` e `rabbitmq` como plugins reutilizáveis |
| **Mongoose / MongoDB Driver** | 9 / 7 | ODM e driver | Modelos `User`, `Conversation`, `Group`, `Message`, `Attachment`; índices, TTL de expiração e paginação |
| **amqplib** | 2.3 | Cliente AMQP 0-9-1 | Consome `raiji.users` e `raiji.rides`, publica `message.created` em `raiji.chat` e declara DLQs |
| **jose** | 6.2 | Biblioteca JWT/JWKS | Verifica o token RS256 do Keycloak (`createRemoteJWKSet`), extrai `sub`, `name` e o papel `chat-admin` |
| **Zod** | 4.6 | Validação de esquemas | Valida corpos/parâmetros das rotas (ObjectId, paginação, anexos) |
| **AWS SDK v3 S3** | 3.1164 | `client-s3`, `s3-presigned-post`, `s3-request-presigner` | Gera URLs assinadas de upload/download de anexos, sem expor credenciais ao cliente |
| **Vitest** | 5.1 | Framework de testes TS | Executa unitários e integração do chat |
| **@vitest/coverage-v8** | 5.1 | Cobertura nativa do V8 | Mede linhas/branches e gera relatórios |
| **mongodb-memory-server** | 10.4 | MongoDB efêmero | Sobe um Mongo real em memória para os testes de integração, isolado por execução e limpo entre os testes |

### 6.3 FRONT-PWA (web e Android)

| Tecnologia | Versão | O que é | O que faz no projeto |
|---|---|---|---|
| **Next.js** | 16.3 (App Router) | Framework React full-stack | Renderização, rotas por pastas, Server Components e **BFF** (`/api/raiji`, `/api/chat`, `/api/auth`, `/api/notifications`) |
| **React** | 19.2 | Biblioteca de UI | Componentes da PWA (telas de carona, entrega, chat, pagamento, perfil) |
| **TypeScript** | 5 | Tipagem estática | Tipos de props, serviços, respostas do backend e modelos |
| **MUI + Emotion** | 9 / 11 | Design system e CSS-in-JS | Componentes acessíveis (botões, diálogos, grids) e tema visual |
| **Tailwind CSS** | 4 | Utilitários de CSS | Estilos pontuais e layout (`globals.css` com `@import "tailwindcss"`) |
| **oidc-client-ts** | 3.5 | Cliente OIDC | Fluxo Authorization Code + **PKCE** com o Keycloak; renova e armazena a sessão |
| **Mapbox GL** | 3.32 | Renderização de mapas | Mapa da corrida/entrega, traçado de rota e marcadores (`RideMap`, `TripMap`) |
| **Stripe React / Stripe.js** | 7 | Checkout no cliente | Formulário de cartão e confirmação de pagamento (`CheckoutForm`, `CheckoutScreen`) |
| **Capacitor** | 8.5 | Runtime híbrido | Empacota a PWA como app Android; plugins de `push-notifications`, `browser`, `app` e `admob` |
| **AdMob (Capacitor)** | 8.2 | Anúncios | Anúncios recompensados do programa de recompensas (`features/rewards/ads/admob.ts`) |
| **lucide-react** | — | Ícones | Ícones vetoriais da interface |
| **server-only** | — | Guarda de bundle | Impede que módulos de servidor (gateway/notificações) vazem para o cliente |
| **Vitest** | 4.1 | Framework de testes | Unitários de utils/hooks/services e componentes |
| **@testing-library/react** | 16.3 | Teste de componentes | Testa comportamento visível ao usuário (não implementação) |
| **jsdom** | 31 | DOM simulado | Ambiente de execução dos testes de componente |
| **vite-tsconfig-paths** | — | Resolve aliases | Faz o Vitest entender os caminhos `@/…` do `tsconfig` |
| **ESLint + eslint-config-next** | 9 | Lint | Regras de qualidade e padrões do Next no CI |

### 6.4 Infraestrutura, operação e carga

| Tecnologia | Versão | O que é | O que faz no projeto |
|---|---|---|---|
| **Docker + Compose** | — | Containers e orquestração local | Sobe Postgres/PostGIS, Keycloak, RabbitMQ, Mongo, RustFS, Kong, monólito, chat e front de forma reprodutível |
| **GitHub Actions** | — | CI/CD | `ci.yml` (matriz por módulo, `mvn verify`, JaCoCo, build da imagem), `deploy*.yml`, `rollback.yml` e `guardian.yml` |
| **Guardian (workflow)** | — | Smoke contínuo | A cada 10 min valida os ambientes; em falha confirmada faz **rollback automático** ou abre issue |
| **Prometheus** | 2.55.1 | Banco de séries temporais | Coleta (`scrape`) as métricas do exporter/node-exporter e avalia as regras de alerta em PromQL |
| **Grafana** | 11.3.0 | Visualização | Provisiona a fonte Prometheus e a home `raiji-servicos` como código (90 painéis em 10 temas) |
| **node-exporter** | 1.8.2 | Exporter de host | Expõe CPU, RAM, disco, inodes, load e rede da máquina |
| **probe-exporter** | próprio (Python 3 stdlib) | Exporter sob medida | Sonda HTTP dos 5 serviços, lê containers pela Docker API, Rabbit pela Management API, Postgres/Mongo via `docker exec` e Kong pela Admin API |
| **Locust** | 2.32+ | Ferramenta de carga | Executa perfis HTTP (smoke/load/stress) e o comparativo 1×N; gera CSV/HTML e modo distribuído |
| **pika** | 1.3 | Cliente AMQP em Python | Publica/consome eventos nos testes de mensageria e mede latência ponta a ponta |
| **requests / python-dotenv** | — | HTTP e configuração | Apoiam os scripts Locust (login, token, variáveis de ambiente) |

### 6.5 Por que essas ferramentas de teste foram escolhidas

| Ferramenta | Por que foi escolhida | Alternativas descartadas |
|---|---|---|
| **Vitest** | TS/ESM nativo, rápido, coverage V8, suporta React/Next e Node | Jest (mais lento, exige transform), `bun test` (imaturo para Next/React) |
| **coverage-v8** | Cobertura nativa, sem instrumentação pesada | Istanbul (mais lento em TS moderno) |
| **Testing Library** | Testa o que o usuário vê e faz | Enzyme (obsoleto no React 19) |
| **jsdom** | Leve e suficiente para MUI/React | Navegador real (custo alto em CI) |
| **mongodb-memory-server** | Mongo real e isolado por teste | Mocks de Mongoose (baixa fidelidade) |
| **Fastify `inject`** | HTTP sem abrir porta, mesma stack de produção | Supertest (exigiria subir servidor) |
| **JaCoCo** | Padrão Maven, gate de 80%, relatório integrado | Medição manual (inviável) |
| **JUnit/Mockito/AssertJ** | Stack já usada no projeto | — |
| **Locust** | Já existia no projeto; Python; distribuído; CSV/HTML | k6 (nova stack), JMeter (pesado/XML) |
| **pika** | Cliente AMQP maduro e simples | aio-pika (assíncrono desnecessário aqui) |
| **Prometheus** | Padrão de mercado, PromQL, retenção local | Datadog/New Relic (custo e lock-in) |
| **Grafana** | Provisionamento como código e dashboards ricos | Kibana (foco em logs), painéis caseiros |
| **node-exporter** | Métricas de host sem agente proprietário | — |
| **probe-exporter** | Observa **sem alterar** os serviços | Exporters oficiais (mais containers e configuração) |
| **Docker/Compose** | Reprodutibilidade e isolamento | Ambiente manual (não reproduzível) |

### 6.6 Princípio de menor intrusão

O `probe-exporter` foi criado justamente para **não modificar** os serviços: ele coleta de fora (*black-box*) e complementa o que já existia (`/actuator/health`, Management API do RabbitMQ, Admin API do Kong). Isso preserva o código de produção e mede o sistema como ele é — requisito explícito desta entrega.

---

## 7. O que foi implementado

### 7.1 MESSAGE-SERVICE — 13 arquivos, 134 testes

| Arquivo | O que testa | Por que é importante |
|---|---|---|
| `unit/attachment-rules` | MIME permitido, normalização, limites | impede SVG/HTML e arquivos fora do limite |
| `unit/schemas` | ObjectId, paginação, erro HTTP | contratos de entrada |
| `unit/storage` | S3 opcional (bucket/endpoint/path-style) | chat deve funcionar sem S3 |
| `unit/auth.plugin` | JWT, papéis, `sub`, nome | segurança de todas as rotas |
| `integration/message.service` | upload assinado, envio, expiração, tamanho, S3 | fluxo de mídia é o mais sensível a falhas |
| `integration/conversation.service` | direto/grupo, membros, expiração, admin | permissões e isolamento entre usuários |
| `integration/user.service` | nome do token, idempotência, cascata | consistência com o Keycloak |
| `integration/expiration.job` | limpeza de conversas | retenção e custo de armazenamento |
| `integration/message-events` | prévia de push (texto/anexo/grupo) | notificação correta ao usuário |
| `integration/ride-events` | `ride.*`, idempotência, fora de ordem | grupos de carona confiáveis |
| `integration/user-events` | `user.created/deleted`, payload inválido (DLQ) | ciclo de vida do usuário |
| `integration/routes` | todas as rotas HTTP | contrato real do app |
| `integration/app` | composição, `/health`, auth, sem broker | o serviço sobe em cenários degradados |

**Cobertura:** 89,88% linhas / 88,16% branches.

### 7.2 FRONT-PWA — 17 arquivos, 238 testes

| Grupo | Exemplos | Por que |
|---|---|---|
| Utils | dinheiro, telefone, placas, CNH, datas, geo, anexos | erros silenciosos de formatação/validação |
| Hooks | `useQuery`, `usePolling`, listas, sessão, scroll | comportamento assíncrono e performance |
| Services | auth/OIDC, backend, chat, messages, uploads, history, notifications, mapbox, rideSearch, deliveries, driverMode, board, companies, payouts… | contratos com BFF/backend e tratamento de erro |
| Server/BFF | gateway Kong, modo, notificações | o BFF é ponto único de falha |
| Componentes | Header, Footer, Carousel, RatingDialog, AuthGate… | navegação, acessibilidade e fluxos críticos |

**Cobertura:** 98,50% linhas / 92,01% branches.

### 7.3 AVXAE-CORE-MONOLITH — JaCoCo

| Módulo | Antes | Depois | Cobertura |
|---|---|---|---|
| `raiji-deliveries` | 0 testes | **142 testes** (11 classes + Fixtures) | **93,6% linhas / 83,6% branches** (JaCoCo CLI) |
| `raiji-app/web` | 0 | 9 testes | **92,9% linhas / 100% branches** |

- **Deliveries**: estado da encomenda, códigos de coleta/entrega, pacotes, aceite/recusa, coleta/entrega, cancelamento/estorno, capacidade de carga, notificações, **mural** e **frete**.
- **App web**: `MeController` (claims do Keycloak) e `ApiErrorHandler` (mensagens de negócio e validação por campo).

### 7.4 Mensageria (Locust + AMQP)

- **Classes**: `RideEventsPublisher`, `UserEventsPublisher`, `ChatMessagePublisher`, `ChatExchangeProbe`.
- **O que validam**: publicação/consumo real nos exchanges `raiji.rides`, `raiji.users` e `raiji.chat`; DLQ; probe de ida e volta; taxa de falhas.
- **Resultado**: 132 amostras (chat) e 70 (monólito), **0 falhas**.

### 7.5 Escalabilidade (Locust 1×N)

- `run-scale.sh` sobe N réplicas do chat, executa a mesma carga por instância e grava RPS/p50/p95/p99/falhas/eficiência.
- Suporta **Locust distribuído** (`PROCS`), **IP direto** (`USE_IPS`, sem `docker-proxy`) e annotations no Grafana.
- **Resultado**:

| N | RPS | p95 | p99 | Falhas | Eficiência |
|---:|---:|---:|---:|---:|---:|
| 1 | 313,6 | 2 ms | 7 ms | 0 | 1,00 |
| 2 | 633,0 | 2 ms | 7 ms | 0 | 1,01 |
| 4 | 1.212,8 | 7 ms | 27 ms | 0 | 0,97 |

### 7.6 Observabilidade

- **Stack**: Prometheus, Grafana, node-exporter e probe-exporter.
- **Home única** com 90 painéis em 10 temas: visão geral, disponibilidade, CPU/memória, containers, host, bancos, mensageria, gateway, escalabilidade e diagnóstico.
- **Coleta**: 5 serviços (UP/latência/HTTP), 12 containers (CPU/mem%/restarts/OOM/throttling/PIDs/rede), PostgreSQL, MongoDB, Kong, RabbitMQ (por fila) e host (disco/load/rede).
- **Alertas**: regras no Prometheus (visíveis em `/alerts` e no Grafana) para serviço fora do ar, latência, CPU/memória, filas/DLQ, bancos, disco, OOM/reinícios.

---

## 8. Matriz de rastreabilidade (risco → teste)

| Risco de negócio | Teste que protege | Efeito esperado |
|---|---|---|
| Anexo malicioso ou acima do limite | attachment-rules + message.service | bloqueio antes de chegar ao S3 |
| Acesso a conversa de terceiros | conversation.service/routes | 404 sem revelar existência |
| Grupo de carona errado/duplicado | ride-events | idempotência e consistência |
| Exclusão de usuário incompleta | user.service/user-events | remoção em cascata consistente |
| Falha de pagamento/estorno | deliveries | preço, refund e auditoria |
| Erro de formatação de dinheiro/telefone | utils | consistência na interface |
| Sessão expirada sem tratamento | auth/services | renovação e logout corretos |
| Sobrecarga do chat | escala 1×N | decisão de escalar ou otimizar |
| Incidente não detectado | dashboards/alertas | MTTR menor |

---

## 9. Análise crítica e limitações

1. **Ambiente único** nos testes de carga: mede concorrência, não elasticidade real. Para capacidade de produção, distribuir geradores/múltiplos hosts.
2. **`/health` como carga padrão**: trivial; para números de negócio, usar token + rotas reais (`RAIJI_SCALE_TOKEN`/`RAIJI_SCALE_PATH`).
3. **E2E do monólito**: 14 falhas **pré-existentes** nos stubs de Infosimples/Stripe; não foram introduzidas aqui, mas precisam ser corrigidas antes de virar gate.
4. **Sem tracing/logs centralizados**: a correlação é por métricas e `correlation-id`; Loki/Tempo seriam a evolução.
5. **Métricas internas de banco**: o exporter usa consultas pontuais; exporters dedicados dariam mais profundidade.
6. **Cobertura não é suficiência**: 90% de linha não garante todos os caminhos; a matriz de risco acima prioriza o que importa.

---

## 10. Reprodutibilidade

```bash
# Cobertura
git checkout test/coverage-vitest-jacoco
cd MESSAGE-SERVICE && npm install && npm run coverage
cd ../FRONT-PWA && npm install && npm run coverage
cd ../AVXAE-CORE-MONOLITH && mvn test

# Mensageria
git checkout test/mensageria-locust
cd MESSAGE-SERVICE/load-tests && ./run-messaging.sh deps && ./run-messaging.sh smoke
cd ../../AVXAE-CORE-MONOLITH/tests/load && ./run-messaging.sh deps && ./run-messaging.sh smoke

# Escalabilidade
git checkout test/perf-escalabilidade
cd MESSAGE-SERVICE/load-tests
N_LIST="1 2 4" USERS_PER_INSTANCE=50 SPAWN=100 HOLD=15 USE_IPS=1 \
RAIJI_SCALE_RESULTS=../../AVXAE-CORE-MONOLITH/observability/exporter/results/scale.json \
./run-scale.sh

# Observabilidade
cd ../../AVXAE-CORE-MONOLITH/observability
docker network inspect avxae-core-monolith_default >/dev/null || docker network create avxae-core-monolith_default
docker compose -p raiji-observability -f docker-compose.observability.yml up -d --build
# Grafana: http://localhost:3300  (admin/admin)
```

---

## 11. Impacto e próximos passos

**Impacto imediato**

- Regras críticas agora têm rede de segurança automatizada.
- O time ganhou um **gate objetivo** (cobertura) e uma **prova de capacidade**.
- Incidentes passam a ser diagnosticados por painel, não por tentativa e erro.

**Evoluções recomendadas**

1. Corrigir as falhas E2E pré-existentes e incluir `mvn verify` no CI.
2. Adicionar métricas JVM/HTTP do monólito (`micrometer-registry-prometheus`).
3. Centralizar logs (Loki/Alloy) e tracing (OpenTelemetry/Tempo).
4. Rodar performance no CI (k6/Locust smoke) com limites de p95/erro.
5. Testes de contrato (Pact) entre BFF ↔ monólito ↔ chat.
6. Testes de caos (Rabbit/Mongo indisponíveis) e autoscaling (K8s/KEDA).

---

## 12. Glossário

| Termo | Significado |
|---|---|
| **Cobertura de linha** | % de linhas executadas pelos testes |
| **Branch coverage** | % de decisões (if/else) exercitadas |
| **p95/p99** | latência em que 95%/99% das requisições terminam |
| **Eficiência de escala** | `(RPS_N / N) / RPS_1`; 1,0 = linear |
| **DLQ** | fila de mensagens que falharam definitivamente |
| **Gate** | regra que bloqueia merge/deploy |
| **JaCoCo** | ferramenta de cobertura para JVM |
| **Locust** | ferramenta de carga em Python |
| **Probe/Black-box** | observação externa, sem alterar o serviço |

---

## 13. Conclusão

O conjunto implementado transforma qualidade em **processo mensurável**: os testes de cobertura protegem o domínio, os de mensageria protegem a integração assíncrona, os de escala respondem “aguenta quanto?”, e a observabilidade responde “o que está acontecendo agora?”. Tudo foi construído **sem alterar o código de produção**, com branches isoladas, resultados reproduzíveis e documentação — condição essencial para que professores possam avaliar e o time possa evoluir com segurança.
