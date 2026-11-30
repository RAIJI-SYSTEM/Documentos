# Nível 4 — Código

**Pergunta:** como os principais agregados, tabelas e estados são modelados?

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [`C4-Nivel-4-Codigo-Dominio-Carona.drawio`](C4-Nivel-4-Codigo-Dominio-Carona.drawio) | `Ride`, `RidePassenger`, `Baggage`, `RideIntent`, enums e serviços |
| [`C4-Nivel-4-Codigo-Dominio-Encomenda-Frete-Mural.drawio`](C4-Nivel-4-Codigo-Dominio-Encomenda-Frete-Mural.drawio) | `Delivery`, `BoardRequest/Offer`, `FreightRequest/Offer` |
| [`C4-Nivel-4-Codigo-Dominio-Usuario-Empresa-CNH.drawio`](C4-Nivel-4-Codigo-Dominio-Usuario-Empresa-CNH.drawio) | perfil, veículo, empresa, membro e `DriverApplication` |
| [`C4-Nivel-4-Codigo-Dominio-Chat.drawio`](C4-Nivel-4-Codigo-Dominio-Chat.drawio) | schemas Mongoose, relações e regras de anexo/TTL |
| [`C4-Nivel-4-Codigo-Dominio-Pagamento-Repasse.drawio`](C4-Nivel-4-Codigo-Dominio-Pagamento-Repasse.drawio) | `Payable`, cupom, recompensa, repasse e auditoria |
| [`C4-Nivel-4-Codigo-Banco-Relacoes-Caronas-Dinheiro.drawio`](C4-Nivel-4-Codigo-Banco-Relacoes-Caronas-Dinheiro.drawio) | ER de veículos, caronas, reservas, bagagem, intenções, notificações, repasses e cupons |
| [`C4-Nivel-4-Codigo-Banco-Relacoes-Entregas-Usuarios.drawio`](C4-Nivel-4-Codigo-Banco-Relacoes-Entregas-Usuarios.drawio) | ER de empresas, membros, CNH, encomendas, frete e mural |
| [`C4-Nivel-4-Codigo-Estados-Carona-Pagamento.drawio`](C4-Nivel-4-Codigo-Estados-Carona-Pagamento.drawio) | `RideStatus`, `RidePassengerStatus`, `PaymentStatus` e guardas |
| [`C4-Nivel-4-Codigo-Estados-Encomenda-Mural-Frete.drawio`](C4-Nivel-4-Codigo-Estados-Encomenda-Mural-Frete.drawio) | `DeliveryStatus`, `BoardStatus`, `FreightStatus` e ofertas |
| [`C4-Nivel-4-Codigo-Estados-Usuario-CNH-Empresa.drawio`](C4-Nivel-4-Codigo-Estados-Usuario-CNH-Empresa.drawio) | CNH, membro de empresa, capacidades da conta e `RideIntent` |

As relações marcadas como “lógicas” no ER não têm FK física no banco; a integridade é mantida pela aplicação (por exemplo, `rides.vehicle_id` e `notifications.ride_id`).

A análise completa está em [`../00-analise-do-sistema.md`](../00-analise-do-sistema.md).
