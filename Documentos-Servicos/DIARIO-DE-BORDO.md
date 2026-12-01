# Diário de Bordo e Registro de Decisões — Raiji

**Data:** 30/11/2026
**Equipe:** Alan David, Pablo Murilo e Fabricio Guilherme
**Objetivo:** registrar a evolução do projeto, as decisões tomadas e as mudanças
em relação ao plano inicial. É uma versão atualizada do diário de setembro de
2026, alinhada ao código entregue em novembro.

---

## 1. Linha do tempo

### Agosto/2026 — do app de caronas ao problema da carga

- A primeira ideia era um aplicativo apenas de caronas.
- O diferencial passou a ser o **transporte de carga junto com passageiros**:
  vans e motoristas levam encomendas sem controle organizado.
- Decisão: o Raiji deixa de ser só caronas e passa a tratar também da carga que
  viaja com as pessoas.

### Setembro/2026 — entregas, palavra-chave e arquitetura

- O sistema passa a aceitar **entregas para terceiros**, com rastreio e fotos
  como garantia.
- A carga é vinculada a cada carona, não a uma capacidade fixa do veículo.
- A entrega é confirmada por **palavra-chave** que o motorista não conhece antes.
- Escolha do **Keycloak** para identidade e do **chat separado** do monólito.
- Primeira versão dos diagramas C4, do modelo de dados e do plano de testes.
- Entrega 1 (29–30/09): visão, requisitos, arquitetura, casos de uso e plano de
  teste.

> O diário original mencionava Redis, Kafka, Node.js/Socket.IO, MinIO e um
> modelo de 8 entidades. Essas decisões foram **substituídas** durante a
> implementação (ver seção 2).

### Outubro/2026 — implementação do núcleo

- Front/PWA inicia em 05/10.
- Monólito inicia em 11/10.
- Entregas principais: usuários, veículos, CNH, caronas, reservas, bagagem,
  pagamentos, entregas, mural, frete e empresas.
- Integração com Keycloak, Kong, Stripe, Mapbox, FCM, Resend, Infosimples e
  BrasilAPI.
- CI/CD e deploy AWS (EC2 + ECR) implementados no monólito.

### Novembro/2026 — chat, qualidade e observabilidade

- Chat em Bun/Fastify + MongoDB inicia em 06/11.
- RabbitMQ integra Keycloak, monólito e chat (`raiji.users`, `raiji.rides`,
  `raiji.chat`), com DLQ e retry.
- RustFS/S3 para mídia e documentos.
- Observabilidade: Prometheus, Grafana, probe-exporter, 90 painéis e comparativo
  1×N.
- Testes: Vitest no front/chat, JaCoCo no monólito, Playwright E2E, Locust,
  StrykerJS e regressão.
- Documentação final e evidências.

### 29–30/11/2026 — entrega final

- Execução local dos três serviços.
- Smoke 4/4, E2E 26/26, cobertura 98,5% front e 89,9% chat.
- Documentos consolidados e checklist final.
- Pendências registradas: CI remoto vermelho, deploy AWS não comprovado,
  Kanban não exportado, revisões formais ausentes.

---

## 2. Decisões efetivamente adotadas

| Tema | Decisão inicial (documentos antigos) | Decisão final (código atual) |
|---|---|---|
| Identidade | Keycloak | **Keycloak** (mantido) |
| Backend | Monólito Java/Spring | **Monólito modular Java 21/Spring Boot 3.5** |
| Chat | Node.js + Socket.IO + Redis | **Bun + Fastify 5 + MongoDB** |
| Mensageria | Kafka / Redis | **RabbitMQ** (sem Kafka/Redis) |
| Armazenamento | MinIO | **RustFS/S3** |
| Front | Next.js | **Next.js 16 + React 19 + MUI 9 + Capacitor 8** |
| Pagamentos | Stripe | **Stripe** (mantido) |
| Mapas | Mapbox | **Mapbox** (mantido) |
| Push | Firebase | **FCM** (mantido) |
| E-mail | — | **Resend** |
| CNH | — | **Infosimples/SENATRAN** |
| CNPJ | — | **BrasilAPI** |
| Anúncios | — | **AdMob/AdSense** |
| Testes TS | Jest | **Vitest** |
| E2E | Selenium/Cypress | **Playwright** |
| Carga | K6 | **Locust** |
| Mutação | PIT | **StrykerJS** |
| Modelo de dados | 8 entidades | **22 tabelas PostgreSQL + 6 coleções MongoDB** |

---

## 3. Funcionalidades que ficaram fora do MVP

Aparecem no documento de visão antigo, mas **não foram implementadas**:

- PIN de embarque;
- linhas recorrentes (caronas fixas);
- rastreamento público de encomenda;
- comprovante de entrega com foto/assinatura (POD);
- detecção de desvio de rota;
- filtros com IA e recomendações por histórico;
- login com Google (depende de IdP externo);
- chat individual 1:1 (o chat atual é direto/grupo, sem a sala 1:1 por par).

---

## 4. Lições aprendidas

1. **Escopo precisa ser cortado cedo.** O documento de visão era amplo; o MVP
   priorizou o fluxo essencial.
2. **Stub de teste também é contrato.** O fake de CNH sem validade derrubou 12
   ITs em cascata.
3. **Cobertura não é detecção.** O front tem 98,5% de linha e 79,4% de mutação.
4. **Observabilidade acelera diagnóstico.** O Grafana mostrou que o gargalo do
   1×N era o gerador, não o chat.
5. **Ambiente reproduzível vale ouro.** Docker Compose + scripts + seed.
6. **Documentar durante o processo** evita reconstruir números no fim.
7. **Transparência fortalece a entrega.** Registrar falhas e metas não atingidas
   é mais defensável do que esconder.

---

## 5. Pendências e próximos passos

1. Corrigir INC-01, INC-02 e INC-09 e deixar a suíte 100% verde.
2. Publicar a branch `test/entrega-final` e obter CI remoto verde.
3. Fazer deploy em homologação/produção e rodar E2E contra a URL.
4. Exportar o Kanban e registrar revisões nos PRs.
5. Adicionar TLS, backup e outbox.
6. Evoluir observabilidade com tracing/logs centralizados.
