# Roteiro de apresentação — Raiji

**Arquivo principal:** `Raiji-Apresentacao.pptx` (editável, 31 slides, 16:9)
**Versão para projetar:** `Raiji-Apresentacao.pdf` (fontes embutidas)
**Duração sugerida:** 18–20 min de narrativa + 12–15 min de anexo (opcional) + arguição
**Público:** banca avaliadora e gestão

> **Versão simplificada:** o foco é a proposta e o produto, com o mínimo de
> termos técnicos. Arquitetura interna, cobertura, mutação, DLQ e detalhes de
> infraestrutura ficaram fora do palco — estão nos documentos de evidência para
> a arguição.

> Cada slide tem **notas do apresentador** no PowerPoint/Impress
> (menu *Exibir → Anotações*).

---

## 1. Sequência e tempos

| # | Slide | Tempo | Mensagem-chave | O que destacar |
|---:|---|---:|---|---|
| 1 | Capa | 0,5 min | Mobilidade e entregas no mesmo caminho | Equipe e proposta |
| 2 | Agenda | 0,5 min | Problema → proposta → produto → o que já funciona → perguntas | Orientar sem ler todos os itens |
| 3 | O problema | 2 min | Todo dia, muita coisa viaja sem organização | Assento vazio, carona informal, encomenda cara e carga sem controle |
| 4 | A proposta | 2,5 min | Usar o caminho que já existe | Aproveitar a viagem, gerar renda e criar confiança |
| 5 | Para quem | 2 min | Quatro necessidades, um produto | Passageiro, motorista, remetente e empresa; ganho de cada um |
| 6 | Como funciona | 2 min | Cinco passos simples, do começo ao fim | Encontrar → combinar → pagar → viajar/enviar → fechar |
| 7 | Na prática | 2 min | Três histórias que acontecem todo dia | Ana (carona), Carlos (encomenda) e empresa (frete) |
| 8 | Diferenciais | 1,5 min | O que um app de carona comum não faz | Pessoas + carga, espaço de carga, pagamento e código no app |
| 9 | Confiança | 1,5 min | Confiança não é promessa, é regra | Preço, lugar, entrega e privacidade |
| 10 | O que já funciona | 1,5 min | Produto construído e conectado | Caronas, entregas, conversa e dinheiro |
| 11 | Qualidade | 1,5 min | O que foi testado | 893 testes, 98,32%, 26/26 jornadas, 0 falhas de produto |
| 12–30 | Anexo técnico | 12–15 min | Diagramas e métricas para a arguição | C4, ER, 4 sequências, 8 slides de testes e leitura dos números |
| 31 | Conclusão / Obrigado | 1 min | Proposta clara, produto funcionando | Abrir para perguntas |

**Total:** ~18 min de narrativa. O anexo (12–23) entra só se houver tempo ou se a banca pedir detalhe.

### Anexo técnico (slides 12–30)

| # | Slide | O que mostra |
|---:|---|---|
| 12 | C4 — Contexto | Atores e sistemas externos |
| 13 | C4 — Containers | Clientes, Kong, BFF, monólito, chat e dados |
| 14 | C4 — Componentes | Módulos do monólito, chat, BFF e listener |
| 15 | C4 — Código | Agregados de carona, entrega e dinheiro |
| 16 | ER — Caronas e dinheiro | Tabelas e relações do domínio principal |
| 17 | ER — Chat e identidade | MongoDB, Keycloak e S3 |
| 18 | Sequência — Login | OIDC + PKCE, token e validação |
| 19 | Sequência — Reserva e pagamento | Reserva, aceite e Stripe |
| 20 | Sequência — Encomenda | Coleta, palavra-chave e entrega |
| 21 | Sequência — Chat e push | Anexos no S3, evento e FCM |
| 22 | Testes unitários | 712 execuções, 711 aprovados e 1 falha de mock |
| 23 | Testes de integração | 155 ITs, 140 passam, 14 falhas de stub |
| 24 | Sistema/E2E | 26/26 em desktop e mobile, 36,1 s |
| 25 | Mutação | Front 79,44% e chat 86,84%, com 82 sobreviventes |
| 26 | Regressão | 5/134 = 3,73% e reversão 134/134 |
| 27 | Carga | 321 → 632 → 1.225 req/s e eficiência 0,98/0,95 |
| 28 | Mensageria | 202 amostras, 0 falhas, DLQ e reprocessamento |
| 29 | Análise estática | 0 erros de lint/tsc, 10 violações PMD |
| 30 | Como ler os números | Cobertura ≠ detecção, gargalo e 0 defeitos de produto |

