#!/usr/bin/env python3
"""Gera as fontes Mermaid dos componentes (nível 3) do modelo C4 do Raiji."""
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
  classDef person fill:#08427B,color:#FFFFFF,stroke:#052E56,stroke-width:2px;
  classDef container fill:#438DD5,color:#FFFFFF,stroke:#2E6295,stroke-width:2px;
  classDef component fill:#85BBF0,color:#000000,stroke:#5D82A8,stroke-width:1px;
  classDef store fill:#F5DA81,color:#000000,stroke:#B8A04F,stroke-width:1px;
  classDef aggregate fill:#438DD5,color:#FFFFFF,stroke:#2E6295,stroke-width:2px;
  classDef entity fill:#85BBF0,color:#000000,stroke:#5D82A8,stroke-width:1px;
  classDef value fill:#F5DA81,color:#000000,stroke:#B8A04F,stroke-width:1px;
  classDef enum fill:#D6E6F5,color:#000000,stroke:#7FA6C9,stroke-width:1px;
  classDef repo fill:#F2C6A0,color:#000000,stroke:#B87B45,stroke-width:1px;
  classDef queue fill:#E8A87C,color:#000000,stroke:#B86B3F,stroke-width:1px;
  classDef external fill:#8C8C8C,color:#FFFFFF,stroke:#5E5E5E,stroke-width:1px;
  classDef note fill:#FFF2CC,color:#000000,stroke:#D6B656,stroke-width:1px;
"""

SUB = """
  style paginas fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style features fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style servicos fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style bff fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style nativo fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style rotas fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style plugins fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style modulos fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style controllers fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style services fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style domain fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style eventos fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style integracoes fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style mensageria fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style dados fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style identidade fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style cliente fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style chat fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style infra fill:#FFFFFF,stroke:#B0B0B0,color:#333333
