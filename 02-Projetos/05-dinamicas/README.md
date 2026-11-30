# Diagramas dinâmicos

**Pergunta:** como os containers colaboram nos fluxos críticos?

## Arquivos

| Arquivo | Fluxo |
|---|---|
| [`C4-Dinamica-01-Login.drawio`](C4-Dinamica-01-Login.drawio) | login web/Android com OIDC + PKCE |
| [`C4-Dinamica-02-Reserva-Aceite.drawio`](C4-Dinamica-02-Reserva-Aceite.drawio) | pedido de vaga, bagagem e aceite com lock |
| [`C4-Dinamica-03-Pagamento-Estorno.drawio`](C4-Dinamica-03-Pagamento-Estorno.drawio) | PaymentIntent, webhook e estorno |
| [`C4-Dinamica-04-Carona-Grupo-Chat.drawio`](C4-Dinamica-04-Carona-Grupo-Chat.drawio) | ciclo da carona e grupo no chat |
| [`C4-Dinamica-05-Encomenda.drawio`](C4-Dinamica-05-Encomenda.drawio) | encomenda, códigos de coleta/entrega e pagamento |
| [`C4-Dinamica-06-Chat-Push.drawio`](C4-Dinamica-06-Chat-Push.drawio) | mensagem, evento `message.created` e push |
| [`C4-Dinamica-07-CNH.drawio`](C4-Dinamica-07-CNH.drawio) | upload, OCR/SENATRAN, role `DRIVER` e exclusão da foto |
| [`C4-Dinamica-08-Repasse.drawio`](C4-Dinamica-08-Repasse.drawio) | saldo, registro do Pix e notificação |
| [`C4-Dinamica-09-Ciclo-Usuario.drawio`](C4-Dinamica-09-Ciclo-Usuario.drawio) | `user.created` / `user.deleted` no chat |

> As setas tracejadas representam respostas ou eventos assíncronos.
