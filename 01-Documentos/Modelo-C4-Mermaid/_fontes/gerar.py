#!/usr/bin/env python3
"""Gera a versão Mermaid JS de todos os diagramas C4.

Cada diagrama ganha:
- um arquivo .mmd (fonte Mermaid);
- uma página .html standalone que renderiza com mermaid.min.js local;
- um índice navegável e uma página com todos os diagramas.
"""
from __future__ import annotations

import html
import json
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEST = HERE.parent
DOCS = DEST.parent
SRC = DOCS / "Modelo-C4" / "_fontes" / "mermaid"
DRAWIO = DOCS / "Modelo-C4"

LEVELS = {
    "C4-Nivel-1": ("01-contexto", "Nível 1 — Contexto"),
    "C4-Nivel-2": ("02-containers", "Nível 2 — Containers"),
    "C4-Nivel-3": ("03-componentes", "Nível 3 — Componentes"),
    "C4-Nivel-4": ("04-codigo", "Nível 4 — Código"),
    "C4-Dinamica": ("05-dinamicas", "Dinâmicas"),
    "C4-Implantacao": ("06-implantacao", "Implantação"),
}

ORDER = {stem: index for index, stem in enumerate([
    "C4-Nivel-1-Contexto-Sistema",
    "C4-Nivel-2-Containers-Aplicacao",
    "C4-Nivel-2-Containers-Dados-Eventos",
    "C4-Nivel-3-Componentes-Front-PWA-BFF",
    "C4-Nivel-3-Componentes-Kong-Gateway",
    "C4-Nivel-3-Componentes-Monolito-Modulos",
    "C4-Nivel-3-Componentes-Monolito-Caronas",
    "C4-Nivel-3-Componentes-Monolito-Usuarios-Empresas-CNH",
    "C4-Nivel-3-Componentes-Monolito-Entregas-Mural-Frete",
    "C4-Nivel-3-Componentes-Monolito-Pagamentos-Estornos",
    "C4-Nivel-3-Componentes-Monolito-Repasses-Recompensas",
    "C4-Nivel-3-Componentes-Monolito-Notificacoes-Push",
    "C4-Nivel-3-Componentes-Chat",
    "C4-Nivel-3-Componentes-Keycloak-Listener",
    "C4-Nivel-4-Codigo-Dominio-Carona",
    "C4-Nivel-4-Codigo-Dominio-Encomenda-Frete-Mural",
    "C4-Nivel-4-Codigo-Dominio-Usuario-Empresa-CNH",
    "C4-Nivel-4-Codigo-Dominio-Chat",
    "C4-Nivel-4-Codigo-Dominio-Pagamento-Repasse",
    "C4-Nivel-4-Codigo-Banco-Relacoes-Caronas-Dinheiro",
    "C4-Nivel-4-Codigo-Banco-Relacoes-Entregas-Usuarios",
    "C4-Nivel-4-Codigo-Estados-Carona-Pagamento",
    "C4-Nivel-4-Codigo-Estados-Encomenda-Mural-Frete",
    "C4-Nivel-4-Codigo-Estados-Usuario-CNH-Empresa",
    "C4-Dinamica-01-Login-OIDC-PKCE",
    "C4-Dinamica-02-Busca-Reserva-Aceite-Pagamento",
    "C4-Dinamica-03-Ciclo-Carona-Grupo-Chat-Push",
    "C4-Dinamica-04-Encomenda-em-Carona",
    "C4-Dinamica-05-Mural-da-Regiao",
    "C4-Dinamica-06-Frete-Empresa",
    "C4-Dinamica-07-Chat-Anexos-S3-Push",
    "C4-Dinamica-08-CNH-Empresa-Roles",
    "C4-Dinamica-09-Estorno-Repasse",
    "C4-Dinamica-10-Exclusao-Usuario",
    "C4-Implantacao-01-Local-Docker",
    "C4-Implantacao-02-AWS-EC2-ECR",
    "C4-Implantacao-03-CICD-Guardian",
    "C4-Implantacao-04-Observabilidade",
])}