"""

FILES = {}

# ---------------------------------------------------------------------------
# Front / BFF
# ---------------------------------------------------------------------------
FILES["C4-Nivel-3-Componentes-Front-PWA-BFF"] = STYLE.replace("__DIR__", "TB") + """
  subgraph paginas["App Router · 45 páginas"]
    P_AUTH["Auth<br/>login · callback"]
    P_MAIN["Main<br/>homepage · corridas · encomendas · mais"]
    P_FLOW["Flow<br/>buscar · viagem · encomenda · mural<br/>empresa · mensagens · perfil<br/>recompensas · notificações · configurações<br/>motorista · admin/repasses"]
    P_DRIVER["Driver<br/>início · pedidos · rotas · fretes · perfil"]
    P_LEGAL["Legal<br/>termos · privacidade"]
  end

  subgraph features["Features de domínio"]
    F_AUTH["auth"]
    F_HOME["home · search"]
    F_RIDE["ride · baggage · map"]
    F_DELIVERY["delivery · board · company"]
    F_DRIVER["driver · history"]
    F_CHAT["messages · notifications"]
    F_MONEY["payment · payouts · rewards"]
    F_PROFILE["profile · settings · more"]
    F_PUSH["push · ads"]
  end

  subgraph servicos["Camada de serviços"]
    S_API["api.ts<br/>ApiError · apiUrl"]
    S_BACKEND["backend/client.ts<br/>backend&lt;T&gt; e /api/raiji"]
    S_DOMAIN["rides · rideSearch · deliveries<br/>board · companies · drivers<br/>payouts · payments · rewards<br/>profile · history · notifications"]
    S_CHAT["chat.ts<br/>/api/chat"]
    S_AUTH["auth.ts<br/>OIDC Authorization Code + PKCE"]
    S_MAP["mapbox.ts<br/>geocoding · directions"]
    S_UPLOAD["uploads.ts<br/>presigned POST no S3"]
  end

  subgraph bff["BFF e servidor Next.js"]
    B_RAIJI["/api/raiji/[...path]<br/>repassa para /api"]
    B_CHAT["/api/chat/[...path]<br/>repassa para /chat"]
    B_AUTH["/api/auth/token<br/>/api/auth/logout"]
    B_PREFS["/api/notifications/preferences<br/>em memória"]
    B_GW["server/gateway.ts<br/>forwardToGateway"]
    B_PROXY["proxy.ts<br/>CORS de /api"]
    B_NOTIF["server/notifications.ts<br/>simulação em memória"]
  end

  subgraph nativo["Capacitor 8 · Android"]
    N_BROWSER["Browser<br/>login em Custom Tab"]
    N_APP["App<br/>deep link com.raiji.app://"]
    N_PUSH["PushNotifications<br/>token FCM"]
    N_ADMOB["AdMob<br/>rewarded ads"]
  end

  P_AUTH --> F_AUTH
  P_MAIN --> F_HOME
  P_FLOW --> F_RIDE
  P_FLOW --> F_DELIVERY
  P_FLOW --> F_CHAT
  P_FLOW --> F_MONEY
  P_FLOW --> F_PROFILE
  P_DRIVER --> F_DRIVER
  P_LEGAL --> F_PROFILE

  F_AUTH --> S_AUTH
  F_HOME --> S_DOMAIN
  F_RIDE --> S_DOMAIN
  F_DELIVERY --> S_DOMAIN
  F_DRIVER --> S_DOMAIN
  F_CHAT --> S_CHAT
  F_MONEY --> S_DOMAIN
  F_PROFILE --> S_DOMAIN
  F_PUSH --> S_BACKEND

  S_DOMAIN --> S_BACKEND
  S_DOMAIN --> S_API
  S_CHAT --> S_API
  S_AUTH --> S_API
  S_MAP --> S_API
  S_UPLOAD --> S_CHAT

  S_BACKEND --> B_RAIJI
  S_CHAT --> B_CHAT
  S_AUTH --> B_AUTH
  F_PROFILE --> B_PREFS
  B_RAIJI --> B_GW
  B_CHAT --> B_GW
  B_AUTH --> B_GW
  B_GW -->|"HTTP + JWT"| KONG["Kong :8000"]
  B_PROXY -.->|"protege"| B_RAIJI
  B_PROXY -.->|"protege"| B_CHAT
  B_PREFS --> B_NOTIF

  N_BROWSER --> S_AUTH
  N_APP --> S_AUTH
  N_PUSH --> S_BACKEND
  N_ADMOB --> S_DOMAIN
  S_MAP -->|"HTTPS"| MAPBOX["Mapbox API"]
  S_UPLOAD -->|"upload direto"| S3["S3 / RustFS"]

  class P_AUTH,P_MAIN,P_FLOW,P_DRIVER,P_LEGAL component
  class F_AUTH,F_HOME,F_RIDE,F_DELIVERY,F_DRIVER,F_CHAT,F_MONEY,F_PROFILE,F_PUSH component
  class S_API,S_BACKEND,S_DOMAIN,S_CHAT,S_AUTH,S_MAP,S_UPLOAD component
  class B_RAIJI,B_CHAT,B_AUTH,B_PREFS,B_GW,B_PROXY,B_NOTIF component
  class N_BROWSER,N_APP,N_PUSH,N_ADMOB component
  class KONG container
  class MAPBOX,S3 external
""" + SUB

# ---------------------------------------------------------------------------
# Kong
# ---------------------------------------------------------------------------
FILES["C4-Nivel-3-Componentes-Kong-Gateway"] = STYLE.replace("__DIR__", "LR") + """
  subgraph cliente["Cliente"]
    WEB["Navegador / PWA"]
    AND["App Android"]
  end

  KONG["Kong 3.7<br/>declarativo · DB-less<br/>proxy :8000 · admin :8001 local"]

  subgraph rotas["Rotas declarativas"]
    R_PUB["raiji-app-public<br/>/api/public<br/>/actuator/health"]
    R_API["raiji-app-api<br/>/api"]
    R_CHAT["raiji-chat-api<br/>/chat<br/>strip_path"]
    R_MEDIA["raiji-media-bucket<br/>/raiji-media<br/>preserve_host"]
    R_KC["raiji-keycloak<br/>/realms · /resources · /js"]
  end

  subgraph plugins["Plugins"]
    P_JWT["jwt<br/>key_claim_name = iss<br/>RS256 · exp"]
    P_CORS["cors<br/>chat: localhost:3000 e localhost"]
    P_HOST["preserve_host<br/>assinatura SigV4"]
  end

  subgraph upstream["Upstreams"]
    MON["Monolito :8080"]
    CHAT["Chat :3000"]
    RUSTFS["RustFS :9000"]
    KC["Keycloak :8080"]
  end

  WEB --> KONG
  AND --> KONG
  KONG --> R_PUB --> MON
  KONG --> R_API --> P_JWT
  P_JWT --> MON
  KONG --> R_CHAT --> P_JWT
  P_JWT --> P_CORS
  P_CORS --> CHAT
  KONG --> R_MEDIA --> P_HOST
  P_HOST --> RUSTFS
  KONG --> R_KC --> KC

  class WEB,AND container
  class KONG container
  class R_PUB,R_API,R_CHAT,R_MEDIA,R_KC component
  class P_JWT,P_CORS,P_HOST note
  class MON,CHAT,RUSTFS,KC container
