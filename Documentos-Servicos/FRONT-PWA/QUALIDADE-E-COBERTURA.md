# Qualidade e Cobertura — FRONT-PWA

**Data da execução:** 30/11/2026
**Ambiente:** Node 22.23.4, Next.js 16.3.8, Vitest 4.1.12
**Evidências:** [`../_evidencias/front-coverage.log`](../_evidencias/front-coverage.log),
[`front-lint.log`](../_evidencias/front-lint.log),
[`front-build.log`](../_evidencias/front-build.log)

---

## 1. Testes automatizados

Comando:

```bash
npm run coverage
```

| Métrica | Resultado |
|---|---:|
| Arquivos de teste | **17** |
| Testes executados | **238** |
| Aprovados | **238** |
| Falhas | **0** |
| Tempo | ~20 s |

Cobertura V8:

| Métrica | Resultado |
|---|---:|
| Linhas | **98,50%** (985/1000) |
| Statements | **96,93%** (1201/1239) |
| Funções | **94,68%** (356/376) |
| Branches | **92,01%** (876/952) |

**Escopo medido:** `src/utils`, `src/hooks`, `src/services`, `src/server` e
`src/components`. **Não entram** `src/app` (rotas Next) e `src/features`
(telas), que são exercitados pelo E2E e pelos testes de carga, conforme decisão
registrada no `vitest.config.ts`.

---

## 2. Mutação

| Escopo | Escore |
|---|---:|
| `phone.ts`, `formatDate.ts`, `driverValidation.ts`, `attachments.ts`, `board.ts` | **79,44%** |
| Mortos / sobreviventes | 282 / 72 (+1 sem cobertura) |

O escore fica **0,56 p.p. abaixo da meta de 80%**. As lacunas estão em
fronteiras de validação (tamanho de anexo, placa, CPF, telefone e endereço
nulo). O detalhamento está em `planos de texte/07-relatorio-mutacao.md`.

---

## 3. Lint e build

| Etapa | Comando | Resultado |
|---|---|---|
| Lint | `npm run lint` | **0 erros**, 25 avisos (`no-unused-vars` em testes) |
| Build de produção | `npm run build` | **Sucesso** (45 rotas geradas) |
| Typecheck | embutido no `next build` | **Sucesso** |

---

## 4. Conclusão

- **Ponto forte:** 238/238 testes e 98,5% de cobertura de linhas na camada de
  lógica/serviços.
- **Ponto de atenção:** mutação do front abaixo da meta e cobertura que não
  inclui páginas/telas.
- **Ação:** adicionar casos de valor-limite para `attachments` e
  `driverValidation` e ampliar a cobertura de `src/features` via E2E.
