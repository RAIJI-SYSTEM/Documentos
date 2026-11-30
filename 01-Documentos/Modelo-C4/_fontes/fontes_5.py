#!/usr/bin/env python3
"""Gera as fontes Mermaid das dinâmicas e da implantação do Raiji."""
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
  classDef actor fill:#08427B,color:#FFFFFF,stroke:#052E56,stroke-width:2px;
  classDef step fill:#DDEBF7,color:#000000,stroke:#5B9BD5,stroke-width:2px;
  classDef decision fill:#FFF2CC,color:#000000,stroke:#D6B656,stroke-width:2px;
  classDef store fill:#F5DA81,color:#000000,stroke:#B8A04F,stroke-width:1px;
  classDef queue fill:#E8A87C,color:#000000,stroke:#B86B3F,stroke-width:1px;
  classDef external fill:#8C8C8C,color:#FFFFFF,stroke:#5E5E5E,stroke-width:1px;
  classDef container fill:#438DD5,color:#FFFFFF,stroke:#2E6295,stroke-width:2px;
  classDef note fill:#FFF2CC,color:#000000,stroke:#D6B656,stroke-width:1px;
  classDef ok fill:#C6EFCE,color:#000000,stroke:#548235,stroke-width:2px;
  classDef bad fill:#FFC7CE,color:#000000,stroke:#C00000,stroke-width:2px;
  classDef host fill:#E2EFDA,color:#000000,stroke:#A9D08E,stroke-width:2px;
"""

SUB = """
  style cliente fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style front fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style kong fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style kc fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style api fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style pagamento fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style dados fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style mensageria fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style chat fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style push fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style empresa fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style cnh fill:#FFFFFF,color:#333333
  style host fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style docker fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style obs fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style aws fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style pipeline fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style monitoracao fill:#FFFFFF,stroke:#B0B0B0,color:#333333
"""

FILES = {}

# ---------------------------------------------------------------------------
# Dinâmica 01 — login
# ---------------------------------------------------------------------------
FILES["C4-Dinamica-01-Login-OIDC-PKCE"] = STYLE.replace("__DIR__", "TB") + """
  subgraph cliente["Cliente"]
    A["1. Abrir /login"]
  end
  subgraph front["FRONT-PWA e BFF"]
    B["2. oidc-client-ts monta<br/>Authorization Code + PKCE"]
    F["6. POST /api/auth/token<br/>code + code_verifier"]
    I["9. grava sessão no localStorage<br/>renova 30 s antes de expirar"]
  end
  subgraph kong["Kong"]
    C["3. /realms/raiji/.../auth"]
    G["7. /realms/raiji/.../token"]
  end
  subgraph kc["Keycloak"]
    D["4. login, cadastro ou Google"]
    H["8. access · refresh · id token"]
  end
  subgraph api["APIs"]
    J["10. Authorization: Bearer JWT<br/>/api e /chat"]
  end
  subgraph android["App Android"]
    K["Browser Custom Tab<br/>volta por com.raiji.app://auth/callback"]
  end

  A --> B --> C --> D -->|"redirect com code"| F
  K -.->|"mesmo fluxo no app"| D
  F --> G --> H --> I --> J

  class A actor
  class B,F,I,C,G,D,H,J,K step
