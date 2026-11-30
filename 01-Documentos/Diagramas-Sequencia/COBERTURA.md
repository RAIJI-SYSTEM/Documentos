# Cobertura dos diagramas de sequência

**Resposta curta:** os 15 iniciais não eram suficientes. Eles cobriam os **fluxos principais ponta a ponta**, mas não todos os endpoints, branches e leituras. O conjunto foi ampliado para **31 diagramas**, que cobrem os fluxos de negócio e operacionais identificados.

## O que os 15 iniciais cobrem bem

| Área | Cobertura |
|---|---|
| Autenticação | login OIDC/PKCE web e Android, troca de token pelo BFF e JWT no Kong |
| Caronas | publicação, busca, reserva, aceite, pagamento, ciclo, grupo do chat e push |
| Encomendas | pedido, aceite, pagamento, coleta, entrega e estorno |
| Mural | publicação, consulta por região, oferta e aceite |
| Frete | frete direto/público, oferta, aceite e viagem CARGO exclusiva |
| Chat | conversa direta, upload em 3 passos, mensagem, evento e push |
| Usuário/CNH | envio da CNH, OCR/SENATRAN, role DRIVER e e-mail |
| Empresa | CNPJ, criação, convite e aceite de membro |
| Dinheiro | estorno e repasse via Pix |
| Plataforma | exclusão de usuário, CI/CD e observabilidade |

## Lacunas por serviço

### Monólito

| Fluxo não coberto | Por que importa |
|---|---|
| `user.created` no Keycloak → `ensureUser` no chat | o fluxo de criação não aparece; só a exclusão |
| Perfil: `GET/PATCH /api/users/me`, `account-type`, `contact`, `POST/DELETE /driver` | mudança PF/PJ, telefone e entrada/saída de motorista |
| Veículos: CRUD `/api/vehicles` | cadastro, edição e desativação usados na publicação |
| Código do motorista: `/drivers/me/code` e `/drivers/by-code/{code}` | busca de motorista e conversa por código |
| Intenções de viagem: `/api/ride-intents` | matching passageiro/oferta fora da busca tradicional |
| Gestão da carona: `close-bookings`, `price-preview`, `PATCH /price`, `GET /mine`, `GET /{id}` | branches do motorista e leitura detalhada |
| `accept-all`, alteração de bagagem com aprovação, recusa em lote | branches importantes do aceite |
| Listagem de solicitações da carona | visão do motorista antes do aceite |
| Encomendas: `GET /mine`, `/driving`, `/{id}`, listagem por carona | histórico e acompanhamento |
| Mural: `GET /{id}`, `cancel`, `withdraw offer`, `GET /mine`, `offered` | branches de cancelamento e retirada |
| Frete: `cancel`, `decline direct`, `withdraw offer`, `GET /mine`, `GET /{id}` | branches de recusa e cancelamento |
| Notificações: `GET`, `unread-count`, `POST /read` | caixa de entrada e contador |
| Push: `GET /status`, `PUT`, `DELETE /api/push/devices` | registro e remoção do token FCM |
| Recompensas: `GET /api/rewards`, `POST /ad-watched`, `GET /public/rewards/admob-ssv` | cupom de boas-vindas, anúncio e SSV |
| Empresa: `GET /mine`, `GET /{id}`, `remove member`, `decline`, `GET /invites` | múltiplos gestores e remoção |
| `MeController` e `admin/ping` | endpoint de identidade e saúde administrativa |

### Chat

| Fluxo não coberto | Por que importa |
|---|---|
| `GET /conversations` com paginação e última mensagem | lista de conversas do app |
| `GET /conversations/{id}` e `POST /read` | abrir conversa e marcar como lida |
| `PATCH/DELETE /conversations/{id}` | renomear e excluir conversa |
| Membros: `GET/POST/DELETE /conversations/{id}/members` | grupos manuais |
| Grupos: `POST/GET /groups`, `GET/PATCH/DELETE /groups/{id}` | CRUD de grupos |
| `GET /conversations/by-ride/{rideId}` | abrir grupo da carona |
| Usuários: `GET/POST /users`, `GET/DELETE /users/{id}` | administração do chat |
| `chat-admin` e moderação | role administrativa |
| DLQ, reconexão e reentrega | resiliência do consumidor |
| Expiração de anexos e lifecycle do S3 | retenção de mídia |

