# Plano de Teste — Raiji

| Campo | Valor |
|---|---|
| **Projeto** | Raiji — plataforma de caronas e entregas |
| **Disciplinas** | Teste de Software · Desenvolvimento de Sistemas · Gerenciamento de Projetos |
| **Versão** | 2.0 (entrega final) |
| **Data** | 29/11/2026 |
| **Responsáveis** | Equipe Raiji (papéis definidos na seção 9) |
| **Repositórios** | `AVXAE-CORE-MONOLITH`, `MESSAGE-SERVICE`, `FRONT-PWA` |
| **Branch avaliada** | `test/entrega-final` |

---

## 1. Objetivo

Definir **o que**, **como**, **quando** e **com quais critérios** a qualidade do Raiji é verificada, cobrindo:

- regras de negócio críticas (caronas, reservas, entregas, pagamentos, repasses);
- segurança e identidade (Keycloak/OIDC, JWT, papéis);
- integração assíncrona (RabbitMQ, DLQ, reprocessamento);
- experiência do usuário nos fluxos críticos (PWA desktop e mobile);
- desempenho, escalabilidade e resiliência sob falha;
- automação no pipeline de CI/CD.

O plano é **executável e rastreável**: cada critério aponta para um teste, um comando e uma evidência.

---

## 2. Sistema sob teste

### 2.1 Arquitetura

```
PWA (Next.js + BFF) ──► Kong :8000 ──► Monólito (Spring Boot) ──► PostgreSQL/PostGIS
        │                   │                    │
        │                   ├──► Chat (Bun/Fastify) ──► MongoDB
        │                   │            │
        └──► Keycloak ◄─────┘            └──► RabbitMQ (raiji.users / raiji.rides / raiji.chat)
                                                    │
                                              S3/RustFS (anexos)
```

### 2.2 Componentes e riscos principais

| Componente | Responsabilidade | Risco se falhar |
|---|---|---|
| `FRONT-PWA` | Interface, BFF, sessão OIDC, mapa, checkout | Usuário não consegue entrar/publicar/pagar |
| `AVXAE-CORE-MONOLITH` | Caronas, reservas, entregas, pagamentos, repasses | Preço errado, reserva perdida, dinheiro inconsistente |
| `MESSAGE-SERVICE` | Conversas, grupos de carona, anexos | Vazamento de conversa, anexo malicioso, notificação errada |
| Keycloak | Identidade, papéis, ciclo de usuário | Acesso indevido ou usuário órfão |
| RabbitMQ | Eventos entre serviços | Grupo de carona não criado, push perdido |
| PostgreSQL/MongoDB | Persistência | Perda de dados ou inconsistência entre serviços |

---

## 3. Escopo

### 3.1 Em escopo

1. **Autenticação e autorização** — login OIDC + PKCE, JWT, papéis (`PASSENGER`, `DRIVER`, `PF`, `PJ`, `admin`), isolamento entre usuários.
2. **Regras de carona** — publicação, busca com filtros, reserva, aceite/recusa, cancelamento, capacidade, bagagem, status e scheduler.
3. **Regras de entrega** — encomenda, mural, frete, códigos de coleta/entrega, tentativas, cancelamento e estorno.
4. **Dinheiro** — preço calculado no servidor, pagamento, estorno, cupom, repasse ao motorista.
5. **Chat** — conversa direta, grupo, mensagens, leitura, expiração, anexos (MIME/tamanho), permissões.
6. **Mensageria** — publicação/consumo nos três exchanges, idempotência, DLQ, retry e reprocessamento.
7. **Interface** — fluxos críticos na PWA (login, navegação, perfil, chat, validações de publicação).
8. **Desempenho** — endpoints críticos, comparação 1×N instâncias, latência e saturação.
9. **Pipeline** — build, análise estática, testes, cobertura, mutação (manual) e deploy.

### 3.2 Fora de escopo (nesta versão)

