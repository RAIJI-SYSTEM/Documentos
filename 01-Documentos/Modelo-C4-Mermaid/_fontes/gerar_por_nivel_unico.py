#!/usr/bin/env python3
"""Gera UM arquivo único com um diagrama C4 consolidado por nível.

Diferente do antigo "todos os diagramas", este arquivo sintetiza o modelo:
- Nível 1: contexto;
- Nível 2: containers;
- Nível 3: componentes;
- Nível 4: mapa de código/domínio;
- Dinâmicas: jornada ponta a ponta;
- Implantação: local, AWS, CI/CD e observabilidade.
"""
from __future__ import annotations

import html
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEST = HERE.parent
OUT = DEST / "C4-Por-Nivel.html"

CONTEXT = r"""C4Context
  title Contexto — Plataforma Raiji

  Person(passageiro, "Passageiro", "PF · PASSENGER")
  Person(motorista, "Motorista", "DRIVER · CNH verificada")
  Person(empresa, "Empresa PJ", "PJ · OWNER / MEMBER")
  Person(admin, "Administrador", "admin · chat-admin")

  System(raiji, "Plataforma Raiji", "Caronas, encomendas, fretes, mural, chat e dinheiro")

  System_Ext(keycloak, "Keycloak 26.0.5", "OIDC, roles, Admin API e eventos")
  System_Ext(stripe, "Stripe", "PaymentIntent, Refund e webhook")
  System_Ext(mapbox, "Mapbox", "Geocoding e rotas")
  System_Ext(fcm, "Firebase FCM", "Push Android")
  System_Ext(resend, "Resend", "E-mail transacional")
  System_Ext(infos, "Infosimples", "OCR de CNH e SENATRAN")
  System_Ext(brasil, "BrasilAPI", "Consulta de CNPJ")
  System_Ext(admob, "AdMob / AdSense", "Anúncios premiados e SSV")
  System_Ext(s3, "S3 / RustFS", "Mídia do chat e foto da CNH")

  Rel(passageiro, raiji, "busca, reserva, paga e conversa")
  Rel(motorista, raiji, "publica, aceita, dirige e recebe")
  Rel(empresa, raiji, "CNPJ, convites, frete e pagamento")
  Rel(admin, raiji, "repasses, moderação e Keycloak")

  BiRel(raiji, keycloak, "OIDC, Admin API e eventos")
  Rel(raiji, stripe, "cobra e estorna")
  Rel(raiji, mapbox, "rotas e geocoding")
  Rel(raiji, fcm, "push")
  Rel(raiji, resend, "e-mail")
  Rel(raiji, infos, "OCR e SENATRAN")
  Rel(raiji, brasil, "consulta CNPJ")
  Rel(raiji, admob, "SSV")
  Rel(raiji, s3, "links pré-assinados")
"""

