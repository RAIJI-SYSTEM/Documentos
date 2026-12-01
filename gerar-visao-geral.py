#!/usr/bin/env python3
"""
Gera o VISAO-GERAL-DOCUMENTOS.md e o VISAO-GERAL-DOCUMENTOS.html.

Uso:
    python3 gerar-visao-geral.py

O script:
  1. compila todos os .md do diretório em um único Markdown, com índice;
  2. incorpora as fontes .mmd (Mermaid) em blocos ```mermaid;
  3. gera uma versão HTML com o Mermaid JS renderizado.

Requisitos: Python 3 e o pacote `markdown` (pip install markdown).
"""

from __future__ import annotations

from datetime import date
from pathlib import Path
import html
import re
import sys

try:
    import markdown
except ImportError:
    sys.exit("Instale o pacote markdown: pip install markdown")

ROOT = Path(__file__).resolve().parent
MD_OUT = ROOT / "VISAO-GERAL-DOCUMENTOS.md"
HTML_OUT = ROOT / "VISAO-GERAL-DOCUMENTOS.html"

ZOOM_SCRIPT = """<script>
document.querySelectorAll('img[src^="VISAO-GERAL-DIAGRAMAS/"]').forEach((img) => {
  if (img.closest('.zoom-viewport')) return;
  const file = img.getAttribute('src');
  const alt = img.getAttribute('alt') || '';
  const toolbar = document.createElement('div');
  toolbar.className = 'zoom-toolbar';
  toolbar.innerHTML = '<span>Zoom:</span>' +
    '<button type="button" data-act="out">−10%</button>' +
    '<span class="zoom-value">100%</span>' +
    '<button type="button" data-act="in">+10%</button>' +
    '<button type="button" data-act="fit">Ajustar</button>' +
    '<span class="zoom-hint">Ajustar = diagrama inteiro · arraste para mover</span>';
  const viewport = document.createElement('div');
  viewport.className = 'zoom-viewport';
  viewport.setAttribute('aria-label', 'Diagrama com zoom e arraste');
  const canvas = document.createElement('div');
  canvas.className = 'zoom-canvas';

  img.parentNode.insertBefore(toolbar, img);
  img.parentNode.insertBefore(viewport, img);
  viewport.appendChild(canvas);
  canvas.appendChild(img);

  let zoom = 100;
  let tx = 0;
  let ty = 0;
  let fitScale = 1;
  const label = toolbar.querySelector('.zoom-value');

  const computeFit = () => {
    if (!img.naturalWidth || !img.naturalHeight) { fitScale = 1; return; }
    const sx = viewport.clientWidth / img.naturalWidth;
    const sy = viewport.clientHeight / img.naturalHeight;
    fitScale = Math.min(sx, sy, 1);
  };
  const apply = () => {
    const scale = zoom / 100;
    canvas.style.transform = `translate(${tx}px, ${ty}px) scale(${scale})`;
    label.textContent = `${zoom}%`;
  };
  const center = () => {
    const scale = zoom / 100;
    tx = (viewport.clientWidth - img.naturalWidth * scale) / 2;
    ty = (viewport.clientHeight - img.naturalHeight * scale) / 2;
  };
  const reset = () => {
    computeFit();
    zoom = Math.max(1, Math.floor(fitScale * 100));
    center();
    apply();
  };

  if (img.complete && img.naturalWidth) reset();
  else img.addEventListener('load', reset, { once: true });

  let resizeTimer = null;
  window.addEventListener('resize', () => {
    window.clearTimeout(resizeTimer);
    resizeTimer = window.setTimeout(() => {
      computeFit();
      zoom = Math.max(1, Math.floor(fitScale * 100));
      center();
      apply();
    }, 120);
  });

  toolbar.addEventListener('click', (event) => {
    const button = event.target.closest('button');
    if (!button) return;
    const act = button.dataset.act;
    if (act === 'fit') { reset(); return; }
    const oldScale = zoom / 100;
    const cx = viewport.clientWidth / 2;
    const cy = viewport.clientHeight / 2;
    const ix = oldScale ? (cx - tx) / oldScale : 0;
    const iy = oldScale ? (cy - ty) / oldScale : 0;
    if (act === 'in') zoom = Math.min(1000, zoom + 10);
    if (act === 'out') zoom = Math.max(1, zoom - 10);
    const newScale = zoom / 100;
    tx = cx - ix * newScale;
    ty = cy - iy * newScale;
    apply();
  });

  let drag = null;
  viewport.addEventListener('pointerdown', (event) => {
    if (event.button !== 0) return;
    drag = { x: event.clientX, y: event.clientY, tx, ty };
    viewport.classList.add('dragging');
    viewport.setPointerCapture(event.pointerId);
  });
  viewport.addEventListener('pointermove', (event) => {
    if (!drag) return;
    tx = drag.tx + (event.clientX - drag.x);
    ty = drag.ty + (event.clientY - drag.y);
    apply();
  });
  const stopDrag = () => {
    if (!drag) return;
    drag = null;
    viewport.classList.remove('dragging');
  };
  viewport.addEventListener('pointerup', stopDrag);
  viewport.addEventListener('pointercancel', stopDrag);
});
</script>"""