""" + SUB

# ---------------------------------------------------------------------------
# Dinâmica 02 — busca, reserva, aceite e pagamento
# ---------------------------------------------------------------------------
FILES["C4-Dinamica-02-Busca-Reserva-Aceite-Pagamento"] = STYLE.replace("__DIR__", "TB") + """
  subgraph passageiro["Passageiro"]
    P1["1. busca por origem/destino<br/>e data"]
    P2["4. escolhe carona e pede vaga<br/>com bagagem"]
    P3["9. abre pagamento"]
    P4["11. confirma cartão ou Pix<br/>no Stripe.js"]
  end
  subgraph front["FRONT-PWA / BFF"]
    F1["2. GET /api/raiji/rides/search"]
    F2["5. POST /api/raiji/rides/{id}/requests"]
    F3["10. POST .../payment"]
    F4["12. GET .../payment"]
  end
  subgraph kong["Kong"]
    K1["3. /api/rides/search + JWT"]
    K2["6. /api/rides/{id}/requests"]
    K3["11. /api/rides/.../payment"]
  end
  subgraph mono["Monolito"]
    M1["RideService.searchAlongRoute<br/>PostGIS: rota, raio e horário"]
    M2["RidePassengerService.request<br/>PENDING + bagagem + capacidade"]
    M3["Driver decide com lock pessimista<br/>CONFIRMED e availableSeats--"]
    M4["RidePaymentService.start<br/>valor do servidor + cupom"]
    M5["PaymentService.apply<br/>confere no Stripe"]
  end
  subgraph dados["Dados"]
    DB[("rides · ride_passengers<br/>baggage · notifications")]
    ST["Stripe<br/>PaymentIntent card + Pix"]
    RQ["RabbitMQ<br/>notificações e push"]
  end
  subgraph motorista["Motorista"]
    D1["7. recebe RIDE_REQUEST<br/>e notificação push"]
    D2["8. PATCH .../requests/{requestId}<br/>ACCEPT ou REJECT"]
  end

  P1 --> F1 --> K1 --> M1 --> DB
  M1 -->|"resultados"| P2
  P2 --> F2 --> K2 --> M2 --> DB
  M2 --> RQ --> D1
  D1 --> D2 --> K1
  K1 --> M3 --> DB
  M3 -->|"RIDE_REQUEST_ACCEPTED"| P3
  P3 --> F3 --> K3 --> M4 --> ST
  ST -->|"clientSecret"| P4
  P4 --> ST
  P4 --> F4 --> M5 --> ST
  M5 -->|"PAID + paidAmountCents"| DB
  M5 -->|"RIDE_PAYMENT_RECEIVED"| RQ

  class P1,P2,P3,P4,D1,D2 actor
  class F1,F2,F3,F4,K1,K2,K3,M1,M2,M3,M4,M5 step
  class DB store
  class ST external
  class RQ queue
""" + SUB

# ---------------------------------------------------------------------------
# Dinâmica 03 — ciclo da carona, grupo e push
# ---------------------------------------------------------------------------
FILES["C4-Dinamica-03-Ciclo-Carona-Grupo-Chat-Push"] = STYLE.replace("__DIR__", "TB") + """
  subgraph motorista["Motorista"]
    D1["publica carona PLANNED"]
    D2["aceita reserva / inicia / finaliza / cancela"]
  end
  subgraph mono["Monolito"]
    M1["RidePassengerService<br/>publica RideDecisionEvent"]
    M2["RideLifecycleService<br/>publica RideChatChanged"]
    M3["RideChatSync<br/>snapshot da carona"]
  end
  subgraph rabbit["RabbitMQ"]
    EX["exchange raiji.rides<br/>routing key ride.synced"]
    Q["chat.ride-events"]
  end
  subgraph chat["Chat"]
    C1["syncRide: grupo, contexto<br/>membros e papéis"]
    C2["mensagens do grupo"]
    C3["expiration.job a cada 60 s"]
  end
  subgraph passageiro["Passageiro"]
    P1["vê grupo e conversa"]
  end
  subgraph push["Push"]
    PUSH["message.created → monolith<br/>ChatMessagePush → FCM"]
  end

  D1 --> M1
  D2 --> M2 --> M3
  M1 --> M3
  M3 -->|"ride.synced"| EX --> Q --> C1
  C1 --> P1
  C2 -->|"message.created"| PUSH
  PUSH --> P1
  D2 -->|"fim ou cancelamento"| M3
  M3 -->|"expiresAt = +3 dias"| C1
  C3 -->|"apaga grupo vencido"| C1

  class D1,D2,P1 actor
  class M1,M2,M3,C1,C2,C3,PUSH step
  class EX,Q queue