CONTAINER = r"""C4Container
  title Containers — visão consolidada

  Person(passageiro, "Passageiro", "PF · PASSENGER")
  Person(motorista, "Motorista", "DRIVER · CNH verificada")
  Person(empresa, "Empresa PJ", "PJ · OWNER / MEMBER")
  Person(admin, "Administrador", "admin · chat-admin")

  System_Boundary(raiji, "Plataforma Raiji") {
    Container_Boundary(clientes, "Clientes") {
      Container(web, "Navegador / PWA", "Next.js", "Interface web e PWA")
      Container(android, "App Android", "Capacitor 8", "App nativo com plugins")
    }

    Container(kong, "Kong", "API Gateway 3.7", "JWT, CORS e roteamento · :8000")
    Container(front, "FRONT-PWA + BFF", "Next.js 16", "UI e BFF para monolito, chat e Keycloak")

    Container_Boundary(mono, "Monólito Spring Boot") {
      Container(mono_app, "raiji-app", "Spring Boot 3.5", "bootstrap, API e MeController")
      Container(mono_common, "raiji-common", "Maven", "entidades, enums e eventos")
      Container(mono_security, "raiji-security", "Maven", "JWT, roles e CORS")
      Container(mono_users, "raiji-users", "Maven", "perfil, veículos, CNH e empresas")
      Container(mono_rides, "raiji-rides", "Maven", "caronas, reservas, pagamentos e repasses")
      Container(mono_deliv, "raiji-deliveries", "Maven", "encomendas, mural e frete")
    }

    Container(chat, "Chat", "Bun + Fastify 5", "conversas, grupos, mensagens e anexos")

    Container_Boundary(kc, "Keycloak 26.0.5") {
      Container(keycloak, "Keycloak", "OIDC", "identidade, roles e Admin API")
      Container(listener, "Plugin raiji-rabbitmq", "Java", "eventos de usuário para o RabbitMQ")
    }

    ContainerDb(pg, "PostgreSQL + PostGIS", "Postgres 17", "raiji_app e raiji_keycloak")
    ContainerDb(mongo, "MongoDB", "MongoDB 8", "banco raiji do chat")
    ContainerDb(s3, "S3 / RustFS", "Object storage", "raiji-media e raiji-driver-docs")
    ContainerQueue(rmq, "RabbitMQ", "AMQP", "raiji.users, raiji.rides e raiji.chat")
  }

  System_Ext(stripe, "Stripe", "Pagamentos, estornos e webhook")
  System_Ext(mapbox, "Mapbox", "Geocoding e rotas")
  System_Ext(fcm, "Firebase FCM", "Push Android")
  System_Ext(resend, "Resend", "E-mail transacional")
  System_Ext(infos, "Infosimples", "OCR da CNH e SENATRAN")
  System_Ext(brasil, "BrasilAPI", "Consulta de CNPJ")
  System_Ext(admob, "AdMob / AdSense", "Anúncios premiados e SSV")

  Rel(passageiro, web, "usa")
  Rel(motorista, android, "usa")
  Rel(empresa, web, "gestão PJ")
  Rel(admin, web, "administra")
  Rel(web, front, "HTTPS")
  Rel(android, front, "HTTP(S) na LAN")
  Rel(web, kong, "login OIDC")
  Rel(android, kong, "Custom Tab do login")
  Rel(front, kong, "BFF server-side")
  Rel(kong, mono_app, "/api + JWT")
  Rel(kong, chat, "/chat + JWT")
  Rel(kong, keycloak, "/realms e /resources")
  Rel(kong, s3, "/raiji-media")

  Rel(mono_app, mono_common, "usa")
  Rel(mono_app, mono_security, "usa")
  Rel(mono_app, mono_users, "usa")
  Rel(mono_app, mono_rides, "usa")
  Rel(mono_app, mono_deliv, "usa")
  Rel(mono_security, mono_common, "usa")
  Rel(mono_users, mono_security, "usa")
  Rel(mono_rides, mono_users, "usa")
  Rel(mono_deliv, mono_rides, "usa")

  Rel(mono_app, pg, "JDBC e Flyway")
  Rel(mono_app, rmq, "AMQP")
  Rel(mono_app, s3, "S3 API")
  Rel(mono_app, keycloak, "JWKS e Admin API")
  Rel(mono_app, stripe, "cobra e estorna")
  Rel(mono_app, fcm, "push")
  Rel(mono_app, infos, "valida CNH")
  Rel(mono_app, brasil, "consulta CNPJ")
  Rel(mono_app, resend, "e-mail")
  Rel(mono_app, admob, "SSV")

  Rel(chat, mongo, "Mongoose")
  Rel(chat, rmq, "AMQP")
  Rel(chat, s3, "S3 API")
  Rel(chat, keycloak, "JWKS")
  Rel(keycloak, listener, "eventos")
  Rel(listener, rmq, "user.created e user.deleted")
  Rel(keycloak, pg, "JDBC")
  Rel(rmq, chat, "ride.synced")
  Rel(rmq, mono_app, "message.created")
  Rel(web, mapbox, "HTTPS")
  Rel(android, mapbox, "HTTPS")
"""

