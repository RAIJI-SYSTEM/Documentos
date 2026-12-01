# Pipeline CI/CD — AVXAE-CORE-MONOLITH

**Data:** 30/11/2026
**Workflows versionados:** `.github/workflows/ci.yml`, `deploy-dev.yml`,
`deploy-homolog.yml`, `deploy.yml`, `guardian.yml`, `rollback.yml`
**Evidências:** [`../_evidencias/gh-runs-AVXAE-CORE-MONOLITH.json`](../_evidencias/gh-runs-AVXAE-CORE-MONOLITH.json)

---

## 1. O que o pipeline faz

| Workflow | Gatilho | Função |
|---|---|---|
| `ci.yml` | PR, push `main`/`develop`/`test/**`, manual | Matriz de módulos, unitários, `mvn clean verify`, imagem Docker |
| `deploy-dev.yml` | push `develop` | Deploy no ambiente dev (EC2 + ECR) |
| `deploy-homolog.yml` | push `main` | Deploy no ambiente de homologação |
| `deploy.yml` | chamado pelos dois | Build/push ECR, deploy, health-gate, smoke, release e self-rollback |
| `guardian.yml` | cron `*/10` + manual | Smoke contínuo, rollback automático ou issue |
| `rollback.yml` | manual | Volta para a imagem `previous` |

### Jobs do `ci.yml`

1. `detect-modules` — lê o `pom.xml` e monta a matriz de módulos.
2. `unit-tests` — um job por módulo, em paralelo, com cache Maven.
3. `verify` — `mvn clean verify` com JaCoCo ≥ 80% (gate do PR).
4. `docker-image` — build do `Dockerfile.app` sem push.

---

## 2. Validação local

Os comandos e resultados da validação local de 30/11 estão no documento 12 (§8.1).

## 3. Situação no GitHub Actions

Consulta feita com `gh run list` em 30/11/2026:

| Workflow | Branch | Conclusão | Data |
|---|---|---|---|
| CI | `deploy/aws-dev` | **failure** | 30/11/2026 |
| CI | `integracao/testes` | **failure** | 29/11/2026 |
| CI | `test/evidencias` | **failure** | 27/11/2026 |
| CI | `test/evidencias` | **failure** | 27/11/2026 |
| Deploy DEV | `develop` | **failure** | 23/11/2026 |

**As últimas execuções remotas estão vermelhas.** A branch de entrega
`test/entrega-final` também não foi enviada ao remoto nesta rodada.

---

## 4. Lacunas e ações

As lacunas e as ações dos pipelines estão consolidadas no documento **Entrega, Governança e Rastreabilidade — Raiji** (§8).

