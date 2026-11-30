# Modelo C4 — Plataforma Raiji

Modelo C4 da implementação atual dos três repositórios do sistema e dos serviços que participam da solução. São **38 diagramas**: 1 de contexto, 2 de containers, 11 de componentes, 10 de código, 10 dinâmicas e 4 de implantação. Cada diagrama é um arquivo **`.drawio` independente**, com uma única página, acompanhado da fonte **`.mmd`** que o gerou.

> **Estado analisado:** 29/11/2026
>
> | Repositório | Branch | Commit | Papel |
> |---|---|---|---|
> | `AVXAE-CORE-MONOLITH` | `test/perf-escalabilidade` | `a1e2d3f` | backend modular Java/Spring Boot |
> | `MESSAGE-SERVICE` | `test/perf-escalabilidade` | `62f8bfe` | chat Bun/Fastify com MongoDB |
> | `FRONT-PWA` | `test/perf-escalabilidade` | `d014128` | web/PWA/Android Next.js + BFF |

📄 **[Análise do sistema](00-analise-do-sistema.md)** — repositórios, containers, endpoints, dados, eventos, integrações, decisões e riscos.

🌐 **[Versão Mermaid JS](../Modelo-C4-Mermaid/index.html)** — os 38 diagramas com estereótipos C4, páginas individuais, índice navegável, visualização em uma única página e **um documento completo por nível**.

📦 **[Arquivo único por nível](../Modelo-C4-Mermaid/C4-Por-Nivel.html)** — um único HTML autossuficiente com **um diagrama consolidado para cada nível C4**.

🔁 **[Diagramas de sequência](../Diagramas-Sequencia/Sequencias-Projeto-Completo.html)** — 31 fluxos ponta a ponta cobrindo autenticação, caronas, encomendas, pagamentos, chat, repasses, exclusão, CI/CD e observabilidade.

🗄️ **[Modelo ER completo](../Modelo-Dados/Modelo-ER-Completo.html)** — PostgreSQL, MongoDB, Keycloak, S3 e a entidade lógica APP_USER em um único modelo de dados.

---

## 1. Estrutura

```
Documentos/Modelo-C4/
├── README.md
├── 00-analise-do-sistema.md
├── 01-contexto/
│   └── C4-Nivel-1-Contexto-Sistema.drawio
├── 02-containers/
│   ├── C4-Nivel-2-Containers-Aplicacao.drawio
│   └── C4-Nivel-2-Containers-Dados-Eventos.drawio
├── 03-componentes/
│   ├── C4-Nivel-3-Componentes-Front-PWA-BFF.drawio
│   ├── C4-Nivel-3-Componentes-Kong-Gateway.drawio
│   ├── C4-Nivel-3-Componentes-Monolito-Modulos.drawio
│   ├── C4-Nivel-3-Componentes-Monolito-Caronas.drawio
│   ├── C4-Nivel-3-Componentes-Monolito-Usuarios-Empresas-CNH.drawio
│   ├── C4-Nivel-3-Componentes-Monolito-Entregas-Mural-Frete.drawio
│   ├── C4-Nivel-3-Componentes-Monolito-Pagamentos-Estornos.drawio
│   ├── C4-Nivel-3-Componentes-Monolito-Repasses-Recompensas.drawio
│   ├── C4-Nivel-3-Componentes-Monolito-Notificacoes-Push.drawio
│   ├── C4-Nivel-3-Componentes-Chat.drawio
│   └── C4-Nivel-3-Componentes-Keycloak-Listener.drawio
├── 04-codigo/
│   ├── C4-Nivel-4-Codigo-Dominio-Carona.drawio
│   ├── C4-Nivel-4-Codigo-Dominio-Encomenda-Frete-Mural.drawio
│   ├── C4-Nivel-4-Codigo-Dominio-Usuario-Empresa-CNH.drawio
│   ├── C4-Nivel-4-Codigo-Dominio-Chat.drawio
│   ├── C4-Nivel-4-Codigo-Dominio-Pagamento-Repasse.drawio
│   ├── C4-Nivel-4-Codigo-Banco-Relacoes-Caronas-Dinheiro.drawio
│   ├── C4-Nivel-4-Codigo-Banco-Relacoes-Entregas-Usuarios.drawio
│   ├── C4-Nivel-4-Codigo-Estados-Carona-Pagamento.drawio
│   ├── C4-Nivel-4-Codigo-Estados-Encomenda-Mural-Frete.drawio
│   └── C4-Nivel-4-Codigo-Estados-Usuario-CNH-Empresa.drawio
├── 05-dinamicas/
│   ├── C4-Dinamica-01-Login-OIDC-PKCE.drawio
│   ├── C4-Dinamica-02-Busca-Reserva-Aceite-Pagamento.drawio
│   ├── C4-Dinamica-03-Ciclo-Carona-Grupo-Chat-Push.drawio
│   ├── C4-Dinamica-04-Encomenda-em-Carona.drawio
│   ├── C4-Dinamica-05-Mural-da-Regiao.drawio
│   ├── C4-Dinamica-06-Frete-Empresa.drawio
│   ├── C4-Dinamica-07-Chat-Anexos-S3-Push.drawio
│   ├── C4-Dinamica-08-CNH-Empresa-Roles.drawio
│   ├── C4-Dinamica-09-Estorno-Repasse.drawio
│   └── C4-Dinamica-10-Exclusao-Usuario.drawio
├── 06-implantacao/
│   ├── C4-Implantacao-01-Local-Docker.drawio
│   ├── C4-Implantacao-02-AWS-EC2-ECR.drawio
│   ├── C4-Implantacao-03-CICD-Guardian.drawio
│   └── C4-Implantacao-04-Observabilidade.drawio
└── _fontes/
    ├── README.md
    ├── fontes_1_2.py
    ├── fontes_3.py
    ├── fontes_4.py
    ├── fontes_5.py
    ├── c4_style.py             # aplica cores e estereótipos C4
    ├── finalizar.py            # converte .mmd em .drawio
    └── mermaid/                 # fontes .mmd de todos os diagramas
```

