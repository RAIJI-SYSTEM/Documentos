# Pipeline de CI/CD

## 1. Matriz de execução por evento

O pipeline reage a cada evento da seguinte forma:

| Evento | Monólito | Chat | Front |
|---|---|---|---|
| Pull Request | unit (matriz) + verify + docker image | typecheck + testes + cobertura | lint + testes + cobertura + build |
| Push `develop` | CI + deploy dev | CI | CI |
| Push `main` | CI + deploy homolog | CI | CI |
| Push `test/**` | — | CI | CI |
| Manual | CI + deploy/rollback | CI + mutação | CI + E2E + mutação |
| Cron `*/10` | Guardian (smoke + rollback) | — | — |

**Tempo médio de feedback:** unitários por módulo (~1–2 min), `verify` (~5–8 min), front (~3–4 min), chat (~2 min).

---

## 2. CI — monólito (`AVXAE-CORE-MONOLITH/.github/workflows/ci.yml`)

**Disparo:** todo Pull Request, push em `main`/`develop` e execução manual.

| Job | O que faz |
|---|---|
| `detect-modules` | Lê o `pom.xml` raiz e monta a matriz de módulos automaticamente |
| `unit-tests` | Um job por módulo (`surefire:test`), em paralelo, com cache Maven |
| `verify` | `mvn clean verify` (unitários + integração + JaCoCo) — **gate do PR** |
| `docker-image` | Build do `Dockerfile.app` (sem push) para garantir que a imagem continua válida |

**Artefatos:** relatórios `surefire` por módulo, `jacoco-report` (HTML/XML) e `test-reports` (surefire + failsafe), retidos por 7–14 dias.

**Gate de cobertura:** `raiji-app/pom.xml` define `coverage.minimum=0.80`; o build falha abaixo disso.

---

## 3. CD — deploy AWS

### 3.1 Workflows

| Workflow | Gatilho | Função |
|---|---|---|
| `deploy-dev.yml` | push em `develop` | Deploy no ambiente dev |
| `deploy-homolog.yml` | push em `main` | Deploy no ambiente de homologação |
| `deploy.yml` | chamado pelos dois | Pipeline reutilizável |
| `rollback.yml` | manual | Volta para a imagem `previous` |
| `guardian.yml` | cron `*/10` + manual | Smoke contínuo, rollback automático ou issue |

### 3.2 Etapas do `deploy.yml`

1. **config** — lê `infra/aws/aws-config.env` (região, portas, tipo de instância).
2. **build-push** — build da imagem e push para o **ECR**, com tags `<env>-<sha>`, `<env>-current` e `<env>-previous`.
3. **deploy** — SSH na EC2, sincroniza arquivos, grava `.env` a partir dos secrets, roda `docker compose up -d`, executa health-gate e **self-rollback** se falhar.
4. **smoke** — 4 checagens em paralelo: health, realm, token e `/api/me`.
5. **release** — só publica com tudo verde; imprime a URL no sumário.

### 3.3 Guardian

A cada 10 minutos, para cada ambiente:

1. executa o smoke completo;
2. se falhar, reconfirma após um delay (evita falso positivo);
3. se confirmar, faz **rollback automático** para `<env>-previous`;
4. se não houver histórico ou o rollback falhar, **abre uma issue** de alerta.

O Guardian usa o mesmo *concurrency group* do deploy, então nunca concorre com um deploy em andamento.

### 3.4 Segredos e variáveis

