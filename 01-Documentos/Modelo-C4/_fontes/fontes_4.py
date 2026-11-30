#!/usr/bin/env python3
"""Gera as fontes Mermaid do nível 4 (código) e das máquinas de estado do Raiji."""
from pathlib import Path
import re
from c4_style import transform_c4

OUT = Path(__file__).resolve().parent / "mermaid"
OUT.mkdir(parents=True, exist_ok=True)

def filter_subgraph_styles(body: str, _styles: str = "") -> str:
    """Remove `style` de subgrafos que não existem neste diagrama.

    No Mermaid JS, `style id` de um id inexistente cria um nó vazio. O bloco
    compartilhado de estilos tem todos os subgrafos possíveis, então filtramos.
    """
    present = set(re.findall(r"subgraph\s+([A-Za-z0-9_]+)", body))
    keep = []
    for line in body.splitlines():
        match = re.match(r"\s*style\s+([A-Za-z0-9_]+)", line)
        if match and match.group(1) not in present:
            continue
        keep.append(line)
    return "\n".join(keep)

STYLE = """%%{init: {"theme":"base","themeVariables":{"fontFamily":"Trebuchet MS, Verdana, Arial","fontSize":"14px"}}}%%
flowchart __DIR__
  classDef aggregate fill:#438DD5,color:#FFFFFF,stroke:#2E6295,stroke-width:2px;
  classDef entity fill:#85BBF0,color:#000000,stroke:#5D82A8,stroke-width:1px;
  classDef value fill:#F5DA81,color:#000000,stroke:#B8A04F,stroke-width:1px;
  classDef enum fill:#D6E6F5,color:#000000,stroke:#7FA6C9,stroke-width:1px;
  classDef service fill:#B7D7A8,color:#000000,stroke:#6F9F5B,stroke-width:1px;
  classDef repo fill:#F2C6A0,color:#000000,stroke:#B87B45,stroke-width:1px;
  classDef external fill:#8C8C8C,color:#FFFFFF,stroke:#5E5E5E,stroke-width:1px;
  classDef state fill:#DDEBF7,color:#000000,stroke:#5B9BD5,stroke-width:2px;
  classDef final fill:#C6EFCE,color:#000000,stroke:#548235,stroke-width:2px;
  classDef bad fill:#FFC7CE,color:#000000,stroke:#C00000,stroke-width:2px;
  classDef note fill:#FFF2CC,color:#000000,stroke:#D6B656,stroke-width:1px;
"""

SUB = """
  style agregado fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style intencao fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style base fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style enums fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style servicos fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style entrega fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style mural fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style frete fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style usuario fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style empresa fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style cnh fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style chat fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style dinheiro fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style maquinas fill:#FFFFFF,stroke:#B0B0B0,color:#333333
"""

FILES = {}