COMPONENTS = r"""C4Component
  title Componentes — visão consolidada de todos os containers

  Container_Boundary(front, "FRONT-PWA + BFF") {
    Component(f_pages, "Páginas", "Next.js", "45 páginas do App Router")
    Component(f_features, "Features", "React", "ride, delivery, board, chat, payment, rewards")
    Component(f_services, "Serviços", "TypeScript", "backend, chat, auth, mapbox, uploads")
    Component(f_bff, "BFF", "Next.js", "rotas /api/raiji, /api/chat e /api/auth")
  }

  Container_Boundary(kong, "Kong") {
    Component(k_routes, "Rotas", "Kong", "/api, /chat, /realms, /raiji-media")
    Component(k_plugins, "Plugins", "Kong", "JWT, CORS e preserve_host")
  }

  Container_Boundary(mono, "Monólito Spring Boot") {
    Component(m_app, "raiji-app", "Spring Boot", "bootstrap e API")
    Component(m_common, "raiji-common", "Maven", "entidades, enums e eventos")
    Component(m_security, "raiji-security", "Maven", "JWT, roles e CORS")
    Component(m_users, "raiji-users", "Maven", "perfil, veículos, CNH e empresas")
    Component(m_rides, "raiji-rides", "Maven", "caronas, reservas, pagamentos e repasses")
    Component(m_deliv, "raiji-deliveries", "Maven", "encomendas, mural e frete")
  }

  Container_Boundary(chat, "Chat") {
    Component(c_auth, "auth", "Fastify", "JWKS e chat-admin")
    Component(c_users, "users", "Fastify", "ciclo do usuário")
    Component(c_conv, "conversations", "Fastify", "diretas, membros e leitura")
    Component(c_groups, "groups", "Fastify", "grupos e grupos de carona")
    Component(c_msgs, "messages", "Fastify", "mensagens e anexos")
    Component(c_events, "rabbitmq", "Fastify", "raiji.users, raiji.rides e raiji.chat")
  }

  Container_Boundary(kc, "Keycloak") {
    Component(kc_realm, "Realm raiji", "Keycloak", "roles, clients e eventos")
    Component(kc_listener, "Listener", "Java", "publica eventos de usuário")
  }

  ContainerDb(pg, "PostgreSQL + PostGIS", "Postgres 17", "raiji_app e raiji_keycloak")
  ContainerDb(mongo, "MongoDB", "MongoDB 8", "conversas, mensagens e anexos")
  ContainerDb(s3, "S3 / RustFS", "Object storage", "mídia e documentos")
  ContainerQueue(rmq, "RabbitMQ", "AMQP", "exchanges e filas")

  System_Ext(stripe, "Stripe", "Pagamentos e estornos")
  System_Ext(fcm, "Firebase FCM", "Push")
  System_Ext(infos, "Infosimples", "OCR e SENATRAN")
  System_Ext(brasil, "BrasilAPI", "CNPJ")
  System_Ext(resend, "Resend", "E-mail")
  System_Ext(admob, "AdMob", "SSV")
  System_Ext(mapbox, "Mapbox", "Mapas")

  Rel(f_pages, f_features, "usa")
  Rel(f_features, f_services, "chama")
  Rel(f_services, f_bff, "HTTP")
  Rel(f_bff, k_routes, "HTTP")
  Rel(k_plugins, k_routes, "valida")
  Rel(k_routes, m_app, "/api")
  Rel(k_routes, c_auth, "/chat")
  Rel(k_routes, kc_realm, "/realms")

  Rel(m_app, m_common, "usa")
  Rel(m_app, m_security, "usa")
  Rel(m_app, m_users, "usa")
  Rel(m_app, m_rides, "usa")
  Rel(m_app, m_deliv, "usa")
  Rel(m_security, m_common, "usa")
  Rel(m_users, m_security, "usa")
  Rel(m_rides, m_users, "usa")
  Rel(m_deliv, m_rides, "usa")

  Rel(m_app, pg, "JDBC")
  Rel(m_app, rmq, "AMQP")
  Rel(m_app, s3, "S3 API")
  Rel(m_app, kc_realm, "JWKS e Admin API")
  Rel(m_app, stripe, "cobra")
  Rel(m_app, fcm, "push")
  Rel(m_app, infos, "CNH")
  Rel(m_app, brasil, "CNPJ")
  Rel(m_app, resend, "e-mail")
  Rel(m_app, admob, "SSV")

  Rel(c_users, c_conv, "usa")
  Rel(c_conv, c_groups, "usa")
  Rel(c_msgs, c_conv, "usa")
  Rel(c_events, rmq, "AMQP")
  Rel(c_auth, kc_realm, "JWKS")
  Rel(c_conv, mongo, "Mongoose")
  Rel(c_msgs, mongo, "Mongoose")
  Rel(c_msgs, s3, "S3 API")
  Rel(kc_realm, kc_listener, "eventos")
  Rel(kc_listener, rmq, "user.*")
  Rel(f_services, mapbox, "HTTPS")
"""

