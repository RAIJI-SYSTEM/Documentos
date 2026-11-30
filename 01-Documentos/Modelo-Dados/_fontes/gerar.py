#!/usr/bin/env python3
"""Gera o documento do modelo ER completo a partir dos quatro recortes.

- modelo-er-completo.mmd: visão integrada com todas as entidades e relações;
- er-postgres-caronas-dinheiro.mmd: detalhamento com colunas;
- er-postgres-empresas-entregas.mmd: detalhamento com colunas;
- er-mongodb-keycloak-s3.mmd: MongoDB, Keycloak e S3.
"""
from __future__ import annotations

import html
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEST = HERE.parent
HTML_OUT = DEST / "Modelo-ER-Completo.html"

SOURCES = [
    (
        "visao-integrada",
        "Visão integrada",
        "Todas as entidades e relações, com chaves e vínculos entre stores.",
        "modelo-er-completo.mmd",
    ),
    (
        "pg-caronas",
        "PostgreSQL — Caronas e dinheiro",
        "Caronas, reservas, bagagem, intenções, notificações, repasses, cupons e push.",
        "er-postgres-caronas-dinheiro.mmd",
    ),
    (
        "pg-entregas",
        "PostgreSQL — Empresas, entregas, mural e frete",
        "Empresas, membros, CNH, encomendas, fretes, mural e ofertas.",
        "er-postgres-empresas-entregas.mmd",
    ),
    (
        "mongo-kc",
        "MongoDB + Keycloak + S3",
        "Conversas, mensagens, anexos, identidade e objetos de mídia.",
        "er-mongodb-keycloak-s3.mmd",
    ),
]

DATA = [
    ("Keycloak", "KC_REALM", "id", "realm raiji"),
    ("Keycloak", "KC_CLIENT", "id", "raiji-api público e raiji-admin confidencial"),
    ("Keycloak", "KC_ROLE", "id", "PF, PJ, DRIVER, PASSENGER, admin, chat-admin"),
    ("Keycloak", "KC_USER", "id (sub)", "identidade central usada por todos os serviços"),
    ("Keycloak", "KC_USER_ROLE", "user_id + role_id", "associação N:N de roles"),
    ("Lógica", "APP_USER", "sub", "entidade ponte para o sub do Keycloak"),
    ("PostgreSQL", "VEHICLE", "id", "veículo do motorista"),
    ("PostgreSQL", "USER_BUSINESS_PROFILE", "sub", "telefone e foto do perfil"),
    ("PostgreSQL", "DRIVER_APPLICATION", "id", "pedido de CNH e decisão"),
    ("PostgreSQL", "COMPANY", "id", "empresa PJ validada por CNPJ"),
    ("PostgreSQL", "COMPANY_MEMBER", "id", "membros e convites da empresa"),
    ("PostgreSQL", "RIDE", "id", "carona publicada"),
    ("PostgreSQL", "RIDE_PASSENGER", "id", "reserva, pagamento e repasse da vaga"),
    ("PostgreSQL", "BAGGAGE", "id", "bagagem declarada na reserva"),
    ("PostgreSQL", "RIDE_INTENT", "id", "intenção de passageiro ou motorista"),
    ("PostgreSQL", "NOTIFICATION", "id", "caixa de entrada e referência polimórfica"),
    ("PostgreSQL", "AUDIT_LOG", "id", "trilha de estorno e ações"),
    ("PostgreSQL", "DELIVERY", "id", "encomenda em uma carona"),
    ("PostgreSQL", "FREIGHT_REQUEST", "id", "frete direto ou público de empresa"),
    ("PostgreSQL", "FREIGHT_OFFER", "id", "oferta de motorista para frete"),
    ("PostgreSQL", "BOARD_REQUEST", "id", "pedido do mural da região"),
    ("PostgreSQL", "BOARD_OFFER", "id", "oferta de motorista no mural"),
    ("PostgreSQL", "DRIVER_PAYOUT", "id", "repasse Pix registrado"),
    ("PostgreSQL", "DRIVER_PIX_KEY", "driver_sub", "chave Pix do motorista"),
    ("PostgreSQL", "PUSH_DEVICE", "token", "aparelho e token FCM"),
    ("PostgreSQL", "COUPON", "id", "cupons WELCOME, ADS e ADMIN"),
    ("PostgreSQL", "REWARD_PROGRESS", "user_sub", "pontos e missão de anúncios"),
    ("PostgreSQL", "REWARD_AD_CREDIT", "transaction_id", "anúncio creditado de forma idempotente"),
    ("MongoDB", "MGO_USER", "id", "espelho do usuário do Keycloak"),
    ("MongoDB", "MGO_CONVERSATION", "id", "conversa direta ou grupo"),
    ("MongoDB", "MGO_CONVERSATION_MEMBER", "id", "membro, papel e lastReadAt"),
    ("MongoDB", "MGO_GROUP", "id", "nome e criador do grupo"),
    ("MongoDB", "MGO_MESSAGE", "id", "mensagem e anexos embutidos"),
    ("MongoDB", "MGO_MESSAGE_ATTACHMENT", "id", "anexo embutido na mensagem"),
    ("MongoDB", "MGO_PENDING_ATTACHMENT", "id", "upload pendente com TTL"),
    ("S3", "S3_OBJECT", "bucket + key", "objeto de mídia ou foto de CNH"),
]


