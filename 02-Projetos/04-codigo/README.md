# C4 Nível 4 — Código

**Pergunta:** como o domínio é modelado em entidades, relações, estados e invariantes?

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [`C4-Nivel-4-Codigo-Agregado-Carona.drawio`](C4-Nivel-4-Codigo-Agregado-Carona.drawio) | `Ride`, `RidePassenger` e `Baggage` |
| [`C4-Nivel-4-Codigo-Agregado-Encomenda.drawio`](C4-Nivel-4-Codigo-Agregado-Encomenda.drawio) | `Delivery` e `PackageDetails` |
| [`C4-Nivel-4-Codigo-Mural-Frete.drawio`](C4-Nivel-4-Codigo-Mural-Frete.drawio) | `BoardRequest/Offer` e `FreightRequest/Offer` |
| [`C4-Nivel-4-Codigo-Chat-Documentos.drawio`](C4-Nivel-4-Codigo-Chat-Documentos.drawio) | `Conversation`, `Member`, `Group`, `Message`, `Attachment` |
| [`C4-Nivel-4-Codigo-Usuarios-Empresas.drawio`](C4-Nivel-4-Codigo-Usuarios-Empresas.drawio) | perfil, veículo, CNH, empresa e membros |
| [`C4-Nivel-4-Codigo-Banco-Relacoes.drawio`](C4-Nivel-4-Codigo-Banco-Relacoes.drawio) | relações principais do PostgreSQL |
| [`C4-Nivel-4-Codigo-Estados.drawio`](C4-Nivel-4-Codigo-Estados.drawio) | estados de carona, reserva e pagamento |

## Invariantes principais

1. Reservas confirmadas nunca excedem os assentos, mesmo sob concorrência.
2. Peso e volume não excedem os limites da carona/veículo.
3. Só o motorista dono decide, inicia, finaliza ou cancela.
4. Estorno nunca impede o cancelamento; falha vira auditoria.
5. Cupom só é usado quando o pagamento fica `PAID`; volta no estorno.
6. Repasse não paga o mesmo item duas vezes.
7. Conversa direta e grupo de carona são únicos.
8. `DRIVER` só é concedido com CNH aprovada e válida.