| Item | Justificativa |
|---|---|
| Aplicativo Android nativo (Capacitor) | Depende de build/emulador; o mesmo bundle web é coberto no E2E mobile |
| Integrações reais com Stripe, FCM, Infosimples, Resend e Mapbox | Custo/credenciais; usados *fakes* determinísticos nos testes |
| Teste de penetração formal | Fora do tempo da disciplina; há validações de segurança nos testes |
| Carga em múltiplos hosts | Ambiente único; limitação registrada no relatório de carga |
| Acessibilidade WCAG completa | Apenas verificações pontuais de papéis/labels |
| Migração de dados / backup | Não há rotina de backup automatizada no compose |

---

## 4. Estratégia e pirâmide de testes

### 4.1 Proporção adotada

| Camada | Quantidade | Papel |
|---|---:|---|
| Unitários + integração de serviço | 712 | Regras puras, validações, contratos de API, permissões |
| Integração de sistema (Testcontainers) | 155 executados | Jornada com Postgres/PostGIS e Keycloak reais |
| Sistema/E2E | 13 cenários (26 execuções) | Jornada real no navegador (desktop + mobile) |
| Transversais | mensageria, carga, mutação, observabilidade | Risco sistêmico e operacional |

```
            ┌───────────────────────────────┐
            │  E2E / Playwright (26)        │  topo enxuto: só fluxos de negócio
            ├───────────────────────────────┤
            │  Integração de sistema (155)  │  Testcontainers: Keycloak + PostGIS
            ├───────────────────────────────┤
            │  Unitários + integração (712) │  base larga: regras, contratos, telas
            └───────────────────────────────┘
      + mensageria (DLQ/retry) · carga (1×N) · mutação · observabilidade
```

### 4.2 Justificativa para a arquitetura distribuída

- **Base unitária larga** porque o domínio é rico em regras (preço, capacidade, códigos, status) e a mudança é frequente; testes rápidos dão feedback em segundos.
- **Integração forte** porque o risco maior não está na regra isolada, e sim no **contrato** entre PWA → BFF → Kong → serviços e nos eventos AMQP.
- **E2E enxuto** porque cada execução depende de Keycloak, Kong, banco e navegador: caro e frágil. Cobrimos apenas o que o usuário percebe (login, navegação, chat, validações).
- **Camadas transversais** porque microsserviços falham de formas que o teste funcional não vê: fila parada, consumidor lento, DLQ cheia, latência sob carga.
- **Mutação** para medir se os testes realmente detectam defeitos, não apenas executam linhas.

### 4.3 Técnicas aplicadas por nível

| Nível | Técnica | Como foi aplicada | Exemplo real |
|---|---|---|---|
| Unitário | **Partição de equivalência** | Divide entradas em classes válidas/inválidas | MIME de imagem, documento e áudio vs. SVG/HTML |
| Unitário | **Valor-limite** | Testa 0, 1, limite e limite+1 | Anexo de 9,9 / 10 / 10,1 MB; assentos = capacidade |
| Unitário | **Tabela de decisão** | Combina condições de negócio | `CnhDecision`: válida, vencida, suspensa, nome divergente, fonte indisponível |
| Unitário | **Teste de exceção** | Verifica erro esperado e mensagem | `ZodError`, `ResponseStatusException`, 409/415 |
| Integração | **Caixa-preta sobre API** | Entrada → status + corpo + efeito no banco | `POST /api/rides` → 201 + `PLANNED` + vaga criada |
| Integração | **Contrato de contrato** | Valida campos obrigatórios e formato | `/api/me` com `sub`, `email`, `realmRoles` |
| Integração | **Idempotência** | Repete a operação e compara estado | `user.created` repetido; `PUT /account-type` |
| Integração | **Isolamento de acesso** | Usuário B tenta acessar recurso de A | Conversa de terceiro → 404; veículo de outro → 403 |
| Mensageria | **Injeção de falha** | Payload inválido e consumidor parado | `user.created` sem `userId` → DLQ; chat parado → fila retém |
| Mensageria | **Reprocessamento** | Drenar DLQ, corrigir e republicar | `e2e-reprocess-<ts>` criado, DLQ zerada |
| E2E | **Fluxo do usuário** | Jornada real no navegador | Login OIDC → homepage → chat → mensagem |
| E2E | **Smoke de rotas** | Percorre rotas e coleta erros de console | 9 rotas, 0 erro |
| E2E | **Dois viewports** | Desktop e mobile | Chrome + Pixel 7 |
| Carga | **Carga fechada** | N usuários fixos com espera | 50 usuários/instância, 50–200 ms |
| Carga | **Saturação** | Sem espera, até o limite | 100 usuários/instância, 0–5 ms |
| Carga | **Comparação 1×N** | Mesma carga com 1, 2 e 4 réplicas | 321 → 632 → 1.225 req/s |
| Mutação | **Operadores Stryker** | Literal, condicional, aritmético, regex | `>` → `>=`, remoção de `^`/`$` |
| Regressão | **Quebra controlada** | Altera regra e mede detecção | Limite 10→20 MB + SVG permitido |

