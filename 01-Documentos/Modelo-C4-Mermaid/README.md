# Modelo C4 — versão Mermaid JS

Versão navegável do modelo C4 da plataforma Raiji, gerada a partir das mesmas fontes Mermaid do modelo principal. Cada diagrama tem:

- um arquivo **`.mmd`** com a fonte Mermaid;
- uma página **`.html`** independente que renderiza o diagrama com **Mermaid JS**;
- links para o `.mmd` e para a versão **`.drawio`** equivalente.

O modelo draw.io original continua em [`../Modelo-C4`](../Modelo-C4). Esta pasta não substitui aquela; é a versão Mermaid JS.

## Arquivo único

[`C4-Por-Nivel.html`](C4-Por-Nivel.html) — **um único arquivo HTML autossuficiente** com **um diagrama consolidado para cada nível**:

- Nível 1 — Contexto;
- Nível 2 — Containers;
- Nível 3 — Componentes;
- Nível 4 — mapa de código/domínio;
- Dinâmicas — jornada ponta a ponta;
- Implantação — local, AWS, CI/CD e observabilidade.

Não é a colagem dos 38 diagramas individuais: cada seção sintetiza o nível em um único diagrama C4, com os principais containers, componentes, dados e relações. Mermaid JS vai embutido, sem CDN e sem `mermaid.min.js` externo. Basta abrir no navegador, compartilhar, arquivar ou imprimir em PDF.


## Estilo e estereótipos C4

Todos os nós usam a paleta e os estereótipos da notação C4:

| Estereótipo | Uso | Cor |
|---|---|---|
| `«person»` | passageiro, motorista, empresa, administrador | azul-escuro `#08427B` |
| `«system»` | Plataforma Raiji | azul `#1168BD` |
| `«container»` | front/BFF, Kong, monólito, chat, Keycloak, listener | azul `#438DD5` |
| `«component»` | controllers, services, features, módulos, plugins | azul-claro `#85BBF0` |
| `«database»` | PostgreSQL, MongoDB, S3/RustFS | amarelo `#F5DA81` |
| `«queue»` | exchanges e filas RabbitMQ | laranja `#E8A87C` |
| `«external system»` | Stripe, Mapbox, FCM, Resend, Infosimples, BrasilAPI, AdMob | cinza `#8C8C8C` |
| `«aggregate»`, `«entity»`, `«value object»` | agregados e objetos de domínio | azul/amarelo |
| `«enumeration»` | enums de status, tipo e modo | azul-claro |
| `«service»`, `«repository»` | serviços e repositórios de código | verde/terracota |
| `«state»`, `«final state»`, `«failure»` | máquinas de estado | azul, verde, vermelho |
| `«step»`, `«decision»`, `«outcome»`, `«failure»` | dinâmicas | azul-claro, amarelo, verde, vermelho |
| `«deployment node»` | host, EC2, máquina local | verde-claro |
| `«note»` | guardas, restrições e observações | amarelo-claro |

As fronteiras (`subgraph`) usam preenchimento branco translúcido, borda cinza e rótulo no topo, no estilo de limites C4.

## Como abrir

Abra [`index.html`](index.html) no navegador. Ele lista os 38 diagramas por nível e permite filtrar por título ou nome do arquivo.

Cada página tem controles de visualização: **Ajustar** (cabe na largura), **100%** (tamanho natural, com rolagem), **−/+** (zoom de 25% a 300%) e um indicador do zoom atual. Diagramas muito largos abrem em 100% para manter o texto legível.

Para consultar a galeria com os 38 diagramas individuais (referência detalhada, não o arquivo consolidado):

- [`todos.html`](todos.html)

## Documentos completos por nível

Cada nível tem **um único documento** com todos os seus diagramas juntos, em ordem de leitura, com sumário, links para a página individual, `.mmd` e `.drawio`:

| Nível | Documento | Diagramas |
|---|---|---:|
| Nível 1 — Contexto | [`por-nivel/C4-Nivel-1-Contexto-Completo.html`](por-nivel/C4-Nivel-1-Contexto-Completo.html) | 1 |
| Nível 2 — Containers | [`por-nivel/C4-Nivel-2-Containers-Completo.html`](por-nivel/C4-Nivel-2-Containers-Completo.html) | 2 |
| Nível 3 — Componentes | [`por-nivel/C4-Nivel-3-Componentes-Completo.html`](por-nivel/C4-Nivel-3-Componentes-Completo.html) | 11 |
| Nível 4 — Código | [`por-nivel/C4-Nivel-4-Codigo-Completo.html`](por-nivel/C4-Nivel-4-Codigo-Completo.html) | 10 |
| Dinâmicas | [`por-nivel/C4-Dinamicas-Completo.html`](por-nivel/C4-Dinamicas-Completo.html) | 10 |
| Implantação | [`por-nivel/C4-Implantacao-Completo.html`](por-nivel/C4-Implantacao-Completo.html) | 4 |

