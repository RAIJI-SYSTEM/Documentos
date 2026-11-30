#!/usr/bin/env python3
"""Gera as fontes Mermaid dos níveis 1 e 2 do modelo C4 do Raiji."""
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
  classDef system fill:#1168BD,color:#FFFFFF,stroke:#0B4884,stroke-width:2px;
  classDef container fill:#438DD5,color:#FFFFFF,stroke:#2E6295,stroke-width:2px;
  classDef component fill:#85BBF0,color:#000000,stroke:#5D82A8,stroke-width:1px;
  classDef store fill:#F5DA81,color:#000000,stroke:#B8A04F,stroke-width:1px;
  classDef queue fill:#E8A87C,color:#000000,stroke:#B86B3F,stroke-width:1px;
  classDef external fill:#8C8C8C,color:#FFFFFF,stroke:#5E5E5E,stroke-width:1px;
  classDef note fill:#FFF2CC,color:#000000,stroke:#D6B656,stroke-width:1px;
"""

SUBSTYLE = """
  style pessoas fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style identidade fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style pagamentos fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style mapas fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style comunicacao fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style validacao fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style midia fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style anuncios fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style clientes fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style borda fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style nucleo fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style donos fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style postgres fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style mongo fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style rabbit fill:#FFFFFF,stroke:#B0B0B0,color:#333333
  style s3 fill:#FFFFFF,stroke:#B0B0B0,color:#333333
"""

FILES = {}

FILES["C4-Nivel-1-Contexto-Sistema"] = STYLE.replace("__DIR__", "LR") + """
  subgraph pessoas["Pessoas"]
    PASS["Passageiro<br/>PF · PASSENGER"]
    DRV["Motorista<br/>DRIVER · CNH verificada"]
    EMP["Empresa PJ<br/>PJ · OWNER / MEMBER"]
    ADM["Administrador<br/>admin · chat-admin"]
  end

  R["Plataforma Raiji<br/>caronas, encomendas, fretes, mural, chat e dinheiro"]

  subgraph identidade["Identidade e acesso"]
    KC["Keycloak 26.0.5<br/>OIDC · Admin API · eventos de usuário"]
  end
  subgraph pagamentos["Pagamentos"]
    ST["Stripe<br/>PaymentIntent · Refund · webhook"]
  end
  subgraph mapas["Mapas"]
    MB["Mapbox<br/>geocoding · directions"]
  end
  subgraph comunicacao["Comunicação"]
    FCM["Firebase Cloud Messaging<br/>push Android"]
    RS["Resend<br/>e-mail transacional"]
  end
  subgraph validacao["Validação cadastral"]
    IS["Infosimples<br/>OCR CNH · SENATRAN"]
    BA["BrasilAPI<br/>consulta CNPJ"]
  end
  subgraph midia["Mídia e documentos"]
    S3["AWS S3 / RustFS<br/>raiji-media · raiji-driver-docs"]
  end
  subgraph anuncios["Anúncios"]
    ADMOB["AdMob / AdSense<br/>rewarded ads · SSV"]
  end

  PASS --> R
  DRV --> R
  EMP --> R
  ADM --> R

  R <-->|"OIDC e eventos"| KC
  R <-->|"pagamentos"| ST
  R -->|"mapas"| MB
  R -->|"push"| FCM
  R -->|"e-mail"| RS
  R -->|"CNH"| IS
  R -->|"CNPJ"| BA
  R -->|"mídia"| S3
  R <-->|"SSV"| ADMOB
""" + SUBSTYLE + """
  class PASS,DRV,EMP,ADM person
  class R system
  class KC,ST,MB,FCM,RS,IS,BA,S3,ADMOB external
