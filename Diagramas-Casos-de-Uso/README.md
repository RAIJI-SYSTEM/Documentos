# Raiji — Diagrama de Casos de Uso (visão completa)

Versão em Mermaid.js do diagrama consolidado de casos de uso da plataforma Raiji.

![Diagrama de casos de uso](Raiji-Casos-de-Uso.png)

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [`Raiji-Casos-de-Uso.mmd`](Raiji-Casos-de-Uso.mmd) | Fonte Mermaid editável |
| [`Raiji-Casos-de-Uso.svg`](Raiji-Casos-de-Uso.svg) | Versão vetorial |
| [`Raiji-Casos-de-Uso.png`](Raiji-Casos-de-Uso.png) | Versão raster para apresentação |
| [`render-casos-de-uso.js`](render-casos-de-uso.js) | Renderiza e endireita as arestas |

O diagrama tem 22 casos de uso, 7 atores humanos e 8 sistemas externos, com
generalizações de ator, associações e dependências `«include»`.

> O diagrama de origem usa **Rajji**. Aqui o nome foi padronizado como **Raiji**,
> como nos demais documentos do projeto.

## Requisitos de renderização

- **Mermaid 12.4.1 ou superior** — o diagrama usa `usecase-beta` (12.0+).
- O `mermaid.min.js` local em `Diagramas-C4-Completos/` foi atualizado para a
  versão **12.4.1**, que já renderiza `usecase-beta`. Os arquivos SVG/PNG deste
  diretório foram gerados com essa versão.
- O layout usa grid com **uma única coluna de casos de uso**, mantendo todos os
  balões amarelos na mesma linha e direção. O roteador do grid calcula caminhos
  ortogonais; o script `render-casos-de-uso.js` remove os pontos intermediários e
  reposiciona os rótulos, gerando arestas realmente retas.
- Para regerar os assets:

  ```bash
  node render-casos-de-uso.js
  ```

  O script usa o Playwright em `../../FRONT-PWA/e2e/node_modules`.

## Observações sobre a sintaxe

- A sintaxe nativa `..> : include` do `usecase-beta` só aceita casos de uso nas
  duas pontas. Como os destinos aqui são atores de sistema (Keycloak, Stripe etc.),
  as dependências foram representadas como associações rotuladas `«include»` e
  estilizadas com linha tracejada.
- O título **Raiji — Caronas e Entregas** usa preenchimento com NBSP para
  contornar o corte de texto que o `systemBoundary` sofre no Mermaid 12.4.1.
- A ordem dos sistemas externos é: **Keycloak, FCM, S3/RustFS, RabbitMQ,
  Stripe, Mapbox, Infosimples e BrasilAPI**.
- Os casos de uso ficam em uma única coluna vertical, organizados em faixas na
  ordem **Visitante → Usuário → Passageiro → Motorista → Remetente → Empresa →
  Administrador**. Cada ator é alinhado ao início da sua faixa, e os sistemas
  externos ficam na coluna da direita.
- Casos compartilhados aparecem uma única vez, na faixa do primeiro ator da ordem
  que os utiliza; os demais atores têm linhas até esse balão.
- A herança segue a imagem: **Passageiro** e **Empresa** convergem para uma única
  seta em **Usuário autenticado** por um leque à esquerda; **Motorista** herda de
  **Passageiro** por uma linha vertical própria. **Remetente** não possui linha de
  herança.
- Todas as linhas usam a mesma cor das linhas `«include»` tracejadas:
  **#1f2d3d**. Isso vale para associações, herança, nomes e glifos dos atores.
- As linhas de associação e os ramos de herança saem do **centro do glifo** de
  cada ator, e não da mão ou da lateral do boneco.
- As linhas `«include»` terminam no **centro do glifo** do sistema externo e são
  desenhadas acima dos nós, para a chegada ao centro ficar visível.
- Os rótulos `«include»` ficam **sobre a própria linha**, o mais perto possível do
  balão amarelo de origem. Se dois rótulos colidirem, um deles desliza ao longo
  da sua linha até encontrar espaço livre.
- As associações que estavam soltas na imagem (chat e notificações) foram ligadas
  ao ator genérico **Usuário autenticado** para que todos os casos de uso tenham
  um ator.
- **Relações de herança:** `Aprovar CNH` está associado ao **Administrador**;
  **Motorista** herda de **Passageiro**, como no diagrama original. Por isso a
  associação **Motorista → Cancelar reserva** não é repetida: ela é herdada de
  Passageiro.