def main() -> None:
    mermaid_js = (DEST.parent / "Modelo-C4-Mermaid" / "mermaid.min.js").read_text(encoding="utf-8")
    sections = []
    toc = []
    for slug, title, description, filename in SOURCES:
        source = (DEST / filename).read_text(encoding="utf-8").strip()
        toc.append(f'<li><a href="#{slug}">{html.escape(title)}</a></li>')
        sections.append(f"""<section class="card" id="{slug}">
  <h2>{html.escape(title)}</h2>
  <p>{html.escape(description)}</p>
  <div class="diagram"><pre class="mermaid">{html.escape(source)}</pre></div>
  <details class="source"><summary>Fonte Mermaid — {html.escape(filename)}</summary><pre>{html.escape(source)}</pre></details>
</section>""")

    rows = "".join(
        f"<tr><td>{html.escape(store)}</td><td><code>{html.escape(entity)}</code></td><td>{html.escape(key)}</td><td>{html.escape(note)}</td></tr>"
        for store, entity, key, note in DATA
    )

    document = f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Modelo ER completo — Plataforma Raiji</title>
  <style>
    :root {{ --bg:#f4f7fb; --card:#fff; --ink:#172b4d; --muted:#5e6c84; --line:#d9e2ec; --accent:#0b5cad; }}
    * {{ box-sizing:border-box; }}
    body {{ margin:0; background:var(--bg); color:var(--ink); font-family:"Segoe UI", Roboto, Helvetica, Arial, sans-serif; line-height:1.5; }}
    header {{ position:sticky; top:0; z-index:30; background:rgba(255,255,255,.96); backdrop-filter:blur(8px); border-bottom:1px solid var(--line); }}
    .bar {{ max-width:1600px; margin:0 auto; padding:10px 22px; display:flex; gap:12px; align-items:center; flex-wrap:wrap; font-size:.82rem; }}
    .bar a {{ color:var(--accent); text-decoration:none; font-weight:600; }}
    .bar button {{ border:1px solid var(--line); background:#fff; color:var(--ink); border-radius:8px; padding:5px 10px; font:inherit; cursor:pointer; }}
    main {{ max-width:1600px; margin:0 auto; padding:28px 22px 70px; }}
    .hero {{ background:linear-gradient(135deg,#083b66,#0b5cad); color:#fff; border-radius:16px; padding:30px; margin-bottom:24px; }}
    .hero h1 {{ margin:0 0 8px; font-size:clamp(1.6rem,3vw,2.4rem); }}
    .hero p {{ margin:0; max-width:1050px; color:#d8e8fb; }}
    .stats {{ display:flex; gap:10px; flex-wrap:wrap; margin-top:16px; }}
    .stats span {{ background:rgba(255,255,255,.14); border:1px solid rgba(255,255,255,.25); padding:4px 10px; border-radius:999px; font-size:.8rem; }}
    .toc {{ background:#fff; border:1px solid var(--line); border-radius:12px; padding:16px 20px; margin-bottom:24px; }}
    .toc h2 {{ margin:0 0 8px; font-size:.95rem; }}
    .toc ol {{ margin:0; padding-left:22px; columns:2; column-gap:34px; }}
    .toc li {{ margin:4px 0; break-inside:avoid; }}
    .toc a {{ color:var(--accent); text-decoration:none; font-size:.9rem; }}
    .card {{ background:#fff; border:1px solid var(--line); border-radius:14px; padding:20px; margin:0 0 24px; box-shadow:0 2px 10px rgba(20,40,80,.04); }}
    .card h2 {{ margin:0 0 8px; font-size:1.15rem; }}
    .card p {{ color:var(--muted); margin:0 0 12px; font-size:.9rem; }}
    .note {{ background:#fff8e6; border:1px solid #f0d58c; border-radius:10px; padding:10px 14px; font-size:.84rem; color:#5f4b12; margin-bottom:14px; }}
    .legend {{ display:flex; gap:16px; flex-wrap:wrap; font-size:.8rem; color:var(--muted); margin-bottom:12px; }}
    .legend b {{ color:var(--ink); }}
    .diagram {{ overflow:auto; }}
    pre.mermaid {{ margin:0; background:transparent; border:0; text-align:center; }}
    pre.mermaid svg {{ max-width:none !important; height:auto; }}
    table {{ width:100%; border-collapse:collapse; font-size:.84rem; }}
    th,td {{ text-align:left; padding:9px 10px; border-bottom:1px solid var(--line); vertical-align:top; }}
    th {{ background:#f1f6fd; color:#0b4f9c; }}
    td code {{ font-size:.8rem; }}
    .source {{ margin-top:12px; font-size:.8rem; color:var(--muted); }}
    .source summary {{ cursor:pointer; color:var(--accent); }}
    .source pre {{ background:#0f172a; color:#dbeafe; padding:14px; border-radius:10px; overflow:auto; font-size:.72rem; line-height:1.45; }}
    footer {{ max-width:1600px; margin:0 auto; padding:0 22px 30px; color:var(--muted); font-size:.84rem; }}
    @media print {{
      header, .source, .bar {{ display:none; }}
      body {{ background:#fff; }}
      main {{ max-width:none; padding:0; }}
      .hero {{ background:#fff; color:#000; padding:0 0 12px; }}
      .hero p {{ color:#333; }}
      .card {{ border:0; box-shadow:none; padding:0; page-break-inside:avoid; }}
      .card + .card {{ page-break-before:always; }}
    }}
  </style>
</head>
<body id="top">
  <header><div class="bar">
    <a href="#top">↑ Topo</a>
    <a href="../Modelo-C4-Mermaid/C4-Por-Nivel.html">C4 por nível</a>
    <a href="../Diagramas-Sequencia/Sequencias-Projeto-Completo.html">Sequências</a>
    <button id="fit" type="button">Ajustar</button>
    <button id="actual" type="button">100%</button>
  </div></header>
  <main>
    <div class="hero">
      <h1>Modelo ER completo — Plataforma Raiji</h1>
      <p>Modelo de dados do estado atual: PostgreSQL, MongoDB, Keycloak, S3 e a entidade lógica APP_USER. A visão integrada mostra todas as entidades e relações; os detalhamentos mostram as colunas por store.</p>
      <div class="stats">
        <span>22 tabelas PostgreSQL</span>
        <span>7 coleções MongoDB</span>
        <span>5 entidades Keycloak</span>
        <span>1 objeto S3</span>
        <span>1 entidade lógica</span>
        <span>4 visões ER</span>
      </div>
    </div>
    <div class="toc"><h2>Neste documento</h2><ol>{''.join(toc)}</ol></div>
    <div class="note">Tabelas que herdam <code>AuditableEntity</code> também têm <code>created_by</code>, <code>created_at</code>, <code>updated_by</code>, <code>updated_at</code>, <code>deleted_at</code> e <code>version</code>. Essas colunas foram omitidas dos detalhamentos para manter a leitura; as chaves e os campos de negócio estão completos.</div>
    <div class="legend">
      <span><b>PK</b> chave primária</span>
      <span><b>FK</b> chave estrangeira</span>
      <span><b>UK</b> chave única</span>
      <span><b>lógico</b> sem FK física</span>
    </div>
    {''.join(sections)}
    <section class="card" id="dicionario">
      <h2>Dicionário de entidades</h2>
      <p>Chaves principais e papel de cada entidade.</p>
      <table><thead><tr><th>Store</th><th>Entidade</th><th>Chave</th><th>Papel</th></tr></thead><tbody>{rows}</tbody></table>
    </section>
  </main>
  <footer>Modelo de dados da plataforma Raiji · branch test/entrega-final · commits 1c6184d (monólito), 46bd31c (chat) e d014128 (front) · 30/11/2026.</footer>
  <script>{mermaid_js}</script>
  <script>
    mermaid.initialize({{ startOnLoad:false, theme:"default", securityLevel:"loose", er:{{ useMaxWidth:false }} }});
    (async () => {{
      await mermaid.run({{ querySelector: ".mermaid" }});
      const svgs = [...document.querySelectorAll(".diagram svg")];
      function actual() {{
        for (const svg of svgs) {{
          const width = svg.viewBox && svg.viewBox.baseVal ? svg.viewBox.baseVal.width : 0;
          svg.style.maxWidth = "none";
          svg.style.width = width ? width + "px" : "auto";
          svg.style.height = "auto";
        }}
      }}
      function fit() {{
        for (const svg of svgs) {{
          const box = svg.closest(".diagram");
          const width = svg.viewBox && svg.viewBox.baseVal ? svg.viewBox.baseVal.width : 0;
          const available = box ? box.clientWidth - 8 : width;
          svg.style.maxWidth = "none";
          svg.style.width = width ? Math.min(width, available) + "px" : "100%";
          svg.style.height = "auto";
        }}
      }}
      document.getElementById("fit").onclick = fit;
      document.getElementById("actual").onclick = actual;
      for (const svg of svgs) {{
        const width = svg.viewBox && svg.viewBox.baseVal ? svg.viewBox.baseVal.width : 0;
        svg.style.maxWidth = "none";
        svg.style.width = Math.min(width || 1800, 1800) + "px";
        svg.style.height = "auto";
      }}
    }})().catch((error) => console.error("Falha ao renderizar o ER:", error));
  </script>
</body>
</html>
"""
    HTML_OUT.write_text(document, encoding="utf-8")
    print(f"ok {HTML_OUT} ({HTML_OUT.stat().st_size / 1024 / 1024:.2f} MB)")


if __name__ == "__main__":
    main()
