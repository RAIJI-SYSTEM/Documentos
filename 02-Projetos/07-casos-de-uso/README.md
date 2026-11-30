# Diagramas de Casos de Uso — Raiji

**Pasta:** `projetos/07-casos-de-uso` · **Data:** 29/11/2026
**Fonte:** controllers do monólito, rotas do chat, páginas do PWA e eventos AMQP.
**Formato:** PlantUML (fonte) + SVG (vetor) + PNG (imagem).

> **Arquivo único com todos os casos:** [`Diagrama-Casos-de-Uso-Completo.png`](Diagrama-Casos-de-Uso-Completo.png) (também em [`.svg`](Diagrama-Casos-de-Uso-Completo.svg) e [`.puml`](Diagrama-Casos-de-Uso-Completo.puml)).
>
> No SVG/PNG deste arquivo único, o **Usuário autenticado** aparece no **topo**, acima das demais entidades. As conexões são retas, sem rótulos `<<include>>` e sem legenda de rodapé. Os atores comuns herdam de **Usuário autenticado**. O `.puml` mantém o modelo lógico para edição.

![Visão geral dos casos de uso](Diagrama-Casos-de-Uso-Visao-Geral.png)

---

## 1. Arquivos

| Arquivo | Visão | Atores principais |
|---|---|---|
| [`Diagrama-Casos-de-Uso-Completo`](Diagrama-Casos-de-Uso-Completo.svg) | **Todos os 42 casos + 6 atores humanos + 1 ator abstrato (herança) + 8 sistemas externos em um único diagrama** | Todos |
| [`Diagrama-Casos-de-Uso-Completo-Mermaid`](Diagrama-Casos-de-Uso-Completo-Mermaid.md) | **Versão Mermaid.js** (flowchart com módulos, atores e sistemas) | Todos |
| [`Diagrama-Casos-de-Uso-Visao-Geral`](Diagrama-Casos-de-Uso-Visao-Geral.svg) | Contexto: 6 módulos e sistemas externos | Todos |
| [`Diagrama-Casos-de-Uso-Conta`](detalhados/Diagrama-Casos-de-Uso-Conta.svg) | Conta e acesso (UC01–UC08) | Visitante, Passageiro, Motorista, Admin |
| [`Diagrama-Casos-de-Uso-Caronas`](detalhados/Diagrama-Casos-de-Uso-Caronas.svg) | Caronas e reservas (UC09–UC15) | Passageiro, Motorista |
| [`Diagrama-Casos-de-Uso-Pagamento`](detalhados/Diagrama-Casos-de-Uso-Pagamento.svg) | Pagamento e repasse (UC16–UC20, UC32) | Passageiro, Remetente, Motorista, Admin |
| [`Diagrama-Casos-de-Uso-Entregas`](detalhados/Diagrama-Casos-de-Uso-Entregas.svg) | Entregas, fretes e empresa (UC21–UC31) | Remetente, Empresa, Motorista |
| [`Diagrama-Casos-de-Uso-Chat`](detalhados/Diagrama-Casos-de-Uso-Chat.svg) | Chat (UC33–UC38) | Passageiro, Motorista, Empresa |
| [`Diagrama-Casos-de-Uso-Notificacoes`](detalhados/Diagrama-Casos-de-Uso-Notificacoes.svg) | Notificações e administração (UC39–UC42) | Passageiro, Motorista, Admin |

Cada `.puml` é a fonte editável; `.svg` é a versão vetorial para documentação; `.png` é a versão para slides. Os seis diagramas detalhados ficam em [`detalhados/`](detalhados/).

> **Versão Mermaid:** [`Diagrama-Casos-de-Uso-Completo-Mermaid.md`](Diagrama-Casos-de-Uso-Completo-Mermaid.md) contém o código `flowchart` completo (também em `.mmd`, `.svg` e `.png`). O Mermaid não tem notação UML nativa de casos de uso; por isso a versão usa subgrafos por módulo, atores, herança e `include`/`extend` aproximados. Abra o `.svg`/`.mmd` no Mermaid Live para zoom.