Esses documentos usam os diagramas em largura ajustada para leitura em sequência. Para zoom e navegação detalhada, use a página individual de cada diagrama.

Cada página individual pode ser aberta direto, por exemplo:

```text
02-containers/C4-Nivel-2-Containers-Aplicacao.html
03-componentes/C4-Nivel-3-Componentes-Monolito-Caronas.html
04-codigo/C4-Nivel-4-Codigo-Estados-Carona-Pagamento.html
05-dinamicas/C4-Dinamica-09-Estorno-Repasse.html
```

O arquivo `mermaid.min.js` é copiado para cada pasta de nível para que as páginas funcionem abertas diretamente via `file://`; não é necessário CDN nem internet para renderizar. Por isso a pasta ocupa cerca de 25 MB.

> Se o navegador bloquear o carregamento de scripts locais via `file://`, rode um servidor simples na pasta:
>
> ```bash
> cd Documentos/Modelo-C4-Mermaid
> python3 -m http.server 8080
> ```
>
> Depois abra `http://localhost:8080/`.

## Estrutura

```text
Documentos/Modelo-C4-Mermaid/
├── README.md
├── C4-Por-Nivel.html           # arquivo único com 1 diagrama consolidado por nível
├── index.html                  # índice navegável
├── todos.html                  # todos os diagramas em uma página
├── manifest.json               # metadados dos 38 diagramas
├── mermaid.min.js              # Mermaid 11 local
├── 01-contexto/
│   ├── C4-Nivel-1-Contexto-Sistema.mmd
│   └── C4-Nivel-1-Contexto-Sistema.html
├── 02-containers/
├── 03-componentes/
├── 04-codigo/
├── 05-dinamicas/
├── 06-implantacao/
├── por-nivel/
│   ├── C4-Nivel-1-Contexto-Completo.html
│   ├── C4-Nivel-2-Containers-Completo.html
│   ├── C4-Nivel-3-Componentes-Completo.html
│   ├── C4-Nivel-4-Codigo-Completo.html
│   ├── C4-Dinamicas-Completo.html
│   ├── C4-Implantacao-Completo.html
│   └── mermaid.min.js
└── _fontes/
    ├── gerar.py                # regenera as páginas individuais e o índice
    ├── gerar_por_nivel.py      # regenera os documentos completos por nível
    └── gerar_completo.py       # regenera o arquivo único com tudo
```

## Diagramas

| Nível | Quantidade | Conteúdo |
|---|---:|---|
| 01-contexto | 1 | pessoas e sistemas externos |
| 02-containers | 2 | aplicação e dados/eventos |
| 03-componentes | 11 | front/BFF, Kong, módulos do monólito, domínios, chat e Keycloak |
| 04-codigo | 10 | agregados, ER do PostgreSQL e máquinas de estado |
| 05-dinamicas | 10 | login, reserva/pagamento, carona/chat, encomenda, mural, frete, anexos, CNH, estorno/repasse e exclusão |
| 06-implantacao | 4 | Docker local, AWS, CI/CD e observabilidade |

## Como foi gerado

```bash
python3 Documentos/Modelo-C4-Mermaid/_fontes/gerar.py
python3 Documentos/Modelo-C4-Mermaid/_fontes/gerar_por_nivel.py
```

O script lê as fontes de `../Modelo-C4/_fontes/mermaid/`, copia os `.mmd` para as pastas de nível, gera uma página HTML para cada diagrama, o índice, a página com todos os diagramas e o `manifest.json`.

Os títulos das páginas são lidos dos arquivos `.drawio` equivalentes, garantindo que as duas versões usem o mesmo nome.

## Observações

- A renderização usa Mermaid 11 com `securityLevel: "loose"` para preservar `<br/>` e rótulos HTML.
- Diagramas grandes podem demorar alguns segundos para renderizar em `todos.html`; as páginas individuais são mais leves.
- O estado analisado é o mesmo do modelo principal: **29/11/2026**, commits `a1e2d3f` (monólito), `62f8bfe` (chat) e `d014128` (front).
- A análise técnica completa está em [`../Modelo-C4/00-analise-do-sistema.md`](../Modelo-C4/00-analise-do-sistema.md).
