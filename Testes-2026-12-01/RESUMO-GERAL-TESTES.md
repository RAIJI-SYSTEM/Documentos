# Relatório de Testes — 01/12/2026

**Projeto:** Raiji — `FRONT-PWA`, `AVXAE-CORE-MONOLITH` e `MESSAGE-SERVICE`
**Data da execução:** 01/12/2026
**Ambiente:** local/homologação com Docker Compose
**Pasta de evidências:** `Testes-2026-12-01/`

---

## 1. Stack utilizado

| Componente | Versão/estado |
|---|---|
| Java | OpenJDK 21.0.13 |
| Maven | 3.8.7 |
| Node.js | 22.23.4 |
| Bun | 1.4.5 |
| Playwright | 1.65.1 |
| Vitest | 4.1.12 (front) / 5.1 (chat) |
| StrykerJS | 10.1.1 |
| Containers | monólito, PostgreSQL, Keycloak, Kong, RabbitMQ, RustFS, chat, MongoDB e front **up** |

Smoke de infraestrutura:

- `GET /actuator/health` via Kong → `200 {"status":"UP"}`
- `GET /realms/raiji` → `200`
- front `http://localhost:3000` → `200`
- chat `/health` → `{"status":"ok"}`

---

## 2. Resultados consolidados

Os números desta rodada são os mesmos do fechamento de 29/11 e estão na fonte
única: **Relatório Resumo de Teste (documento 10)**.

Cobertura detalhada: documento 03. Mutação: documento 07.


## 3. Falhas encontradas

As 15 falhas (INC-01, INC-02 e INC-09) e suas causas estão no **Relatório de
Incidentes (documento 09)** e no detalhe do documento 10 (seção 2.1).


## 4. Detalhe por serviço

| Serviço | Suíte | Execuções | Duração | Logs |
|---|---|---:|---:|---|
| FRONT-PWA | Vitest (unit/UI) | 238 | 4,52 s | `FRONT-PWA/logs/vitest-coverage.log` |
| FRONT-PWA | Playwright E2E | 26 | 30,6 s | `FRONT-PWA/logs/playwright-e2e.log` |
| FRONT-PWA | Stryker | — | 2 min 8 s | `FRONT-PWA/logs/stryker-mutation.log` |
| AVXAE-CORE-MONOLITH | Unitários (Surefire) | 340 | 21,1 s | `AVXAE-CORE-MONOLITH/logs/` |
| AVXAE-CORE-MONOLITH | Integração (Failsafe) | 155 | ~1 min 58 s | `AVXAE-CORE-MONOLITH/logs/` |
| MESSAGE-SERVICE | Vitest | 134 | 14,02 s | `MESSAGE-SERVICE/logs/vitest-coverage.log` |
| MESSAGE-SERVICE | Stryker | — | 1 min 58 s | `MESSAGE-SERVICE/logs/stryker-mutation.log` |

Cobertura por arquivo: documento 03. Cenários E2E: documento 04. Mutação por
arquivo: documento 07. Falhas: documento 09.

---

## 5. O que não foi reexecutado

- **Carga 1×N** — experimento de desempenho (Locust) que dura vários minutos; evidência anterior em `testes/carga/` e `planos de texte/06`, `19` e `20`.
- **Regressão proposital** — exercício que altera o código de propósito; evidência anterior em `planos de texte/08` e `testes/regressao/`.
- **Smoke de mensageria AMQP** — foi iniciado, gerou 614 ações e 2 falhas no encerramento (`ride.synced` e `user.deleted`), mas o processo não finalizou normalmente; por isso **não é contabilizado** como suíte aprovada. Estatísticas em `MESSAGE-SERVICE/logs/messaging-smoke-stats.csv`.

---

## 6. Conclusão

- As suítes funcionais dos três serviços executaram 893 vezes, com 877
  sucessos — consolidado no documento 10.
- As 15 falhas são **conhecidas e de teste/ambiente** (stubs de CNH/Stripe e
  mock de `save`), não defeitos de produção; detalhe no documento 09.
- Cobertura e mutação estão nos documentos 03 e 07.
- E2E, lint, build e typecheck passaram nesta rodada.
