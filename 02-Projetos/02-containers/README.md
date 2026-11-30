# C4 Nível 2 — Containers

**Pergunta:** quais processos, bancos, filas e gateways existem?

## Arquivos

- [`C4-Nivel-2-Containers-Aplicacao.drawio`](C4-Nivel-2-Containers-Aplicacao.drawio) — clientes, front/BFF, Kong, monólito, chat e Keycloak.
- [`C4-Nivel-2-Containers-Dados-Mensageria.drawio`](C4-Nivel-2-Containers-Dados-Mensageria.drawio) — PostgreSQL/PostGIS, MongoDB, RabbitMQ e S3/RustFS.

## Containers de aplicação

| Container | Tecnologia | Responsabilidade |
|---|---|---|
| FRONT-PWA + BFF | Next.js 16, React 19, Capacitor 8 | telas web/PWA/Android e ponte `/api/raiji`, `/api/chat`, `/api/auth` |
| Kong | Kong 3.7 DB-less | única entrada pública; JWT e roteamento |
| Monólito | Java 21, Spring Boot 3.5 | usuários, caronas, encomendas, pagamentos, repasses |
| Chat | Bun, Fastify 5, Mongoose 9 | conversas, mensagens, anexos e grupos de carona |
| Keycloak | Keycloak 26 | OIDC, roles e eventos de usuário |

## Dados e mensageria

| Store | Uso |
|---|---|
| PostgreSQL/PostGIS | dados transacionais do monólito e do Keycloak |
| MongoDB | conversas, mensagens e anexos do chat |
| RabbitMQ | eventos `raiji.users`, `raiji.rides` e `raiji.chat` |
| S3/RustFS | mídia do chat e foto temporária da CNH |

> O Kong também expõe `/raiji-media` para o RustFS em desenvolvimento; em produção o cliente usa links assinados do S3.