""" + SUB

# ---------------------------------------------------------------------------
# Monólito: módulos
# ---------------------------------------------------------------------------
FILES["C4-Nivel-3-Componentes-Monolito-Modulos"] = STYLE.replace("__DIR__", "TB") + """
  subgraph modulos["Módulos Maven"]
    APP["raiji-app<br/>bootstrap Spring Boot<br/>MeController · ApiErrorHandler"]
    SEC["raiji-security<br/>SecurityConfig<br/>KeycloakAuthoritiesConverter<br/>JWT resource server · CORS"]
    USERS["raiji-users<br/>perfil · veículos · CNH<br/>empresas · Keycloak Admin<br/>Resend · BrasilAPI · S3"]
    RIDES["raiji-rides<br/>caronas · reservas · bagagem<br/>intenções · pagamentos · estornos<br/>repasses · notificações · push<br/>recompensas · chat sync"]
    DELIV["raiji-deliveries<br/>encomendas · mural · frete"]
    COMMON["raiji-common<br/>AuditableEntity · enums<br/>CargoDetails · Roles<br/>NotificationRequested"]
  end

  subgraph portas["Portas entre módulos"]
    P1["DriverActivityChecker<br/>users pergunta a rides"]
    P2["RidePackageBookings<br/>rides pergunta a deliveries"]
    P3["CompanyMembership<br/>deliveries consulta users"]
    P4["Payable<br/>rides e deliveries pagam igual"]
  end

  subgraph externos["Adapters externos"]
    E1["Keycloak Admin API"]
    E2["Stripe SDK"]
    E3["Firebase Admin / FCM"]
    E4["Infosimples"]
    E5["BrasilAPI"]
    E6["Resend"]
    E7["S3 / RustFS"]
    E8["RabbitMQ"]
  end

  APP --> SEC
  APP --> USERS
  APP --> RIDES
  APP --> DELIV
  SEC --> COMMON
  USERS --> SEC
  USERS --> COMMON
  RIDES --> SEC
  RIDES --> USERS
  RIDES --> COMMON
  DELIV --> SEC
  DELIV --> USERS
  DELIV --> RIDES
  DELIV --> COMMON

  USERS -.-> P1
  P1 -.-> RIDES
  RIDES -.-> P2
  P2 -.-> DELIV
  DELIV -.-> P3
  P3 -.-> USERS
  RIDES -.-> P4
  DELIV -.-> P4

  USERS --> E1
  USERS --> E4
  USERS --> E5
  USERS --> E6
  USERS --> E7
  RIDES --> E2
  RIDES --> E3
  RIDES --> E7
  RIDES --> E8
  DELIV --> E2
  DELIV --> E8

  class APP,SEC,USERS,RIDES,DELIV,COMMON component
  class P1,P2,P3,P4 note
  class E1,E2,E3,E4,E5,E6,E7,E8 external
