# Relatório de Incidentes

## 1. Objetivo

Registrar os incidentes encontrados na entrega, com severidade, componente, status e ação.

## 2. Resumo

Distribuição dos incidentes por severidade e status:

| Severidade | Abertos/Aceitos | Mitigados | Fechados | Total |
|---|---:|---:|---:|---:|
| Crítica | 0 | 0 | 0 | 0 |
| Alta | 1 | 0 | 0 | 1 |
| Média | 3 | 1 | 0 | 4 |
| Baixa | 3 | 1 | 0 | 4 |
| **Total** | **7** | **2** | **0** | **9** |

Nenhum incidente crítico. O único risco alto é **arquitetural** (falta de outbox), aceito e documentado.

---

## 3. Incidentes

| ID | Severidade | Componente | Status | Descrição e ação |
|---|---|---|---|---|
| INC-01 | Baixa | `raiji-deliveries` / `DeliveryServiceTest` | Aberto | Teste falha com `NullPointerException` porque o mock de `save` não devolve a entidade; corrigir o mock e reexecutar o módulo. |
| INC-02 | Média | `raiji-app` (ITs) | Aberto | Fake de OCR sem `validade` derruba 12 ITs (6 em `DriverVerificationApiIT`, 5 em `ReservaE2EIT`, 1 em `ApiCatalogIT`); adicionar a validade ao fake e reexecutar. |
| INC-03 | Média | `FRONT-PWA` (npm) | Mitigado | `ERESOLVE` entre `jest-dom@8` e Vitest 4; CI usa `--legacy-peer-deps` até alinhar as versões. |
| INC-04 | Baixa | `MESSAGE-SERVICE` (Stryker) | Mitigado | Stryker 10 incompatível com TypeScript 7; pin `typescript@5.9.3` apenas no dev. |
| INC-05 | Baixa | Documentação | Aberto | IDs `CT-019`, `CT-020`, `CT-021` e `CT-022` repetidos em arquivos diferentes; renumerar por domínio. |
| INC-06 | Baixa | `MESSAGE-SERVICE` | Aberto | `src/models/user.model.ts` é código morto e sem cobertura; remover. |
| INC-07 | Média | Implantação | Aberto | Compose cobre só o monólito; front/chat exigem passos manuais; versionar compose completo no deploy. |
| INC-08 | Alta | Integração Keycloak/Monólito → RabbitMQ | Aceito | Publicação após o commit sem outbox pode perder evento; adotar outbox ou reconciliação periódica. |
| INC-09 | Média | `raiji-app` / `StripeRefundApiIT` | Aberto | Fake de Stripe não registra o estorno em 2 ITs; revisar o wiring e reexecutar. |

---

## 4. Conclusão

Nenhum incidente crítico: as falhas abertas são de teste/ambiente e as
correções estão priorizadas. O único risco alto é arquitetural (falta de
outbox) e está aceito e documentado.
