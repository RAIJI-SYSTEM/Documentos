# Estimativa de Custos e Análise de Riscos — Raiji

**Documento:** 13 · **Data:** 29/11/2026

---

## 1. Premissas

- Região AWS `us-east-1`, preços de referência de 2026 (podem variar).
- Dois ambientes: **dev** e **homolog**.
- Banco e broker rodam **em containers na própria EC2** (não há RDS/ElastiCache).
- GitHub Actions no plano gratuito (repositórios públicos ou franquia de minutos).
- Câmbio de referência: **US$ 1 ≈ R$ 5,40** (apenas para ordem de grandeza).

---

## 2. Estimativa mensal

### 2.1 Cenário A — dois ambientes em instâncias separadas (recomendado para avaliação)

| Item | Qtde | Custo unitário (US$) | Mensal (US$) |
|---|---:|---:|---:|
| EC2 `t3.small` (dev) | 1 | 15,00 | 15,00 |
| EC2 `t3.small` (homolog) | 1 | 15,00 | 15,00 |
| EBS `gp3` 30 GB (2×) | 60 GB | 0,08/GB | 4,80 |
| ECR (imagens) | ~2 GB | 0,10/GB | 0,20 |
| Transferência de saída | ~5 GB | 0,09/GB | 0,45 |
| IP público (2×) | 2 | 3,60 | 7,20 |
| **Total** | | | **≈ 42,65** |

### 2.2 Cenário B — os dois ambientes na mesma instância (economia)

| Item | Qtde | Custo unitário (US$) | Mensal (US$) |
|---|---:|---:|---:|
| EC2 `t3.medium` | 1 | 30,00 | 30,00 |
| EBS `gp3` 60 GB | 60 GB | 0,08/GB | 4,80 |
| ECR | ~2 GB | 0,10/GB | 0,20 |
| IP público | 1 | 3,60 | 3,60 |
| Transferência | ~5 GB | 0,09/GB | 0,45 |
| **Total** | | | **≈ 39,05** |

### 2.3 Opcionais

| Item | Custo (US$/mês) | Quando usar |
|---|---:|---|
| ALB + ACM (HTTPS) | ~18,00 + domínio | Produção real |
| Route 53 (hosted zone) | 0,50 | Domínio próprio |
| RDS PostgreSQL `db.t4g.micro` | ~15,00 | Produção com backup |
| ElastiCache/RabbitMQ gerenciado | ~15–30,00 | Alta disponibilidade |
| Grafana Cloud free tier | 0,00 | Observabilidade externa |

### 2.4 Custo do projeto (3 meses)

| Cenário | Mensal | 3 meses (US$) | 3 meses (R$ aprox.) |
|---|---:|---:|---:|
| B — instância única | 39,05 | 117,15 | ≈ 633 |
| A — duas instâncias | 42,65 | 127,95 | ≈ 691 |
| A + ALB/HTTPS | ~61,15 | 183,45 | ≈ 991 |

**Composição do custo (cenário A):**

| Componente | US$/mês | % do total |
|---|---:|---:|
| EC2 (2× `t3.small`) | 30,00 | 70,3% |
| IP público (2×) | 7,20 | 16,9% |
| EBS (60 GB) | 4,80 | 11,3% |
| ECR + transferência | 0,65 | 1,5% |
| **Total** | **42,65** | **100%** |

> O custo é dominado por **computação e IP**, não por armazenamento. Desligar o ambiente dev fora do horário de aula reduz ~25% do total.

> **Free tier:** a conta nova tem 750 h/mês de `t2.micro` por 12 meses, mas o stack (Keycloak + Spring Boot + Kong + Postgres + RabbitMQ) precisa de ~2 GB de RAM — por isso `t3.small`.

---

### 2.5 Sensibilidade

| Variável | Cenário base | Variação | Impacto mensal |
|---|---|---:|---:|
| Câmbio | R$ 5,40 | ±10% | ±US$ 0 (custo em dólar) |
| Horas ligadas | 730 h | 50% do tempo (dev) | −~US$ 7,50 por instância |
| Armazenamento EBS | 30 GB/instância | 60 GB/instância | +US$ 2,40 |
| Transferência | 5 GB | 50 GB | +US$ 4,05 |
| Instância | `t3.small` | `t3.medium` | +US$ 15,00 |
| IP público | 2 | 0 (sem IP fixo) | −US$ 7,20 |
| ALB/HTTPS | não | sim | +US$ 18,00 |

**Conclusão da sensibilidade:** o custo é dominado por **EC2 + IP + EBS**; armazenamento e tráfego têm impacto marginal. O item que mais muda o orçamento é o tipo/número de instâncias e a adoção de ALB.

---

## 3. Custos de ferramentas

| Ferramenta | Custo |
|---|---|
| GitHub Actions | Gratuito (repositório público ou franquia) |
| Playwright, Vitest, JUnit, JaCoCo, Stryker | Open source |
| Locust, Prometheus, Grafana | Open source |
| Keycloak, Kong, RabbitMQ, PostgreSQL, MongoDB | Open source |
| Stripe, Mapbox, FCM, Resend, Infosimples | Planos gratuitos/limites; custo por uso em produção |

