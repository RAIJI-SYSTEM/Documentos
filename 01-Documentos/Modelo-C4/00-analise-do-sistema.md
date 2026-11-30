# Análise do sistema — base do modelo C4

**Data da análise:** 29/11/2026  
**Método:** leitura direta dos três repositórios (código, configuração, migrações, documentação e workflows), sem alterar os projetos.  
**Versão navegável:** [`../Modelo-C4-Mermaid/index.html`](../Modelo-C4-Mermaid/index.html) (Mermaid JS, com estereótipos C4).  
**Arquivo único por nível:** [`../Modelo-C4-Mermaid/C4-Por-Nivel.html`](../Modelo-C4-Mermaid/C4-Por-Nivel.html) (um diagrama consolidado para cada nível C4).  
**Sequências:** [`../Diagramas-Sequencia/Sequencias-Projeto-Completo.html`](../Diagramas-Sequencia/Sequencias-Projeto-Completo.html) (31 fluxos ponta a ponta).  
**Modelo ER completo:** [`../Modelo-Dados/Modelo-ER-Completo.html`](../Modelo-Dados/Modelo-ER-Completo.html) (PostgreSQL, MongoDB, Keycloak e S3).
**Commits analisados:**

| Repositório | Branch | Commit | Tecnologia principal |
|---|---|---|---|
| `AVXAE-CORE-MONOLITH` | `test/perf-escalabilidade` | `a1e2d3f` | Java 21 · Spring Boot 3.5 · Maven |
| `MESSAGE-SERVICE` | `test/perf-escalabilidade` | `62f8bfe` | Bun · Fastify 5 · Mongoose 9 |
| `FRONT-PWA` | `test/perf-escalabilidade` | `d014128` | Next.js 16.3.8 · React 19 · MUI 9 · Capacitor 8 |

---

## 1. Visão geral

O Raiji é uma plataforma de **mobilidade e logística** com quatro capacidades principais:

1. **Caronas:** publicação de viagens, busca por rota, reserva de vaga, bagagem, aceite do motorista, ciclo de vida e pagamento.
2. **Encomendas:** transporte de pacotes em caronas publicadas, com código de coleta, palavra-chave de entrega e pagamento.
3. **Mural e frete:** pedidos agendados no mural da região e propostas de frete de empresas PJ, que viram viagens exclusivas.
4. **Chat e dinheiro:** conversas diretas/grupos, anexos no S3, notificações push, Stripe, estornos, cupons/recompensas e repasses via Pix.

A arquitetura é um **monólito modular** com um **serviço separado de chat**, um **BFF no Next.js** e **Kong como única entrada pública**. A identidade é centralizada no **Keycloak**; a integração assíncrona usa **RabbitMQ**; os dados são separados por serviço (PostgreSQL para o monólito, MongoDB para o chat).

---

## 2. Repositórios

### 2.1 AVXAE-CORE-MONOLITH

Monólito Maven com seis módulos:

| Módulo | Responsabilidade |
|---|---|
| `raiji-common` | `AuditableEntity`, enums, `CargoDetails`, `Roles`, `NotificationRequested` |
| `raiji-security` | resource server JWT, conversão de roles do Keycloak, CORS |
| `raiji-users` | perfil, veículos, CNH, empresas, Keycloak Admin, e-mail, S3 de documentos |
| `raiji-rides` | caronas, reservas, bagagem, intenções, pagamentos, estornos, repasses, notificações, push, recompensas, sincronização do chat |
| `raiji-deliveries` | encomendas, mural da região, frete de empresas |
| `raiji-app` | bootstrap Spring Boot, `MeController`, tratamento de erros |

**Dependências entre módulos:** `app` → `security`, `users`, `rides`, `deliveries`; `deliveries` → `rides`, `users`, `security`, `common`; `rides` → `users`, `security`, `common`; `users` → `security`, `common`; `security` → `common`.

**Banco:** PostgreSQL 17 + PostGIS, com 26 migrações Flyway (V1–V27, sem V4) e 22 tabelas. O schema é validado por Hibernate (`ddl-auto: validate`).

**Configuração principal:** `raiji-app/src/main/resources/application.yml` e `application-docker.yml`. A mensageria só liga com `raiji.messaging.enabled=true`; sem Firebase configurado, o push fica desligado; sem chave Stripe, pagamentos e estornos ficam indisponíveis.