---

## 2. Números essenciais

| Indicador | Valor | Onde está a evidência |
|---|---:|---|
| Públicos conectados | 4 | `17-visao-requisitos-arquitetura.md` |
| Casos de uso | 42 em 6 módulos | `17-visao...` e catálogo de casos de uso |
| Testes realizados | 893 | `planos de texte/10-resumo-de-teste.md` |
| Aprovação | 98,32% (877/892) | idem |
| Jornadas completas | 26/26 | `Testes-2026-12-01/FRONT-PWA/` |
| Falhas de produto | 0 | idem |
| Custos estimados | US$ 39–43/mês | `planos de texte/13-custos-e-riscos.md` |
| Commits | 166 | `planos de texte/21-governanca-gitflow-kanban.md` |

> Se a banca pedir detalhe técnico: cobertura de 98,5% no front e 89,9% no chat;
> 140/155 testes de integração; mutação de 86,8% no chat e 79,4% no front; curva
> de carga 321 → 632 → 1.225 req/s; DLQ e reprocessamento comprovados. Tudo está
> nos documentos 03 a 08.

---

## 3. Perguntas prováveis da banca

| Pergunta | Resposta curta |
|---|---|
| “Qual é a proposta em uma frase?” | Usar o trajeto que já existe para levar pessoas e carga, com preço justo e confiança. |
| “Por que caronas e entregas juntas?” | O veículo já vai; assento vazio e espaço ocioso são capacidade desperdiçada. A carga aproveita o mesmo percurso. |
| “Isso não é só um app de carona?” | Não: o Raiji conecta quatro públicos, trata espaço de carga, pedidos da região, frete de empresa, códigos e repasse. |
| “Como geram confiança?” | Identidade e CNH/CNPJ conferidos, preço calculado pela plataforma, código + palavra-chave, conversa e histórico. |
| “O que já está pronto?” | Caronas, entregas, chat, pagamentos, cupom, estorno e repasse. No navegador e no Android. |
| “O que falta?” | Ajustar 15 testes, proteção para uso público, uma fila de segurança para avisos e backup/publicação completa. |
| “Os testes falharam?” | 15 falhas de ambiente ou de dados simulados; nenhuma de produto. Todas registradas com causa e correção. |
| “Quanto custa manter?” | Cerca de US$ 39–43 por mês em dois ambientes. Computação e IP dominam o custo. |
| “Por que não tem iOS?” | Ficou fora do MVP para priorizar a jornada completa no navegador e Android. Está no roadmap. |
| “Como o Raiji ganha dinheiro?” | Hoje não cobra. As hipóteses são comissão por transação, plano para empresas, destaque no mural e anúncios locais — a validar. |
| “Quem fez o quê?” | Alan em entregas/fretes/usuários; Pablo em app/login/chat/pagamentos; Fabricio em caronas/estabilidade/qualidade. Gerência compartilhada. |
| “Quanto tempo levou?” | Planejamento em setembro, construção em outubro e qualidade/entrega em novembro; 166 commits. |
| “O que fariam diferente?” | Isolar os dados de teste desde o início e distribuir mais o conhecimento do front. |

---

## 4. Antes de apresentar

- [ ] Abrir `Raiji-Apresentacao.pdf` em tela cheia e testar o projetor.
- [ ] Levar o `.pptx` em pendrive **e** o PDF (plano B).
- [ ] Conferir as notas do apresentador no modo de anotações.
- [ ] Se houver demo: subir o ambiente e validar login, carona, encomenda e chat.
- [ ] Ter os relatórios de testes e a lista de pendências à mão para a arguição.
- [ ] Plano B: prints/vídeos caso a rede ou o ambiente falhem.

---

## 5. De onde veio cada bloco

| Bloco | Documentos-fonte |
|---|---|
| Problema, proposta, personas | `17-visao-requisitos-arquitetura.md`, `PLANO-DE-GERENCIAMENTO-DE-PROJETO.md`, `DIARIO-DE-BORDO.md` |
| Jornada e cenários | `17-visao...`, `VISAO-E-REQUISITOS.md`, sequências 02–08 e 21–23 |
| Diferenciais e confiança | `17-visao...`, `VISAO-E-REQUISITOS.md`, documentos 02 e 18 |
| O que já funciona | `DEPLOY-TRES-SERVICOS.md`, `E2E-SISTEMA.md`, documentos 03 e 04 |
| Qualidade | documentos 03, 04 e 10, `Testes-2026-12-01/` |
| O que falta e próximos passos | `CHECKLIST-ENTREGA-FINAL.md`, documentos 09, 13 e 16 |
