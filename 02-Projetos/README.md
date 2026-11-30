# Modelo C4 — Plataforma Raiji

Modelo C4 completo dos três repositórios do sistema e dos serviços que participam da solução. **Cada diagrama é um arquivo `.drawio` independente**, organizado por nível C4.

> **Estado analisado:** 29/11/2026
>
> | Repositório | Branch | Commit |
> |---|---|---|
> | `AVXAE-CORE-MONOLITH` | `test/perf-escalabilidade` | `a1e2d3f` |
> | `MESSAGE-SERVICE` | `test/perf-escalabilidade` | `62f8bfe` |
> | `FRONT-PWA` | `test/perf-escalabilidade` | `d014128` |

📄 **[Análise geral do projeto](00-analise-geral.md)** — repositórios, serviços, integrações, dados, decisões e riscos.

---

## 1. Estrutura

```
projetos/
├── 01-contexto/
│   └── C4-Nivel-1-Contexto-Sistema.drawio
├── 02-containers/
│   ├── C4-Nivel-2-Containers-Aplicacao.drawio
│   └── C4-Nivel-2-Containers-Dados-Mensageria.drawio
├── 03-componentes/
│   ├── C4-Nivel-3-Componentes-Front-BFF.drawio
│   ├── C4-Nivel-3-Componentes-Monolito-Modulos.drawio
│   ├── C4-Nivel-3-Componentes-Monolito-Caronas.drawio
│   ├── C4-Nivel-3-Componentes-Monolito-Dinheiro.drawio
│   ├── C4-Nivel-3-Componentes-Monolito-Entregas.drawio
│   ├── C4-Nivel-3-Componentes-Chat.drawio
│   └── C4-Nivel-3-Componentes-Keycloak-Listener.drawio
├── 04-codigo/
│   ├── C4-Nivel-4-Codigo-Agregado-Carona.drawio
│   ├── C4-Nivel-4-Codigo-Agregado-Encomenda.drawio
│   ├── C4-Nivel-4-Codigo-Mural-Frete.drawio
│   ├── C4-Nivel-4-Codigo-Chat-Documentos.drawio
│   ├── C4-Nivel-4-Codigo-Usuarios-Empresas.drawio
│   ├── C4-Nivel-4-Codigo-Banco-Relacoes.drawio
│   └── C4-Nivel-4-Codigo-Estados.drawio
├── 05-dinamicas/
│   ├── C4-Dinamica-01-Login.drawio
│   ├── C4-Dinamica-02-Reserva-Aceite.drawio
│   ├── C4-Dinamica-03-Pagamento-Estorno.drawio
│   ├── C4-Dinamica-04-Carona-Grupo-Chat.drawio
│   ├── C4-Dinamica-05-Encomenda.drawio
│   ├── C4-Dinamica-06-Chat-Push.drawio
│   ├── C4-Dinamica-07-CNH.drawio
│   ├── C4-Dinamica-08-Repasse.drawio
│   └── C4-Dinamica-09-Ciclo-Usuario.drawio
├── 06-implantacao/
│   ├── C4-Implantacao-01-Local.drawio
│   ├── C4-Implantacao-02-AWS.drawio
│   └── C4-Implantacao-03-CICD.drawio
├── 07-casos-de-uso/
│   ├── Diagrama-Casos-de-Uso-Completo.puml|.svg|.png  # todos os 42 casos
│   ├── Diagrama-Casos-de-Uso-Visao-Geral.puml|.svg|.png
│   └── detalhados/                       # 6 diagramas por módulo (.puml/.svg/.png)
└── _fontes/
    └── mermaid/                  # fontes .mmd dos diagramas estruturais
```

**Convenção dos nomes:** `C4-Nivel-<1-4>-<Tipo>-<Assunto>.drawio`. Diagramas complementares usam `C4-Dinamica-...` e `C4-Implantacao-...`. Os casos de uso usam PlantUML (`Diagrama-Casos-de-Uso-*.puml`) com SVG/PNG renderizados.

---

## 2. Visão por nível

### Nível 1 — Contexto

[`01-contexto/`](01-contexto/)

