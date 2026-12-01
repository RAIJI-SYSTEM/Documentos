# Casos de Teste — Raiji

**Documento:** 02 · **Versão:** 2.0 · **Data:** 29/11/2026

Os casos abaixo foram derivados das histórias de usuário e regras de negócio (RN/RF) implementadas. Os identificadores `CT-xxx` já existem no código (`@DisplayName` dos testes Java); os demais seguem a convenção `CT-<domínio>-<n>`.

**Legenda de status:** ✅ automatizado e executado (nesta entrega ou em entrega anterior) · ⚠️ automatizado com falha conhecida · 🔜 planejado (não automatizado nesta versão)

> **Escopo executado nesta entrega:** 238 testes de front, 134 do chat, 340 unitários Java, **155 ITs** (140 passam, 14 falham, 1 ignorado) e 26 E2E. Os casos marcados com ⚠️ correspondem às falhas de IT causadas por stubs de CNH/Stripe (INC-02 e INC-09).

### Requisitos citados nos casos

| ID | O que faz no sistema |
|---|---|
| RF34 | Sincroniza o papel escolhido (passageiro/motorista) como role no Keycloak para liberar as funcionalidades corretas. |
| RN01 | Define o papel e o tipo de conta que controlam permissões e experiência do usuário. |
| RN02 | Impede cadastro de carona com dados obrigatórios incompletos. |
| RN03 | Garante que as vagas não ultrapassem a capacidade do veículo. |
| RN08 | Permite alterar o preço somente enquanto a carona está planejada. |
| RN10 | Limita o agendamento de caronas a três meses de antecedência. |
| RN20 | Inicia o usuário como passageiro e exige a definição do perfil no primeiro acesso. |
| RN21 | Valida a assinatura do JWT com as chaves públicas do Keycloak. |
| RN22 | Restringe endpoints administrativos à role `admin`. |

---

## 1. Autenticação, identidade e perfil

| ID | Descrição | Pré-condição | Passos | Resultado esperado | Status |
|---|---|---|---|---|---|
| CT-001 | Health da API | Stack no ar | `GET /actuator/health` | 200 + `status=UP` | ✅ |
| CT-002 | Keycloak acessível | Keycloak no ar | `GET /realms/raiji` e JWKS | 200 com metadados e chaves | ✅ |
| CT-003 | Login válido | Usuário `teste` | `POST /token` com senha correta | 200 + `access_token` | ✅ |
| CT-004 | Senha incorreta | Usuário `teste` | `POST /token` com senha errada | 401 + `invalid_grant` | ✅ |
| CT-005 | API sem token | — | `GET /api/me` sem `Authorization` | 401 | ✅ |
| CT-006 | Token adulterado (RN21) | Token válido | Alterar assinatura e chamar `/api/me` | 401 (validação local via JWKS) | ✅ |
| CT-007 | Claims do token | Token válido | `GET /api/me` | `sub`, e-mail e `realmRoles` corretos | ✅ |
| CT-008 | Cadastro via Admin REST | Admin configurado | `POST /admin/realms/raiji/users` | 201 + `id` | ✅ |
| CT-009 | Primeiro login do cadastrado | Usuário criado | `POST /token` | 200 + token | ✅ |
| CT-010 | Primeiro acesso (RN20) | Usuário recém-criado | `GET /api/users/me` | 200, `profileConfigured=false`, passageiro | ✅ |
| CT-011 | Definir PASSENGER + PF (RN01/RF34) | Usuário autenticado | `POST /api/users/me/profile` | 200 + perfil configurado | ✅ |
| CT-012 | Papéis no novo token (RF34) | Perfil definido | Novo login + `GET /api/me` | Token contém `PASSENGER` e `PF` | ✅ |
| CT-013 | DRIVER sem CNH | Sem CNH aprovada | `POST /profile` com `DRIVER` | 409 | ✅ |
| CT-014 | 409 não altera estado (RF34) | Após CT-013 | `GET /api/me` | Continua apenas passageiro/PF | ✅ |
| CT-015 | Perfil idempotente | Perfil PASSENGER/PF | Repetir `POST /profile` | 200, sem duplicação | ✅ |
| CT-016 | Papel inválido | Token válido | Enviar `"PIRATE"` | 400 | ✅ |
| CT-017 | Papel nulo | Token válido | Enviar `role=null` | 400 (`@NotBlank`) | ✅ |
| CT-017b | Tipo de usuário inválido | Token válido | Enviar `userType="XX"` | 400 | ✅ |
| CT-018 | Corpo ausente | Token válido | `POST /profile` sem corpo | 400 | ✅ |
| CT-019 | Admin (RN22) | Usuário sem/com role | `GET /api/admin/ping` | 403 sem role; 200 com role | ✅ |
| CT-019b | Troca de tipo de conta | Passageiro PF | `PUT /account-type` | 200, troca só o tipo | ✅ |
| CT-020 | Admin sem token | — | `GET /api/admin/ping` | 401 | ✅ |
| CT-020b | Tipo de conta inválido | Passageiro | `PUT /account-type` inválido | 400 | ✅ |
| CT-021 | Remover modo motorista sem ser | Passageiro | `DELETE /driver` | 200, continua passageiro | ✅ |
| CT-021b | Rota inexistente | Token válido | `GET /api/nao-existe` | 404 | ✅ |
| CT-022 | Motorista sem CNH | Passageiro | `POST /driver` | 409 | ✅ |
| CT-022b | Método não suportado | Token válido | `DELETE /api/users/me` | 405 | ✅ |
| CT-023 | Jornada completa de cadastro | Keycloak + API | Cadastro → login → `/me` → perfil → novo login | Todos os passos com sucesso e roles sincronizadas | ✅ |

