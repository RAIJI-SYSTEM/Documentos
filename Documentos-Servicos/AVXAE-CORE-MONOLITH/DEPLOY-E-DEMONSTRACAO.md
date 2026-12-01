# Deploy e Demonstração — AVXAE-CORE-MONOLITH

**Data:** 30/11/2026
**Ambiente:** local/homologação (Docker Compose na máquina da equipe)
**Evidências:** [`../_evidencias/docker-ps.txt`](../_evidencias/docker-ps.txt),
[`../_evidencias/docker-compose-ps.txt`](../_evidencias/docker-compose-ps.txt),
[`../_evidencias/smoke-test.log`](../_evidencias/smoke-test.log)

---

## 1. Stack executado

Comando principal:

```bash
cd AVXAE-CORE-MONOLITH
docker compose up -d
docker compose --profile chat up -d mongo chat
```

| Container | Status | Porta/observação |
|---|---|---|
| `raiji-app` | Up (healthy) | 8080 interna, via Kong |
| `raiji-postgres` | Up (healthy) | 127.0.0.1:5433 |
| `raiji-keycloak` | Up | 127.0.0.1:8180 |
| `raiji-kong` | Up (healthy) | 0.0.0.0:8000 |
| `raiji-rabbitmq` | Up (healthy) | 127.0.0.1:15672 |
| `raiji-rustfs` | Up | 127.0.0.1:9010/9001 |
| `raiji-chat` + `raiji-chat-mongo` | Up (healthy) | 3000 interna / 27017 interna |
| `raiji-front` | Up | 0.0.0.0:3000 |

---

## 2. Verificações executadas

### 2.1 Smoke test (4 checks)

```bash
BASE_URL=http://localhost:8000 ./scripts/smoke-test.sh
```

| Check | Resultado |
|---|---|
| `GET /actuator/health` | 200 `{"status":"UP"}` |
| `GET /realms/raiji` | 200 |
| `POST /token` (usuário `teste`) | 200 + `access_token` |
| `GET /api/me` com Bearer | 200 |
| **Total** | **4/4 PASS** |

### 2.2 E2E do front contra o stack

```bash
cd FRONT-PWA/e2e
E2E_BASE_URL=http://localhost:3000 npx playwright test
```

**26/26 testes passaram** em desktop + mobile (36,1 s), cobrindo login OIDC,
navegação, perfil, chat e validações de publicação.

### 2.3 Chat

`GET /health` no container do chat retornou `{"status":"ok"}` com RabbitMQ e
MongoDB conectados.

---

## 3. O que isso comprova

- o monólito sobe com PostgreSQL, Keycloak, Kong, RabbitMQ e RustFS;
- o Keycloak emite token e o Kong valida o JWT;
- o `/api/me` responde com o token real;
- o front navega pelo fluxo OIDC e conversa com o chat;
- o chat consome RabbitMQ e persiste em MongoDB.

---

## 4. Limitação de produção

**Não houve deploy na URL de produção da AWS nesta rodada.** O ambiente
executado é **local/homologação**. Os documentos de entrega anteriores também
registram que a URL AWS não estava acessível na janela de execução.

Para a banca, o roteiro é:

1. subir o Compose local;
2. abrir `http://localhost:3000`;
3. fazer login com `teste/teste123`;
4. demonstrar os fluxos de carona, encomenda, chat e repasse;
5. mostrar o smoke 4/4 e o E2E 26/26.

Se houver uma URL de produção/homologação publicada, o E2E pode ser apontado
para ela sem alterar código:

```bash
E2E_BASE_URL=https://<host> npx playwright test
```

> **Pendência:** anexar print/vídeo da execução na URL de produção ou declarar
> formalmente que a demonstração será feita no ambiente local.