---

## 5. Ferramentas e infraestrutura

### 5.1 Stack por nível

| Nível | Ferramenta | Versão | Onde |
|---|---|---|---|
| Unitário/integração TS | **Vitest** + `@vitest/coverage-v8` | 4.1 (front) / 5.1 (chat) | FRONT-PWA, MESSAGE-SERVICE |
| Componentes React | Testing Library + jsdom | 16.3 / 31 | FRONT-PWA |
| Unitário/integração Java | JUnit 5, Mockito, AssertJ, RestAssured | Spring Boot 3.5.0 / Java 21 | AVXAE-CORE-MONOLITH |
| Integração com infra real | Testcontainers (PostgreSQL/PostGIS + Keycloak) | — | `raiji-app` |
| Cobertura Java | JaCoCo (gate 80% em `raiji-app`) | 0.8.12 | AVXAE-CORE-MONOLITH |
| E2E | **Playwright** | 1.65.1 | FRONT-PWA/e2e |
| Carga | **Locust** + pika | 2.32+ / 1.5 | `load-tests/` dos três repos |
| Mutação | **StrykerJS** | 10.1.1 | FRONT-PWA, MESSAGE-SERVICE |
| Observabilidade | Prometheus + Grafana + node-exporter + probe-exporter | 2.55 / 11.3 | `observability/` |
| CI/CD | GitHub Actions | — | `.github/workflows/` |
| Infra local | Docker Compose | — | `docker-compose.yml` |

### 5.2 Ambientes

| Ambiente | Uso | Como sobe |
|---|---|---|
| **Local** | Desenvolvimento e execução da suíte | `docker compose up -d` (Postgres, Keycloak, RabbitMQ, RustFS, Kong, app) + Mongo/chat + front |
| **CI (GitHub Actions)** | Build, lint, testes, cobertura, imagem | Workflows `ci.yml` dos três repositórios |
| **dev (AWS EC2)** | Deploy automático da `develop` | `deploy-dev.yml` → smoke → release |
| **homolog (AWS EC2)** | Deploy da `main`, validação final | `deploy-homolog.yml` → smoke → release |
| **Produção** | Demonstração da banca | URL do Kong (`http://<host>:<porta>`) |

> O E2E é parametrizado por `E2E_BASE_URL`: a mesma suíte roda em `localhost:3000`, em homolog ou em produção, sem alteração de código.

### 5.3 Dados de teste