---

## 2. Caronas, reservas e pagamentos

| ID | Descrição | Pré-condição | Passos | Resultado esperado | Status |
|---|---|---|---|---|---|
| CT-030 | Publicar carona paga | Motorista com veículo | `POST /api/rides` | 201, `PLANNED`, `availableSeats=totalSeats` | ✅ |
| CT-031 | Publicar carona gratuita | Motorista | `POST /api/rides` com preço zero | 201, `pricePerPassenger=null` | ✅ |
| CT-032 | Data no passado | Motorista | `POST /api/rides` com data passada | 400 | ✅ |
| CT-033 | Data > 3 meses (RN10) | Motorista | Data além do limite | 400 | ✅ |
| CT-034 | Assentos acima do veículo (RN03) | Veículo de 4 lugares | `totalSeats=5` | 400 | ✅ |
| CT-035 | Veículo de outro motorista | Motorista B | Usar `vehicleId` de A | 403 | ✅ |
| CT-036 | CARGO sem detalhes | Motorista | `type=CARGO` sem `cargoDetails` | 400 | ✅ |
| CT-037 | Alterar preço em PLANNED (RN08) | Carona publicada | `PATCH /price` | 200 + preço atualizado | ✅ |
| CT-038 | Dados incompletos (RN02) | Motorista | Payload incompleto | 400 | ✅ |
| CT-039 | Busca sem token | — | `GET /api/rides` | 401 | ✅ |
| CT-040 | Busca padrão | Caronas publicadas | `GET /api/rides` | Paginação + só `PLANNED` com vagas | ✅ |
| CT-041 | Filtro gratuito | Massa mista | `freeOnly=true` | Só caronas gratuitas | ✅ |
| CT-042 | Filtro de preço | Massa mista | `maxPrice=50` | Preço ≤ 50 | ✅ |
| CT-043 | Filtro de vagas | Massa mista | `minSeats=2` | ≥ 2 vagas | ✅ |
| CT-044 | Filtros combinados | Massa mista | Aplicar todos | Critérios em AND | ✅ |
| CT-045 | Paginação | Massa > página | `page/size` | `content`, `page`, `size`, `totalElements`, `totalPages` | ✅ |
| CT-046 | Ordenação padrão | Massa variada | Busca sem ordenar | `departureDate ASC` | ✅ |
| CT-047 | Carona lotada/apagada | Massa com 0 vagas | Busca | Não aparece | ✅ |
| CT-RES-01 | Fluxo feliz de reserva | Passageiro + carona | Solicitar → motorista aceita | Reserva `CONFIRMED`, vaga decrementada | ⚠️ |
| CT-RES-02 | Aceite em carona lotada | Carona sem vagas | Motorista aceita | 409, sem reserva | ⚠️ |
| CT-RES-03 | Cancelamento após início | Carona `IN_PROGRESS` | Passageiro cancela | 409 | ⚠️ |
| CT-RES-04 | Estorno em carona gratuita | Carona gratuita | Cancelar reserva | Sem chamada ao Stripe | ⚠️ |
| CT-RES-05 | Reserva sem bagagem | Passageiro | Solicitar sem bagagem | Aceita normalmente | ⚠️ |
| CT-PAY-01 | Pagamento confirmado | Reserva + Stripe fake | Webhook `payment_intent.succeeded` | Reserva paga, auditoria registrada | ✅ |
| CT-PAY-02 | Estorno | Reserva paga | Cancelar + estornar | Estorno auditado e status atualizado | ⚠️ |
| CT-PAY-03 | Preço calculado no servidor | Payload com preço do cliente | Publicar/reservar | Servidor ignora valor do cliente | ✅ |