### 2.2 MESSAGE-SERVICE

Serviço de chat em Bun + Fastify 5 + Mongoose 9, com:

- conversas diretas e grupos;
- mensagens de texto, imagem, áudio e documento;
- upload em três passos com URL pré-assinada no S3;
- grupos de carona criados/atualizados por evento;
- expiração de conversas (3 dias após o fim da carona);
- consumo de `raiji.users` e `raiji.rides`;
- publicação de `message.created` em `raiji.chat`;
- autenticação JWT via JWKS do Keycloak (`jose`), com role `chat-admin` para administração.

O chat **não bloqueia a subida** se o RabbitMQ estiver fora: a API continua funcionando sem grupos e sem push.

### 2.3 FRONT-PWA

Next.js 16 com App Router, React 19, MUI 9 e Capacitor 8:

- **45 páginas** (`page.tsx`) em grupos `(auth)`, `(main)`, `(flow)`, `(driver)` e `(legal)`;
- **BFF** em `/api/raiji/[...path]`, `/api/chat/[...path]`, `/api/auth/token`, `/api/auth/logout` e `/api/notifications/preferences`;
- login OIDC Authorization Code + PKCE com `oidc-client-ts`;
- app Android com **exportação estática** (`BUILD_TARGET=mobile`) e BFF acessado por `NEXT_PUBLIC_API_URL`;
- Mapbox, Stripe.js, AdMob e push via Capacitor/FCM;
- preferências de notificação ainda **simuladas em memória** (`src/server/notifications.ts`).

---

## 3. Containers e portas

| Container | Tecnologia | Porta local | Papel |
|---|---|---|---|
| `FRONT-PWA` | Next.js 16.3.8 | `3000` | UI, PWA e BFF |
| `Kong` | Kong 3.7 DB-less | `8000` público · `8001` admin local | única entrada pública, JWT, CORS e roteamento |
| `Monolito` | Spring Boot 3.5 | `8080` interno | regras de negócio e persistência |
| `Chat` | Bun + Fastify 5 | `3000` interno | conversas e mensagens |
| `Keycloak` | Keycloak 26.0.5 | `8180` → `8080` | OIDC, roles, Admin API e eventos |
| `PostgreSQL/PostGIS` | PostgreSQL 17 | `5433` → `5432` | `raiji_app` e `raiji_keycloak` |
| `MongoDB` | MongoDB 8 | `27017` interno | banco `raiji` do chat |
| `RabbitMQ` | RabbitMQ 4 | `15672` painel local | exchanges, filas e DLQs |
| `RustFS` | S3 compatível | `9010` API · `9001` painel | S3 de desenvolvimento |
| `Prometheus` | Prometheus 2.55 | `9090` | métricas |
| `Grafana` | Grafana 11.3 | `3300` | dashboard |
| `probe-exporter` | custom | `9101` | sondas de serviços e containers |

O Kong é a **única porta pública** do compose. O monólito, o chat, os bancos e o broker não publicam portas no host. O Keycloak publica o console admin apenas em `127.0.0.1:8180`; o console não é exposto pelo gateway.

---

## 4. Superfície HTTP

### 4.1 Monólito (via Kong em `/api`)

