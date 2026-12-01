# Plano de Gerenciamento de Projeto — Raiji

**Versão:** 2.0 · **Data:** 30/11/2026
**Projeto:** Raiji — plataforma de caronas, encomendas e fretes
**Equipe:** Alan David, Pablo Murilo e Fabricio Guilherme
**Gerência:** compartilhada pelos três integrantes

---

## 1. Problema, objetivo e valor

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

## 2. Escopo

### 2.1 Dentro do escopo entregue

1. Identidade e perfil (Keycloak, PF/PJ, passageiro/motorista, veículos, CNH).
2. Caronas: publicação, busca, reserva, bagagem, aceite, cancelamento, início/fim.
3. Pagamentos: Stripe, estorno, cupom, repasse e Pix.
4. Entregas: encomenda em carona, mural da região, frete de empresa, códigos.
5. Chat: conversa direta, grupos de carona, anexos no S3, expiração.
6. Notificações e push (FCM).
7. Observabilidade: Prometheus, Grafana, probe-exporter e 90 painéis.
8. Qualidade: unitários, integração, E2E, carga, mutação e regressão.
9. Deploy local/homologação com Docker Compose e CI/CD no GitHub Actions.

## 3. Partes interessadas

| Stakeholder | Expectativa | Influência |
|---|---|---|
| Equipe (Alan, Pablo, Fabricio) | Produto funcional, nota e aprendizado | Executa o projeto |
| Professor/avaliador | Práticas de gestão, qualidade e produto demonstrável | Valida marcos |
| Usuários-alvo | Caronas e entregas confiáveis | Validam o produto |
| Administrador | Auditoria, moderação e repasses | Define regras |
| Provedores externos | Keycloak, Stripe, Mapbox, FCM, Resend, Infosimples, BrasilAPI, AdMob | Disponibilidade e limites |

---

## 4. Abordagem e ciclo de vida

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

## 5. Comunicação

| Quem | Frequência | Formato |
|---|---|---|
| Equipe | Diária | Mensagem assíncrona (feito/farei/impedimento) |
| Equipe | Semanal | Ponto de encontro e decisões |
| Professor | Quinzenal/marcos | Demonstração e registro de status |
| Usuários | Marcos | Sessão de validação |

---

## 6. Controle de mudanças

1. Registrar a mudança como issue.
2. Avaliar impacto em escopo, prazo, qualidade e riscos.
3. Decidir em colegiado.
4. Atualizar backlog, cronograma, testes e riscos.
5. Comunicar na revisão seguinte.

---

## 7. Indicadores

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

## 8. Encerramento

**Entregue:** três serviços integrados, testes, observabilidade, documentação e
evidências locais.

**Pendências para produção:** CI remoto verde, deploy AWS, E2E em produção,
Kanban exportado, revisões formais nos PRs, TLS, backup e outbox.

**Critério de aceite final:** demonstração local com smoke 4/4 e E2E 26/26, com
as ressalvas registradas no `CHECKLIST-ENTREGA-FINAL.md`.
