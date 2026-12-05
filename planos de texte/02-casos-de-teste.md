# Casos de Teste

## 1. Autenticação, identidade e perfil

Casos de autenticação, identidade e perfil:

| ID | Descrição | Resultado esperado |
|---|---|---|
| CT-001 | Health da API — pré-condição: Stack no ar; passos: `GET /actuator/health`. | 200 + `status=UP` |
| CT-002 | Keycloak acessível — pré-condição: Keycloak no ar; passos: `GET /realms/raiji` e JWKS. | 200 com metadados e chaves |
| CT-003 | Login válido — pré-condição: Usuário `teste`; passos: `POST /token` com senha correta. | 200 + `access_token` |
| CT-004 | Senha incorreta — pré-condição: Usuário `teste`; passos: `POST /token` com senha errada. | 401 + `invalid_grant` |
| CT-005 | API sem token — passos: `GET /api/me` sem `Authorization`. | 401 |
| CT-006 | Token adulterado (RN21) — pré-condição: Token válido; passos: Alterar assinatura e chamar `/api/me`. | 401 (validação local via JWKS) |
| CT-007 | Claims do token — pré-condição: Token válido; passos: `GET /api/me`. | `sub`, e-mail e `realmRoles` corretos |
| CT-008 | Cadastro via Admin REST — pré-condição: Admin configurado; passos: `POST /admin/realms/raiji/users`. | 201 + `id` |
| CT-009 | Primeiro login do cadastrado — pré-condição: Usuário criado; passos: `POST /token`. | 200 + token |
| CT-010 | Primeiro acesso (RN20) — pré-condição: Usuário recém-criado; passos: `GET /api/users/me`. | 200, `profileConfigured=false`, passageiro |
| CT-011 | Definir PASSENGER + PF (RN01/RF26) — pré-condição: Usuário autenticado; passos: `POST /api/users/me/profile`. | 200 + perfil configurado |
| CT-012 | Papéis no novo token (RF26) — pré-condição: Perfil definido; passos: Novo login + `GET /api/me`. | Token contém `PASSENGER` e `PF` |
| CT-013 | DRIVER sem CNH — pré-condição: Sem CNH aprovada; passos: `POST /profile` com `DRIVER`. | 409 |
| CT-014 | 409 não altera estado (RF26) — pré-condição: Após CT-013; passos: `GET /api/me`. | Continua apenas passageiro/PF |
| CT-015 | Perfil idempotente — pré-condição: Perfil PASSENGER/PF; passos: Repetir `POST /profile`. | 200, sem duplicação |
| CT-016 | Papel inválido — pré-condição: Token válido; passos: Enviar `"PIRATE"`. | 400 |
| CT-017 | Papel nulo — pré-condição: Token válido; passos: Enviar `role=null`. | 400 (`@NotBlank`) |
| CT-017b | Tipo de usuário inválido — pré-condição: Token válido; passos: Enviar `userType="XX"`. | 400 |
| CT-018 | Corpo ausente — pré-condição: Token válido; passos: `POST /profile` sem corpo. | 400 |
| CT-019 | Admin (RN22) — pré-condição: Usuário sem/com role; passos: `GET /api/admin/ping`. | 403 sem role; 200 com role |
| CT-019b | Troca de tipo de conta — pré-condição: Passageiro PF; passos: `PUT /account-type`. | 200, troca só o tipo |
| CT-020 | Admin sem token — passos: `GET /api/admin/ping`. | 401 |
| CT-020b | Tipo de conta inválido — pré-condição: Passageiro; passos: `PUT /account-type` inválido. | 400 |
| CT-021 | Remover modo motorista sem ser — pré-condição: Passageiro; passos: `DELETE /driver`. | 200, continua passageiro |
| CT-021b | Rota inexistente — pré-condição: Token válido; passos: `GET /api/nao-existe`. | 404 |
| CT-022 | Motorista sem CNH — pré-condição: Passageiro; passos: `POST /driver`. | 409 |
| CT-022b | Método não suportado — pré-condição: Token válido; passos: `DELETE /api/users/me`. | 405 |
| CT-023 | Jornada completa de cadastro — pré-condição: Keycloak + API; passos: Cadastro → login → `/me` → perfil → novo login. | Todos os passos com sucesso e roles sincronizadas |

---

## 2. Caronas, reservas e pagamentos