"""

FILES["C4-Nivel-2-Containers-Aplicacao"] = STYLE.replace("__DIR__", "TB") + """
  subgraph clientes["Clientes"]
    WEB["Navegador / PWA<br/>Next.js client · HTTPS"]
    AND["App Android<br/>Capacitor 8 · WebView e plugins"]
  end

  subgraph borda["Borda"]
    KONG["Kong 3.7<br/>DB-less · porta 8000"]
  end

  subgraph nucleo["Núcleo da plataforma"]
    FRONT["FRONT-PWA<br/>Next.js 16.3.8 + BFF<br/>porta 3000"]
    MON["Monolito<br/>Spring Boot 3.5 · Java 21<br/>porta 8080 interna"]
    CHAT["Chat<br/>Bun + Fastify 5<br/>porta 3000 interna"]
    KC["Keycloak 26.0.5<br/>OIDC · porta 8080 interna"]
    LIS["Plugin raiji-rabbitmq<br/>listener de eventos"]
  end

  WEB -->|"HTTPS"| FRONT
  AND -->|"HTTP(S) na LAN ou API"| FRONT
  WEB -->|"páginas de login OIDC"| KONG
  AND -->|"Custom Tab do login"| KONG
  FRONT -->|"BFF server-side"| KONG

  KONG -->|"/api + JWT"| MON
  KONG -->|"/chat + JWT e CORS"| CHAT
  KONG -->|"/realms /resources /js"| KC

  MON -->|"JWKS e Admin API"| KC
  CHAT -->|"JWKS"| KC
  KC -->|"eventos de usuário"| LIS
""" + SUBSTYLE + """
  class WEB,AND container
  class KONG container
  class FRONT,MON,CHAT,KC,LIS container
"""

FILES["C4-Nivel-2-Containers-Dados-Eventos"] = STYLE.replace("__DIR__", "TB") + """
  subgraph donos["Donos dos dados"]
    KC["Keycloak<br/>identidade, roles e sessões"]
    MON["Monolito<br/>regras de negócio"]
    CHAT["Chat<br/>conversas e mensagens"]
  end

  subgraph postgres["PostgreSQL 17 + PostGIS"]
    APP[("raiji_app<br/>22 tabelas<br/>vehicles · user_business_profiles<br/>driver_applications · companies · company_members<br/>rides · ride_passengers · baggage · ride_intents<br/>notifications · audit_log · deliveries<br/>freight_requests · freight_offers<br/>board_requests · board_offers<br/>driver_payouts · driver_pix_keys<br/>push_devices · coupons<br/>reward_progress · reward_ad_credits")]
    KCDB[("raiji_keycloak<br/>realm raiji")]
  end

  subgraph mongo["MongoDB 8 · banco raiji"]
    MGO[("users · conversations<br/>conversationmembers · groups<br/>messages · pendingattachments")]
  end

  subgraph rabbit["RabbitMQ 4"]
    UEX["exchange raiji.users<br/>topic"]
    REX["exchange raiji.rides<br/>topic"]
    CEX["exchange raiji.chat<br/>topic"]
    UQ["fila chat.user-events<br/>DLQ própria"]
    RQ["fila chat.ride-events<br/>DLQ própria"]
    MQ["fila monolith.chat-messages"]
  end

  subgraph s3["S3 / RustFS"]
    MEDIA[("bucket raiji-media<br/>mídia do chat · TTL 24 h")]
    DOCS[("bucket raiji-driver-docs<br/>foto da CNH · apagada na decisão")]
  end

  KC -->|"JDBC"| KCDB
  MON -->|"JDBC e Flyway V1–V27"| APP
  CHAT -->|"Mongoose"| MGO

  KC -->|"user.created / user.deleted"| UEX
  UEX --> UQ --> CHAT
  MON -->|"ride.synced"| REX
  REX --> RQ --> CHAT
  CHAT -->|"message.created"| CEX
  CEX --> MQ --> MON

  MON -->|"S3 API"| DOCS
  CHAT -->|"S3 API e links pré-assinados"| MEDIA
""" + SUBSTYLE + """
  class KC,MON,CHAT container
  class APP,KCDB,MGO,MEDIA,DOCS store
  class UEX,REX,CEX,UQ,RQ,MQ queue
"""

for name, body in FILES.items():
    body = transform_c4(filter_subgraph_styles(body, SUB if "SUB" in globals() else SUBSTYLE))
    (OUT / f"{name}.mmd").write_text(body.strip() + "\n", encoding="utf-8")
    print(f"ok {name}.mmd")