""" + SUB

# ---------------------------------------------------------------------------
# Monólito: caronas
# ---------------------------------------------------------------------------
FILES["C4-Nivel-3-Componentes-Monolito-Caronas"] = STYLE.replace("__DIR__", "TB") + """
  subgraph controllers["Controllers REST"]
    RC["RideController<br/>/api/rides"]
    RRC["RideRequestController<br/>/api/rides/{id}/requests"]
    RPC["RidePassengerController<br/>aceite · bagagem · cancelamento"]
    RIC["RideIntentController<br/>/api/ride-intents"]
    DCC["DriverCodeController<br/>código de 8 dígitos"]
    MBC["MyBookingsController<br/>/api/rides/bookings/mine"]
  end

  subgraph services["Serviços de domínio"]
    RS["RideService<br/>publicação · busca por rota<br/>preço · regra intermunicipal"]
    RPS["RidePassengerService<br/>pedido · aceite · bagagem<br/>lock pessimista · capacidade"]
    RLS["RideLifecycleService<br/>encerrar · iniciar · finalizar<br/>cancelar"]
    CCS["CargoCapacityService<br/>peso e volume"]
    RIS["RideIntentService<br/>intenções ACTIVE por 30/60 min"]
    PRICE["SegmentPricing<br/>preço proporcional ao trecho"]
    SCHED["RideStatusScheduler<br/>PLANNED → IN_PROGRESS a cada 60 s"]
    ACT["RideDriverActivityChecker<br/>porta para raiji-users"]
    CODE["DriverCodes<br/>SHA-256 do sub"]
  end

  subgraph domain["Domínio e persistência"]
    RIDE["Ride"]
    PASS["RidePassenger"]
    BAG["Baggage"]
    INTENT["RideIntent"]
    AUDIT["AuditLog"]
    REPOS["RideRepository<br/>RidePassengerRepository<br/>RideIntentRepository<br/>AuditLogRepository"]
  end

  subgraph eventos["Eventos e integrações"]
    EV_REQ["RideRequestCreatedEvent"]
    EV_DEC["RideDecisionEvent"]
    EV_CANC["RideCancelledEvent"]
    EV_CHAT["RideChatChanged"]
    NOTIF["NotificationService"]
    SYNC["RideChatSync<br/>ride.synced"]
    RMQ["RabbitMQ raiji.rides"]
    DB[("PostgreSQL raiji_app")]
  end

  RC --> RS
  RC --> RLS
  RRC --> RPS
  RPC --> RPS
  RIC --> RIS
  DCC --> CODE
  MBC --> RPS

  RS --> RIDE
  RS --> PRICE
  RPS --> RIDE
  RPS --> PASS
  RPS --> BAG
  RPS --> CCS
  RPS --> REPOS
  RLS --> RPS
  RLS --> EV_CHAT
  RIS --> INTENT
  SCHED --> RLS
  ACT --> RIDE
  RPS --> EV_REQ
  RPS --> EV_DEC
  RPS --> EV_CANC
  EV_REQ --> NOTIF
  EV_DEC --> NOTIF
  EV_CANC --> NOTIF
  EV_DEC --> SYNC
  EV_CANC --> SYNC
  EV_CHAT --> SYNC
  SYNC --> RMQ
  REPOS --> DB
  NOTIF --> DB

  class RC,RRC,RPC,RIC,DCC,MBC component
  class RS,RPS,RLS,CCS,RIS,PRICE,SCHED,ACT,CODE component
  class RIDE,PASS aggregate
  class BAG,INTENT,AUDIT entity
  class REPOS repo
  class EV_REQ,EV_DEC,EV_CANC,EV_CHAT,NOTIF,SYNC component
  class RMQ queue
  class DB store