# ---------------------------------------------------------------------------
# Domínio: carona
# ---------------------------------------------------------------------------
FILES["C4-Nivel-4-Codigo-Dominio-Carona"] = STYLE.replace("__DIR__", "TB") + """
  subgraph agregado["Agregado Carona"]
    RIDE["Ride<br/>id · type · driverSub · vehicleId<br/>origin/destination · departureDate<br/>pricePerPassenger · pricePerPackage<br/>totalSeats · availableSeats<br/>status · cargoDetails · geo<br/>bookingsClosed · timestamps"]
    PASS["RidePassenger<br/>id · rideId · passengerSub<br/>status · price · fullRoute<br/>paymentStatus · paymentIntentId<br/>couponId · discountCents<br/>pickup/dropoff · completedAt"]
    BAG["Baggage<br/>id · ridePassengerId<br/>type · quantity<br/>dimensões · weightKg<br/>pendingApproval"]
  end

  subgraph intencao["Intenção de viagem"]
    INTENT["RideIntent<br/>id · userSub<br/>type · mode · status<br/>origem/destino · geo<br/>desiredAt · expiresAt"]
  end

  subgraph base["Base e valores"]
    AUD["AuditableEntity<br/>createdBy · createdAt<br/>updatedBy · updatedAt<br/>deletedAt · version"]
    CARGO["CargoDetails<br/>maxWeightKg · maxLengthCm<br/>maxWidthCm · maxHeightCm<br/>observation"]
    PRICE["SegmentPricing<br/>preço do trecho"]
  end

  subgraph enums["Enumerações"]
    RT["RideType<br/>PASSENGER · CARGO · MIXED"]
    RS["RideStatus<br/>PLANNED · IN_PROGRESS<br/>COMPLETED · CANCELLED"]
    RV["RideVisibility<br/>PUBLIC · PRIVATE"]
    RPS["RidePassengerStatus<br/>PENDING · CONFIRMED<br/>CANCELLED · COMPLETED"]
    PS["PaymentStatus<br/>NOT_REQUIRED · UNPAID<br/>PROCESSING · PAID · REFUNDED"]
    BT["BaggageType<br/>MOCHILA · SACOLA · MALA · CAIXA"]
    RI["RideIntentType / Mode / Status<br/>PASSENGER_REQUEST · DRIVER_OFFER<br/>ROUTE · FREE<br/>ACTIVE · MATCHED · CANCELLED · EXPIRED"]
  end

  subgraph servicos["Serviços e repositórios"]
    S1["RideService"]
    S2["RidePassengerService"]
    S3["RideLifecycleService"]
    S4["CargoCapacityService"]
    S5["RideStatusScheduler"]
    R1["RideRepository"]
    R2["RidePassengerRepository"]
    R3["RideIntentRepository"]
    R4["AuditLogRepository"]
  end

  RIDE -->|"1:N"| PASS
  PASS -->|"1:N"| BAG
  INTENT -.->|"pode casar com"| RIDE
  RIDE --> CARGO
  RIDE --> RV
  RIDE --> RS
  PASS --> RPS
  PASS --> PS
  BAG --> BT
  INTENT --> RI
  AUD -.->|"herda"| RIDE
  AUD -.->|"herda"| PASS
  AUD -.->|"herda"| INTENT
  AUD -.->|"herda"| BAG
  S1 --> RIDE
  S1 --> PRICE
  S2 --> RIDE
  S2 --> PASS
  S2 --> S4
  S3 --> S2
  S5 --> S3
  S1 --> R1
  S2 --> R2
  S5 --> R1
  R3 --> INTENT
  R4 --> AUD
  PS -.->|"estado do pagamento"| PASS

  class RIDE,PASS aggregate
  class BAG,INTENT,CARGO,AUD value
  class RT,RS,RV,RPS,PS,BT,RI enum
  class S1,S2,S3,S4,S5 service
  class R1,R2,R3,R4 repo
""" + SUB

# ---------------------------------------------------------------------------
# Domínio: encomenda, frete e mural
# ---------------------------------------------------------------------------
FILES["C4-Nivel-4-Codigo-Dominio-Encomenda-Frete-Mural"] = STYLE.replace("__DIR__", "TB") + """
  subgraph entrega["Agregado Encomenda"]
    DEL["Delivery<br/>id · rideId · senderSub · companyId<br/>status · packageDetails<br/>pickup/dropoff · price<br/>pickupCode · deliveryKeyword<br/>failedCodeAttempts · paymentStatus<br/>paymentIntentId · couponId<br/>timestamps · payoutId"]
    PD["PackageDetails<br/>size · description · weightKg<br/>length/width/height · fragile<br/>declaredValue · recipient"]
  end

  subgraph mural["Mural da região"]
    BRQ["BoardRequest<br/>id · kind · requesterSub<br/>companyId · status<br/>origem/destino · desiredAt<br/>packageDetails<br/>acceptedOfferId · rideId<br/>bookingId · deliveryId"]
    BRO["BoardOffer<br/>id · requestId · driverSub<br/>price · message<br/>rideId ou vehicleId<br/>status"]
  end

  subgraph frete["Frete de empresa"]
    FRQ["FreightRequest<br/>id · companyId · createdBySub<br/>targetDriverSub · status<br/>origem/destino · desiredDate<br/>packageDetails · offeredPrice<br/>acceptedOfferId · rideId<br/>deliveryId · declineReason"]
    FRO["FreightOffer<br/>id · requestId · driverSub<br/>vehicleId · price · message<br/>status"]
  end

  subgraph enums["Enumerações"]
    DS["DeliveryStatus<br/>PENDING · CONFIRMED<br/>IN_TRANSIT · DELIVERED · CANCELLED"]
    PSZ["PackageSize<br/>ENVELOPE · SMALL<br/>MEDIUM · LARGE"]
    BK["BoardKind / BoardStatus<br/>SEAT · PACKAGE<br/>OPEN · ACCEPTED · CANCELLED"]
    BS["BoardOfferStatus<br/>PENDING · ACCEPTED<br/>DECLINED · WITHDRAWN"]
    FS["FreightStatus<br/>OPEN · ACCEPTED<br/>DECLINED · CANCELLED"]
    OS["OfferStatus<br/>PENDING · ACCEPTED<br/>DECLINED · WITHDRAWN"]
  end

  subgraph servicos["Serviços e repositórios"]
    DSV["DeliveryService"]
    DPS["DeliveryPaymentService"]
    DRF["DeliveryRefunds"]
    DRB["DeliveryRideBookings"]
    DCD["DeliveryCodes"]
    BSV["BoardService"]
    FSV["FreightService"]
    R1["DeliveryRepository"]
    R2["BoardRequestRepository"]
    R3["BoardOfferRepository"]
    R4["FreightRequestRepository"]
    R5["FreightOfferRepository"]
  end

  DEL --> PD
  BRQ -->|"1:N"| BRO
  FRQ -->|"1:N"| FRO
  BRQ -->|"0..1"| DEL
  FRQ -->|"0..1"| DEL
  DEL --> DS
  DEL --> PSZ
  BRQ --> BK
  BRO --> BS
  FRQ --> FS
  FRO --> OS
  DSV --> DEL
  DSV --> PD
  DPS --> DEL
  DRF --> DEL
  DRB --> DEL
  DCD --> DEL
  BSV --> BRQ
  BSV --> BRO
  FSV --> FRQ
  FSV --> FRO
  DSV --> R1
  BSV --> R2
  BSV --> R3
  FSV --> R4
  FSV --> R5

  class DEL,BRQ,FRQ aggregate
  class PD,BRO,FRO value
  class DS,PSZ,BK,BS,FS,OS enum
  class DSV,DPS,DRF,DRB,DCD,BSV,FSV service
  class R1,R2,R3,R4,R5 repo
""" + SUB