| Área | Endpoints principais |
|---|---|
| Identidade/perfil | `GET /api/me`, `GET /api/users/me`, `PATCH /api/users/me`, `GET /api/users/me/contact`, `PUT /api/users/me/account-type`, `POST/DELETE /api/users/me/driver` |
| Veículos | `GET/POST /api/vehicles`, `GET/PUT/DELETE /api/vehicles/{id}` |
| CNH | `POST/GET /api/users/me/driver/cnh` (multipart) |
| Empresas | `GET /api/companies/cnpj/{cnpj}`, `POST /api/companies`, `GET /api/companies/mine`, `GET /api/companies/invites`, `POST /api/companies/invites/{id}/accept|decline`, `GET /api/companies/{id}`, `POST/DELETE /api/companies/{id}/members` |
| Caronas | `GET /api/rides/search`, `GET /api/rides/mine`, `GET /api/rides`, `POST /api/rides`, `GET /api/rides/{id}`, `GET /api/rides/price-preview`, `PATCH /api/rides/{id}/price`, `POST /api/rides/{id}/close-bookings|start|finish|cancel` |
| Reservas | `POST/GET /api/rides/{rideId}/requests`, `PATCH/DELETE /api/rides/{rideId}/requests/{requestId}`, `PUT/PATCH .../baggage`, `POST .../accept-all`, `GET /api/rides/bookings/mine` |
| Intenções | `POST /api/ride-intents`, `GET /api/ride-intents/nearby`, `GET /api/ride-intents/me`, `DELETE /api/ride-intents/{id}` |
| Pagamento de vaga | `POST/GET /api/rides/{rideId}/requests/{requestId}/payment` |
| Encomendas | `POST/GET /api/rides/{rideId}/deliveries`, `PATCH /api/rides/{rideId}/deliveries/{id}`, `POST /api/deliveries/{id}/pickup|deliver|cancel`, `GET /api/deliveries/mine|driving|{id}`, `POST/GET /api/deliveries/{id}/payment` |
| Mural | `POST /api/board`, `GET /api/board/mine|region|offered|{id}`, `POST /api/board/{id}/cancel`, `GET /api/board/{id}/offers`, `POST /api/board/{id}/offers`, `POST .../offers/{offerId}/accept`, `DELETE .../offers/{offerId}` |
| Frete | `POST/GET /api/companies/{companyId}/freight-requests`, `GET /api/freight-requests/for-me|nearby|{id}`, `POST /api/freight-requests/{id}/cancel|accept|decline`, `GET/POST /api/freight-requests/{id}/offers`, `POST .../offers/{offerId}/accept`, `DELETE .../offers/{offerId}`, `GET /api/freight-offers/mine` |
| Repasses | `GET /api/drivers/me/payouts`, `PUT /api/drivers/me/pix-key`, `GET /api/admin/payouts/balances`, `GET/POST /api/admin/payouts` |
| Recompensas | `GET /api/rewards`, `POST /api/rewards/ad-watched`, `GET /api/public/rewards/admob-ssv` |
| Notificações | `GET /api/notifications`, `GET /api/notifications/unread-count`, `POST /api/notifications/read` |
| Push | `GET /api/push/devices/status`, `PUT/DELETE /api/push/devices` |
| Código do motorista | `GET /api/rides/drivers/me/code`, `GET /api/rides/drivers/by-code/{code}` |
| Webhook | `POST /api/public/stripe/webhook` (público, validado por assinatura) |

Rotas públicas no Kong: `/api/public/**` e `/actuator/health`. O restante de `/api` exige JWT válido. `/api/admin/**` exige a role `admin`.

### 4.2 Chat (via Kong em `/chat`, com `strip_path`)

| Área | Endpoints |
|---|---|
| Health | `GET /health` |
| Usuários | `GET /users/me`, `GET/POST /users`, `GET/DELETE /users/{id}` |
| Conversas | `POST /conversations/direct`, `GET /conversations`, `GET /conversations/{id}`, `GET /conversations/by-ride/{rideId}`, `POST /conversations/{id}/read`, `PATCH/DELETE /conversations/{id}`, `GET/POST /conversations/{id}/members`, `DELETE /conversations/{id}/members/{userId}` |
| Grupos | `POST/GET /groups`, `GET/PATCH/DELETE /groups/{id}` |
| Mensagens | `POST /conversations/{id}/attachments`, `POST/GET /conversations/{id}/messages` |

### 4.3 BFF do FRONT-PWA

| Rota | Destino |
|---|---|
| `/api/raiji/[...path]` | Kong `/api/...` |
| `/api/chat/[...path]` | Kong `/chat/...` |
| `/api/auth/token` | Keycloak `/realms/raiji/protocol/openid-connect/token` |
| `/api/auth/logout` | Keycloak `/realms/raiji/protocol/openid-connect/logout` |
| `/api/notifications/preferences` | memória do servidor Next (`src/server/notifications.ts`) |

O BFF repassa apenas `authorization`, `content-type`, `accept`, `accept-language` e `idempotency-key`; a resposta devolve apenas `content-type`, `content-disposition`, `cache-control`, `location` e `retry-after`. `proxy.ts` libera CORS de `/api` para `localhost` (qualquer porta) e `capacitor://localhost`; o CORS do monólito também aceita `127.0.0.1`.

---

## 5. Dados

### 5.1 PostgreSQL `raiji_app` (22 tabelas)