CODE = r"""flowchart LR
  classDef aggregate fill:#438DD5,color:#FFFFFF,stroke:#2E6295,stroke-width:2px;
  classDef entity fill:#85BBF0,color:#000000,stroke:#5D82A8,stroke-width:1px;
  classDef value fill:#F5DA81,color:#000000,stroke:#B8A04F,stroke-width:1px;
  classDef enum fill:#D6E6F5,color:#000000,stroke:#7FA6C9,stroke-width:1px;
  classDef note fill:#FFF2CC,color:#000000,stroke:#D6B656,stroke-width:1px;

  subgraph carona["Carona"]
    RIDE["«aggregate»<br/>Ride<br/>PLANNED · IN_PROGRESS<br/>COMPLETED · CANCELLED"]
    PASS["«aggregate»<br/>RidePassenger<br/>PENDING · CONFIRMED<br/>CANCELLED · COMPLETED"]
    BAG["«value object»<br/>Baggage<br/>tipo · dimensões<br/>pendingApproval"]
    INTENT["«entity»<br/>RideIntent<br/>ACTIVE · MATCHED<br/>CANCELLED · EXPIRED"]
  end

  subgraph encomenda["Encomenda, mural e frete"]
    DEL["«aggregate»<br/>Delivery<br/>PENDING · CONFIRMED<br/>IN_TRANSIT · DELIVERED"]
    BOARD["«aggregate»<br/>BoardRequest / Offer<br/>OPEN · ACCEPTED<br/>CANCELLED"]
    FREIGHT["«aggregate»<br/>FreightRequest / Offer<br/>OPEN · ACCEPTED<br/>DECLINED · CANCELLED"]
  end

  subgraph usuario["Usuário e empresa"]
    PROFILE["«entity»<br/>UserBusinessProfile"]
    VEHICLE["«entity»<br/>Vehicle"]
    COMPANY["«entity»<br/>Company"]
    MEMBER["«entity»<br/>CompanyMember<br/>INVITED · ACTIVE<br/>REMOVED · DECLINED"]
    CNH["«entity»<br/>DriverApplication<br/>PROCESSING · APPROVED<br/>REJECTED · ERROR"]
  end

  subgraph chat["Chat"]
    CONV["«aggregate»<br/>Conversation<br/>direct · group"]
    MSG["«entity»<br/>Message"]
    ATT["«value object»<br/>Attachment<br/>image · audio · document"]
  end

  subgraph dinheiro["Dinheiro e recompensas"]
    PAYABLE["«aggregate»<br/>Payable<br/>UNPAID · PROCESSING<br/>PAID · REFUNDED"]
    COUPON["«entity»<br/>Coupon"]
    PAYOUT["«entity»<br/>DriverPayout"]
    REWARD["«entity»<br/>RewardProgress / AdCredit"]
  end

  ENUMS["«enumeration»<br/>RideStatus · RidePassengerStatus<br/>PaymentStatus · DeliveryStatus<br/>BoardStatus · FreightStatus<br/>DriverApplicationStatus<br/>MemberStatus"]

  RIDE -->|"1:N"| PASS
  PASS -->|"1:N"| BAG
  INTENT -.->|"match"| RIDE
  DEL -->|"1:1"| PAYABLE
  PASS -->|"1:1"| PAYABLE
  BOARD -->|"0..1"| DEL
  FREIGHT -->|"0..1"| DEL
  COMPANY -->|"1:N"| MEMBER
  CNH -->|"sub"| PROFILE
  VEHICLE -->|"ownerSub"| PROFILE
  CONV -->|"1:N"| MSG
  MSG -->|"0:N"| ATT
  PAYABLE -->|"cupom"| COUPON
  PAYOUT -->|"itens"| PAYABLE
  COUPON -->|"recompensa"| REWARD
  RIDE -.-> ENUMS
  DEL -.-> ENUMS
  CNH -.-> ENUMS

  class RIDE,PASS,DEL,BOARD,FREIGHT,CONV,PAYABLE aggregate
  class INTENT,PROFILE,VEHICLE,COMPANY,MEMBER,CNH,MSG,COUPON,PAYOUT,REWARD entity
  class BAG,ATT value
  class ENUMS enum
"""

