#!/usr/bin/env node
/*
 * Renderiza Raiji-Casos-de-Uso.mmd com o Mermaid local e endireita as arestas.
 *
 * O layout Dagre do Mermaid insere um ponto intermediário em cada aresta, o que
 * deixa uma pequena dobra perto do destino. Este script remove esse ponto e
 * reposiciona o rótulo «include» no meio da reta.
 *
 * Uso:
 *   node render-casos-de-uso.js
 *
 * Requer o Playwright em ../../FRONT-PWA/e2e/node_modules.
 */
const fs = require("fs");
const path = require("path");
const { chromium } = require(
  path.join(__dirname, "..", "..", "FRONT-PWA", "e2e", "node_modules", "@playwright", "test"),
);

const ROOT = path.resolve(__dirname, "..");
const MERMAID_JS = path.join(ROOT, "Diagramas-C4-Completos", "mermaid.min.js");
const SOURCE = path.join(__dirname, "Raiji-Casos-de-Uso.mmd");
const OUT_SVG = path.join(__dirname, "Raiji-Casos-de-Uso.svg");
const OUT_PNG = path.join(__dirname, "Raiji-Casos-de-Uso.png");
const TMP_HTML = path.join(__dirname, "_render-casos-de-uso.html");

const code = fs.readFileSync(SOURCE, "utf8");
const escaped = code.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

const html = `<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>Raiji — Casos de Uso</title>
<style>
  body { margin: 0; background: #fff; }
  pre.mermaid { margin: 0; padding: 20px; background: #fff; display: inline-block; width: max-content; max-width: none; }
  pre.mermaid svg { max-width: none !important; height: auto; }
</style>
</head>
<body>
<pre class="mermaid" id="diagram">${escaped}</pre>
<script src="file://${MERMAID_JS}"></script>
<script>
  mermaid.initialize({ startOnLoad: true, theme: "base", securityLevel: "loose" });
</script>
</body>
</html>`;

