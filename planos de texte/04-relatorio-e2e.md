# Relatório de Testes de Sistema / E2E — Raiji

**Documento:** 04 · **Data:** 29/11/2026 · **Ferramenta:** Playwright 1.65.1
**Suíte:** `FRONT-PWA/e2e` · **Evidência:** [`evidencias/e2e/`](../evidencias/e2e/)

---

## 1. Objetivo

Demonstrar, no navegador, os fluxos críticos do Raiji **do ponto de vista do usuário**, contra o sistema completo (PWA + BFF + Kong + Keycloak + monólito + chat), em **desktop e mobile**.

---

## 2. Ambiente de execução

| Item | Configuração |
|---|---|
| URL base | `http://localhost:3000` (PWA) |
| Entrada da API | Kong `http://localhost:8000` |
| Identidade | Keycloak 26.0.5 (realm `raiji`, usuário `teste`) |
| Banco | PostgreSQL/PostGIS + MongoDB |
| Mensageria | RabbitMQ 4 (exchanges `raiji.*`) |
| Navegadores | Chromium headless (desktop Chrome + Pixel 7) |
| Data | 29/11/2026 |
| Duração | 32,3 s para 26 execuções |

> A suíte é parametrizada por `E2E_BASE_URL`. Para apontar para homolog/produção basta:
> `E2E_BASE_URL=http://<host>:<porta> npx playwright test`.
> O workflow `.github/workflows/ci.yml` do front expõe o input `base_url` para execução manual.

---

## 3. Configuração (`playwright.config.ts`)

- `testDir: ./tests`, `workers: 1`, `fullyParallel: false` (evita corrida no seed).
- `timeout: 60 s`, `expect.timeout: 15 s`.
- **Retry apenas em CI** (`retries: process.env.CI ? 1 : 0`).
- Evidências em falha: trace, screenshot e vídeo.
- Relatórios: HTML, JUnit XML e JSON.
- Projetos: `desktop-chromium` e `mobile-chromium` (Pixel 7).

### 3.1 Dados e pré-condições

| Item | Valor |
|---|---|
| Usuário | `teste` / `teste123` (realm `raiji`) |
| Grupo de carona | “Grupo carga 46070D” (seed do ambiente) |
| Perfil | “Usuario Teste” / `teste@raiji.com` |
| Massa | notificações e conversas semeadas; nenhum dado real de produção |
| Configuração | `E2E_USER`, `E2E_PASSWORD` e `E2E_BASE_URL` por variável de ambiente |

### 3.2 Por que Playwright (e não Cypress/Selenium)

| Critério | Playwright | Cypress | Selenium |
|---|---|---|---|
| Dois projetos (desktop/mobile) com um comando | ✅ nativo | parcial | manual |
| Trace/vídeo/screenshot automáticos | ✅ | ✅ | parcial |
| Velocidade (26 execuções em 32 s) | ✅ | médio | lento |
| Integração JUnit/JSON/HTML | ✅ nativo | plugins | plugins |
| Suporte a múltiplos navegadores | ✅ | limitado | ✅ |

A escolha foi por **velocidade, evidências automáticas e suporte a viewports** sem servidor de grid.

---

## 4. Cenários e resultados

| # | Arquivo | Cenário | Desktop | Mobile |
|---|---|---|---|---|
| 1 | `01-auth` | Rota protegida redireciona para login | ✅ | ✅ |
| 2 | `01-auth` | Login válido retorna à homepage | ✅ | ✅ |
| 3 | `01-auth` | Credenciais inválidas não criam sessão | ✅ | ✅ |
| 4 | `01-auth` | Logout encerra a sessão | ✅ | ✅ |
| 5 | `02-navegacao` | 9 rotas principais sem erro de console | ✅ | ✅ |
| 6 | `02-navegacao` | Busca exibe as três abas | ✅ | ✅ |
| 7 | `03-perfil` | Perfil exibe nome, e-mail e telefone | ✅ | ✅ |
| 8 | `03-perfil` | Notificações (vazio/lista) | ✅ | ✅ |
| 9 | `04-chat` | Envia mensagem em grupo e vê no log | ✅ | ✅ |
| 10 | `04-chat` | Composer vazio não permite enviar | ✅ | ✅ |
| 11 | `05-validacao` | Nova viagem exige rota confirmada | ✅ | ✅ |
| 12 | `05-validacao` | Nova encomenda exige rota confirmada | ✅ | ✅ |
| 13 | `05-validacao` | Telefone inválido é rejeitado | ✅ | ✅ |

**Resultado:** `26 passed (32,3 s)` — 13 cenários × 2 dispositivos, **0 falhas, 0 flaky**.

```json
{
  "expected": 26,
  "unexpected": 0,
  "flaky": 0,
  "skipped": 0,
  "duration": 32295.59
}
```

