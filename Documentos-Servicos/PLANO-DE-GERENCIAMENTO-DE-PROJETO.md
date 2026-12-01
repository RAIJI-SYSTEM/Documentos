# Plano de Gerenciamento de Projeto — Raiji

## 1. Modelo de gestão adotado

A gerência foi **compartilhada pelos três integrantes**, com divisão por domínio:

- **Alan David** — cronograma, indicadores e acompanhamento das entregas;
- **Pablo Murilo** — comunicação, documentação e demonstrações;
- **Fabricio Guilherme** — riscos, qualidade, testes e controle de mudanças.

As decisões relevantes eram **colegiadas**. Cada integrante conduzia o domínio
sob sua responsabilidade e levava decisões, impedimentos e riscos para o ponto
de encontro semanal.

A condução combinou **planejamento macro** (escopo, marcos e critérios de
aceite) com **execução iterativa em sprints de duas semanas**, permitindo
ajustar prioridades sem perder a data final.

---

## 2. Planejamento e acompanhamento

O trabalho foi organizado em **backlog priorizado** e acompanhado em **Kanban no
GitHub Projects**, com colunas de backlog, a fazer, em andamento, em revisão e
concluído. Cada card registrava atividade, responsável, status, progresso e
datas.

O ciclo de acompanhamento foi:

| Ritual | Frequência | Como era usado |
|---|---|---|
| Daily assíncrono | Diária | Feito, farei e impedimentos |
| Ponto de encontro | Semanal | Decisões, riscos e prioridades |
| Planejamento de sprint | Quinzenal | Seleção e detalhamento das atividades |
| Revisão de sprint | Quinzenal | Demonstração do incremento |
| Retrospectiva | Quinzenal e mensal | Ajustes do processo ao fim de cada sprint e revisão consolidada mensal, com lições aprendidas |

O progresso era medido por **aderência aos marcos**, **throughput do Kanban**,
**status do pipeline**, **riscos abertos** e **pendências de documentação**.
Desvios de prazo ou de escopo eram tratados na reunião semanal.

---

## 3. Execução e colaboração

A execução seguiu **Git Flow**:

- `main` — versão estável/homologação;
- `develop` — integração;
- `feature/*` — desenvolvimento por história;
- `test/*` — cobertura, mensageria, carga, E2E e observabilidade;
- `fix/*` — correções pontuais.

As mudanças entravam por **Pull Request**, com revisão de outro integrante,
build e testes antes do merge. Os commits seguiam convenção (`feat`, `fix`,
`test`, `ci`, `docs`, `chore`).

As ferramentas de apoio foram usadas para executar o processo, não como fim:
GitHub para versionamento e revisão, GitHub Projects para o Kanban, GitHub
Actions para os gates de CI/CD, Docker Compose para padronizar ambientes e
Mermaid/draw.io para manter a documentação técnica sincronizada.

A documentação era atualizada a cada entrega, com decisões, evidências e
pendências registradas no repositório.

---

## 4. Controle de qualidade

A qualidade foi tratada como **gate de processo**:

- todo Pull Request passava por build, testes e revisão;
- o pipeline verificava compilação, testes, cobertura e imagem;
- a cobertura e a mutação eram acompanhadas como indicadores de eficácia;
- falhas de teste e incidentes eram registrados, classificados e priorizados;
- as evidências de execução eram arquivadas junto à documentação.

A **Definition of Done** exigia critérios de aceite atendidos, revisão feita,
testes verdes e documentação atualizada. Quando um gate falhava, o merge ou o
deploy era bloqueado até a correção.