""" + SUB

# ---------------------------------------------------------------------------
# Dinâmica 04 — encomenda em carona
# ---------------------------------------------------------------------------
FILES["C4-Dinamica-04-Encomenda-em-Carona"] = STYLE.replace("__DIR__", "TB") + """
  subgraph remetente["Remetente / Empresa"]
    S1["1. pede espaço na carona<br/>pacote e trecho"]
    S2["6. paga após o aceite"]
    S3["8. mostra código de 4 dígitos"]
  end
  subgraph mono["Monolito"]
    M1["DeliveryService.request<br/>PENDING + capacidade"]
    M2["motorista aceita<br/>CONFIRMED"]
    M3["DeliveryPaymentService<br/>Stripe após CONFIRMED"]
    M4["pickUp com pickupCode<br/>IN_TRANSIT"]
    M5["deliver com deliveryKeyword<br/>DELIVERED"]
  end
  subgraph motorista["Motorista"]
    D1["2. recebe DELIVERY_REQUEST"]
    D2["3. aceita ou recusa"]
    D3["7. digita código na coleta"]
    D4["9. digita palavra-chave na entrega"]
  end
  subgraph destino["Destinatário"]
    R1["10. informa a palavra-chave"]
  end
  subgraph dinheiro["Pagamento e repasse"]
    ST["Stripe PaymentIntent"]
    REF["cancelou antes da coleta?<br/>Refund + AuditLog"]
    PAY["DELIVERED + PAID<br/>entra no saldo do motorista"]
  end

  S1 --> M1 --> D1 --> D2 --> M2
  M2 -->|"DELIVERY_ACCEPTED"| S2 --> M3 --> ST
  M3 -->|"PAID"| D3
  D3 --> S3 --> M4 --> M5
  R1 --> D4 --> M5
  M5 --> PAY
  M2 -->|"cancelamento"| REF
  ST --> REF

  class S1,S2,S3,D1,D2,D3,D4,R1 actor
  class M1,M2,M3,M4,M5,PAY,REF step
  class ST external
""" + SUB

# ---------------------------------------------------------------------------
# Dinâmica 05 — mural da região
# ---------------------------------------------------------------------------
FILES["C4-Dinamica-05-Mural-da-Regiao"] = STYLE.replace("__DIR__", "TB") + """
  subgraph dono["Passageiro ou empresa"]
    O1["1. publica pedido no mural<br/>SEAT ou PACKAGE · desiredAt > 1 h"]
    O2["5. recebe ofertas"]
    O3["6. escolhe uma oferta"]
  end
  subgraph mono["Monolito · BoardService"]
    B1["BoardRequest OPEN<br/>origem/destino e pacote"]
    B2["region: PostGIS 30 km<br/>ou rota publicada"]
    B3["offer: preço + rideId<br/>ou vehicleId"]
    B4["accept: cria viagem privada<br/>ou usa carona existente"]
    B5["confirmFromBoard / newDelivery"]
  end
  subgraph motorista["Motorista"]
    D1["2. consulta /api/board/region"]
    D2["3. vê pedidos no caminho"]
    D3["4. envia oferta"]
  end
  subgraph resultado["Resultado"]
    R1["RidePassenger CONFIRMED<br/>ou Delivery CONFIRMED"]
    R2["demais ofertas DECLINED"]
    R3["pagamento, chat e códigos<br/>seguem o fluxo normal"]
  end

  O1 --> B1 --> D1 --> B2 --> D2 --> D3 --> B3
  B3 --> O2 --> O3 --> B4
  B4 --> B5 --> R1
  B4 --> R2
  R1 --> R3

  class O1,O2,O3,D1,D2,D3 actor
  class B1,B2,B3,B4,B5,R1,R2,R3 step
""" + SUB

# ---------------------------------------------------------------------------
# Dinâmica 06 — frete de empresa
# ---------------------------------------------------------------------------
FILES["C4-Dinamica-06-Frete-Empresa"] = STYLE.replace("__DIR__", "TB") + """
  subgraph empresa["Empresa PJ"]
    E1["1. membro ativo cria frete<br/>direto ou público"]
    E2["5. escolhe oferta<br/>ou aguarda aceite direto"]
    E3["7. paga a encomenda"]
  end
  subgraph mono["Monolito · FreightService"]
    F1["valida CompanyMembership<br/>e desiredDate"]
    F2["freight_requests OPEN<br/>direto: targetDriverSub + preço"]
    F3["ofertas de motoristas<br/>ou aceite direto"]
    F4["fechar: cria viagem CARGO privada<br/>+ Delivery CONFIRMED"]
    F5["notifica empresa e motorista"]
  end
  subgraph motorista["Motorista"]
    D1["2. vê fretes diretos<br/>ou nearby 100 km"]
    D2["3. aceita direto ou envia oferta"]
    D3["6. recebe viagem exclusiva"]
  end
  subgraph continuacao["Continuação"]
    C1["pagamento Stripe"]
    C2["coleta com código"]
    C3["entrega com palavra-chave"]
    C4["repasse após DELIVERED + PAID"]
  end

  E1 --> F1 --> F2 --> D1 --> D2 --> F3
  F3 --> E2 --> F4 --> F5 --> D3
  F4 --> C1 --> E3
  C1 --> C2 --> C3 --> C4

  class E1,E2,E3,D1,D2,D3 actor
  class F1,F2,F3,F4,F5,C1,C2,C3,C4 step
