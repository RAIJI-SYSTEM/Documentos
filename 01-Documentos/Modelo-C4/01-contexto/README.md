# Nível 1 — Contexto

**Pergunta:** quem usa o Raiji e de quais sistemas externos ele depende?

## Arquivo

- [`C4-Nivel-1-Contexto-Sistema.drawio`](C4-Nivel-1-Contexto-Sistema.drawio)

## Atores

- **Passageiro:** busca caronas, reserva vaga, paga, acompanha encomendas, conversa e recebe notificações.
- **Motorista:** publica caronas, aceita reservas, gerencia a viagem, entrega encomendas e recebe repasses.
- **Empresa PJ:** cadastra CNPJ, convida membros, solicita frete e aprova pagamentos.
- **Administrador:** registra repasses, modera o chat e administra o Keycloak.

## Sistemas externos

| Sistema | Papel |
|---|---|
| Keycloak | OIDC, login, cadastro, roles, Admin API e eventos de usuário |
| Stripe | PaymentIntent, webhook e estorno |
| Mapbox | Mapas, geocoding e rotas |
| Firebase Cloud Messaging | Push no Android |
| Resend | E-mail transacional |
| Infosimples | OCR de CNH e SENATRAN |
| BrasilAPI | Consulta de CNPJ |
| AdMob / AdSense | Anúncios premiados, SSV e anúncios de espera |
| S3 / RustFS | Mídia do chat e foto temporária da CNH |

A análise completa está em [`../00-analise-do-sistema.md`](../00-analise-do-sistema.md).