### Front/BFF

| Fluxo não coberto | Por que importa |
|---|---|
| Refresh token antes de expirar e logout | sessão de longa duração |
| Preferências de notificação em memória | `GET/PATCH /api/notifications/preferences` |
| Tratamento de erro de upload e fallback sem S3 | UX do chat |
| Deep link Android em todos os retornos | login nativo |

### Keycloak

| Fluxo não coberto | Por que importa |
|---|---|
| `user.created` | criação de usuário no chat |
| Refresh token e logout | ciclo de sessão |
| Eventos desabilitados no realm | risco já documentado |
| Admin API para remover role/atributos | mudança de tipo e remoção de motorista |

### Operação

| Fluxo não coberto | Por que importa |
|---|---|
| `RideStatusScheduler` em execução | promoção automática PLANNED → IN_PROGRESS |
| Flyway no startup | validação e migração do banco |
| Falha/retry do webhook Stripe | conciliação de pagamento |
| Deploy do FRONT-PWA | não há compose versionado |
| DLQ/reconnect do RabbitMQ | perda e reentrega de eventos |

## Diagramas complementares implementados

Foram adicionados **16 diagramas** para cobrir as lacunas:

| # | Diagrama | Serviços envolvidos |
|---:|---|---|
| 16 | Ciclo de vida do usuário: `user.created`, perfil e exclusão | Keycloak, chat, monólito |
| 17 | Perfil, tipo de conta PF/PJ, contato e entrada/saída de motorista | front, monólito, Keycloak |
| 18 | Veículos e código do motorista | monólito, front |
| 19 | Intenções de viagem: pedido do passageiro e oferta do motorista | monólito, PostGIS, front |
| 20 | Gestão da carona: encerrar reservas, preço, iniciar/finalizar e aceitar todos | monólito, front, notificações |
| 21 | Bagagem: alteração, aprovação e recusa | monólito, front, notificações |
| 22 | Encomendas: histórico, detalhe, `driving` e listagem por carona | monólito, front |
| 23 | Mural e frete: cancelamento, recusa, retirada de oferta e listagens | monólito, front, notificações |
| 24 | Notificações e push: caixa, não lidas, marcar lidas, registrar/remover device | monólito, front, FCM |
| 25 | Recompensas: cupom de boas-vindas, anúncio, SSV e uso/restauração | monólito, AdMob, Stripe |
| 26 | Chat: lista, leitura, grupos, membros, renomear/excluir e `chat-admin` | chat, MongoDB, Keycloak |
| 27 | Empresa: múltiplos membros, remoção, convites e papéis | monólito, front, Keycloak, Resend |
| 28 | Startup, Flyway e scheduler de status | monólito, PostgreSQL |
| 29 | DLQ, reconexão e reentrega do RabbitMQ | chat, monólito, RabbitMQ |
| 30 | Refresh token, logout e preferências do BFF | front, Kong, Keycloak, BFF |
| 31 | Consultas e históricos de caronas | monólito, PostgreSQL, front |

## Tipos de participante

As 31 sequências usam `actor`, `boundary`, `control`, `entity`, `database`, `collections` e `queue` conforme o papel de cada participante.

## Conclusão

- **31 diagramas** cobrem autenticação, caronas, encomendas, mural, frete, chat, CNH, empresas, pagamentos, estornos, repasses, exclusão, startup, scheduler, DLQ, CI/CD, observabilidade e sessão.
- Os fluxos de negócio e os principais branches estão cobertos.
- Restam apenas endpoints auxiliares que não alteram o domínio, como `admin/ping`, health interno e o deploy do FRONT-PWA (que não tem compose versionado).
- Para uma cobertura literal de todos os endpoints, ainda seria possível acrescentar um diagrama de “health/admin” e um de “deploy do front”.
