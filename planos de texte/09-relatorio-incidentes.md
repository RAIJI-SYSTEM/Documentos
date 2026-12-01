# Relatório de Incidentes — Raiji

**Documento:** 09 · **Data:** 29/11/2026 · **Período:** 01/09/2026 a 29/11/2026

---

## 1. Resumo

| Severidade | Abertos/Aceitos | Mitigados | Fechados | Total |
|---|---:|---:|---:|---:|
| Crítica | 0 | 0 | 0 | 0 |
| Alta | 1 | 0 | 0 | 1 |
| Média | 3 | 1 | 0 | 4 |
| Baixa | 3 | 1 | 0 | 4 |
| **Total** | **7** | **2** | **0** | **9** |

Nenhum incidente crítico. O único risco alto é **arquitetural** (falta de outbox), aceito e documentado.

---

## 2. Matriz de severidade

| Severidade | Critério | Prazo de correção |
|---|---|---|
| **Crítica** | Perda de dados/dinheiro, indisponibilidade total, falha de segurança explorável | Imediato (hotfix) |
| **Alta** | Risco arquitetural com perda silenciosa, fluxo crítico sem gate | Antes do próximo deploy |
| **Média** | Suíte/gate comprometido, risco operacional mitigável | Próxima sprint |
| **Baixa** | Documentação, código morto, ferramenta de apoio | Backlog |

**Distribuição:** 0 crítica · 1 alta · 4 médias · 4 baixas.

---

## 3. Incidentes

### INC-01 — Teste de entrega falha por mock incompleto

| Campo | Valor |
|---|---|
| **Severidade** | Baixa |
| **Componente** | `raiji-deliveries` / `DeliveryServiceTest` |
| **Detectado em** | 29/11/2026, execução `mvn test` |
| **Status** | Aberto |

**Descrição:** o teste `exigeCaronaQueLevaEncomendaEAceitaPedidos` falha com `NullPointerException` em `DeliveryService.java:102`, porque o mock de `deliveries.save(...)` não está configurado para devolver a entidade salva (`save` retorna `null`).

**Evidência:** `Tests run: 142, Failures: 1` em [`evidencias/java-it/unitarias-deliveries.log`](../evidencias/java-it/unitarias-deliveries.log).

**Impacto:** nenhum no código de produção; 1 de 142 testes do módulo fica vermelho e impede o gate.

**Causa raiz:** teste escrito antes do retorno mockado; dependência de `save` sem `when(...).thenAnswer(...)`.

**Ação corretiva:** configurar `when(deliveries.save(any())).thenAnswer(inv -> inv.getArgument(0))` e reexecutar o módulo.

**Prazo:** antes do merge final.

---

### INC-02 — 12 ITs falham por stub de CNH desatualizado

| Campo | Valor |
|---|---|
| **Severidade** | Média |
| **Componente** | `raiji-app` / `DriverVerificationApiIT`, `ReservaE2EIT`, `ApiCatalogIT` |
| **Detectado em** | 29/11/2026, suíte completa de ITs |
| **Status** | Aberto |

**Descrição:** o fake de OCR (`FakeInfosimples.ocr`) devolve nome, CPF, registro e categoria, mas **não devolve a validade** da CNH. Como `CnhDecision.fromPhoto` exige `validade` para aprovar, toda verificação feita “só pela foto” retorna `REJECTED` com a mensagem “Não conseguimos ler a validade da CNH na foto”.

**Efeito em cascata:**

| Classe | Falhas | Efeito |
|---|---:|---|
| `DriverVerificationApiIT` | 6 | Espera `APPROVED`/`ERROR`/`SUSPENSA`; recebe `REJECTED` |
| `ReservaE2EIT` | 5 | O motorista nunca fica `APPROVED`, então a reserva não avança |
| `ApiCatalogIT` | 1 | `POST /api/users/me/driver` responde 409 em vez de 2xx |
| **Total** | **12** | — |

**Evidência:** [`evidencias/java-it/it-full.log`](../evidencias/java-it/it-full.log) (155 executados, 14 falhas).

**Impacto:** o onboarding de motorista e o fluxo de reserva não podem ser usados como gate de CI.

