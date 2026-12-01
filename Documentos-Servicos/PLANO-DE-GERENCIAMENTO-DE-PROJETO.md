# Plano de Gerenciamento de Projeto — Raiji

**Versão:** 2.0 · **Data:** 30/11/2026
**Projeto:** Raiji — plataforma de caronas, encomendas e fretes
**Equipe:** Alan David, Pablo Murilo e Fabricio Guilherme
**Gerência:** compartilhada pelos três integrantes

---

## 1. Identificação

| Item | Descrição |
|---|---|
| Nome | Raiji |
| Tipo | Projeto Integrador — Desenvolvimento de Sistemas Corporativos + Teste de Software + Gerência de Projetos |
| Período de desenvolvimento | 05/10/2026 a 30/11/2026 |
| Entrega final | 29–30/11/2026 |
| Repositórios | `AVXAE-CORE-MONOLITH`, `FRONT-PWA`, `MESSAGE-SERVICE` |
| Branch de entrega | `test/entrega-final` |
| Produto | PWA web/Android + monólito Java + microsserviço de chat |

---

## 2. Problema, objetivo e valor

**Problema:** custos altos de deslocamento, dificuldade de encontrar caronas
confiáveis, falta de transparência sobre bagagem e ausência de alternativa
barata para envio de encomendas.

**Objetivo:** entregar um MVP funcional que conecta passageiros, motoristas,
remetentes e empresas, com:

- cadastro/login via Keycloak;
- publicação e busca de caronas;
- reserva com bagagem, aceite e pagamento;
- encomendas em caronas, mural e frete de empresas;
- chat direto e grupo de carona;
- repasses, cupons e recompensas;
- auditoria, observabilidade e testes automatizados.

**Valor:** redução de custo por divisão de despesas, renda extra para motoristas
e mais confiança entre as partes.

---

## 3. Escopo

### 3.1 Dentro do escopo entregue

1. Identidade e perfil (Keycloak, PF/PJ, passageiro/motorista, veículos, CNH).
2. Caronas: publicação, busca, reserva, bagagem, aceite, cancelamento, início/fim.
3. Pagamentos: Stripe, estorno, cupom, repasse e Pix.
4. Entregas: encomenda em carona, mural da região, frete de empresa, códigos.
5. Chat: conversa direta, grupos de carona, anexos no S3, expiração.
6. Notificações e push (FCM).
7. Observabilidade: Prometheus, Grafana, probe-exporter e 90 painéis.
8. Qualidade: unitários, integração, E2E, carga, mutação e regressão.
9. Deploy local/homologação com Docker Compose e CI/CD no GitHub Actions.

### 3.2 Fora do escopo

- PIN de embarque, linhas recorrentes, POD, rastreio público e desvio de rota;
- filtros com IA e recomendações por histórico;
- aplicativo iOS;
- operação em produção com SLA, HA e TLS gerenciado;
- RDS/ElastiCache e backup automatizado.

> Esses itens aparecem em documentos antigos (RajiMobi), mas **não foram
> implementados** no código atual.

---

## 4. Partes interessadas

| Stakeholder | Expectativa | Influência |
|---|---|---|
| Equipe (Alan, Pablo, Fabricio) | Produto funcional, nota e aprendizado | Executa o projeto |
| Professor/avaliador | Práticas de gestão, qualidade e produto demonstrável | Valida marcos |
| Usuários-alvo | Caronas e entregas confiáveis | Validam o produto |
| Administrador | Auditoria, moderação e repasses | Define regras |
| Provedores externos | Keycloak, Stripe, Mapbox, FCM, Resend, Infosimples, BrasilAPI, AdMob | Disponibilidade e limites |

---

## 5. Abordagem e ciclo de vida

Abordagem **híbrida**:

- planejamento macro com marcos e data final fixa;
- construção iterativa em sprints de 2 semanas;
- Git Flow (`main`, `develop`, `feature/*`, `test/*`, `fix/*`);
- Pull Requests e code review;
- CI/CD no GitHub Actions;
- testes em quatro camadas: unitário, integração, E2E e transversais.

**Ferramentas:** GitHub, GitHub Actions, GitHub Projects (Kanban), Docker
Compose, Maven, Vitest, Playwright, Locust, StrykerJS, Prometheus/Grafana.

---

## 6. Cronograma e marcos

| Fase | Período | Entrega |
|---|---|---|
| Planejamento e arquitetura | 01/09–30/09 | Visão, requisitos, C4, casos de uso, plano de teste |
| Desenvolvimento — front | 05/10–23/11 | PWA, BFF, login, caronas, entregas, chat |
| Desenvolvimento — monólito | 11/10–23/11 | Users, rides, deliveries, pagamentos, repasses |
| Desenvolvimento — chat | 06/11–22/11 | Conversas, grupos, anexos, eventos |
| Qualidade | 24–30/11 | Cobertura, E2E, mutação, regressão, carga, DLQ |
| Entrega final | 29–30/11 | Documentação, evidências e demonstração |

