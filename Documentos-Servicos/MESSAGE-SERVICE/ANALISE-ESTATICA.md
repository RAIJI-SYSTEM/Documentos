# Análise Estática — MESSAGE-SERVICE

**Data:** 30/11/2026
**Ferramenta:** TypeScript 5.9.3 (`tsc --noEmit`)
**Comando:**

```bash
bunx tsc --noEmit
```

**Evidência:** [`../_evidencias/chat-tsc.log`](../_evidencias/chat-tsc.log)

---

## 1. Resultado

| Verificação | Resultado |
|---|---|
| Erros de tipo | **0** |
| Arquivos analisados | `src/**/*.ts` |
| Build/runtime | Bun executa TypeScript direto, sem etapa de build |

O projeto **não possui ESLint configurado**; a análise estática disponível é o
`tsc --noEmit`, executado no CI e nesta rodada.

## 2. Cobertura e mutação

| Métrica | Resultado |
|---|---:|
| Cobertura de linhas | 89,88% |
| Cobertura de branches | 88,16% |
| Mutação | 86,84% |
| `attachment-rules.ts` (mutação) | 100% |

## 3. Interpretação

- O typecheck está limpo, o que reduz risco de contrato de tipos entre rotas,
  modelos e eventos.
- A ausência de lint deixa passar padrões de estilo e alguns usos perigosos
  que o `tsc` não cobre.
- O arquivo vazio `src/models/user.model.ts` é código morto e já está
  registrado como INC-06; o modelo efetivo é `src/modules/users/user.model.ts`.

## 4. Recomendação

1. Adicionar ESLint + `@typescript-eslint` ao CI.
2. Remover o arquivo morto `src/models/user.model.ts`.
3. Manter `tsc --noEmit` como gate obrigatório.
