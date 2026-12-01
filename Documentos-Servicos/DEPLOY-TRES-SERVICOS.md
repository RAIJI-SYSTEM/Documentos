# Deploy dos três serviços — execução local

**Data:** 30/11/2026
**Objetivo:** registrar como os três serviços foram executados juntos e o que
foi validado. **Não é um deploy de produção.**

---

## 1. Topologia executada

| Serviço | Como subiu | Endereço |
|---|---|---|
| Monólito (`raiji-app`) | `docker compose up -d` | interno `:8080`, via Kong |
| PostgreSQL/PostGIS | Compose | `127.0.0.1:5433` |
| Keycloak | Compose | `127.0.0.1:8180` e via Kong `/realms` |
| Kong | Compose | `http://localhost:8000` |
| RabbitMQ | Compose | `127.0.0.1:15672` (painel) |
| RustFS | Compose | `127.0.0.1:9010/9001` |
| Chat (`raiji-chat`) | `docker compose --profile chat up -d mongo chat` | interno `:3000`, via Kong `/chat` |
| MongoDB | Compose (profile chat) | interno `:27017` |
| Front (`raiji-front`) | container já em execução | `http://localhost:3000` |

## 2. Comandos usados

```bash
cd AVXAE-CORE-MONOLITH
docker compose up -d
docker compose --profile chat up -d mongo chat
```

O front estava no container `raiji-front`, publicado em `0.0.0.0:3000`.
O repositório tem `Dockerfile`, mas **não tem compose de front versionado**.

## 3. Verificações

| Verificação | Resultado |
|---|---|
| `GET http://localhost:8000/actuator/health` | 200 `{"status":"UP"}` |
| `GET http://localhost:8000/realms/raiji` | 200 |
| `POST /realms/raiji/protocol/openid-connect/token` | 200 + token |
| `GET /api/me` com Bearer | 200 |
| Smoke script | **4/4 PASS** |
| Chat `/health` | `{"status":"ok"}` |
| E2E Playwright | **26/26 PASS** |
| Front | 200 |

## 4. O que está comprovado

- Os três serviços conversam entre si: front → BFF → Kong → monólito/chat.
- O Keycloak emite token e o Kong valida o JWT.
- O chat conecta em MongoDB e RabbitMQ.
- O fluxo de login OIDC funciona no navegador (E2E).
- O monólito responde às rotas de negócio cobertas pelo E2E e pelo smoke.

## 5. O que não está comprovado

| Item | Situação |
|---|---|
| Deploy na AWS (EC2 + ECR) | **não executado nesta rodada** |
| URL pública de produção/homologação | **não disponível** |
| Front/chat no compose de deploy | **não versionado** |
| HTTPS/TLS | **não configurado** |
| Pipeline remoto verde | **falhando** (ver `PIPELINE-CICD.md`) |

## 6. Para a apresentação

1. Subir o Compose local.
2. Abrir `http://localhost:3000`.
3. Login `teste/teste123`.
4. Demonstrar carona, encomenda, chat e repasse.
5. Mostrar o smoke e o E2E (resultados no doc. 04).
6. Se houver URL AWS, rodar `E2E_BASE_URL=https://<host> npx playwright test`.
