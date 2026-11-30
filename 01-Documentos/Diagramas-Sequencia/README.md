# Diagramas de sequência — Plataforma Raiji

Cobertura ponta a ponta do sistema em **31 diagramas de sequência**, com um único arquivo HTML autossuficiente e as fontes Mermaid separadas.

📄 **Arquivo principal:** [`Sequencias-Projeto-Completo.html`](Sequencias-Projeto-Completo.html)

## Fluxos

| # | Fluxo | Cobre |
|---:|---|---|
| 01 | Login OIDC + PKCE | web, Android, BFF, Kong, Keycloak, JWT |
| 02 | Publicação e busca de carona | Mapbox, criação, PostGIS, busca por rota |
| 03 | Reserva, aceite, pagamento e notificação | bagagem, lock, capacidade, Stripe, webhook, push |
| 04 | Ciclo da carona, grupo do chat e push | scheduler, `ride.synced`, grupo, mensagens, expiração |
| 05 | Encomenda em carona | pedido, aceite, pagamento, coleta, entrega, estorno |
| 06 | Mural da região | pedido agendado, ofertas, reserva/encomenda confirmada |
| 07 | Frete de empresa | frete direto/público, ofertas, viagem CARGO exclusiva |
| 08 | Chat, anexos no S3 e push | conversa direta, upload em 3 passos, `message.created` |
| 09 | CNH, role DRIVER e e-mail | S3, Infosimples, CnhDecision, Keycloak Admin, Resend |
| 10 | Empresa PJ, CNPJ e convite | BrasilAPI, Company, membros, convite, aceite |
| 11 | Estorno após pagamento | Refund, auditoria, cupom |
| 12 | Repasse ao motorista | saldo, PayoutMath, Pix, notificação |
| 13 | Exclusão de usuário | Keycloak, listener, RabbitMQ, cascata no chat |
| 14 | CI/CD, deploy, smoke e rollback | Maven, ECR, EC2, Kong, smoke, Guardian |
| 15 | Observabilidade e saúde | sondas, Prometheus, Grafana, RabbitMQ, alertas |
| 16 | Cadastro e `user.created` | registro no Keycloak, listener, RabbitMQ, `ensureUser` |
| 17 | Perfil, PF/PJ e entrada/saída de motorista | perfil, telefone, account-type, role DRIVER |
| 18 | Veículos e código do motorista | CRUD de veículos, `DriverCodes`, busca por código |
| 19 | Intenções de viagem | `RideIntent` de passageiro e motorista, PostGIS |
| 20 | Gestão da carona | preço, close-bookings, start, finish e accept-all |
| 21 | Alteração e aprovação de bagagem | aumento de carga, aprovação e recusa |
| 22 | Encomendas: histórico e detalhe | `mine`, `driving`, por carona e por id |
| 23 | Mural e frete: cancelamentos | detalhe, cancelamento, recusa e retirada de oferta |
| 24 | Notificações e push | caixa, não lidas, marcar lidas, devices e token inválido |
| 25 | Recompensas e cupons | boas-vindas, anúncio, SSV, uso e restauração |
| 26 | Chat: lista, leitura, grupos e admin | membros, CRUD de grupos, `chat-admin` |
| 27 | Empresa: membros, remoção e papéis | listagem, convite, remoção, saída e OWNER |
| 28 | Startup, Flyway e scheduler | migrações, validação, PLANNED → IN_PROGRESS e resync |
| 29 | RabbitMQ: DLQ e reconexão | falha temporária, payload inválido, recovery |
| 30 | Sessão: refresh, logout e preferências | renovação, logout e preferências em memória |
| 31 | Consultas e históricos de caronas | `mine`, bookings, detalhe, lista e requests |


## Tipos de participante

Os diagramas usam os tipos nativos do Mermaid sequence diagram:

| Tipo | Uso |
|---|---|
| `actor` | passageiro, motorista, empresa, administrador, operação |
| `boundary` | FRONT-PWA/BFF, Kong, navegador e app |
| `control` | Monolito, Chat, Keycloak, listener, CI/CD, serviços externos |
| `entity` | preferências em memória do BFF |
| `database` | PostgreSQL, MongoDB e Prometheus |
| `collections` | S3/RustFS e ECR |
| `queue` | RabbitMQ e DLX/DLQ |

A conversão é aplicada por `_fontes/sequence_types.py` a partir do rótulo de cada participante.

## Como abrir

Abra [`Sequencias-Projeto-Completo.html`](Sequencias-Projeto-Completo.html) no navegador. O Mermaid JS vai embutido no arquivo; não precisa de CDN nem de servidor.

Cada diagrama tem uma seção própria com título, descrição, diagrama renderizado e fonte Mermaid recolhível. As fontes `.mmd` estão em [`sequencias/`](sequencias/).

Os botões **Ajustar** e **100%** controlam a largura de todos os diagramas. Diagramas largos usam rolagem horizontal.

## Cobertura

A análise de cobertura está em [`COBERTURA.md`](COBERTURA.md).

## Regenerar

```bash
python3 Documentos/Diagramas-Sequencia/_fontes/gerar.py
```

O script lê os fluxos de `_fontes/gerar.py` e `_fontes/extras.py`, grava os `.mmd` e gera o HTML com o Mermaid JS embutido.

## Observações

- Os diagramas usam `sequenceDiagram` nativo do Mermaid.
- Não há `autonumber` para evitar sobreposição de números nos diagramas largos.
- O estado analisado é **29/11/2026**, commits `a1e2d3f` (monólito), `62f8bfe` (chat) e `d014128` (front).
