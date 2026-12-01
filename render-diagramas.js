#!/usr/bin/env node
/*
 * Renderiza todas as fontes .mmd em PNG/SVG para serem embutidas no
 * VISAO-GERAL-DOCUMENTOS.md.
 *
 * Uso:
 *   node render-diagramas.js
 *
 * Requer o Playwright instalado em FRONT-PWA/e2e/node_modules.
 */
const fs = require("fs");
const path = require("path");

const ROOT = __dirname;
const OUT = path.join(ROOT, "VISAO-GERAL-DIAGRAMAS");
const MERMAID_JS = path.join(ROOT, "Diagramas-C4-Completos", "mermaid.min.js");
const PLAYWRIGHT = path.join(ROOT, "..", "FRONT-PWA", "e2e", "node_modules", "@playwright", "test");

fs.mkdirSync(OUT, { recursive: true });

const c4Order = [
  "C4-Nivel-1-Contexto-Completo",
  "C4-Nivel-2-Containers-Completo",
  "C4-Nivel-3-Componentes-Completo",
  "C4-Nivel-4-Codigo-Completo",
  "C4-Dinamicas-Completo",
  "C4-Implantacao-Completo",
];
const erOrder = [
  "modelo-er-completo",
  "er-postgres-caronas-dinheiro",
  "er-postgres-empresas-entregas",
  "er-mongodb-keycloak-s3",
];

function mmdFiles(dir, order) {
  const files = fs.readdirSync(path.join(ROOT, dir))
    .filter((f) => f.endsWith(".mmd"))
    .sort();
  files.sort((a, b) => {
    const ai = order.indexOf(path.basename(a, ".mmd"));
    const bi = order.indexOf(path.basename(b, ".mmd"));
    return (ai === -1 ? 999 : ai) - (bi === -1 ? 999 : bi);
  });
  return files;
}

const groups = [
  { prefix: "C4", slug: "c4", dir: "Diagramas-C4-Completos", files: mmdFiles("Diagramas-C4-Completos", c4Order) },
  { prefix: "SEQ", slug: "seq", dir: "Diagramas-Sequencia-Mermaid", files: mmdFiles("Diagramas-Sequencia-Mermaid", []) },
  { prefix: "ER", slug: "er", dir: "Entidade relacionamento", files: mmdFiles("Entidade relacionamento", erOrder) },
];

const manifest = [];
let id = 0;
const blocks = [];
for (const group of groups) {
  group.files.forEach((file, index) => {
    const label = `${group.prefix}-${index + 1}`;
    const slug = `${group.slug}-${index + 1}`;
    const mmdPath = path.join(ROOT, group.dir, file);
    const code = fs.readFileSync(mmdPath, "utf8").trim();
    const escaped = code.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    const domId = `d${id}`;
    blocks.push(`<pre class="mermaid" id="${domId}">${escaped}</pre>`);
    manifest.push({
      id: domId,
      label,
      slug,
      mmd: path.relative(ROOT, mmdPath).replace(/\\/g, "/"),
      png: `VISAO-GERAL-DIAGRAMAS/${slug}.png`,
      svg: `VISAO-GERAL-DIAGRAMAS/${slug}.svg`,
    });
    id += 1;
  });
}

