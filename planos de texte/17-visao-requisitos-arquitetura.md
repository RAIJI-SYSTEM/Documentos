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

| ID | Requisito | O que faz no sistema |
|---|---|---|
| RF02 | Cadastro de veículos | Mantém modelo, placa e capacidade do veículo usados na publicação de caronas. |
| RF06 | Solicitação de reservas | Permite ao passageiro pedir vaga e ao motorista aceitar ou recusar. |
| RF21/RF25/RF30 | Entregas: pedido, aceite, ciclo | Cria a encomenda, aceita no espaço de carga e acompanha coleta/entrega. |
| RF22/RF23 | Entrega no percurso / frete exclusivo | Permite entregar no caminho da carona ou realizar um frete só de carga. |
| RF34 | Papéis no token (PASSENGER/DRIVER/PF/PJ) | Sincroniza o papel escolhido no Keycloak para liberar as funcionalidades corretas. |
| — | Busca de caronas com filtros | Filtra caronas por rota, data, preço, vagas e proximidade. |
| — | Pagamento e estorno | Cobra a reserva no Stripe e devolve o valor em cancelamentos previstos. |
| — | Chat e anexos | Permite conversar e enviar foto, áudio ou documento com validação de tipo/tamanho. |
| — | Grupos de carona por evento | Cria e atualiza o grupo do chat conforme a carona e seus passageiros. |
| — | Notificações/push | Registra avisos no banco e envia push para o dispositivo do usuário. |

---

## 4. Regras de negócio relevantes

| ID | Regra | O que faz no sistema |
|---|---|---|
| RN01 | Perfil define papel e tipo (PF/PJ) | Define o papel e o tipo de conta que controlam as permissões e a experiência. |
| RN02 | Dados incompletos → 400 | Impede cadastro de carona quando faltam dados obrigatórios. |
| RN03 | Assentos ≤ capacidade do veículo | Garante que as vagas não ultrapassem a capacidade do veículo. |
| RN08 | Preço pode ser alterado em `PLANNED` | Permite mudar o preço somente enquanto a carona está planejada. |
| RN10 | Carona até 3 meses à frente | Limita o agendamento a três meses de antecedência. |
| RN12 | Carga ≤ capacidade | Bloqueia o aceite quando peso/volume excedem a capacidade. |
| RN20 | Primeiro acesso é passageiro sem PF/PJ | Inicia o usuário como passageiro e exige a definição do perfil. |
| RN21 | JWT validado por JWKS | Valida a assinatura do token com as chaves do Keycloak. |
| RN22 | Admin exige role `admin` | Restringe endpoints administrativos à role `admin`. |
| — | Anexo ≤ 10 MB e MIME permitido | Recusa arquivos acima do limite ou com tipo perigoso. |
| — | Conversa expira 3 dias após a carona | Remove o grupo da carona três dias após o fim da viagem. |

---

## 5. Requisitos não funcionais

| Categoria | Requisito | O que faz no sistema |
|---|---|---|
| Segurança | JWT RS256, papéis, PKCE, URLs assinadas | Garante autenticação e autorização em todas as camadas. |
| Segurança | Bloqueio de SVG/HTML e limite de anexo | Impede upload de arquivos perigosos ou acima do limite. |
| Desempenho | p95 baixo em carga moderada | Mantém respostas rápidas sob carga moderada. |
| Escalabilidade | Escala horizontal ~linear | Permite aumentar a capacidade adicionando réplicas. |
| Disponibilidade | Chat sobe sem broker | Mantém o chat no ar mesmo sem RabbitMQ, com degradação graciosa. |
| Resiliência | DLQ, retry e reprocessamento | Recupera eventos e evita perda quando o consumidor falha. |
| Observabilidade | Métricas de serviço, container, banco e fila | Permite acompanhar saúde, latência e recursos no Grafana. |
| Manutenibilidade | Cobertura e mutação mínimas | Mantém as regras protegidas por testes e mutação. |
| Portabilidade | Docker Compose + PWA/Android | Permite executar em containers, web e Android. |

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