""" + SUB

# ---------------------------------------------------------------------------
# Dinâmica 07 — chat, anexos e push
# ---------------------------------------------------------------------------
FILES["C4-Dinamica-07-Chat-Anexos-S3-Push"] = STYLE.replace("__DIR__", "TB") + """
  subgraph app["App / Navegador"]
    A1["1. abre conversa direta ou grupo"]
    A2["2. pede ticket de anexo"]
    A3["3. envia arquivo direto ao S3"]
    A4["4. envia mensagem com attachmentIds"]
  end
  subgraph borda["BFF e Kong"]
    B1["/api/chat/... + JWT"]
  end
  subgraph chat["Chat"]
    C1["valida MIME e tamanho<br/>cria PendingAttachment"]
    C2["gera presigned POST<br/>5 min · key conversations/{id}/{id}"]
    C3["HeadObject confere tamanho<br/>cria Message"]
    C4["publish message.created"]
    C5["lista mensagens com URLs assinadas<br/>15 min"]
    C6["expiration.job apaga grupo vencido"]
  end
  subgraph dados["Dados e eventos"]
    MGO[("MongoDB<br/>conversations · messages<br/>pendingattachments")]
    S3[("S3 / RustFS<br/>raiji-media")]
    CEX["exchange raiji.chat"]
    Q["monolith.chat-messages"]
  end
  subgraph push["Monolito e FCM"]
    P1["ChatMessagePush<br/>até 50 destinatários"]
    P2["PushService → FcmSender"]
    P3["Firebase Cloud Messaging"]
  end

  A1 --> B1 --> C1 --> MGO
  A2 --> B1 --> C1
  C1 --> C2 --> A3 --> S3
  A4 --> B1 --> C3 --> C4
  C3 --> MGO
  C4 --> CEX --> Q --> P1 --> P2 --> P3
  A1 --> B1 --> C5 --> S3
  C6 --> MGO

  class A1,A2,A3,A4 actor
  class B1,C1,C2,C3,C4,C5,C6,P1,P2 step
  class MGO,S3 store
  class CEX,Q queue
  class P3 external
""" + SUB

# ---------------------------------------------------------------------------
# Dinâmica 08 — CNH, empresa e roles
# ---------------------------------------------------------------------------
FILES["C4-Dinamica-08-CNH-Empresa-Roles"] = STYLE.replace("__DIR__", "TB") + """
  subgraph usuario["Usuário"]
    U1["1. envia foto da CNH<br/>e código de segurança"]
    U2["2. acompanha GET /driver/cnh"]
    U3["6. renova o token<br/>para ver a role DRIVER"]
    U4["7. informa CNPJ da empresa"]
    U5["9. convidado aceita o convite"]
  end
  subgraph mono["Monolito"]
    M1["DriverVerificationController<br/>202 PROCESSING"]
    M2["S3CnhImageStorage<br/>foto temporária"]
    M3["DriverApplicationProcessor<br/>AFTER_COMMIT"]
    M4["Infosimples: OCR + SENATRAN"]
    M5["CnhDecision"]
    M6["UserCapabilitiesService<br/>grantVerifiedDriver"]
    M7["CompanyService<br/>CNPJ, OWNER e convites"]
  end
  subgraph externos["Externos"]
    S3[("S3 / RustFS")]
    INFO["Infosimples"]
    BR["BrasilAPI"]
    KC["Keycloak Admin API"]
    MAIL["Resend"]
  end
  subgraph resultado["Resultado"]
    R1["APPROVED<br/>role DRIVER"]
    R2["REJECTED ou ERROR<br/>pode reenviar"]
    R3["Company + CompanyMember OWNER"]
    R4["membro ACTIVE após aceite"]
  end

  U1 --> M1 --> M2 --> S3
  M1 --> M3 --> M4 --> M5
  M5 -->|"válida"| M6 --> KC --> R1
  M5 -->|"inválida"| R2
  M6 --> MAIL
  U2 --> M1
  R1 --> U3
  U4 --> M7 --> BR
  M7 --> R3 --> MAIL
  U5 --> M7 --> R4

  class U1,U2,U3,U4,U5 actor
  class M1,M2,M3,M4,M5,M6,M7 step
  class S3 store
  class INFO,BR,KC,MAIL external
  class R1,R2,R3,R4 ok