| Serviço | Estratégia | Exemplos |
|---|---|---|
| Chat | **MongoDB em memória** por execução (`mongodb-memory-server`), limpo entre testes | usuários `user-a/b`, ObjectIds fixos |
| Front | **Fixtures + mocks de fetch**; nenhum dado real | sessão fake, respostas de API |
| Monólito (unit) | **Objetos de domínio + Mockito** | carona `PLANNED`, encomenda `PAID` |
| Monólito (IT) | **Testcontainers** com Postgres/PostGIS + Keycloak reais; usuários criados por teste | `e2e-<timestamp>` |
| E2E | **Seed do ambiente** + usuário `teste/teste123` | grupo de carona, perfil, notificações |
| Carga | **Seed de 50 passageiros + 20 motoristas** (`users.csv`) | massa sintética |
| Mensageria | Payloads válidos e inválidos construídos no teste | `user.created` sem `userId` |

**Critérios de seleção por técnica:**

| Técnica | Critério para escolher os dados |
|---|---|
| Partição de equivalência | Uma entrada representativa de cada classe válida e inválida (ex.: cada MIME permitido + um proibido) |
| Valor-limite | O valor imediatamente abaixo, no limite e acima (ex.: 9,9/10/10,1 MB; 4/4/5 assentos) |
| Tabela de decisão | Uma combinação por regra de decisão, incluindo combinações impossíveis (ex.: CNH suspensa + nome divergente) |
| Exceção | Entrada nula, vazia, tipo errado e formato inválido (UUID, ObjectId, data) |
| Integração | Dados mínimos para criar o agregado + um ator de outro tenant/usuário para provar isolamento |
| Mensageria | Payload válido, payload sem campo obrigatório, payload com tipo errado e reentrega |
| E2E | Massa semeada estável; um usuário de teste; nenhum dado sensível real |
| Carga | Massa sintética dimensionada (50 passageiros + 20 motoristas) e requisições idempotentes ou descartáveis |
| Mutação | Código de regra pura (sem I/O), para que o mutante seja morto por asserção e não por timeout |

**Princípios:** cada caso usa o **menor conjunto de dados** que exercita a regra; dados sensíveis nunca são versionados (apenas `.env.example`); a massa de IT é criada e destruída por execução; o E2E usa seed idempotente.

---

## 6. Critérios de entrada e saída

### 6.1 Testes unitários

| Critério | Definição |
|---|---|
| **Entrada** | Código commitado na branch de desenvolvimento; pipeline compilando; dependências instaladas |
| **Saída** | 100% dos testes passando; cobertura de linhas ≥ 80% no monólito (gate JaCoCo), ≥ 70% no front e ≥ 70% no chat (thresholds Vitest), com meta de 80% no chat |
| **Evidência** | Relatórios `surefire`, `coverage/` (lcov/html), logs em `../evidencias/cobertura/` |

### 6.2 Integração e mensageria

| Critério | Definição |
|---|---|
| **Entrada** | Docker Compose no ar (Postgres/PostGIS, RabbitMQ, Mongo, MinIO/RustFS, Kong); contratos de API definidos |
| **Saída** | Publicação e consumo validados nos três exchanges; falha do consumidor sem perda; payload inválido na DLQ; reprocessamento comprovado; ITs com taxa de sucesso ≥ 90% (falhas conhecidas registradas) |
| **Evidência** | `../evidencias/java-it/`, relatório de mensageria, comandos e saídas da seção 5 do documento 05 |

### 6.3 Sistema / E2E

| Critério | Definição |
|---|---|
| **Entrada** | Stack completo no ar; usuário de teste válido; navegador Chromium instalado |
| **Saída** | 100% dos cenários críticos passando em desktop e mobile; zero erro de console |
| **Evidência** | `../evidencias/e2e/` (HTML + JSON + JUnit) |

### 6.4 Carga e desempenho

| Critério | Definição |
|---|---|
| **Entrada** | Endpoints mapeados; volumetria definida (50–400 usuários por instância); métricas coletadas |
| **Saída** | Cenários estruturados e executados; curva 1×N; gargalo identificado com CPU/memória/latência |
| **Evidência** | `../evidencias/` + relatório de escalabilidade do repositório |

### 6.5 Mutação