DYNAMICS = r"""flowchart TB
  classDef person fill:#08427B,color:#FFFFFF,stroke:#052E56,stroke-width:2px;
  classDef step fill:#85BBF0,color:#000000,stroke:#5D82A8,stroke-width:1px;
  classDef container fill:#438DD5,color:#FFFFFF,stroke:#2E6295,stroke-width:1px;
  classDef outcome fill:#C6EFCE,color:#000000,stroke:#548235,stroke-width:2px;
  classDef money fill:#F5DA81,color:#000000,stroke:#B8A04F,stroke-width:1px;

  subgraph auth["1. Autenticação"]
    U["«person»<br/>Usuário"] --> L["«step»<br/>login OIDC + PKCE"]
    L --> FK["«container»<br/>Kong"]
    FK --> KC["«container»<br/>Keycloak"]
    KC --> JWT["«outcome»<br/>JWT e sessão"]
  end

  subgraph carona["2. Carona"]
    BUSCA["«step»<br/>busca por rota<br/>PostGIS"] --> RES["«step»<br/>pedido de vaga<br/>PENDING"]
    RES --> ACEITE["«step»<br/>aceite do motorista<br/>lock + CONFIRMED"]
    ACEITE --> PAG["«step»<br/>pagamento<br/>Stripe PaymentIntent"]
  end

  subgraph chat["3. Chat e encomenda"]
    GRUPO["«step»<br/>ride.synced<br/>grupo no chat"] --> MSG["«step»<br/>mensagens e anexos<br/>S3 + push"]
    MSG --> ENC["«step»<br/>encomenda<br/>CONFIRMED"]
    ENC --> COLETA["«step»<br/>coleta e entrega<br/>código + palavra-chave"]
  end

  subgraph dinheiro["4. Dinheiro e ciclo"]
    PAGO["«money»<br/>PAID<br/>auditoria e cupom"] --> ESTORNO["«step»<br/>cancelamento<br/>Refund"]
    PAGO --> REPASSE["«step»<br/>viagem concluída<br/>saldo - comissão"]
    REPASSE --> PIX["«outcome»<br/>Pix registrado<br/>DRIVER_PAYOUT_SENT"]
  end

  JWT --> BUSCA
  PAG --> GRUPO
  COLETA --> PAGO
  ESTORNO --> PIX

  class U person
  class L,BUSCA,RES,ACEITE,PAG,GRUPO,MSG,ENC,COLETA,ESTORNO,REPASSE step
  class FK,KC container
  class JWT,PIX outcome
  class PAGO money
"""