""" + SUB

# ---------------------------------------------------------------------------
# Monólito: usuários, empresas e CNH
# ---------------------------------------------------------------------------
FILES["C4-Nivel-3-Componentes-Monolito-Usuarios-Empresas-CNH"] = STYLE.replace("__DIR__", "TB") + """
  subgraph controllers["Controllers REST"]
    UPC["UserProfileController<br/>/api/users/me"]
    VC["VehicleController<br/>/api/vehicles"]
    DVC["DriverVerificationController<br/>/api/users/me/driver/cnh"]
    CC["CompanyController<br/>/api/companies"]
  end

  subgraph services["Serviços"]
    UCS["UserCapabilitiesService<br/>PASSENGER + DRIVER<br/>PF/PJ exclusivo"]
    UBS["UserBusinessProfileService<br/>telefone e foto"]
    VS["VehicleService<br/>placa · capacidade"]
    DVS["DriverVerificationService<br/>submissão e decisão"]
    DAP["DriverApplicationProcessor<br/>AFTER_COMMIT em thread"]
    CNH["CnhDecision<br/>OCR + SENATRAN"]
    INS["InfosimplesClient<br/>OCR e validar-cnh"]
    S3C["S3CnhImageStorage<br/>foto temporária"]
    KAS["KeycloakAdminService<br/>roles · attributes · contato"]
    MAIL["DriverApprovalMailer"]
    CS["CompanyService<br/>CNPJ · convites · membros"]
    CM["CompanyMembership<br/>porta para outros módulos"]
    CNPJ["BrasilApiCnpjLookup"]
    INV["CompanyInviteMailer"]
    RES["ResendEmailSender"]
  end

  subgraph domain["Domínio e persistência"]
    UBP["UserBusinessProfile"]
    VEH["Vehicle"]
    APP["DriverApplication"]
    COMP["Company"]
    MEM["CompanyMember"]
    REPOS["Repositories JPA"]
  end

  subgraph integracoes["Integrações"]
    KC["Keycloak Admin API"]
    INFO["Infosimples"]
    BR["BrasilAPI"]
    RS["Resend"]
    S3["S3 / RustFS"]
    EVT["DriverApplicationSubmittedEvent"]
  end

  UPC --> UCS
  UPC --> UBS
  VC --> VS
  DVC --> DVS
  CC --> CS
  CS --> CNPJ
  CS --> INV
  DVS --> CNH
  DVS --> INS
  DVS --> S3C
  DVS --> UCS
  DVS --> MAIL
  DVS --> EVT
  EVT --> DAP
  DAP --> DVS
  UCS --> KAS
  CNH --> INS
  VS --> VEH
  UBS --> UBP
  DVS --> APP
  CS --> COMP
  CS --> MEM
  VS --> REPOS
  UBP --> REPOS
  APP --> REPOS
  COMP --> REPOS
  MEM --> REPOS
  KAS --> KC
  INS --> INFO
  CNPJ --> BR
  MAIL --> RES
  INV --> RES
  S3C --> S3

  class UPC,VC,DVC,CC component
  class UCS,UBS,VS,DVS,DAP,CNH,INS,S3C,KAS,MAIL,CS,CM,CNPJ,INV,RES component
  class UBP,VEH,APP,COMP,MEM entity
  class REPOS repo
  class KC,INFO,BR,RS,S3 external
  class EVT note
""" + SUB

# ---------------------------------------------------------------------------
# Monólito: entregas, mural e frete
# ---------------------------------------------------------------------------
FILES["C4-Nivel-3-Componentes-Monolito-Entregas-Mural-Frete"] = STYLE.replace("__DIR__", "TB") + """
  subgraph controllers["Controllers REST"]
    DC["DeliveryController<br/>/api/deliveries e /api/rides/{id}/deliveries"]
    BC["BoardController<br/>/api/board"]
    FC["FreightController<br/>/api/freight-requests e /api/companies/{id}/freight-requests"]
  end

  subgraph services["Serviços"]
    DS["DeliveryService<br/>pedido · aceite · coleta · entrega"]
    DPS["DeliveryPaymentService<br/>Stripe após CONFIRMED"]
    DR["DeliveryRefunds<br/>estorno após pagamento"]
    DRB["DeliveryRideBookings<br/>porta RidePackageBookings"]
    DCODES["DeliveryCodes<br/>código de 4 dígitos + palavra-chave"]
    DNOT["DeliveryNotifier<br/>NotificationRequested"]
    PKG["Packages<br/>peso · medidas · carga"]
    BS["BoardService<br/>mural · ofertas · aceite"]
    FS["FreightService<br/>frete direto e público"]
  end

  subgraph domain["Domínio e persistência"]
    DEL["Delivery"]
    PD["PackageDetails"]
    BRQ["BoardRequest"]
    BRO["BoardOffer"]
    FRQ["FreightRequest"]
    FRO["FreightOffer"]
    REPOS["Repositories JPA"]
  end

  subgraph colaboradores["Colaboradores de outros módulos"]
    CCS["CargoCapacityService"]
    RS["RideService"]
    RPS["RidePassengerService"]
    CM["CompanyMembership"]
    KAS["KeycloakAdminService"]
    PAY["PaymentService"]
    NOTIF["NotificationRequested"]
  end

  DC --> DS
  DC --> DPS
  BC --> BS
  FC --> FS
  DS --> DEL
  DS --> PD
  DS --> PKG
  DS --> DCODES
  DS --> DNOT
  DS --> CCS
  DS --> CM
  DPS --> PAY
  DPS --> DEL
  DR --> DEL
  DRB --> DEL
  BS --> BRQ
  BS --> BRO
  BS --> RS
  BS --> RPS
  BS --> CCS
  BS --> CM
  FS --> FRQ
  FS --> FRO
  FS --> RS
  FS --> CM
  FS --> KAS
  FS --> DEL
  DS --> REPOS
  BS --> REPOS
  FS --> REPOS
  DNOT --> NOTIF
  DEL -->|"payment_status"| PAY

  class DC,BC,FC component
  class DS,DPS,DR,DRB,DCODES,DNOT,PKG,BS,FS component
  class DEL,BRQ,FRQ aggregate
  class PD,BRO,FRO value
  class REPOS repo
  class CCS,RS,RPS,CM,KAS,PAY,NOTIF component
