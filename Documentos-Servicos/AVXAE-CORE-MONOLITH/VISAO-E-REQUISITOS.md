# Documento de Visão e Requisitos — Raiji

**Serviço:** `AVXAE-CORE-MONOLITH` (núcleo de domínio)
**Versão:** 1.0 · **Data:** 30/11/2026
**Complementa:** `planos de texte/17-visao-requisitos-arquitetura.md`, `docs/ARQUITETURA.md`, `docs/API.md` e o modelo C4.

---

## 1. Visão do produto

**Problema:** organizar caronas, encomendas e fretes em uma única plataforma,
com pagamento, chat e gestão de motoristas, em contexto de mobilidade urbana.

**Proposta:** uma PWA (web e Android) que conecta passageiros, motoristas,
remetentes e empresas, com:

- publicação e busca de caronas;
- reserva com bagagem e pagamento;
- encomendas em caronas, mural da região e frete de empresas;
- chat direto e grupo de carona;
- repasses e recompensas para motoristas;
- identidade e papéis centralizados no Keycloak.

**Público:** passageiros, motoristas, empresas (PJ) e administradores.

**Fora do escopo:** transporte público, logística de longa distância, frota
própria e marketplace de veículos.

---

## 2. Atores

| Ator | Principais responsabilidades |
|---|---|
| **Visitante** | Login, cadastro e recuperação de senha |
| **Passageiro** | Buscar/reservar carona, pagar, cancelar, avaliar e conversar |
| **Motorista** | Cadastrar veículo/CNH, publicar carona, aceitar reservas, iniciar/finalizar e receber repasse |
| **Remetente** | Criar encomenda, publicar no mural, acompanhar e confirmar entrega |
| **Empresa (PJ)** | Publicar fretes, gerenciar membros e contratar entregas |
| **Administrador** | Aprovar CNH, gerenciar repasses e consultar painéis/auditoria |

---

## 3. Requisitos funcionais

| ID | Requisito | Evidência principal |
|---|---|---|
| RF01 | Autenticar via OIDC Authorization Code + PKCE | `AutenticacaoApiIT`, E2E `01-auth` |
| RF02 | Cadastrar e gerenciar veículos | `VehicleApiIT`, `VehicleServiceTest` |
| RF03 | Enviar CNH e obter decisão de verificação | `DriverVerificationApiIT`, `CnhDecision` |
| RF04 | Completar perfil e definir PF/PJ e papel | `PerfilUsuarioApiIT` |
| RF05 | Publicar carona com preço, assentos e carga | `RideApiIT` |
| RF06 | Solicitar reserva e aceitar/recusar | `RideRequestApiIT`, `ReservaE2EIT` |
| RF07 | Cancelar reserva e liberar vaga | `RideCancelApiIT` |
| RF08 | Pagar reserva e encomenda via Stripe | `PaymentServiceTest`, `StripeRefundApiIT` |
| RF09 | Estornar pagamento em cancelamento | `RideRefundServiceTest` |
| RF10 | Iniciar/finalizar carona e scheduler de status | `RideStatusSchedulerTest` |
| RF11 | Buscar caronas com filtros e geolocalização | `RideSearchApiIT`, PostGIS |
| RF12 | Criar encomenda em carona | `EncomendaFluxoApiIT` |
| RF13 | Publicar pedido no mural e receber ofertas | `MuralFluxoApiIT`, `BoardServiceTest` |
| RF14 | Criar frete de empresa (direto/público) | `EmpresaFreteFluxoApiIT`, `FreightServiceTest` |
| RF15 | Validar coleta/entrega por código e palavra-chave | `DeliveryCodesTest` |
| RF16 | Gerenciar empresas, membros e convites | `CompanyController`, `CompanyService` |
| RF17 | Gerenciar repasses e chaves Pix | `DriverPayoutController`, `DriverPayoutServiceTest` |
| RF18 | Conceder cupons e recompensas | `RewardsController`, `CouponServiceTest` |
| RF19 | Notificar e enviar push | `NotificationServiceTest`, `FcmSenderTest` |
| RF20 | Sincronizar grupos de carona com o chat | `RideChatSnapshotTest`, `ride-events` |
| RF21 | Excluir usuário e cascatear no chat | `user-events`, `deleteUserCascade` |