| Domínio | Tabelas |
|---|---|
| Usuário/empresa | `vehicles`, `user_business_profiles`, `driver_applications`, `companies`, `company_members` |
| Caronas | `rides`, `ride_passengers`, `baggage`, `ride_intents`, `notifications`, `audit_log` |
| Entregas | `deliveries`, `freight_requests`, `freight_offers`, `board_requests`, `board_offers` |
| Dinheiro | `driver_payouts`, `driver_pix_keys`, `coupons`, `reward_progress`, `reward_ad_credits` |
| Push | `push_devices` |

Observações:

- `rides.driver_sub`, `ride_passengers.passenger_sub`, `deliveries.sender_sub`, `companies.created_by` etc. guardam o **`sub` do Keycloak**, não um `users.id` local. Não há tabela de usuários no PostgreSQL.
- `vehicles.id` é referenciado por `rides.vehicle_id` sem FK física; a integridade é de aplicação.
- `notifications.ride_id` e `ride_intents` também usam referências lógicas sem FK.
- `deliveries` e `ride_passengers` guardam `payment_status`, `payment_intent_id`, `paid_amount_cents`, `coupon_id`, `discount_cents` e `payout_id`.
- As migrações V3 (`deliveries`/`items`) foram substituídas pela V21, que recria `deliveries` no modelo “espaço de carga na carona”.

### 5.2 PostgreSQL `raiji_keycloak`

Banco do Keycloak: realm `raiji`, usuários, roles, clients, sessões, credenciais e eventos. Fica na **mesma instância** PostgreSQL, mas em database separado.

### 5.3 MongoDB `raiji`

| Coleção | Conteúdo |
|---|---|
| `users` | `keycloakId`, `name` |
| `conversations` | `type`, `directKey`, `rideId`, `expiresAt`, `context`, timestamps |
| `conversationmembers` | `conversationId`, `userId`, `name`, `role`, `joinedAt`, `lastReadAt` |
| `groups` | `conversationId`, `name`, `createdBy` |
| `messages` | `conversationId`, `senderId`, `text`, `attachments[]`, timestamps |
| `pendingattachments` | upload pendente com TTL em `expiresAt` |

### 5.4 S3 / RustFS

| Bucket | Uso | Ciclo de vida |
|---|---|---|
| `raiji-media` | fotos, áudios e documentos do chat | chat não gera links após 24 h; S3 apaga pela lifecycle |
| `raiji-driver-docs` | foto da CNH na verificação | apagada na decisão; no pior caso, lifecycle de 1 dia |

### 5.5 Propriedade dos dados

| Dado | Dono | Store |
|---|---|---|
| identidade, roles, senha, sessão | Keycloak | PostgreSQL `raiji_keycloak` |
| perfil, veículos, empresas, CNH | monólito | PostgreSQL `raiji_app` |
| caronas, reservas, bagagem, pagamentos, repasses | monólito | PostgreSQL `raiji_app` |
| encomendas, mural, frete | monólito | PostgreSQL `raiji_app` |
| conversas, mensagens, anexos | chat | MongoDB `raiji` |
| mídia e documentos | chat/monólito | S3/RustFS |
| eventos em trânsito | RabbitMQ | filas |

Não há acesso cruzado a banco: a integração é HTTP ou evento.

---

## 6. Eventos AMQP

| Exchange | Tipo | Produtor | Consumidor | Routing keys |
|---|---|---|---|---|
| `raiji.users` | topic | plugin `raiji-rabbitmq` do Keycloak | chat | `user.created`, `user.deleted` |
| `raiji.rides` | topic | monólito (`RideChatSync`) | chat | `ride.synced` |
| `raiji.chat` | topic | chat (`message.created`) | monólito (`monolith.chat-messages`) | `message.created` |

**Filas e DLQs:**

- `chat.user-events` + `chat.user-events.dlq`;
- `chat.ride-events` + `chat.ride-events.dlq`;
- `monolith.chat-messages` (sem DLQ configurada no código do monólito).

O chat declara as DLXs (`<exchange>.dlx`) e usa `nack` sem requeue para payload inválido; falhas temporárias são reenfileiradas após 5 s. O monólito usa `Jackson2JsonMessageConverter`.

---

## 7. Integrações externas