| ID | Descrição | Resultado esperado |
|---|---|---|
| CT-030 | Publicar carona paga — pré-condição: Motorista com veículo; passos: `POST /api/rides`. | 201, `PLANNED`, `availableSeats=totalSeats` |
| CT-031 | Publicar carona gratuita — pré-condição: Motorista; passos: `POST /api/rides` com preço zero. | 201, `pricePerPassenger=null` |
| CT-032 | Data no passado — pré-condição: Motorista; passos: `POST /api/rides` com data passada. | 400 |
| CT-033 | Data > 3 meses (RN10) — pré-condição: Motorista; passos: Data além do limite. | 400 |
| CT-034 | Assentos acima do veículo (RN03) — pré-condição: Veículo de 4 lugares; passos: `totalSeats=5`. | 400 |
| CT-035 | Veículo de outro motorista — pré-condição: Motorista B; passos: Usar `vehicleId` de A. | 403 |
| CT-036 | CARGO sem detalhes — pré-condição: Motorista; passos: `type=CARGO` sem `cargoDetails`. | 400 |
| CT-037 | Alterar preço em PLANNED (RN08) — pré-condição: Carona publicada; passos: `PATCH /price`. | 200 + preço atualizado |
| CT-038 | Dados incompletos (RN02) — pré-condição: Motorista; passos: Payload incompleto. | 400 |
| CT-039 | Busca sem token — passos: `GET /api/rides`. | 401 |
| CT-040 | Busca padrão — pré-condição: Caronas publicadas; passos: `GET /api/rides`. | Paginação + só `PLANNED` com vagas |
| CT-041 | Filtro gratuito — pré-condição: Massa mista; passos: `freeOnly=true`. | Só caronas gratuitas |
| CT-042 | Filtro de preço — pré-condição: Massa mista; passos: `maxPrice=50`. | Preço ≤ 50 |
| CT-043 | Filtro de vagas — pré-condição: Massa mista; passos: `minSeats=2`. | ≥ 2 vagas |
| CT-044 | Filtros combinados — pré-condição: Massa mista; passos: Aplicar todos. | Critérios em AND |
| CT-045 | Paginação — pré-condição: Massa > página; passos: `page/size`. | `content`, `page`, `size`, `totalElements`, `totalPages` |
| CT-046 | Ordenação padrão — pré-condição: Massa variada; passos: Busca sem ordenar. | `departureDate ASC` |
| CT-047 | Carona lotada/apagada — pré-condição: Massa com 0 vagas; passos: Busca. | Não aparece |
| CT-RES-01 | Fluxo feliz de reserva — pré-condição: Passageiro + carona; passos: Solicitar → motorista aceita. | Reserva `CONFIRMED`, vaga decrementada |
| CT-RES-02 | Aceite em carona lotada — pré-condição: Carona sem vagas; passos: Motorista aceita. | 409, sem reserva |
| CT-RES-03 | Cancelamento após início — pré-condição: Carona `IN_PROGRESS`; passos: Passageiro cancela. | 409 |
| CT-RES-04 | Estorno em carona gratuita — pré-condição: Carona gratuita; passos: Cancelar reserva. | Sem chamada ao Stripe |
| CT-RES-05 | Reserva sem bagagem — pré-condição: Passageiro; passos: Solicitar sem bagagem. | Aceita normalmente |
| CT-PAY-01 | Pagamento confirmado — pré-condição: Reserva + Stripe fake; passos: Webhook `payment_intent.succeeded`. | Reserva paga, auditoria registrada |
| CT-PAY-02 | Estorno — pré-condição: Reserva paga; passos: Cancelar + estornar. | Estorno auditado e status atualizado |
| CT-PAY-03 | Preço calculado no servidor — pré-condição: Payload com preço do cliente; passos: Publicar/reservar. | Servidor ignora valor do cliente |

---

## 3. Entregas, mural e frete

