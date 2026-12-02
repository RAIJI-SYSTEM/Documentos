# Roteiro de apresentação — Raiji

**Arquivo principal:** `Raiji-Apresentacao.pptx` (editável, 18 slides, 16:9)
**Versão para projetar:** `Raiji-Apresentacao.pdf` (fontes embutidas)
**Duração sugerida:** 18–22 min de apresentação + 5–8 min de arguição
**Público:** banca avaliadora e gestão

> Cada slide tem **notas do apresentador** no PowerPoint/Impress
> (menu *Exibir → Anotações*). Este roteiro é a versão resumida.

---

## 1. Sequência e tempos

| # | Slide | Tempo | Mensagem-chave | O que destacar |
|---:|---|---:|---|---|
| 1 | Capa | 1 min | Plataforma de caronas, encomendas e fretes, com engenharia e qualidade medidas | 3 serviços, 3 integrantes, entrega em 30/11 |
| 2 | Agenda | 1 min | Seis blocos: problema → produto → arquitetura → qualidade → operação → gestão | Não ler todos os itens; só orientar o caminho |
| 3 | Problema e proposta | 2 min | Mobilidade cara + logística informal resolvidas no mesmo veículo | “Carga viaja com as pessoas” é o diferencial |
| 4 | Personas e escopo | 2 min | Quatro públicos, um fluxo; escopo cortado de forma explícita | Mostrar que o fora do escopo foi declarado, não esquecido |
| 5 | Funcionalidades | 2 min | 42 casos de uso em 6 módulos, com evidência de teste por módulo | Apontar 2–3 módulos, não os 6 |
| 6 | Arquitetura | 2,5 min | Cliente → BFF → Kong → monólito/chat; dados separados | Keycloak, RabbitMQ e S3 na leitura do rodapé |
| 7 | Stack e decisões | 1,5 min | Stack por responsabilidade; monólito modular é decisão de time | “Não é microsserviço por moda” |
| 8 | Dados e integrações | 1,5 min | 22 tabelas, 6 coleções, regras sensíveis no servidor | Preço/assentos/capacidade nunca vêm do app |
| 9 | Estratégia de qualidade | 2 min | Quatro camadas + transversais; evidência, não promessa | Pirâmide real: 712 unitários, 155 ITs, 26 E2E |
| 10 | Resultados | 2 min | 893 execuções, 98,32% de sucesso, 0 defeitos de produção | 15 falhas = stubs/ambiente, com incidente |
| 11 | Cobertura e mutação | 2 min | 98,5% de cobertura × 79,4% de mutação no front | Insight que mudou a priorização |
| 12 | Resiliência | 2 min | Broker fora não derruba o chat; DLQ e reprocessamento provados | Limite honesto: sem outbox |
| 13 | Desempenho | 2 min | 321 → 632 → 1.225 req/s; gargalo no gerador | 12.390 req/s com 8 geradores |
| 14 | Observabilidade e CI/CD | 2 min | 90 painéis e pipeline com smoke/guardian/rollback | E2E e mutação manuais por design |
| 15 | Gestão e custos | 2 min | Marcos cumpridos, 166 commits, US$ 39–43/mês | Custo dominado por computação e IP |
| 16 | Riscos e pendências | 2 min | Tudo localizado, com impacto e ação | Não esconder: 15 testes, outbox, TLS, CI remoto |
| 17 | Lições aprendidas | 1,5 min | Cobertura ≠ detecção; stub é contrato; transparência | Escolher 2 lições e contar a história |
| 18 | Conclusão / Obrigado | 1 min | Funcional, observável e evolutivo | Abrir para perguntas |

**Total:** ~21 min. Se o tempo apertar, corte os slides 7 e 15 para 1 min e
reduza o 5 para 1,5 min.

---

## 2. Números para ter na ponta da língua

