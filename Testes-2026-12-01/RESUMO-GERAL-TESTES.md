# Resumo Geral dos Testes — 01/12/2026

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

| Suíte | Execuções | Passaram | Falharam | Ignoradas | Taxa |
|---|---:|---:|---:|---:|---:|
| Front — Vitest (unit/UI) | 238 | 238 | 0 | 0 | 100% |
| Front — Playwright E2E | 26 | 26 | 0 | 0 | 100% |
| Chat — Vitest | 134 | 134 | 0 | 0 | 100% |
| Monólito — unitários | 340 | 339 | 1 | 0 | 99,7% |
| Monólito — integração (IT) | 155 | 140 | 14 | 1 | 90,3% |
| **Total** | **893** | **877** | **15** | **1** | **98,32%** |

> A taxa de 98,32% considera 877 sucessos em 892 execuções válidas (1 ignorada).

### Mutação

| Serviço | Escore | Mutantes mortos | Sobreviventes | Sem cobertura |
|---|---:|---:|---:|---:|
| FRONT-PWA | **79,44%** | 282 | 72 | 1 |
| MESSAGE-SERVICE | **86,84%** | 66 | 10 | 0 |

### Verificações complementares

| Verificação | Resultado |
|---|---|
| Front — ESLint | 0 erros, 25 avisos |
| Front — build de produção | sucesso |
| Chat — `tsc --noEmit` | 0 erros |

---

## 3. Falhas encontradas

| Origem | Qtd. | Causa | Incidente |
|---|---:|---|---|
| `DeliveryServiceTest.exigeCaronaQueLevaEncomendaEAceitaPedidos` | 1 | mock de `save` retorna `null` | INC-01 |
| `DriverVerificationApiIT` | 6 | fake de OCR sem `validade` da CNH | INC-02 |
| `ReservaE2EIT` | 5 | motorista nunca fica `APPROVED` (mesma causa) | INC-02 |
| `ApiCatalogIT` | 1 | endpoint de CNH responde 409 em vez de 2xx | INC-02 |
| `StripeRefundApiIT` | 2 | fake de Stripe não registra o estorno | INC-09 |
| **Total** | **15** | falhas de teste/ambiente, não de produção | — |

---

## 4. Relatórios detalhados

- [`FRONT-PWA/RELATORIO-TESTES-FRONT-PWA.md`](FRONT-PWA/RELATORIO-TESTES-FRONT-PWA.md)
- [`AVXAE-CORE-MONOLITH/RELATORIO-TESTES-MONOLITO.md`](AVXAE-CORE-MONOLITH/RELATORIO-TESTES-MONOLITO.md)
- [`MESSAGE-SERVICE/RELATORIO-TESTES-MESSAGE-SERVICE.md`](MESSAGE-SERVICE/RELATORIO-TESTES-MESSAGE-SERVICE.md)

Os logs brutos estão em `FRONT-PWA/logs/`, `AVXAE-CORE-MONOLITH/logs/` e `MESSAGE-SERVICE/logs/`.

---

## 5. O que não foi reexecutado

- **Carga 1×N** — experimento de desempenho (Locust) que dura vários minutos; evidência anterior em `testes/carga/` e `planos de texte/06`, `19` e `20`.
- **Regressão proposital** — exercício que altera o código de propósito; evidência anterior em `planos de texte/08` e `testes/regressao/`.
- **Smoke de mensageria AMQP** — foi iniciado, gerou 614 ações e 2 falhas no encerramento (`ride.synced` e `user.deleted`), mas o processo não finalizou normalmente; por isso **não é contabilizado** como suíte aprovada. Estatísticas em `MESSAGE-SERVICE/logs/messaging-smoke-stats.csv`.

---

## 6. Conclusão

- As suítes funcionais dos três serviços executaram **893 vezes**, com **877 sucessos (98,32%)**.
- As 15 falhas são **conhecidas e de teste/ambiente** (stubs de CNH/Stripe e mock de `save`), não defeitos de produção.
- A cobertura é alta no front (98,50%) e no chat (89,88%); a mutação é forte no chat (86,84%) e fica ligeiramente abaixo da meta no front (79,44%).
- E2E, lint, build e typecheck passaram.