---

## 2. Atores

### 2.1 Humanos

| Ator | Descrição | Principais casos |
|---|---|---|
| **Visitante** | Não autenticado | Autenticar, cadastrar-se |
| **Passageiro** | Usuário que busca/reserva caronas e conversa | Buscar, reservar, pagar, cancelar, chat |
| **Motorista** | Publica caronas, aceita reservas, recebe repasses | Publicar, aceitar, iniciar/finalizar, repasse |
| **Remetente** | Envia encomendas | Criar encomenda, publicar no mural, confirmar entrega |
| **Empresa (PJ)** | Contrata fretes e gerencia membros | Frete, mural, empresa, CNPJ |
| **Administrador** | Opera a plataforma | Aprovar CNH, repasses, painéis/auditoria |

> **Usuário autenticado** é um ator abstrato usado nas generalizações (Passageiro/Motorista/Empresa herdam dele) para evitar repetição de associações.

### 2.2 Sistemas externos

| Sistema | Papel | Casos que dependem |
|---|---|---|
| **Keycloak** | OIDC, papéis, ciclo de usuário | UC01, UC02, UC03, UC08 |
| **Stripe** | Pagamento e estorno | UC16, UC32 |
| **Mapbox** | Mapas, geocoding e rotas | UC09, UC10, UC21, UC23 |
| **FCM** | Push | UC39 |
| **Infosimples** | OCR/validação de CNH | UC05, UC06 |
| **BrasilAPI** | Consulta de CNPJ | UC31 |
| **S3/RustFS** | Upload/download de anexos | UC36 |
| **RabbitMQ** | Eventos entre serviços | UC35, UC38 |

---

## 3. Catálogo de casos de uso

### 3.1 Conta e acesso

| ID | Caso de uso | Ator | Serviço | Endpoint/evento | Teste/evidência |
|---|---|---|---|---|---|
| UC01 | Autenticar (OIDC + PKCE) | Visitante | PWA/BFF + Keycloak | `/realms/raiji/protocol/openid-connect/auth|token` | `01-auth.spec.ts`, `AutenticacaoApiIT` |
| UC02 | Cadastrar-se | Visitante | Keycloak | `/registrations` | Manual/E2E futuro |
| UC03 | Completar perfil | Passageiro/Motorista | Monólito (`raiji-users`) | `POST /api/users/me/profile` | `PerfilUsuarioApiIT` (CT-011) |
| UC04 | Gerenciar veículo | Motorista | Monólito (`raiji-users`) | `/api/vehicles` | `VehicleApiIT`, `VehicleServiceTest` |
| UC05 | Enviar CNH | Motorista | Monólito + Infosimples | `POST /api/users/me/driver/cnh` | `DriverVerificationApiIT` |
| UC06 | Aprovar CNH | Admin | Monólito + Infosimples | decisão interna | `CnhDecisionTest` |
| UC07 | Gerenciar contato | Passageiro/Motorista | Monólito | `/api/users/me/contact` | `PerfilUsuarioApiIT` |
| UC08 | Gerenciar conta | Passageiro/Motorista | Keycloak | página `/account` | Manual |

### 3.2 Caronas e reservas

| ID | Caso de uso | Ator | Serviço | Endpoint/evento | Teste/evidência |
|---|---|---|---|---|---|
| UC09 | Publicar carona | Motorista | Monólito (`raiji-rides`) | `POST /api/rides` | `RideApiIT` (CT-030) |
| UC10 | Buscar carona | Passageiro | Monólito + Mapbox | `GET /api/rides`, `/search`, `/nearby` | `RideSearchApiIT` (CT-040) |
| UC11 | Reservar vaga | Passageiro | Monólito | `POST /api/rides/{rideId}/requests` | `RideRequestApiIT` |
| UC12 | Aceitar/recusar solicitação | Motorista | Monólito | `PATCH /api/rides/{rideId}/requests/{requestId}` | `RideDecisionApiIT` |
| UC13 | Cancelar reserva | Passageiro | Monólito | `DELETE /api/rides/{rideId}/requests/{requestId}` | `RideCancelApiIT` |
| UC14 | Iniciar/finalizar carona | Motorista | Monólito | `/api/rides/{id}/start`, `/finish` | `RideApiIT`, `RideStatusSchedulerTest` |
| UC15 | Consultar histórico | Passageiro/Motorista | Monólito | `/api/rides/bookings/mine`, `/api/rides/mine` | `RideApiIT` |