| Critério | Definição |
|---|---|
| **Entrada** | Suíte verde e estável; escopo de mutação definido |
| **Saída** | Escore ≥ 60% (mínimo), meta ≥ 80%; mutantes sobreviventes analisados |
| **Evidência** | `../evidencias/mutacao-front/`, `../evidencias/mutacao-chat/` |

### 6.6 Regressão

| Critério | Definição |
|---|---|
| **Entrada** | Suíte completa verde; alteração proposital aplicada |
| **Saída** | Falhas detectadas e mensuradas; alteração revertida; suíte verde novamente |
| **Evidência** | `../evidencias/regressao/` |

### 6.7 Suspensão e retomada

- **Suspender** se o ambiente estiver indisponível por mais de 30 min, se o Keycloak não responder ou se a massa de dados estiver corrompida.
- **Retomar** após restaurar o ambiente, reexecutar o smoke e confirmar a massa.

### 6.8 Escopo executado nesta entrega

| Suíte | Comando | Execuções | Resultado | Evidência |
|---|---|---:|---|---|
| Front (Vitest) | `npm run coverage` | 238 | ✅ 238/238 | `../evidencias/cobertura/front-vitest.log` |
| Chat (Vitest) | `bun run coverage` | 134 | ✅ 134/134 | `../evidencias/cobertura/chat-vitest.log` |
| Monólito (unit) | `mvn test` | 340 | ⚠️ 339/340 | `../evidencias/java-it/unitarias-deliveries.log` |
| Monólito (IT) | `mvn verify -Dit.test='*IT'` | 155 | ⚠️ 140/155 (14 falhas, 1 skip) | `../evidencias/java-it/it-full.log` |
| E2E (Playwright) | `npx playwright test` | 26 | ✅ 26/26 | `../evidencias/e2e/` |
| Mutação (front/chat) | `npx stryker run` | 2 alvos | ✅ 79,44% / 86,84% | `../evidencias/mutacao-*` |
| Regressão | `bun run test` (com quebra) | 134 | ✅ detectou 5 falhas (3,73%) | `../evidencias/regressao/` |
| Mensageria/DLQ | RabbitMQ Management API | 3 cenários | ✅ retenção, DLQ e reprocesso | `../evidencias/mensageria/` |
| **Total** | — | **893** | **98,32%** | — |

---

## 7. Critério de conclusão do teste

O teste é considerado concluído quando:

1. todos os casos das camadas unitária, integração, E2E e mensageria estiverem com resultado **“Executado com sucesso”** (ou falha conhecida e aceita, registrada em incidente);
2. a cobertura atender aos limites da seção 6.1;
3. o escore de mutação estiver acima do mínimo;
4. o pipeline de CI/CD estiver verde;
5. o [Resumo de Teste](10-resumo-de-teste.md) estiver assinado pela equipe.

---

## 8. Cronograma

| Etapa | Período | Entregáveis |
|---|---|---|
| Planejamento | 01/09 – 29/09 | Escopo, pirâmide, ferramentas, critérios, casos iniciais |
| 1ª entrega | 29–30/09 | Documentos e arquitetura |
| Execução — unitários | 01/10 – 15/11 | Suítes JUnit/Vitest, cobertura |
| Execução — integração/mensageria | 15/11 – 22/11 | ITs, DLQ, load tests de mensageria |
| Execução — E2E e carga | 22/11 – 27/11 | Playwright, Locust 1×N, Grafana |
| Métricas avançadas | 27/11 – 29/11 | Mutação, regressão, incidentes |
| 2ª entrega | 29–30/11 | Relatórios finais e demonstração |

---

## 9. Papéis e responsabilidades

| Papel | Responsabilidade |
|---|---|
| **Gestão de projeto** | Kanban, prazos, riscos, comunicação |
| **Desenvolvimento — monólito** | Casos JUnit/IT, correções, JaCoCo |
| **Desenvolvimento — chat** | Casos Vitest, AMQP/DLQ, Stryker |
| **Desenvolvimento — front** | Casos Vitest, Playwright, acessibilidade básica |
| **Qualidade / DevOps** | Pipeline, cobertura, carga, observabilidade, relatórios |
| **Todos** | Code review (PR), commits convencionais, execução da suíte antes do merge |