# ---------------------------------------------------------------------------
# Domínio: usuário, empresa e CNH
# ---------------------------------------------------------------------------
FILES["C4-Nivel-4-Codigo-Dominio-Usuario-Empresa-CNH"] = STYLE.replace("__DIR__", "TB") + """
  subgraph usuario["Usuário"]
    UBP["UserBusinessProfile<br/>sub · phone · photoUrl<br/>updateAt"]
    VEH["Vehicle<br/>id · ownerSub · plate<br/>type · model · color · year<br/>passengerSeats<br/>cargoVolumeLiters · active"]
  end

  subgraph empresa["Empresa"]
    COMP["Company<br/>id · cnpj · legalName<br/>tradeName · kind<br/>registrationStatus<br/>mainActivity · city/state<br/>verifiedAt"]
    MEM["CompanyMember<br/>id · companyId · userSub<br/>email · displayName<br/>role · status<br/>invitedBy · invitedAt · joinedAt"]
  end

  subgraph cnh["Verificação de CNH"]
    APP["DriverApplication<br/>id · sub · status<br/>accountName · imageKey<br/>cnhName · cpf · registro<br/>categoria · validade · reason<br/>ocrCode · validationCode<br/>createdAt · decidedAt"]
  end

  subgraph enums["Enumerações"]
    CK["CompanyKind<br/>MEI · EMPRESA"]
    MR["MemberRole<br/>OWNER · MEMBER"]
    MS["MemberStatus<br/>INVITED · ACTIVE<br/>REMOVED · DECLINED"]
    DAS["DriverApplicationStatus<br/>PROCESSING · APPROVED<br/>REJECTED · ERROR"]
    ROLES["Roles Keycloak<br/>PF · PJ · PASSENGER<br/>DRIVER · admin · chat-admin"]
  end

  subgraph servicos["Serviços e repositórios"]
    UCS["UserCapabilitiesService"]
    UBS["UserBusinessProfileService"]
    VS["VehicleService"]
    DVS["DriverVerificationService"]
    DAP["DriverApplicationProcessor"]
    CNH["CnhDecision"]
    CS["CompanyService"]
    CM["CompanyMembership"]
    KAS["KeycloakAdminService"]
    R1["VehicleRepository"]
    R2["UserBusinessProfileRepository"]
    R3["DriverApplicationRepository"]
    R4["CompanyRepository"]
    R5["CompanyMemberRepository"]
  end

  MERGE["Keycloak<br/>sub · email · name · roles"]
  COMP -->|"1:N"| MEM
  MEM -->|"userSub"| MERGE
  UBP -->|"sub"| MERGE
  APP -->|"sub"| MERGE
  VEH -->|"ownerSub"| MERGE
  COMP --> CK
  MEM --> MR
  MEM --> MS
  APP --> DAS
  UCS --> KAS
  UBS --> R2
  VS --> R1
  DVS --> CNH
  DVS --> R3
  DAP --> DVS
  CS --> R4
  CS --> R5
  CM --> R5
  KAS --> MERGE
  R1 --> VEH
  R2 --> UBP
  R3 --> APP
  R4 --> COMP
  R5 --> MEM

  class COMP,APP aggregate
  class UBP,VEH,MEM value
  class CK,MR,MS,DAS,ROLES enum
  class UCS,UBS,VS,DVS,DAP,CNH,CS,CM,KAS service
  class R1,R2,R3,R4,R5 repo
  class MERGE external
""" + SUB

