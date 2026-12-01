# Kanban e Code Review — Raiji

**Data:** 30/11/2026
**Base:** histórico Git dos três repositórios, Pull Requests no GitHub e
documentos `planos de texte/14-matriz-raci-por-etapa.md` e
`21-governanca-gitflow-kanban.md`.
**Evidências:** [`../_evidencias/gh-prs-AVXAE-CORE-MONOLITH.json`](../_evidencias/gh-prs-AVXAE-CORE-MONOLITH.json),
[`gh-prs-MESSAGE-SERVICE.json`](../_evidencias/gh-prs-MESSAGE-SERVICE.json),
[`gh-prs-FRONT-PWA.json`](../_evidencias/gh-prs-FRONT-PWA.json).

---

## 1. Git Flow

| Branch | Papel |
|---|---|
| `main` | Produção/homologação |
| `develop` | Integração |
| `feature/*` | Desenvolvimento por história |
| `test/*` | Qualidade (cobertura, mensageria, carga, E2E) |
| `fix/*` | Correções |

A branch de entrega avaliada é `test/entrega-final`; ela integra os testes,
carga, observabilidade e E2E.

---

## 2. Contribuição por integrante

| Contribuidor | Monólito | Chat | Front | Total |
|---|---:|---:|---:|---:|
| Pablo Murilo | 15 | 6 | 22 | **43** |
| Fabricio S. | 38 | 2 | 2 | **42** |
| Alan David | 55 | 0 | 0 | **55** |
| openCode (assistido) | 18 | 5 | 3 | **26** |
| **Total** | **126** | **13** | **27** | **166** |

> Os números vêm de `git shortlog -sn --all` e batem com os documentos 14 e 21.

---

## 3. Kanban reconstruído

O board do GitHub Projects **não está exportado/versionado** no repositório.
Para não deixar a entrega sem evidência, a tabela abaixo reconstrói as
atividades a partir dos commits e PRs. Ela **não substitui** o print do board
oficial; serve como registro auditável do que foi feito.

| Coluna | Atividades | Responsável | Período | Status |
|---|---|---|---|---|
| Backlog | Requisitos, histórias e casos de uso | Equipe | 01/09–29/09 | Concluído |
| A fazer | Arquitetura C4, plano de teste, casos iniciais | Fabricio/Alan | 29–30/09 | Concluído |
| Em andamento | Monólito (users, rides, deliveries) | Alan/Fabricio | 10–23/11 | Concluído |
| Em andamento | Chat, grupos, anexos e eventos | Pablo | 06–22/11 | Concluído |
| Em andamento | Front/PWA, BFF, pagamentos e board | Pablo | 05/10–23/11 | Concluído |
| Em revisão | PRs de entregas, usuários, rides e chat | Alan/Pablo | 19–22/11 | Mergeados |
| Em revisão | Cobertura, mutação, E2E, mensageria e carga | Fabricio/Qualidade | 25–29/11 | Concluído |
| Concluído | Documentação final e evidências | Fabricio/Qualidade | 29–30/11 | Concluído (com ressalvas) |

**Pendência:** anexar o export/print do GitHub Projects com as colunas,
status, progresso, datas de início/fim e autor de cada card.

---

## 4. Pull Requests e code review

### 4.1 Monólito

Consulta `gh pr list --state all` retornou **20 PRs** recentes, todos
`MERGED`. Exemplos:

| PR | Título | Autor | Reviews |
|---:|---|---|---:|
| #81 | testes e documentação de entregas | Alan | 0 |
| #80 | histórico e acompanhamento de entregas | Alan | 0 |
| #79 | ciclo de confirmação de entregas | Alan | 0 |
| #78 | estrutura de confirmação | Alan | 0 |
| #77 | testes e relatório de cobertura | Alan | 0 |
| #76 | endpoints de aceite/recusa | Alan | 0 |
| #75 | aceite e recusa de encomendas | Alan | 0 |
| #74 | estrutura de aceite e frete | Alan | 0 |
| #73 | testes da API e regras | Alan | 0 |
| #72 | API de solicitação e consulta | Alan | 0 |

### 4.2 Chat

| PR | Título | Autor | Reviews |
|---:|---|---|---:|
| #2 | adding new models and a few routes | Pablo | 0 |

### 4.3 Front

Nenhum PR retornado pela API (`gh pr list` vazio).

### 4.4 Leitura

- O fluxo de **Pull Request existe** e foi usado no monólito e no chat.
- **Não há revisões formais registradas** (`reviews: []` em todos os PRs).
- O front não tem PRs registrados; o histórico é de commits diretos.
- A exigência de “code review para compartilhar conhecimento” está
  **parcialmente atendida**: há PRs, mas não há aprovação/revisão registrada.

---

## 5. Ações para a entrega

1. Exportar o board do GitHub Projects (print/CSV) e anexar.
2. Registrar revisores e aprovações nos PRs, ou documentar a revisão informal.
3. Abrir PR para as mudanças de front/chat que hoje estão em commits diretos.
4. Manter a tabela de commits por integrante como evidência complementar.