**Causa raiz:** o stub foi escrito antes da regra que passou a exigir validade lida na foto; o contrato fake × serviço divergiu.

**Ação corretiva:** adicionar `"validade": {"valor": "31/12/2027"}` ao bloco `campos` da resposta de OCR do fake e reexecutar `DriverVerificationApiIT`, `ReservaE2EIT` e `ApiCatalogIT`.

**Prazo:** antes do merge final.

---

### INC-03 — Conflito de peer dependency no front

| Campo | Valor |
|---|---|
| **Severidade** | Média |
| **Componente** | `FRONT-PWA` (npm) |
| **Detectado em** | 29/11/2026, instalação de dependências |
| **Status** | Mitigado |

**Descrição:** `npm install` falha com `ERESOLVE`: `@testing-library/jest-dom@8` exige `vitest >= 5` (peer opcional), mas o projeto usa `vitest 4.1.12`.

**Impacto:** qualquer pessoa ou pipeline que rode `npm ci` sem flag falha antes de testar.

**Mitigação:** CI e documentação usam `npm ci --legacy-peer-deps`. O lock foi atualizado com essa flag.

**Ação definitiva:** alinhar Vitest 5 + jest-dom 8 (ou fixar jest-dom 7) e remover a flag.

---

### INC-04 — Stryker incompatível com TypeScript 7 no chat

| Campo | Valor |
|---|---|
| **Severidade** | Baixa |
| **Componente** | `MESSAGE-SERVICE` (ferramenta de mutação) |
| **Detectado em** | 29/11/2026 |
| **Status** | Mitigado |

**Descrição:** `npx stryker run` falha com `ts.parseConfigFileTextToJson is not a function` porque o projeto declara TypeScript 7 e o Stryker 10 espera a API do TypeScript 5.

**Impacto:** apenas a ferramenta de mutação; runtime e testes não são afetados.

**Mitigação:** `typescript@5.9.3` fixado em `devDependencies` para a execução do Stryker (documentado no relatório 07).

**Ação definitiva:** acompanhar suporte do Stryker ao TS 7 e remover o pin.

---

### INC-05 — IDs de casos de teste duplicados

| Campo | Valor |
|---|---|
| **Severidade** | Baixa |
| **Componente** | Documentação / rastreabilidade |
| **Detectado em** | 29/11/2026, extração dos `@DisplayName` |
| **Status** | Aberto |

**Descrição:** `CT-019`, `CT-020`, `CT-021` e `CT-022` aparecem em arquivos diferentes (`PerfilUsuarioApiIT`, `AutorizacaoAdminApiIT`, `TratamentoErrosApiIT`) com significados distintos.

**Impacto:** relatórios e métricas por ID podem somar casos errados.

**Ação corretiva:** renumerar por domínio (`CT-AUTH-*`, `CT-PROFILE-*`, `CT-RIDE-*`) ou usar sufixo (`CT-019b`).

---

### INC-06 — Modelo de usuário duplicado e sem cobertura

| Campo | Valor |
|---|---|
| **Severidade** | Baixa |
| **Componente** | `MESSAGE-SERVICE` |
| **Detectado em** | 29/11/2026, análise de cobertura |
| **Status** | Aberto |

**Descrição:** existem `src/models/user.model.ts` (0% de cobertura, não importado) e `src/modules/users/user.model.ts` (usado). O primeiro é código morto.

**Impacto:** confusão de manutenção e queda artificial da cobertura.

**Ação corretiva:** remover o arquivo não utilizado.

---

### INC-07 — Front sem compose de produção versionado

| Campo | Valor |
|---|---|
| **Severidade** | Média |
| **Componente** | Implantação |
| **Detectado em** | Análise de arquitetura (29/11/2026) |
| **Status** | Aberto |

**Descrição:** o `docker-compose.yml` do monólito sobe Postgres, Keycloak, RabbitMQ, RustFS, Kong e app, mas **não** o chat nem o front. O front roda em container separado (`raiji-front`) iniciado manualmente; o chat tem Mongo próprio.