---

## 4. Análise de riscos

### 4.1 Matriz

| ID | Risco | Prob. | Impacto | Exposição | Mitigação | Dono |
|---|---|---|---|---|---|---|
| R-01 | Perda de evento por ausência de outbox | Média | Alto | **Alta** | Outbox transacional + reconciliação | Backend |
| R-02 | Instância única, sem HA; IP muda em stop/start | Média | Alto | Alta | Elastic IP + snapshot + RDS em produção | DevOps |
| R-03 | Sem HTTPS/domínio | Alta | Médio | Alta | ALB + ACM ou CloudFront | DevOps |
| R-04 | SSH aberto para 0.0.0.0/0 | Média | Alto | Alta | Restringir CIDR / SSM Session Manager | DevOps |
| R-05 | Segredos de desenvolvimento no compose/realm | Alta | Médio | Média | Secrets Manager; trocar senhas em homolog | Segurança |
| R-06 | Sem backup automatizado de Postgres/Mongo | Média | Alto | Alta | Snapshot EBS + `pg_dump` agendado | DevOps |
| R-07 | Front/chat fora do compose de deploy | Alta | Médio | Média | Versionar compose completo (INC-07) | DevOps |
| R-08 | Dependência de terceiros (Stripe, Mapbox, FCM) | Média | Médio | Média | Fakes em teste; fallback e monitoramento | Backend |
| R-09 | Conflito de dependências no front | Alta | Baixo | Baixa | Alinhar Vitest/jest-dom (INC-03) | Front |
| R-10 | Testes flaky / stubs desatualizados | Média | Médio | Média | Contrato fake × serviço e revisão (INC-02) | Qualidade |
| R-11 | Cobertura alta sem detecção | Média | Alto | Média | Mutação + revisão de sobreviventes | Qualidade |
| R-12 | LGPD: dados pessoais em logs | Média | Alto | Alta | Mascarar PII; política de retenção | Segurança |
| R-13 | Custo AWS acima do previsto | Baixa | Médio | Baixa | Budget alert + instância única | Gestão |
| R-14 | Atraso na entrega por ambiente instável | Média | Médio | Média | Smoke antes da suíte; seed reproduzível | Gestão |
| R-15 | TypeScript 7 incompatível com Stryker | Certa | Baixo | Baixa | Pin TS 5.9.3 no dev (INC-04) | Qualidade |

**Mapa de calor (probabilidade × impacto):**

| | Impacto baixo | Impacto médio | Impacto alto |
|---|---|---|---|
| **Prob. alta** | R-09, R-15 | R-03, R-05, R-07 | — |
| **Prob. média** | — | R-08, R-10, R-14 | **R-01**, R-02, R-04, R-06, R-11, R-12 |
| **Prob. baixa** | — | R-13 | — |

### 4.2 Riscos priorizados (top 5)

1. **R-01 — perda de evento:** o maior risco arquitetural. Um usuário criado no Keycloak pode não existir no chat se o broker cair entre o commit e o publish. Mitigação definitiva: outbox.
2. **R-02/R-06 — indisponibilidade e backup:** instância única e banco local. Para produção real, RDS + snapshot + multi-AZ.
3. **R-03/R-04 — exposição:** HTTP puro e SSH aberto. Restringir security group e adicionar TLS.
4. **R-11 — falsa segurança da cobertura:** mitigado por mutação e revisão dos 72 mutantes sobreviventes do front.
5. **R-12 — LGPD:** logs de aplicação podem conter e-mail/telefone. Mascarar e definir retenção.

### 4.3 Riscos aceitos

| Risco | Justificativa |
|---|---|
| Sem HA | Ambiente de homologação acadêmico; custo inviável |
| Sem RDS | Volume baixo; compose atende à demonstração |
| Sem tracing distribuído | Métricas + correlation-id suficientes para o escopo |
| Sem teste de penetração formal | Coberto por validações de segurança e code review |

---

## 5. Plano de contingência

| Evento | Ação imediata | Responsável |
|---|---|---|
| Deploy falha no smoke | Rollback automático (`<env>-previous`) | Guardian/CD |
| Fila parada | Verificar consumidor, DLQ e broker; reprocessar | DevOps |
| Banco corrompido | Restaurar snapshot/`pg_dump` | DevOps |
| Custo acima do budget | Migrar para instância única / parar homolog | Gestão |
| Credencial vazada | Rotacionar secrets e revogar tokens | Segurança |

---

## 6. Conclusão

O custo do projeto é **baixo para o valor entregue**: ~**US$ 39–43/mês** para dois ambientes, ou ~**US$ 117–128** no período de três meses. Os riscos mais relevantes não são financeiros, e sim **arquiteturais e operacionais** (outbox, backup, TLS, isolamento de deploy) — todos mapeados com mitigação e responsável.
