# Documentos Consolidados — Projeto Raiji

**Pasta única com toda a documentação do projeto** (cópia fiel dos originais).
**Consolidado em:** 30/11/2026
**Total:** 384 arquivos (383 copiados + este índice) · ~48 MB

> Os arquivos originais **permanecem intactos** em `Documentos/`, `projetos/`,
> `AVXAE-CORE-MONOLITH/`, `FRONT-PWA/` e `MESSAGE-SERVICE/`.
> A cópia preserva a estrutura interna de cada pasta para não quebrar links
> relativos (HTMLs que carregam `mermaid.min.js` e `.mmd`, READMEs que apontam
> para diagramas etc.).
> Foram excluídas apenas dependências e artefatos de build:
> `node_modules`, `.venv`, `.git`, `.next`, `target`, `coverage`, `__pycache__`, `*.pyc`.

---

## 1. Estrutura

```
Documentos-Consolidados/
├── 00-LEIA-ME.md                ← este índice
├── 01-Documentos/               ← Documentos/ (qualidade, evidências, C4, sequência, ER)
├── 02-Projetos/                 ← projetos/ (C4 em .drawio, requisitos funcionais, análise geral)
└── 03-Repositorios/             ← documentação interna de cada repositório
    ├── AVXAE-CORE-MONOLITH/
    ├── FRONT-PWA/
    └── MESSAGE-SERVICE/
```

| Pasta | Arquivos | Conteúdo |
|---|---:|---|
| `01-Documentos/` | 286 | 21 docs de qualidade, evidências de testes, C4 (.drawio), C4 Mermaid (HTML interativo), 31 diagramas de sequência, modelo de dados ER |
| `02-Projetos/` | 82 | Modelo C4 completo (29 `.drawio`), 42 requisitos funcionais (PlantUML/SVG/PNG), análise geral do sistema |
| `03-Repositorios/` | 15 | READMEs, API, arquitetura, deploy, observabilidade, testes de carga e guias de agentes de cada repo |

---

## 2. O que há em cada seção

### 2.1 `01-Documentos/`

| Caminho | Conteúdo |
|---|---|
| `README.md` | Porta de entrada da documentação, números principais e reprodução rápida |
| `ENTREGA-GOVERNANCA-E-RASTREABILIDADE.md` | **Resumo da documentação, checklist da entrega, governança e RACI** (mapa, números-chave e pendências) |
| `RELATORIO-TESTES.md` | Relatório técnico da 1ª rodada de qualidade |
| `qualidade/` | **21 documentos**: plano de teste, casos, cobertura, E2E, mensageria/resiliência, carga, mutação, regressão, incidentes, resumos, CI/CD, custos/riscos, RACI, avaliação técnica, visão/requisitos, técnicas por nível, comparativo 1×N, gargalos Grafana, governança/Git Flow/Kanban |
| `evidencias/` | Logs e relatórios reais: cobertura (JSON/log), mutação (HTML/JSON), E2E (HTML/XML/JSON), Java IT, mensageria/DLQ, regressão, carga/escalabilidade, workflows de CI |
| `Modelo-C4/` | **Versão mais recente (30/11, 00:56)** do modelo C4: 38 `.drawio` + análise do sistema + fontes Mermaid |
| `Modelo-C4-Mermaid/` | Versão navegável em HTML (abre no navegador, sem instalar nada): `index.html`, `todos.html`, `C4-Por-Nivel.html` e páginas por nível |
| `Diagramas-Sequencia/` | 31 sequências `.mmd` + `Sequencias-Projeto-Completo.html` + cobertura |
| `Modelo-Dados/` | ER PostgreSQL (caronas/dinheiro, empresas/entregas), MongoDB/Keycloak/S3 e `Modelo-ER-Completo.html` |

### 2.2 `02-Projetos/`

| Caminho | Conteúdo |
|---|---|
| `README.md` | Visão do modelo C4, níveis, como abrir no draw.io |
| `00-analise-geral.md` | Análise geral: repositórios, serviços, integrações, dados, decisões e riscos |
| `01-contexto/` … `06-implantacao/` | 29 diagramas `.drawio` (contexto, containers, componentes, código, dinâmicas, implantação) |
| `07-casos-de-uso/` | Diagrama único com **42 requisitos funcionais** (`.puml/.svg/.png`) + 6 diagramas por módulo em `detalhados/` |