# ---------------------------------------------------------------------------
# Domínio: chat
# ---------------------------------------------------------------------------
FILES["C4-Nivel-4-Codigo-Dominio-Chat"] = STYLE.replace("__DIR__", "TB") + """
  subgraph chat["MongoDB · banco raiji"]
    CONV["Conversation<br/>_id · type direct|group<br/>directKey · rideId<br/>expiresAt<br/>context kind/refId/label<br/>origin/destination/subId<br/>timestamps"]
    MEM["ConversationMember<br/>_id · conversationId<br/>userId · name · role<br/>joinedAt · lastReadAt"]
    GRP["Group<br/>_id · conversationId<br/>name · createdBy<br/>timestamps"]
    MSG["Message<br/>_id · conversationId<br/>senderId · text<br/>attachments[]<br/>createdAt/updatedAt"]
    ATT["MessageAttachment<br/>type image|document|audio<br/>name · mimeType · sizeBytes<br/>durationSeconds · key<br/>expiresAt"]
    PEND["PendingAttachment<br/>_id · conversationId<br/>uploaderId · type · key<br/>TTL em expiresAt"]
    USER["User<br/>_id · keycloakId<br/>name · timestamps"]
  end

  subgraph modulos["Módulos e serviços"]
    CONVS["conversation.service<br/>findOrCreateDirect · createGroup<br/>deleteConversation · describe"]
    MSGS["message.service<br/>createUpload · sendMessage<br/>listMessages · deleteConversationMedia"]
    USERS["user.service<br/>ensureUser · rememberName<br/>deleteUserCascade"]
    RIDES["ride-events<br/>ride.created · participant_joined<br/>participant_left · ride.finished<br/>ride.cancelled · ride.synced"]
    EV["message-events<br/>messageCreatedEvent"]
  end

  subgraph enums["Enumerações e regras"]
    T["Conversation.type<br/>direct · group"]
    R["Member.role<br/>driver · passenger · company"]
    A["Attachment.type<br/>image · document · audio"]
    L["Limites<br/>10 MB · 5 anexos<br/>120 s de áudio · texto 4.000"]
    X["TTL<br/>mídia 24 h<br/>grupo da carona +3 dias"]
  end

  CONV -->|"1:N"| MEM
  CONV -->|"1:1"| GRP
  CONV -->|"1:N"| MSG
  MSG -->|"0:N"| ATT
  CONV -->|"1:N"| PEND
  MEM -->|"userId"| USER
  CONVS --> CONV
  CONVS --> MEM
  CONVS --> GRP
  MSGS --> MSG
  MSGS --> ATT
  MSGS --> PEND
  USERS --> USER
  RIDES --> CONV
  RIDES --> MEM
  RIDES --> GRP
  EV --> MSG
  CONV --> T
  MEM --> R
  ATT --> A
  MSGS --> L
  CONV --> X

  class CONV,MSG aggregate
  class MEM,GRP,ATT,PEND,USER value
  class CONVS,MSGS,USERS,RIDES,EV service
  class T,R,A,L,X enum
""" + SUB