fs.writeFileSync(TMP_HTML, html, "utf8");

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({
    viewport: { width: 2400, height: 4400 },
    deviceScaleFactor: 2,
  });

  await page.goto(`file://${TMP_HTML}`, { waitUntil: "load", timeout: 60000 });
  await page.waitForFunction(
    () => document.querySelector("#diagram svg"),
    { timeout: 60000 },
  );

  const result = await page.evaluate(() => {
    const svg = document.querySelector("#diagram svg");
    if (!svg) return { edges: 0, labels: 0 };

    const edgePoints = new Map();
    const paths = [...svg.querySelectorAll('path[data-et="edge"]')];

    for (const path of paths) {
      const id = path.getAttribute("data-id");
      if (!id) continue;
      try {
        const length = path.getTotalLength();
        const start = path.getPointAtLength(0);
        const end = path.getPointAtLength(length);
        edgePoints.set(id, { start, end });
        path.setAttribute("d", `M${start.x},${start.y} L${end.x},${end.y}`);
      } catch {
        // Caminhos especiais (por exemplo, notas) ficam como estão.
      }
    }

    let labels = 0;
    const gridLabels = [];
    for (const label of svg.querySelectorAll("g.edgeLabel")) {
      // Dagre puts the edge id on the inner g.label; grid puts it at the end
      // of the parent id (edge-label-<source>-<target>-<edgeId>).
      const child = label.querySelector("g.label[data-id]");
      let edgeId = child?.getAttribute("data-id");
      let target = null;
      if (!edgeId) {
        const id = label.getAttribute("id") || "";
        const parts = id.split("-");
        if (parts.length >= 5) target = parts[parts.length - 2];
        const match = id.match(/-([^-]+)$/);
        if (match) edgeId = match[1];
      }
      if (!edgeId) continue;
      const points = edgePoints.get(edgeId);
      if (!points) continue;
      if (child) {
        const t = 0.5;
        const x = points.start.x + (points.end.x - points.start.x) * t;
        const y = points.start.y + (points.end.y - points.start.y) * t;
        label.setAttribute("transform", `translate(${x},${y})`);
        labels += 1;
      } else {
        gridLabels.push({ label, points, target: target || "outros" });
      }
    }

    // Coloca cada rótulo «include» sobre a própria linha, perto do balão
    // amarelo de origem. Se o mesmo balão tiver mais de um include, afasta
    // os rótulos ao longo das linhas para não se sobreporem.
    const sourceCounts = {};
    for (const item of gridLabels) {
      const id = item.label.getAttribute("id") || "";
      const parts = id.split("-");
      item.source = parts.length >= 5 ? parts[2] : item.target;
      sourceCounts[item.source] = (sourceCounts[item.source] || 0) + 1;
    }
    // Borda direita da coluna de balões: os rótulos ficam na faixa vazia
    // logo à direita, sem invadir o texto dos casos de uso.
    let useCaseRight = 0;
    for (const node of svg.querySelectorAll('[data-usecase-kind="usecase"]')) {
      const match = (node.getAttribute("transform") || "").match(
        /translate\(\s*(-?[\d.]+)[ ,]+(-?[\d.]+)\s*\)/,
      );
      if (!match) continue;
      const x = Number(match[1]);
      const box = node.getBBox();
      useCaseRight = Math.max(useCaseRight, x + box.x + box.width);
    }

    const placedLabels = [];
    for (const item of gridLabels) {
      const { points } = item;
      const dx = points.end.x - points.start.x;
      const dy = points.end.y - points.start.y;
      const length = Math.hypot(dx, dy) || 1;

      // Distância mínima para o centro do rótulo ficar fora da coluna de
      // balões e sobre a linha.
      let distance = 45;
      if (dx > 1) {
        distance = Math.max(distance, ((useCaseRight + 44 - points.start.x) * length) / dx);
      }
      distance = Math.min(distance, length * 0.85);

      let chosen = null;
      for (let d = distance; d <= length * 0.95; d += 18) {
        const t = d / length;
        const x = points.start.x + dx * t;
        const y = points.start.y + dy * t;
        const box = { left: x - 36, right: x + 36, top: y - 14, bottom: y + 14 };
        const collides = placedLabels.some(
          (other) =>
            !(box.right < other.left || box.left > other.right || box.bottom < other.top || box.top > other.bottom),
        );
        if (!collides) {
          chosen = { x, y, box };
          break;
        }
      }

      if (!chosen) {
        const t = 0.95;
        const x = points.start.x + dx * t;
        const y = points.start.y + dy * t;
        chosen = { x, y, box: { left: x - 36, right: x + 36, top: y - 14, bottom: y + 14 } };
      }

      placedLabels.push(chosen.box);
      item.label.setAttribute("transform", `translate(${chosen.x},${chosen.y})`);
      labels += 1;
    }

    // Alinha cada ator com o primeiro caso de uso da sua faixa.
    const useCasePosition = (id) => {
      const node = svg.querySelector(`[data-usecase-id="${id}"]`);
      if (!node) return null;
      const match = (node.getAttribute("transform") || "").match(
        /translate\(\s*(-?[\d.]+)[ ,]+(-?[\d.]+)\s*\)/,
      );
      return match ? { x: Number(match[1]), y: Number(match[2]) } : null;
    };

    const actorGroups = {
      Visitante: ["Autenticar"],
      Usuario: ["CompletarPerfil", "AbrirConversa", "Notificacoes"],
      Passageiro: ["BuscarReservar", "CancelarReserva", "PagarReserva", "SolicitarEstorno"],
      Motorista: ["GerenciarVeiculo", "PublicarCarona", "AceitarRecusar", "ReceberRepasses", "OfertarFrete", "ColetarEncomenda", "EntregarEncomenda", "GerenciarGrupo"],
      Remetente: ["PagarEncomenda", "CriarEncomenda", "CancelarEncomenda"],
      Empresa: ["GerenciarEmpresa"],
      Admin: ["AprovarCNH", "ConsultarPaineis"],
    };

    for (const [actorId, ids] of Object.entries(actorGroups)) {
      const actor = svg.querySelector(`[data-usecase-id="${actorId}"]`);
      const first = useCasePosition(ids[0]);
      if (!actor || !first) continue;
      const match = (actor.getAttribute("transform") || "").match(
        /translate\(\s*(-?[\d.]+)[ ,]+(-?[\d.]+)\s*\)/,
      );
      const x = match ? Number(match[1]) : first.x;
      actor.setAttribute("transform", `translate(${x},${first.y})`);
    }

    // Evita sobreposição entre atores de faixas consecutivas (Visitante/Usuário
    // e Empresa/Administrador ficam em linhas vizinhas).
    const actorOrder = ["Visitante", "Usuario", "Passageiro", "Motorista", "Remetente", "Empresa", "Admin"];
    let previousActorY = null;
    for (const actorId of actorOrder) {
      const actor = svg.querySelector(`[data-usecase-id="${actorId}"]`);
      if (!actor) continue;
      const match = (actor.getAttribute("transform") || "").match(
        /translate\(\s*(-?[\d.]+)[ ,]+(-?[\d.]+)\s*\)/,
      );
      if (!match) continue;
      const x = Number(match[1]);
      let y = Number(match[2]);
      if (previousActorY !== null && y < previousActorY + 100) {
        y = previousActorY + 100;
      }
      actor.setAttribute("transform", `translate(${x},${y})`);
      previousActorY = y;
    }

    // A linha Motorista -> Passageiro precisa acompanhar os atores realinhados.
    const motoristaPos = useCasePosition("Motorista");
    const passageiroPos = useCasePosition("Passageiro");
    const motoristaGen = svg.querySelector(
      'path[aria-label="generalization from Motorista to Passageiro"]',
    );
    if (motoristaGen && motoristaPos && passageiroPos) {
      motoristaGen.setAttribute(
        "d",
        `M${motoristaPos.x},${motoristaPos.y} L${passageiroPos.x},${passageiroPos.y + 42}`,
      );
    }

    // Centro do glifo do boneco (não do rótulo) para a linha sair do corpo.
    const actorGlyphCenter = (id) => {
      const node = svg.querySelector(`[data-usecase-id="${id}"]`);
      if (!node) return null;
      const match = (node.getAttribute("transform") || "").match(
        /translate\(\s*(-?[\d.]+)[ ,]+(-?[\d.]+)\s*\)/,
      );
      if (!match) return null;
      const x = Number(match[1]);
      const y = Number(match[2]);
      const glyph = node.querySelector(".usecase-actor-glyph");
      let dy = -17;
      if (glyph) {
        const glyphTranslate = (glyph.getAttribute("transform") || "").match(
          /translate\(\s*(-?[\d.]+)[ ,]+(-?[\d.]+)\s*\)/,
        );
        const ty = glyphTranslate ? Number(glyphTranslate[2]) : 0;
        const box = glyph.getBBox();
        dy = ty + box.y + box.height / 2;
      }
      return { x, y: y + dy };
    };

    // Cores por ator: ajudam a seguir cada associação em meio aos cruzamentos.
    const actorIds = {
      "Visitante": "Visitante",
      "Usuário autenticado": "Usuario",
      "Passageiro": "Passageiro",
      "Motorista": "Motorista",
      "Remetente": "Remetente",
      "Empresa (PJ)": "Empresa",
      "Administrador": "Admin",
    };

    const associationMarkerIds = new Set();
    for (const path of svg.querySelectorAll('path[data-et="edge"]')) {
      const label = path.getAttribute("aria-label") || "";
      if (!label.startsWith("association from ") || label.includes("«include»")) continue;
      const source = label.slice("association from ".length, label.indexOf(" to "));
      const actorId = actorIds[source];
      if (!actorId) continue;

      const center = actorGlyphCenter(actorId);
      if (center) {
        const length = path.getTotalLength();
        const end = path.getPointAtLength(length);
        path.setAttribute("d", `M${center.x},${center.y} L${end.x},${end.y}`);
      }

      path.style.setProperty("stroke", "#1f2d3d", "important");
      path.style.setProperty("stroke-width", "1.5", "important");

      const markerMatch = (path.getAttribute("marker-end") || "").match(/url\(#([^)]+)\)/);
      if (markerMatch) associationMarkerIds.add(markerMatch[1]);
    }

    for (const markerId of associationMarkerIds) {
      const marker = document.getElementById(markerId);
      if (!marker) continue;
      for (const el of marker.querySelectorAll("path, polygon, circle")) {
        el.style.setProperty("fill", "#1f2d3d", "important");
        el.style.setProperty("stroke", "#1f2d3d", "important");
      }
    }

    for (const actorId of Object.values(actorIds)) {
      const node = svg.querySelector(`[data-usecase-id="${actorId}"]`);
      if (!node) continue;
      for (const el of node.querySelectorAll(".usecase-actor-stick, .usecase-actor-shape path, .usecase-actor-outline")) {
        el.style.setProperty("stroke", "#1f2d3d", "important");
      }
      for (const el of node.querySelectorAll("span.nodeLabel, p")) {
        el.style.setProperty("color", "#1f2d3d", "important");
      }
    }

    // Linhas «include»: terminam no centro do glifo do sistema externo e são
    // desenhadas acima dos nós para a chegada ao centro ficar visível.
    const systemByLabel = {
      "Keycloak": "Keycloak",
      "Infosimples": "Infosimples",
      "BrasilAPI": "BrasilAPI",
      "Mapbox": "Mapbox",
      "Stripe": "Stripe",
      "RabbitMQ": "RabbitMQ",
      "S3 / RustFS": "S3RustFS",
      "FCM": "FCM",
    };

    for (const path of svg.querySelectorAll('path[data-et="edge"]')) {
      const label = path.getAttribute("aria-label") || "";
      if (!label.startsWith("association «include» from")) continue;
      const target = label.split(/to «sistema»\s*/)[1]?.trim();
      const systemId = target ? systemByLabel[target] : null;
      if (!systemId) continue;
      const center = actorGlyphCenter(systemId);
      if (!center) continue;
      const length = path.getTotalLength();
      const start = path.getPointAtLength(0);
      path.setAttribute("d", `M${start.x},${start.y} L${center.x},${center.y}`);
      const nodesGroup = svg.querySelector("g.nodes");
      if (nodesGroup) nodesGroup.after(path);
      else svg.appendChild(path);
    }

    // O grid mantém todos os atores na mesma coluna. As generalizações
    // originais passariam por cima dos atores intermediários. Desenhamos um
    // leque à esquerda, com uma única seta apontando para Usuário autenticado.
    const genPaths = [...svg.querySelectorAll('path[aria-label^="generalization from"]')];
    if (genPaths.length > 0) {
      const marker = genPaths[0].getAttribute("marker-end");
      const nodeTransform = (id) => {
        const node = svg.querySelector(`[data-usecase-id="${id}"]`);
        if (!node) return null;
        const match = (node.getAttribute("transform") || "").match(
          /translate\(\s*(-?[\d.]+)[ ,]+(-?[\d.]+)\s*\)/,
        );
        return match ? { x: Number(match[1]), y: Number(match[2]) } : null;
      };

      const usuario = nodeTransform("Usuario");
      const children = ["Passageiro", "Empresa"]
        .map(nodeTransform)
        .filter(Boolean);

      if (usuario && children.length > 0) {
        const ns = "http://www.w3.org/2000/svg";
        const tree = document.createElementNS(ns, "g");
        tree.setAttribute("class", "inheritance-tree");
        tree.setAttribute("role", "img");
        tree.setAttribute("aria-label", "generalizations to Usuário autenticado");
        tree.setAttribute("style", "fill:none;stroke:#1f2d3d;stroke-width:1;stroke-linecap:round;");

        const actorLeft = (node) => node.x - 22;
        const convergence = { x: Math.max(8, usuario.x - 90), y: usuario.y };

        for (const child of children) {
          const branch = document.createElementNS(ns, "path");
          branch.setAttribute(
            "d",
            `M${convergence.x},${convergence.y} L${child.x},${child.y - 17}`,
          );
          tree.appendChild(branch);
        }

        const top = document.createElementNS(ns, "path");
        top.setAttribute(
          "d",
          `M${convergence.x},${convergence.y} L${actorLeft(usuario)},${usuario.y}`,
        );
        if (marker) top.setAttribute("marker-end", marker);
        tree.appendChild(top);

        const nodesGroup = svg.querySelector("g.nodes");
        if (nodesGroup) nodesGroup.before(tree);
        else svg.appendChild(tree);

        for (const path of genPaths) {
          const label = path.getAttribute("aria-label") || "";
          if (label.includes("from Motorista to Passageiro")) {
            // Mantém a linha Motorista -> Passageiro desenhada pelo Mermaid.
            continue;
          }
          path.style.display = "none";
          path.setAttribute("aria-hidden", "true");
        }
      }
    }

    return { edges: paths.length, labels };
  });

  await page.locator("#diagram").screenshot({ path: OUT_PNG });

  const svg = await page.locator("#diagram svg").first().evaluate((el) => el.outerHTML);
  fs.writeFileSync(OUT_SVG, `<?xml version="1.0" encoding="UTF-8"?>\n${svg}`, "utf8");

  await browser.close();
  fs.unlinkSync(TMP_HTML);

  console.log(`Arestas endireitadas: ${result.edges}; rótulos reposicionados: ${result.labels}`);
  console.log(`Gerados:\n  ${path.relative(ROOT, OUT_SVG)}\n  ${path.relative(ROOT, OUT_PNG)}`);
})().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
