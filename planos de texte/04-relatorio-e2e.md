# Relatório de Testes de Sistema / E2E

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

---

## 3. O que cada fluxo prova

1. **Autenticação real** — o teste navega até o Keycloak, preenche usuário/senha, conclui o Authorization Code + PKCE e valida a sessão no BFF. Não há *mock* de login.
2. **Isolamento de rota** — `/perfil` sem sessão vai para `/login`; após o login, o usuário retorna ao destino.
3. **Regressão de UI** — o smoke percorre 9 rotas e falha se qualquer uma retornar erro HTTP ou emitir erro de console.
4. **Chat ponta a ponta** — a mensagem digitada é enviada ao chat (MongoDB) e reaparece no log da conversa; o teste usa um grupo semeado no ambiente.
5. **Regras de publicação** — os botões de avanço só habilitam após a rota ser confirmada (origem/destino), impedindo chamadas inválidas à API.
6. **Validação de dados** — telefone incompleto é rejeitado com mensagem de negócio.

---

## 4. O que o E2E não cobre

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

## 5. Conclusão

A suíte cobre os fluxos que o usuário percebe e que já quebraram antes (login, navegação, chat e validação de formulários). Com **26/26 execuções verdes** em dois viewports e **nenhum erro de console no smoke de navegação**, o E2E cumpre o papel de **topo enxuto da pirâmide**: barato de rodar (~30 s), estável e integrado ao pipeline.