""" + SUB

# ---------------------------------------------------------------------------
# Monólito: pagamentos e estornos
# ---------------------------------------------------------------------------
FILES["C4-Nivel-3-Componentes-Monolito-Pagamentos-Estornos"] = STYLE.replace("__DIR__", "TB") + """
  subgraph controllers["Controllers REST"]
    RPC["RidePaymentController<br/>/api/rides/{rideId}/requests/{requestId}/payment"]
    SWC["StripeWebhookController<br/>/api/public/stripe/webhook"]
    DPC["DeliveryController<br/>/api/deliveries/{id}/payment"]
  end

  subgraph services["Serviços de pagamento"]
    PS["PaymentService<br/>start · refresh · apply · view"]
    RPS["RidePaymentService<br/>reserva CONFIRMED"]
    DPS["DeliveryPaymentService<br/>encomenda CONFIRMED"]
    SS["StripeService<br/>fachada de estorno"]
    SPG["StripePaymentGatewayImpl<br/>PaymentIntent card + Pix"]
    SRG["StripeRefundGatewayImpl<br/>Refund"]
    RRS["RideRefundService<br/>estorno + AuditLog"]
    DR["DeliveryRefunds"]
    CS["CouponService<br/>desconto e reativação"]
  end

  subgraph domain["Domínio"]
    PAY["Payable"]
    RP["RidePassenger"]
    DEL["Delivery"]
    COUP["Coupon"]
    AUDIT["AuditLog"]
    ENUM["PaymentStatus<br/>NOT_REQUIRED · UNPAID<br/>PROCESSING · PAID · REFUNDED"]
  end

  subgraph externos["Externos"]
    STRIPE["Stripe API"]
    NOTIF["NotificationRequested"]
  end

  RPC --> RPS
  DPC --> DPS
  SWC -->|"PaymentIntentChanged"| RPS
  SWC -->|"PaymentIntentChanged"| DPS
  RPS --> PS
  DPS --> PS
  PS --> SPG
  PS --> CS
  RPS --> CS
  DPS --> CS
  RPS --> RP
  DPS --> DEL
  RP --> PAY
  DEL --> PAY
  PAY --> ENUM
  RRS --> SS
  SS --> SRG
  RRS --> AUDIT
  RRS --> CS
  DR --> RRS
  RPS --> NOTIF
  DPS --> NOTIF
  SPG --> STRIPE
  SRG --> STRIPE

  class RPC,SWC,DPC component
  class PS,RPS,DPS,SS,SPG,SRG,RRS,DR,CS component
  class PAY aggregate
  class RP,DEL,COUP,AUDIT entity
  class ENUM enum
  class STRIPE external
  class NOTIF component