| Indicador | Valor | Onde está a evidência |
|---|---:|---|
| Execuções automatizadas | 893 | `planos de texte/10-resumo-de-teste.md` |
| Sucessos / falhas / ignorados | 877 / 15 / 1 | idem |
| Taxa de sucesso | 98,32% (877/892) | idem |
| ITs (Testcontainers) | 140/155 = 90,3% | `Testes-2026-12-01/` |
| Cobertura front / chat / deliveries | 98,5% / 89,9% / 93,6% | `planos de texte/03-relatorio-cobertura.md` |
| Mutação front / chat | 79,44% / 86,84% | `planos de texte/07-relatorio-mutacao.md` |
| E2E | 26/26 em 36 s | `Testes-2026-12-01/FRONT-PWA/` |
| Regressão | 5/134 = 3,73% e reversão total | `planos de texte/08-relatorio-regressao.md` |
| Carga 1×N (moderada) | 321 → 632 → 1.225 req/s | `planos de texte/06-relatorio-carga-escalabilidade.md` |
| Pico com 8 geradores | 12.390 req/s | idem |
| Painéis Grafana | 90 em 10 temas | `AVXAE.../observability/` |
| Commits | 166 (121 sem merges) | `planos de texte/21-governanca-gitflow-kanban.md` |
| Custos | US$ 39–43/mês; US$ 117–128 em 3 meses | `planos de texte/13-custos-e-riscos.md` |
| Incidentes | 9 (0 críticos; 1 alto: outbox) | `planos de texte/09-relatorio-incidentes.md` |
| Avaliação técnica | 4,1/5 | `planos de texte/16-avaliacao-tecnica-do-projeto.md` |

---

## 3. Perguntas prováveis da banca

| Pergunta | Resposta curta |
|---|---|
| “Por que não 100% de cobertura?” | Cobertura mede execução, não detecção. Mutação e matriz de risco priorizam o que importa; 100% seria caro e frágil. |
| “Por que o E2E é pequeno?” | Pirâmide: E2E é caro e instável. Cobrimos as jornadas de usuário; o domínio é coberto por unitários e ITs. |
| “Como provam a DLQ?” | Evidência real: a fila retém com consumidor parado; payload inválido vai para `chat.user-events.dlq`; o reprocessamento cria o usuário e zera a DLQ. |
| “Qual o gargalo?” | No pico, o gerador de carga (8 workers no mesmo host) satura; as réplicas do chat ficam em 68–73% de 1 core. |
| “O que falta para produção?” | Outbox, TLS, rate limit, backup, RDS/HA, compose completo de front/chat e testes de caos. |
| “Qual o custo?” | ~US$ 39–43/mês para dois ambientes; ~US$ 117–128 em 3 meses. |
| “O que fariam diferente?” | Isolar massa desde o início, medir mutação mais cedo e distribuir o conhecimento do front. |
| “Por que monólito e não microsserviços?” | Time de três pessoas: limites claros sem custo operacional prematuro. O chat já é separado por carga e ciclo de vida. |
| “Os 15 testes vermelhos são defeitos?” | Não. São stubs de CNH/Stripe e um mock de `save`; nenhum defeito de produção. Cada um tem incidente e ação. |

---

## 4. Antes de apresentar

- [ ] Abrir `Raiji-Apresentacao.pdf` em tela cheia e testar o projetor.
- [ ] Levar o `.pptx` em pendrive **e** o PDF (plano B se a fonte mudar).
- [ ] Conferir as notas do apresentador no modo de anotações.
- [ ] Se houver demo ao vivo: subir o compose e validar `smoke 4/4` + E2E 26/26
      (roteiro completo no documento 15, seção 4).
- [ ] Ter os relatórios de cobertura, mutação e DLQ abertos em abas separadas.
- [ ] Plano B: prints/vídeos e relatórios HTML caso a rede ou o Docker falhem.

---

## 5. De onde veio cada bloco

| Bloco | Documentos-fonte |
|---|---|
| Problema, personas, escopo | `17-visao-requisitos-arquitetura.md`, `PLANO-DE-GERENCIAMENTO-DE-PROJETO.md` |
| Funcionalidades e casos de uso | `Diagramas-Sequencia-Mermaid/README.md`, `17-visao...`, C4 |
| Arquitetura e stack | `Diagramas-C4-Completos/`, `16-avaliacao-tecnica`, `RESUMO-GERAL-DOCUMENTOS.md` |
| Dados e integrações | `Entidade relacionamento/README.md`, `DIARIO-DE-BORDO.md` |
| Qualidade e resultados | documentos 03, 04, 07, 08, 10 e `Testes-2026-12-01/` |
| Resiliência e carga | documentos 05, 06, 19, 20 |
| CI/CD e observabilidade | documento 12, `Documentos-Servicos/*/PIPELINE-CICD.md` |
| Gestão, custos e riscos | documentos 13, 14, 16, 21 e `CHECKLIST-ENTREGA-FINAL.md` |
