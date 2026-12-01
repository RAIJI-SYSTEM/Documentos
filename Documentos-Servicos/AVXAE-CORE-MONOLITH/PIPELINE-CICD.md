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

## 2. Validação local executada em 30/11/2026

| Etapa | Comando | Resultado |
|---|---|---|
| Unitários | `mvn -B -ntp test` | **340 executados / 339 passam / 1 falha** (INC-01) |
| Análise estática | `mvn ... maven-pmd-plugin:3.25.0:pmd` | **BUILD SUCCESS**, 10 violações |
| Smoke test | `BASE_URL=http://localhost:8000 ./scripts/smoke-test.sh` | **4/4 PASS** |
| Stack | `docker compose up -d` + `--profile chat` | App, Keycloak, Kong, PostgreSQL, RabbitMQ, RustFS, chat e Mongo no ar |
| E2E do front | `npx playwright test` (localhost:3000) | **26/26 PASS** |

Os logs estão em `_evidencias/`.

---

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

## 4. Lacunas

1. **CI remoto vermelho** — o pipeline existe, mas não está “verde” no GitHub.
2. **Sem análise estática Java no CI** — PMD/SpotBugs não estão no `pom.xml`;
   o PMD desta rodada foi executado manualmente.
3. **Deploy cobre só o monólito** — front e chat não fazem parte do compose de
   deploy da AWS.
4. **ITs vermelhos por stubs** — 14 falhas de teste impedem um gate 100% verde.
5. **Branch de entrega não publicada** — os workflows de front/chat também
   estão untracked (ver documentos dos respectivos serviços).

## 5. Ações recomendadas

- Corrigir INC-01/INC-02/INC-09 e rodar `mvn verify` limpo.
- Adicionar PMD/SpotBugs ao `ci.yml` e publicar o relatório.
- Publicar a branch `test/entrega-final` e os workflows de front/chat.
- Incluir front/chat no compose de deploy.
