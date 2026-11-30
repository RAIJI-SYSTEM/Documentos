#!/usr/bin/env python3
"""Gera um documento HTML consolidado para cada nível C4.

Cada documento reúne todos os diagramas daquele nível em uma única página,
renderizados com Mermaid JS, com sumário, links para a página individual,
fonte .mmd e versão draw.io.
"""
from __future__ import annotations

import html
import json
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEST = HERE.parent
DOCS = DEST.parent
SRC = DEST
OUT = DEST / "por-nivel"

LEVEL_DOCS = {
    "01-contexto": ("C4-Nivel-1-Contexto-Completo.html", "Nível 1 — Contexto", "Pessoas, sistemas externos e o sistema Raiji."),
    "02-containers": ("C4-Nivel-2-Containers-Completo.html", "Nível 2 — Containers", "Containers de aplicação, dados e eventos."),
    "03-componentes": ("C4-Nivel-3-Componentes-Completo.html", "Nível 3 — Componentes", "Componentes internos de cada container."),
    "04-codigo": ("C4-Nivel-4-Codigo-Completo.html", "Nível 4 — Código", "Agregados, banco de dados e máquinas de estado."),
    "05-dinamicas": ("C4-Dinamicas-Completo.html", "Dinâmicas", "Fluxos ponta a ponta do sistema."),
    "06-implantacao": ("C4-Implantacao-Completo.html", "Implantação", "Ambientes local, AWS, CI/CD e observabilidade."),
}


def esc(text: str) -> str:
    return html.escape(text.strip(), quote=False)


def nav(current: str) -> str:
    links = []
    for level, (filename, label, _) in LEVEL_DOCS.items():
        classes = ' class="current"' if level == current else ""
        links.append(f'<a href="{filename}"{classes}>{html.escape(label)}</a>')
    return '<nav class="levels">' + "".join(links) + '</nav>'


