# Diagramas de sequência (Mermaid JS)

Pasta única, na raiz do projeto, com os **31 diagramas de sequência** em Mermaid (`.mmd`).

## Como visualizar

- **Todos de uma vez:** abra [`index.html`](index.html) no navegador. É um arquivo autossuficiente (Mermaid embutido), não precisa de servidor nem de internet.
- **Individualmente:** abra um `.mmd` no [Mermaid Live Editor](https://mermaid.live), no VS Code (extensão Markdown Preview Mermaid Support) ou em qualquer ferramenta compatível com Mermaid.

## Índice

| # | Arquivo | Fluxo |
|---:|---|---|
| 01 | [`01-Login-OIDC-PKCE.mmd`](01-Login-OIDC-PKCE.mmd) | Login OIDC + PKCE (web, Android, BFF, Kong, Keycloak, JWT) |
| 02 | [`02-Publicacao-Busca-Carona.mmd`](02-Publicacao-Busca-Carona.mmd) | Publicação e busca de carona (Mapbox, PostGIS) |
| 03 | [`03-Reserva-Aceite-Pagamento.mmd`](03-Reserva-Aceite-Pagamento.mmd) | Reserva, aceite, bagagem, capacidade, Stripe e push |
| 04 | [`04-Ciclo-Carona-Grupo-Chat-Push.mmd`](04-Ciclo-Carona-Grupo-Chat-Push.mmd) | Ciclo da carona, `ride.synced`, grupo do chat e push |
| 05 | [`05-Encomenda-em-Carona.mmd`](05-Encomenda-em-Carona.mmd) | Encomenda em carona: pedido, aceite, pagamento, coleta e entrega |
| 06 | [`06-Mural-da-Regiao.mmd`](06-Mural-da-Regiao.mmd) | Mural da região: pedido, ofertas e confirmação |
| 07 | [`07-Frete-Empresa.mmd`](07-Frete-Empresa.mmd) | Frete de empresa: direto/público, ofertas e viagem CARGO |
| 08 | [`08-Chat-Anexos-S3-Push.mmd`](08-Chat-Anexos-S3-Push.mmd) | Chat, upload em 3 passos no S3 e `message.created` |
| 09 | [`09-CNH-Role-Driver.mmd`](09-CNH-Role-Driver.mmd) | CNH, OCR/SENATRAN, role `DRIVER`, e-mail e Keycloak Admin |
| 10 | [`10-Empresa-CNPJ-Convite.mmd`](10-Empresa-CNPJ-Convite.mmd) | Empresa PJ, CNPJ, membros e convite |
| 11 | [`11-Estorno.mmd`](11-Estorno.mmd) | Estorno após pagamento, auditoria e cupom |
| 12 | [`12-Repasse-Motorista.mmd`](12-Repasse-Motorista.mmd) | Repasse ao motorista: saldo, Pix e notificação |
| 13 | [`13-Exclusao-Usuario.mmd`](13-Exclusao-Usuario.mmd) | Exclusão de usuário: Keycloak, RabbitMQ e cascata no chat |
| 14 | [`14-CI-CD-Deploy.mmd`](14-CI-CD-Deploy.mmd) | CI/CD, ECR, EC2, Kong, smoke e Guardian |
| 15 | [`15-Observabilidade.mmd`](15-Observabilidade.mmd) | Observabilidade: sondas, Prometheus, Grafana e alertas |
| 16 | [`16-Cadastro-User-Created.mmd`](16-Cadastro-User-Created.mmd) | Cadastro e `user.created` até o `ensureUser` no chat |
| 17 | [`17-Perfil-Tipo-Conta-Driver.mmd`](17-Perfil-Tipo-Conta-Driver.mmd) | Perfil, PF/PJ, contato e entrada/saída de motorista |
| 18 | [`18-Veiculos-Codigo-Motorista.mmd`](18-Veiculos-Codigo-Motorista.mmd) | Veículos e código do motorista |
| 19 | [`19-Intencoes-Viagem.mmd`](19-Intencoes-Viagem.mmd) | Intenções de viagem (passageiro/motorista, PostGIS) |
| 20 | [`20-Gestao-Carona.mmd`](20-Gestao-Carona.mmd) | Gestão da carona: preço, close-bookings, start, finish e accept-all |
| 21 | [`21-Bagagem-Alteracao.mmd`](21-Bagagem-Alteracao.mmd) | Alteração, aprovação e recusa de bagagem |
| 22 | [`22-Encomendas-Leitura.mmd`](22-Encomendas-Leitura.mmd) | Encomendas: histórico, detalhe, `driving` e por carona |
| 23 | [`23-Mural-Frete-Cancelamentos.mmd`](23-Mural-Frete-Cancelamentos.mmd) | Mural e frete: cancelamentos, recusa e retirada de oferta |
| 24 | [`24-Notificacoes-Push.mmd`](24-Notificacoes-Push.mmd) | Notificações e push: caixa, não lidas, devices e FCM |
| 25 | [`25-Recompensas-Cupons.mmd`](25-Recompensas-Cupons.mmd) | Recompensas e cupons: boas-vindas, anúncio, SSV e restauração |
| 26 | [`26-Chat-Gestao.mmd`](26-Chat-Gestao.mmd) | Chat: lista, leitura, grupos, membros e `chat-admin` |
| 27 | [`27-Empresa-Membros.mmd`](27-Empresa-Membros.mmd) | Empresa: membros, convite, remoção, saída e OWNER |
| 28 | [`28-Scheduler-Startup.mmd`](28-Scheduler-Startup.mmd) | Startup, Flyway e scheduler `PLANNED → IN_PROGRESS` |
| 29 | [`29-RabbitMQ-DLQ-Reconexao.mmd`](29-RabbitMQ-DLQ-Reconexao.mmd) | RabbitMQ: falha temporária, DLQ e reconexão |
| 30 | [`30-Sessao-Refresh-Logout.mmd`](30-Sessao-Refresh-Logout.mmd) | Sessão: refresh, logout e preferências do BFF |
| 31 | [`31-Consultas-Caronas.mmd`](31-Consultas-Caronas.mmd) | Consultas e históricos de caronas |

## Origem

Cópia fiel das fontes em
`Documentos-Consolidados/01-Documentos/Diagramas-Sequencia/sequencias/`.
Os arquivos originais não foram alterados.