""" + SUB

# ---------------------------------------------------------------------------
# Monólito: repasses e recompensas
# ---------------------------------------------------------------------------
FILES["C4-Nivel-3-Componentes-Monolito-Repasses-Recompensas"] = STYLE.replace("__DIR__", "TB") + """
  subgraph controllers["Controllers REST"]
    PC["DriverPayoutController<br/>motorista e admin"]
    RC["RewardsController<br/>/api/rewards e SSV"]
  end

  subgraph services["Serviços"]
    DPS["DriverPayoutService<br/>saldo · Pix · histórico"]
    PM["PayoutMath<br/>valor pago menos comissão"]
    RWS["RewardsService<br/>boas-vindas e missão"]
    CSV["CouponService<br/>aplicação e uso"]
    AMV["AdMobVerifier<br/>ECDSA P-256"]
    NOTIF["NotificationRequested"]
  end

  subgraph domain["Domínio e persistência"]
    PAYOUT["DriverPayout"]
    PIX["DriverPixKey"]
    COUP["Coupon"]
    PROG["RewardProgress"]
    CRED["RewardAdCredit"]
    ITEM["PayoutItem"]
    REPO["PayoutRepository<br/>CouponRepository"]
  end

  subgraph externos["Externos"]
    ADMOB["Google AdMob SSV"]
    STRIPE["Stripe"]
  end

  PC --> DPS
  RC --> RWS
  RC --> AMV
  DPS --> PM
  DPS --> PAYOUT
  DPS --> PIX
  DPS --> ITEM
  DPS --> REPO
  RWS --> COUP
  RWS --> PROG
  RWS --> CRED
  RWS --> REPO
  CSV --> COUP
  AMV --> ADMOB
  AMV --> RWS
  PAYOUT --> NOTIF
  COUP -->|"aplicado em"| STRIPE

  class PC,RC component
  class DPS,PM,RWS,CSV,AMV,NOTIF component
  class PAYOUT,COUP,PROG,CRED,ITEM entity
  class PIX value
  class REPO repo
  class ADMOB,STRIPE external
""" + SUB

# ---------------------------------------------------------------------------
# Monólito: notificações e push
# ---------------------------------------------------------------------------
FILES["C4-Nivel-3-Componentes-Monolito-Notificacoes-Push"] = STYLE.replace("__DIR__", "TB") + """
  subgraph controllers["Controllers REST"]
    NC["NotificationController<br/>/api/notifications"]
    PDC["PushDeviceController<br/>/api/push/devices"]
  end

  subgraph fontes["Fontes de eventos"]
    E1["RideRequestCreatedEvent"]
    E2["RideDecisionEvent"]
    E3["RideCancelledEvent"]
    E4["NotificationRequested<br/>deliveries · board · freight · payouts"]
    E5["NotificationSaved"]
    E6["message.created<br/>RabbitMQ raiji.chat"]
  end

  subgraph services["Serviços"]
    NS["NotificationService<br/>grava · lista · marca lida"]
    PS["PushService<br/>@Async"]
    FCM["FcmSender<br/>HTTP v1"]
    NP["NotificationPush<br/>após commit"]
    CMP["ChatMessagePush<br/>consumer da fila"]
    PDR["PushDeviceRepository<br/>JDBC"]
  end

  subgraph dados["Dados e externos"]
    DB[("notifications")]
    PDB[("push_devices")]
    FIREBASE["Firebase Cloud Messaging"]
    RMQ["fila monolith.chat-messages"]
  end

  NC --> NS
  PDC --> PDR
  E1 --> NS
  E2 --> NS
  E3 --> NS
  E4 --> NS
  NS --> DB
  NS --> E5
  E5 --> NP
  NP --> PS
  CMP --> PS
  RMQ --> CMP
  PS --> PDR
  PDR --> PDB
  PS --> FCM
  FCM --> FIREBASE

  class NC,PDC component
  class E1,E2,E3,E4,E5,E6 note
  class NS,PS,FCM,NP,CMP,PDR component
  class DB,PDB store
  class FIREBASE external
  class RMQ queue