| Serviço | Uso no Raiji | Onde |
|---|---|---|
| **Keycloak** | OIDC, login, cadastro, roles, Admin API, eventos de usuário | front, monólito, chat, plugin |
| **Stripe** | PaymentIntent (cartão e Pix), webhook, Refund | monólito |
| **Mapbox** | geocoding, busca de lugares e rotas de carro | navegador/app |
| **Firebase Cloud Messaging** | push Android (canal `raiji`) | monólito |
| **Resend** | e-mail de aprovação de CNH e convite de empresa | monólito |
| **Infosimples** | OCR da CNH e validação SENATRAN | monólito |
| **BrasilAPI** | consulta de CNPJ na Receita | monólito |
| **AdMob / AdSense** | anúncios premiados, SSV e anúncios de espera | app/web + monólito |
| **AWS S3 / RustFS** | mídia do chat e foto da CNH | chat/monólito |

### 7.1 Keycloak: clients e roles

- `raiji-api`: client **público**, PKCE, redirects `http://localhost:3000/*`, `http://localhost:5173/*`, `http://localhost:8080/*`, `http://localhost:8000/*` e `com.raiji.app://auth/callback`.
- `raiji-admin`: client **confidential** com service account, usado pelo monólito para Admin API.
- Roles de realm: `PF`, `PJ`, `DRIVER`, `PASSENGER`, `admin`, `chat-admin`, `offline_access`, `uma_authorization`, `default-roles-raiji`.
- O listener `raiji-rabbitmq` está registrado em `eventsListeners`.

**Lacunas observadas no realm versionado:**

- `eventsEnabled` e `adminEventsEnabled` **não estão definidos** no `raiji-realm.json`; sem habilitá-los, os eventos de `REGISTER`, `DELETE_ACCOUNT` e admin `CREATE/DELETE user` podem não ser emitidos.
- `identityProviders` está vazio; o botão “Entrar com Google” depende de um IdP configurado fora do repositório.
- `smtpServer` está vazio; e-mails do Keycloak (recuperação de senha, verificação) dependem de configuração externa.
- `verifyEmail` está `false`; o cadastro aceita e-mail não verificado. O convite de empresa exige e-mail verificado no token, então essa combinação pode bloquear convites.

---

## 8. Fluxos principais

### 8.1 Login

1. O app cria uma requisição OIDC **Authorization Code + PKCE**.
2. A página de login/cadastro/Google abre no Keycloak via Kong.
3. O Keycloak devolve `code` para `/auth/callback` (web) ou `com.raiji.app://auth/callback` (Android).
4. O BFF troca `code + code_verifier` por tokens em `/api/auth/token`.
5. A sessão fica no `localStorage`; o token é renovado 30 s antes de expirar.
6. O app chama `/api` e `/chat` com `Authorization: Bearer <JWT>`; Kong e os serviços validam.

### 8.2 Carona: publicação, reserva, aceite e pagamento

1. Motorista publica `Ride` `PLANNED` (tipo `PASSENGER`, `CARGO` ou `MIXED`), com preço, assentos e `CargoDetails`.
2. Passageiro busca por rota (PostGIS), escolhe uma carona e cria `RidePassenger` `PENDING` com bagagem.
3. Motorista aceita com **lock pessimista** (`SELECT ... FOR UPDATE`): `CONFIRMED`, `available_seats--`, validação de peso/volume.
4. Passageiro paga após o aceite: `PaymentService.start` cria PaymentIntent com idempotência `ride-booking:{requestId}` e valor calculado no servidor.
5. O status vira `PAID` após consulta ao Stripe ou webhook; o motorista recebe notificação.
6. Cancelamento depois de pago dispara `Refund` e auditoria (`ESTORNO_SUCESSO`/`ESTORNO_FALHOU`); o cupom volta a valer.

### 8.3 Ciclo da carona e grupo do chat

1. `RidePassengerService` e `RideLifecycleService` publicam eventos de decisão/cancelamento/mudança.
2. `RideChatSync` envia `ride.synced` com a foto da carona (motorista + passageiros `CONFIRMED`/`COMPLETED`).
3. O chat cria/atualiza o grupo, o contexto e os membros; quem saiu é removido.
4. Ao finalizar/cancelar, o grupo recebe `expiresAt = occurredAt + 3 dias`; o job de expiração apaga a conversa.
5. Mensagens novas publicam `message.created`; o monólito envia push via FCM.

