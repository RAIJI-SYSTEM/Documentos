# Roteiro de apresentação — Raiji

**Arquivo principal:** `Raiji-Apresentacao.pptx` (editável, 22 slides, 16:9)
**Versão para projetar:** `Raiji-Apresentacao.pdf` (fontes embutidas)
**Duração sugerida:** 24–26 min de apresentação + 5–8 min de arguição
**Público:** banca avaliadora e gestão

> **Foco do deck:** a proposta vem antes da implementação. Os slides 3 a 10
> explicam o problema, o valor, os públicos, a jornada, os cenários, os
> diferenciais e as garantias do produto. Os slides 11 a 22 mostram que a
> proposta funciona e como ela evolui.

> Cada slide tem **notas do apresentador** no PowerPoint/Impress
> (menu *Exibir → Anotações*). Este roteiro é a versão resumida.

---

## 1. Sequência e tempos

| # | Slide | Tempo | Mensagem-chave | O que destacar |
|---:|---|---:|---|---|
| 1 | Capa | 0,5 min | Plataforma que transforma trajetos em caronas, entregas e renda | Proposta no subtítulo; chips com públicos e casos de uso |
| 2 | Agenda | 0,5 min | Proposta → públicos → diferenciais → arquitetura → evidências → evolução | Orientar o caminho, sem ler todos os itens |
| 3 | Contexto e problema | 1,5 min | Deslocar pessoas e coisas ainda é caro e desorganizado | 4 dores: custo, confiança, frete caro e carga sem controle |
| 4 | Proposta de valor | 2 min | Uma plataforma, dois fluxos: pessoas e carga | 3 pilares: aproveitar trajeto, gerar renda, criar confiança |
| 5 | Públicos | 1,5 min | Quatro personas, um fluxo integrado | Passageiro, motorista, remetente e empresa; escopo declarado |
| 6 | Jornada | 1,5 min | A jornada é a mesma; muda o que vai junto | Descobrir → combinar → pagar → executar → fechar |
| 7 | Cenários | 1,5 min | Três histórias, uma mesma exigência de confiança | Carona urbana, encomenda e frete PJ |
| 8 | Funcionalidades | 1,5 min | Seis módulos cobrem a jornada inteira | 42 casos de uso e evidência de teste por módulo |
| 9 | Diferenciais | 1,5 min | O que um app de carona comum não faz | Carga no mesmo trajeto, mural, frete PJ, códigos e repasse |
| 10 | Garantias | 1 min | A confiança é regra no produto | Preço, capacidade, entrega e privacidade no servidor |
| 11 | Arquitetura | 1,5 min | Como a proposta se sustenta em três serviços | BFF → Kong → monólito/chat; dados separados |
| 12 | Estratégia de qualidade | 1 min | A proposta só vale se funcionar | 4 camadas + transversais; evidência, não promessa |
| 13 | Resultados | 1,5 min | 893 execuções, 98,32% de sucesso | 15 falhas de teste/ambiente; 0 defeitos de produção |
| 14 | Cobertura e mutação | 1 min | 98,5% de cobertura × 79,4% de mutação no front | Cobertura mede execução; mutação mede detecção |
| 15 | Resiliência | 1 min | Broker fora não derruba o chat; DLQ comprovada | Limite honesto: sem outbox |
| 16 | Desempenho | 1 min | 321 → 632 → 1.225 req/s; gargalo no gerador | 12.390 req/s com 8 geradores |
| 17 | Observabilidade e CI/CD | 1 min | 90 painéis e pipeline com smoke/guardian/rollback | E2E e mutação manuais por design |
| 18 | Gestão e custos | 1 min | Marcos cumpridos, 166 commits, US$ 39–43/mês | Custo dominado por computação e IP |
| 19 | Riscos e pendências | 1 min | Tudo localizado, com impacto e ação | 15 testes, outbox, TLS, CI remoto, deploy AWS |
| 20 | Evolução | 1 min | A proposta não termina no MVP | Agora consolida, depois completa a jornada, por fim escala |
| 21 | Lições aprendidas | 1 min | Cobertura ≠ detecção; stub é contrato; transparência | Escolher 2 lições e contar a história |
| 22 | Conclusão / Obrigado | 1 min | Proposta clara, execução comprovada, evolução mapeada | Abrir para perguntas |

**Total:** ~25 min. Se o tempo apertar (15 min), mantenha os slides 3–10 e 13 e
reduza cobertura, resiliência e desempenho a um único bloco oral.

---

## 2. Números para ter na ponta da língua

| Indicador | Valor | Onde está a evidência |
|---|---:|---|
| Públicos conectados | 4 | `17-visao-requisitos-arquitetura.md` |
| Casos de uso | 42 em 6 módulos | `17-visao...`, catálogo de casos de uso |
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
| “Qual é a proposta em uma frase?” | Usar o trajeto que já existe para levar pessoas e carga, com confiança e preço justo. |
| “Por que caronas e entregas juntas?” | O veículo já vai; assento vazio e espaço ocioso são capacidade desperdiçada. A carga aproveita o mesmo percurso. |
| “Isso não é só um app de carona?” | Não: o Raiji conecta quatro públicos, trata capacidade de carga, mural regional, frete PJ, códigos e repasse. |
| “Como geram confiança?” | Identidade e CNH/CNPJ validados, preço no servidor, código + palavra-chave, chat e histórico. |
| “O que é diferencial e o que é promessa?” | Diferencial é o modelo (pessoas + carga). Promessa é o que está implementado e testado; o roadmap separa o que vem depois. |
| “Por que não 100% de cobertura?” | Cobertura mede execução, não detecção. Mutação e matriz de risco priorizam o que importa. |
| “Como provam a DLQ?” | A fila retém com consumidor parado; payload inválido vai para `chat.user-events.dlq`; o reprocessamento cria o usuário e zera a DLQ. |
| “Qual o gargalo?” | No pico, o gerador de carga (8 workers no mesmo host) satura; as réplicas do chat ficam em 68–73% de 1 core. |
| “O que falta para produção?” | Outbox, TLS, rate limit, backup, RDS/HA, compose completo de front/chat e testes de caos. |
| “Qual o custo?” | ~US$ 39–43/mês para dois ambientes; ~US$ 117–128 em 3 meses. |
| “O que fariam diferente?” | Isolar massa desde o início, medir mutação mais cedo e distribuir o conhecimento do front. |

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
| Problema, proposta de valor, personas, escopo | `17-visao-requisitos-arquitetura.md`, `PLANO-DE-GERENCIAMENTO-DE-PROJETO.md`, `DIARIO-DE-BORDO.md` |
| Jornada, cenários e diferenciais | `17-visao...`, `VISAO-E-REQUISITOS.md`, sequências 02–08 e 21–23 |
| Funcionalidades e garantias | `17-visao...`, `VISAO-E-REQUISITOS.md`, documentos 02 e 18 |
| Arquitetura e stack | `Diagramas-C4-Completos/`, `16-avaliacao-tecnica`, `RESUMO-GERAL-DOCUMENTOS.md` |
| Qualidade e resultados | documentos 03, 04, 07, 08, 10 e `Testes-2026-12-01/` |
| Resiliência e carga | documentos 05, 06, 19, 20 |
| CI/CD e observabilidade | documento 12, `Documentos-Servicos/*/PIPELINE-CICD.md` |
| Gestão, custos e riscos | documentos 13, 14, 16, 21 e `CHECKLIST-ENTREGA-FINAL.md` |
| Evolução | `DIARIO-DE-BORDO.md` (fora do MVP) e backlog do documento 16 |