**Marcos de controle:**

- **M1 — 29–30/09:** 1ª entrega (planejamento/arquitetura).
- **M2 — 23/11:** integração dos três serviços.
- **M3 — 27/11:** suítes de qualidade executadas.
- **M4 — 30/11:** entrega final e demonstração local.

---

## 7. Papéis e RACI (resumo)

| Integrante | Foco técnico | Domínio de gerência |
|---|---|---|
| Alan David | Entregas, fretes, usuários/veículos, reservas | Cronograma e indicadores |
| Pablo Murilo | Front/PWA, BFF, chat, integrações, pagamentos | Comunicação e demonstrações |
| Fabricio Guilherme | Monólito (rides/users), infraestrutura, CI/CD, observabilidade | Riscos, qualidade e mudanças |

A matriz completa está em `planos de texte/14-matriz-raci-por-etapa.md`.

---

## 8. Riscos atuais

| ID | Risco | Prob. | Impacto | Resposta |
|---|---|---|---|---|
| R1 | CI remoto vermelho | Alta | Alto | Corrigir workflows/testes e publicar branch |
| R2 | Deploy AWS não comprovado | Alta | Alto | Deploy em homologação ou declarar demo local |
| R3 | Sem outbox | Média | Alto | Outbox transacional/reconciliação |
| R4 | 14 ITs e 1 unitário vermelhos | Média | Médio | Corrigir fakes de CNH/Stripe e mock de save |
| R5 | Sem TLS/SSH restrito | Alta | Alto | ALB/ACM e security group restrito |
| R6 | Sem backup automatizado | Média | Alto | Snapshot + pg_dump/mongodump |
| R7 | Front/chat fora do compose de deploy | Alta | Médio | Compose completo |
| R8 | Kanban/code review sem evidência exportada | Média | Médio | Exportar board e registrar revisões |
| R9 | Mutação do front 79,44% | Baixa | Baixo | Casos de valor-limite |

---

## 9. Qualidade e testes

| Camada | Ferramenta | Resultado atual |
|---|---|---|
| Front unit/UI | Vitest | 238/238, 98,50% linhas |
| Chat unit/integração | Vitest | 134/134, 89,88% linhas |
| Monólito unitário | JUnit/Mockito | 340/339 (1 falha conhecida) |
| Monólito IT | Testcontainers | 140/155 (14 falhas de stub) |
| E2E | Playwright | 26/26 |
| Carga | Locust | 321 → 632 → 1.225 req/s |
| Mutação | StrykerJS | 79,44% front / 86,84% chat |
| Regressão | quebra proposital | 5/134 = 3,73% |
| Mensageria | RabbitMQ/DLQ | retenção, DLQ e reprocesso |
| Estática | PMD/ESLint/tsc | 10 violações PMD; 0 erros lint/tsc |

Detalhes em `Documentos-Servicos/` e `planos de texte/`.

---

## 10. Comunicação

| Quem | Frequência | Formato |
|---|---|---|
| Equipe | Diária | Mensagem assíncrona (feito/farei/impedimento) |
| Equipe | Semanal | Ponto de encontro e decisões |
| Professor | Quinzenal/marcos | Demonstração e registro de status |
| Usuários | Marcos | Sessão de validação |

---

## 11. Controle de mudanças

1. Registrar a mudança como issue.
2. Avaliar impacto em escopo, prazo, qualidade e riscos.
3. Decidir em colegiado.
4. Atualizar backlog, cronograma, testes e riscos.
5. Comunicar na revisão seguinte.

---

## 12. Indicadores

| Indicador | Meta | Situação |
|---|---|---|
| Cobertura front | ≥ 70% | 98,50% ✅ |
| Cobertura chat | ≥ 70% | 89,88% ✅ |
| Mutação chat | ≥ 80% | 86,84% ✅ |
| Mutação front | ≥ 80% | 79,44% ⚠️ |
| E2E | 100% | 26/26 ✅ |
| Pipeline remoto | verde | ❌ |
| Deploy produção | URL pública | ❌ |
| Incidentes críticos | 0 | 0 ✅ |

---

## 13. Encerramento

**Entregue:** três serviços integrados, testes, observabilidade, documentação e
evidências locais.

**Pendências para produção:** CI remoto verde, deploy AWS, E2E em produção,
Kanban exportado, revisões formais nos PRs, TLS, backup e outbox.

**Critério de aceite final:** demonstração local com smoke 4/4 e E2E 26/26, com
as ressalvas registradas no `CHECKLIST-ENTREGA-FINAL.md`.