- **Variables:** `AWS_EC2_HOST_DEV`, `AWS_EC2_HOST_HOMOLOG`.
- **Secrets de repositório:** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`.
- **Secrets por environment:** chave SSH, senha do banco, segredo do client admin, usuário/senha do smoke.
- Nenhum `.env` real é versionado — apenas `.env.example`.

---

## 4. CI — chat (`MESSAGE-SERVICE/.github/workflows/ci.yml`)

Adicionado nesta entrega:

| Job | Passos |
|---|---|
| `quality` | checkout → Bun 1.4.2 → `bun install --frozen-lockfile` → `tsc --noEmit` → `bun run coverage` → upload de `coverage/` |
| `mutation` | manual (`workflow_dispatch`) → `bunx stryker run` → upload de `reports/mutation/` |

**Disparo:** PR, push em `main`/`develop`/`test/**` e manual.

---

## 5. CI — front (`FRONT-PWA/.github/workflows/ci.yml`)

Adicionado nesta entrega:

| Job | Passos |
|---|---|
| `quality` | Node 22 → `npm ci --legacy-peer-deps` → `npm run lint` → `npm run coverage` → `npm run build` |
| `e2e` | manual, com input `base_url` → instala Playwright/Chromium → roda a suíte → upload do relatório |
| `mutation` | manual → `npx stryker run` → upload do relatório |

**Por que `--legacy-peer-deps`:** ver INC-03 (conflito Vitest 4 × jest-dom 8).

---

## 6. Revisão e retenção

As branches, a convenção de commits e o fluxo de Pull Request estão no documento
**Entrega, Governança e Rastreabilidade** (seção 1).

### 6.1 Proteção de branch (recomendada)

| Regra | `main` | `develop` |
|---|---|---|
| Exigir PR | ✅ | ✅ |
| Exigir status `CI` verde | ✅ | ✅ |
| Exigir 1 aprovação | ✅ | ✅ |
| Bloquear push direto | ✅ | ✅ |
| Exigir branch atualizada | ✅ | — |

### 6.2 Retenção de artefatos

| Artefato | Retenção | Motivo |
|---|---|---|
| `surefire-*` | 7 dias | Diagnóstico rápido de PR |
| `jacoco-report` | 14 dias | Evidência de cobertura |
| `test-reports` | 14 dias | Auditoria de testes |
| `front-e2e-report` | 14 dias | Evidência de sistema |
| `*-mutation` | 14 dias | Defesa do escore |

---

## 7. Evidências e validação

| Item | Situação | Evidência |
|---|---|---|
| `ci.yml` do monólito | Existente e usado nas entregas anteriores | [`evidencias/ci/monolito-ci.yml`](../evidencias/ci/monolito-ci.yml) |
| `deploy*.yml`, `guardian.yml` | Existentes, com smoke e rollback | [`evidencias/ci/`](../evidencias/ci/) |
| `ci.yml` do chat | Criado nesta entrega; comandos validados localmente | [`evidencias/ci/chat-ci.yml`](../evidencias/ci/chat-ci.yml) |
| `ci.yml` do front | Criado nesta entrega; lint/test/build/E2E validados localmente | [`evidencias/ci/front-ci.yml`](../evidencias/ci/front-ci.yml) |
| Execução no GitHub | Vermelha; ver seção 7.1 | — |

### 7.1 Últimas execuções remotas (consulta em 30/11/2026)

| Repositório | Workflow · branch | Conclusão | Data |
|---|---|---|---|
| Monólito | CI · `deploy/aws-dev` | failure | 30/11 |
| Monólito | CI · `integracao/testes` | failure | 29/11 |
| Monólito | CI · `test/evidencias` (2×) | failure | 27/11 |
| Monólito | Deploy DEV · `develop` | failure | 23/11 |
| MESSAGE-SERVICE | CI · `test/evidencias` (2×) | failure | 27/11 |
| FRONT-PWA | CI · `test/evidencias` (2×) | failure | 27/11 |

**Leitura:** o pipeline existe e roda, mas as últimas execuções remotas estão
vermelhas e a branch `test/entrega-final` não foi publicada nesta rodada.

### 7.2 Log de validação local

| Etapa do workflow | Comando | Resultado |
|---|---|---|
| Typecheck do chat | `bunx tsc --noEmit` | ✅ sem erros |
| Testes do chat | `bun run coverage` | ✅ todos passam |
| Lint do front | `npm run lint` | ✅ 0 erros (avisos) |
| Testes do front | `npm run coverage` | ✅ todos passam |
| Build do front | `npm run build` | ✅ sucesso |
| E2E | `npx playwright test` | ✅ todos passam |
| Mutação | `npx stryker run` | ✅ acima do mínimo |
| Unitários Java | `mvn test` | ⚠️ 1 falha de teste (INC-01) |
| ITs Java | `mvn verify -Dit.test='*IT'` | ⚠️ falhas de stub (INC-02/09) |

**Conclusão:** o pipeline é executável de ponta a ponta; os dois ⚠️ são os incidentes INC-01/02/09, não falhas de configuração do workflow.

---

## 8. Melhorias recomendadas

1. Rodar o smoke de carga no CI (poucos usuários, limite de p95).
2. Publicar os relatórios de cobertura no PR (comentário automático).
3. Adicionar análise estática Java (SpotBugs/Checkstyle) e SAST (CodeQL).
4. Incluir front/chat no deploy AWS (INC-07).
5. Proteger `main`/`develop` exigindo o status `CI`.
