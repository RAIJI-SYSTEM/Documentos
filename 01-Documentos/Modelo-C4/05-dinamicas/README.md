# Dinâmicas

**Pergunta:** como os componentes colaboram em um cenário real?

## Arquivos

| Arquivo | Cenário |
|---|---|
| [`C4-Dinamica-01-Login-OIDC-PKCE.drawio`](C4-Dinamica-01-Login-OIDC-PKCE.drawio) | login web/Android com Authorization Code + PKCE e troca de token pelo BFF |
| [`C4-Dinamica-02-Busca-Reserva-Aceite-Pagamento.drawio`](C4-Dinamica-02-Busca-Reserva-Aceite-Pagamento.drawio) | busca por rota, pedido, aceite com lock, Stripe e confirmação de pagamento |
| [`C4-Dinamica-03-Ciclo-Carona-Grupo-Chat-Push.drawio`](C4-Dinamica-03-Ciclo-Carona-Grupo-Chat-Push.drawio) | eventos da carona, grupo do chat, expiração em 3 dias e push |
| [`C4-Dinamica-04-Encomenda-em-Carona.drawio`](C4-Dinamica-04-Encomenda-em-Carona.drawio) | pedido, aceite, pagamento, coleta com código e entrega com palavra-chave |
| [`C4-Dinamica-05-Mural-da-Regiao.drawio`](C4-Dinamica-05-Mural-da-Regiao.drawio) | publicação no mural, ofertas e criação de reserva/encomenda confirmada |
| [`C4-Dinamica-06-Frete-Empresa.drawio`](C4-Dinamica-06-Frete-Empresa.drawio) | frete direto/público, escolha da oferta e viagem CARGO exclusiva |
| [`C4-Dinamica-07-Chat-Anexos-S3-Push.drawio`](C4-Dinamica-07-Chat-Anexos-S3-Push.drawio) | upload em 3 passos, mensagem, evento e push |
| [`C4-Dinamica-08-CNH-Empresa-Roles.drawio`](C4-Dinamica-08-CNH-Empresa-Roles.drawio) | OCR/SENATRAN, role DRIVER, CNPJ, convites e e-mails |
| [`C4-Dinamica-09-Estorno-Repasse.drawio`](C4-Dinamica-09-Estorno-Repasse.drawio) | cancelamento após pagamento, Refund, auditoria e repasse Pix |
| [`C4-Dinamica-10-Exclusao-Usuario.drawio`](C4-Dinamica-10-Exclusao-Usuario.drawio) | exclusão no Keycloak, cascata no chat e lacuna no monólito |

Os números nos nós indicam a ordem do fluxo. Setas pontilhadas representam eventos assíncronos, callbacks ou relações sem chamada HTTP direta.

A análise completa está em [`../00-analise-do-sistema.md`](../00-analise-do-sistema.md).