### 8.4 Encomenda

1. Remetente pede espaço em carona `CARGO`/`MIXED`; o pedido nasce `PENDING` com código de 4 dígitos e palavra-chave.
2. Motorista aceita (`CONFIRMED`) após validar peso, volume e vaga.
3. Remetente paga (`Stripe`); o motorista coleta com o código (`IN_TRANSIT`) e entrega com a palavra-chave (`DELIVERED`).
4. Cancelamento antes da coleta pode estornar; depois da coleta não há cancelamento pelo app.

### 8.5 Mural e frete

- **Mural:** pedido `SEAT` ou `PACKAGE` para mais de 1 h; motorista vê pedidos a até 30 km ou no caminho de uma carona publicada; envia oferta com `rideId` ou `vehicleId`; o dono escolhe e o escolhido vira reserva/encomenda confirmada. As demais ofertas são recusadas.
- **Frete:** empresa PJ (CNPJ ativo) cria frete direto (para um motorista, com preço) ou público (motoristas ofertam). Ao fechar, o sistema cria uma **viagem CARGO privada** e uma **encomenda já confirmada**; segue o fluxo normal de pagamento, coleta e entrega.

### 8.6 CNH, empresa e roles

1. Usuário envia foto da CNH + código de segurança; a API responde `202` e processa em segundo plano.
2. A foto vai para `raiji-driver-docs`; a Infosimples faz OCR e, se configurado, SENATRAN.
3. `CnhDecision` aprova/rejeita; aprovado recebe a role `DRIVER` via Admin API e e-mail Resend; a foto é apagada.
4. Empresa é cadastrada pelo CNPJ (BrasilAPI); quem cadastra vira `OWNER`; convites por e-mail viram `CompanyMember` `INVITED` → `ACTIVE` após aceite.

### 8.7 Estorno e repasse

- **Estorno:** só para pedido `PAID` com `paymentIntentId`; `StripeService.refund` nunca lança exceção; sucesso → `REFUNDED`, cupom reativado, auditoria; falha → auditoria `ESTORNO_FALHOU` e o cancelamento continua.
- **Repasse:** entram no saldo reservas pagas de viagem `COMPLETED` e encomendas pagas `DELIVERED`, menos a comissão (`PayoutMath`). O admin registra o Pix; os itens recebem `payout_id` e não entram de novo.

### 8.8 Exclusão de usuário

1. Keycloak emite `user.deleted` (autoexclusão ou admin).
2. O listener publica em `raiji.users` após o commit.
3. O chat consome e executa `deleteUserCascade`: apaga grupos que a pessoa criou, conversas diretas, memberships restantes, o `User` e a mídia no S3.
4. **O monólito não consome `user.deleted`.** Perfil, veículos, empresas, caronas, encomendas, CNH e repasses continuam no PostgreSQL pelo `sub`. É uma lacuna de consistência entre os serviços.

---

## 9. Decisões arquiteturais

1. **Monólito modular**, não microsserviços de domínio; o chat é o único serviço separado.
2. **BFF no Next.js** para uma única origem no cliente e para esconder o Kong.
3. **Kong como única entrada**, com JWT validado também no monólito e no chat (defesa em profundidade).
4. **Keycloak como fonte de identidade**, com listener de eventos para o chat e Admin API para roles/atributos.
5. **RabbitMQ para integração assíncrona**, com DLQ nos consumidores do chat.
6. **Dados separados**: PostgreSQL para o monólito, MongoDB para o chat; nenhum acesso cruzado.
7. **Mídia fora da aplicação**: URLs pré-assinadas para S3/RustFS.
8. **Preço, pagamento e repasse no servidor**; o app nunca informa valor pago.
9. **Lock pessimista na carona** para garantir vagas sob concorrência; lock otimista (`@Version`) como rede de segurança.
10. **Scheduler idempotente** para promover `PLANNED` → `IN_PROGRESS` no horário de partida.
11. **Deploy EC2 + ECR + Compose**, com rollback automático, self-rollback e Guardian.
12. **Observabilidade por sondas** (Prometheus + Grafana + probe-exporter), sem exigir métricas internas das aplicações.

---

## 10. Riscos e limitações observados

