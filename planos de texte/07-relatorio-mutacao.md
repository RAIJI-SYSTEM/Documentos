# Relatório de Teste de Mutação

## 1. O que é e por que foi feito

Cobertura de linha responde “o teste executou este código?”. Mutação responde “o teste **detectaria** um defeito aqui?”. O Stryker altera pequenas partes do código (trocando `>` por `>=`, removendo uma condição, mudando um literal) e executa a suíte:

- **mutante morto** → algum teste falhou = a suíte detectou o defeito;
- **mutante sobrevivente** → a suíte passou = há um buraco na verificação.

**Escore de mutação** = `mortos / (mortos + sobreviventes)`.

Exemplo (front, execução completa): 491 mortos, 58 sobreviventes e 1 sem cobertura → escore total `491/550 = 89,27%`; escore coberto `491/549 = 89,44%`.

---

## 2. Resultado — FRONT-PWA

| Arquivo | Escore | Mortos | Sobreviventes |
|---|---:|---:|---:|
| `services/board.ts` | **100%** | 48 | 0 |
| `utils/formatDate.ts` | **96,15%** | 50 | 2 |
| `utils/phone.ts` | **91,11%** | 41 | 4 |
| `utils/driverValidation.ts` | **85,50%** | 112 | 18 |
| `utils/attachments.ts` | **63,29%** | 50 | 29 |
| **Total (execução completa)** | **89,27%** | **491** | **58** (+1 sem cobertura) |

Tempo: 39 s · 5,10 testes por mutante em média.

### 2.1 Análise dos sobreviventes

| Arquivo | Exemplo de mutante | Por que sobreviveu | Ação recomendada |
|---|---|---|---|
| `attachments.ts` | `bytes <= 1024` → `bytes <= 1024 * 1024` | Não há teste exatamente na fronteira de 1 KB/1 MB | Adicionar valor-limite (1023, 1024, 1025) |
| `attachments.ts` | `ext \|\| ext !== name` → `ext` | Falta caso de extensão ausente/ambígua | Testar arquivo sem extensão e nome com pontos |
| `driverValidation.ts` | regex de placa sem `^`/`$` | Testes usam placas válidas, não sufixos/prefixos | Testar `ABC1234XYZ`, `XABC1234` |
| `driverValidation.ts` | repetição `(\d)\1{10}$` | Falta CPF com 11 dígitos iguais | Testar `11111111111` |
| `phone.ts` | `replace(/\D/g,'')` → literal | Teste não cobre entrada só com letras | Testar `"abc"`, `"11a9999b8888"` |

**Leitura:** a suíte é forte em serviços (`board` 100%) e fraca em **fronteiras de validação** (`attachments` 63,29%). O escore total de **89,27%** fica **acima da meta de 80%**; os sobreviventes restantes concentram-se nas fronteiras de validação, sobretudo em `attachments.ts` (29 de 58).

---

## 3. Resultado — MESSAGE-SERVICE

| Arquivo | Escore | Mortos | Sobreviventes |
|---|---:|---:|---:|
| `modules/messages/attachment-rules.ts` | **100,00%** | 42 | 0 |
| `shared/schemas.ts` | **100,00%** | 10 | 0 |
| `config/storage.ts` | **66,67%** | 16 | 8 |
| **Total (execução completa)** | **97,21%** | **279** | **8** |

Tempo: 50 s · 6,69 testes por mutante em média.

### 3.1 Análise dos sobreviventes

| Arquivo | Mutante | Interpretação |
|---|---|---|
| `storage.ts` | fallback de endpoint/região (`\|\|` → `&&`) | Testes não cobrem S3 sem `endpoint`/`region` |
| `storage.ts` | literais de bucket/path-style | Configuração é validada por presença, não por valor exato |

**Leitura:** as regras de anexo (o ativo de segurança mais sensível do chat) têm **100% de mutação** — ótimo sinal. O ponto fraco é a **configuração de storage** (S3 opcional), que não tem teste de combinações.

---

## 4. Conclusão

A mutação mostra que cobertura alta não garante detecção: front (89,27%) e chat
(97,21%) ficam acima da meta de 80%, com sobreviventes concentrados em fronteiras
de validação. O escore é suficiente para a entrega e as lacunas estão mapeadas.
