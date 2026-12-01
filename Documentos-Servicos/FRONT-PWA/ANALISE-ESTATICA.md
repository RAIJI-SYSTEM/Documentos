# Análise Estática — FRONT-PWA

**Data:** 30/11/2026
**Ferramenta:** ESLint 9 + `eslint-config-next` 16.3.8
**Comando:**

```bash
npm run lint
```

**Evidência:** [`../_evidencias/front-lint.log`](../_evidencias/front-lint.log)

---

## 1. Resultado

| Métrica | Resultado |
|---|---:|
| Erros | **0** |
| Avisos | **25** |
| Arquivos com avisos | testes de UI e serviços |

### Principais avisos

| Regra | Ocorrências | Exemplo |
|---|---:|---|
| `@typescript-eslint/no-unused-vars` | 25 | parâmetros `_url`, `_init` em mocks de `mapbox` e `messages` |

Os avisos estão concentrados em **arquivos de teste** (`test/ui/services-mapbox.test.ts`,
`test/ui/services-messages.test.ts`), não em código de produção.

## 2. Typecheck e build

O `next build` faz a checagem de tipos e compilou **45 rotas** com sucesso:

```bash
npm run build
```

Resultado: **sucesso** (ver `_evidencias/front-build.log`).

## 3. Interpretação

- Não há erro de lint que impeça o build.
- Os 25 avisos são de legibilidade em mocks; podem ser eliminados prefixando
  os parâmetros com `_` ou removendo-os.
- O front **não tem** análise de complexidade/segurança além do ESLint; para a
  entrega, o ESLint + `tsc` do build atendem à análise estática do serviço.

## 4. Recomendação

1. Zerar os 25 avisos para deixar o lint limpo.
2. Adicionar `npm run typecheck` (`tsc --noEmit`) explícito no CI.
3. Opcional: adicionar `eslint-plugin-security` ou Sonar para análise extra.