def render_level(level: str, entries: list[dict], sources: dict[str, str]) -> str:
    filename, title, description = LEVEL_DOCS[level]
    toc = "".join(
        f'<li><a href="#{entry["stem"]}">{html.escape(entry["title"])}</a></li>'
        for entry in entries
    )
    sections = []
    for index, entry in enumerate(entries, start=1):
        stem = entry["stem"]
        sections.append(f"""<section class="diagram-block" id="{stem}">
  <div class="diagram-head">
    <div>
      <span class="badge">{index:02d}</span>
      <h2>{html.escape(entry['title'])}</h2>
    </div>
    <div class="links">
      <a href="../{level}/{stem}.html">Página individual</a>
      <a href="../{level}/{stem}.mmd" download>.mmd</a>
      <a href="../../Modelo-C4/{level}/{stem}.drawio">draw.io</a>
    </div>
  </div>
  <div class="diagram">
    <pre class="mermaid">{esc(sources[stem])}</pre>
  </div>
</section>""")
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)} — completo · Raiji</title>
  <script src="mermaid.min.js"></script>
  <script>
    mermaid.initialize({{
      startOnLoad: true,
      theme: "base",
      securityLevel: "loose",
      fontFamily: "Trebuchet MS, Verdana, Arial, sans-serif",
      flowchart: {{ htmlLabels: true, useMaxWidth: true, curve: "basis" }},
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
    :root {{ --bg:#f4f7fb; --card:#fff; --ink:#172b4d; --muted:#5e6c84; --line:#d9e2ec; --accent:#0b5cad; }}
    * {{ box-sizing:border-box; }}
    body {{ margin:0; background:var(--bg); color:var(--ink); font-family:"Segoe UI", Roboto, Helvetica, Arial, sans-serif; line-height:1.5; }}
    header {{ position:sticky; top:0; z-index:20; background:rgba(255,255,255,.96); backdrop-filter:blur(8px); border-bottom:1px solid var(--line); }}
    .bar {{ max-width:1500px; margin:0 auto; padding:10px 22px; display:flex; gap:14px; align-items:center; flex-wrap:wrap; }}
    .bar a {{ color:var(--accent); text-decoration:none; font-weight:600; }}
    .bar a:hover {{ text-decoration:underline; }}
    .levels {{ display:flex; gap:6px; flex-wrap:wrap; }}
    .levels a {{ font-size:.78rem; padding:5px 9px; border-radius:999px; border:1px solid var(--line); background:#fff; }}
    .levels a.current {{ background:#0b5cad; color:#fff; border-color:#0b5cad; }}
    main {{ max-width:1500px; margin:0 auto; padding:28px 22px 60px; }}
    .hero {{ background:linear-gradient(135deg,#083b66,#0b5cad); color:#fff; border-radius:16px; padding:28px; margin-bottom:24px; }}
    .hero h1 {{ margin:0 0 6px; font-size:clamp(1.5rem,2.8vw,2.2rem); }}
    .hero p {{ margin:0; color:#d8e8fb; max-width:900px; }}
    .toc {{ background:#fff; border:1px solid var(--line); border-radius:12px; padding:16px 20px; margin-bottom:26px; }}
    .toc h2 {{ margin:0 0 8px; font-size:.95rem; }}
    .toc ol {{ margin:0; padding-left:22px; columns:2; column-gap:34px; }}
    .toc li {{ margin:4px 0; break-inside:avoid; }}
    .toc a {{ color:var(--accent); text-decoration:none; font-size:.9rem; }}
    .diagram-block {{ background:#fff; border:1px solid var(--line); border-radius:14px; padding:18px 20px 22px; margin:0 0 22px; box-shadow:0 2px 10px rgba(20,40,80,.04); break-inside:avoid; }}
    .diagram-head {{ display:flex; align-items:flex-start; justify-content:space-between; gap:14px; flex-wrap:wrap; margin-bottom:12px; }}
    .diagram-head h2 {{ margin:4px 0 0; font-size:1.05rem; }}
    .badge {{ display:inline-block; background:#e8f1fc; color:#0b4f9c; border:1px solid #c7ddf8; border-radius:999px; padding:2px 9px; font-size:.72rem; font-weight:700; }}
    .links {{ display:flex; gap:12px; flex-wrap:wrap; font-size:.8rem; }}
    .links a {{ color:var(--accent); text-decoration:none; }}
    .links a:hover {{ text-decoration:underline; }}
    .diagram {{ overflow:auto; }}
    pre.mermaid {{ margin:0; background:transparent; border:0; text-align:center; }}
    pre.mermaid svg {{ max-width:100% !important; height:auto; }}
    footer {{ max-width:1500px; margin:0 auto; padding:0 22px 30px; color:var(--muted); font-size:.84rem; }}
    @media print {{
      header, .toc, footer, .links {{ display:none; }}
      body {{ background:#fff; }}
      main {{ max-width:none; padding:0; }}
      .hero {{ background:#fff; color:#000; padding:0 0 12px; }}
      .hero p {{ color:#333; }}
      .diagram-block {{ border:0; box-shadow:none; padding:0; margin:0 0 18px; page-break-inside:avoid; }}
    }}
  </style>
</head>
<body>
  <header><div class="bar">
    <a href="../index.html">← Índice</a>
    {nav(level)}
    <a href="../todos.html">Ver todos</a>
  </div></header>
  <main>
    <div class="hero">
      <h1>{html.escape(title)} — documento completo</h1>
      <p>{html.escape(description)} Este documento reúne os {len(entries)} diagramas do nível, na ordem do modelo.</p>
    </div>
    <div class="toc">
      <h2>Neste documento</h2>
      <ol>{toc}</ol>
    </div>
    {''.join(sections)}
  </main>
  <footer>Modelo C4 da plataforma Raiji · estado analisado em 29/11/2026 · {len(entries)} diagramas.</footer>
</body>
</html>
"""


def main() -> None:
    manifest = json.loads((DEST / "manifest.json").read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copy2(DEST / "mermaid.min.js", OUT / "mermaid.min.js")
    grouped: dict[str, list[dict]] = {}
    for entry in manifest:
        grouped.setdefault(entry["level"], []).append(entry)
    sources: dict[str, str] = {}
    for entry in manifest:
        stem = entry["stem"]
        sources[stem] = (SRC / entry["level"] / f"{stem}.mmd").read_text(encoding="utf-8")
    for level, entries in grouped.items():
        filename, _, _ = LEVEL_DOCS[level]
        (OUT / filename).write_text(render_level(level, entries, sources), encoding="utf-8")
        print(f"ok {filename} ({len(entries)} diagramas)")
    print("concluído")


if __name__ == "__main__":
    main()
