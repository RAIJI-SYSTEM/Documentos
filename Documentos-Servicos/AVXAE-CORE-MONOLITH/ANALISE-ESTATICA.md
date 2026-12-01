# Análise Estática — AVXAE-CORE-MONOLITH

**Data:** 30/11/2026
**Ferramenta:** PMD 7.3.0 (plugin Maven `maven-pmd-plugin:3.25.0`)
**Comando:**

```bash
mvn -B -ntp org.apache.maven.plugins:maven-pmd-plugin:3.25.0:pmd -DskipTests
```

**Resultado do build:** `BUILD SUCCESS` (o PMD não está configurado como gate
de falha; ele apenas gera o relatório).

**Evidências:** [`../_evidencias/monolith-pmd.log`](../_evidencias/monolith-pmd.log),
[`pmd-rides.xml`](../_evidencias/pmd-rides.xml) e
[`pmd-deliveries.xml`](../_evidencias/pmd-deliveries.xml).

---

## 1. Resumo

| Módulo | Violações |
|---|---:|
| `raiji-common` | 0 |
| `raiji-security` | 0 |
| `raiji-users` | 0 |
| `raiji-rides` | 6 |
| `raiji-deliveries` | 4 |
| `raiji-app` | 0 |
| **Total** | **10** |

---

## 2. Violações encontradas

### `raiji-rides` — 6

| Regra | Arquivo:linha | Descrição |
|---|---|---|
| `UnusedPrivateMethod` | `Ride.java:158` | Método privado `validateCargo()` não utilizado |
| `UnnecessaryFullyQualifiedName` | `RidePassenger.java:85` | `java.util.UUID` já está importado |
| `UnnecessaryFullyQualifiedName` | `RidePassenger.java:184` | `java.util.UUID` já está importado |
| `UnnecessaryFullyQualifiedName` | `RidePassenger.java:185` | `java.util.UUID` já está importado |
| `UnusedFormalParameter` | `PayoutRepository.java:138` | Parâmetro `n` não utilizado |
| `UnusedFormalParameter` | `CouponRepository.java:111` | Parâmetro `row` não utilizado |

### `raiji-deliveries` — 4

| Regra | Arquivo:linha | Descrição |
|---|---|---|
| `UnnecessaryImport` | `BoardService.java:37` | Import de `SegmentPricing` não utilizado |
| `UnnecessaryFullyQualifiedName` | `Delivery.java:99` | `java.util.UUID` já está importado |
| `UnnecessaryFullyQualifiedName` | `Delivery.java:190` | `java.util.UUID` já está importado |
| `UnnecessaryFullyQualifiedName` | `Delivery.java:191` | `java.util.UUID` já está importado |

---

## 3. Interpretação

- Nenhuma violação é de **segurança** ou de **correção funcional**; são
  principalmente estilo (nome totalmente qualificado redundante) e código
  morto/parâmetros não usados.
- O método `Ride.validateCargo()` morto pode ser removido ou passar a ser
  usado; o mesmo vale para o import de `SegmentPricing` em `BoardService`.
- O projeto **não tem** SpotBugs, Checkstyle, PMD ou Sonar configurados no
  `pom.xml` nem no CI. Esta execução foi um **diagnóstico avulso** para cobrir
  a exigência de análise estática da 2ª entrega.

## 4. Recomendações

1. Fixar o PMD no `pom.xml` com ruleset versionado.
2. Adicionar SpotBugs para análise de bytecode (bugs de null, concorrência etc.).
3. Publicar o relatório como artefato do CI.
4. Corrigir as 10 violações atuais e definir `failOnViolation` para novas.