# ---------------------------------------------------------------------------
# Domínio: pagamento, repasse e cupom
# ---------------------------------------------------------------------------
FILES["C4-Nivel-4-Codigo-Dominio-Pagamento-Repasse"] = STYLE.replace("__DIR__", "TB") + """
  subgraph pagavel["Contrato pagável"]
    PAY["Payable (interface)<br/>paymentIntentId · paymentStatus<br/>paidAmountCents · paidAt<br/>couponId · discountCents"]
    RP["RidePassenger<br/>implementa Payable"]
    DEL["Delivery<br/>implementa Payable"]
  end

  subgraph cupom["Cupons e recompensas"]
    COUP["Coupon<br/>id · userSub · code<br/>title · description<br/>discountCents · source<br/>expiresAt · usedAt"]
    PROG["RewardProgress<br/>userSub · points<br/>completed · updatedAt"]
    CRED["RewardAdCredit<br/>transactionId · userSub<br/>adKind · points"]
  end

  subgraph repasse["Repasse"]
    PAYOUT["DriverPayout<br/>id · driverSub<br/>amountCents · itemCount<br/>pixKey · note · paidBy · paidAt"]
    PIX["DriverPixKey<br/>driverSub · pixKey"]
    ITEM["PayoutItem<br/>ride passenger ou delivery<br/>paidCents · feeCents<br/>driverCents"]
    AUD["AuditLog<br/>entityType · entityId<br/>action · actorSub · details"]
  end

  subgraph enums["Estados e regras"]
    PS["PaymentStatus<br/>NOT_REQUIRED · UNPAID<br/>PROCESSING · PAID · REFUNDED"]
    CL["Coupon.source<br/>WELCOME · ADS · ADMIN"]
    PM["PayoutMath<br/>fee = paid × percentual<br/>driver = paid - fee"]
  end

  subgraph servicos["Serviços"]
    PAYS["PaymentService"]
    RIDEP["RidePaymentService"]
    DELP["DeliveryPaymentService"]
    STR["StripeService<br/>StripePaymentGatewayImpl<br/>StripeRefundGatewayImpl"]
    REF["RideRefundService<br/>+ DeliveryRefunds"]
    CS["CouponService"]
    RWS["RewardsService<br/>+ AdMobVerifier"]
    DPS["DriverPayoutService"]
    AUDIT["AuditLogService"]
  end

  RP --> PAY
  DEL --> PAY
  PAY --> PS
  COUP --> CL
  RIDEP --> PAYS
  DELP --> PAYS
  PAYS --> STR
  PAYS --> CS
  RIDEP --> REF
  DELP --> REF
  REF --> STR
  REF --> AUDIT
  CS --> COUP
  RWS --> COUP
  RWS --> PROG
  RWS --> CRED
  DPS --> PAYOUT
  DPS --> PIX
  DPS --> ITEM
  DPS --> PM
  DPS --> AUDIT
  PAYOUT --> ITEM
  ITEM --> RP
  ITEM --> DEL
  RP --> COUP
  DEL --> COUP

  class PAY,RP,DEL aggregate
  class COUP,PROG,CRED,PAYOUT,PIX,ITEM,AUD value
  class PS,CL,PM enum
  class PAYS,RIDEP,DELP,STR,REF,CS,RWS,DPS,AUDIT service
""" + SUB

