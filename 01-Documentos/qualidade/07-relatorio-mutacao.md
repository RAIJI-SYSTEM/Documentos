# Relatório de Teste de Mutação — Raiji

**Documento:** 07 · **Data:** 29/11/2026 · **Ferramenta:** StrykerJS 10.1.1
**Alvos:** FRONT-PWA e MESSAGE-SERVICE · **Evidências:** `../evidencias/mutacao-front/`, `../evidencias/mutacao-chat/`

---

## 1. O que é e por que foi feito

Cobertura de linha responde “o teste executou este código?”. Mutação responde “o teste **detectaria** um defeito aqui?”. O Stryker altera pequenas partes do código (trocando `>` por `>=`, removendo uma condição, mudando um literal) e executa a suíte:

- **mutante morto** → algum teste falhou = a suíte detectou o defeito;
- **mutante sobrevivente** → a suíte passou = há um buraco na verificação.

**Escore de mutação** = `mortos / (mortos + sobreviventes)`.

Exemplo (front): 282 mortos, 72 sobreviventes e 1 sem cobertura → escore total `282/355 = 79,44%`; escore coberto `282/354 = 79,66%`.

---

## 2. Configuração

| Item | Front | Chat |
|---|---|---|
| Runner | Vitest | Vitest |
| `ignorePatterns` | `node_modules`, `.next`, `coverage`, `load-tests`, `e2e`, `reports` | `node_modules`, `load-tests`, `reports` |
| Thresholds | high 80 / low 60 / break 0 | high 80 / low 60 / break 0 |
| Timeout por mutante | 20 s | 20 s |
| Concorrência | 2 | 2 |
| Relatórios | HTML + JSON | HTML + JSON |

Arquivos: [`FRONT-PWA/stryker.conf.json`](../../FRONT-PWA/stryker.conf.json), [`MESSAGE-SERVICE/stryker.conf.json`](../../MESSAGE-SERVICE/stryker.conf.json).

---

## 3. Resultado — FRONT-PWA

**Escopo:** `phone.ts`, `formatDate.ts`, `driverValidation.ts`, `attachments.ts`, `board.ts` (regras puras e validações usadas por várias telas).

| Arquivo | Escore | Mortos | Sobreviventes |
|---|---:|---:|---:|
| `services/board.ts` | **93,75%** | 45 | 3 |
| `utils/formatDate.ts` | **96,15%** | 50 | 2 |
| `utils/phone.ts` | **91,11%** | 41 | 4 |
| `utils/driverValidation.ts` | **73,28%** | 96 | 34 |
| `utils/attachments.ts` | **63,29%** | 50 | 29 |
| **Total** | **79,44%** | **282** | **72** (+1 sem cobertura) |

Tempo: 2 min 10 s · 3,52 testes por mutante em média.

### 3.1 Análise dos sobreviventes

| Arquivo | Exemplo de mutante | Por que sobreviveu | Ação recomendada |
|---|---|---|---|
| `attachments.ts` | `bytes <= 1024` → `bytes <= 1024 * 1024` | Não há teste exatamente na fronteira de 1 KB/1 MB | Adicionar valor-limite (1023, 1024, 1025) |
| `attachments.ts` | `ext \|\| ext !== name` → `ext` | Falta caso de extensão ausente/ambígua | Testar arquivo sem extensão e nome com pontos |
| `driverValidation.ts` | regex de placa sem `^`/`$` | Testes usam placas válidas, não sufixos/prefixos | Testar `ABC1234XYZ`, `XABC1234` |
| `driverValidation.ts` | repetição `(\d)\1{10}$` | Falta CPF com 11 dígitos iguais | Testar `11111111111` |
| `phone.ts` | `replace(/\D/g,'')` → literal | Teste não cobre entrada só com letras | Testar `"abc"`, `"11a9999b8888"` |
| `board.ts` | template `` `${p.name}, ${p.address}` `` | Falta caso com `address` nulo | Testar ponto sem endereço |

**Leitura:** a suíte é forte em serviços (`board` 93,75%) e fraca em **fronteiras de validação** (`attachments` 63,29%). O escore total de **79,44%** fica **abaixo da meta de 80%** por uma margem pequena — os casos de valor-limite acima devem ultrapassá-la.

---

## 4. Resultado — MESSAGE-SERVICE

**Escopo:** `attachment-rules.ts`, `schemas.ts`, `storage.ts` (contrato de anexos e configuração S3).