> O repositório mantém o histórico de commits por integrante e o board Kanban, conforme exigido na orientação do projeto.

---

## 10. Matriz de rastreabilidade (risco → teste → evidência)

| Risco | Teste que protege | Evidência |
|---|---|---|
| Acesso indevido a dados de terceiros | `routes.test.ts`, `conversation.service`, `AutorizacaoAdminApiIT` | 03, 04 |
| Preço/reserva inconsistente | `RideApiIT`, `RidePassengerServiceTest`, `ReservaE2EIT` | 03, 09 |
| Pagamento/estorno errado | `PaymentServiceTest`, `RideRefundServiceTest`, `StripeRefundApiIT` | 03 |
| Encomenda perdida ou entregue a quem não deve | `DeliveryServiceTest`, `DeliveryCodesTest`, `BoardServiceTest` | 03, 02 |
| Anexo malicioso | `attachment-rules`, `message.service`, `routes.test` | 03, 07 |
| Grupo de carona duplicado/errado | `ride-events.test.ts`, `RideChatSnapshotTest` | 03, 05 |
| Evento perdido com consumidor fora | Teste de retenção + DLQ | 05 |
| Usuário excluído deixa dados órfãos | `user.service`, `user-events`, `deleteUserCascade` | 03 |
| Chat não escala | Locust 1×N | 06 |
| Regressão silenciosa | Suíte + mutação + regressão | 07, 08 |
| Deploy quebrado | CI + smoke + guardian | 12 |

---

## 11. Riscos do plano de teste

| Risco | Prob. | Impacto | Mitigação |
|---|---|---|---|
| Ambiente Docker instável | Média | Alto | Smoke antes da suíte; `depends_on` com healthcheck |
| Teste frágil (flaky) | Média | Médio | `workers: 1`, seletores por papel/label, retry só em CI |
| Massa de dados insuficiente | Média | Médio | Seed reproduzível (`users.csv`, scripts) |
| Integrações externas indisponíveis | Alta | Médio | Fakes determinísticos (Stripe, FCM, Infosimples) |
| Cobertura alta sem qualidade | Média | Alto | Mutação + revisão de mutantes sobreviventes |
| Tempo de execução | Média | Baixo | Paralelismo por módulo no CI, cache de dependências |

---

## 12. Aprovação

| Nome | Papel | Data | Assinatura |
|---|---|---|---|
| | Gestão de projeto | | |
| | Qualidade / DevOps | | |
| | Desenvolvimento | | |

---

## 13. Campos do modelo institucional de Plano de Teste

| Campo | Conteúdo |
|---|---|
| **Nome do projeto** | Raiji — Sistema de Apoio a Caronas e Entregas |
| **Pessoas envolvidas** | Equipe Raiji (papéis na seção 9) |
| **Funcionalidades/módulos** | Autenticação, perfil, caronas, reservas, entregas, mural, frete, chat, pagamentos, repasses, notificações |
| **Equipamentos/softwares** | Servidor Linux (Docker/EC2), navegador desktop e mobile, Java 21/Maven, Bun, Node 22, PostgreSQL/PostGIS, MongoDB, RabbitMQ, Keycloak, Kong |
| **Cronograma** | Seção 8 |
| **Local dos testes** | Ambiente local dockerizado da equipe; CI no GitHub Actions; ambientes dev/homolog na AWS; E2E parametrizável por `E2E_BASE_URL` |
| **Critério para considerar o teste finalizado** | Seção 7 (todos os casos com resultado “Executado com sucesso” ou falha aceita e registrada) |
| **Observações** | O relatório de incidentes é compartilhado com os desenvolvedores a cada alteração; são produzidos casos de teste, relatório de incidentes e relatório resumo de teste |