DEPLOYMENT = r"""C4Deployment
  title Implantação — local, AWS, CI/CD e observabilidade

  Deployment_Node(local, "Ambiente local", "Host + Docker Compose") {
    Container(front_local, "FRONT-PWA", "Next.js", ":3000 no host")
    Container(kong_local, "Kong", "Kong 3.7", ":8000 público e :8001 local")
    Container(app_local, "Monolito", "Spring Boot", ":8080 interno")
    Container(chat_local, "Chat", "Bun + Fastify", ":3000 interno")
    ContainerDb(pg_local, "PostgreSQL + PostGIS", "Postgres 17", ":5433 → 5432")
    ContainerDb(mongo_local, "MongoDB", "Mongo 8", "interno")
    ContainerQueue(rmq_local, "RabbitMQ", "RabbitMQ 4", "painel :15672")
    ContainerDb(s3_local, "RustFS", "S3 local", ":9010 e :9001")
  }

  Deployment_Node(aws, "AWS", "EC2 + ECR + S3") {
    Container(ecr, "ECR raiji-app", "Registry", "env-sha · env-current · env-previous")

    Deployment_Node(ec2, "EC2 dev e homolog", "Docker Compose") {
      Container(kong_aws, "Kong", "Kong 3.7", ":8000 dev · :9000 homolog")
      Container(app_aws, "Monolito", "Spring Boot", "interno")
      Container(chat_aws, "Chat", "Bun + Fastify", "interno")
      ContainerDb(pg_aws, "PostgreSQL + PostGIS", "Postgres 17", "interno")
      ContainerDb(mongo_aws, "MongoDB", "Mongo 8", "interno")
      ContainerQueue(rmq_aws, "RabbitMQ", "RabbitMQ 4", "interno")
    }

    ContainerDb(s3_aws, "S3", "Object storage", "raiji-media e raiji-driver-docs")
  }

  Deployment_Node(ci, "GitHub Actions", "CI/CD") {
    Container(pipeline, "Pipeline", "YAML", "testes, build, push e deploy")
    Container(guardian, "Guardian", "YAML", "checagem a cada 10 min e rollback")
  }

  Deployment_Node(obs, "Observabilidade", "Prometheus + Grafana") {
    Container(prom, "Prometheus", "2.55", ":9090")
    Container(graf, "Grafana", "11.3", ":3300")
    Container(probe, "probe-exporter", "Go", ":9101")
  }

  System_Ext(stripe, "Stripe", "Pagamentos")
  System_Ext(fcm, "Firebase FCM", "Push")
  System_Ext(infos, "Infosimples", "CNH")
  System_Ext(brasil, "BrasilAPI", "CNPJ")
  System_Ext(resend, "Resend", "E-mail")
  System_Ext(admob, "AdMob", "SSV")

  Rel(front_local, kong_local, "BFF")
  Rel(kong_local, app_local, "/api")
  Rel(kong_local, chat_local, "/chat")
  Rel(app_local, pg_local, "JDBC")
  Rel(app_local, rmq_local, "AMQP")
  Rel(app_local, s3_local, "S3")
  Rel(chat_local, mongo_local, "Mongoose")
  Rel(chat_local, rmq_local, "AMQP")
  Rel(chat_local, s3_local, "S3")

  Rel(pipeline, ecr, "push")
  Rel(pipeline, kong_aws, "SSH e compose pull")
  Rel(guardian, ecr, "rollback")
  Rel(kong_aws, app_aws, "/api")
  Rel(kong_aws, chat_aws, "/chat")
  Rel(app_aws, pg_aws, "JDBC")
  Rel(app_aws, rmq_aws, "AMQP")
  Rel(app_aws, s3_aws, "S3")
  Rel(chat_aws, mongo_aws, "Mongoose")
  Rel(chat_aws, rmq_aws, "AMQP")

  Rel(app_aws, stripe, "cobra")
  Rel(app_aws, fcm, "push")
  Rel(app_aws, infos, "CNH")
  Rel(app_aws, brasil, "CNPJ")
  Rel(app_aws, resend, "e-mail")
  Rel(app_aws, admob, "SSV")

  Rel(prom, app_aws, "sondas")
  Rel(probe, app_aws, "sondas")
  Rel(graf, prom, "consulta")
"""

SECTIONS = [
    ("visao-contexto", "Nível 1 — Contexto", "Quem usa o Raiji e quais sistemas externos participam da solução.", CONTEXT),
    ("visao-containers", "Nível 2 — Containers", "Aplicação, dados, mensageria e donos dos dados em uma visão consolidada.", CONTAINER),
    ("visao-componentes", "Nível 3 — Componentes", "Componentes internos de cada container, agrupados por fronteira.", COMPONENTS),
    ("visao-codigo", "Nível 4 — Código", "Agregados, entidades e estados principais, sem repetir os 10 diagramas detalhados.", CODE),
    ("visao-dinamicas", "Dinâmicas", "Jornada ponta a ponta: autenticação, carona, chat, encomenda, dinheiro e repasse.", DYNAMICS),
    ("visao-implantacao", "Implantação", "Ambiente local, AWS, CI/CD, rollback e observabilidade no mesmo mapa.", DEPLOYMENT),
]


def esc(text: str) -> str:
    return html.escape(text.strip(), quote=False)