| Tema | Observação |
|---|---|
| **Eventos do Keycloak** | `eventsEnabled`/`adminEventsEnabled` não estão no realm versionado; sem isso, `user.created`/`user.deleted` podem não sair. |
| **Sem outbox** | Keycloak e monólito podem perder eventos se o RabbitMQ estiver fora; o chat tolera, mas não há reentrega garantida. |
| **Exclusão de usuário** | O monólito não consome `user.deleted`; dados por `sub` permanecem. |
| **Google** | `identityProviders` vazio no realm; o login com Google depende de configuração externa. |
| **E-mail/verificação** | `smtpServer` vazio e `verifyEmail=false`; convites de empresa exigem e-mail verificado. |
| **Credenciais de desenvolvimento** | Compose e realm usam senhas de teste (`raiji123`, `admin`, etc.). |
| **Preferências de notificação** | Ainda em memória no BFF; não persistem e não são por usuário real. |
| **Push** | Somente Android; depende de `google-services.json` no build e de credencial Firebase no monólito. |
| **Métricas de aplicação** | Monólito e chat não expõem métricas Prometheus próprias; a observabilidade é por sondas. |
| **Backup** | Não há backup automatizado de PostgreSQL/MongoDB no compose. |
| **Acoplamento** | `raiji-deliveries` depende de `raiji-rides` e `raiji-users`; o monolito modular tem fronteiras por Maven, não por processo. |
| **Android** | `MOBILE_API_URL` e login via IP da LAN exigem configuração manual; o BFF precisa estar acessível na rede. |
| **Front em produção** | Existe `Dockerfile`, mas **não há compose do front versionado** no repositório; o deploy documentado cobre o monólito. |
| **AWS** | Postgres/Mongo/Rabbit rodam na própria EC2; não há RDS, ALB, CloudFront, TLS gerenciado ou backup gerenciado. |
| **Escala** | As réplicas do chat no teste 1×N compartilham Mongo/Rabbit no mesmo host; mede concorrência, não elasticidade real. |
| **Tracing** | Não há tracing distribuído; correlação por métricas e logs. |
| **Cupom/repasse** | O desconto do cupom é da plataforma; o repasse usa o preço cheio. Cancelamentos após `DELIVERED`/`COMPLETED` não são previstos no app. |

---

## 11. Rastreabilidade dos diagramas

| Nível | Arquivos | Principais fontes |
|---|---|---|
| Contexto | `01-contexto/C4-Nivel-1-Contexto-Sistema.drawio` | README, application.yml, compose, realm, serviços externos |
| Containers | `02-containers/C4-Nivel-2-Containers-*.drawio` | compose, Kong, Dockerfiles, application.yml |
| Componentes | `03-componentes/C4-Nivel-3-Componentes-*.drawio` | controllers, services, módulos Maven, rotas Fastify, realm |
| Código | `04-codigo/C4-Nivel-4-Codigo-*.drawio` | entidades JPA, schemas Mongoose, migrações Flyway, enums |
| Dinâmicas | `05-dinamicas/C4-Dinamica-*.drawio` | services, eventos, Stripe, Keycloak, RabbitMQ, S3 |
| Implantação | `06-implantacao/C4-Implantacao-*.drawio` | docker-compose, docker-compose.aws, workflows, observability |

### Arquivos de referência mais consultados

- `AVXAE-CORE-MONOLITH/docker-compose.yml`, `docker-compose.aws.yml`, `docker-compose.s3.yml`
- `AVXAE-CORE-MONOLITH/kong/kong.yml.tmpl` e `kong/render-config.sh`
- `AVXAE-CORE-MONOLITH/raiji-app/src/main/resources/application.yml`
- `AVXAE-CORE-MONOLITH/keycloak/raiji-realm.json`
- `AVXAE-CORE-MONOLITH/keycloak/event-listener/...`
- `AVXAE-CORE-MONOLITH/raiji-*/src/main/java/...`
- `AVXAE-CORE-MONOLITH/raiji-*/src/main/resources/db/migration/*.sql`
- `AVXAE-CORE-MONOLITH/.github/workflows/*.yml`
- `AVXAE-CORE-MONOLITH/docs/DEPLOY.md`, `docs/ARQUITETURA.md`
- `MESSAGE-SERVICE/src/**`
- `FRONT-PWA/src/app`, `src/features`, `src/services`, `src/server`, `next.config.ts`, `capacitor.config.ts`
