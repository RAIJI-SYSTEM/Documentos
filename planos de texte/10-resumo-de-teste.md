# Relatório Resumo de Teste (Test Summary Report)

## 1. Escopo executado

Execuções por nível e serviço:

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

## 3. Métricas de qualidade

| Métrica | Meta | Resultado |
|---|---|---:|
| Cobertura de linhas — front | ≥ 70% | 98,50% |
| Cobertura de linhas — chat | ≥ 70% | 89,88% |
| Cobertura de linhas — `raiji-deliveries` | ≥ 80% | 93,6% |
| Gate JaCoCo (`raiji-app`) | ≥ 80% | configurado no `pom.xml` |
| Mutação — chat | ≥ 60% (meta 80%) | 86,84% |
| Mutação — front | ≥ 60% (meta 80%) | 79,44% |
| Regressão (detecção) | 100% da quebra | 5/5 casos falharam |
| E2E | 100% verde | 26/26 |
| Mensageria/DLQ | evidência completa | retenção + DLQ + reprocesso |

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
