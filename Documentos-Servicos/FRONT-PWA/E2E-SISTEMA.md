# Teste de Sistema / E2E — FRONT-PWA

**Data da execução:** 30/11/2026
**Ferramenta:** Playwright 1.65.1 (Chromium)
**Suíte:** `FRONT-PWA/e2e`
**Evidências:** [`../_evidencias/e2e.log`](../_evidencias/e2e.log),
[`e2e-results.json`](../_evidencias/e2e-results.json),
[`e2e-results.xml`](../_evidencias/e2e-results.xml)

---

## 1. Comando

```bash
cd FRONT-PWA/e2e
E2E_BASE_URL=http://localhost:3000 npx playwright test
```

## 2. Ambiente

| Item | Valor |
|---|---|
| URL base | `http://localhost:3000` |
| API | Kong `http://localhost:8000` |
| Identidade | Keycloak 26.0.5 (realm `raiji`, usuário `teste`) |
| Bancos | PostgreSQL/PostGIS + MongoDB |
| Mensageria | RabbitMQ 4 |
| Navegador | Chromium headless |
| Viewports | Desktop Chrome + Pixel 7 |

## 3. Resultado

| Métrica | Resultado |
|---|---:|
| Cenários | **13** |
| Execuções (desktop + mobile) | **26** |
| Aprovadas | **26** |
| Falhas | **0** |
| Flaky | **0** |
| Tempo | **36,1 s** |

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

## 4. O que isso comprova

- login OIDC Authorization Code + PKCE real contra o Keycloak;
- sessão no BFF e isolamento de rota;
- navegação autenticada sem erro de console;
- chat ponta a ponta (front → BFF → Kong → chat → MongoDB);
- validações de formulário dos fluxos de publicação.

## 5. Limitação de produção

A execução foi em **localhost**, não na URL de produção da AWS. O documento
`planos de texte/04-relatorio-e2e.md` já registra que a URL AWS não estava
acessível na janela de execução.

Para rodar contra produção/homologação:

```bash
E2E_BASE_URL=https://<host> E2E_USER=teste E2E_PASSWORD='<senha>' \
  npx playwright test --project=desktop-chromium
```

> **Pendência:** anexar o resultado de uma execução contra a URL de produção
> ou declarar formalmente que a demonstração será local.
