# Nível 3 — Componentes

**Pergunta:** como cada container é organizado internamente?

## Arquivos

| Arquivo | Container / assunto |
|---|---|
| [`C4-Nivel-3-Componentes-Front-PWA-BFF.drawio`](C4-Nivel-3-Componentes-Front-PWA-BFF.drawio) | 45 páginas, features, serviços, BFF, gateway e plugins Capacitor |
| [`C4-Nivel-3-Componentes-Kong-Gateway.drawio`](C4-Nivel-3-Componentes-Kong-Gateway.drawio) | rotas declarativas, plugins JWT/CORS/preserve_host e upstreams |
| [`C4-Nivel-3-Componentes-Monolito-Modulos.drawio`](C4-Nivel-3-Componentes-Monolito-Modulos.drawio) | módulos Maven, dependências e portas entre módulos |
| [`C4-Nivel-3-Componentes-Monolito-Caronas.drawio`](C4-Nivel-3-Componentes-Monolito-Caronas.drawio) | controllers, serviços, domínio, eventos e scheduler de caronas |
| [`C4-Nivel-3-Componentes-Monolito-Usuarios-Empresas-CNH.drawio`](C4-Nivel-3-Componentes-Monolito-Usuarios-Empresas-CNH.drawio) | perfil, veículos, CNH, empresas e Keycloak Admin |
| [`C4-Nivel-3-Componentes-Monolito-Entregas-Mural-Frete.drawio`](C4-Nivel-3-Componentes-Monolito-Entregas-Mural-Frete.drawio) | encomendas, mural da região e frete de empresas |
| [`C4-Nivel-3-Componentes-Monolito-Pagamentos-Estornos.drawio`](C4-Nivel-3-Componentes-Monolito-Pagamentos-Estornos.drawio) | Stripe, PaymentIntent, cupom, estorno e auditoria |
| [`C4-Nivel-3-Componentes-Monolito-Repasses-Recompensas.drawio`](C4-Nivel-3-Componentes-Monolito-Repasses-Recompensas.drawio) | saldo do motorista, Pix, cupons e anúncios premiados |
| [`C4-Nivel-3-Componentes-Monolito-Notificacoes-Push.drawio`](C4-Nivel-3-Componentes-Monolito-Notificacoes-Push.drawio) | notificações, push FCM e consumo de `message.created` |
| [`C4-Nivel-3-Componentes-Chat.drawio`](C4-Nivel-3-Componentes-Chat.drawio) | plugins, módulos, coleções, RabbitMQ e S3 |
| [`C4-Nivel-3-Componentes-Keycloak-Listener.drawio`](C4-Nivel-3-Componentes-Keycloak-Listener.drawio) | realm, clients, roles, listener e publisher de eventos |

A análise completa está em [`../00-analise-do-sistema.md`](../00-analise-do-sistema.md).
