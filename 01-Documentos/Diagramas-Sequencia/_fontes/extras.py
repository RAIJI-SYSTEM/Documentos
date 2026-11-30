#!/usr/bin/env python3
"""Sequências complementares: cobrem os fluxos que faltavam nos 15 iniciais."""
from __future__ import annotations

EXTRAS = [
    (
        "16-Cadastro-User-Created",
        "16 — Cadastro e evento user.created",
        "Criação no Keycloak, listener, RabbitMQ e ensureUser no chat.",
        r"""sequenceDiagram
  actor U as Usuário
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant KC as Keycloak
  participant LIS as Listener raiji-rabbitmq
  participant R as RabbitMQ
  participant CH as Chat
  participant MGO as MongoDB

  U->>F: abre /login e escolhe cadastro
  F-->>U: redirect para /registrations do Keycloak
  U->>K: GET /realms/raiji/protocol/openid-connect/registrations
  K->>KC: proxy
  KC-->>U: formulário de cadastro
  U->>KC: envia nome, e-mail e senha
  KC->>KC: cria usuário e dispara REGISTER
  KC->>LIS: evento REGISTER após o commit
  LIS->>R: user.created em raiji.users
  R->>CH: fila chat.user-events
  CH->>MGO: ensureUser(keycloakId)
  Note over CH,MGO: operação idempotente
  Note over CH,MGO: perfil no monólito é criado sob demanda no primeiro /api/users/me

  alt Eventos desabilitados no realm
    Note over KC,LIS: user.created não é emitido e o chat cria no primeiro acesso
  end
""",
    ),
    (
        "17-Perfil-Tipo-Conta-Driver",
        "17 — Perfil, PF/PJ e entrada/saída de motorista",
        "Perfil, telefone, tipo de conta, role DRIVER e bloqueio por viagem ativa.",
        r"""sequenceDiagram
  actor U as Usuário
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL
  participant KC as Keycloak
  participant R as RabbitMQ

  U->>F: GET /api/raiji/users/me
  F->>K: GET /api/users/me
  K->>M: encaminha com JWT
  M->>DB: busca UserBusinessProfile
  M-->>U: perfil, tipo de conta e roles do token

  U->>F: PATCH /api/users/me com telefone
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: upsert user_business_profiles
  M-->>U: contato atualizado

  U->>F: PUT /api/users/me/account-type com PJ
  F->>K: encaminha
  K->>M: encaminha
  M->>KC: Admin API remove PF e adiciona PJ
  M-->>U: perfil atualizado
  Note over U,M: o app precisa renovar o token para ver a nova role

  U->>F: POST /api/users/me/driver
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: exige DriverApplication APPROVED e CNH válida
  M->>KC: Admin API adiciona a role DRIVER
  M-->>U: perfil com DRIVER

  U->>F: DELETE /api/users/me/driver
  F->>K: encaminha
  K->>M: encaminha
  M->>M: RideDriverActivityChecker verifica caronas ativas
  alt Existe carona PLANNED ou IN_PROGRESS
    M-->>U: 409, finalize ou cancele as viagens antes
  else Sem viagem ativa
    M->>KC: Admin API remove a role DRIVER
    M-->>U: perfil sem DRIVER
  end

  U->>F: GET /api/users/me/contact
  F->>K: encaminha
  K->>M: encaminha
  M-->>U: e-mail e primeiro nome do Keycloak
""",
    ),
    (
        "18-Veiculos-Codigo-Motorista",
        "18 — Veículos e código do motorista",
        "CRUD de veículos, código de 8 dígitos e busca de motorista por código.",
        r"""sequenceDiagram
  actor D as Motorista
  actor P as Passageiro
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL

  D->>F: POST /api/raiji/vehicles
  F->>K: POST /api/vehicles
  K->>M: encaminha com JWT
  M->>M: normaliza placa e valida capacidade
  M->>DB: INSERT vehicles
  M-->>D: 201 VehicleResponse

  D->>F: GET /api/raiji/vehicles
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: findByOwnerSub
  M-->>D: lista de veículos

  D->>F: PUT /api/vehicles/{id}
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: valida dono e atualiza
  M-->>D: veículo atualizado

  D->>F: DELETE /api/vehicles/{id}
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: active = false, sem apagar o histórico
  M-->>D: 204

  D->>F: GET /api/raiji/rides/drivers/me/code
  F->>K: encaminha
  K->>M: encaminha
  M->>M: DriverCodes aplica SHA-256 no sub
  M-->>D: código de 8 dígitos

  P->>F: GET /api/raiji/rides/drivers/by-code/48213759
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: findDistinctDriverSubs
  M->>M: calcula o hash de cada sub até encontrar
  alt Código válido
    M->>DB: próximas caronas públicas do motorista
    M-->>P: motorista, nome e viagens
  else Código inválido
    M-->>P: 404
  end
""",
    ),
    (
        "19-Intencoes-Viagem",
        "19 — Intenções de viagem",
        "Pedido do passageiro e oferta do motorista fora da busca tradicional.",
        r"""sequenceDiagram
  actor P as Passageiro
  actor D as Motorista
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL

  P->>F: POST /api/raiji/ride-intents com tipo PASSENGER_REQUEST
  F->>K: POST /api/ride-intents
  K->>M: encaminha com JWT
  M->>M: valida tipo, modo, raio e expiresAt
  M->>DB: INSERT ride_intents ACTIVE
  M-->>P: 201 RideIntentResponse

  D->>F: GET /api/raiji/ride-intents/nearby?lat=...&lng=...
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: consulta PostGIS por origem/destino e validade
  DB-->>M: intenções ativas
  M-->>D: pedidos próximos

  D->>F: POST /api/raiji/ride-intents com tipo DRIVER_OFFER
  F->>K: encaminha
  K->>M: encaminha
  M->>M: valida modo ROUTE ou FREE
  M->>DB: INSERT ride_intents ACTIVE
  M-->>D: oferta publicada

  P->>F: GET /api/raiji/ride-intents/me
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: findByUserSub
  M-->>P: minhas intenções

  P->>F: DELETE /api/raiji/ride-intents/{id}
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: status CANCELLED
  M-->>P: 204

  Note over M,DB: as consultas filtram expiresAt. ACTIVE, MATCHED, CANCELLED e EXPIRED são os estados previstos
""",
    ),
    (
        "20-Gestao-Carona",
        "20 — Gestão da carona",
        "Preço, encerramento de reservas, início, fim e aceitar todos.",
        r"""sequenceDiagram
  actor D as Motorista
  actor P as Passageiro
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL
  participant R as RabbitMQ
  participant FCM as Firebase FCM

  D->>F: GET /api/raiji/rides/price-preview?price=...
  F->>K: encaminha
  K->>M: encaminha
  M->>M: SegmentPricing calcula comissão e repasse
  M-->>D: PriceBreakdown

  D->>F: PATCH /api/raiji/rides/{id}/price
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: valida dono e status PLANNED
  M->>DB: atualiza pricePerPassenger
  M-->>D: RideResponse

  D->>F: POST /api/raiji/rides/{id}/close-bookings
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: bookings_closed = true
  M->>DB: rejeita pedidos PENDING
  M->>R: notificações de recusa
  M-->>D: RideResponse

  D->>F: POST /api/raiji/rides/{id}/start
  F->>K: encaminha
  K->>M: encaminha
  M->>M: exige início até 1 hora antes da partida
  M->>DB: status IN_PROGRESS e startedAt
  M->>DB: rejeita pedidos PENDING
  M->>R: RideChatChanged
  M-->>D: RideResponse

  D->>F: POST /api/raiji/rides/{id}/finish
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: status COMPLETED e completedAt
  M->>DB: reservas CONFIRMED viram COMPLETED
  M->>R: RideChatChanged
  M-->>D: RideResponse

  D->>F: POST /api/raiji/rides/{id}/requests/accept-all
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: SELECT carona FOR UPDATE
  loop enquanto houver vaga e capacidade
    M->>DB: confirma próximo pedido de viagem inteira
    M->>R: RideDecisionEvent ACCEPT
    R->>FCM: push para o passageiro
  end
  Note over M,DB: pedidos de trecho ficam para decisão individual
  M-->>D: AcceptAllResponse com aceitos e restantes

  alt Capacidade esgotada
    M-->>D: restantes permanecem PENDING ou são recusados
  end
""",
    ),
    (
        "21-Bagagem-Alteracao",
        "21 — Alteração e aprovação de bagagem",
        "Atualização imediata, aumento de carga e decisão do motorista.",
        r"""sequenceDiagram
  actor P as Passageiro
  actor D as Motorista
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL
  participant R as RabbitMQ
  participant FCM as Firebase FCM

  P->>F: PUT /api/raiji/rides/{rideId}/requests/{requestId}/baggage
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: carrega reserva e bagagem atual
  M->>M: compara peso, volume e quantidade

  alt Pedido ainda PENDING ou carga não aumenta
    M->>DB: substitui a bagagem e mantém a vaga
    M-->>P: RidePassengerResponse
  else Pedido CONFIRMED e carga aumenta
    M->>DB: mantém bagagem antiga e grava nova com pendingApproval
    M->>R: BAGGAGE_CHANGE_REQUEST
    R->>FCM: push para o motorista
    FCM-->>D: passageiro quer levar mais bagagem
    M-->>P: alteração aguardando aprovação
  end

  D->>F: PATCH /api/raiji/rides/{rideId}/requests/{requestId}/baggage com ACCEPT
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: aprova a bagagem nova e remove a antiga
  M->>R: BAGGAGE_CHANGE_APPROVED
  R->>FCM: push para o passageiro
  FCM-->>P: bagagem aprovada

  alt Motorista recusa
    D->>F: PATCH .../baggage com REJECT
    F->>K: encaminha
    K->>M: encaminha
    M->>DB: descarta a bagagem nova e mantém a anterior
    M->>R: BAGGAGE_CHANGE_REJECTED
    R->>FCM: push para o passageiro
  end

  alt Viagem já começou
    M-->>P: 409, bagagem não pode mais mudar
  end
""",
    ),
    (
        "22-Encomendas-Leitura",
        "22 — Encomendas: histórico, detalhe e visão do motorista",
        "Fluxos de leitura que não alteram estado, com autorização por remetente, empresa ou motorista.",
        r"""sequenceDiagram
  actor S as Remetente / Empresa
  actor D as Motorista
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL

  S->>F: GET /api/raiji/deliveries/mine
  F->>K: GET /api/deliveries/mine
  K->>M: encaminha com JWT
  M->>DB: busca por senderSub e empresas ativas
  M-->>S: encomendas e status

  D->>F: GET /api/raiji/deliveries/driving
  F->>K: GET /api/deliveries/driving
  K->>M: encaminha
  M->>DB: busca encomendas das caronas do motorista
  M-->>D: encomendas em transporte

  D->>F: GET /api/raiji/rides/{rideId}/deliveries
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: valida dono da carona e lista encomendas
  M-->>D: lista sem códigos de coleta/entrega

  S->>F: GET /api/raiji/deliveries/{id}
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: carrega Delivery e Ride
  alt Remetente ou membro da empresa
    M-->>S: detalhe com pickupCode e keyword
  else Motorista da carona
    M-->>D: detalhe sem os códigos
  else Outro usuário
    M-->>S: 404 para não revelar a encomenda
  end
""",
    ),
    (
        "23-Mural-Frete-Cancelamentos",
        "23 — Mural e frete: cancelamentos e retiradas",
        "Detalhe, listagens, cancelamento, recusa e retirada de oferta.",
        r"""sequenceDiagram
  actor O as Dono do pedido
  actor D as Motorista
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL
  participant R as RabbitMQ
  participant FCM as Firebase FCM

  O->>F: GET /api/raiji/board/mine
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: lista board_requests do solicitante
  M-->>O: pedidos e status

  O->>F: GET /api/raiji/board/{id}
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: carrega pedido, ofertas e compatibilidade
  M-->>O: detalhe do pedido

  O->>F: POST /api/raiji/board/{id}/cancel
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: board_request CANCELLED
  M->>DB: ofertas PENDING viram DECLINED
  M->>R: BOARD_CANCELLED
  R->>FCM: push para os motoristas
  M-->>O: BoardResponse

  D->>F: DELETE /api/raiji/board/{id}/offers/{offerId}
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: oferta WITHDRAWN
  M-->>D: 204

  O->>F: DELETE ou POST /api/freight-requests/{id}/cancel
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: freight_request CANCELLED
  M->>R: FREIGHT_CANCELLED
  R->>FCM: push para o motorista alvo
  M-->>O: FreightResponse

  D->>F: POST /api/freight-requests/{id}/decline
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: freight_request DECLINED com motivo
  M->>R: FREIGHT_DECLINED
  R->>FCM: push para a empresa

  D->>F: DELETE /api/freight-requests/{id}/offers/{offerId}
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: freight_offer WITHDRAWN
  M-->>D: 204

  D->>F: GET /api/freight-offers/mine
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: lista ofertas por motorista
  M-->>D: ofertas e status
""",
    ),
    (
        "24-Notificacoes-Push",
        "24 — Notificações e push",
        "Caixa de entrada, não lidas, marcar lidas, registro do aparelho e token inválido.",
        r"""sequenceDiagram
  actor U as Usuário
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL
  participant FCM as Firebase FCM
  participant BFF as Preferências do BFF

  U->>F: GET /api/raiji/notifications?audience=DRIVER
  F->>K: GET /api/notifications
  K->>M: encaminha com JWT
  M->>DB: top 100 por recipientSub e audience
  M-->>U: notificações

  U->>F: GET /api/raiji/notifications/unread-count
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: count readAt is null
  M-->>U: contador

  U->>F: POST /api/raiji/notifications/read
  F->>K: encaminha
  K->>M: encaminha
  alt ids informados
    M->>DB: marca apenas os ids
  else lista vazia
    M->>DB: marca todas da audience
  end
  M-->>U: quantidade atualizada

  U->>F: GET /api/raiji/push/devices/status
  F->>K: encaminha
  K->>M: encaminha
  M-->>U: push habilitado ou desligado

  U->>F: PUT /api/raiji/push/devices com token e platform
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: upsert push_devices por token
  M-->>U: 204

  M->>FCM: envia push para os tokens do usuário
  alt FCM responde UNREGISTERED ou token inválido
    FCM-->>M: token inválido
    M->>DB: remove o token de push_devices
  end

  U->>F: DELETE /api/raiji/push/devices
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: remove token do usuário
  M-->>U: 204

  U->>BFF: GET/PATCH /api/notifications/preferences
  Note over BFF: preferências ainda em memória, não persistidas por usuário
""",
    ),
    (
        "25-Recompensas-Cupons",
        "25 — Recompensas e cupons",
        "Cupom de boas-vindas, anúncio premiado, SSV, uso no pagamento e restauração no estorno.",
        r"""sequenceDiagram
  actor U as Usuário
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL
  participant ADM as Google AdMob
  participant ST as Stripe

  U->>F: GET /api/raiji/rewards
  F->>K: GET /api/rewards
  K->>M: encaminha
  M->>DB: progresso e cupons do usuário
  opt Primeiro acesso
    M->>DB: cria cupom WELCOME de boas-vindas
  end
  M-->>U: RewardsState com cupons e missão

  alt App nativo com anúncio premiado
    U->>ADM: assiste anúncio recompensado
    ADM->>K: GET /api/public/rewards/admob-ssv com assinatura
    K->>M: rota pública
    M->>M: AdMobVerifier valida ECDSA P-256
    M->>DB: registra transactionId em reward_ad_credits
    M->>DB: soma pontos em reward_progress
    opt Missão concluída
      M->>DB: cria cupom ADS
    end
    M-->>ADM: 200
  else Modo de testes
    U->>F: POST /api/raiji/rewards/ad-watched com transactionId
    F->>K: encaminha
    K->>M: encaminha
    M->>DB: credita o anúncio de forma idempotente
    M-->>U: RewardsState atualizado
  end

  U->>F: inicia pagamento com cupom
  F->>K: POST .../payment com cupom
  K->>M: encaminha
  M->>DB: CouponService calcula desconto mínimo de R$ 1,00
  M->>ST: cria PaymentIntent com o valor descontado
  ST-->>M: pagamento confirmado
  M->>DB: marca cupom como usado apenas em PAID
  alt Cancelamento depois do pagamento
    M->>ST: Refund
    M->>DB: cupom volta a valer
  end
""",
    ),
    (
        "26-Chat-Gestao",
        "26 — Chat: lista, leitura, grupos e administração",
        "Listagem, marcar lida, membros, CRUD de grupos e moderação chat-admin.",
        r"""sequenceDiagram
  actor U as Usuário
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant CH as Chat
  participant MGO as MongoDB
  participant KC as Keycloak
  actor ADM as chat-admin

  U->>F: GET /api/chat/conversations?type=group
  F->>K: GET /chat/conversations
  K->>CH: JWT validado
  CH->>MGO: memberships, conversas, última mensagem e unread
  MGO-->>CH: dados agregados
  CH-->>U: lista paginada

  U->>F: GET /api/chat/conversations/{id}
  F->>K: encaminha
  K->>CH: encaminha
  CH->>MGO: requireConversation por membro
  CH-->>U: detalhe e membros

  U->>F: POST /api/chat/conversations/{id}/read
  F->>K: encaminha
  K->>CH: encaminha
  CH->>MGO: lastReadAt = now
  CH-->>U: 204

  U->>F: PATCH /api/chat/conversations/{id}
  F->>K: encaminha
  K->>CH: encaminha
  CH->>MGO: atualiza nome/contexto do grupo
  CH-->>U: conversa atualizada

  U->>F: POST /api/chat/conversations/{id}/members
  F->>K: encaminha
  K->>CH: encaminha
  CH->>MGO: addMembers idempotente
  CH-->>U: membros atualizados

  U->>F: POST /api/chat/groups
  F->>K: encaminha
  K->>CH: encaminha
  CH->>MGO: cria Conversation group + Group + membros
  CH-->>U: grupo criado

  U->>F: PATCH /api/chat/groups/{id}
  F->>K: encaminha
  K->>CH: encaminha
  CH->>MGO: valida criador ou admin e renomeia
  CH-->>U: grupo atualizado

  U->>F: DELETE /api/chat/conversations/{id}
  F->>K: encaminha
  K->>CH: encaminha
  alt Dono do grupo ou admin
    CH->>MGO: deleteConversation e mídia no S3
    CH-->>U: 204
  else Membro comum
    CH-->>U: 403
  end

  ADM->>F: DELETE /api/chat/users/{id} ou conversa
  F->>K: encaminha
  K->>CH: JWT com role chat-admin
  CH->>KC: confere chat-admin
  CH->>MGO: cascata administrativa
  CH-->>ADM: 204
""",
    ),
    (
        "27-Empresa-Membros",
        "27 — Empresa: membros, remoção e papéis",
        "Listagem, detalhe, convite, remoção, saída e regras de OWNER.",
        r"""sequenceDiagram
  actor U as Membro
  actor OWN as OWNER
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL
  participant MAIL as Resend

  U->>F: GET /api/raiji/companies/mine
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: empresas com membership ACTIVE
  M-->>U: lista de empresas

  U->>F: GET /api/raiji/companies/{id}
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: empresa e membros
  M-->>U: detalhe e papéis

  OWN->>F: POST /api/raiji/companies/{id}/members com e-mail
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: valida OWNER/MEMBER ativo e e-mail
  M->>DB: INSERT company_members INVITED
  M->>MAIL: envia convite
  M-->>OWN: membro convidado

  U->>F: POST /api/companies/invites/{memberId}/decline
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: company_members DECLINED
  M-->>U: 204

  OWN->>F: DELETE /api/companies/{id}/members/{memberId}
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: valida OWNER e remove/cancela convite
  M->>DB: company_members REMOVED
  M-->>OWN: 204

  alt Membro quer sair
    U->>F: DELETE /api/companies/{id}/members/{userId}
    F->>K: encaminha
    K->>M: encaminha
    M->>DB: valida que é o próprio membro
    M->>DB: status REMOVED
    M-->>U: 204
  else OWNER tenta sair
    M-->>OWN: 409, o OWNER não pode sair da empresa
  end
""",
    ),
    (
        "28-Scheduler-Startup",
        "28 — Startup, Flyway e scheduler de caronas",
        "Migrações, validação do schema, promoção automática e ressincronização do chat.",
        r"""sequenceDiagram
  participant BOOT as Spring Boot
  participant FLY as Flyway
  participant HIB as Hibernate
  participant DB as PostgreSQL
  participant SCHED as RideStatusScheduler
  participant LIFE as RideLifecycleService
  participant SYNC as RideChatSync
  participant R as RabbitMQ
  participant CH as Chat

  BOOT->>FLY: inicia com 26 migrações V1 a V27
  FLY->>DB: valida e aplica migrações pendentes
  DB-->>FLY: schema atualizado
  BOOT->>HIB: ddl-auto validate
  HIB->>DB: confere entidades e tabelas
  alt Schema inválido
    BOOT-->>BOOT: falha ao subir
  else Schema válido
    BOOT->>SCHED: agenda fixedDelay de 60 s
    BOOT->>SYNC: ApplicationReadyEvent
    SYNC->>DB: busca caronas PLANNED e IN_PROGRESS
    SYNC->>R: reenvia ride.synced das caronas ativas
    R->>CH: chat.ride-events
    Note over SYNC,CH: corrige grupos perdidos enquanto o RabbitMQ estava fora
  end

  loop a cada 60 segundos
    SCHED->>DB: findByStatus PLANNED e departureDate <= now
    alt Existe carona vencida
      SCHED->>LIFE: iniciar ride
      LIFE->>DB: status IN_PROGRESS e startedAt
      LIFE->>DB: rejeita pedidos PENDING
      LIFE->>R: RideChatChanged
      SCHED-->>SCHED: retorna quantidade promovida
    else Nenhuma carona vencida
      SCHED-->>SCHED: retorna 0, operação idempotente
    end
  end
""",
    ),
    (
        "29-RabbitMQ-DLQ-Reconexao",
        "29 — RabbitMQ: DLQ, reconexão e reentrega",
        "Consumidores do chat, falhas temporárias, payload inválido e recuperação da conexão.",
        r"""sequenceDiagram
  participant CH as Chat
  participant R as RabbitMQ
  participant DLQ as DLX e DLQ
  participant KC as Keycloak
  participant M as Monolito
  participant OPS as Operação

  CH->>R: conecta com recovery e setup dos consumers
  R-->>CH: conexão estabelecida
  CH->>R: assertExchange raiji.users e raiji.rides
  CH->>R: assertQueue chat.user-events e chat.ride-events com DLQ
  KC->>R: publica user.created ou user.deleted
  R->>CH: entrega evento

  alt Evento processado
    CH->>R: ack
  else Payload inválido ou ZodError
    CH->>R: nack sem requeue
    R->>DLQ: mensagem vai para a DLQ
    Note over CH,DLQ: erro permanente não bloqueia a fila
  else Falha temporária, Mongo fora ou evento fora de ordem
    CH->>CH: aguarda 5 segundos
    CH->>R: nack com requeue
    R->>CH: reentrega
  end

  alt Conexão cai
    R-->>CH: disconnect
    CH->>CH: publisher = null e log de reconexão
    CH->>R: recovery tenta reconectar com backoff
    R-->>CH: nova conexão
    CH->>R: setup recria exchanges, filas, bindings e consumers
  end

  M->>R: consome message.created em monolith.chat-messages
  Note over M,R: o monólito não tem DLQ própria — falhas viram log e o chat não reenvia
  Note over KC,R: o listener do Keycloak não tem outbox — broker fora do ar perde o evento
  OPS->>R: monitora filas, consumidores e mensagens não confirmadas
""",
    ),
    (
        "30-Sessao-Refresh-Logout",
        "30 — Sessão: refresh, logout e preferências",
        "Renovação de token, encerramento de sessão e preferências simuladas no BFF.",
        r"""sequenceDiagram
  actor U as Usuário
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant KC as Keycloak
  participant BFF as Preferências do BFF

  U->>F: acessa uma tela autenticada
  F->>F: getAccessToken verifica expiresAt
  alt Token ainda válido
    F-->>U: usa access token atual
  else Token perto de expirar
    F->>K: POST /api/auth/token com grant_type refresh_token
    K->>KC: token endpoint
    KC-->>F: novo access, refresh e id token
    F->>F: atualiza localStorage
    F-->>U: nova sessão
  end

  U->>F: clica em sair
  F->>F: limpa localStorage
  F->>K: POST /api/auth/logout com refresh token
  K->>KC: encerra a sessão
  KC-->>F: 204
  F-->>U: volta para /login

  U->>BFF: GET /api/notifications/preferences?modo=motorista
  BFF-->>U: preferências em memória
  U->>BFF: PATCH /api/notifications/preferences
  BFF->>BFF: atualiza o objeto em memória
  BFF-->>U: preferências atualizadas
  Note over BFF: não persiste por usuário e reinicia com o servidor
""",
    ),
    (
        "31-Consultas-Caronas",
        "31 — Consultas e históricos de caronas",
        "Leituras de caronas, reservas do passageiro e solicitações do motorista.",
        r"""sequenceDiagram
  actor D as Motorista
  actor P as Passageiro
  participant F as FRONT-PWA / BFF
  participant K as Kong
  participant M as Monolito
  participant DB as PostgreSQL

  D->>F: GET /api/raiji/rides/mine?status=PLANNED
  F->>K: GET /api/rides/mine
  K->>M: encaminha com JWT
  M->>DB: findByDriverSub e status
  M-->>D: caronas do motorista

  P->>F: GET /api/raiji/rides/bookings/mine
  F->>K: GET /api/rides/bookings/mine
  K->>M: encaminha
  M->>DB: reservas por passengerSub
  M-->>P: histórico de reservas

  P->>F: GET /api/raiji/rides/{id}
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: carrega Ride, reservas e rota
  alt Motorista ou passageiro da carona
    M-->>P: detalhe da carona
  else Outro usuário
    M-->>P: 404
  end

  D->>F: GET /api/raiji/rides?from=...&to=...&date=...
  F->>K: GET /api/rides
  K->>M: encaminha
  M->>DB: filtros e paginação
  M-->>D: página de caronas

  D->>F: GET /api/raiji/rides/{rideId}/requests
  F->>K: encaminha
  K->>M: encaminha
  M->>DB: reservas da carona com bagagem
  M-->>D: solicitações para decisão

  Note over M,DB: todas as operações são somente leitura
""",
    ),

]
