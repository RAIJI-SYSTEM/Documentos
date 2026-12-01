# Plano de Gerenciamento de Projeto — Raiji

**Versão:** 2.1 · **Data:** 30/11/2026
**Projeto:** Raiji
**Equipe:** Alan David, Pablo Murilo e Fabricio Guilherme
**Gerência:** compartilhada pelos três integrantes

---

## 1. Estratégia de gestão

A gestão do projeto adota uma abordagem **híbrida**:

- **macroplanejamento preditivo** para escopo, marcos, prioridades e critérios de
  aceite;
- **execução iterativa e incremental** em sprints de duas semanas;
- **decisões colegiadas** entre os três integrantes;
- **gerência compartilhada por domínio** (cronograma, qualidade/riscos e
  comunicação), sem concentrar todas as decisões em uma única pessoa.

### 1.1 Ciclo de acompanhamento

| Ritual | Frequência | Objetivo |
|---|---|---|
| Daily assíncrono | Diária | Feito, farei e impedimentos |
| Ponto de encontro | Semanal | Decisões, riscos e prioridades |
| Planejamento de sprint | Quinzenal | Seleção e detalhamento das atividades |
| Revisão de sprint | Quinzenal | Demonstração do incremento |
| Retrospectiva | Mensal | Melhoria contínua do processo |

### 1.2 Estratégias de qualidade e controle

- **Git Flow** com branches `main`, `develop`, `feature/*`, `test/*` e `fix/*`.
- **Pull Requests e code review** antes da integração.
- **Pipeline de CI/CD** como gate de build, testes, cobertura e imagem.
- **Definition of Done** com critérios de aceite, revisão e documentação.
- **Gestão de riscos** por registro, revisão periódica e plano de resposta.
- **Evidências versionadas** de testes, cobertura, mutação, carga e deploy.
- **Documentação viva** atualizada a cada entrega.

---

## 2. Ferramentas de gestão

| Ferramenta | Uso no gerenciamento |
|---|---|
| **Git/GitHub** | Versionamento, branches, histórico de commits e rastreabilidade |
| **GitHub Pull Requests** | Revisão de código, discussão e aprovação de mudanças |
| **GitHub Projects (Kanban)** | Backlog, priorização, status, responsáveis e prazos |
| **GitHub Actions** | Automação de build, testes, cobertura, imagem e deploy |
| **Docker Compose** | Padronização dos ambientes de desenvolvimento e homologação |
| **Maven / Vitest / Playwright / Locust / StrykerJS** | Execução e evidência dos gates de qualidade |
| **Prometheus / Grafana** | Monitoramento de saúde, latência e capacidade |
| **Mermaid / draw.io** | Diagramas de arquitetura, sequência, dados e casos de uso |
| **Google Docs / Drive** | Atas, decisões, relatórios e compartilhamento com a banca |
| **Discord / WhatsApp** | Comunicação diária, alinhamento e avisos rápidos |

---

## 3. Partes interessadas e comunicação

| Parte interessada | Interesse no projeto | Canal |
|---|---|---|
| Equipe | Entregar o produto e cumprir os marcos | Daily, reunião semanal e GitHub |
| Professor/avaliador | Acompanhar gestão, qualidade e evolução | Demonstrações, relatórios e repositório |
| Usuários-alvo | Validar usabilidade e fluxos principais | Sessões de demonstração |
| Administrador | Validar regras de operação e moderação | Revisões de requisitos |
| Provedores externos | Disponibilidade das integrações | Monitoramento e suporte |

**Estratégia de comunicação:** registrar decisões por escrito, manter o board
atualizado, comunicar impedimentos no daily e apresentar o incremento nas
revisões. Mudanças de escopo ou prazo são comunicadas na revisão seguinte.

---

## 4. Controle de mudanças

1. Registrar a solicitação como issue.
2. Avaliar impacto em prazo, escopo, qualidade e riscos.
3. Decidir em colegiado, com o responsável do domínio impactado.
4. Atualizar backlog, cronograma, plano de testes e registro de riscos.
5. Comunicar a decisão na revisão de sprint.

**Critério de prioridade:** primeiro o que afeta dinheiro, identidade ou perda de
dados; depois o fluxo principal do usuário; por último, melhorias secundárias.

---

## 5. Indicadores de acompanhamento

| Indicador | Como é acompanhado | Uso na gestão |
|---|---|---|
| Aderência aos marcos | Datas planejadas × realizadas | Acionar replanejamento ou corte de escopo |
| Throughput do Kanban | Cards concluídos por sprint | Ajustar capacidade e prioridades |
| Status do CI/CD | Execuções do GitHub Actions | Bloquear merge/deploy com pipeline vermelho |
| Cobertura e mutação | Relatórios dos gates | Avaliar eficácia dos testes |
| Riscos abertos | Registro de riscos | Definir respostas e responsáveis |
| PRs e revisões | Histórico do GitHub | Medir fluxo de integração e code review |
| Documentação | Checklist de entrega | Garantir evidências e rastreabilidade |

---

## 6. Encerramento

O encerramento do projeto considera:

- critérios de aceite das entregas atendidos ou com ressalvas registradas;
- documentação, evidências e artefatos arquivados no repositório;
- apresentação final e demonstração do sistema;
- registro de lições aprendidas e pendências para evolução;
- transferência de conhecimento por meio dos documentos e do histórico Git.

**Critério de aceite final:** demonstração com smoke test aprovado, suíte de
testes executada e ressalvas registradas no checklist de entrega.
