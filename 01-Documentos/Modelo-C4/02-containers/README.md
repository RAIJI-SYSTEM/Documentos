# Nível 2 — Containers

**Pergunta:** quais são as unidades executáveis e onde os dados vivem?

## Arquivos

- [`C4-Nivel-2-Containers-Aplicacao.drawio`](C4-Nivel-2-Containers-Aplicacao.drawio) — clientes, FRONT-PWA/BFF, Kong, monólito, chat, Keycloak e listener.
- [`C4-Nivel-2-Containers-Dados-Eventos.drawio`](C4-Nivel-2-Containers-Dados-Eventos.drawio) — PostgreSQL/PostGIS, MongoDB, RabbitMQ, S3/RustFS e os eventos entre os donos dos dados.

## Decisões de leitura

- O **FRONT-PWA** é um único container Next.js; o BFF são rotas internas desse mesmo processo.
- O **Kong** é a única entrada pública. Monólito, chat, bancos e broker ficam na rede interna.
- **PostgreSQL** guarda dois databases: `raiji_app` (22 tabelas) e `raiji_keycloak`.
- **MongoDB** guarda o banco `raiji`, com conversas, membros, grupos, mensagens e anexos pendentes.
- **RabbitMQ** tem três exchanges: `raiji.users`, `raiji.rides` e `raiji.chat`.
- **S3/RustFS** tem dois buckets: `raiji-media` e `raiji-driver-docs`.

A análise completa está em [`../00-analise-do-sistema.md`](../00-analise-do-sistema.md).