### 3.3 Pagamento e repasse

| ID | Caso de uso | Ator | Serviço | Endpoint/evento | Teste/evidência |
|---|---|---|---|---|---|
| UC16 | Pagar reserva | Passageiro | Monólito + Stripe | `POST /api/rides/{rideId}/requests/{requestId}/payment` | `PaymentServiceTest`, `StripeRefundApiIT` |
| UC17 | Aplicar cupom | Passageiro | Monólito | regra no pagamento | `CouponServiceTest` |
| UC18 | Solicitar estorno | Passageiro | Monólito + Stripe | regra no cancelamento | `RideRefundServiceTest` |
| UC19 | Receber repasse | Motorista | Monólito | `/api/drivers/me/payouts`, `/pix-key` | `DriverPayoutServiceTest` |
| UC20 | Gerenciar repasses | Admin | Monólito | `/api/admin/payouts`, `/balances` | `DriverPayoutServiceTest` |
| UC32 | Pagar encomenda | Remetente | Monólito + Stripe | `POST /api/deliveries/{id}/payment` | `DeliveryPaymentServiceTest` |

### 3.4 Entregas, fretes e empresa

| ID | Caso de uso | Ator | Serviço | Endpoint/evento | Teste/evidência |
|---|---|---|---|---|---|
| UC21 | Criar encomenda | Remetente/Empresa | Monólito (`raiji-deliveries`) | `POST /api/rides/{rideId}/deliveries` | `EncomendaFluxoApiIT` |
| UC22 | Publicar no mural | Remetente/Empresa | Monólito | `POST /api/board` | `MuralFluxoApiIT`, `BoardServiceTest` |
| UC23 | Ofertar frete | Empresa/Motorista | Monólito | `/api/board/{id}/offers`, `/api/freight-requests/{id}/offers` | `BoardServiceTest` |
| UC24 | Aceitar oferta/frete | Empresa/Motorista | Monólito | `.../offers/{offerId}/accept` | `BoardServiceTest` |
| UC25 | Coletar encomenda | Motorista | Monólito | `POST /api/deliveries/{id}/pickup` | `DeliveryServiceTest` |
| UC26 | Validar código de coleta | Motorista | Monólito | regra interna | `DeliveryCodesTest` |
| UC27 | Entregar encomenda | Remetente/Motorista | Monólito | `POST /api/deliveries/{id}/deliver` | `DeliveryServiceTest` |
| UC28 | Validar palavra-chave | Motorista | Monólito | regra interna | `DeliveryCodesTest` |
| UC29 | Cancelar encomenda | Remetente | Monólito | `POST /api/deliveries/{id}/cancel` | `DeliveryServiceTest` |
| UC30 | Gerenciar empresa | Empresa | Monólito | `/api/companies`, `/members`, `/invites` | `EmpresaFreteFluxoApiIT` |
| UC31 | Consultar CNPJ | Empresa | Monólito + BrasilAPI | `GET /api/companies/cnpj/{cnpj}` | `CompanyController` (fake) |

### 3.5 Chat

| ID | Caso de uso | Ator | Serviço | Endpoint/evento | Teste/evidência |
|---|---|---|---|---|---|
| UC33 | Abrir conversa | Usuário | Chat | `POST /conversations/direct`, `GET /conversations` | `conversation.service.test.ts` |
| UC34 | Gerenciar grupo | Motorista/Empresa/Admin | Chat | `/groups`, `/conversations/{id}/members` | `routes.test.ts` |
| UC35 | Enviar mensagem | Usuário | Chat → RabbitMQ | `POST /conversations/{id}/messages` → `message.created` | `routes.test.ts`, `message-events.test.ts` |
| UC36 | Enviar anexo | Usuário | Chat + S3 | `POST /conversations/{id}/attachments` | `attachment-rules.test.ts`, `message.service.test.ts` |
| UC37 | Marcar como lida | Usuário | Chat | `POST /conversations/{id}/read` | `routes.test.ts` |
| UC38 | Sincronizar grupo da carona | RabbitMQ | Chat | `raiji.rides` (`ride.*`), `raiji.users` (`user.*`) | `ride-events.test.ts`, `user-events.test.ts` |