> ⚠️ Os casos `CT-RES-01..05` e `CT-PAY-02` falham no ambiente atual: os de reserva porque o fake de OCR não devolve a `validade` da CNH (INC-02); o de estorno porque o fake de Stripe não registra a chamada (INC-09).

---

## 3. Entregas, mural e frete

| ID | Descrição | Pré-condição | Passos | Resultado esperado | Status |
|---|---|---|---|---|---|
| CT-DEL-01 | Pedido de encomenda | Carona que leva encomenda | `POST` pedido | Encomenda criada com códigos e motorista notificado | ✅ |
| CT-DEL-02 | Aceite confere capacidade | Carona com carga | Motorista aceita | Capacidade validada + remetente notificado | ✅ |
| CT-DEL-03 | Coleta com código certo | Encomenda aceita | Informar código de coleta | Status avança para `PICKED_UP` | ✅ |
| CT-DEL-04 | Coleta com código errado | Encomenda aceita | Informar código inválido | Erro e contador de tentativas incrementado | ✅ |
| CT-DEL-05 | Entrega com palavra-chave | Encomenda coletada | Informar palavra-chave correta | Status `DELIVERED` | ✅ |
| CT-DEL-06 | Limite de tentativas | Código errado repetido | Exceder tentativas | Bloqueio após o limite | ✅ |
| CT-DEL-07 | Cancelamento pelo remetente | Encomenda ativa | `POST /cancel` | Cancelada + motorista avisado | ✅ |
| CT-DEL-08 | Cancelamento pelo motorista | Encomenda ativa | `POST /cancel` | Cancelada + remetente avisado | ✅ |
| CT-DEL-09 | Encomenda inexistente | — | Coletar/entregar id inválido | 404 | ✅ |
| CT-DEL-10 | Outro motorista não acessa | Encomenda de A | Motorista B tenta operar | 403/404 | ✅ |
| CT-DEL-11 | Frete proporcional | Trecho com rota | Calcular frete | Preço proporcional à distância | ✅ |
| CT-DEL-12 | Trecho sem rota | Sem rota calculada | Calcular frete | Falha explícita | ✅ |
| CT-DEL-13 | Mural por região | Posição válida | `GET /api/board/region` | Só pedidos da região e visíveis | ✅ |
| CT-DEL-14 | Oferta de frete | Pedido aberto | Motorista oferta | Oferta criada; duplicidade bloqueada | ✅ |
| CT-DEL-15 | Aceite de oferta | Oferta pendente | Dono aceita | Reserva/encomenda confirmada | ✅ |
| CT-DEL-16 | Empresa sem membro ativo | Empresa inativa | Publicar como empresa | Bloqueado | ✅ |

---

## 4. Chat, mensagens e anexos

| ID | Descrição | Pré-condição | Passos | Resultado esperado | Status |
|---|---|---|---|---|---|
| CT-CHAT-01 | Criar/abrir conversa direta | Dois usuários | `POST /conversations/direct` | Uma única conversa entre os dois | ✅ |
| CT-CHAT-02 | Conversa consigo mesmo | Usuário A | `POST /conversations/direct` com A | 400 | ✅ |
| CT-CHAT-03 | Listar conversas | Usuário com conversas | `GET /conversations` | Só as suas | ✅ |
| CT-CHAT-04 | Acessar conversa de terceiro | Usuário B | `GET /conversations/:id` de A | 404 (não revela existência) | ✅ |
| CT-CHAT-05 | Marcar como lida | Membro | `POST /read` | Contador zerado | ✅ |
| CT-CHAT-06 | Gestão de membros | Admin do grupo | `POST/DELETE members` | Permissões respeitadas | ✅ |
| CT-CHAT-07 | Grupo de carona imutável | Grupo criado por evento | Alterar membros | Bloqueado | ✅ |
| CT-CHAT-08 | Enviar mensagem | Membro | `POST /messages` | Mensagem persistida + evento `message.created` | ✅ |
| CT-CHAT-09 | Mensagem vazia | Membro | `POST /messages` sem texto/anexo | 400 | ✅ |
| CT-CHAT-10 | Upload de anexo | Membro | `POST /attachments` | URL pré-assinada com validade | ✅ |
| CT-CHAT-11 | Tipo de anexo proibido | Membro | Enviar `image/svg+xml`/HTML | 415 | ✅ |
| CT-CHAT-12 | Anexo acima de 10 MB | Membro | Enviar arquivo maior | 413/400 | ✅ |
| CT-CHAT-13 | Expiração de conversa | Conversa vencida | Job de expiração | Conversa removida e contagem retornada | ✅ |
| CT-CHAT-14 | Evento `user.created` | Exchange `raiji.users` | Publicar evento | Usuário criado (idempotente) | ✅ |
| CT-CHAT-15 | Evento `user.deleted` | Usuário existente | Publicar evento | Cascata remove grupos/conversas | ✅ |
| CT-CHAT-16 | Payload inválido | Exchange `raiji.users` | Publicar sem `userId` | Mensagem vai para a DLQ | ✅ |
| CT-CHAT-17 | Evento de carona fora de ordem | Grupo existente | Publicar `ride.*` repetido | Idempotência preservada | ✅ |
| CT-CHAT-18 | Serviço sem RabbitMQ | Broker fora | Subir o chat | `/health` 200 e rotas protegidas funcionam | ✅ |