# ---------------------------------------------------------------------------
# ER: caronas e dinheiro
# ---------------------------------------------------------------------------
FILES["C4-Nivel-4-Codigo-Banco-Relacoes-Caronas-Dinheiro"] = """erDiagram
  VEHICLES ||--o{ RIDES : "vehicle_id lógico"
  RIDES ||--o{ RIDE_PASSENGERS : "ride_id"
  RIDE_PASSENGERS ||--o{ BAGGAGE : "ride_passenger_id"
  DRIVER_PAYOUTS ||--o{ RIDE_PASSENGERS : "payout_id"
  COUPONS ||--o{ RIDE_PASSENGERS : "coupon_id"
  RIDES ||--o{ NOTIFICATIONS : "ride_id lógico"
  RIDES ||--o{ RIDE_INTENTS : "match lógico"

  VEHICLES {
    uuid id PK
    varchar owner_sub
    varchar plate UK
    varchar type
    varchar model
    int passenger_seats
    int cargo_volume_liters
    boolean active
  }
  RIDES {
    uuid id PK
    varchar ride_type
    varchar driver_sub
    uuid vehicle_id
    varchar origin_city
    varchar destination_city
    timestamp departure_date
    numeric price_per_passenger
    int total_seats
    int available_seats
    varchar status
    numeric platform_fee_percent
    geography route
    timestamptz started_at
    timestamptz completed_at
  }
  RIDE_PASSENGERS {
    uuid id PK
    uuid ride_id FK
    varchar passenger_sub
    varchar status
    numeric price
    varchar payment_status
    varchar payment_intent_id
    uuid coupon_id FK
    bigint discount_cents
    uuid payout_id FK
    timestamptz cancelled_at
  }
  BAGGAGE {
    uuid id PK
    uuid ride_passenger_id FK
    varchar type
    int quantity
    numeric weight_kg
    int length_cm
    int width_cm
    int height_cm
    boolean pending_approval
  }
  RIDE_INTENTS {
    uuid id PK
    varchar user_sub
    varchar type
    varchar mode
    varchar status
    geography origin_location
    geography destination_location
    timestamptz expires_at
  }
  NOTIFICATIONS {
    uuid id PK
    varchar recipient_sub
    uuid ride_id
    varchar audience
    varchar kind
    uuid reference_id
    varchar message
    timestamptz read_at
  }
  AUDIT_LOG {
    uuid id PK
    varchar entity_type
    uuid entity_id
    varchar action
    varchar actor_sub
    text details
    timestamptz created_at
  }
  DRIVER_PAYOUTS {
    uuid id PK
    varchar driver_sub
    bigint amount_cents
    int item_count
    varchar pix_key
    varchar paid_by
    timestamptz paid_at
  }
  DRIVER_PIX_KEYS {
    varchar driver_sub PK
    varchar pix_key
    timestamptz updated_at
  }
  COUPONS {
    uuid id PK
    varchar user_sub
    varchar code UK
    bigint discount_cents
    varchar source
    timestamptz expires_at
    timestamptz used_at
  }
  REWARD_PROGRESS {
    varchar user_sub PK
    int points
    boolean completed
    timestamptz updated_at
  }
  REWARD_AD_CREDITS {
    varchar transaction_id PK
    varchar user_sub
    varchar ad_kind
    int points
  }
  PUSH_DEVICES {
    varchar token PK
    varchar user_sub
    varchar platform
    timestamptz updated_at
  }
"""

# ---------------------------------------------------------------------------
# ER: entregas e usuários
# ---------------------------------------------------------------------------
FILES["C4-Nivel-4-Codigo-Banco-Relacoes-Entregas-Usuarios"] = """erDiagram
  COMPANIES ||--o{ COMPANY_MEMBERS : "company_id"
  COMPANIES ||--o{ DELIVERIES : "company_id"
  COMPANIES ||--o{ FREIGHT_REQUESTS : "company_id"
  COMPANIES ||--o{ BOARD_REQUESTS : "company_id"
  RIDES ||--o{ DELIVERIES : "ride_id"
  RIDES ||--o{ RIDE_PASSENGERS : "ride_id"
  FREIGHT_REQUESTS ||--o{ FREIGHT_OFFERS : "request_id"
  FREIGHT_REQUESTS ||--o| RIDES : "ride_id"
  FREIGHT_REQUESTS ||--o| DELIVERIES : "delivery_id"
  BOARD_REQUESTS ||--o{ BOARD_OFFERS : "request_id"
  BOARD_REQUESTS ||--o| RIDES : "ride_id"
  BOARD_REQUESTS ||--o| RIDE_PASSENGERS : "booking_id"
  BOARD_REQUESTS ||--o| DELIVERIES : "delivery_id"

  COMPANIES {
    uuid id PK
    varchar cnpj UK
    varchar legal_name
    varchar trade_name
    varchar kind
    varchar registration_status
    varchar city
    varchar state
    timestamptz verified_at
  }
  COMPANY_MEMBERS {
    uuid id PK
    uuid company_id FK
    varchar user_sub
    varchar email
    varchar display_name
    varchar role
    varchar status
    timestamptz joined_at
  }
  USER_BUSINESS_PROFILES {
    varchar sub PK
    varchar phone
    varchar photo_url
    timestamptz update_at
  }
  DRIVER_APPLICATIONS {
    uuid id PK
    varchar sub
    varchar status
    varchar account_name
    varchar image_key
    varchar cpf
    varchar registro
    varchar categoria
    date validade
    int ocr_code
    int validation_code
  }
  DELIVERIES {
    uuid id PK
    uuid ride_id FK
    varchar sender_sub
    uuid company_id FK
    varchar status
    varchar package_size
    numeric weight_kg
    varchar pickup_code
    varchar delivery_keyword
    varchar payment_status
    uuid coupon_id FK
    uuid payout_id FK
  }
  FREIGHT_REQUESTS {
    uuid id PK
    uuid company_id FK
    varchar created_by_sub
    varchar target_driver_sub
    varchar status
    varchar origin_city
    varchar destination_city
    timestamp desired_date
    numeric offered_price
    uuid ride_id FK
    uuid delivery_id FK
  }
  FREIGHT_OFFERS {
    uuid id PK
    uuid request_id FK
    varchar driver_sub
    uuid vehicle_id
    numeric price
    varchar status
  }
  BOARD_REQUESTS {
    uuid id PK
    varchar kind
    varchar requester_sub
    uuid company_id FK
    varchar status
    varchar origin_city
    varchar destination_city
    timestamp desired_at
    uuid ride_id FK
    uuid booking_id FK
    uuid delivery_id FK
  }
  BOARD_OFFERS {
    uuid id PK
    uuid request_id FK
    varchar driver_sub
    numeric price
    uuid ride_id FK
    uuid vehicle_id
    varchar status
  }
  RIDES {
    uuid id PK
    varchar driver_sub
    varchar status
    int available_seats
  }
  RIDE_PASSENGERS {
    uuid id PK
    uuid ride_id FK
    varchar passenger_sub
    varchar status
  }
"""