def ordered_markdown() -> list[tuple[str, list[str]]]:
    parts: list[tuple[str, list[str]]] = [
        ("Parte I — Visão, requisitos e arquitetura", [
            "Documentos-Servicos/AVXAE-CORE-MONOLITH/VISAO-E-REQUISITOS.md",
        ]),
        ("Parte II — Gestão do projeto e governança", [
            "Documentos-Servicos/PLANO-DE-GERENCIAMENTO-DE-PROJETO.md",
            "Documentos-Servicos/DIARIO-DE-BORDO.md",
            "Documentos-Servicos/ENTREGA-GOVERNANCA-E-RASTREABILIDADE.md",
        ]),
        ("Parte III — Planejamento de testes", [
            "planos de texte/README.md",
            "planos de texte/01-plano-de-teste.md",
            "planos de texte/02-casos-de-teste.md",
            "planos de texte/18-tecnicas-de-teste-por-nivel.md",
        ]),
        ("Parte IV — Execução, cobertura e sistema", [
            "planos de texte/03-relatorio-cobertura.md",
            "planos de texte/04-relatorio-e2e.md",
            "planos de texte/05-relatorio-mensageria-resiliencia.md",
            "Documentos-Servicos/AVXAE-CORE-MONOLITH/QUALIDADE-E-COBERTURA.md",
            "Documentos-Servicos/FRONT-PWA/QUALIDADE-E-COBERTURA.md",
            "Documentos-Servicos/FRONT-PWA/E2E-SISTEMA.md",
            "Documentos-Servicos/MESSAGE-SERVICE/QUALIDADE-E-COBERTURA.md",
            "Documentos-Servicos/MESSAGE-SERVICE/MENSAGERIA-E-RESILIENCIA.md",
        ]),
        ("Parte V — Carga, desempenho e escalabilidade", [
            "planos de texte/06-relatorio-carga-escalabilidade.md",
            "planos de texte/19-comparativo-1xN.md",
            "planos de texte/20-analise-gargalos-grafana.md",
            "testes/carga/RELATORIO-ESCALABILIDADE.md",
            "testes/carga/SCALE-chat.md",
        ]),
        ("Parte VI — Mutação, regressão e incidentes", [
            "planos de texte/07-relatorio-mutacao.md",
            "planos de texte/08-relatorio-regressao.md",
            "planos de texte/09-relatorio-incidentes.md",
        ]),
        ("Parte VII — Resumos e avaliação", [
            "Documentos-Entrega/RELATORIO-TESTES.md",
            "planos de texte/10-resumo-de-teste.md",
            "planos de texte/11-resumo-executivo.md",
            "planos de texte/15-resultados-parciais-licoes-demo.md",
            "planos de texte/16-avaliacao-tecnica-do-projeto.md",
        ]),
        ("Parte VIII — CI/CD, infraestrutura e riscos", [
            "planos de texte/12-cicd.md",
            "planos de texte/13-custos-e-riscos.md",
            "Documentos-Servicos/DEPLOY-TRES-SERVICOS.md",
            "Documentos-Servicos/AVXAE-CORE-MONOLITH/PIPELINE-CICD.md",
            "Documentos-Servicos/AVXAE-CORE-MONOLITH/DEPLOY-E-DEMONSTRACAO.md",
            "Documentos-Servicos/FRONT-PWA/PIPELINE-CICD.md",
            "Documentos-Servicos/MESSAGE-SERVICE/PIPELINE-CICD.md",
        ]),
        ("Parte IX — Análise estática e qualidade de código", [
            "Documentos-Servicos/AVXAE-CORE-MONOLITH/ANALISE-ESTATICA.md",
            "Documentos-Servicos/FRONT-PWA/ANALISE-ESTATICA.md",
            "Documentos-Servicos/MESSAGE-SERVICE/ANALISE-ESTATICA.md",
        ]),
        ("Parte X — Evidências e modelos", [
            "testes/README.md",
            "testes/mensageria/dlq-e-retencao.md",
            "Entidade relacionamento/README.md",
            "Diagramas-C4-Completos/README.md",
            "Diagramas-Sequencia-Mermaid/README.md",
        ]),
        ("Parte XI — Resultados dos testes (01/12/2026)", [
            "Testes-2026-12-01/RESUMO-GERAL-TESTES.md",
            "Testes-2026-12-01/FRONT-PWA/RELATORIO-TESTES-FRONT-PWA.md",
            "Testes-2026-12-01/AVXAE-CORE-MONOLITH/RELATORIO-TESTES-MONOLITO.md",
            "Testes-2026-12-01/MESSAGE-SERVICE/RELATORIO-TESTES-MESSAGE-SERVICE.md",
        ]),
    ]

    expanded: list[tuple[str, list[str]]] = []
    used: set[str] = set()
    for title, items in parts:
        paths: list[str] = []
        for item in items:
            if item.startswith("planos de texte/") and item.endswith("-"):
                matches = sorted(ROOT.glob(item + "*.md"))
                paths.extend(str(m.relative_to(ROOT)) for m in matches)
            elif (ROOT / item).exists():
                paths.append(item)
        unique = [p for p in paths if p not in used]
        used.update(unique)
        expanded.append((title, unique))

    # Documentos removidos do índice/compilação a pedido (os arquivos originais
    # continuam no disco).
    excluded = {
        "00-LEIA-ME.md",
        "README.md",
        "Documentos-Servicos/README.md",
        "Documentos-Servicos/ANALISE-DOCUMENTOS-ANEXADOS.md",
        "planos de texte/17-visao-requisitos-arquitetura.md",
        "Documentos-Servicos/CHECKLIST-ENTREGA-FINAL.md",
        "Documentos-Entrega/INDICE-DOCUMENTOS-ENTREGA.md",
        "Documentos-Entrega/RESUMO-GERAL-DOCUMENTOS.md",
        "planos de texte/14-matriz-raci-por-etapa.md",
        "planos de texte/21-governanca-gitflow-kanban.md",
        "Documentos-Servicos/AVXAE-CORE-MONOLITH/KANBAN-E-CODE-REVIEW.md",
    }

    # Qualquer .md novo que não esteja nas listas acima entra no fim.
    all_md = sorted(
        str(p.relative_to(ROOT))
        for p in ROOT.rglob("*.md")
        if ".git" not in p.parts and p.name != MD_OUT.name
    )
    remaining = [p for p in all_md if p not in used and p not in excluded]
    if remaining:
        expanded.append(("Parte VI — Outros documentos", remaining))

    return expanded


