#!/usr/bin/env python3
"""Gera os diagramas de sequência que cobrem o projeto Raiji.

Cada fluxo tem uma fonte .mmd em sequencias/ e o conjunto é renderizado em
um único HTML autossuficiente com Mermaid JS embutido.
"""
from __future__ import annotations

import html
from pathlib import Path
from sequence_types import apply_types
from extras import EXTRAS

HERE = Path(__file__).resolve().parent
DEST = HERE.parent
OUT_DIR = DEST / "sequencias"
HTML_OUT = DEST / "Sequencias-Projeto-Completo.html"

SEQUENCES = [
    (
        "01-Login-OIDC-PKCE",
        "01 — Login OIDC + PKCE",
        "Web e Android, com troca de código pelo BFF e validação do JWT no Kong.",
        r"""sequenceDiagram
  actor U as Usuário
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant KC as Keycloak
  participant A as Monolito / Chat

  U->>F: abre /login
  F-->>U: redirect com code_challenge e state
  U->>K: GET /realms/raiji/protocol/openid-connect/auth
  K->>KC: encaminha para o Keycloak
  KC-->>U: login, cadastro ou Google
  U->>KC: credenciais ou provedor Google
  KC-->>U: redirect /auth/callback?code=...&state=...
  U->>F: POST /api/auth/token com code e code_verifier
  F->>K: POST /realms/raiji/protocol/openid-connect/token
  K->>KC: valida code e PKCE
  KC-->>F: access, refresh e id token
  F-->>U: sessão no localStorage
  U->>F: GET /api/raiji/me com Bearer
  F->>K: GET /api/me
  K->>A: JWT validado e encaminhado
  A-->>K: perfil e roles
  K-->>F: 200
  F-->>U: perfil

  opt App Android
    U->>U: abre Custom Tab do Chrome
    KC-->>U: deep link com.raiji.app://auth/callback
  end
""",
    ),
    (
        "02-Publicacao-Busca-Carona",
        "02 — Publicação e busca de carona",
        "Motorista publica a viagem com rota do Mapbox; passageiro busca por rota no PostGIS.",
        r"""sequenceDiagram
  actor D as Motorista
  actor P as Passageiro
  participant F as FRONT-PWA / BFF
  participant MB as Mapbox
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL

  D->>F: preenche origem, destino, horário, preço e veículo
  F->>MB: geocoding e directions
  MB-->>F: lugares e rota
  F->>K: POST /api/raiji/rides
  K->>M: POST /api/rides com JWT
  M->>M: valida veículo, data, preço, vagas e CargoDetails
  M->>DB: INSERT rides com status PLANNED
  DB-->>M: carona criada
  M-->>K: 201 RideResponse
  K-->>F: 201
  F-->>D: carona publicada

  P->>F: busca origem, destino e data
  F->>K: GET /api/raiji/rides/search?...
  K->>M: GET /api/rides/search
  M->>DB: consulta PostGIS por rota, raio e horário
  DB-->>M: caronas compatíveis
  M-->>K: resultados com preço e assentos
  K-->>F: 200
  F-->>P: ofertas encontradas

  opt Viagem CARGO ou MIXED
    Note over M,DB: a mesma publicação aceita encomendas e bagagem
  end
""",
    ),
    (
        "03-Reserva-Aceite-Pagamento",
        "03 — Reserva, aceite, pagamento e notificação",
        "Pedido com bagagem, lock pessimista no aceite, Stripe e atualização por webhook ou consulta.",
        r"""sequenceDiagram
  actor P as Passageiro
  actor D as Motorista
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL
  participant R as RabbitMQ
  participant FCM as Firebase FCM
  participant ST as Stripe

  P->>F: POST /api/raiji/rides/{id}/requests com bagagem e trecho
  F->>K: POST /api/rides/{id}/requests
  K->>M: encaminha com JWT
  M->>DB: valida carona, assentos e capacidade
  M->>DB: INSERT ride_passengers PENDING e baggage
  M->>R: NotificationRequested RIDE_REQUEST
  R->>FCM: push para o motorista
  FCM-->>D: nova solicitação
  M-->>P: 201 PENDING

  D->>F: PATCH /api/raiji/rides/{id}/requests/{requestId} com ACCEPT
  F->>K: PATCH /api/rides/{id}/requests/{requestId}
  K->>M: encaminha
  M->>DB: SELECT na carona com FOR UPDATE
  M->>M: valida vaga, peso e volume
  M->>DB: UPDATE CONFIRMED e available_seats menos 1
  M->>R: RideDecisionEvent ACCEPT
  R->>FCM: push de reserva aceita
  FCM-->>P: reserva aceita
  M-->>D: 200 CONFIRMED

  P->>F: POST .../payment
  F->>K: POST /api/rides/{id}/requests/{requestId}/payment
  K->>M: encaminha
  M->>M: calcula preço, desconto e cupom no servidor
  M->>ST: cria PaymentIntent com idempotência ride-booking:{requestId}
  ST-->>M: clientSecret
  M-->>F: 200 PaymentResponse
  F-->>P: clientSecret
  P->>ST: Stripe.js confirma cartão ou Pix

  alt Webhook do Stripe
    ST->>K: POST /api/public/stripe/webhook
    K->>M: evento assinado
    M->>ST: consulta novamente o PaymentIntent
    M->>DB: payment_status PAID
  else Consulta do app
    P->>F: GET .../payment
    F->>K: GET .../payment
    K->>M: encaminha
    M->>ST: consulta PaymentIntent
    M->>DB: payment_status PAID
  end

  M->>R: RIDE_PAYMENT_RECEIVED
  R->>FCM: push para o motorista
  FCM-->>D: pagamento recebido

  alt Recusa ou cancelamento
    D->>F: PATCH REJECT ou DELETE da reserva
    F->>K: encaminha
    K->>M: encaminha
    M->>DB: ride_passengers CANCELLED
    opt Reserva já paga
      M->>ST: Refund
      M->>DB: payment_status REFUNDED
    end
  end
""",
    ),
    (
        "04-Ciclo-Carona-Grupo-Chat-Push",
        "04 — Ciclo da carona, grupo do chat e push",
        "Eventos de ciclo de vida, sincronização do grupo, mensagens e expiração em três dias.",
        r"""sequenceDiagram
  actor D as Motorista
  actor P as Passageiro
  participant M as Monolito
  participant DB as PostgreSQL
  participant R as RabbitMQ
  participant CH as Chat
  participant MGO as MongoDB
  participant S3 as S3 / RustFS
  participant FCM as Firebase FCM

  D->>M: POST /api/rides/{id}/start ou /finish ou /cancel
  M->>DB: atualiza Ride e reservas
  M->>R: RideChatChanged ou RideDecisionEvent
  Note over M,R: RideChatSync envia ride.synced após o commit
  R->>CH: fila chat.ride-events
  CH->>MGO: upsert Conversation, Group e Members
  CH->>MGO: contexto, papéis e expiresAt
  alt Carona finalizada ou cancelada
    CH->>MGO: expiresAt = occurredAt + 3 dias
  else Carona ativa
    CH->>MGO: expiresAt = null
  end
  Note over CH,MGO: operação idempotente — evento perdido se corrige no próximo

  P->>CH: POST /conversations/{id}/messages
  CH->>MGO: INSERT Message e anexos
  CH->>R: message.created em raiji.chat
  R->>M: fila monolith.chat-messages
  M->>FCM: ChatMessagePush
  FCM-->>P: push de nova mensagem

  loop a cada 60 segundos
    CH->>MGO: busca conversas com expiresAt <= now
    CH->>S3: apaga mídia da conversa
    CH->>MGO: apaga conversa, membros, grupo e mensagens
  end
""",
    ),
    (
        "05-Encomenda-em-Carona",
        "05 — Encomenda em carona",
        "Pedido, aceite, pagamento, coleta com código e entrega com palavra-chave.",
        r"""sequenceDiagram
  actor S as Remetente / Empresa
  actor D as Motorista
  actor RCP as Destinatário
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL
  participant R as RabbitMQ
  participant FCM as Firebase FCM
  participant ST as Stripe

  S->>F: POST /api/raiji/rides/{rideId}/deliveries
  F->>K: POST /api/rides/{rideId}/deliveries
  K->>M: encaminha com JWT
  M->>DB: valida carona CARGO/MIXED e capacidade
  M->>DB: INSERT delivery PENDING com pickupCode e keyword
  M->>R: DELIVERY_REQUEST
  R->>FCM: push para o motorista
  FCM-->>D: nova encomenda
  M-->>S: 201 PENDING

  D->>F: PATCH /api/raiji/rides/{rideId}/deliveries/{id} accept
  F->>K: PATCH /api/rides/{rideId}/deliveries/{id}
  K->>M: encaminha
  M->>DB: delivery CONFIRMED
  M->>R: DELIVERY_ACCEPTED
  R->>FCM: push para o remetente
  FCM-->>S: encomenda aceita

  S->>F: POST /api/deliveries/{id}/payment
  F->>K: encaminha
  K->>M: encaminha
  M->>ST: PaymentIntent com idempotência delivery:{id}
  ST-->>M: clientSecret
  S->>ST: confirma cartão ou Pix
  ST-->>M: webhook ou consulta confirma PAID
  M->>DB: payment_status PAID
  M->>R: DELIVERY_PAYMENT_RECEIVED
  R->>FCM: push para o motorista

  D->>F: POST /api/deliveries/{id}/pickup com código de 4 dígitos
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: valida pickupCode e marca IN_TRANSIT
  M-->>S: encomenda coletada

  D->>RCP: solicita a palavra-chave de entrega
  RCP-->>D: informa a palavra-chave
  D->>F: POST /api/deliveries/{id}/deliver com keyword
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: valida keyword e marca DELIVERED
  M-->>S: encomenda entregue
  Note over M,DB: DELIVERED + PAID entra no saldo de repasse do motorista

  alt Cancelamento antes da coleta
    S->>F: POST /api/deliveries/{id}/cancel
    F->>K: encaminha
    K->>M: encaminha
    M->>ST: Refund
    M->>DB: CANCELLED e REFUNDED
  else Depois da coleta
    M-->>S: 409 — não há cancelamento pelo app
  end
""",
    ),
    (
        "06-Mural-da-Regiao",
        "06 — Mural da região",
        "Pedido agendado, consulta por raio ou rota, oferta e criação de reserva/encomenda confirmada.",
        r"""sequenceDiagram
  actor O as Passageiro / Empresa
  actor D as Motorista
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL
  participant R as RabbitMQ
  participant FCM as Firebase FCM

  O->>F: POST /api/raiji/board com kind, origem, destino e desiredAt
  F->>K: POST /api/board
  K->>M: encaminha com JWT
  M->>M: exige desiredAt com mais de 1 hora
  M->>DB: INSERT board_requests OPEN
  M-->>O: 201 BoardResponse

  D->>F: GET /api/raiji/board/region?lat=...&lng=...
  F->>K: GET /api/board/region
  K->>M: encaminha
  M->>DB: PostGIS 30 km ou rota de carona publicada
  DB-->>M: pedidos compatíveis
  M-->>D: lista de pedidos

  D->>F: POST /api/raiji/board/{id}/offers com preço, rideId ou vehicleId
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: valida carona/veículo e capacidade
  M->>DB: INSERT board_offers PENDING
  M->>R: BOARD_OFFER
  R->>FCM: push para o dono do pedido
  FCM-->>O: nova oferta

  O->>F: POST /api/board/{id}/offers/{offerId}/accept
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: SELECT board_request FOR UPDATE
  alt Oferta em carona existente
    M->>DB: confere rota, horário e capacidade
  else Oferta em veículo novo
    M->>M: cria viagem privada com RideService
  end
  alt Pedido SEAT
    M->>DB: cria RidePassenger CONFIRMED
  else Pedido PACKAGE
    M->>DB: cria Delivery CONFIRMED
  end
  M->>DB: board_request ACCEPTED e demais ofertas DECLINED
  M->>R: BOARD_OFFER_ACCEPTED
  R->>FCM: push para o motorista
  Note over O,M: pagamento, chat e códigos seguem o fluxo normal
""",
    ),
    (
        "07-Frete-Empresa",
        "07 — Frete de empresa",
        "Frete direto ou público, oferta de motorista e fechamento com viagem CARGO exclusiva.",
        r"""sequenceDiagram
  actor E as Membro da Empresa
  actor D as Motorista
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL
  participant KC as Keycloak
  participant R as RabbitMQ
  participant FCM as Firebase FCM
  participant ST as Stripe

  E->>F: POST /api/companies/{companyId}/freight-requests
  F->>K: encaminha
  K->>M: encaminha com JWT
  M->>DB: valida CompanyMembership ACTIVE
  M->>KC: consulta roles efetivas do membro
  M->>DB: INSERT freight_requests OPEN
  alt Frete direto
    M->>R: FREIGHT_REQUEST para o motorista alvo
    R->>FCM: push
    FCM-->>D: frete direto
  else Frete público
    Note over M,DB: motoristas consultam /for-me ou /nearby
  end

  D->>F: GET /api/freight-requests/nearby?lat=...&lng=...
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: consulta fretes públicos abertos
  DB-->>M: resultados
  M-->>D: lista de fretes

  alt Frete direto
    D->>F: POST /api/freight-requests/{id}/accept
    F->>K: encaminha
    K->>M: encaminha
    M->>M: FreightService.acceptDirect
  else Frete público
    D->>F: POST /api/freight-requests/{id}/offers
    F->>K: encaminha
    K->>M: encaminha
    M->>DB: INSERT freight_offers PENDING
    M->>R: FREIGHT_OFFER
    R->>FCM: push para a empresa
    E->>F: POST /api/freight-requests/{id}/offers/{offerId}/accept
    F->>K: encaminha
    K->>M: encaminha
    M->>M: FreightService.acceptOffer
  end

  M->>M: fechar frete
  M->>DB: cria Ride CARGO privada
  M->>DB: cria Delivery CONFIRMED com códigos
  M->>DB: freight_request ACCEPTED e outras ofertas DECLINED
  M->>R: FREIGHT_ACCEPTED
  R->>FCM: push para empresa e motorista

  E->>F: POST /api/deliveries/{id}/payment
  F->>K: encaminha
  K->>M: encaminha
  M->>ST: PaymentIntent delivery:{id}
  ST-->>M: clientSecret
  E->>ST: confirma pagamento
  Note over D,ST: coleta e entrega seguem a sequência 05
""",
    ),
    (
        "08-Chat-Anexos-S3-Push",
        "08 — Chat, anexos no S3 e push",
        "Conversa direta, upload em três passos, mensagem, evento e notificação.",
        r"""sequenceDiagram
  actor A as Usuário A
  actor B as Usuário B
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant CH as Chat
  participant MGO as MongoDB
  participant S3 as S3 / RustFS
  participant R as RabbitMQ
  participant M as Monolito
  participant FCM as Firebase FCM

  A->>F: POST /api/chat/conversations/direct
  F->>K: POST /chat/conversations/direct
  K->>CH: JWT validado
  CH->>MGO: findOrCreateDirect + ConversationMember
  MGO-->>CH: conversa e membros
  CH-->>A: ConversationResponse

  A->>F: POST /api/chat/conversations/{id}/attachments
  F->>K: encaminha
  K->>CH: encaminha
  CH->>CH: valida MIME, tamanho e tipo
  CH->>MGO: INSERT PendingAttachment com TTL
  CH->>S3: presigned POST
  CH-->>A: URL, fields e expiração

  A->>S3: upload direto do arquivo
  S3-->>A: 204

  A->>F: POST /api/chat/conversations/{id}/messages
  F->>K: encaminha
  K->>CH: encaminha
  CH->>S3: HeadObject para conferir tamanho
  CH->>MGO: INSERT Message com anexos
  CH->>MGO: DELETE PendingAttachment
  CH->>R: message.created em raiji.chat
  R->>M: fila monolith.chat-messages
  M->>FCM: ChatMessagePush
  FCM-->>B: push com título e prévia

  B->>F: GET /api/chat/conversations/{id}/messages
  F->>K: encaminha
  K->>CH: encaminha
  CH->>MGO: lista mensagens
  CH->>S3: gera URLs assinadas de 15 min
  CH-->>B: mensagens com URLs temporárias

  Note over CH,MGO: anexos expiram em 24 h — grupos de carona expiram 3 dias após o fim
""",
    ),
    (
        "09-CNH-Role-Driver",
        "09 — CNH, role DRIVER e e-mail",
        "Envio da foto, processamento assíncrono, OCR/SENATRAN, role e e-mail de aprovação.",
        r"""sequenceDiagram
  actor U as Usuário
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL
  participant S3 as S3 / RustFS
  participant INFO as Infosimples
  participant KC as Keycloak
  participant MAIL as Resend

  U->>F: POST /api/users/me/driver/cnh em multipart
  F->>K: encaminha
  K->>M: encaminha com JWT
  M->>S3: guarda a foto temporariamente
  M->>DB: INSERT driver_applications PROCESSING
  M-->>U: 202 PROCESSING

  Note over M,DB: processamento começa após o commit, em outra thread
  M->>S3: lê a foto
  M->>INFO: OCR da CNH
  alt Verificação SENATRAN habilitada
    M->>INFO: validar-cnh com CPF, registro e código
  end
  INFO-->>M: dados da CNH e código de retorno
  M->>M: CnhDecision valida nome, validade e categoria

  alt Aprovado
    M->>KC: Admin API atribui a role DRIVER
    M->>MAIL: e-mail de aprovação
    M->>S3: apaga a foto
    M->>DB: driver_applications APPROVED
    U->>F: GET /api/users/me/driver/cnh
    F->>K: encaminha
    K->>M: encaminha
    M-->>U: APPROVED
    U->>F: renova o token para enxergar DRIVER
  else Rejeitado
    M->>DB: REJECTED com motivo
    M-->>U: permite reenviar
  else Erro técnico
    M->>DB: ERROR
    M-->>U: permite tentar novamente
  end

  opt Modo de testes
    Note over M: RAIJI_DRIVER_VERIFICATION_SKIP=true aprova sem chamar a Infosimples
  end
""",
    ),
    (
        "10-Empresa-CNPJ-Convite",
        "10 — Empresa PJ, CNPJ e convite",
        "Consulta do CNPJ, criação da empresa, convite por e-mail e aceite do membro.",
        r"""sequenceDiagram
  actor U as Usuário
  actor I as Convidado
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant BR as BrasilAPI
  participant DB as PostgreSQL
  participant MAIL as Resend
  participant KC as Keycloak

  U->>F: GET /api/companies/cnpj/{cnpj}
  F->>K: encaminha
  K->>M: encaminha
  M->>BR: GET /api/cnpj/v1/{cnpj}
  BR-->>M: razão social, situação e atividade
  M-->>U: preview do CNPJ

  U->>F: POST /api/companies com CNPJ
  F->>K: encaminha
  K->>M: encaminha
  M->>BR: confirma CNPJ ativo
  M->>DB: INSERT companies
  M->>DB: INSERT company_members OWNER ACTIVE
  M-->>U: 201 CompanyResponse

  U->>F: POST /api/companies/{id}/members com e-mail
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: valida membro ativo e e-mail
  M->>DB: INSERT company_members INVITED
  M->>MAIL: e-mail de convite
  M-->>U: 201 MemberResponse

  I->>F: GET /api/companies/invites
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: lista convites pelo e-mail verificado
  M-->>I: convites pendentes

  I->>F: POST /api/companies/invites/{memberId}/accept
  F->>K: encaminha
  K->>M: encaminha
  M->>KC: consulta e-mail verificado do token
  M->>DB: company_members ACTIVE com userSub
  M-->>I: 200 CompanyResponse

  alt Recusa ou remoção
    I->>F: POST /api/companies/invites/{memberId}/decline
    F->>K: encaminha
    K->>M: encaminha
    M->>DB: company_members DECLINED
  end
""",
    ),
    (
        "11-Estorno",
        "11 — Estorno após pagamento",
        "Cancelamento de reserva ou encomenda paga, Refund no Stripe, auditoria e cupom.",
        r"""sequenceDiagram
  actor A as Passageiro / Remetente
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL
  participant ST as Stripe
  participant AUD as AuditLog
  participant R as RabbitMQ

  A->>F: cancela reserva ou encomenda depois de paga
  F->>K: DELETE ou POST de cancelamento
  K->>M: encaminha
  M->>DB: carrega pedido e payment_status
  alt Não está PAID ou não tem paymentIntentId
    M-->>A: nada a estornar
  else Está PAID
    M->>ST: Refund do PaymentIntent
    alt Refund aceito
      ST-->>M: refundId
      M->>DB: payment_status REFUNDED
      M->>DB: cupom volta a valer
      M->>AUD: ESTORNO_SUCESSO com refundId e valor
      M->>R: notificação de cancelamento
    else Falha no Stripe
      ST-->>M: erro
      M->>AUD: ESTORNO_FALHOU com erro
      Note over M,AUD: o cancelamento continua — a falha fica registrada
    end
  end
""",
    ),
    (
        "12-Repasse-Motorista",
        "12 — Repasse ao motorista",
        "Saldo de viagens concluídas e encomendas entregues, Pix manual e notificação.",
        r"""sequenceDiagram
  actor D as Motorista
  actor ADM as Administrador
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL
  participant R as RabbitMQ
  participant FCM as Firebase FCM

  D->>F: PUT /api/drivers/me/pix-key
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: upsert driver_pix_keys
  M-->>D: chave salva

  ADM->>F: GET /api/admin/payouts/balances
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: itens pagos de viagem COMPLETED ou encomenda DELIVERED
  DB-->>M: itens ainda sem payout_id
  M->>M: PayoutMath calcula pago - comissão
  M-->>ADM: saldo por motorista

  ADM->>F: POST /api/admin/payouts com driverSub e expectedCents
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: SELECT itens FOR UPDATE
  alt Saldo mudou
    M-->>ADM: 409, atualize a lista
  else Saldo confere
    M->>DB: INSERT driver_payouts
    M->>DB: marca payout_id nos itens
    M->>R: DRIVER_PAYOUT_SENT
    R->>FCM: push para o motorista
    FCM-->>D: repasse enviado
    M-->>ADM: 201 DriverPayout
  end
""",
    ),
    (
        "13-Exclusao-Usuario",
        "13 — Exclusão de usuário e eventos do Keycloak",
        "Evento de exclusão, listener, RabbitMQ e cascata no chat; lacuna de consistência no monólito.",
        r"""sequenceDiagram
  actor U as Usuário / Admin
  participant KC as Keycloak
  participant LIS as Listener raiji-rabbitmq
  participant R as RabbitMQ
  participant CH as Chat
  participant MGO as MongoDB
  participant S3 as S3 / RustFS
  participant M as Monolito

  U->>KC: exclui a própria conta ou admin remove o usuário
  KC->>LIS: DELETE_ACCOUNT ou admin DELETE user
  LIS->>LIS: enfileira após o commit da transação
  LIS->>R: user.deleted na exchange raiji.users
  R->>CH: fila chat.user-events
  CH->>MGO: deleteUserCascade
  CH->>MGO: apaga grupos que o usuário criou
  CH->>MGO: apaga conversas diretas e memberships
  CH->>S3: apaga mídia das conversas removidas
  CH->>MGO: apaga o documento User
  Note over CH,MGO: operação idempotente — reentrega não causa erro

  alt Payload inválido
    CH->>R: nack sem requeue para a DLQ
  end

  Note over M: o monólito não consome user.deleted
  Note over M: perfil, veículos, caronas, empresas, CNH e repasses continuam no PostgreSQL pelo sub
""",
    ),
    (
        "14-CI-CD-Deploy",
        "14 — CI/CD, deploy, smoke e rollback",
        "Pipeline do monólito, ECR, EC2, smoke tests, rollback e Guardian.",
        r"""sequenceDiagram
  actor DEV as Desenvolvedor
  participant GH as GitHub Actions
  participant CI as CI Maven
  participant ECR as AWS ECR
  participant EC2 as EC2 Docker Compose
  participant KONG as Kong
  participant SMOKE as Smoke tests
  participant GUARD as Guardian

  DEV->>GH: push na branch develop ou main
  GH->>CI: detect-modules e testes unitários
  CI->>CI: mvn clean verify com IT e JaCoCo >= 80%
  CI->>GH: build do Dockerfile.app
  GH->>ECR: push da imagem env-sha e env-current
  GH->>ECR: preserva env-previous para rollback
  GH->>EC2: SSH, compose pull e up -d
  EC2->>KONG: health-gate e reinício do Kong
  GH->>SMOKE: 4 checks em paralelo
  SMOKE-->>GH: resultados

  alt Tudo OK
    GH->>GH: release e publica URL do ambiente
  else Falha
    GH->>ECR: retag env-previous para env-current
    GH->>EC2: redeploy da versão anterior
    GH->>GH: abre alerta e registra rollback
  end

  loop a cada 10 minutos
    GUARD->>EC2: verifica saúde e erros
    alt Falha confirmada
      GUARD->>ECR: rollback para env-previous
      GUARD->>GH: abre Issue de alerta
    end
  end
""",
    ),
    (
        "15-Observabilidade",
        "15 — Observabilidade e saúde",
        "Sondas, Prometheus, Grafana, RabbitMQ, containers e alertas.",
        r"""sequenceDiagram
  participant PROBE as probe-exporter
  participant APP as Monolito
  participant CH as Chat
  participant FRONT as Front
  participant KONG as Kong
  participant KC as Keycloak
  participant RMQ as RabbitMQ
  participant NODE as node-exporter
  participant PROM as Prometheus
  participant GRAF as Grafana
  participant ALERT as Alertas
  participant OPS as Operação

  loop a cada intervalo
    PROBE->>APP: GET /actuator/health
    PROBE->>CH: GET /health
    PROBE->>FRONT: GET /
    PROBE->>KONG: GET /realms/raiji
    PROBE->>KC: GET /realms/raiji
    PROBE->>PROBE: Docker Engine API dos containers raiji-*
  end
  RMQ-->>PROM: métricas nativas em :15692
  NODE-->>PROM: CPU, RAM, disco e rede do host
  PROBE-->>PROM: up, latência e status HTTP
  PROM->>PROM: avalia alerts.yml
  PROM-->>GRAF: séries temporais
  GRAF-->>OPS: dashboard único
  PROM-->>ALERT: serviço fora, latência > 500 ms, CPU > 85%, memória > 90%, fila acumulando
  ALERT-->>OPS: disparo no Prometheus e no Grafana
""",
    ),
]

