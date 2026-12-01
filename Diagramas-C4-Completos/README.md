# Diagramas C4 completos (Mermaid JS)

Pasta com **apenas os diagramas C4 agregados**, ou seja, os que reúnem todos os diagramas do mesmo nível/visão em uma única página. Os 38 diagramas individuais **não** foram copiados para cá.

## Arquivo único com tudo

Abra [`index.html`](index.html) no navegador. Ele reúne, em uma só página:

- Nível 1 — Contexto
- Nível 2 — Containers
- Nível 3 — Componentes
- Nível 4 — Código
- Dinâmicas
- Implantação

O arquivo é autossuficiente (Mermaid embutido): não precisa de servidor nem de internet.

## Fontes Mermaid (`.mmd`)

| Nível/visão | Fonte `.mmd` |
|---|---|
| Nível 1 — Contexto | [`C4-Nivel-1-Contexto-Completo.mmd`](C4-Nivel-1-Contexto-Completo.mmd) |
| Nível 2 — Containers | [`C4-Nivel-2-Containers-Completo.mmd`](C4-Nivel-2-Containers-Completo.mmd) |
| Nível 3 — Componentes | [`C4-Nivel-3-Componentes-Completo.mmd`](C4-Nivel-3-Componentes-Completo.mmd) |
| Nível 4 — Código | [`C4-Nivel-4-Codigo-Completo.mmd`](C4-Nivel-4-Codigo-Completo.mmd) |
| Dinâmicas | [`C4-Dinamicas-Completo.mmd`](C4-Dinamicas-Completo.mmd) |
| Implantação | [`C4-Implantacao-Completo.mmd`](C4-Implantacao-Completo.mmd) |

Esses `.mmd` são exatamente os diagramas consolidados embutidos em
`index.html` (um por nível/visão), extraídos para edição no Mermaid Live ou
em qualquer ferramenta compatível.

## Páginas completas por nível/visão

| Nível/visão | Arquivo |
|---|---|
| Nível 1 — Contexto | [`C4-Nivel-1-Contexto-Completo.html`](C4-Nivel-1-Contexto-Completo.html) |
| Nível 2 — Containers | [`C4-Nivel-2-Containers-Completo.html`](C4-Nivel-2-Containers-Completo.html) |
| Nível 3 — Componentes | [`C4-Nivel-3-Componentes-Completo.html`](C4-Nivel-3-Componentes-Completo.html) |
| Nível 4 — Código | [`C4-Nivel-4-Codigo-Completo.html`](C4-Nivel-4-Codigo-Completo.html) |
| Dinâmicas | [`C4-Dinamicas-Completo.html`](C4-Dinamicas-Completo.html) |
| Implantação | [`C4-Implantacao-Completo.html`](C4-Implantacao-Completo.html) |

As páginas individuais carregam o `mermaid.min.js` que está nesta mesma pasta, então funcionam offline.

## Origem

Cópia de:

- `01-Documentos/Modelo-C4-Mermaid/C4-Por-Nivel.html` → `index.html`
- `01-Documentos/Modelo-C4-Mermaid/por-nivel/C4-*-Completo.html`
- `01-Documentos/Modelo-C4-Mermaid/por-nivel/mermaid.min.js`
- Os 6 `.mmd` foram extraídos dos blocos Mermaid de `C4-Por-Nivel.html`

O conteúdo dos diagramas é fiel ao original. Apenas os links de navegação
(capítulos, diagramas individuais e fontes `.mmd`/`.drawio`) foram ajustados
para apontar para a árvore original em `01-Documentos/`. Os arquivos originais
não foram alterados.