### 3.6 Notificações e administração

| ID | Caso de uso | Ator | Serviço | Endpoint/evento | Teste/evidência |
|---|---|---|---|---|---|
| UC39 | Receber push | Usuário | Monólito + FCM | consome `raiji.chat` → FCM | `FcmSenderTest`, `NotificationServiceTest` |
| UC40 | Consultar notificações | Usuário | Monólito | `/api/notifications`, `/unread-count` | `NotificationServiceTest` |
| UC41 | Consultar painéis/auditoria | Admin | Monólito | `/api/admin/ping`, `audit_log` | `AutorizacaoAdminApiIT` |
| UC42 | Configurar preferências | Usuário | BFF | `/api/notifications/preferences` | Manual (preferências em memória) |

---

## 4. Relações include/extend

| Relação | Origem → destino | Leitura |
|---|---|---|
| `<<include>>` | UC01 → Keycloak | Autenticar sempre usa o Keycloak |
| `<<include>>` | UC25 → UC26 | Coletar sempre valida o código |
| `<<include>>` | UC27 → UC28 | Entregar sempre valida a palavra-chave |
| `<<extend>>` | UC17 → UC16 | Cupom é opcional antes de pagar |
| `<<extend>>` | UC18 → UC13 | Estorno só ocorre se a reserva foi paga |
| `<<include>>` | UC38 → UC34 | Evento de carona cria/atualiza o grupo |
| `<<include>>` | UC35 → RabbitMQ | Mensagem publica `message.created` |
| `<<include>>` | UC36 → S3 | Anexo usa URL pré-assinada |
| `<<include>>` | UC39 → FCM | Push é entregue pelo FCM |

---

## 5. Como renderizar

```bash
# uma vez: baixar o PlantUML
curl -L -o plantuml.jar \
  https://repo1.maven.org/maven2/net/sourceforge/plantuml/plantuml/1.2025.10/plantuml-1.2025.10.jar

# gerar SVG e PNG de todos
for f in Diagrama-Casos-de-Uso-*.puml; do
  java -jar plantuml.jar -tsvg -charset UTF-8 "$f"
  java -jar plantuml.jar -tpng -charset UTF-8 "$f"
done
```

> O layout usa `!pragma layout smetana` para não depender do Graphviz.

---

## 6. Decisões e limitações

- **Setas de ator** representam associação (quem inicia o caso); **`<<include>>`** é dependência obrigatória; **`<<extend>>`** é comportamento opcional.
- **Generalização de ator** (`Passageiro -|> Usuário`) foi usada para reduzir poluição visual; é UML válida.
- Casos de uso de **sistema** (UC38) são disparados por evento, não por humano.
- O diagrama reflete o **estado atual** do código; funcionalidades planejadas (ex.: exclusão de conta) não aparecem.
- Preferências de notificação ainda são **em memória** no BFF (limitação registrada no documento 16).

---

## 7. Rastreabilidade com os demais documentos

| Documento | Relação |
|---|---|
| [`Documentos/qualidade/17-visao-requisitos-arquitetura.md`](../../Documentos/qualidade/17-visao-requisitos-arquitetura.md) | Visão, RF/RN e arquitetura |
| [`Documentos/qualidade/02-casos-de-teste.md`](../../Documentos/qualidade/02-casos-de-teste.md) | Casos de teste derivados |
| [`projetos/05-dinamicas/`](../05-dinamicas/) | 9 diagramas de sequência (fluxos) |
| [`projetos/README.md`](../README.md) | Índice do modelo C4 |
