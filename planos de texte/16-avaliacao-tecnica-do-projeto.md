# Avaliação Técnica do Projeto — Raiji

**Documento:** 16 · **Data:** 29/11/2026
**Método:** leitura dos três repositórios, execução das suítes, análise de commits e dos artefatos de qualidade.

---

## 1. Veredito geral

| Dimensão | Nota (0–5) | Comentário |
|---|---:|---|
| Arquitetura | **4,0** | Serviços bem separados por responsabilidade; falta outbox e HA |
| Código e domínio | **4,0** | Regras ricas e testadas; alguns pontos de acoplamento e código morto |
| Segurança | **3,5** | JWT/roles/PKCE e anexos bem tratados; faltam TLS, rate limit e gestão de segredos |
| Testes | **4,0** | Boa pirâmide; stubs de IT desatualizados |
| Observabilidade | **4,0** | Prometheus/Grafana completos; falta tracing/logs centralizados |
| DevOps | **4,5** | CI/CD, deploy, smoke, guardian e rollback acima da média |
| Documentação | **4,5** | Documentos e evidências completos; ainda sem ADRs formais |
| **Média** | **4,1** | Projeto sólido, com lacunas conhecidas e endereçáveis |

---

## 2. Arquitetura

### 2.1 Pontos fortes

- **Monólito modular** (6 módulos Maven) em vez de microsserviços prematuros — decisão adequada ao tamanho do time.
- **Separação de dados** real: PostgreSQL para o monólito, MongoDB para o chat, S3 para mídia.
- **Kong como entrada única**, com JWT validado também nos serviços (defesa em profundidade).
- **Keycloak como fonte de identidade**, com listener de eventos via RabbitMQ.
- **BFF no Next.js** simplifica o cliente e esconde o gateway.
- **Preço/pagamento/repasse no servidor** — o app nunca informa valor pago.
- **Idempotência** nos eventos e nas operações de perfil.

### 2.2 Fragilidades

| Fragilidade | Efeito | Correção |
|---|---|---|
| Sem **outbox** | Evento pode ser perdido entre commit e publish | Tabela de outbox + relay |
| **Acoplamento** `raiji-deliveries` → `raiji-rides` | Dificulta extração futura | Porta/adaptador ou evento |
| Chat e front **fora do compose** de deploy | Deploy manual e divergente | Compose completo (INC-07) |
| **Sem HA** | Instância única; indisponibilidade em manutenção | RDS + multi-AZ ou orquestrador |
| Sem **rate limiting** | Risco de abuso/custo | Plugin do Kong ou bucket no serviço |

---

## 3. Código e domínio

| Indicador | Valor |
|---|---|
| Módulos Maven | 6 |
| Controllers/advice | ~22 |
| Entidades | 17 |
| Migrações Flyway | 26 (V1–V27) |
| Páginas do front | 45 |
| Arquivos-fonte do chat | ~30 |


**Qualidade observada:** uso consistente de records/DTOs, validação declarativa (`@NotBlank`, Zod), erros de negócio com status HTTP corretos, separação controller → service → repository.

**Dívidas técnicas:** `src/models/user.model.ts` morto no chat (INC-06), IDs de caso duplicados (INC-05), comentários/identificadores misturando PT/EN.

---

## 4. Segurança

| Controle | Situação |
|---|---|
| OIDC Authorization Code + PKCE | ✅ |
| JWT RS256 validado por JWKS | ✅ |
| Papéis (`PASSENGER`, `DRIVER`, `PF`, `PJ`, `admin`) | ✅ |
| Isolamento entre usuários/conversas | ✅ testado (404/403) |
| URLs pré-assinadas para S3 | ✅ |
| Bloqueio de SVG/HTML e limite de 10 MB | ✅ (mutação 100%) |
| CORS restrito por origem | ✅ |
| TLS/HTTPS | ❌ (HTTP na EC2) |
| Rate limiting | ❌ não identificado |
| Gestão de segredos | ⚠️ compose/realm com senhas de teste |
| SSH aberto para 0.0.0.0/0 | ⚠️ no bootstrap |

**Recomendação prioritária:** TLS + restringir SSH + Secrets Manager antes de qualquer exposição pública.

---

## 5. Testes e qualidade

A avaliação detalhada dos resultados de teste — execuções, cobertura, mutação,
resiliência e carga — está no **Relatório Resumo de Teste (documento 10)**. Do
ponto de vista de avaliação técnica, os pontos relevantes são:

- pirâmide real, com unitários, integração e E2E em camadas distintas;
- cobertura acima das metas nos três serviços;
- mutação forte no chat e ponto de atenção no front;
- resiliência e carga comprovadas com evidência.

**Lacuna principal:** 14 ITs falham por stubs desatualizados (CNH/Stripe). Não é
defeito de produção, mas impede o gate de CI de ficar 100% verde.


## 6. Observabilidade e operação

- Prometheus + Grafana + node-exporter + probe-exporter, com 90 painéis.
- Alertas para serviço fora, latência, CPU/memória, filas/DLQ, bancos e disco.
- Guardian a cada 10 min com rollback automático.
- **Falta:** tracing distribuído (OpenTelemetry/Tempo), logs centralizados (Loki) e métricas JVM/HTTP nativas do monólito.

---

## 7. DevOps

| Prática | Situação |
|---|---|
| CI em PR (unit + verify + imagem) | ✅ |
| CI no chat/front (typecheck, lint, testes, build) | ✅ criado nesta entrega |
| Deploy dev/homolog | ✅ |
| Smoke pós-deploy (4 checks) | ✅ |
| Rollback automático/manual | ✅ |
| Guardian contínuo | ✅ |
| E2E no pipeline | ✅ manual (`base_url`) |
| Mutação no pipeline | ✅ manual |
| Branch protection | ⚠️ recomendada, não confirmada |

---

## 8. Backlog priorizado (o que faria o projeto “produção-ready”)

| Prioridade | Ação | Impacto | Esforço |
|---|---|---|---|
| P0 | TLS + SSH restrito + Secrets Manager | Segurança | Baixo |
| P0 | Corrigir stubs de CNH/Stripe (14 ITs) | Gate 100% verde | Baixo |
| P0 | Backup automatizado (Postgres/Mongo) | Continuidade | Médio |
| P1 | Outbox transacional | Consistência entre serviços | Médio |
| P1 | Compose completo (front/chat) no deploy | Reprodutibilidade | Médio |
| P1 | Rate limiting no Kong | Abuso/custo | Baixo |
| P2 | Tracing + logs centralizados | Diagnóstico | Médio |
| P2 | Mutação do front ≥ 85% | Qualidade dos testes | Baixo |
| P2 | Testes de caos (Rabbit/Mongo fora) | Resiliência | Médio |
| P3 | ADRs e runbooks formais | Manutenção | Baixo |

---

## 9. Conclusão

O Raiji é um projeto **acima da média para o escopo acadêmico**: arquitetura coerente, domínio rico, testes em camadas, observabilidade e um pipeline que poucos trabalhos de graduação têm. As lacunas são **conhecidas, localizadas e com correção de baixo esforço** — o que torna o projeto não apenas demonstrável, mas **evolutivo**.
