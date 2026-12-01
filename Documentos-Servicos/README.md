# Documentos por serviço — entrega final

**Data da geração:** 30/11/2026
**Projeto:** Raiji — plataforma de caronas e entregas
**Serviços:** `AVXAE-CORE-MONOLITH`, `FRONT-PWA`, `MESSAGE-SERVICE`

Esta pasta reúne os documentos que faltavam para a **2ª entrega** do Projeto
Integrador, gerados a partir da execução real do sistema na máquina local
(homologação local) e das evidências coletadas em 30/11/2026.

## Estrutura

```
Documentos-Servicos/
├── ANALISE-DOCUMENTOS-ANEXADOS.md
├── CHECKLIST-ENTREGA-FINAL.md
├── DEPLOY-TRES-SERVICOS.md
├── DIARIO-DE-BORDO.md
├── PLANO-DE-GERENCIAMENTO-DE-PROJETO.md
├── AVXAE-CORE-MONOLITH/
│   ├── VISAO-E-REQUISITOS.md
│   ├── QUALIDADE-E-COBERTURA.md
│   ├── ANALISE-ESTATICA.md
│   ├── PIPELINE-CICD.md
│   ├── DEPLOY-E-DEMONSTRACAO.md
│   └── KANBAN-E-CODE-REVIEW.md
├── FRONT-PWA/
│   ├── QUALIDADE-E-COBERTURA.md
│   ├── E2E-SISTEMA.md
│   ├── ANALISE-ESTATICA.md
│   └── PIPELINE-CICD.md
├── MESSAGE-SERVICE/
│   ├── QUALIDADE-E-COBERTURA.md
│   ├── MENSAGERIA-E-RESILIENCIA.md
│   ├── ANALISE-ESTATICA.md
│   └── PIPELINE-CICD.md
└── _evidencias/          logs, resultados e JSONs usados nos relatórios
```

## Resultados desta rodada

| Verificação | Resultado |
|---|---|
| Stack local (monólito + Keycloak + Kong + RabbitMQ + RustFS + chat + front) | No ar |
| Smoke test (health, realm, token, `/api/me`) | **4/4 PASS** |
| Front — Vitest | **238/238**, cobertura de linhas **98,50%** |
| Chat — Vitest | **134/134**, cobertura de linhas **89,88%** |
| Monólito — unitários | **340 executados / 339 passam / 1 falha conhecida** (`DeliveryServiceTest`) |
| Front — E2E Playwright | **26/26**, desktop + mobile, 36,1 s |
| Front — lint | **0 erros**, 25 avisos |
| Chat — typecheck | **0 erros** |
| Monólito — PMD 7.3 | **10 violações** (6 em `raiji-rides`, 4 em `raiji-deliveries`) |
| Front — build de produção | **Sucesso** |
| GitHub Actions (remoto) | Últimas execuções: **failure** (ver cada `PIPELINE-CICD.md`) |

> **Transparência:** a execução foi feita em ambiente local/homologação. Não
> houve deploy nem demonstração na URL de produção da AWS. Os documentos
> registram essa limitação em vez de declarar produção não comprovada.

## Evidências

Os arquivos brutos usados nos relatórios estão em [`_evidencias/`](_evidencias/):

- `front-coverage.log`, `chat-coverage.log`, `monolith-test.log`;
- `front-lint.log`, `chat-tsc.log`, `monolith-pmd.log`, `front-build.log`;
- `e2e.log`, `e2e-results.json`, `e2e-results.xml`;
- `smoke-test.log`, `docker-ps.txt`, `docker-compose-ps.txt`;
- `gh-runs-*.json` e `gh-prs-*.json` (GitHub Actions e Pull Requests);
- `pmd-rides.xml`, `pmd-deliveries.xml`.