# ---------------------------------------------------------------------------
# Estados: carona, reserva, pagamento
# ---------------------------------------------------------------------------
FILES["C4-Nivel-4-Codigo-Estados-Carona-Pagamento"] = STYLE.replace("__DIR__", "LR") + """
  subgraph carona["RideStatus"]
    R0(["PLANNED"])
    R1(["IN_PROGRESS"])
    R2(["COMPLETED"])
    R3(["CANCELLED"])
    R0 -->|"iniciar até 1 h antes"| R1
    R0 -->|"scheduler no horário"| R1
    R1 -->|"finalizar"| R2
    R0 -->|"cancelar"| R3
  end

  subgraph reserva["RidePassengerStatus"]
    B0(["PENDING"])
    B1(["CONFIRMED"])
    B2(["COMPLETED"])
    B3(["CANCELLED"])
    B0 -->|"aceite do motorista"| B1
    B0 -->|"recusa / encerrar reservas"| B3
    B1 -->|"fim da viagem"| B2
    B1 -->|"cancelamento + estorno"| B3
  end

  subgraph pagamento["PaymentStatus"]
    P0(["UNPAID"])
    P1(["PROCESSING"])
    P2(["PAID"])
    P3(["REFUNDED"])
    PN(["NOT_REQUIRED"])
    P0 -->|"Pix gerado"| P1
    P0 -->|"cartão confirmado"| P2
    P1 -->|"Pix pago"| P2
    P2 -->|"cancelou depois de pagar"| P3
  end

  subgraph guardas["Guardas de negócio"]
    G1["lock pessimista na carona<br/>1 vaga por vez"]
    G2["preço e pagamento no servidor<br/>app nunca informa valor"]
    G3["cupom só consome no PAID<br/>volta no REFUNDED"]
    G4["carona gratuita não chama Stripe"]
  end

  R0 -.->|"aceite exige PLANNED"| B1
  B1 -.->|"pagamento só em CONFIRMED"| P0
  B2 -.->|"gera saldo de repasse"| P2
  B3 -.->|"dispara estorno"| P3
  G1 -.-> B1
  G2 -.-> P0
  G3 -.-> P2
  G4 -.-> P0

  class R0,R1,B0,B1,P0,P1 state
  class R2,B2,P2 final
  class R3,B3,P3 bad
  class PN note
  class G1,G2,G3,G4 note
""" + SUB

