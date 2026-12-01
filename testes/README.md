# Índice de Evidências

**Projeto:** Raiji · **Data:** 29/11/2026

Cada arquivo abaixo foi gerado por uma execução real e é referenciado nos documentos de `../qualidade/`.

| Pasta | Arquivo | O que comprova | Como foi gerado |
|---|---|---|---|
| `cobertura/` | `front-vitest.log` | Suíte e cobertura do front (resultado no doc. 03) | `cd FRONT-PWA && npx vitest run --coverage` |
| `cobertura/` | `chat-vitest.log` | Suíte e cobertura do chat (resultado no doc. 03) | `cd MESSAGE-SERVICE && bun run coverage` |
| `cobertura/` | `front-coverage-summary.json` | Cobertura por arquivo (formato JSON) | `@vitest/coverage-v8` |
| `cobertura/` | `chat-coverage-summary.json` | Cobertura por arquivo (formato JSON) | `@vitest/coverage-v8` |
| `cobertura/` | `front-lint.log` | ESLint sem erros (25 avisos) | `npm run lint` |
| `cobertura/` | `front-build.log` | Build de produção do Next concluído | `npm run build` |
| `e2e/` | `index.html` | Relatório navegável dos cenários E2E | `npx playwright test` |
| `e2e/` | `results.json` | Estatísticas da execução (expected/unexpected/flaky) | Reporter JSON |
| `e2e/` | `results.xml` | Resultado em JUnit XML para CI | Reporter JUnit |
| `java-it/` | `unitarias-deliveries.log` | Unitários de `raiji-deliveries` | `mvn -pl raiji-deliveries -am test` |
| `java-it/` | `it-keycloak.log` | Amostra de ITs com Testcontainers (1 passa, 5 falham) | `mvn verify -Dit.test=JornadaCompletaE2EIT,ReservaE2EIT` |
| `java-it/` | `it-full.log` | Execução completa dos ITs (resultado no doc. 03) | `mvn verify -Dit.test='*IT'` |
| `mutacao-front/` | `mutation.json` | Escore e mutantes sobreviventes do front (doc. 07) | `npx stryker run` |
| `mutacao-front/` | `index.html` | Relatório HTML navegável | Stryker HTML reporter |
| `mutacao-chat/` | `mutation.json` | Escore e mutantes sobreviventes do chat (doc. 07) | `npx stryker run` |
| `mutacao-chat/` | `index.html` | Relatório HTML navegável | Stryker HTML reporter |
| `regressao/` | `regressao-chat.log` | Falhas detectadas após quebra proposital (doc. 08) | `bun run test` com código alterado |
| `regressao/` | `regressao-chat-revert.log` | Suíte verde após reverter a alteração | `bun run test` |
| `mensageria/` | `dlq-e-retencao.md` | Retenção, DLQ e reprocessamento com comandos e saídas | RabbitMQ Management API + `rabbitmqctl` |
| `carga/` | `SCALE-chat.md` | Metodologia e resultados do comparativo 1×N | Relatório da suíte Locust |
| `carga/` | `RELATORIO-ESCALABILIDADE.md` | Ponte para os documentos 06 e 20 (relatório completo e análise no Grafana) | — |
| `ci/` | `monolito-ci.yml`, `monolito-deploy.yml`, `monolito-guardian.yml` | Pipeline, deploy, guardian e rollback | Workflows do repositório |
| `ci/` | `chat-ci.yml`, `front-ci.yml` | CI criado nesta entrega | Workflows novos |

---

## Como reproduzir em 5 comandos

```bash
cd FRONT-PWA && npm ci --legacy-peer-deps && npm run coverage && npm run build
cd ../MESSAGE-SERVICE && bun install --frozen-lockfile && bun run coverage
cd ../FRONT-PWA/e2e && npm ci && npx playwright install chromium && npx playwright test
cd ../../AVXAE-CORE-MONOLITH && mvn -B -ntp test
cd ../FRONT-PWA && npx stryker run
```

> Requisitos: Docker, Node 22, Bun 1.4, Java 21 e Maven 3.9. O stack completo sobe com `docker compose up -d` em `AVXAE-CORE-MONOLITH/`.
