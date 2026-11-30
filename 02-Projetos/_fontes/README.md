# Fontes dos diagramas

Este diretório guarda as fontes **Mermaid** dos diagramas estruturais (contexto, containers, componentes, código e implantação).

Os arquivos `.drawio` correspondentes são gerados importando o `.mmd` no draw.io com layout ELK:

```bash
docker run --rm -v "$PWD:/data" rlespinasse/drawio-desktop-headless:latest \
  -x -f xml --layout '[{"layout":"elkLayered","config":{"elk.direction":"RIGHT"}}]' \
  -o /data/saida.drawio /data/C4-Nivel-2-Containers-Aplicacao.mmd
```

As páginas de **sequência** e o **ER** não usam Mermaid: foram geradas como XML nativo do draw.io, com lifelines e tabelas editáveis.