def main() -> None:
    mermaid_js = (DEST / "mermaid.min.js").read_text(encoding="utf-8")
    toc = "".join(f'<li><a href="#{anchor}">{html.escape(title)}</a></li>' for anchor, title, _, _ in SECTIONS)
    sections = []
    for anchor, title, description, source in SECTIONS:
        sections.append(f"""<section class="level-block" id="{anchor}">
  <div class="level-head"><span class="badge">{html.escape(title)}</span><h2>{html.escape(title)}</h2><p>{html.escape(description)}</p></div>
  <div class="diagram"><pre class="mermaid">{esc(source)}</pre></div>
  <details class="source"><summary>Fonte Mermaid</summary><pre>{esc(source)}</pre></details>
</section>""")

    document = f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Modelo C4 por nível — Plataforma Raiji</title>
  <style>
    :root {{ --bg:#f4f7fb; --card:#fff; --ink:#172b4d; --muted:#5e6c84; --line:#d9e2ec; --accent:#0b5cad; }}
    * {{ box-sizing:border-box; }}
    body {{ margin:0; background:var(--bg); color:var(--ink); font-family:"Segoe UI", Roboto, Helvetica, Arial, sans-serif; line-height:1.5; }}
    header {{ position:sticky; top:0; z-index:30; background:rgba(255,255,255,.96); backdrop-filter:blur(8px); border-bottom:1px solid var(--line); }}
    .bar {{ max-width:1600px; margin:0 auto; padding:10px 22px; display:flex; gap:14px; align-items:center; flex-wrap:wrap; font-size:.82rem; }}
    .bar a {{ color:var(--accent); text-decoration:none; font-weight:600; }}
    .bar button {{ border:1px solid var(--line); background:#fff; color:var(--ink); border-radius:8px; padding:5px 10px; font:inherit; cursor:pointer; }}
    .bar button:hover {{ border-color:var(--accent); color:var(--accent); }}
    main {{ max-width:1600px; margin:0 auto; padding:28px 22px 70px; }}
    .hero {{ background:linear-gradient(135deg,#083b66,#0b5cad); color:#fff; border-radius:16px; padding:30px; margin-bottom:24px; }}
    .hero h1 {{ margin:0 0 8px; font-size:clamp(1.6rem,3vw,2.4rem); }}
    .hero p {{ margin:0; max-width:1000px; color:#d8e8fb; }}
    .legend {{ display:flex; gap:14px; flex-wrap:wrap; margin-top:18px; color:#e5f0ff; font-size:.8rem; }}
    .legend span {{ display:inline-flex; align-items:center; gap:6px; }}
    .sw {{ display:inline-block; width:12px; height:12px; border-radius:3px; border:1px solid rgba(255,255,255,.5); }}
    .sw.person {{ background:#08427B; }} .sw.container {{ background:#438DD5; }} .sw.component {{ background:#85BBF0; }}
    .sw.database {{ background:#F5DA81; }} .sw.queue {{ background:#E8A87C; }} .sw.external {{ background:#8C8C8C; }}
    .toc {{ background:#fff; border:1px solid var(--line); border-radius:12px; padding:16px 20px; margin-bottom:26px; }}
    .toc h2 {{ margin:0 0 8px; font-size:.95rem; }}
    .toc ol {{ margin:0; padding-left:22px; columns:2; column-gap:34px; }}
    .toc li {{ margin:4px 0; break-inside:avoid; }}
    .toc a {{ color:var(--accent); text-decoration:none; font-size:.9rem; }}
    .level-block {{ background:#fff; border:1px solid var(--line); border-radius:14px; padding:20px 20px 22px; margin:0 0 24px; box-shadow:0 2px 10px rgba(20,40,80,.04); break-inside:avoid; }}
    .level-head h2 {{ margin:6px 0 4px; font-size:1.15rem; }}
    .level-head p {{ margin:0 0 12px; color:var(--muted); font-size:.9rem; }}
    .badge {{ display:inline-block; background:#e8f1fc; color:#0b4f9c; border:1px solid #c7ddf8; border-radius:999px; padding:2px 9px; font-size:.72rem; font-weight:700; }}
    .diagram {{ overflow:auto; }}
    pre.mermaid {{ margin:0; background:transparent; border:0; text-align:center; }}
    pre.mermaid svg {{ max-width:none !important; height:auto; }}
    .source {{ margin-top:12px; font-size:.8rem; color:var(--muted); }}
    .source summary {{ cursor:pointer; color:var(--accent); }}
    .source pre {{ background:#0f172a; color:#dbeafe; padding:14px; border-radius:10px; overflow:auto; font-size:.72rem; line-height:1.45; }}
    footer {{ max-width:1600px; margin:0 auto; padding:0 22px 30px; color:var(--muted); font-size:.84rem; }}
    @media print {{
      header, .toc, footer, .source, .bar {{ display:none; }}
      body {{ background:#fff; }}
      main {{ max-width:none; padding:0; }}
      .hero {{ background:#fff; color:#000; padding:0 0 12px; }}
      .hero p {{ color:#333; }}
      .level-block {{ border:0; box-shadow:none; padding:0; margin:0 0 16px; page-break-inside:avoid; }}
      .level-block + .level-block {{ page-break-before:always; }}
    }}
  </style>
</head>
<body id="top">
  <header><div class="bar">
    <a href="#top">↑ Topo</a>
    <a href="#visao-contexto">Contexto</a>
    <a href="#visao-containers">Containers</a>
    <a href="#visao-componentes">Componentes</a>
    <a href="#visao-codigo">Código</a>
    <a href="#visao-dinamicas">Dinâmicas</a>
    <a href="#visao-implantacao">Implantação</a>
    <a href="../Diagramas-Sequencia/Sequencias-Projeto-Completo.html">Sequências</a>
    <button id="fit-all" type="button">Ajustar todos</button>
    <button id="actual-all" type="button">100% em todos</button>
  </div></header>
  <main>
    <div class="hero">
      <h1>Modelo C4 por nível — Plataforma Raiji</h1>
      <p>Um único arquivo com <strong>um diagrama consolidado para cada nível</strong>: contexto, containers, componentes, código, dinâmicas e implantação. Não é a colagem dos 38 diagramas individuais; é a síntese de cada nível.</p>
      <div class="legend">
        <span><i class="sw person"></i>«person»</span>
        <span><i class="sw container"></i>«container»</span>
        <span><i class="sw component"></i>«component»</span>
        <span><i class="sw database"></i>«database»</span>
        <span><i class="sw queue"></i>«queue»</span>
        <span><i class="sw external"></i>«external system»</span>
      </div>
    </div>
    <div class="toc"><h2>Neste arquivo</h2><ol>{toc}</ol></div>
    {''.join(sections)}
  </main>
  <footer>Modelo C4 da plataforma Raiji · estado analisado em 29/11/2026 · 6 diagramas consolidados.</footer>

  <script>{mermaid_js}</script>
  <script>
    mermaid.initialize({{
      startOnLoad: false,
      theme: "base",
      securityLevel: "loose",
      fontFamily: "Trebuchet MS, Verdana, Arial, sans-serif",
      flowchart: {{ htmlLabels: true, useMaxWidth: false, curve: "basis" }},
      themeVariables: {{
        primaryColor: "#438DD5",
        primaryTextColor: "#FFFFFF",
        primaryBorderColor: "#2E6295",
        lineColor: "#5E6E85",
        secondaryColor: "#F5DA81",
        tertiaryColor: "#FFFFFF",
        fontSize: "14px"
      }}
    }});
    (async () => {{
      await mermaid.run({{ querySelector: ".mermaid" }});
      const svgs = [...document.querySelectorAll("svg")];
      function fitAll() {{
        for (const svg of svgs) {{
          const width = svg.viewBox && svg.viewBox.baseVal ? svg.viewBox.baseVal.width : 0;
          svg.style.maxWidth = "none";
          const box = svg.closest(".diagram");
          const available = box ? box.clientWidth - 8 : width;
          svg.style.width = width ? Math.min(width, available) + "px" : "100%";
          svg.style.height = "auto";
        }}
      }}
      function actualAll() {{
        for (const svg of svgs) {{
          const width = svg.viewBox && svg.viewBox.baseVal ? svg.viewBox.baseVal.width : 0;
          svg.style.maxWidth = "none";
          svg.style.width = width ? width + "px" : "auto";
          svg.style.height = "auto";
        }}
      }}
      document.getElementById("fit-all").onclick = fitAll;
      document.getElementById("actual-all").onclick = actualAll;
      fitAll();
    }})().catch((error) => {{
      console.error("Falha ao renderizar o modelo C4:", error);
    }});
  </script>
</body>
</html>
"""
    OUT.write_text(document, encoding="utf-8")
    print(f"ok {OUT} ({OUT.stat().st_size / 1024 / 1024:.2f} MB)")


if __name__ == "__main__":
    main()