SEQUENCES.extend(EXTRAS)


def esc(text: str) -> str:
    return html.escape(text.strip(), quote=False)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    mermaid_js = (DEST.parent / "Modelo-C4-Mermaid" / "mermaid.min.js").read_text(encoding="utf-8")
    sections: list[str] = []
    toc: list[str] = []
    for index, (slug, title, description, source) in enumerate(SEQUENCES, start=1):
        source = apply_types(source)
        (OUT_DIR / f"{slug}.mmd").write_text(source.strip() + "\n", encoding="utf-8")
        toc.append(f'<li><a href="#{slug}">{html.escape(title)}</a></li>')
        sections.append(f"""<section class="sequence-block" id="{slug}">
  <div class="sequence-head"><span class="badge">{index:02d}</span><h2>{html.escape(title)}</h2><p>{html.escape(description)}</p></div>
  <div class="sequence"><pre class="mermaid">{esc(source)}</pre></div>
  <details class="source"><summary>Fonte Mermaid (.mmd)</summary><pre>{esc(source)}</pre></details>
</section>""")

    document = f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Diagramas de sequência — Plataforma Raiji</title>
  <style>
    :root {{ --bg:#f4f7fb; --card:#fff; --ink:#172b4d; --muted:#5e6c84; --line:#d9e2ec; --accent:#0b5cad; }}
    * {{ box-sizing:border-box; }}
    body {{ margin:0; background:var(--bg); color:var(--ink); font-family:"Segoe UI", Roboto, Helvetica, Arial, sans-serif; line-height:1.5; }}
    header {{ position:sticky; top:0; z-index:30; background:rgba(255,255,255,.96); backdrop-filter:blur(8px); border-bottom:1px solid var(--line); }}
    .bar {{ max-width:1500px; margin:0 auto; padding:10px 22px; display:flex; gap:14px; align-items:center; flex-wrap:wrap; font-size:.82rem; }}
    .bar a {{ color:var(--accent); text-decoration:none; font-weight:600; }}
    main {{ max-width:1500px; margin:0 auto; padding:28px 22px 70px; }}
    .hero {{ background:linear-gradient(135deg,#083b66,#0b5cad); color:#fff; border-radius:16px; padding:30px; margin-bottom:24px; }}
    .hero h1 {{ margin:0 0 8px; font-size:clamp(1.6rem,3vw,2.4rem); }}
    .hero p {{ margin:0; max-width:1000px; color:#d8e8fb; }}
    .toc {{ background:#fff; border:1px solid var(--line); border-radius:12px; padding:16px 20px; margin-bottom:26px; }}
    .toc h2 {{ margin:0 0 8px; font-size:.95rem; }}
    .toc ol {{ margin:0; padding-left:22px; columns:2; column-gap:34px; }}
    .toc li {{ margin:4px 0; break-inside:avoid; }}
    .toc a {{ color:var(--accent); text-decoration:none; font-size:.88rem; }}
    .sequence-block {{ background:#fff; border:1px solid var(--line); border-radius:14px; padding:18px 20px 20px; margin:0 0 24px; box-shadow:0 2px 10px rgba(20,40,80,.04); break-inside:avoid; }}
    .sequence-head h2 {{ margin:4px 0 4px; font-size:1.08rem; }}
    .sequence-head p {{ margin:0 0 12px; color:var(--muted); font-size:.88rem; }}
    .badge {{ display:inline-block; background:#e8f1fc; color:#0b4f9c; border:1px solid #c7ddf8; border-radius:999px; padding:2px 9px; font-size:.72rem; font-weight:700; }}
    .sequence {{ overflow:auto; text-align:center; }}
    pre.mermaid {{ margin:0; background:transparent; border:0; text-align:center; }}
    pre.mermaid svg {{ max-width:none !important; height:auto; }}
    .source {{ margin-top:12px; font-size:.8rem; color:var(--muted); }}
    .source summary {{ cursor:pointer; color:var(--accent); }}
    .source pre {{ background:#0f172a; color:#dbeafe; padding:14px; border-radius:10px; overflow:auto; font-size:.72rem; line-height:1.45; }}
    footer {{ max-width:1500px; margin:0 auto; padding:0 22px 30px; color:var(--muted); font-size:.84rem; }}
    @media print {{
      header, .toc, footer, .source, .bar {{ display:none; }}
      body {{ background:#fff; }}
      main {{ max-width:none; padding:0; }}
      .hero {{ background:#fff; color:#000; padding:0 0 12px; }}
      .hero p {{ color:#333; }}
      .sequence-block {{ border:0; box-shadow:none; padding:0; margin:0 0 16px; page-break-inside:avoid; }}
      .sequence-block + .sequence-block {{ page-break-before:always; }}
    }}
  </style>
</head>
<body>
  <header><div class="bar">
    <a href="#top">↑ Topo</a>
    <a href="../Modelo-C4-Mermaid/index.html">Modelo C4</a>
    <a href="../Modelo-C4-Mermaid/C4-Por-Nivel.html">C4 por nível</a>
    <button id="fit-all" type="button">Ajustar</button>
    <button id="actual-all" type="button">100%</button>
  </div></header>
  <main>
    <div class="hero">
      <h1>Diagramas de sequência — Plataforma Raiji</h1>
      <p>31 fluxos que cobrem autenticação, caronas, encomendas, mural, frete, chat, CNH, empresas, pagamentos, estornos, repasses, exclusão de usuário, CI/CD e observabilidade.</p>
      <p>Renderizado com Mermaid JS embutido; as fontes <code>.mmd</code> ficam em <code>sequencias/</code>.</p>
    </div>
    <div class="toc"><h2>Fluxos</h2><ol>{''.join(toc)}</ol></div>
    {''.join(sections)}
  </main>
  <footer>Modelo C4 da plataforma Raiji · estado analisado em 29/11/2026 · 31 sequências.</footer>
  <script>{mermaid_js}</script>
  <script>
    mermaid.initialize({{
      startOnLoad: false,
      theme: "default",
      securityLevel: "loose",
      fontFamily: "Trebuchet MS, Verdana, Arial, sans-serif",
      sequence: {{ useMaxWidth: false, wrap: true, showSequenceNumbers: false, diagramMarginX: 20, diagramMarginY: 20 }}
    }});
    (async () => {{
      await mermaid.run({{ querySelector: ".mermaid" }});
      const svgs = [...document.querySelectorAll("svg")];
      function actualAll() {{
        for (const svg of svgs) {{
          const width = svg.viewBox && svg.viewBox.baseVal ? svg.viewBox.baseVal.width : 0;
          svg.style.maxWidth = "none";
          svg.style.width = width ? width + "px" : "auto";
          svg.style.height = "auto";
        }}
      }}
      function fitAll() {{
        for (const svg of svgs) {{
          const box = svg.closest(".sequence");
          const width = svg.viewBox && svg.viewBox.baseVal ? svg.viewBox.baseVal.width : 0;
          const available = box ? box.clientWidth - 8 : width;
          svg.style.maxWidth = "none";
          svg.style.width = width ? Math.min(width, available) + "px" : "100%";
          svg.style.height = "auto";
        }}
      }}
      document.getElementById("fit-all").onclick = fitAll;
      document.getElementById("actual-all").onclick = actualAll;
      for (const svg of svgs) {{
        const width = svg.viewBox && svg.viewBox.baseVal ? svg.viewBox.baseVal.width : 0;
        svg.style.maxWidth = "none";
        svg.style.width = width ? Math.min(width, 1800) + "px" : "auto";
        svg.style.height = "auto";
      }}
    }})().catch((error) => {{
      console.error("Falha ao renderizar as sequências:", error);
    }});
  </script>
</body>
</html>
"""
    HTML_OUT.write_text(document, encoding="utf-8")
    print(f"ok {HTML_OUT} ({HTML_OUT.stat().st_size / 1024 / 1024:.2f} MB)")
    print(f"ok {len(SEQUENCES)} fontes em {OUT_DIR}")


if __name__ == "__main__":
    main()
