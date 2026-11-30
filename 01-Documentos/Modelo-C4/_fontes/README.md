# Fontes e geração

Este diretório guarda as fontes Mermaid e os scripts que geram os `.mmd`. Os `.drawio` finais ficam nas pastas de nível.

## Scripts

| Script | Gera |
|---|---|
| `fontes_1_2.py` | contexto e containers |
| `fontes_3.py` | componentes |
| `fontes_4.py` | código, ER e estados |
| `fontes_5.py` | dinâmicas e implantação |
| `c4_style.py` | aplica a paleta, as boundaries e os estereótipos C4 nos `.mmd` |
| `finalizar.py` | converte os `.mmd` em `.drawio` e organiza por nível |

## Fluxo

```bash
# 1. gerar as fontes .mmd
python3 Documentos/Modelo-C4/_fontes/fontes_1_2.py
python3 Documentos/Modelo-C4/_fontes/fontes_3.py
python3 Documentos/Modelo-C4/_fontes/fontes_4.py
python3 Documentos/Modelo-C4/_fontes/fontes_5.py

# 2. converter uma fonte para draw.io
docker run --rm \
  -v "$PWD/Documentos/Modelo-C4/_fontes/mermaid:/data" \
  rlespinasse/drawio-desktop-headless:latest \
  -x -f xml \
  --layout '[{"layout":"elkLayered","config":{"elk.direction":"DOWN"}}]' \
  -o /data/saida.drawio /data/C4-Nivel-2-Containers-Aplicacao.mmd
```

Para diagramas muito grandes, a exportação para PNG pode estourar o renderer do container; a exportação para XML/SVG continua funcionando e o arquivo abre normalmente no draw.io.

## Convenções

- `flowchart` para contexto, containers, componentes, código, dinâmicas e implantação.
- `erDiagram` para as relações do PostgreSQL.
- Nós de estado usam `([...])`; arestas trazem a transição e a guarda.
- Cores e estereótipos seguem a notação C4 (`«person»`, `«system»`, `«container»`, `«component»`, `«database»`, `«queue»`, `«external system»`).
- A legenda completa está no [`../README.md`](../README.md).