---

## 5. O que cada fluxo prova

1. **Autenticação real** — o teste navega até o Keycloak, preenche usuário/senha, conclui o Authorization Code + PKCE e valida a sessão no BFF. Não há *mock* de login.
2. **Isolamento de rota** — `/perfil` sem sessão vai para `/login`; após o login, o usuário retorna ao destino.
3. **Regressão de UI** — o smoke percorre 9 rotas e falha se qualquer uma retornar erro HTTP ou emitir erro de console.
4. **Chat ponta a ponta** — a mensagem digitada é enviada ao chat (MongoDB) e reaparece no log da conversa; o teste usa um grupo semeado no ambiente.
5. **Regras de publicação** — os botões de avanço só habilitam após a rota ser confirmada (origem/destino), impedindo chamadas inválidas à API.
6. **Validação de dados** — telefone incompleto é rejeitado com mensagem de negócio.

---

## 6. Evidências

| Arquivo | Conteúdo |
|---|---|
| [`evidencias/e2e/index.html`](../evidencias/e2e/index.html) | Relatório HTML navegável (passos, tempo, anexos) |
| [`evidencias/e2e/results.json`](../evidencias/e2e/results.json) | Resultado estruturado do Playwright |
| [`evidencias/e2e/results.xml`](../evidencias/e2e/results.xml) | JUnit XML (integração com CI) |
| `FRONT-PWA/e2e/test-results/` | Traces/vídeos das execuções com falha (vazio na última rodada) |

Para abrir o relatório:

```bash
cd FRONT-PWA/e2e
npx playwright show-report report
```

---

## 7. O que o E2E não cobre

| Fluxo | Por que ficou fora | Onde é coberto |
|---|---|---|
| Publicação de carona com mapa | Depende de token Mapbox e geocoding | ITs de `RideApiIT` + teste manual |
| Reserva + pagamento Stripe | Exige Stripe test mode e webhook | `ReservaE2EIT`, `StripeRefundApiIT` |
| Criação de encomenda completa | Exige rota + pacote + pagamento | `EncomendaFluxoApiIT`, `DeliveryServiceTest` |
| Onboarding de motorista/CNH | Requer upload e OCR | `DriverVerificationApiIT` (com stub) |
| Push/FCM | Requer dispositivo Android | Teste manual + `FcmSenderTest` |
| Administração de repasses | Requer role admin e massa | `AutorizacaoAdminApiIT` |

> A ausência é **proposital**: o E2E cobre o que o usuário percebe; o domínio é coberto por testes mais baratos e determinísticos.

---

## 8. Limitações e próximos passos

| Limitação | Impacto | Próximo passo |
|---|---|---|
| URLs de produção/staging da AWS não estavam acessíveis nesta execução | Evidência gerada em ambiente local completo | Rodar `E2E_BASE_URL=<produção>` no workflow manual |
| Sem fluxo de pagamento real (Stripe) no E2E | Coberto por testes de integração com fake | Adicionar Stripe test mode + webhook |
| Sem criação de conta nova no E2E | Usuário `teste` semeado | Criar massa efêmera por execução |
| Mobile simulado (viewport/devices) | Não é dispositivo físico | Rodar em emulador Android via Capacitor (fora do escopo) |
| Chat depende de grupo semeado | Se o seed mudar, o teste quebra | Criar grupo via API antes do cenário |

---

## 9. Execução em produção/homologação

```bash
cd FRONT-PWA/e2e
npm ci
npx playwright install chromium

# ambiente local
E2E_BASE_URL=http://localhost:3000 npx playwright test

# homologação/produção (exemplo)
E2E_BASE_URL=https://raiji.exemplo.com \
E2E_USER=teste E2E_PASSWORD='<senha>' \
npx playwright test --project=desktop-chromium
```

No GitHub Actions, o job `e2e` do workflow do front recebe `base_url` por `workflow_dispatch` e usa os secrets `E2E_USER`/`E2E_PASSWORD`.

> **Cuidado em produção:** a suíte de chat envia uma mensagem real. Use um usuário/grupo de demonstração e um ambiente de homologação, ou marque o teste com `test.skip` quando `E2E_BASE_URL` for produção.

**Reexecução de 30/11/2026:** 26/26 execuções verdes em 36,1 s, com o mesmo
stack local (front, Kong, Keycloak, PostgreSQL, MongoDB e RabbitMQ).

---

## 10. Conclusão

A suíte cobre os fluxos que o usuário percebe e que já quebraram antes (login, navegação, chat e validação de formulários). Com **26/26 execuções verdes** em dois viewports e **nenhum erro de console no smoke de navegação**, o E2E cumpre o papel de **topo enxuto da pirâmide**: barato de rodar (~30 s), estável e integrado ao pipeline.