---

## 4. Regras de negócio relevantes

| ID | Regra | Onde é testada |
|---|---|---|
| RN01 | Perfil define papel e tipo (PF/PJ) | `PerfilUsuarioApiIT` |
| RN02 | Dados incompletos retornam 400 | `RideApiIT` |
| RN03 | Assentos não podem exceder a capacidade | `RideApiIT`, `CapacityLockApiIT` |
| RN04 | Cancelamento de carona paga gera estorno | `RideRefundServiceTest` |
| RN05 | Carona vira `IN_PROGRESS` no horário de partida | `RideStatusSchedulerTest` |
| RN06 | Cancelamento só antes do início | `RideCancelApiIT` |
| RN07 | Preço e pagamento são calculados no servidor | `PaymentServiceTest` |
| RN08 | Preço pode ser alterado em `PLANNED` | `RideApiIT` |
| RN09 | Busca não expõe localização em tempo real | `RideSearchApiIT` |
| RN10 | Carona pode ser publicada até 3 meses à frente | `RideApiIT` |
| RN11 | Bagagem tem tipo, quantidade e dimensões válidas | `BaggageApiIT` |
| RN12 | Peso/volume não podem exceder a capacidade | `CapacityLockApiIT` |
| RN13 | Encomenda segue código de coleta e palavra-chave | `DeliveryCodesTest` |
| RN14 | Repasse usa preço cheio; cupom é da plataforma | `DriverPayoutServiceTest` |
| RN15 | Admin exige role `admin` | `AutorizacaoAdminApiIT` |
| RN16 | JWT é validado por JWKS | `AutenticacaoApiIT` |

---

## 5. Requisitos não funcionais

| Categoria | Requisito | Verificação |
|---|---|---|
| Segurança | JWT RS256, papéis, PKCE e URLs assinadas | Testes de auth + E2E |
| Segurança | Bloqueio de SVG/HTML e limite de 10 MB no chat | Unitário + integração + mutação |
| Desempenho | p95 baixo em carga moderada | Locust, docs 06/19/20 |
| Escalabilidade | Ganho quase linear de 1 → N réplicas | Comparativo 1×N |
| Resiliência | DLQ, retry e reprocessamento | Evidência de mensageria |
| Observabilidade | Métricas de serviço, container, banco e fila | Prometheus/Grafana |
| Portabilidade | Docker Compose + PWA/Android | Compose + Capacitor |
| Manutenibilidade | Cobertura e mutação mínimas | Vitest/JaCoCo/Stryker |

---

## 6. Arquitetura (resumo)

```
Cliente (PWA/Android)
   │ HTTP(S)
   ▼
Next.js BFF ──► Kong :8000 ──► Monólito (Spring Boot) ──► PostgreSQL/PostGIS
   │                │                    │
   │                ├──► Chat (Bun) ─────┼──► MongoDB
   │                │                    └──► RabbitMQ
   └──► Keycloak ◄──┘                         │
                                        S3/RustFS (mídia)
```

**Decisões:** monólito modular; BFF no Next.js; Kong como entrada única;
Keycloak como fonte de identidade; RabbitMQ para eventos; PostgreSQL para o
domínio, MongoDB para o chat e S3 para mídia.

---

## 7. Rastreabilidade

| Requisito | Teste/evidência |
|---|---|
| RF05, RF06, RF07 | `RideApiIT`, `RideRequestApiIT`, `RideCancelApiIT` |
| RF08, RF09 | `PaymentServiceTest`, `StripeRefundApiIT` |
| RF12–RF15 | `EncomendaFluxoApiIT`, `DeliveryServiceTest`, `DeliveryCodesTest` |
| RF13, RF14 | `MuralFluxoApiIT`, `EmpresaFreteFluxoApiIT` |
| RF20 | `RideChatSnapshotTest`, `MESSAGE-SERVICE/test/integration/ride-events.test.ts` |
| RN03, RN12 | `CapacityLockApiIT` |
| RN15 | `AutorizacaoAdminApiIT` |

O detalhamento visual está em `Modelo-C4/`, `Diagramas-Sequencia/` e
`07-casos-de-uso/`.