def title_of(text: str, path: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return Path(path).stem


def strip_duplicate_h1(text: str, title: str) -> str:
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("# "):
            if line[2:].strip() == title:
                del lines[i]
                while i < len(lines) and not lines[i].strip():
                    del lines[i]
            break
    return "\n".join(lines)


def rewrite_local_links(text: str, path: str) -> str:
    """Converte links relativos para caminhos relativos à raiz do consolidado."""
    base = Path(path).parent
    lines: list[str] = []
    in_fence = False
    fence = ""
    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            if not in_fence:
                in_fence = True
                fence = stripped[:3]
            elif stripped.startswith(fence):
                in_fence = False
                fence = ""
            lines.append(line)
            continue
        if not in_fence:
            def repl(match: re.Match[str]) -> str:
                target = match.group(2).strip()
                if not target or target.startswith(("#", "http://", "https://", "mailto:", "data:", "/")):
                    return match.group(0)
                file_part, sep, anchor = target.partition("#")
                resolved = (base / file_part).as_posix()
                resolved = str(Path(resolved))
                return f"{match.group(1)}{resolved}{sep}{anchor}{match.group(3)}"
            line = re.sub(r"(\[[^\]]*\]\()([^)]+)(\))", repl, line)
        lines.append(line)
    return "\n".join(lines)


def demote_headings(text: str) -> str:
    lines: list[str] = []
    in_fence = False
    fence = ""
    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            if not in_fence:
                in_fence = True
                fence = stripped[:3]
            elif stripped.startswith(fence):
                in_fence = False
                fence = ""
            lines.append(line)
            continue
        if not in_fence:
            m = re.match(r"^(#{1,6})(\s+.*)$", line)
            if m:
                line = "#" * min(len(m.group(1)) + 2, 6) + m.group(2)
        lines.append(line)
    return "\n".join(lines)


def cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").strip()


def diagram_groups() -> list[tuple[str, list[Path]]]:
    c4_order = [
        "C4-Nivel-1-Contexto-Completo",
        "C4-Nivel-2-Containers-Completo",
        "C4-Nivel-3-Componentes-Completo",
        "C4-Nivel-4-Codigo-Completo",
        "C4-Dinamicas-Completo",
        "C4-Implantacao-Completo",
    ]
    er_order = [
        "modelo-er-completo",
        "er-postgres-caronas-dinheiro",
        "er-postgres-empresas-entregas",
        "er-mongodb-keycloak-s3",
    ]
    c4_files = list((ROOT / "Diagramas-C4-Completos").glob("*.mmd"))
    c4_files.sort(key=lambda p: c4_order.index(p.stem) if p.stem in c4_order else 99)
    er_files = list((ROOT / "Entidade relacionamento").glob("*.mmd"))
    er_files.sort(key=lambda p: er_order.index(p.stem) if p.stem in er_order else 99)
    groups = [
        ("C4 completos", c4_files),
        ("Sequências", sorted((ROOT / "Diagramas-Sequencia-Mermaid").glob("*.mmd"))),
        ("Modelo de dados / ER", er_files),
    ]
    used = {p for _, files in groups for p in files}
    others = sorted(
        p for p in ROOT.rglob("*.mmd")
        if ".git" not in p.parts and p not in used
    )
    if others:
        groups.append(("Outros diagramas", others))
    return groups


def build_markdown() -> tuple[str, int, int]:
    parts = ordered_markdown()
    sections: list[str] = []
    index: list[str] = []
    doc_no = 0

    for part_no, (part_title, items) in enumerate(parts, 1):
        part_anchor = f"parte-{part_no}"
        sections.append(f'<a id="{part_anchor}"></a>\n\n# {part_title}\n')
        index.append(f"\n### [{part_title}](#{part_anchor})\n")
        index.append("| # | Documento | Arquivo | Abrir |")
        index.append("|---:|---|---|---|")
        for path in items:
            doc_no += 1
            text = (ROOT / path).read_text(encoding="utf-8", errors="replace")
            title = title_of(text, path)
            anchor = f"doc-{doc_no}"
            index.append(f"| {doc_no} | {cell(title)} | `{path}` | [abrir](#{anchor}) |")
            body = demote_headings(rewrite_local_links(strip_duplicate_h1(text, title), path)).strip()
            sections.append(
                f'<a id="{anchor}"></a>\n\n## {doc_no}. {title}\n\n'
                f"{body}\n\n---\n"
            )

    groups = diagram_groups()
    diagram_total = sum(len(files) for _, files in groups)
    part_no = len(parts) + 1
    part_anchor = f"parte-{part_no}"
    sections.append(
        f'<a id="{part_anchor}"></a>\n\n# Parte XII — Diagramas (fontes Mermaid)\n'
    )
    sections.append(
        "As imagens abaixo são a **renderização das fontes Mermaid**. "
        "Cada diagrama tem controles de zoom de 10 em 10% e pode ser "
        "arrastado para mover a visualização. A fonte fica em um bloco "
        "recolhível; o link abre o PNG original.\n"
    )
    index.append(f"\n### [Parte XII — Diagramas (fontes Mermaid)](#{part_anchor})\n")
    index.append(
        "Os diagramas estão separados por tipo: **C4**, **sequências** e "
        "**modelo de dados/ER**.\n"
    )

    prefixes = {
        "C4 completos": ("C4", "diag-c4"),
        "Sequências": ("SEQ", "diag-seq"),
        "Modelo de dados / ER": ("ER", "diag-er"),
    }

    for group_title, files in groups:
        prefix, anchor_base = prefixes.get(group_title, ("D", "diag-outros"))
        index.append(f"\n#### {group_title} ({len(files)})\n")
        index.append("| # | Diagrama | Arquivo | Abrir |")
        index.append("|---:|---|---|---|")
        for i, file in enumerate(files, 1):
            label = f"{prefix}-{i}"
            anchor = f"{anchor_base}-{i}"
            rel = str(file.relative_to(ROOT))
            index.append(f"| {label} | {cell(file.stem)} | `{rel}` | [abrir](#{anchor}) |")

    for group_title, files in groups:
        prefix, anchor_base = prefixes.get(group_title, ("D", "diag-outros"))
        sections.append(f"## {group_title} ({len(files)})\n")
        for i, file in enumerate(files, 1):
            label = f"{prefix}-{i}"
            anchor = f"{anchor_base}-{i}"
            rel = str(file.relative_to(ROOT))
            code = file.read_text(encoding="utf-8", errors="replace").strip()
            image_rel = f"VISAO-GERAL-DIAGRAMAS/{label.lower()}.png"
            if (ROOT / image_rel).exists():
                visual = (
                    f'**Abrir em tamanho real:** [{label} — {file.stem}]({image_rel})\n\n'
                    f'![{label} — {file.stem}]({image_rel})\n\n'
                )
                source = (
                    "<details>\n<summary>Fonte Mermaid</summary>\n\n"
                    f"```text\n{code}\n```\n\n</details>\n"
                )
            else:
                visual = ""
                source = f"````mermaid\n{code}\n````\n"
            sections.append(
                f'<a id="{anchor}"></a>\n\n### {label}. {file.stem}\n\n'
                f"**Arquivo:** `{rel}`\n\n{visual}{source}\n---\n"
            )

    header = f"""# Documento de Visão Geral — Raiji

## Índice geral

{chr(10).join(index)}

---

"""
    return header + "\n".join(sections), doc_no, diagram_total


def build_html(md_text: str) -> str:
    blocks: list[str] = []

    def repl(match: re.Match[str]) -> str:
        code = html.escape(match.group(2).strip(), quote=False)
        blocks.append(code)
        return f'\n<pre class="mermaid">\n{code}\n</pre>\n'

    md = re.sub(r"(`{3,4})mermaid\n(.*?)\n\1", repl, md_text, flags=re.S)
    body = markdown.markdown(md, extensions=["tables", "fenced_code", "sane_lists"])

    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Documento de Visão Geral — Raiji</title>
<style>
  :root {{ --bg:#f4f7fb; --card:#fff; --ink:#172b4d; --muted:#5e6c84; --line:#d9e2ec; --accent:#0b5cad; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--ink); font-family:"Segoe UI", Roboto, Helvetica, Arial, sans-serif; line-height:1.55; }}
  header {{ position:sticky; top:0; z-index:30; background:rgba(255,255,255,.96); backdrop-filter:blur(8px); border-bottom:1px solid var(--line); padding:10px 22px; }}
  header a {{ color:var(--accent); text-decoration:none; font-weight:600; margin-right:14px; font-size:.85rem; }}
  main {{ max-width:1500px; margin:0 auto; padding:26px 22px 70px; }}
  h1 {{ font-size:clamp(1.6rem,3vw,2.4rem); margin:1.6em 0 .5em; border-bottom:2px solid var(--accent); padding-bottom:.25em; }}
  h2 {{ font-size:1.35rem; margin:1.5em 0 .5em; color:#0b4f9c; }}
  h3 {{ font-size:1.12rem; margin:1.2em 0 .4em; }}
  h4,h5,h6 {{ margin:1em 0 .35em; }}
  table {{ border-collapse:collapse; width:100%; margin:1em 0; background:#fff; font-size:.9rem; }}
  th,td {{ border:1px solid var(--line); padding:7px 9px; vertical-align:top; }}
  th {{ background:#e8f1fc; text-align:left; }}
  code {{ background:#eef3f8; padding:1px 4px; border-radius:4px; font-size:.9em; }}
  pre {{ background:#fff; border:1px solid var(--line); border-radius:10px; padding:12px; overflow:auto; }}
  pre.mermaid {{ background:#fff; text-align:center; }}
  hr {{ border:0; border-top:1px solid var(--line); margin:1.6em 0; }}
  blockquote {{ border-left:4px solid var(--accent); margin:1em 0; padding:.4em 1em; background:#eef6ff; color:#334; }}
  a {{ color:var(--accent); }}
  img {{ max-width:100%; height:auto; }}
  .zoom-toolbar {{ display:flex; gap:8px; align-items:center; flex-wrap:wrap; margin:10px 0 4px; font-size:.82rem; color:var(--muted); }}
  .zoom-toolbar button {{ border:1px solid var(--line); background:#fff; color:var(--accent); border-radius:6px; padding:3px 8px; cursor:pointer; font-size:.8rem; }}
  .zoom-toolbar button:hover {{ background:#eef6ff; }}
  .zoom-value {{ min-width:52px; text-align:center; font-weight:600; color:var(--ink); font-variant-numeric:tabular-nums; }}
  .zoom-hint {{ margin-left:4px; font-size:.75rem; color:var(--muted); }}
  .zoom-viewport {{ position:relative; height:70vh; min-height:320px; overflow:hidden; border:1px solid var(--line); border-radius:10px; background:#fff; cursor:grab; touch-action:none; }}
  .zoom-viewport.dragging {{ cursor:grabbing; }}
  .zoom-canvas {{ position:absolute; top:0; left:0; transform-origin:0 0; }}
  .zoom-canvas img {{ display:block; max-width:none; height:auto; user-select:none; -webkit-user-drag:none; }}
</style>
<script src="Diagramas-C4-Completos/mermaid.min.js"></script>
<script>
  mermaid.initialize({{ startOnLoad: true, theme: "base", securityLevel: "loose",
    fontFamily: "Trebuchet MS, Verdana, Arial",
    flowchart: {{ htmlLabels: true, useMaxWidth: true }},
    themeVariables: {{ primaryColor:"#DCEBFA", primaryTextColor:"#172b4d", primaryBorderColor:"#2E6295",
      lineColor:"#5E6E85", secondaryColor:"#F5DA81", tertiaryColor:"#FFFFFF",
      tertiaryTextColor:"#172b4d", edgeLabelBackground:"#FFFFFF",
      clusterBkg:"#F4F7FB", clusterBorder:"#9AA8B8", titleColor:"#172b4d",
      fontSize:"14px" }} }});
</script>
</head>
<body>
<header>
  <a href="#top">↑ Topo</a>
</header>
<main id="top">
{body}
</main>
{ZOOM_SCRIPT}
</body>
</html>
"""


def main() -> None:
    md_text, docs, diagrams = build_markdown()
    MD_OUT.write_text(md_text, encoding="utf-8")
    HTML_OUT.write_text(build_html(md_text), encoding="utf-8")
    print(f"Gerado: {MD_OUT} ({docs} documentos, {diagrams} diagramas)")
    print(f"Gerado: {HTML_OUT}")


if __name__ == "__main__":
    main()