| Arquivo | Escore | Mortos | Sobreviventes |
|---|---:|---:|---:|
| `modules/messages/attachment-rules.ts` | **100,00%** | 42 | 0 |
| `shared/schemas.ts` | **80,00%** | 8 | 2 |
| `config/storage.ts` | **66,67%** | 16 | 8 |
| **Total** | **86,84%** | **66** | **10** |

Tempo: 2 min 17 s · 11,50 testes por mutante em média.

### 4.1 Análise dos sobreviventes

| Arquivo | Mutante | Interpretação |
|---|---|---|
| `storage.ts` | fallback de endpoint/região (`\|\|` → `&&`) | Testes não cobrem S3 sem `endpoint`/`region` |
| `storage.ts` | literais de bucket/path-style | Configuração é validada por presença, não por valor exato |
| `schemas.ts` | regex de ObjectId sem `^`/`$` | Falta caso com 24 hex no meio de string maior |

**Leitura:** as regras de anexo (o ativo de segurança mais sensível do chat) têm **100% de mutação** — ótimo sinal. O ponto fraco é a **configuração de storage** (S3 opcional), que não tem teste de combinações.

---

## 5. Comparação com a cobertura

| Serviço | Cobertura de linhas | Mutação | Interpretação |
|---|---:|---:|---|
| Front | 98,50% | 79,44% | Alta execução, detecção moderada — lacunas em fronteiras |
| Chat | 89,88% | 86,84% | Boa correlação; regra de negócio com 100% |

O front ilustra bem por que mutação é necessária: **98,5% de linha** não impediu 72 mutantes de sobreviverem.

### 5.1 Plano de ação para elevar o escore

| Ação | Arquivo | Casos a adicionar | Ganho estimado |
|---|---|---|---|
| Valor-limite de tamanho | `attachments.ts` | 1023/1024/1025 bytes, 1 MB ± 1 | +10 a 15 mortos |
| Extensão ausente/ambígua | `attachments.ts` | `arquivo`, `a.b.c`, `.hidden` | +5 a 8 |
| Prefixo/sufixo de placa | `driverValidation.ts` | `ABC1234XYZ`, `XABC1234` | +8 a 12 |
| CPF repetido | `driverValidation.ts` | `11111111111` | +2 |
| Telefone com letras | `phone.ts` | `"abc"`, `"11a9999b8888"` | +2 a 4 |
| Ponto sem endereço | `board.ts` | `{ name, address: null }` | +1 a 2 |
| Storage sem endpoint/região | `storage.ts` | combinações de env | +4 a 6 |
| ObjectId com 24 hex no meio | `schemas.ts` | `"x" + 24 hex + "y"` | +2 |

**Meta:** front ≥ 85% e chat ≥ 90% no próximo ciclo.

### 5.2 Mutantes equivalentes

Nem todo sobrevivente é um buraco real. Alguns mutantes não alteram o comportamento observável (ex.: troca de literal usada apenas como fallback de configuração). A equipe deve classificá-los como **equivalentes** e documentar a justificativa, em vez de criar testes artificiais só para “matar” o mutante.

| Arquivo | Mutante provável equivalente | Justificativa |
|---|---|---|
| `storage.ts` | literais de bucket/path-style | O valor é sobrescrito por env em produção |
| `formatDate.ts` | objeto de opções vazio | `Intl.DateTimeFormat` usa defaults equivalentes |

---

## 6. Como reproduzir

```bash
# front
cd FRONT-PWA
npm ci --legacy-peer-deps
npx stryker run

# chat
cd MESSAGE-SERVICE
bun install --frozen-lockfile
npx stryker run
```

> **Nota técnica:** o chat declara TypeScript 5.9.3 no `devDependencies` porque o Stryker 10 ainda não é compatível com o TypeScript 7 usado originalmente no projeto (o runner falha em `ts.parseConfigFileTextToJson`). O runtime Bun não é afetado.

---

## 7. Conclusão

- **Chat: 86,84%** — acima da meta, com destaque para `attachment-rules` em 100%.
- **Front: 79,44%** — ligeiramente abaixo da meta, com causa clara (fronteiras de validação e casos nulos).
- O escore é **defensável**: não é inflado por testes triviais, e os sobreviventes estão mapeados com ação concreta.
- Próximo ciclo: adicionar ~15 casos de valor-limite em `attachments`/`driverValidation` e repetir a medição para superar 85% no front.
