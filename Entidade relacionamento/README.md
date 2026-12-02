# Modelo de dados — ER completo

Modelo entidade-relacional do estado atual do sistema, com **4 visões** no mesmo documento:

1. **Visão integrada** — todas as entidades e relações, com chaves e vínculos entre stores;
2. **PostgreSQL — Caronas e dinheiro** — colunas de veículos, caronas, reservas, bagagem, intenções, notificações, repasses, cupons e push;
3. **PostgreSQL — Empresas, entregas, mural e frete** — empresas, membros, CNH, encomendas, fretes, mural e ofertas;
4. **MongoDB + Keycloak + S3** — conversas, mensagens, anexos, identidade e objetos de mídia.

## Estado analisado

| Repositório | Branch | Commit |
|---|---|---|
| `AVXAE-CORE-MONOLITH` | `test/entrega-final` | `1c6184d` |
| `MESSAGE-SERVICE` | `test/entrega-final` | `46bd31c` |
| `FRONT-PWA` | `test/entrega-final` | `d014128` |

## Cobertura

| Store | Entidades |
|---|---|
| PostgreSQL/PostGIS | 22 tabelas de negócio |
| MongoDB | 7 coleções do chat |
| Keycloak | 5 entidades conceituais de identidade |
| S3/RustFS | `S3_OBJECT` conceitual |
| Lógica | `APP_USER`, ponte para o `sub` do Keycloak |

## O que o modelo mostra

- Chaves primárias (`PK`), estrangeiras (`FK`) e únicas (`UK`).
- Relações físicas do PostgreSQL.
- Relações por `ObjectId`, `keycloakId` e `sub` entre stores.
- Roles e usuários do Keycloak.
- Referências lógicas, marcadas como **lógico**.
- Objetos S3 usados por anexos do chat e pela foto da CNH.
- Colunas de negócio nos detalhamentos por store.