""" + SUB

# ---------------------------------------------------------------------------
# Dinâmica 09 — estorno e repasse
# ---------------------------------------------------------------------------
FILES["C4-Dinamica-09-Estorno-Repasse"] = STYLE.replace("__DIR__", "TB") + """
  subgraph atores["Passageiro, remetente e admin"]
    A1["1. cancela reserva ou encomenda<br/>depois de paga"]
    A2["6. admin confere saldo<br/>e registra o Pix"]
  end
  subgraph mono["Monolito"]
    M1["RideRefundService / DeliveryRefunds<br/>só se PAID e com paymentIntentId"]
    M2["StripeService.refund<br/>nunca lança exceção"]
    M3["atualiza paymentStatus"]
    M4["AuditLog<br/>ESTORNO_SUCESSO ou ESTORNO_FALHOU"]
    M5["CouponService.onRefunded<br/>cupom volta a valer"]
    M6["DriverPayoutService<br/>itens pagos de viagem concluída<br/>ou encomenda entregue"]
    M7["PayoutMath: pago - comissão"]
    M8["DriverPayout + payout_id nos itens"]
  end
  subgraph externos["Stripe e dados"]
    ST["Stripe Refund"]
    DB[("ride_passengers · deliveries<br/>audit_log · driver_payouts")]
  end
  subgraph resultado["Resultado"]
    R1["REFUNDED"]
    R2["falha registrada<br/>cancelamento segue"]
    R3["saldo a repassar"]
    R4["notificação DRIVER_PAYOUT_SENT"]
  end

  A1 --> M1 --> M2 --> ST
  M2 -->|"ok"| M3 --> R1
  M2 -->|"falha"| R2
  M3 --> M4
  M3 --> M5
  M3 --> DB
  M4 --> DB
  A2 --> M6 --> M7 --> M8 --> DB
  M6 --> R3
  M8 --> R4

  class A1,A2 actor
  class M1,M2,M3,M4,M5,M6,M7,M8 step
  class ST external
  class DB store
  class R1,R2,R3,R4 ok
""" + SUB

# ---------------------------------------------------------------------------
# Dinâmica 10 — exclusão de usuário
# ---------------------------------------------------------------------------
FILES["C4-Dinamica-10-Exclusao-Usuario"] = STYLE.replace("__DIR__", "TB") + """
  subgraph origem["Origem"]
    U1["Usuário exclui a conta<br/>ou admin remove no Keycloak"]
  end
  subgraph kc["Keycloak"]
    K1["evento DELETE_ACCOUNT<br/>ou admin DELETE user"]
    K2["RaijiEventListenerProvider<br/>enfileira após commit"]
    K3["RabbitEventPublisher"]
  end
  subgraph rabbit["RabbitMQ"]
    EX["exchange raiji.users<br/>routing key user.deleted"]
    Q["fila chat.user-events"]
  end
  subgraph chat["Chat"]
    C1["deleteUserCascade"]
    C2["apaga grupos que criou"]
    C3["apaga conversas diretas"]
    C4["remove memberships restantes"]
    C5["apaga User e mídia do S3"]
  end
  subgraph mono["Monolito"]
    M1["não consome user.deleted"]
    M2["dados por sub permanecem<br/>vehicles · rides · companies<br/>driver_applications · payouts"]
  end

  U1 --> K1 --> K2 --> K3 --> EX --> Q --> C1
  C1 --> C2 --> C5
  C1 --> C3 --> C5
  C1 --> C4 --> C5
  M1 -.->|"lacuna observada"| M2

  class U1 actor
  class K1,K2,K3,C1,C2,C3,C4,C5,M1,M2 step
  class EX,Q queue
  class M2 bad