**Convenção dos nomes:** `C4-Nivel-<1-4>-<Tipo>-<Assunto>.drawio`. Dinâmicas usam `C4-Dinamica-...` e implantação usa `C4-Implantacao-...`. O nome do arquivo já informa o nível e o que o diagrama representa.

---

## 2. Visão por nível

### Nível 1 — Contexto

[`01-contexto/`](01-contexto/)

Quem usa o Raiji e de quais sistemas externos ele depende: Keycloak, Stripe, Mapbox, Firebase FCM, Resend, Infosimples, BrasilAPI, S3/RustFS e AdMob.

### Nível 2 — Containers

[`02-containers/`](02-containers/)

- **Aplicação:** navegador/PWA, app Android, FRONT-PWA (Next.js + BFF), Kong, monólito, chat, Keycloak e listener.
- **Dados e eventos:** PostgreSQL/PostGIS com `raiji_app` e `raiji_keycloak`, MongoDB `raiji`, RabbitMQ (`raiji.users`, `raiji.rides`, `raiji.chat`) e buckets S3/RustFS.

### Nível 3 — Componentes

[`03-componentes/`](03-componentes/)

- **Front/BFF:** 45 páginas do App Router, features de domínio, serviços, rotas BFF, gateway e plugins Capacitor.
- **Kong:** rotas declarativas, plugins JWT/CORS/preserve_host e upstreams.
- **Monólito:** módulos Maven e portas entre módulos; caronas; usuários/empresas/CNH; entregas/mural/frete; pagamentos/estornos; repasses/recompensas; notificações/push.
- **Chat:** plugins, módulos de usuários, conversas, grupos, mensagens e eventos.
- **Keycloak:** realm, clients, roles, listener de eventos e publisher RabbitMQ.

### Nível 4 — Código

[`04-codigo/`](04-codigo/)

Agregados e relações de carona, encomenda/frete/mural, usuário/empresa/CNH, chat e pagamento/repasse; relações do banco PostgreSQL em dois diagramas; máquinas de estado de carona/reserva/pagamento, encomenda/mural/frete e usuário/CNH/empresa.

### Dinâmicas

[`05-dinamicas/`](05-dinamicas/)

Dez fluxos ponta a ponta: login OIDC/PKCE, busca/reserva/aceite/pagamento, ciclo da carona com grupo do chat e push, encomenda em carona, mural da região, frete de empresa, chat com anexos no S3, CNH/empresa/roles, estorno/repasse e exclusão de usuário.

### Implantação

[`06-implantacao/`](06-implantacao/)

Docker Compose local, AWS (EC2 + ECR + S3), pipeline CI/CD com rollback e Guardian, e stack de observabilidade (Prometheus/Grafana/probe-exporter).

