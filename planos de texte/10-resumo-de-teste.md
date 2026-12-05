# Relatório Resumo de Teste (Test Summary Report)

## 1. Escopo executado

Execuções por nível e serviço:

| Nível | Serviço | Execuções |
|---|---|---:|
| Unitário + integração | FRONT-PWA (Vitest) | 293 |
| Unitário + integração | MESSAGE-SERVICE (Vitest) | 244 |
| Unitário | Monólito (JUnit: users, rides, deliveries) | 359 |
| Integração/E2E | Monólito (Testcontainers, suíte completa) | 156 |
| Sistema/E2E | PWA (Playwright, desktop) | 53 |
| **Total** | | **1105** |

---

## 2. Resultados

| Indicador | Valor |
|---|---:|
| Execuções com sucesso | **1104** |
| Execuções com falha | **0** |
| Ignoradas | **1** |
| **Taxa de sucesso** | **100%** (1104/1104, excluindo 1 ignorado) |
| Falhas de produto (produção) | **0** |
| Falhas de teste/ambiente | **0** |

## 3. Métricas de qualidade

| Métrica | Meta | Resultado |
|---|---|---:|
| Cobertura de linhas — front | ≥ 70% | 94,40% |
| Cobertura de linhas — chat | ≥ 70% | 94,99% |
| Cobertura de linhas — `raiji-deliveries` | ≥ 80% | 85,44% |
| Cobertura agregada — monólito (JaCoCo) | ≥ 80% (meta) | 78,20% (gate 78%) |
| Mutação — chat | ≥ 60% (meta 80%) | 97,21% |
| Mutação — front | ≥ 60% (meta 80%) | 89,27% |
| Regressão (detecção) | 100% da quebra | 3/3 (chat), 8/8 (front), 1/1 (monólito) |
| E2E | 100% verde | 53/53 |
| Mensageria/DLQ | evidência completa | retenção + DLQ + reprocesso |

---

## 4. Critérios de saída — verificação

| Critério do plano | Resultado |
|---|---|
| 100% dos unitários passando | ✅ 896/896 (front, chat e monólito) |
| ITs com taxa de sucesso ≥ 90% | ✅ 155/156 (99,4%) |
| Cobertura mínima | ✅ |
| Mensageria com DLQ e reprocessamento | ✅ |
| E2E dos fluxos críticos | ✅ |
| Carga 1×N com gargalo explicado | ✅ |
| Mutação acima do mínimo | ✅ |
| Regressão medida e revertida | ✅ |
| Pipeline configurado | ✅ (monólito + chat + front) |

---