""" + SUB

# ---------------------------------------------------------------------------
# Implantação 01 — local
# ---------------------------------------------------------------------------
FILES["C4-Implantacao-01-Local-Docker"] = STYLE.replace("__DIR__", "TB") + """
  subgraph host["Máquina de desenvolvimento"]
    FRONT["FRONT-PWA<br/>npm run dev ou start · :3000"]
    OBS["Observabilidade<br/>docker compose separado"]
  end

  subgraph docker["docker compose · rede interna"]
    KONG["kong :8000 · admin :8001"]
    APP["app :8080 interno"]
    CHAT["chat :3000 interno<br/>profile chat"]
    KC["keycloak :8180 → 8080"]
    PG["postgres :5433 → 5432<br/>raiji_app e raiji_keycloak"]
    MGO["mongo :27017 interno<br/>profile chat"]
    RMQ["rabbitmq :15672<br/>painel local"]
    RUST["rustfs :9010 e :9001<br/>S3 local"]
    INIT["kong-init e rustfs-init<br/>containers de inicialização"]
  end

  subgraph volumes["Volumes"]
    V1[("postgres-data")]
    V2[("mongo-data")]
    V3[("rabbitmq-data")]
    V4[("rustfs-data")]
    V5[("kong-config")]
  end

  FRONT -->|"BFF"| KONG
  KONG --> APP
  KONG --> CHAT
  KONG --> KC
  KONG --> RUST
  APP --> PG
  APP --> RMQ
  APP --> RUST
  APP --> KC
  CHAT --> MGO
  CHAT --> RMQ
  CHAT --> RUST
  CHAT --> KC
  KC --> PG
  KC --> RMQ
  INIT --> KONG
  INIT --> RUST
  OBS -.->|"sondas"| APP
  OBS -.->|"sondas"| CHAT
  PG --- V1
  MGO --- V2
  RMQ --- V3
  RUST --- V4
  KONG --- V5

  class FRONT,KONG,APP,CHAT,KC,PG,MGO,RMQ,RUST,INIT,OBS container
  class V1,V2,V3,V4,V5 store

""" + SUB

# ---------------------------------------------------------------------------
# Implantação 02 — AWS
# ---------------------------------------------------------------------------
FILES["C4-Implantacao-02-AWS-EC2-ECR"] = STYLE.replace("__DIR__", "TB") + """
  subgraph github["GitHub Actions"]
    GHA["deploy-dev · deploy-homolog<br/>reusable deploy.yml"]
  end
  subgraph aws["AWS"]
    ECR["ECR raiji-app<br/>env-sha · env-current<br/>env-previous"]
    subgraph ec2dev["EC2 dev"]
      D1["docker compose -p raiji-dev<br/>Kong :8000"]
    end
    subgraph ec2hom["EC2 homolog"]
      H1["docker compose -p raiji-homolog<br/>Kong :9000"]
    end
    S3[("S3<br/>raiji-media<br/>raiji-driver-docs")]
  end
  subgraph stack["Stack em cada EC2"]
    K["Kong"]
    A["app"]
    C["chat"]
    KC["Keycloak :8180 / :9180"]
    P["PostgreSQL interno"]
    R["RabbitMQ interno"]
    M["MongoDB interno"]
  end
  subgraph externos["Serviços externos"]
    ST["Stripe"]
    FCM["Firebase FCM"]
    INFO["Infosimples"]
    BR["BrasilAPI"]
    RES["Resend"]
    ADM["AdMob"]
  end

  GHA -->|"push de imagens"| ECR
  GHA -->|"SSH e compose pull"| D1
  GHA -->|"SSH e compose pull"| H1
  ECR --> D1
  ECR --> H1
  D1 --> K --> A
  K --> C
  K --> KC
  A --> P
  A --> R
  C --> M
  C --> R
  A --> S3
  C --> S3
  A --> ST
  A --> FCM
  A --> INFO
  A --> BR
  A --> RES
  A --> ADM

  class GHA step
  class ECR external
  class S3 store
  class D1,H1 host
  class K,A,C,KC,P,R,M container
  class ST,FCM,INFO,BR,RES,ADM external