> **Atenção — duas gerações de C4:** `02-Projetos/` é a geração anterior (30/11, 00:08);
> `01-Documentos/Modelo-C4/` é a mais recente (30/11, 00:56) e tem mais diagramas.
> Ambas foram preservadas para não perder histórico.

### 2.3 `03-Repositorios/`

| Repositório | Arquivos |
|---|---|
| `AVXAE-CORE-MONOLITH/` | `README.md`, `docs/API.md`, `docs/ARQUITETURA.md`, `docs/DEPLOY.md`, `observability/README.md`, `observability/RELATORIO-ESCALABILIDADE.md` |
| `FRONT-PWA/` | `README.md`, `AGENTS.md`, `CLAUDE.md`, `ai/claude.md`, `tree.txt`, `load-tests/README.md`, `load-tests/SCALE.md` |
| `MESSAGE-SERVICE/` | `load-tests/README.md`, `load-tests/SCALE.md` (o repositório não possui README próprio) |

---

## 3. Por onde começar

1. **Banca / visão executiva:** `01-Documentos/qualidade/11-resumo-executivo.md`
2. **Apresentação/demo:** `01-Documentos/qualidade/15-resultados-parciais-licoes-demo.md`
3. **Arquitetura navegável (abrir no navegador):** `01-Documentos/Modelo-C4-Mermaid/index.html`
4. **Diagramas editáveis:** `01-Documentos/Modelo-C4/**/*.drawio` (draw.io) e `02-Projetos/07-casos-de-uso/`
5. **Qualidade e evidências:** `01-Documentos/qualidade/` + `01-Documentos/evidencias/`
6. **Diagnóstico técnico:** `01-Documentos/qualidade/16-avaliacao-tecnica-do-projeto.md`

---

## 4. Números principais do projeto

| Indicador | Resultado |
|---|---:|
| Execuções automatizadas | 893 |
| Taxa de sucesso | 98,32% (877/892, 1 ignorado) |
| Cobertura de linhas (front / chat) | 98,5% / 89,9% |
| Mutação (front / chat) | 79,4% / 86,8% |
| E2E (desktop + mobile) | 26/26 |
| Regressão (quebra proposital) | 5/134 = 3,73% |
| Carga 1×N (moderada) | 321 → 632 → 1.225 req/s |

---

## 5. Inventário por tipo de arquivo

| Tipo | Qtd. | Uso |
|---|---:|---|
| `.mmd` | 130 | Fontes Mermaid (C4 + sequências + dados) |
| `.drawio` | 67 | Diagramas editáveis no draw.io |
| `.md` | 62 | Relatórios, READMEs, planos e análises |
| `.html` | 52 | Visualizações navegáveis e relatórios de evidência |
| `.svg` / `.png` | 8 / 8 | Requisitos funcionais renderizados |
| `.puml` | 8 | Fontes PlantUML dos requisitos funcionais |
| `.log` / `.json` / `.xml` | 9 / 6 / 1 | Evidências de execução (testes, mutação, E2E) |
| `.yml` | 5 | Workflows de CI copiados como evidência |
| `.py` | 13 | Geradores das fontes Mermaid/ER (em `_fontes/`) |
| `.js` | 8 | `mermaid.min.js` (biblioteca offline dos HTMLs) |
| `.txt` | 1 | `FRONT-PWA/tree.txt` (árvore do front) |

---

## 6. Observações da análise

- **Duplicação intencional:** `mermaid.min.js` é repetido em cada subpasta HTML
  (~3,5 MB cada) para que as páginas funcionem offline/portáteis. Isso explica a
  maior parte dos ~48 MB.
- **Links relativos preservados:** os HTMLs continuam funcionando ao abrir
  diretamente no navegador a partir desta pasta.
- **Nada foi removido nem movido:** esta pasta é somente uma consolidação por cópia;
  os repositórios e suas documentações originais seguem inalterados.
