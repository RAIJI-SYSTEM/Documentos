# Governança, Git Flow, Kanban e Evidências de Commits — Raiji

**Documento:** 21 · **Data:** 30/11/2026
**Objetivo:** registrar as práticas de gestão e colaboração exigidas: Kanban, Git Flow, commits por integrante, Pull Requests/code review e pipeline.

---

## 1. Repositórios e branches

| Repositório | Branch principal | Branch de integração | Branch de entrega |
|---|---|---|---|
| `AVXAE-CORE-MONOLITH` | `main` | `develop` | `test/entrega-final` |
| `MESSAGE-SERVICE` | `main` | `develop` | `test/entrega-final` |
| `FRONT-PWA` | `main` | `develop` | `test/entrega-final` |

**Git Flow adotado:**

```
main        ●──────────────●──────────────●
             \            /              /
develop       ●──●──●──●──●──●──●──●──●──●
                 \     /     \     /
feature/*         ●───●       ●───●
test/*            (cobertura, mensageria, performance, E2E)
fix/*             correções pontuais
```

- `feature/*`: desenvolvimento por história/issue.
- `test/*`: trabalho de qualidade (cobertura, mensageria, carga, E2E).
- `fix/*`: correções.
- Merge sempre via **Pull Request**.

---

## 2. Commits por integrante (evidência)

| Contribuidor | Monólito | Chat | Front | Total | Sem merges | Período |
|---|---:|---:|---:|---:|---:|---|
| Pablo Murilo | 15 | 6 | 22 | **43** | 38 | 05/10 – 23/11 |
| Fabricio S. | 38 | 2 | 2 | **42** | 29 | 11/10 – 29/11 |
| Alan David | 55 | 0 | 0 | **55** | 28 | 14/10 – 22/11 |
| openCode (assistido) | 18 | 5 | 3 | **26** | 26 | 25–26/11 |
| **Total** | **126** | **13** | **27** | **166** | **121** | — |

**Leitura:** a contribuição é distribuída por domínio; o front concentra-se em Pablo e a qualidade em sessões assistidas. A matriz RACI (documento 14) detalha os papéis.

---

## 3. Pull Requests e code review

| Evidência | Onde |
|---|---|
| PRs #65–#81 (entregas, histórico, confirmação) | `AVXAE-CORE-MONOLITH` (commits de merge de Alan) |
| PR #2 (estrutura inicial do chat) | `MESSAGE-SERVICE` |
| PRs de integração (chat/Kong, parte 2) | `AVXAE-CORE-MONOLITH` (commits de Pablo) |
| Merge de `test/coverage-vitest-jacoco` em `test/entrega-final` | Monólito e chat (Fabricio) |

**Rotina de review:** todo merge passa por PR; o revisor confere build, testes e escopo. O histórico de merges é a evidência objetiva.

---

## 4. Kanban

**Ferramenta sugerida:** GitHub Projects (board do repositório).

| Coluna | Critério de saída |
|---|---|
| **Backlog** | História priorizada e estimada |
| **A fazer** | Critérios de aceite definidos |
| **Em andamento** | Branch criada e desenvolvimento ativo |
| **Em revisão** | PR aberto, CI verde, revisor designado |
| **Concluído** | Merge na `develop`, critérios atendidos |

**Campos do card:** título, descrição, responsável, data de início, data de fim, progresso, labels (`feat`, `test`, `infra`, `bug`).

> O board é mantido no GitHub Projects; este documento registra o modelo e as regras. Para a entrega, anexar o export/print do board com as colunas e os cards.

---

## 5. Convenção de commits

| Prefixo | Uso | Exemplo |
|---|---|---|
| `feat` | Nova funcionalidade | `feat(rides): API de publicação de caronas` |
| `fix` | Correção | `fix(observabilidade): corrige keycloak` |
| `test` | Testes | `test: suite Vitest com cobertura` |
| `ci` | Pipeline | `ci(cd): aplica correções do CD` |
| `chore` | Manutenção | `chore: atualiza bun.lock` |
| `docs` | Documentação | `docs: plano de teste` |

**Benefício:** histórico legível, rastreável por issue e por área.

---

## 6. Pipeline e qualidade no merge

| Gate | Onde |
|---|---|
| Build + testes + cobertura (80%) | `AVXAE-CORE-MONOLITH/.github/workflows/ci.yml` |
| Typecheck + testes + cobertura | `MESSAGE-SERVICE/.github/workflows/ci.yml` |
| Lint + testes + build | `FRONT-PWA/.github/workflows/ci.yml` |
| Deploy + smoke + rollback | `deploy*.yml`, `guardian.yml`, `rollback.yml` |

Detalhes no documento 12.

---

## 7. Evidências a anexar na apresentação

- [ ] Print/export do board Kanban (colunas e cards)
- [ ] Lista de PRs com revisores e status
- [ ] Gráfico de commits por integrante (`git shortlog -sn --all`)
- [ ] Histórico de branches (`git branch -a`)
- [ ] Pipeline verde no GitHub Actions

```bash
# comandos para gerar as evidências
git shortlog -sn --all
git branch -a
git log --merges --oneline | head -30
```

---

## 8. Observações

- O board não é versionado no repositório; deve ser exportado para a entrega.
- O autor `openCode` representa sessões assistidas; o revisor humano está registrado no PR.
- A branch `test/entrega-final` integra os testes, a carga, a observabilidade e o E2E.