**Impacto:** o deploy AWS reproduz apenas o monólito; front/chat exigem passos manuais — risco de divergência entre ambientes.

**Ação corretiva:** versionar um compose completo (ou compose por serviço) e incluí-lo no pipeline de deploy.

---

### INC-08 — Ausência de outbox (risco arquitetural)

| Campo | Valor |
|---|---|
| **Severidade** | Alta |
| **Componente** | Integração Keycloak/Monólito → RabbitMQ |
| **Detectado em** | Análise de arquitetura |
| **Status** | Aceito (risco conhecido) |

**Descrição:** o evento é publicado **depois** do commit. Se o broker estiver indisponível nesse intervalo, o evento é perdido (o usuário existe no Keycloak/Postgres, mas não no chat).

**Impacto:** inconsistência eventual entre serviços; grupos de carona ou usuários podem não ser criados.

**Mitigação atual:** DLQ, retry e reconexão cobrem falhas do consumidor, não a perda na publicação.

**Ação recomendada:** transactional outbox (tabela de eventos + relay) ou publicação idempotente com reconciliação periódica.

---

### INC-09 — 2 ITs de estorno falham por fake de Stripe sem registro

| Campo | Valor |
|---|---|
| **Severidade** | Média |
| **Componente** | `raiji-app` / `StripeRefundApiIT` |
| **Detectado em** | 29/11/2026, suíte completa de ITs |
| **Status** | Aberto |

**Descrição:** `caronaPagaCanceladaGeraRefund` e `falhaNoStripeNaoImpedeCancelamento` esperam que o fake de Stripe registre a chamada de estorno (`pi_IT_pago_1:5000`, `pi_IT_falha:2500`), mas a lista retorna vazia.

**Impacto:** o caminho de estorno automático não é validado ponta a ponta no IT; o comportamento é coberto por testes unitários de `RideRefundServiceTest`.

**Causa provável:** o fake/wiring de pagamento não está sendo injetado no cenário de cancelamento criado pelo teste (ou a chamada ocorre em outro bean).

**Ação corretiva:** revisar o `FakeStripe` e o ponto de injeção no `RidePaymentService`; garantir que a chamada de refund seja registrada antes da asserção.

---

## 4. Observações (não incidentes)

| # | Observação | Ação |
|---|---|---|
| OBS-01 | Estatísticas do RabbitMQ têm atraso de ~5 s; contagens imediatas podem enganar | Usar `rabbitmqctl list_queues` para evidência |
| OBS-02 | Cobertura do front exclui `src/app`/`src/features` por decisão | Coberto por E2E e carga |
| OBS-03 | `rabbitmq.ts` tem 22% de cobertura unitária | Coberto por testes reais de mensageria |
| OBS-04 | E2E rodou em ambiente local, não na URL AWS | Executar via `E2E_BASE_URL` no workflow manual |

---

## 5. Ações por prioridade

| Prioridade | Ação | Incidente |
|---|---|---|
| 1 | Corrigir mock do `DeliveryServiceTest` | INC-01 |
| 2 | Adicionar `validade` ao fake de OCR (destrava 12 ITs) | INC-02 |
| 3 | Revisar o fake de Stripe e o wiring de estorno | INC-09 |
| 4 | Alinhar Vitest/jest-dom e remover `--legacy-peer-deps` | INC-03 |
| 5 | Compose completo de front/chat no deploy | INC-07 |
| 6 | Renumerar casos e remover modelo morto | INC-05, INC-06 |
| 7 | Avaliar outbox | INC-08 |

---

## 6. Lições dos incidentes

1. **Stub também é contrato.** 12 das 15 falhas vieram de um fake desatualizado, não de código de produção.
2. **Falha em cascata esconde a causa.** O `ReservaE2EIT` parecia problema de reserva; a causa estava na CNH.
3. **Ferramenta nova traz dependência nova.** Stryker × TypeScript 7 exigiu pin de versão.
4. **O ambiente precisa ser tão versionado quanto o código.** Compose incompleto e peer dependency quebram onboarding.
5. **Risco arquitetural não se resolve com teste.** Outbox é decisão de design, não caso de teste.