---

## 5. Sistema / E2E (Playwright)

Executados em **desktop (Chrome)** e **mobile (Pixel 7)** — 13 cenários × 2 = 26 execuções.

| ID | Cenário | Pré-condição | Passos | Resultado esperado | Status |
|---|---|---|---|---|---|
| CT-E2E-01 | Rota protegida | Sem sessão | Abrir `/perfil` | Redireciona para `/login` | ✅ |
| CT-E2E-02 | Login válido | Usuário `teste` | Login no Keycloak | Retorna autenticado à homepage | ✅ |
| CT-E2E-03 | Credenciais inválidas | Usuário `teste` | Senha errada | Erro exibido, sem sessão | ✅ |
| CT-E2E-04 | Logout | Sessão ativa | `/mais` → “Sair da conta” | Sessão encerrada, volta ao login | ✅ |
| CT-E2E-05 | Smoke de rotas | Sessão ativa | 9 rotas principais | 200, marcador visível, zero erro de console | ✅ |
| CT-E2E-06 | Busca | Sessão ativa | `/buscar` | Abas região/código/cidades | ✅ |
| CT-E2E-07 | Perfil | Sessão ativa | `/perfil` | Nome, e-mail e telefone | ✅ |
| CT-E2E-08 | Notificações | Sessão ativa | `/notificacoes` | Estado vazio/lista + “marcar como lidas” | ✅ |
| CT-E2E-09 | Enviar mensagem no chat | Grupo existente | Abrir grupo, digitar, enviar | Mensagem aparece no log | ✅ |
| CT-E2E-10 | Composer vazio | Grupo aberto | Sem texto | Botão de enviar ausente (modo áudio) | ✅ |
| CT-E2E-11 | Nova viagem sem rota | Sessão ativa | `/viagem/nova` | “Confirmar ponto de partida” desabilitado | ✅ |
| CT-E2E-12 | Nova encomenda sem rota | Sessão ativa | `/encomenda/nova` | “Confirmar local de coleta” desabilitado | ✅ |
| CT-E2E-13 | Telefone inválido | Sessão ativa | `/perfil`, telefone “119”, salvar | Mensagem “Informe o DDD e o número” | ✅ |

---

## 6. Casos de mensageria e resiliência

| ID | Cenário | Passos | Resultado esperado | Status |
|---|---|---|---|---|
| CT-MSG-01 | Ingestão de `user.*` | Publicar `user.created` válido | Usuário criado no chat | ✅ |
| CT-MSG-02 | Ingestão de `ride.*` | Publicar `ride.synced` | Grupo de carona criado/atualizado | ✅ |
| CT-MSG-03 | Ida e volta no `raiji.chat` | Publicar e consumir `loadtest.probe` | Latência medida, sem perda | ✅ |
| CT-MSG-04 | Payload inválido → DLQ | Publicar `user.created` sem `userId` | `chat.user-events.dlq` +1 | ✅ |
| CT-MSG-05 | Consumidor parado | Parar o chat e publicar evento | Fila retém a mensagem | ✅ |
| CT-MSG-06 | Reprocessamento | Drenar DLQ, corrigir e republicar | Usuário criado, DLQ zerada | ✅ |

---

## 7. Casos de carga

