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
| Retrospectiva | Mensal | Ajustes no processo e lições aprendidas |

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

---

## 5. Comunicação

A comunicação foi organizada em três níveis:

- **equipe:** daily assíncrono, reunião semanal e revisão de sprint;
- **avaliador:** demonstrações periódicas, relatórios e repositório atualizado;
- **usuários/validação:** sessões de demonstração dos fluxos principais.

Decisões e impedimentos eram registrados por escrito. Mudanças de prioridade
eram comunicadas na revisão seguinte, com o impacto correspondente.

---

## 6. Gestão de riscos e mudanças

Os riscos eram mantidos em registro, revisados periodicamente e associados a um
responsável e a uma resposta. Os principais riscos acompanhados envolveram
prazo, ambiente, integrações externas, qualidade dos testes e continuidade do
conhecimento.

Mudanças seguiam o fluxo:

1. registro como issue;
2. avaliação de impacto em prazo, escopo, qualidade e riscos;
3. decisão colegiada;
4. atualização do backlog, cronograma e plano de testes;
5. comunicação na revisão seguinte.

A prioridade era: primeiro dinheiro, identidade e perda de dados; depois o fluxo
principal do usuário; por último, melhorias secundárias.

---

## 7. Encerramento

O encerramento foi conduzido com checklist de entrega, conferência das
evidências, atualização dos documentos e demonstração final. As pendências
conhecidas foram registradas com impacto e ação, e as lições aprendidas foram
incorporadas aos relatórios de qualidade.

A entrega foi considerada concluída com a documentação consolidada, o histórico
Git preservado e a demonstração do sistema realizada com as ressalvas
registradas.
