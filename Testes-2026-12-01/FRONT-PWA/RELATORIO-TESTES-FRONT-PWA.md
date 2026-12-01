# Relatório de Testes — FRONT-PWA

**Data:** 01/12/2026
**Serviço:** `FRONT-PWA` (Next.js 16 + React 19 + MUI 9 + Capacitor 8)
**Logs:** [`logs/`](logs/)

---

## 1. Ambiente

- Node.js 22.23.4
- Vitest 4.1.12 + `@vitest/coverage-v8`
- Playwright 1.65.1 (Chromium, desktop + Pixel 7)
- StrykerJS 10.1.1
- Front em `http://localhost:3000`; API via Kong `http://localhost:8000`
- Stack Docker com Keycloak, PostgreSQL, RabbitMQ, monólito, chat e MongoDB no ar

---

## 2. Testes unitários e de UI (Vitest)

**Comando:**

```bash
npm run coverage
```

| Métrica | Resultado |
|---|---:|
| Arquivos de teste | **17** |
| Testes executados | **238** |
| Aprovados | **238** |
| Falhas | **0** |
| Duração | **4,52 s** |

### Cobertura

| Métrica | Resultado |
|---|---:|
| Linhas | **98,50%** (985/1000) |
| Statements | **96,93%** (1201/1239) |
| Funções | **94,68%** (356/376) |
| Branches | **92,01%** (876/952) |

**Escopo:** `src/utils`, `src/hooks`, `src/services`, `src/server` e `src/components`.
`src/app` e `src/features` ficam fora da cobertura unitária e são exercitados pelo E2E.

**Evidência:** [`logs/vitest-coverage.log`](logs/vitest-coverage.log),
[`logs/coverage-summary.json`](logs/coverage-summary.json)

---

## 3. Testes de sistema / E2E (Playwright)

**Comando:**

```bash
cd e2e
E2E_BASE_URL=http://localhost:3000 npx playwright test
```

| Métrica | Resultado |
|---|---:|
| Cenários | **13** |
| Execuções (desktop + mobile) | **26** |
| Aprovadas | **26** |
| Falhas | **0** |
| Flaky | **0** |
| Duração | **30,6 s** |

### Cenários

| # | Arquivo | Cenário |
|---:|---|---|
| 1 | `01-auth` | Rota protegida redireciona para login |
| 2 | `01-auth` | Login válido retorna à homepage |
| 3 | `01-auth` | Credenciais inválidas não criam sessão |
| 4 | `01-auth` | Logout encerra a sessão |
| 5 | `02-navegacao` | 9 rotas principais sem erro de console |
| 6 | `02-navegacao` | Busca exibe as três abas |
| 7 | `03-perfil` | Perfil exibe nome, e-mail e seções |
| 8 | `03-perfil` | Notificações abrem com estado vazio/lista |
| 9 | `04-chat` | Envia mensagem em grupo e vê no log |
| 10 | `04-chat` | Composer vazio não permite enviar |
| 11 | `05-validacao` | Nova viagem exige rota confirmada |
| 12 | `05-validacao` | Nova encomenda exige rota confirmada |
| 13 | `05-validacao` | Telefone inválido é rejeitado |

**Evidência:** [`logs/playwright-e2e.log`](logs/playwright-e2e.log),
[`logs/e2e-results.json`](logs/e2e-results.json),
[`logs/e2e-results.xml`](logs/e2e-results.xml)

> A execução foi contra `localhost:3000`, não contra a URL de produção da AWS.

---

## 4. Teste de mutação (StrykerJS)

**Comando:**

```bash
npx stryker run
```

| Métrica | Resultado |
|---|---:|
| Escore total | **79,44%** |
| Escore coberto | 79,66% |
| Mutantes mortos | 282 |
| Mutantes sobreviventes | 72 |
| Sem cobertura | 1 |
| Duração | 2 min 8 s |

### Por arquivo

| Arquivo | Escore | Mortos | Sobreviventes |
|---|---:|---:|---:|
| `services/board.ts` | 93,75% | 45 | 3 |
| `utils/formatDate.ts` | 96,15% | 50 | 2 |
| `utils/phone.ts` | 91,11% | 41 | 4 |
| `utils/driverValidation.ts` | 73,28% | 96 | 34 (+1 sem cobertura) |
| `utils/attachments.ts` | 63,29% | 50 | 29 |
| **Total** | **79,44%** | **282** | **72 (+1)** |

**Evidência:** [`logs/stryker-mutation.log`](logs/stryker-mutation.log),
[`logs/mutation.json`](logs/mutation.json)

---

## 5. Verificações complementares

| Verificação | Comando | Resultado |
|---|---|---|
| Lint | `npm run lint` | **0 erros**, 25 avisos (`no-unused-vars` em mocks de teste) |
| Build de produção | `npm run build` | **Sucesso** |
| Typecheck | embutido no `next build` | **Sucesso** |

**Evidências:** [`logs/eslint.log`](logs/eslint.log),
[`logs/build.log`](logs/build.log)

---

## 6. Conclusão

- **238/238** testes unitários/UI e **26/26** E2E.
- Cobertura de linhas **98,50%** na camada de lógica/serviços.
- Mutação **79,44%**, 0,56 p.p. abaixo da meta de 80%.
- Lint sem erros e build de produção OK.
- **Ressalvas:** cobertura não inclui `src/app`/`src/features`; E2E foi local, não em produção.
