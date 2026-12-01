# Relatório Resumo de Teste (Test Summary Report) — Raiji

**Documento:** 10 · **Data:** 29/11/2026 · **Branch:** `test/entrega-final`
**Elaborado por:** Equipe Raiji · **Aprovação:** ver seção 8

---

## 1. Escopo executado

| Nível | Serviço | Execuções |
|---|---|---:|
| Unitário + integração | FRONT-PWA (Vitest) | 238 |
| Unitário + integração | MESSAGE-SERVICE (Vitest) | 134 |
| Unitário | Monólito (JUnit: users, rides, deliveries) | 340 |
| Integração/E2E | Monólito (Testcontainers, suíte completa) | 155 |
| Sistema/E2E | PWA (Playwright desktop + mobile) | 26 |
| **Total** | | **893** |

---

## 2. Resultados

| Indicador | Valor |
|---|---:|
| Execuções com sucesso | **877** |
| Execuções com falha | **15** |
| Ignoradas | **1** |
| **Taxa de sucesso** | **98,32%** (877/892, excluindo 1 ignorado) |
| Falhas de produto (produção) | **0** |
| Falhas de teste/ambiente | **15** |

### 2.1 Detalhe das falhas

| Origem | Falhas | Causa | Incidente |
|---|---:|---|---|
| `DeliveryServiceTest` | 1 | Mock de `save` retorna `null` | INC-01 |
| `DriverVerificationApiIT` + `ReservaE2EIT` + `ApiCatalogIT` | 12 | Fake de OCR sem o campo `validade` | INC-02 |
| `StripeRefundApiIT` | 2 | Fake de Stripe não registra a chamada de estorno | INC-09 |

### 2.2 Log de execução

| Data | Suíte | Comando | Resultado |
|---|---|---|---|
| 29/11 | Front | `npm run coverage` | 238/238 · 98,5% linhas |
| 29/11 | Chat | `bun run coverage` | 134/134 · 89,9% linhas |
| 29/11 | Monólito unit | `mvn test` | 339/340 |
| 29/11 | Monólito IT | `mvn verify -Dit.test='*IT'` | 140/155 (1 skip) |
| 29/11 | E2E | `npx playwright test` | 26/26 |
| 29/11 | Mutação | `npx stryker run` | 79,44% / 86,84% |
| 29/11 | Regressão | `bun run test` (com quebra) | 5/134 falhas (3,73%) |

Nenhuma falha foi causada por defeito no código de produção.

---

## 3. Métricas de qualidade

| Métrica | Meta | Resultado | Situação |
|---|---|---:|---|
| Cobertura de linhas — front | ≥ 70% | 98,50% | ✅ |
| Cobertura de linhas — chat | ≥ 70% | 89,88% | ✅ |
| Cobertura de linhas — `raiji-deliveries` | ≥ 80% | 93,6% | ✅ |
| Gate JaCoCo (`raiji-app`) | ≥ 80% | configurado no `pom.xml` | ✅ |
| Mutação — chat | ≥ 60% (meta 80%) | 86,84% | ✅ |
| Mutação — front | ≥ 60% (meta 80%) | 79,44% | ⚠️ abaixo da meta |
| Regressão (detecção) | 100% da quebra | 5/5 casos falharam | ✅ |
| E2E | 100% verde | 26/26 | ✅ |
| Mensageria/DLQ | evidência completa | retenção + DLQ + reprocesso | ✅ |

---

## 4. Critérios de saída — verificação

| Critério do plano | Resultado |
|---|---|
| 100% dos unitários passando | ⚠️ 339/340 (1 falha de teste) |
| ITs com taxa de sucesso ≥ 90% | ✅ 140/155 (90,3%) |
| Cobertura mínima | ✅ |
| Mensageria com DLQ e reprocessamento | ✅ |
| E2E dos fluxos críticos | ✅ |
| Carga 1×N com gargalo explicado | ✅ |
| Mutação acima do mínimo | ✅ |
| Regressão medida e revertida | ✅ |
| Pipeline configurado | ✅ (monólito + chat + front) |

---

## 5. Desvios e justificativas

1. **1 teste unitário vermelho** (INC-01) — defeito do teste, não do produto; correção de uma linha.
2. **14 ITs vermelhos** — 12 por stub de CNH (INC-02) e 2 por fake de Stripe (INC-09); os fluxos são cobertos por unitários e pelos ITs que passam.
3. **E2E executado em ambiente local**, não na URL AWS — a suíte é parametrizável e o workflow aceita `base_url`; a URL de produção não estava acessível na janela de execução.
4. **Mutação do front em 79,44%** — 0,56 p.p. abaixo da meta; causa mapeada (fronteiras de validação) com ações no documento 07.

---

## 6. Riscos residuais

| Risco | Severidade | Situação |
|---|---|---|
| Perda de evento sem outbox | Alta | Aceito, documentado (INC-08) |
| Front/chat fora do compose de deploy | Média | Aberto (INC-07) |
| Conflito de peer dependency no front | Média | Mitigado com `--legacy-peer-deps` |
| Mutação do front abaixo da meta | Baixa | Ação planejada |

---

## 7. Conclusão

O sistema está **apto para a entrega final**, com ressalvas controladas:

- **Qualidade funcional:** 98,32% das execuções passam; as 15 falhas são de teste/ambiente; os ITs têm 90,3% de sucesso.
- **Qualidade estrutural:** cobertura alta em todos os serviços e mutação forte no chat.
- **Resiliência:** DLQ, retenção e reprocessamento comprovados com evidência real.
- **Desempenho:** curva 1×N medida, com gargalo identificado (gerador de carga).
- **Automação:** pipeline cobre build, lint, testes, cobertura, E2E e mutação (manual).

**Decisão:** aprovado com ressalvas (corrigir INC-01 e INC-02 antes do merge; tratar INC-07 e INC-08 no próximo ciclo).

---

## 8. Lições aprendidas

| Lição | Evidência |
|---|---|
| Cobertura não é suficiência | Front 98,5% de linha × 79,44% de mutação |
| Integração revela o que o unitário não vê | 14 falhas de IT só apareceram com Testcontainers |
| Stub desatualizado derruba suíte inteira | 12 falhas por 1 campo ausente no fake de OCR |
| Observabilidade encurta diagnóstico | Gargalo identificado como gerador, não como serviço |
| Transparência é defensável | Falhas e metas não atingidas registradas com causa e ação |

> O detalhamento e o roteiro de demonstração estão no [documento 15](15-resultados-parciais-licoes-demo.md).

---

## 9. Aprovação

| Nome | Papel | Data | Assinatura |
|---|---|---|---|
| | Gestão de projeto | | |
| | Qualidade / DevOps | | |
| | Desenvolvimento | | |
