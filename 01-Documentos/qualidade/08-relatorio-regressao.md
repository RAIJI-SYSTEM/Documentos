# Relatório de Regressão e Análise de Falhas — Raiji

**Documento:** 08 · **Data:** 29/11/2026 · **Alvo:** MESSAGE-SERVICE (chat)
**Evidências:** [`evidencias/regressao/regressao-chat.log`](../evidencias/regressao/regressao-chat.log), [`regressao-chat-revert.log`](../evidencias/regressao/regressao-chat-revert.log)

---

## 1. Objetivo

Cumprir o exercício formal da disciplina: **quebrar propositalmente uma funcionalidade**, executar a suíte de regressão automatizada e reportar **quantos casos falharam e qual o percentual** em relação ao total.

---

## 2. Baseline (antes da quebra)

```bash
cd MESSAGE-SERVICE
bun run test
```

```
Test Files  13 passed (13)
     Tests  134 passed (134)
```

Suíte 100% verde, 134 testes em 13 arquivos.

---

## 3. Alteração proposital

**Arquivo:** `src/modules/messages/attachment-rules.ts`
**Funcionalidade:** regras de anexo do chat (tamanho máximo e tipos permitidos).

| Constante/regra | Original | Alterado |
|---|---|---|
| `MAX_ATTACHMENT_BYTES` | `10 * 1024 * 1024` (10 MB) | `20 * 1024 * 1024` (20 MB) |
| `IMAGE_TYPES` | sem SVG | inclui `image/svg+xml` |

```diff
- export const MAX_ATTACHMENT_BYTES = 10 * 1024 * 1024; // 10 MB
+ export const MAX_ATTACHMENT_BYTES = 20 * 1024 * 1024; // 20 MB

- const IMAGE_TYPES = [... "image/heic", "image/heif"];
+ const IMAGE_TYPES = [... "image/heic", "image/heif", "image/svg+xml"];
```

Essa é uma quebra realista: aumenta o limite de armazenamento e reabre uma brecha de segurança (SVG pode carregar script).

---

## 4. Execução da regressão

```bash
bun run test
```

### 4.1 Resultado

```
 Test Files  3 failed | 10 passed (13)
      Tests  5 failed | 129 passed (134)
```

| Métrica | Valor |
|---|---:|
| Casos executados | 134 |
| Casos com falha | **5** |
| Casos com sucesso | 129 |
| **Percentual de falha (casos)** | **3,73%** |
| Arquivos com falha | **3 de 13** = **23,08%** |
| Tempo | ~4 s |

### 4.2 Casos que falharam

| # | Arquivo | Caso | O que detectou |
|---|---|---|---|
| 1 | `test/unit/attachment-rules.test.ts` | “recusa tipos perigosos ou desconhecidos” | SVG passou a ser aceito |
| 2 | `test/unit/attachment-rules.test.ts` | “mantém os limites combinados com o app” | Limite mudou de 10 MB para 20 MB |
| 3 | `test/integration/routes.test.ts` | “POST /attachments recusa tipo não permitido (415)” | Rota passou a aceitar SVG |
| 4 | `test/integration/message.service.test.ts` | “recusa tipo não permitido” | Serviço passou a aceitar SVG |
| 5 | `test/integration/message.service.test.ts` | “recusa arquivo acima de 10 MB” | Serviço aceitou arquivo de 15 MB |

**Cobertura da falha:** a quebra foi detectada em **unitário e integração**, em **duas camadas** e **três arquivos** — exatamente o comportamento esperado de uma suíte em pirâmide.

### 4.3 Saída real (trecho)

```
FAIL  test/unit/attachment-rules.test.ts > recusa tipos perigosos ou desconhecidos
AssertionError: expected 'image' to be null

FAIL  test/unit/attachment-rules.test.ts > mantém os limites combinados com o app
AssertionError: expected 20971520 to be 10485760

FAIL  test/integration/routes.test.ts > POST /attachments recusa tipo não permitido (415)
AssertionError: expected 200 to be 415

FAIL  test/integration/message.service.test.ts > recusa tipo não permitido
FAIL  test/integration/message.service.test.ts > recusa arquivo acima de 10 MB
```

---

## 5. Reversão e confirmação

```bash
git checkout -- src/modules/messages/attachment-rules.ts
bun run test
```

```
Test Files  13 passed (13)
     Tests  134 passed (134)
```

A suíte volta a 100% — confirmando que as 5 falhas eram causadas exclusivamente pela alteração.

---

## 6. Análise

1. **Detecção rápida:** 4 segundos para apontar a quebra, sem necessidade de subir o stack completo.
2. **Diagnóstico preciso:** as mensagens de falha indicam o limite e o tipo, não um erro genérico.
3. **Cobertura em camadas:** a regra é testada isolada (unitário) e no contrato HTTP (integração).
4. **Ponto de melhoria:** o caso “arquivo acima de 10 MB” usava 15 MB; um valor logo acima do limite (10 MB + 1 byte) tornaria a falha mais específica.

### 6.1 O que a regressão não pegou (e por quê)

| Aspecto | Foi detectado? | Motivo |
|---|---|---|
| Tipo SVG permitido | ✅ | Teste de MIME proibido |
| Limite de 10 MB alterado | ✅ | Teste de tamanho |
| Contrato HTTP 415 | ✅ | Teste de rota |
| Persistência no Mongo | ❌ | O teste de integração usa serviço com mock de storage; o efeito no banco não é verificado neste cenário |
| Notificação/push | ❌ | Fora do escopo da regra de anexo |
| Regressão visual no front | ❌ | Coberta por E2E, não por esta suíte |

**Leitura:** a suíte é forte na regra e no contrato, mas não substitui o E2E nem testes de persistência para esse fluxo. É exatamente o tipo de lacuna que a pirâmide distribui entre camadas.

---

## 7. Conclusão

| Pergunta da disciplina | Resposta |
|---|---|
| Quantos casos falharam? | **5** |
| Qual a porcentagem? | **3,73%** (5/134) |
| A suíte detectou a quebra? | **Sim**, em unitário e integração |
| O sistema voltou ao normal? | **Sim**, 134/134 após reverter |

O experimento comprova que a suíte de regressão do chat é **sensível a mudanças de regra de negócio** e serve como gate confiável no pipeline.
