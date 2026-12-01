# Visão, Requisitos e Arquitetura — Síntese

**Documento:** 17 · **Data:** 29/11/2026
**Objetivo:** consolidar, em um único artefato, a visão do produto, os requisitos identificados no código/testes e a arquitetura — base para o Plano de Teste e para a rastreabilidade.
**Complementa:** `projetos/` (modelo C4 completo) e `AVXAE-CORE-MONOLITH/docs/ARQUITETURA.md`.

---

## 1. Visão do produto

**Problema:** organizar caronas e entregas em uma única plataforma, com pagamento, chat e gestão de motoristas, em um contexto de mobilidade urbana.

**Proposta:** uma PWA (web e Android) que conecta passageiros, motoristas, remetentes e empresas, com:

- busca e publicação de caronas;
- reserva com bagagem e pagamento;
- envio de encomendas (mural, frete e códigos de coleta/entrega);
- chat por conversa direta e grupo de carona;
- repasses e recompensas para motoristas;
- identidade e papéis via Keycloak.

**Público:** passageiros, motoristas, empresas (PJ) e administradores.

**Fora do escopo:** transporte público, logística de longa distância, frota própria e marketplace de veículos.

---

## 2. Atores e casos de uso

| Ator | Casos de uso principais |
|---|---|
| **Visitante** | Login/cadastro, recuperar senha |
| **Passageiro** | Buscar carona, reservar, pagar, cancelar, avaliar, conversar |
| **Motorista** | Cadastrar veículo/CNH, publicar carona, aceitar reservas, iniciar/finalizar, receber repasse |
| **Remetente** | Criar encomenda, publicar no mural, acompanhar, confirmar entrega |
| **Empresa (PJ)** | Publicar fretes, gerenciar membros, contratar entregas |
| **Administrador** | Aprovar CNH, gerenciar repasses, consultar painéis |

### 2.1 Casos de uso (visão)

| Módulo | Casos de uso | IDs |
|---|---|---|
| Conta e acesso | Autenticar, cadastrar-se, completar perfil, veículo, CNH, contato, conta | UC01–UC08 |
| Caronas | Publicar, buscar, reservar, aceitar/recusar, cancelar, iniciar/finalizar, histórico | UC09–UC15 |
| Pagamento | Pagar reserva/encomenda, cupom, estorno, repasse | UC16–UC20, UC32 |
| Entregas | Criar encomenda, mural, frete, coleta/entrega, cancelar, empresa/CNPJ | UC21–UC31 |
| Chat | Abrir conversa, grupo, mensagem, anexo, leitura, sincronização | UC33–UC38 |
| Notificações/Admin | Push, notificações, preferências, painéis/auditoria | UC39–UC42 |

O detalhamento visual está em `projetos/05-dinamicas/` (9 diagramas de sequência) e em `projetos/07-casos-de-uso/` (diagrama único com os 42 casos + versões por módulo + catálogo).

---

## 3. Requisitos funcionais (síntese rastreável)

> Numeração conforme aparece no código/testes; não é exaustiva.

| ID | Requisito | Evidência de teste |
|---|---|---|
| RF02 | Cadastro de veículos | `VehicleApiIT`, `VehicleServiceTest` |
| RF06 | Solicitação de reservas | `RideRequestApiIT`, `ReservaE2EIT` |
| RF21/RF25/RF30 | Entregas: pedido, aceite, ciclo | `EncomendaFluxoApiIT`, `DeliveryServiceTest` |
| RF22/RF23 | Entrega no percurso / frete exclusivo | `EmpresaFreteFluxoApiIT`, `BoardServiceTest` |
| RF34 | Papéis no token (PASSENGER/DRIVER/PF/PJ) | `PerfilUsuarioApiIT` (CT-011/012) |
| — | Busca de caronas com filtros | `RideSearchApiIT` (CT-040..047) |
| — | Pagamento e estorno | `PaymentServiceTest`, `StripeRefundApiIT` |
| — | Chat e anexos | `routes.test.ts`, `attachment-rules.test.ts` |
| — | Grupos de carona por evento | `ride-events.test.ts`, `RideChatSnapshotTest` |
| — | Notificações/push | `NotificationServiceTest`, `message-events.test.ts` |

---

## 4. Regras de negócio relevantes

