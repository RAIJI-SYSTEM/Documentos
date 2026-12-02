# Documentos Consolidados — Projeto Raiji

Este diretório reúne a documentação do projeto em um único lugar. O artefato
principal é a **visão geral consolidada**, que compila todos os documentos em
ordem e renderiza os diagramas.

## Comece por aqui

| Arquivo | Conteúdo |
|---|---|
| `VISAO-GERAL-DOCUMENTOS.html` | Documento único com índice, todos os textos e diagramas |
| `VISAO-GERAL-DOCUMENTOS.md` | Mesma compilação em Markdown |
| `Documentos-Servicos/AVXAE-CORE-MONOLITH/VISAO-E-REQUISITOS.md` | Visão, requisitos funcionais/não funcionais e arquitetura |
| `Documentos-Servicos/ENTREGA-GOVERNANCA-E-RASTREABILIDADE.md` | Governança, Git Flow, Kanban, commits e RACI |
| `planos de texte/` | Documentos numerados de qualidade (plano, casos, relatórios) |
| `testes/` | Evidências de execução (cobertura, E2E, mutação, carga) |
| `Entidade relacionamento/`, `Diagramas-Sequencia-Mermaid/`, `Diagramas-C4-Completos/` | Diagramas |

## Regenerar

```bash
node render-diagramas.js      # renderiza os .mmd em PNG/SVG
python3 gerar-visao-geral.py  # compila MD e HTML
```