| ID | Descrição | Resultado esperado |
|---|---|---|
| CT-DEL-01 | Pedido de encomenda — pré-condição: Carona que leva encomenda; passos: `POST` pedido. | Encomenda criada com códigos e motorista notificado |
| CT-DEL-02 | Aceite confere capacidade — pré-condição: Carona com carga; passos: Motorista aceita. | Capacidade validada + remetente notificado |
| CT-DEL-03 | Coleta com código certo — pré-condição: Encomenda aceita; passos: Informar código de coleta. | Status avança para `PICKED_UP` |
| CT-DEL-04 | Coleta com código errado — pré-condição: Encomenda aceita; passos: Informar código inválido. | Erro e contador de tentativas incrementado |
| CT-DEL-05 | Entrega com palavra-chave — pré-condição: Encomenda coletada; passos: Informar palavra-chave correta. | Status `DELIVERED` |
| CT-DEL-06 | Limite de tentativas — pré-condição: Código errado repetido; passos: Exceder tentativas. | Bloqueio após o limite |
| CT-DEL-07 | Cancelamento pelo remetente — pré-condição: Encomenda ativa; passos: `POST /cancel`. | Cancelada + motorista avisado |
| CT-DEL-08 | Cancelamento pelo motorista — pré-condição: Encomenda ativa; passos: `POST /cancel`. | Cancelada + remetente avisado |
| CT-DEL-09 | Encomenda inexistente — passos: Coletar/entregar id inválido. | 404 |
| CT-DEL-10 | Outro motorista não acessa — pré-condição: Encomenda de A; passos: Motorista B tenta operar. | 403/404 |
| CT-DEL-11 | Frete proporcional — pré-condição: Trecho com rota; passos: Calcular frete. | Preço proporcional à distância |
| CT-DEL-12 | Trecho sem rota — pré-condição: Sem rota calculada; passos: Calcular frete. | Falha explícita |
| CT-DEL-13 | Mural por região — pré-condição: Posição válida; passos: `GET /api/board/region`. | Só pedidos da região e visíveis |
| CT-DEL-14 | Oferta de frete — pré-condição: Pedido aberto; passos: Motorista oferta. | Oferta criada; duplicidade bloqueada |
| CT-DEL-15 | Aceite de oferta — pré-condição: Oferta pendente; passos: Dono aceita. | Reserva/encomenda confirmada |
| CT-DEL-16 | Empresa sem membro ativo — pré-condição: Empresa inativa; passos: Publicar como empresa. | Bloqueado |

---

## 4. Chat, mensagens e anexos

| ID | Descrição | Resultado esperado |
|---|---|---|
| CT-CHAT-01 | Criar/abrir conversa direta — pré-condição: Dois usuários; passos: `POST /conversations/direct`. | Uma única conversa entre os dois |
| CT-CHAT-02 | Conversa consigo mesmo — pré-condição: Usuário A; passos: `POST /conversations/direct` com A. | 400 |
| CT-CHAT-03 | Listar conversas — pré-condição: Usuário com conversas; passos: `GET /conversations`. | Só as suas |
| CT-CHAT-04 | Acessar conversa de terceiro — pré-condição: Usuário B; passos: `GET /conversations/:id` de A. | 404 (não revela existência) |
| CT-CHAT-05 | Marcar como lida — pré-condição: Membro; passos: `POST /read`. | Contador zerado |
| CT-CHAT-06 | Gestão de membros — pré-condição: Admin do grupo; passos: `POST/DELETE members`. | Permissões respeitadas |
| CT-CHAT-07 | Grupo de carona imutável — pré-condição: Grupo criado por evento; passos: Alterar membros. | Bloqueado |
| CT-CHAT-08 | Enviar mensagem — pré-condição: Membro; passos: `POST /messages`. | Mensagem persistida + evento `message.created` |
| CT-CHAT-09 | Mensagem vazia — pré-condição: Membro; passos: `POST /messages` sem texto/anexo. | 400 |
| CT-CHAT-10 | Upload de anexo — pré-condição: Membro; passos: `POST /attachments`. | URL pré-assinada com validade |
| CT-CHAT-11 | Tipo de anexo proibido — pré-condição: Membro; passos: Enviar `image/svg+xml`/HTML. | 415 |
| CT-CHAT-12 | Anexo acima de 10 MB — pré-condição: Membro; passos: Enviar arquivo maior. | 413/400 |
| CT-CHAT-13 | Expiração de conversa — pré-condição: Conversa vencida; passos: Job de expiração. | Conversa removida e contagem retornada |
| CT-CHAT-14 | Evento `user.created` — pré-condição: Exchange `raiji.users`; passos: Publicar evento. | Usuário criado (idempotente) |
| CT-CHAT-15 | Evento `user.deleted` — pré-condição: Usuário existente; passos: Publicar evento. | Cascata remove grupos/conversas |
| CT-CHAT-16 | Payload inválido — pré-condição: Exchange `raiji.users`; passos: Publicar sem `userId`. | Mensagem vai para a DLQ |
| CT-CHAT-17 | Evento de carona fora de ordem — pré-condição: Grupo existente; passos: Publicar `ride.*` repetido. | Idempotência preservada |
| CT-CHAT-18 | Serviço sem RabbitMQ — pré-condição: Broker fora; passos: Subir o chat. | `/health` 200 e rotas protegidas funcionam |