| ID | Regra | Onde é testada |
|---|---|---|
| RN01 | Perfil define papel e tipo (PF/PJ) | `PerfilUsuarioApiIT` |
| RN02 | Dados incompletos → 400 | `RideApiIT` (CT-038) |
| RN03 | Assentos ≤ capacidade do veículo | `RideApiIT` (CT-034), `CapacityLockApiIT` |
| RN08 | Preço pode ser alterado em `PLANNED` | `RideApiIT` (CT-037) |
| RN10 | Carona até 3 meses à frente | `RideApiIT` (CT-033) |
| RN12 | Carga ≤ capacidade | `CapacityLockApiIT`, `DeliveryRideBookingsTest` |
| RN20 | Primeiro acesso é passageiro sem PF/PJ | `PerfilUsuarioApiIT` (CT-010) |
| RN21 | JWT validado por JWKS | `AutenticacaoApiIT` (CT-006) |
| RN22 | Admin exige role `admin` | `AutorizacaoAdminApiIT` (CT-019) |
| — | Anexo ≤ 10 MB e MIME permitido | `attachment-rules`, `message.service` |
| — | Conversa expira 3 dias após a carona | `expiration.job.test.ts` |

---

## 5. Requisitos não funcionais

| Categoria | Requisito | Como foi verificado |
|---|---|---|
| Segurança | JWT RS256, papéis, PKCE, URLs assinadas | Testes de auth + E2E de login |
| Segurança | Bloqueio de SVG/HTML e limite de anexo | Unitário + integração + mutação 100% |
| Desempenho | p95 baixo em carga moderada | Locust: 321 req/s com p95 1 ms (1 réplica) |
| Escalabilidade | Escala horizontal ~linear | 1×N: eficiência 0,95–0,98 |
| Disponibilidade | Chat sobe sem broker | `app.test.ts` |
| Resiliência | DLQ, retry e reprocessamento | Evidência real (documento 05) |
| Observabilidade | Métricas de serviço, container, banco e fila | Prometheus/Grafana (90 painéis) |
| Manutenibilidade | Cobertura e mutação mínimas | 98,5%/89,9%; 79,4%/86,8% |
| Portabilidade | Docker Compose + PWA/Android | Compose local + Capacitor |

---

## 6. Arquitetura (resumo)

```
Cliente (PWA/Android)
   │ HTTPS (produção) / HTTP (homolog)
   ▼
Next.js BFF ──► Kong :8000 ──► Monólito (Spring Boot) ──► PostgreSQL/PostGIS
   │                │                    │
   │                ├──► Chat (Bun) ─────┼──► MongoDB
   │                │                    └──► RabbitMQ
   └──► Keycloak ◄──┘                         │
                                        S3/RustFS (mídia)
```

| Decisão | Justificativa |
|---|---|
| Monólito modular | Time pequeno; evita custo de microsserviços prematuros |
| BFF no Next.js | Uma origem para o cliente; esconde o Kong |
| Kong | JWT, CORS e roteamento centralizados |
| Keycloak | Identidade, papéis e evento de ciclo de usuário |
| RabbitMQ | Integração assíncrona com DLQ |
| Dados separados | Postgres (domínio) × Mongo (chat) × S3 (mídia) |
| Deploy EC2 + ECR + Compose | Custo baixo e reprodutibilidade |

Detalhes: `projetos/01-contexto` a `06-implantacao` (29 diagramas) e `docs/ARQUITETURA.md`.

---

## 7. Rastreabilidade requisito → teste → evidência

| Requisito | Caso de teste | Evidência |
|---|---|---|
| RF34 (papéis) | CT-011/012/013/014 | `PerfilUsuarioApiIT` |
| RF06 (reserva) | CT-RES-01..05 | `ReservaE2EIT` (4 falhas por stub de CNH) |
| Busca | CT-040..047 | `RideSearchApiIT` |
| Entregas | CT-DEL-01..16 | `EncomendaFluxoApiIT`, `DeliveryServiceTest` |
| Chat | CT-CHAT-01..18 | `routes.test.ts`, `attachment-rules` |
| Mensageria | CT-MSG-01..06 | Evidência DLQ (doc 05) |
| Segurança | CT-005/006/019/022 | `AutenticacaoApiIT`, `AutorizacaoAdminApiIT` |

---

## 8. Lacunas de requisitos

| Lacuna | Impacto | Ação |
|---|---|---|
| Requisitos não estão em formato único (RF/RN dispersos) | Dificulta rastreabilidade | Consolidar em catálogo |
| Sem critérios de aceite por história | Teste depende de interpretação | Adicionar Definition of Done |
| Sem requisitos de acessibilidade | Risco de exclusão | Definir WCAG AA |
| Sem requisitos de retenção/LGPD | Risco legal | Política de dados |
| Sem requisitos de disponibilidade (SLA) | Sem meta objetiva | Definir SLO |

---

## 9. Conclusão

A visão, os requisitos e a arquitetura estão **implementados e testados**, mas dispersos entre código, testes e diagramas. Esta síntese fecha a lacuna documental e serve de base para o Plano de Teste (documento 01) e para a matriz de rastreabilidade.