Quem usa o Raiji e quais sistemas externos participam: Keycloak, Stripe, Mapbox, Firebase, APIs auxiliares (Resend, Infosimples, BrasilAPI, AdMob) e S3/RustFS.

### Nível 2 — Containers

[`02-containers/`](02-containers/)

- **Aplicação:** front/BFF (Next.js), Kong, monólito (Spring Boot), chat (Bun/Fastify) e Keycloak.
- **Dados:** PostgreSQL/PostGIS, MongoDB, RabbitMQ e S3/RustFS.

### Nível 3 — Componentes

[`03-componentes/`](03-componentes/)

- Front/BFF: telas → serviços → BFF → Kong.
- Monólito: módulos Maven (`common`, `security`, `users`, `rides`, `deliveries`, `app`).
- Caronas: publicação, reserva/aceite, ciclo de vida, capacidade e scheduler.
- Dinheiro: pagamento, estorno, cupom e repasse.
- Entregas: encomenda, mural e frete.
- Chat: rotas, auth, conversas, mensagens, eventos e S3.
- Keycloak: listener de usuários via RabbitMQ.

### Nível 4 — Código

[`04-codigo/`](04-codigo/)

Agregados de carona, encomenda, chat e usuários/empresas; relações principais do banco; máquinas de estado de carona, reserva e pagamento.

### Dinâmicas

[`05-dinamicas/`](05-dinamicas/)

Sequências ponta a ponta: login, reserva/aceite, pagamento/estorno, carona + grupo do chat, encomenda, chat/push, CNH, repasse e ciclo do usuário.

### Implantação

[`06-implantacao/`](06-implantacao/)

Docker Compose local, AWS (EC2 + ECR) e pipeline CI/CD com rollback e guardian.

---

### Casos de uso

[`07-casos-de-uso/`](07-casos-de-uso/)

O arquivo único [`Diagrama-Casos-de-Uso-Completo.png`](07-casos-de-uso/Diagrama-Casos-de-Uso-Completo.png) reúne os **42 casos de uso** em um só diagrama. As versões por módulo ficam em [`detalhados/`](07-casos-de-uso/detalhados/), e o catálogo completo está no [`README`](07-casos-de-uso/README.md).

---

## 3. Como abrir

No **draw.io Desktop**, no **app.diagrams.net** ou no VS Code com a extensão Draw.io:

1. **File → Open**
2. Escolha o `.drawio` do diagrama desejado.
3. Edite e salve.

Ou via linha de comando:

```bash
drawio projetos/01-contexto/C4-Nivel-1-Contexto-Sistema.drawio
```

Cada arquivo contém **uma única página**, então não há risco de alterar outro nível.

---

## 4. Como foi gerado

- Diagramas estruturais (níveis 1–4 e implantação): fontes Mermaid em [`_fontes/mermaid/`](_fontes/mermaid/), importadas pelo draw.io com layout **ELK** e salvas como XML nativo.
- Diagramas de banco e sequência: XML nativo do draw.io, com tabelas e lifelines desenhadas em coordenadas fixas.
- Todos os 29 arquivos foram exportados com o draw.io headless para validar abertura/renderização.

> Para regerar um diagrama estrutural:
> ```bash
> docker run --rm -v "$PWD/projetos/_fontes/mermaid:/data" \
>   rlespinasse/drawio-desktop-headless:latest \
>   -x -f xml --layout '[{"layout":"elkLayered","config":{"elk.direction":"RIGHT"}}]' \
>   -o /data/saida.drawio /data/C4-Nivel-2-Containers-Aplicacao.mmd
> ```

---

## 5. Resumo do sistema

| Repositório | Container | Papel |
|---|---|---|
| `AVXAE-CORE-MONOLITH` | Monólito | Usuários, caronas, encomendas, fretes, pagamentos, repasses e notificações |
| `MESSAGE-SERVICE` | Chat | Conversas diretas/grupo, mensagens, anexos e grupos de carona |
| `FRONT-PWA` | Front + BFF | Web/PWA/Android, login OIDC e ponte para o Kong |

**Infraestrutura:** Kong (entrada única), Keycloak (identidade), PostgreSQL/PostGIS, MongoDB, RabbitMQ, S3/RustFS, Prometheus/Grafana.