---

## 3. Como abrir

No **draw.io Desktop**, no **app.diagrams.net** ou no VS Code com a extensão Draw.io:

1. **File → Open**
2. Escolha o `.drawio` do diagrama desejado.
3. Edite e salve.

Ou via linha de comando:

```bash
drawio Documentos/Modelo-C4/02-containers/C4-Nivel-2-Containers-Aplicacao.drawio
```

Cada arquivo contém **uma única página**, então não há risco de alterar outro nível.

---


## 4. Estereótipos C4

Os diagramas usam os estereótipos da notação C4:

| Estereótipo | Uso |
|---|---|
| `«person»` | passageiro, motorista, empresa PJ e administrador |
| `«system»` | Plataforma Raiji |
| `«container»` | FRONT-PWA/BFF, Kong, monólito, chat, Keycloak e listener |
| `«component»` | controllers, services, features, módulos e plugins |
| `«database»` | PostgreSQL, MongoDB e S3/RustFS |
| `«queue»` | exchanges e filas RabbitMQ |
| `«external system»` | Stripe, Mapbox, FCM, Resend, Infosimples, BrasilAPI e AdMob |
| `«aggregate»`, `«entity»`, `«value object»` | agregados e objetos de domínio |
| `«enumeration»` | enums de status, tipo e modo |
| `«service»`, `«repository»` | serviços e repositórios |
| `«state»`, `«final state»`, `«failure»` | máquinas de estado |
| `«step»`, `«decision»`, `«outcome»`, `«failure»` | dinâmicas |
| `«deployment node»` | hosts e nós de implantação |
| `«note»` | guardas, restrições e observações |

As fronteiras usam preenchimento branco translúcido, borda cinza e rótulo no topo.

## 5. Legenda de cores

| Cor | Elemento C4 |
|---|---|
| Azul-escuro | pessoa / ator |
| Azul | sistema, container ou componente |
| Amarelo | armazenamento / dado |
| Laranja | exchange, fila ou tópico |
| Cinza | sistema externo |
| Verde | estado final / resultado esperado |
| Vermelho | estado de erro, cancelamento ou estorno |
| Amarelo-claro | nota, guarda de negócio ou decisão |

Nos diagramas de dinâmica, os números indicam a ordem do fluxo; setas pontilhadas indicam evento assíncrono, callback ou relação lógica sem chamada HTTP direta.

---

## 6. Como foi gerado

1. As fontes Mermaid ficam em [`_fontes/mermaid/`](_fontes/mermaid/) e são geradas pelos scripts `_fontes/fontes_*.py`.
2. Cada `.mmd` foi importado pelo draw.io headless com layout **ELK** e salvo como XML nativo.
3. Todos os `.drawio` foram validados por conversão headless (XML/SVG). Diagramas muito grandes podem não gerar PNG no container por limite de memória do renderer, mas abrem normalmente no draw.io.
4. O estado dos repositórios (branch e commit) está no topo deste README e na análise.

Para regerar um diagrama estrutural:

```bash
docker run --rm \
  -v "$PWD/Documentos/Modelo-C4/_fontes/mermaid:/data" \
  rlespinasse/drawio-desktop-headless:latest \
  -x -f xml \
  --layout '[{"layout":"elkLayered","config":{"elk.direction":"DOWN"}}]' \
  -o /data/saida.drawio /data/C4-Nivel-2-Containers-Aplicacao.mmd
```

---

## 7. Resumo do sistema

| Repositório | Container | Papel |
|---|---|---|
| `AVXAE-CORE-MONOLITH` | Monólito Spring Boot | usuários, veículos, CNH, empresas, caronas, reservas, bagagem, encomendas, mural, frete, pagamentos, estornos, repasses, recompensas, notificações e push |
| `MESSAGE-SERVICE` | Chat Bun/Fastify | conversas diretas e grupos, mensagens, anexos no S3, grupos de carona, expiração e eventos |
| `FRONT-PWA` | Front + BFF Next.js | web/PWA/Android, login OIDC, 45 páginas, BFF para monolito/chat/Keycloak, Mapbox, Stripe.js, AdMob e push |

**Infraestrutura:** Kong (entrada única), Keycloak (identidade), PostgreSQL/PostGIS, MongoDB, RabbitMQ, S3/RustFS, Prometheus/Grafana.