const html = `<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>Renderização dos diagramas Raiji</title>
<style>
  body { margin:0; background:#fff; }
  pre.mermaid { margin:0; padding:12px; background:#fff; display:inline-block; width:max-content; max-width:none; }
  pre.mermaid svg { max-width:none !important; height:auto; }
  pre.mermaid svg .messageText,
  pre.mermaid svg .loopText,
  pre.mermaid svg .labelText { fill:#172b4d !important; }
  pre.mermaid svg .messageLine0,
  pre.mermaid svg .messageLine1 { stroke:#172b4d !important; }
  pre.mermaid svg text.actor.actor-man,
  pre.mermaid svg text.actor.actor-man > tspan { fill:#172b4d !important; }
  pre.mermaid svg g[data-type="database"] text.actor,
  pre.mermaid svg g[data-type="database"] text.actor > tspan,
  pre.mermaid svg text.actor.db-label,
  pre.mermaid svg text.actor.db-label > tspan { fill:#172b4d !important; }
</style>
<script src="file://${MERMAID_JS}"></script>
<script>
  mermaid.initialize({
    startOnLoad: true,
    theme: "base",
    securityLevel: "loose",
    fontFamily: "Trebuchet MS, Verdana, Arial",
    flowchart: { htmlLabels: true, useMaxWidth: false },
    themeVariables: {
      primaryColor: "#438DD5", primaryTextColor: "#FFFFFF", primaryBorderColor: "#2E6295",
      lineColor: "#5E6E85", secondaryColor: "#F5DA81", tertiaryColor: "#FFFFFF",
      attributeBackgroundColorOdd: "#438DD5", attributeBackgroundColorEven: "#3A7BC0",
      fontSize: "14px"
    }
  });
</script>
</head>
<body>
${blocks.join("\n")}
</body>
</html>`;

const tmpHtml = path.join(OUT, "_render.html");
fs.writeFileSync(tmpHtml, html, "utf8");
fs.writeFileSync(path.join(OUT, "manifest.json"), JSON.stringify(manifest, null, 2), "utf8");

(async () => {
  const { chromium } = require(PLAYWRIGHT);
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({
    viewport: { width: 2800, height: 2200 },
    deviceScaleFactor: 1.5,
  });
  await page.goto(`file://${tmpHtml}`, { waitUntil: "load", timeout: 60000 });
  await page.waitForFunction(
    (n) => document.querySelectorAll("pre.mermaid svg").length === n,
    manifest.length,
    { timeout: 120000 },
  );
  await page.waitForTimeout(1000);
  await page.evaluate(() => {
    document.querySelectorAll('pre.mermaid svg path[fill^="hsl("]').forEach((p) => {
      p.setAttribute("fill", "#438DD5");
    });
    document.querySelectorAll("pre.mermaid").forEach((pre) => {
      const names = new Set(
        [...pre.querySelectorAll('g[data-type="database"] text.actor')]
          .map((t) => t.textContent.trim())
          .filter(Boolean),
      );
      pre.querySelectorAll("text.actor.actor-box").forEach((t) => {
        if (names.has(t.textContent.trim())) t.classList.add("db-label");
      });
    });
  });

  for (const item of manifest) {
    const pre = page.locator(`#${item.id}`);
    const svg = await pre.locator("svg").first().evaluate((el) => el.outerHTML);
    const fix = '<style>.messageText,.loopText,.labelText{fill:#172b4d !important}.messageLine0,.messageLine1{stroke:#172b4d !important}text.actor.actor-man,text.actor.actor-man>tspan{fill:#172b4d !important}g[data-type="database"] text.actor,g[data-type="database"] text.actor>tspan,text.actor.db-label,text.actor.db-label>tspan{fill:#172b4d !important}</style>';
    const svgFixed = svg.replace('</svg>', `${fix}</svg>`);
    fs.writeFileSync(path.join(OUT, `${item.slug}.svg`), `<?xml version="1.0" encoding="UTF-8"?>\n${svgFixed}`, "utf8");
    await pre.evaluate((el) => {
      const svg = el.querySelector("svg");
      const vb = svg && svg.viewBox && svg.viewBox.baseVal;
      const natural = vb && vb.width ? vb.width : 1200;
      const target = Math.min(natural, 2200);
      svg.style.width = `${Math.ceil(target)}px`;
      svg.style.maxWidth = "none";
      svg.style.height = "auto";
      el.style.width = "max-content";
    });
    await page.waitForTimeout(80);
    await pre.screenshot({ path: path.join(OUT, `${item.slug}.png`), omitBackground: false });
    process.stdout.write(`.`);
  }
  await browser.close();
  fs.unlinkSync(tmpHtml);
  console.log(`\n${manifest.length} diagramas renderizados em ${OUT}`);
})().catch((err) => {
  console.error(err);
  process.exit(1);
});
