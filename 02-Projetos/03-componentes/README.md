# C4 Nível 3 — Componentes

**Pergunta:** como cada container é dividido internamente?

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [`C4-Nivel-3-Componentes-Front-BFF.drawio`](C4-Nivel-3-Componentes-Front-BFF.drawio) | telas → serviços → BFF → Kong; login OIDC e push |
| [`C4-Nivel-3-Componentes-Monolito-Modulos.drawio`](C4-Nivel-3-Componentes-Monolito-Modulos.drawio) | módulos Maven e dependências |
| [`C4-Nivel-3-Componentes-Monolito-Caronas.drawio`](C4-Nivel-3-Componentes-Monolito-Caronas.drawio) | RideService, reservas, ciclo de vida, capacidade e scheduler |
| [`C4-Nivel-3-Componentes-Monolito-Dinheiro.drawio`](C4-Nivel-3-Componentes-Monolito-Dinheiro.drawio) | pagamento, estorno, cupom e repasse |
| [`C4-Nivel-3-Componentes-Monolito-Entregas.drawio`](C4-Nivel-3-Componentes-Monolito-Entregas.drawio) | encomenda, mural e frete |
| [`C4-Nivel-3-Componentes-Chat.drawio`](C4-Nivel-3-Componentes-Chat.drawio) | rotas, auth, conversas, mensagens, eventos e S3 |
| [`C4-Nivel-3-Componentes-Keycloak-Listener.drawio`](C4-Nivel-3-Componentes-Keycloak-Listener.drawio) | listener de usuários via RabbitMQ |

## Decisões importantes

- O BFF é parte do processo Next.js, não um serviço separado.
- O monólito é modular: `raiji-common`, `raiji-security`, `raiji-users`, `raiji-rides`, `raiji-deliveries` e `raiji-app`.
- `raiji-deliveries` depende de `raiji-rides`; a inversão é feita pela SPI `RidePackageBookings`.
- O chat é o único serviço de domínio separado, com MongoDB próprio.
