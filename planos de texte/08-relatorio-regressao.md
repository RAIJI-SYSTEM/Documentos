# Relatório de Regressão e Análise de Falhas

## 1. Objetivo

Cumprir o exercício formal da disciplina: **quebrar propositalmente uma funcionalidade**, executar a suíte de regressão automatizada e reportar **quantos casos falharam e qual o percentual** em relação ao total.

---

## 2. Alteração proposital

**Arquivo:** `src/modules/messages/attachment-rules.ts`
**Funcionalidade:** regras de anexo do chat (tamanho máximo e tipos permitidos).

| Constante/regra | Original | Alterado |
|---|---|---|
| `MAX_ATTACHMENT_BYTES` | `10 * 1024 * 1024` (10 MB) | `1024` (1 KB) |

Essa é uma quebra realista: reduz o limite de anexo de 10 MB para 1 KB, e o app passa a recusar anexos legítimos.

---

## 3. Casos que falharam

| # | Arquivo | Caso | O que detectou |
|---|---|---|---|
| 1 | `test/unit/attachment-rules.test.ts` | “[Regressão] attachment-rules mantém os limites usados pelo app” | Limite mudou: esperado 10 MB (10485760 bytes), obtido 1024 bytes |
| 2 | `test/unit/attachment-rules.coverage.test.ts` | “attachment-rules mantém os limites combinados com o app” | Mesmo desvio do limite de 10 MB |
| 3 | `test/integration/message.service.test.ts` | “createUpload registra o anexo pendente e devolve o link de upload” | Upload recusado com `file_too_large` (limite de 1 KB) |

**Cobertura da falha:** a quebra foi detectada em **unitário e integração**, em **duas camadas** e **três arquivos** — exatamente o comportamento esperado de uma suíte em pirâmide.

## 4. Reversão e confirmação

A suíte volta a **100% (244/244)**, confirmando que as 3 falhas eram causadas exclusivamente pela alteração.

---

## 5. Análise

1. **Detecção rápida:** a própria suíte do serviço (Vitest) apontou a quebra, sem necessidade de subir o stack completo.
2. **Diagnóstico preciso:** as mensagens de falha indicam o limite e o tipo, não um erro genérico.
3. **Cobertura em camadas:** a regra é testada isolada (unitário) e no serviço de upload (integração).
4. **Ponto de melhoria:** o caso “recusa arquivo acima de 10 MB” continuou passando com o limite de 1 KB, porque 15 MB também são recusados; um teste no valor-limite (10 MB + 1 byte) tornaria a detecção mais específica.

### 5.1 O que a regressão não pegou (e por quê)

| Aspecto | Foi detectado? | Motivo |
|---|---|---|
| Tipo SVG permitido | — | Não alterado nesta quebra |
| Limite de 10 MB alterado | ✅ | Teste de tamanho |
| Contrato HTTP 415 | — | Regra de tipo não alterada nesta quebra |
| Persistência no Mongo | ❌ | O teste de integração usa serviço com mock de storage; o efeito no banco não é verificado neste cenário |
| Notificação/push | ❌ | Fora do escopo da regra de anexo |
| Regressão visual no front | ❌ | Coberta por E2E, não por esta suíte |

**Leitura:** a suíte é forte na regra e no contrato, mas não substitui o E2E nem testes de persistência para esse fluxo. É exatamente o tipo de lacuna que a pirâmide distribui entre camadas.

---

## 6. Conclusão

| Pergunta da disciplina | Resposta |
|---|---|
| Quantos casos falharam? | **3** |
| Qual a porcentagem? | **1,23%** (3/244) |
| A suíte detectou a quebra? | **Sim**, em unitário e integração |
| O sistema voltou ao normal? | **Sim**, 244/244 após reverter |

O experimento comprova que a suíte de regressão do chat é **sensível a mudanças de regra de negócio** e serve como gate confiável no pipeline.
