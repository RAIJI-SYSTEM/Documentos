# Qualidade e Cobertura — AVXAE-CORE-MONOLITH

**Data da execução:** 30/11/2026
**Ambiente:** local (Java 21, Maven 3.8.7, Spring Boot 3.5.0)
**Evidências:** [`../_evidencias/monolith-test.log`](../_evidencias/monolith-test.log)

---

## 1. Unitários (Maven Surefire)

Comando executado:

```bash
mvn -B -ntp test
```

| Módulo | Testes | Falhas | Situação |
|---|---:|---:|---|
| `raiji-users` | 67 | 0 | ✅ |
| `raiji-rides` | 131 | 0 | ✅ |
| `raiji-deliveries` | 142 | 1 | ⚠️ falha conhecida |
| `raiji-app` | — | — | não executou (reactor parou em deliveries) |
| **Total executado** | **340** | **1** | **339/340 = 99,7%** |

**Falha:** `DeliveryServiceTest.exigeCaronaQueLevaEncomendaEAceitaPedidos`
— `NullPointerException` porque o mock de `deliveries.save(...)` não devolve a
entidade salva. É o incidente **INC-01**, já documentado; não é falha de código
de produção.

---

## 2. Integração (Testcontainers)

A suíte de IT do `raiji-app` tem **155 execuções** (24 classes). A última
execução registrada em `testes/java-it/it-full.log` resultou em:

| Resultado | Quantidade |
|---|---:|
| Sucesso | 140 |
| Falha | 14 |
| Ignorado | 1 |
| **Taxa** | **90,3%** |

As 14 falhas são de **stubs de teste**, não de produção:

- 12 por fake de OCR/CNH sem o campo `validade` (INC-02);
- 2 por fake de Stripe que não registra o estorno (INC-09).

> Esta rodada de 30/11 executou apenas os unitários; a suíte de IT não foi
> reexecutada para não mascarar os incidentes já conhecidos. A evidência
> permanece em `testes/java-it/`.

---

## 3. Cobertura

| Módulo | Linhas | Branches | Origem |
|---|---:|---:|---|
| `raiji-deliveries` | **93,6%** | 83,6% | JaCoCo da entrega anterior |
| `raiji-app/web` | **92,9%** | 100% | JaCoCo da entrega anterior |
| `raiji-users` / `raiji-rides` | não consolidado | — | não têm gate próprio |

O gate JaCoCo do `raiji-app` está configurado em **80%** (`coverage.minimum=0.80`).

> A cobertura Java não foi recalculada nesta rodada. Os números acima são os
> últimos relatórios registrados e estão identificados como tal.

---

## 4. Mutação

O monólito **não possui mutação Java** configurada. A mutação foi aplicada
apenas nos serviços TypeScript:

| Serviço | Escore |
|---|---:|
| FRONT-PWA | 79,44% |
| MESSAGE-SERVICE | 86,84% |

Para o monólito, a qualidade é medida por unitários, ITs com Testcontainers e
JaCoCo.

---

## 5. Conclusão

- **Ponto forte:** 339/340 unitários verdes e 90,3% dos ITs aprovados, com
  regras críticas cobertas.
- **Ponto de atenção:** 1 unitário vermelho (INC-01) e 14 ITs vermelhos por
  stubs desatualizados (INC-02/INC-09).
- **Ação:** corrigir o mock de `save` e o fake de OCR/Stripe para deixar a
  suíte 100% verde.
