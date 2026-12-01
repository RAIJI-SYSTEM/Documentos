# Modelo de dados — ER completo

Modelo entidade-relacional do estado atual do sistema, com **4 visões** no mesmo documento:

1. **Visão integrada** — todas as entidades e relações, com chaves e vínculos entre stores;
2. **PostgreSQL — Caronas e dinheiro** — colunas de veículos, caronas, reservas, bagagem, intenções, notificações, repasses, cupons e push;
3. **PostgreSQL — Empresas, entregas, mural e frete** — empresas, membros, CNH, encomendas, fretes, mural e ofertas;
4. **MongoDB + Keycloak + S3** — conversas, mensagens, anexos, identidade e objetos de mídia.

📄 **Arquivo principal:** [`Modelo-ER-Completo.html`](Modelo-ER-Completo.html)

## Estado analisado

| Repositório | Branch | Commit |
|---|---|---|
| `AVXAE-CORE-MONOLITH` | `test/entrega-final` | `1c6184d` |
| `MESSAGE-SERVICE` | `test/entrega-final` | `46bd31c` |
| `FRONT-PWA` | `test/entrega-final` | `d014128` |

Data da revisão: **30/11/2026**.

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

> Tabelas que herdam `AuditableEntity` também têm `created_by`, `created_at`, `updated_by`, `updated_at`, `deleted_at` e `version`. Essas colunas foram omitidas dos detalhamentos para manter a leitura; as chaves e os campos de negócio estão completos.

## Fontes Mermaid

- [`modelo-er-completo.mmd`](modelo-er-completo.mmd) — visão integrada;
- [`er-postgres-caronas-dinheiro.mmd`](er-postgres-caronas-dinheiro.mmd);
- [`er-postgres-empresas-entregas.mmd`](er-postgres-empresas-entregas.mmd);
- [`er-mongodb-keycloak-s3.mmd`](er-mongodb-keycloak-s3.mmd).

## Como abrir

Abra [`Modelo-ER-Completo.html`](Modelo-ER-Completo.html) no navegador. O Mermaid JS vai embutido no arquivo.

Use **Ajustar** para a visão geral e **100%** para ler as colunas com rolagem.

## Regenerar

```bash
python3 Documentos/Modelo-Dados/_fontes/gerar.py
```
