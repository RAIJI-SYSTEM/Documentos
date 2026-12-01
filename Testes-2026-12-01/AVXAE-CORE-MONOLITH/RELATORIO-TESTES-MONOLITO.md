# Relatório de Testes — AVXAE-CORE-MONOLITH

**Data:** 01/12/2026
**Serviço:** `AVXAE-CORE-MONOLITH` (Java 21 + Spring Boot 3.5 + Maven)
**Logs:** [`logs/`](logs/)

---

## 1. Ambiente

- OpenJDK 21.0.13
- Maven 3.8.7
- Spring Boot 3.5.0
- Testcontainers (PostgreSQL/PostGIS + Keycloak) para os ITs
- Docker API configurada (`DOCKER_API_VERSION=1.45`)

---

## 2. Testes unitários (Surefire)

**Comando:**

```bash
mvn -B -ntp test
```

| Módulo | Executados | Falhas | Situação |
|---|---:|---:|---|
| `raiji-users` | 67 | 0 | ✅ |
| `raiji-rides` | 131 | 0 | ✅ |
| `raiji-deliveries` | 142 | 1 | ⚠️ |
| `raiji-app` | — | — | não executou (reactor parou em deliveries) |
| **Total** | **340** | **1** | **339/340 = 99,7%** |

**Duração:** 21,1 s.

### Falha

`DeliveryServiceTest.exigeCaronaQueLevaEncomendaEAceitaPedidos`
(`DeliveryServiceTest.java:155`):

```
NullPointerException: Cannot invoke "com.raiji.deliveries.domain.Delivery.getId()"
because "d" is null
  at DeliveryService.request(DeliveryService.java:102)
```

**Causa:** o mock de `deliveries.save(...)` não devolve a entidade salva.
**Incidente:** INC-01. Não é falha de código de produção.

**Evidência:** [`logs/unit-test.log`](logs/unit-test.log)

---

## 3. Testes de integração (Failsafe/Testcontainers)

Os ITs foram executados separadamente, porque o `mvn test` para no módulo
`raiji-deliveries` por causa da falha acima:

```bash
mvn -B -ntp -DskipTests -Djacoco.skip=true install
mvn -B -ntp -pl raiji-app -DskipTests=false \
  failsafe:integration-test failsafe:verify -Dit.test='*IT'
```

| Métrica | Resultado |
|---|---:|
| Testes executados | **155** |
| Aprovados | **140** |
| Falhas | **14** |
| Ignorados | **1** |
| Taxa | **90,3%** |
| Duração | ~1 min 58 s |

### Falhas por classe

| Classe | Falhas | Causa |
|---|---:|---|
| `DriverVerificationApiIT` | 6 | fake de OCR sem o campo `validade` da CNH |
| `ReservaE2EIT` | 5 | motorista nunca fica `APPROVED` (mesma causa) |
| `ApiCatalogIT` | 1 | `POST /api/users/me/driver` responde 409 em vez de 2xx |
| `StripeRefundApiIT` | 2 | fake de Stripe não registra a chamada de estorno |
| **Total** | **14** | — |

**Incidentes:** INC-02 (CNH, 12 falhas) e INC-09 (Stripe, 2 falhas).

**Evidência:** [`logs/it-test.log`](logs/it-test.log),
[`logs/failsafe-summary.xml`](logs/failsafe-summary.xml)

---

## 4. Consolidado do monólito

| Camada | Execuções | Passaram | Falharam | Ignoradas |
|---|---:|---:|---:|---:|
| Unitários | 340 | 339 | 1 | 0 |
| Integração | 155 | 140 | 14 | 1 |
| **Total** | **495** | **479** | **15** | **1** |

**Taxa de sucesso:** **479/494 = 96,96%** (excluindo 1 ignorado).

---

## 5. Conclusão

- **Ponto forte:** 339/340 unitários e 140/155 ITs aprovados; regras de carona,
  reserva, pagamento, entrega, mural, frete e autorização cobertas.
- **Ponto de atenção:** 1 unitário vermelho (INC-01) e 14 ITs vermelhos por
  stubs desatualizados (INC-02/INC-09).
- **Ação:** corrigir o mock de `save` e os fakes de OCR/Stripe para deixar a
  suíte 100% verde.