""" + SUB

# ---------------------------------------------------------------------------
# Implantação 03 — CI/CD
# ---------------------------------------------------------------------------
FILES["C4-Implantacao-03-CICD-Guardian"] = STYLE.replace("__DIR__", "TB") + """
  subgraph ci["CI · ci.yml"]
    C0["detect-modules"]
    C1["unitários em matriz<br/>por módulo Maven"]
    C2["mvn clean verify<br/>unitários + IT + JaCoCo ≥ 80%"]
    C3["build Dockerfile.app<br/>sem push"]
  end

  subgraph deploy["Deploy reutilizável · deploy.yml"]
    D0["config<br/>aws-config.env"]
    D1["testes rápidos"]
    D2["build-push ECR<br/>env-sha + env-current"]
    D3["preserva env-previous"]
    D4["deploy EC2 via SSH<br/>compose pull + health-gate"]
    D5["smoke 4 checks em paralelo"]
    D6["release e URL do ambiente"]
    D7["rollback automático"]
  end

  subgraph guardian["Guardian · a cada 10 min"]
    G1["checa saúde e erros"]
    G2["confirma falha"]
    G3["rollback para env-previous"]
    G4["abre Issue de alerta"]
  end

  subgraph artefatos["Artefatos"]
    ECR["ECR"]
    STATE[".deploy-state na EC2"]
    ISSUE["GitHub Issue"]
  end

  C0 --> C1 --> C2 --> C3
  D0 --> D1 --> D2 --> D3 --> D4 --> D5
  D5 -->|"ok"| D6
  D5 -->|"falhou"| D7
  D7 --> D3
  G1 --> G2 --> G3
  G2 --> G4 --> ISSUE
  D2 --> ECR
  D4 --> STATE
  G3 --> ECR

  class C0,C1,C2,C3,D0,D1,D2,D3,D4,D5,D6,D7,G1,G2,G3,G4 step
  class ECR external
  class STATE note
  class ISSUE note
""" + SUB

# ---------------------------------------------------------------------------
# Implantação 04 — observabilidade
# ---------------------------------------------------------------------------
FILES["C4-Implantacao-04-Observabilidade"] = STYLE.replace("__DIR__", "TB") + """
  subgraph alvos["Alvos monitorados"]
    APP["Monolito<br/>/actuator/health"]
    CHAT["Chat<br/>/health"]
    FRONT["Front<br/>:3000"]
    KONG["Kong<br/>/realms/raiji"]
    KC["Keycloak<br/>/realms/raiji"]
    RMQ["RabbitMQ<br/>:15692"]
    DOCKER["Containers raiji-*<br/>Docker Engine API"]
    HOST["Host<br/>CPU · RAM · disco · rede"]
  end

  subgraph coleta["Coleta"]
    PROBE["probe-exporter :9101"]
    NODE["node-exporter"]
    PROM["Prometheus :9090"]
  end

  subgraph visual["Visualização e alertas"]
    GRAF["Grafana :3300<br/>dashboard único"]
    ALERT["alerts.yml<br/>serviço fora · latência > 500 ms<br/>CPU > 85% · memória > 90%<br/>fila acumulando"]
  end

  subgraph escala["Teste 1×N"]
    LOCUST["Locust + run-scale.sh"]
    RESULT["scale.json<br/>RPS · p50/p95/p99<br/>eficiência"]
  end

  APP --> PROBE
  CHAT --> PROBE
  FRONT --> PROBE
  KONG --> PROBE
  KC --> PROBE
  DOCKER --> PROBE
  RMQ --> PROM
  HOST --> NODE --> PROM
  PROBE --> PROM
  PROM --> GRAF
  PROM --> ALERT
  LOCUST --> RESULT --> GRAF

  class APP,CHAT,FRONT,KONG,KC,RMQ,DOCKER,HOST container
  class PROBE,NODE,PROM,GRAF,ALERT,LOCUST,RESULT step
""" + SUB

for name, body in FILES.items():
    body = transform_c4(filter_subgraph_styles(body, SUB if "SUB" in globals() else SUBSTYLE))
    (OUT / f"{name}.mmd").write_text(body.strip() + "\n", encoding="utf-8")
    print(f"ok {name}.mmd")