| ID | Cenário | Parâmetros | Resultado esperado | Status |
|---|---|---|---|---|
| CT-LOAD-01 | Smoke | 5 usuários, 20 s | 0 falhas, p95 baixo | ✅ |
| CT-LOAD-02 | Carga moderada | 50 usuários/instância, 15–20 s | Escala ~linear | ✅ |
| CT-LOAD-03 | Saturação | 100 usuários/instância, 0–5 ms de espera | Identificar o limite | ✅ |
| CT-LOAD-04 | 1×N | N = 1, 2, 4 | RPS, p95/p99, eficiência | ✅ |
| CT-LOAD-05 | Gargalo | Locust distribuído (8 processos) | Identificar recurso saturado | ✅ |

---

### 7.1 Casos planejados não automatizados

| Caso | Motivo de não automatizar | Risco |
|---|---|---|
| Recuperação de senha (e-mail) | Depende de e-mail real | Baixo |
| Exclusão de conta pelo usuário | Requer fluxo de confirmação e limpeza | Médio |
| OCR real da CNH (Infosimples) | Custo e limite do gov.br | Médio |
| Push iOS | Depende de APNs e dispositivo físico | Baixo |
| AdMob SSV / recompensas | Depende de callback externo assinado | Baixo |
| Repasse PIX real | Integração bancária externa | Alto |
| Multiempresa (troca de contexto) | Massa complexa; coberto parcialmente | Médio |
| Acessibilidade WCAG AA | Exige auditoria dedicada | Médio |

### 7.2 Critérios de priorização

| Criticidade | Critério | Exemplos |
|---|---|---|
| **P0** | Envolve dinheiro, identidade ou perda de dados | Pagamento, estorno, JWT, exclusão de usuário |
| **P1** | Fluxo principal do usuário | Login, busca, reserva, encomenda, chat |
| **P2** | Fluxo secundário ou recuperação | Cancelamento, expiração, notificações |
| **P3** | Cosmético/administrativo | Layout, textos, painéis internos |

A ordem de execução segue P0 → P1 → P2; P3 entra quando há tempo ou em testes exploratórios.

---

## 8. Exemplo detalhado de caso de teste

**CT-CHAT-11 — Bloquear anexo com tipo perigoso (SVG)**

| Campo | Conteúdo |
|---|---|
| **ID** | CT-CHAT-11 |
| **Título** | `POST /attachments` recusa tipo não permitido (415) |
| **Requisito** | Segurança de mídia — impedir SVG/HTML com script |
| **Prioridade** | Alta |
| **Tipo** | Integração (HTTP) + unitário (regra) |
| **Pré-condições** | Chat no ar; usuário autenticado; conversa existente da qual o usuário é membro; S3 configurado ou modo sem S3 |
| **Dados de teste** | `contentType = image/svg+xml`, `fileName = "logo.svg"`, `size = 1024` |
| **Passos** | 1. Autenticar e obter o token<br>2. Criar/abrir uma conversa<br>3. Enviar `POST /conversations/{id}/attachments` com o payload acima<br>4. Repetir com `image/png` (controle positivo)<br>5. Consultar a fila/DLQ e o banco |
| **Resultado esperado** | Passo 3: HTTP **415** com mensagem de tipo não permitido; nenhum registro de anexo criado; passo 4: HTTP **200/201** com URL pré-assinada; nenhuma mensagem em DLQ |
| **Resultado obtido** | ✅ 415 para SVG e 200 para PNG (suíte `routes.test.ts` e `attachment-rules.test.ts`) |
| **Evidência** | `MESSAGE-SERVICE/test/integration/routes.test.ts` e `test/unit/attachment-rules.test.ts`; cobertura 100% do arquivo `attachment-rules.ts`; mutação 100% |
| **Observações** | O teste também existe no front (`attachments.ts`) para feedback rápido antes do upload; a validação que vale é a do servidor |

---

## 9. Rastreabilidade dos casos

| Origem | Onde está |
|---|---|
| Java (API/IT) | `AVXAE-CORE-MONOLITH/raiji-app/src/test/java/com/raiji/it/*IT.java` |
| Java (unit) | `raiji-rides`, `raiji-users`, `raiji-deliveries` em `src/test` |
| Chat | `MESSAGE-SERVICE/test/unit` e `test/integration` |
| Front | `FRONT-PWA/test/unit` e `test/ui` |
| E2E | `FRONT-PWA/e2e/tests` |
| Mensageria/carga | `*/load-tests/` |

> **Observação de consistência:** existem IDs `CT-019`, `CT-020`, `CT-021` e `CT-022` repetidos em arquivos diferentes (perfil × admin × erros). A automação está correta, mas a numeração precisa ser unificada na próxima revisão — registrado como INC-05.