---

## 5. Sistema / E2E (Playwright)

Última execução: **53 cenários** em **desktop (Chrome)**, todos aprovados (53/53). A tabela abaixo lista os casos de referência.

| ID | Descrição | Resultado esperado |
|---|---|---|
| CT-E2E-01 | Rota protegida — pré-condição: Sem sessão; passos: Abrir `/perfil`. | Redireciona para `/login` |
| CT-E2E-02 | Login válido — pré-condição: Usuário `teste`; passos: Login no Keycloak. | Retorna autenticado à homepage |
| CT-E2E-03 | Credenciais inválidas — pré-condição: Usuário `teste`; passos: Senha errada. | Erro exibido, sem sessão |
| CT-E2E-04 | Logout — pré-condição: Sessão ativa; passos: `/mais` → “Sair da conta”. | Sessão encerrada, volta ao login |
| CT-E2E-05 | Smoke de rotas — pré-condição: Sessão ativa; passos: 9 rotas principais. | 200, marcador visível, zero erro de console |
| CT-E2E-06 | Busca — pré-condição: Sessão ativa; passos: `/buscar`. | Abas região/código/cidades |
| CT-E2E-07 | Perfil — pré-condição: Sessão ativa; passos: `/perfil`. | Nome, e-mail e telefone |
| CT-E2E-08 | Notificações — pré-condição: Sessão ativa; passos: `/notificacoes`. | Estado vazio/lista + “marcar como lidas” |
| CT-E2E-09 | Enviar mensagem no chat — pré-condição: Grupo existente; passos: Abrir grupo, digitar, enviar. | Mensagem aparece no log |
| CT-E2E-10 | Composer vazio — pré-condição: Grupo aberto; passos: Sem texto. | Botão de enviar ausente (modo áudio) |
| CT-E2E-11 | Nova viagem sem rota — pré-condição: Sessão ativa; passos: `/viagem/nova`. | “Confirmar ponto de partida” desabilitado |
| CT-E2E-12 | Nova encomenda sem rota — pré-condição: Sessão ativa; passos: `/encomenda/nova`. | “Confirmar local de coleta” desabilitado |
| CT-E2E-13 | Telefone inválido — pré-condição: Sessão ativa; passos: `/perfil`, telefone “119”, salvar. | Mensagem “Informe o DDD e o número” |

---

## 6. Casos de mensageria e resiliência

| ID | Descrição | Resultado esperado |
|---|---|---|
| CT-MSG-01 | Ingestão de `user.*` — passos: Publicar `user.created` válido. | Usuário criado no chat |
| CT-MSG-02 | Ingestão de `ride.*` — passos: Publicar `ride.synced`. | Grupo de carona criado/atualizado |
| CT-MSG-03 | Ida e volta no `raiji.chat` — passos: Publicar e consumir `loadtest.probe`. | Latência medida, sem perda |
| CT-MSG-04 | Payload inválido → DLQ — passos: Publicar `user.created` sem `userId`. | `chat.user-events.dlq` +1 |
| CT-MSG-05 | Consumidor parado — passos: Parar o chat e publicar evento. | Fila retém a mensagem |
| CT-MSG-06 | Reprocessamento — passos: Drenar DLQ, corrigir e republicar. | Usuário criado, DLQ zerada |

---

## 7. Casos de carga

| ID | Descrição | Resultado esperado |
|---|---|---|
| CT-LOAD-01 | Smoke — parâmetros: 5 usuários, 20 s. | 0 falhas, p95 baixo |
| CT-LOAD-02 | Carga de 1.200 usuários (chat e front) — parâmetros: 1.200 usuários totais, 30 s, spawn de 100/s. | 0 falhas; vazão estável |
| CT-LOAD-03 | Saturação — parâmetros: 1.200 usuários totais com 1 processo Locust (monólito). | Identificar o limite do gerador |
| CT-LOAD-04 | 1×N — parâmetros: N = 1, 2, 4 (chat e front). | RPS, p95/p99, eficiência |
| CT-LOAD-05 | Gargalo — parâmetros: Locust distribuído (4 processos, monólito). | Identificar recurso saturado |

---

## 8. Conclusão

Os casos cobrem autenticação, caronas, entregas, chat, E2E, mensageria e carga. A execução de referência está no documento 10 e as falhas conhecidas, no documento 09.