# ---------------------------------------------------------------------------
# Estados: encomenda, mural, frete
# ---------------------------------------------------------------------------
FILES["C4-Nivel-4-Codigo-Estados-Encomenda-Mural-Frete"] = STYLE.replace("__DIR__", "LR") + """
  subgraph encomenda["DeliveryStatus"]
    D0(["PENDING"])
    D1(["CONFIRMED"])
    D2(["IN_TRANSIT"])
    D3(["DELIVERED"])
    D4(["CANCELLED"])
    D0 -->|"motorista aceita"| D1
    D0 -->|"recusa / cancelamento"| D4
    D1 -->|"coleta com código de 4 dígitos"| D2
    D1 -->|"cancelamento + estorno"| D4
    D2 -->|"entrega com palavra-chave"| D3
  end

  subgraph mural["BoardStatus"]
    M0(["OPEN"])
    M1(["ACCEPTED"])
    M2(["CANCELLED"])
    M3(["EXPIRED"])
    M0 -->|"dono escolhe oferta"| M1
    M0 -->|"dono retira"| M2
    M0 -->|"desiredAt vencido"| M3
  end

  subgraph frete["FreightStatus"]
    F0(["OPEN"])
    F1(["ACCEPTED"])
    F2(["DECLINED"])
    F3(["CANCELLED"])
    F0 -->|"empresa escolhe oferta"| F1
    F0 -->|"motorista aceita frete direto"| F1
    F0 -->|"motorista recusa frete direto"| F2
    F0 -->|"empresa cancela"| F3
  end

  subgraph ofertas["OfferStatus / BoardOfferStatus"]
    O0(["PENDING"])
    O1(["ACCEPTED"])
    O2(["DECLINED"])
    O3(["WITHDRAWN"])
    O0 -->|"escolhida"| O1
    O0 -->|"outra venceu"| O2
    O0 -->|"motorista retira"| O3
  end

  subgraph guardas["Guardas de negócio"]
    G1["aceite confere peso, volume e vaga"]
    G2["coleta errada grava tentativa<br/>máximo 5"]
    G3["mural só para desiredAt > 1 h"]
    G4["frete fechado cria viagem exclusiva<br/>e encomenda já confirmada"]
  end

  D1 -.->|"paga após CONFIRMED"| PAY["PaymentStatus"]
  M1 -.->|"vira reserva ou encomenda"| D1
  F1 -.->|"vira viagem + encomenda"| D1
  G1 -.-> D1
  G2 -.-> D2
  G3 -.-> M0
  G4 -.-> F1

  class D0,D1,D2,M0,F0,O0 state
  class D3,M1,F1,O1 final
  class D4,M2,F2,F3,O2,O3 bad
  class M3 note
  class PAY note
  class G1,G2,G3,G4 note
""" + SUB

# ---------------------------------------------------------------------------
# Estados: usuário, CNH, empresa, intenção
# ---------------------------------------------------------------------------
FILES["C4-Nivel-4-Codigo-Estados-Usuario-CNH-Empresa"] = STYLE.replace("__DIR__", "LR") + """
  subgraph cnh["DriverApplicationStatus"]
    C0(["PROCESSING"])
    C1(["APPROVED"])
    C2(["REJECTED"])
    C3(["ERROR"])
    C0 -->|"OCR + regras OK"| C1
    C0 -->|"dados não conferem"| C2
    C0 -->|"falha técnica"| C3
    C2 -->|"reenviar"| C0
    C3 -->|"reenviar"| C0
  end

  subgraph membro["MemberStatus"]
    M0(["INVITED"])
    M1(["ACTIVE"])
    M2(["DECLINED"])
    M3(["REMOVED"])
    M0 -->|"aceita convite"| M1
    M0 -->|"recusa"| M2
    M1 -->|"dono remove / sai"| M3
  end

  subgraph conta["Capacidades da conta"]
    P["PASSENGER<br/>role padrão"]
    D["DRIVER<br/>exige CNH aprovada"]
    PF["PF"]
    PJ["PJ"]
    P -->|"CNH aprovada adiciona"| D
    PF <-->|"tipo exclusivo"| PJ
  end

  subgraph intencao["RideIntentStatus"]
    I0(["ACTIVE"])
    I1(["MATCHED"])
    I2(["CANCELLED"])
    I3(["EXPIRED"])
    I0 -->|"encontrou carona"| I1
    I0 -->|"usuário cancela"| I2
    I0 -->|"30/60 min sem match"| I3
  end

  subgraph guardas["Guardas de negócio"]
    G1["DRIVER nunca remove PASSENGER"]
    G2["foto da CNH apagada na decisão"]
    G3["OWNER não sai da empresa"]
    G4["só e-mail verificado aceita convite"]
  end

  C1 -.->|"grantVerifiedDriver"| D
  G1 -.-> D
  G2 -.-> C1
  G3 -.-> M1
  G4 -.-> M0

  class C0,M0,I0 state
  class C1,M1,D final
  class C2,C3,M2,M3,I2,I3 bad
  class P,PF,PJ note
  class G1,G2,G3,G4 note
""" + SUB

for name, body in FILES.items():
    body = transform_c4(filter_subgraph_styles(body, SUB if "SUB" in globals() else SUBSTYLE))
    (OUT / f"{name}.mmd").write_text(body.strip() + "\n", encoding="utf-8")
    print(f"ok {name}.mmd")