""" + SUB

# ---------------------------------------------------------------------------
# Chat
# ---------------------------------------------------------------------------
FILES["C4-Nivel-3-Componentes-Chat"] = STYLE.replace("__DIR__", "TB") + """
  subgraph entrada["Entrada"]
    KONG["Kong /chat<br/>JWT e CORS"]
    AUTH["plugin auth<br/>jose · JWKS do Keycloak"]
  end

  subgraph modulos["Módulos Fastify"]
    USERS["users<br/>GET/POST /users<br/>ensureUser · cascade"]
    CONV["conversations<br/>direct · list · read · members"]
    GROUPS["groups<br/>create · rename · delete"]
    MSGS["messages<br/>send · list · attachments"]
    RIDES["rides<br/>eventos de carona"]
  end

  subgraph apoio["Apoio"]
    MONGO["plugin mongo<br/>Mongoose 9"]
    RMQ["plugin rabbitmq<br/>consumers + publisher"]
    STORAGE["config/storage.ts<br/>S3 client e signer"]
    JOB["expiration.job<br/>purge a cada 60 s"]
    ERR["shared/errors · schemas"]
  end

  subgraph dados["Dados e integrações"]
    DB[("MongoDB raiji<br/>users · conversations · members<br/>groups · messages · pendingattachments")]
    UEX["raiji.users<br/>user.*"]
    REX["raiji.rides<br/>ride.*"]
    CEX["raiji.chat<br/>message.created"]
    S3["S3 / RustFS<br/>raiji-media"]
    KC["Keycloak<br/>JWKS"]
  end

  KONG --> AUTH
  AUTH --> USERS
  AUTH --> CONV
  AUTH --> GROUPS
  AUTH --> MSGS
  USERS --> MONGO
  CONV --> MONGO
  GROUPS --> MONGO
  MSGS --> MONGO
  MSGS --> STORAGE
  CONV --> JOB
  JOB --> MONGO
  MONGO --> DB
  RMQ --> USERS
  RMQ --> RIDES
  UEX --> RMQ
  REX --> RMQ
  MSGS --> CEX
  CEX --> RMQ
  STORAGE --> S3
  AUTH --> KC
  USERS --> ERR
  MSGS --> ERR

  class KONG container
  class AUTH,USERS,CONV,GROUPS,MSGS,RIDES,MONGO,RMQ,STORAGE,JOB,ERR component
  class DB store
  class UEX,REX,CEX queue
  class S3,KC external
""" + SUB

# ---------------------------------------------------------------------------
# Keycloak / listener
# ---------------------------------------------------------------------------
FILES["C4-Nivel-3-Componentes-Keycloak-Listener"] = STYLE.replace("__DIR__", "LR") + """
  subgraph realm["Realm raiji"]
    ROLES["Roles<br/>PF · PJ · DRIVER · PASSENGER<br/>admin · chat-admin"]
    API["Client raiji-api<br/>public · PKCE<br/>redirects web e com.raiji.app"]
    ADMIN["Client raiji-admin<br/>confidential<br/>service account"]
    EVENTS["Eventos<br/>REGISTER · DELETE_ACCOUNT<br/>admin CREATE/DELETE user"]
    FACTORY["RaijiEventListenerProviderFactory<br/>id raiji-rabbitmq"]
    PROVIDER["RaijiEventListenerProvider<br/>enfileira após commit"]
    PUB["RabbitEventPublisher<br/>thread única · publisher confirms"]
  end

  subgraph consumidores["Consumidores"]
    MON["Monolito<br/>KeycloakAdminService"]
    CHAT["Chat<br/>user-events"]
    RMQ["exchange raiji.users<br/>topic"]
  end

  API -->|"login e tokens"| CLIENT["Navegador / App"]
  CLIENT -->|"JWT"| MON
  CLIENT -->|"JWT"| CHAT
  MON -->|"Admin API<br/>roles e attributes"| ADMIN
  EVENTS --> FACTORY --> PROVIDER --> PUB
  PUB -->|"user.created / user.deleted"| RMQ
  RMQ -->|"chat.user-events"| CHAT

  class ROLES,API,ADMIN,EVENTS,FACTORY,PROVIDER,PUB component
  class MON,CHAT container
  class CLIENT person
  class RMQ queue
""" + SUB

for name, body in FILES.items():
    body = transform_c4(filter_subgraph_styles(body, SUB if "SUB" in globals() else SUBSTYLE))
    (OUT / f"{name}.mmd").write_text(body.strip() + "\n", encoding="utf-8")
    print(f"ok {name}.mmd")