def level_for(stem: str) -> tuple[str, str]:
    for prefix, value in LEVELS.items():
        if stem.startswith(prefix):
            return value
    raise SystemExit(f"sem nível para {stem}")


def titles_from_drawio() -> dict[str, str]:
    titles: dict[str, str] = {}
    for path in DRAWIO.rglob("*.drawio"):
        try:
            root = ET.parse(path).getroot()
            diagram = root.find("diagram")
            if diagram is not None and diagram.get("name"):
                titles[path.stem] = diagram.get("name", path.stem)
        except Exception:
            pass
    return titles


def esc(text: str) -> str:
    return html.escape(text.strip(), quote=False)


def render_page(stem: str, title: str, level_folder: str, level_label: str, source: str) -> str:
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{html.escape(title)} — modelo C4 da plataforma Raiji">
  <title>{html.escape(title)} · Raiji</title>
  <script src="mermaid.min.js"></script>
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
  </script>
  <style>
    :root {{ --bg:#f4f7fb; --card:#ffffff; --ink:#172b4d; --muted:#5e6c84; --line:#d9e2ec; --accent:#0b5cad; }}
    * {{ box-sizing: border-box; }}
    body {{ margin:0; background:var(--bg); color:var(--ink); font-family:"Segoe UI", Roboto, Helvetica, Arial, sans-serif; line-height:1.5; }}
    header {{ position:sticky; top:0; z-index:10; background:rgba(255,255,255,.94); backdrop-filter:blur(8px); border-bottom:1px solid var(--line); }}
    .bar {{ max-width:1500px; margin:0 auto; padding:12px 22px; display:flex; gap:14px; align-items:center; flex-wrap:wrap; }}
    .bar a {{ color:var(--accent); text-decoration:none; font-weight:600; }}
    .bar a:hover {{ text-decoration:underline; }}
    .badge {{ background:#e8f1fc; color:#0b4f9c; border:1px solid #c7ddf8; padding:4px 10px; border-radius:999px; font-size:.8rem; font-weight:700; }}
    main {{ max-width:1500px; margin:0 auto; padding:28px 22px 60px; }}
    h1 {{ font-size:clamp(1.35rem, 2.3vw, 2rem); margin:.4rem 0 .3rem; }}
    .meta {{ color:var(--muted); margin:0 0 22px; font-size:.92rem; }}
    .meta a {{ color:var(--accent); }}
    .diagram {{ background:var(--card); border:1px solid var(--line); border-radius:14px; padding:22px; overflow:auto; box-shadow:0 2px 10px rgba(20,40,80,.05); }}
    .tools {{ display:flex; gap:8px; align-items:center; flex-wrap:wrap; margin:0 0 10px; }}
    .tools button {{ border:1px solid var(--line); background:#fff; color:var(--ink); border-radius:8px; padding:6px 11px; font:inherit; font-size:.82rem; cursor:pointer; }}
    .tools button:hover {{ border-color:var(--accent); color:var(--accent); }}
    #zoom-label {{ color:var(--muted); font-size:.8rem; min-width:64px; }}
    pre.mermaid {{ margin:0; background:transparent; border:0; text-align:center; min-height:160px; }}
    pre.mermaid svg {{ max-width:none !important; height:auto; }}
    footer {{ max-width:1500px; margin:0 auto; padding:0 22px 30px; color:var(--muted); font-size:.85rem; }}
    @media print {{
      header, footer, .meta {{ display:none; }}
      body {{ background:#fff; }}
      main {{ padding:0; }}
      .diagram {{ border:0; box-shadow:none; padding:0; }}
    }}
  </style>
</head>
<body>
  <header>
    <div class="bar">
      <a href="../index.html">← Índice</a>
      <span class="badge">{html.escape(level_label)}</span>
      <a href="{stem}.mmd" download>Baixar .mmd</a>
      <a href="../../Modelo-C4/{level_folder}/{stem}.drawio">Versão draw.io</a>
    </div>
  </header>
  <main>
    <h1>{html.escape(title)}</h1>
    <p class="meta">Fonte Mermaid: <a href="{stem}.mmd">{stem}.mmd</a> · renderizado com Mermaid JS</p>
    <div class="tools">
      <button id="fit" type="button">Ajustar</button>
      <button id="actual" type="button">100%</button>
      <button id="zoom-out" type="button" aria-label="Diminuir zoom">−</button>
      <button id="zoom-in" type="button" aria-label="Aumentar zoom">+</button>
      <span id="zoom-label">Ajustado</span>
    </div>
    <div class="diagram">
      <pre class="mermaid">{esc(source)}</pre>
    </div>
  </main>
  <footer>Modelo C4 da plataforma Raiji · estado analisado em 29/11/2026.</footer>
  <script>
    (async () => {{
      await mermaid.run({{ querySelector: ".mermaid" }});
      const svg = document.querySelector(".diagram svg");
      const box = document.querySelector(".diagram");
      if (!svg || !box) return;
      const vb = svg.viewBox.baseVal;
      const naturalW = vb && vb.width ? vb.width : svg.getBoundingClientRect().width;
      let fit = naturalW <= 3500;
      let zoom = 1;
      const label = document.getElementById("zoom-label");
      function apply() {{
        svg.style.maxWidth = "none";
        svg.style.width = fit
          ? Math.min(naturalW, Math.max(320, box.clientWidth - 44)) + "px"
          : (naturalW * zoom) + "px";
        svg.style.height = "auto";
        label.textContent = fit ? "Ajustado" : Math.round(zoom * 100) + "%";
      }}
      document.getElementById("fit").onclick = () => {{ fit = true; apply(); }};
      document.getElementById("actual").onclick = () => {{ fit = false; zoom = 1; apply(); }};
      document.getElementById("zoom-in").onclick = () => {{ fit = false; zoom = Math.min(3, zoom + 0.25); apply(); }};
      document.getElementById("zoom-out").onclick = () => {{ fit = false; zoom = Math.max(0.25, zoom - 0.25); apply(); }};
      apply();
    }})();
  </script>
</body>
</html>
"""


def render_index(items: list[dict]) -> str:
    groups: dict[str, list[dict]] = {}
    for item in items:
        groups.setdefault(item["level_label"], []).append(item)
    cards = []
    for label, entries in groups.items():
        cards.append(f'<section class="group"><h2>{html.escape(label)}</h2><div class="grid">')
        for item in entries:
            cards.append(
                f"""<article class="card" data-search="{html.escape((item['title'] + ' ' + item['stem']).lower())}">
  <span class="badge">{html.escape(item['level_label'])}</span>
  <h3>{html.escape(item['title'])}</h3>
  <p class="file">{html.escape(item['stem'])}</p>
  <div class="links">
    <a class="primary" href="{item['level']}/{item['stem']}.html">Abrir diagrama</a>
    <a href="{item['level']}/{item['stem']}.mmd" download>.mmd</a>
    <a href="../Modelo-C4/{item['level']}/{item['stem']}.drawio">.drawio</a>
  </div>
</article>"""
            )
        cards.append("</div></section>")
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Modelo C4 — Mermaid JS · Raiji</title>
  <style>
    :root {{ --bg:#f4f7fb; --card:#fff; --ink:#172b4d; --muted:#5e6c84; --line:#d9e2ec; --accent:#0b5cad; }}
    * {{ box-sizing:border-box; }}
    body {{ margin:0; background:var(--bg); color:var(--ink); font-family:"Segoe UI", Roboto, Helvetica, Arial, sans-serif; line-height:1.5; }}
    header {{ background:linear-gradient(135deg,#083b66,#0b5cad); color:#fff; padding:42px 22px 34px; }}
    .wrap {{ max-width:1400px; margin:0 auto; }}
    header h1 {{ margin:0 0 8px; font-size:clamp(1.6rem, 3vw, 2.4rem); }}
    header p {{ margin:0; max-width:900px; color:#d8e8fb; }}
    .stats {{ display:flex; gap:10px; flex-wrap:wrap; margin-top:18px; }}
    .stats span {{ background:rgba(255,255,255,.14); border:1px solid rgba(255,255,255,.25); padding:5px 11px; border-radius:999px; font-size:.82rem; }}
    .legend {{ display:flex; gap:12px; flex-wrap:wrap; margin-top:14px; color:#e5f0ff; font-size:.8rem; }}
    .legend span {{ display:inline-flex; align-items:center; gap:6px; }}
    .sw {{ display:inline-block; width:12px; height:12px; border-radius:3px; border:1px solid rgba(255,255,255,.5); }}
    .sw.person {{ background:#08427B; }}
    .sw.system {{ background:#1168BD; }}
    .sw.container {{ background:#438DD5; }}
    .sw.component {{ background:#85BBF0; }}
    .sw.database {{ background:#F5DA81; }}
    .sw.queue {{ background:#E8A87C; }}
    .sw.external {{ background:#8C8C8C; }}
    main {{ max-width:1400px; margin:0 auto; padding:26px 22px 60px; }}
    .toolbar {{ display:flex; gap:12px; align-items:center; justify-content:space-between; flex-wrap:wrap; margin-bottom:18px; }}
    input {{ width:min(440px,100%); padding:11px 14px; border:1px solid var(--line); border-radius:10px; font:inherit; background:#fff; }}
    .toolbar a {{ color:var(--accent); font-weight:700; text-decoration:none; }}
    .group {{ margin:26px 0 34px; }}
    .group h2 {{ font-size:1.15rem; margin:0 0 14px; padding-bottom:8px; border-bottom:1px solid var(--line); }}
    .grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(290px,1fr)); gap:14px; }}
    .card {{ background:var(--card); border:1px solid var(--line); border-radius:13px; padding:16px; box-shadow:0 2px 8px rgba(20,40,80,.04); display:flex; flex-direction:column; }}
    .card h3 {{ margin:10px 0 4px; font-size:1rem; line-height:1.35; }}
    .file {{ color:var(--muted); font-family:ui-monospace, SFMono-Regular, Menlo, monospace; font-size:.76rem; margin:0 0 14px; word-break:break-all; }}
    .badge {{ align-self:flex-start; background:#e8f1fc; color:#0b4f9c; border:1px solid #c7ddf8; padding:3px 9px; border-radius:999px; font-size:.72rem; font-weight:700; }}
    .links {{ display:flex; gap:12px; flex-wrap:wrap; margin-top:auto; font-size:.85rem; }}
    .links a {{ color:var(--accent); text-decoration:none; }}
    .links a:hover {{ text-decoration:underline; }}
    .links .primary {{ font-weight:700; }}
    .leveldocs {{ display:flex; gap:10px; flex-wrap:wrap; align-items:center; background:#fff; border:1px solid var(--line); border-radius:12px; padding:12px 14px; margin:0 0 22px; font-size:.86rem; }}
    .leveldocs strong {{ color:var(--ink); }}
    .leveldocs a {{ color:var(--accent); text-decoration:none; padding:3px 8px; border-radius:7px; background:#f1f6fd; }}
    .leveldocs a:hover {{ text-decoration:underline; }}
    .empty {{ display:none; color:var(--muted); padding:30px 0; }}
    footer {{ max-width:1400px; margin:0 auto; padding:0 22px 34px; color:var(--muted); font-size:.84rem; }}
  </style>
</head>
<body>
  <header><div class="wrap">
    <h1>Modelo C4 — versão Mermaid JS</h1>
    <p>38 diagramas da plataforma Raiji em Mermaid, com uma página independente para cada um. As fontes <code>.mmd</code> e as versões draw.io também estão disponíveis.</p>
    <div class="stats"><span>38 diagramas</span><span>1 contexto</span><span>2 containers</span><span>11 componentes</span><span>10 código</span><span>10 dinâmicas</span><span>4 implantação</span></div>
    <div class="legend">
      <span><i class="sw person"></i>«person»</span>
      <span><i class="sw system"></i>«system»</span>
      <span><i class="sw container"></i>«container»</span>
      <span><i class="sw component"></i>«component»</span>
      <span><i class="sw database"></i>«database»</span>
      <span><i class="sw queue"></i>«queue»</span>
      <span><i class="sw external"></i>«external system»</span>
    </div>
  </div></header>
  <main>
    <div class="toolbar">
      <input id="q" type="search" placeholder="Filtrar por título ou arquivo..." aria-label="Filtrar diagramas">
      <div style="display:flex;gap:16px;flex-wrap:wrap;">
        <a href="C4-Por-Nivel.html">Arquivo único por nível →</a>
        <a href="todos.html">Galeria de diagramas individuais →</a>
      </div>
    </div>
    <div class="leveldocs">
      <strong>Documentos completos por nível:</strong>
      <a href="por-nivel/C4-Nivel-1-Contexto-Completo.html">Contexto</a>
      <a href="por-nivel/C4-Nivel-2-Containers-Completo.html">Containers</a>
      <a href="por-nivel/C4-Nivel-3-Componentes-Completo.html">Componentes</a>
      <a href="por-nivel/C4-Nivel-4-Codigo-Completo.html">Código</a>
      <a href="por-nivel/C4-Dinamicas-Completo.html">Dinâmicas</a>
      <a href="por-nivel/C4-Implantacao-Completo.html">Implantação</a>
    </div>
    {''.join(cards)}
    <p class="empty" id="empty">Nenhum diagrama encontrado.</p>
  </main>
  <footer>Fontes Mermaid em <code>_fontes/mermaid</code>. Versões draw.io em <code>../Modelo-C4</code>. Estado analisado em 29/11/2026.</footer>
  <script>
    const q = document.getElementById('q');
    const cards = [...document.querySelectorAll('.card')];
    const groups = [...document.querySelectorAll('.group')];
    const empty = document.getElementById('empty');
    function filter() {{
      const term = q.value.trim().toLowerCase();
      let visible = 0;
      for (const card of cards) {{
        const ok = !term || card.dataset.search.includes(term);
        card.style.display = ok ? '' : 'none';
        if (ok) visible++;
      }}
      for (const group of groups) {{
        group.style.display = [...group.querySelectorAll('.card')].some(c => c.style.display !== 'none') ? '' : 'none';
      }}
      empty.style.display = visible ? 'none' : 'block';
    }}
    q.addEventListener('input', filter);
  </script>
</body>
</html>
"""


def render_all(items: list[dict], sources: dict[str, str]) -> str:
    sections = []
    for item in items:
        sections.append(
            f"""<section class="diagram" id="{item['stem']}">
  <div class="head"><span class="badge">{html.escape(item['level_label'])}</span><h2>{html.escape(item['title'])}</h2></div>
  <p class="meta"><a href="{item['level']}/{item['stem']}.html">Página individual</a> · <a href="{item['level']}/{item['stem']}.mmd" download>.mmd</a> · <a href="../Modelo-C4/{item['level']}/{item['stem']}.drawio">draw.io</a></p>
  <pre class="mermaid">{esc(sources[item['stem']])}</pre>
</section>"""
        )
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Todos os diagramas — Mermaid JS · Raiji</title>
  <script src="mermaid.min.js"></script>
  <script>
    mermaid.initialize({{ startOnLoad:true, theme:"base", securityLevel:"loose",
      fontFamily:"Trebuchet MS, Verdana, Arial, sans-serif",
      flowchart:{{ htmlLabels:true, useMaxWidth:false, curve:"basis" }},
      themeVariables:{{ primaryColor:"#438DD5", primaryTextColor:"#FFFFFF", primaryBorderColor:"#2E6295", lineColor:"#5E6E85", secondaryColor:"#F5DA81", tertiaryColor:"#FFFFFF", fontSize:"14px" }} }});
  </script>
  <style>
    :root {{ --bg:#f4f7fb; --card:#fff; --ink:#172b4d; --muted:#5e6c84; --line:#d9e2ec; --accent:#0b5cad; }}
    * {{ box-sizing:border-box; }}
    body {{ margin:0; background:var(--bg); color:var(--ink); font-family:"Segoe UI", Roboto, Helvetica, Arial, sans-serif; line-height:1.5; }}
    header {{ position:sticky; top:0; z-index:10; background:rgba(255,255,255,.95); border-bottom:1px solid var(--line); padding:12px 22px; }}
    header a {{ color:var(--accent); text-decoration:none; font-weight:700; }}
    main {{ max-width:1600px; margin:0 auto; padding:24px 22px 60px; }}
    .diagram {{ background:var(--card); border:1px solid var(--line); border-radius:14px; padding:22px; margin:0 0 22px; overflow:auto; }}
    .head {{ display:flex; align-items:center; gap:12px; flex-wrap:wrap; }}
    h2 {{ margin:0; font-size:1.05rem; }}
    .meta {{ color:var(--muted); font-size:.82rem; margin:4px 0 14px; }}
    .meta a {{ color:var(--accent); }}
    .badge {{ background:#e8f1fc; color:#0b4f9c; border:1px solid #c7ddf8; padding:3px 9px; border-radius:999px; font-size:.72rem; font-weight:700; }}
    pre.mermaid {{ margin:0; background:transparent; border:0; text-align:center; }}
    pre.mermaid svg {{ max-width:none !important; height:auto; }}
    footer {{ max-width:1600px; margin:0 auto; padding:0 22px 30px; color:var(--muted); font-size:.84rem; }}
  </style>
</head>
<body>
  <header><a href="index.html">← Índice</a></header>
  <main>
    {''.join(sections)}
  </main>
  <footer>Modelo C4 da plataforma Raiji · 38 diagramas em Mermaid JS.</footer>
</body>
</html>
"""


def main() -> None:
    titles = titles_from_drawio()
    mmds = sorted(SRC.glob("*.mmd"), key=lambda p: (level_for(p.stem)[0], p.stem))
    if len(mmds) != 38:
        print(f"aviso: {len(mmds)} fontes encontradas")
    items: list[dict] = []
    sources: dict[str, str] = {}
    copied: set[str] = set()
    for mmd in mmds:
        stem = mmd.stem
        title = titles.get(stem, stem)
        level, level_label = level_for(stem)
        target_dir = DEST / level
        target_dir.mkdir(parents=True, exist_ok=True)
        if level not in copied:
            shutil.copy2(DEST / "mermaid.min.js", target_dir / "mermaid.min.js")
            copied.add(level)
        source = mmd.read_text(encoding="utf-8")
        sources[stem] = source
        (target_dir / f"{stem}.mmd").write_text(source, encoding="utf-8")
        (target_dir / f"{stem}.html").write_text(
            render_page(stem, title, level, level_label, source), encoding="utf-8"
        )
        items.append(
            {
                "stem": stem,
                "title": title,
                "level": level,
                "level_label": level_label,
                "mmd": f"{level}/{stem}.mmd",
                "html": f"{level}/{stem}.html",
                "drawio": f"../Modelo-C4/{level}/{stem}.drawio",
            }
        )

    items.sort(key=lambda item: ORDER.get(item["stem"], 999))
    (DEST / "index.html").write_text(render_index(items), encoding="utf-8")
    (DEST / "todos.html").write_text(render_all(items, sources), encoding="utf-8")
    (DEST / "manifest.json").write_text(
        json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"gerados {len(items)} diagramas Mermaid JS em {DEST}")


if __name__ == "__main__":
    main()
