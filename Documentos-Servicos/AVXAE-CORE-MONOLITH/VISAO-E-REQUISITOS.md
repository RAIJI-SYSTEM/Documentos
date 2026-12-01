# Documento de Visão, Requisitos e Arquitetura — Raiji

## 1. Objetivo do documento

Consolidar, em um único artefato, a visão do produto, os atores, os casos de uso,
os requisitos funcionais e não funcionais, as regras de negócio, a arquitetura,
a rastreabilidade e as lacunas identificadas. Este documento substitui a antiga
síntese `17-visao-requisitos-arquitetura.md` e serve de base para o Plano de
Teste e para a matriz de rastreabilidade.

Complementa o modelo C4 (`Modelo-C4/`), os diagramas de sequência
(`Diagramas-Sequencia-Mermaid/`), o modelo de dados
(`Entidade relacionamento/`) e o `docs/ARQUITETURA.md` do monólito.

---

## 2. Visão do produto

**Problema:** organizar caronas, encomendas e fretes em uma única plataforma,
com pagamento, chat e gestão de motoristas, em contexto de mobilidade urbana.

**Proposta:** uma PWA (web e Android) que conecta passageiros, motoristas,
remetentes e empresas, com:

- publicação e busca de caronas;
- reserva com bagagem e pagamento;
- encomendas em caronas, mural da região e frete de empresas;
- chat direto e grupo de carona;
- repasses e recompensas para motoristas;
- identidade e papéis centralizados no Keycloak.

**Público:** passageiros, motoristas, empresas (PJ) e administradores.

**Fora do escopo:** transporte público, logística de longa distância, frota
própria e marketplace de veículos.

---

## 3. Atores e casos de uso

| Ator | Principais responsabilidades | Casos de uso principais |
|---|---|---|
| **Visitante** | Login, cadastro e recuperação de senha | Login/cadastro, recuperar senha |
| **Passageiro** | Buscar/reservar carona, pagar, cancelar, avaliar e conversar | Buscar carona, reservar, pagar, cancelar, avaliar, conversar |
| **Motorista** | Cadastrar veículo/CNH, publicar carona, aceitar reservas, iniciar/finalizar e receber repasse | Cadastrar veículo/CNH, publicar, aceitar reservas, iniciar/finalizar, receber repasse |
| **Remetente** | Criar encomenda, publicar no mural, acompanhar e confirmar entrega | Criar encomenda, publicar no mural, acompanhar, confirmar entrega |
| **Empresa (PJ)** | Publicar fretes, gerenciar membros e contratar entregas | Publicar frete, gerenciar membros, contratar entregas |
| **Administrador** | Aprovar CNH, gerenciar repasses e consultar painéis/auditoria | Aprovar CNH, gerenciar repasses, consultar painéis/auditoria |

### 3.1 Casos de uso (visão)

| Módulo | Casos de uso | IDs |
|---|---|---|
| Conta e acesso | Autenticar, cadastrar-se, completar perfil, veículo, CNH, contato, conta | UC01–UC08 |
| Caronas | Publicar, buscar, reservar, aceitar/recusar, cancelar, iniciar/finalizar, histórico | UC09–UC15 |
| Pagamento | Pagar reserva/encomenda, cupom, estorno, repasse | UC16–UC20, UC32 |
| Entregas | Criar encomenda, mural, frete, coleta/entrega, cancelar, empresa/CNPJ | UC21–UC31 |
| Chat | Abrir conversa, grupo, mensagem, anexo, leitura, sincronização | UC33–UC38 |
| Notificações/Admin | Push, notificações, preferências, painéis/auditoria | UC39–UC42 |

O detalhamento visual está em `Diagramas-Sequencia-Mermaid/` (31 sequências) e
em `07-casos-de-uso/` (diagrama único com os 42 casos + versões por módulo +
catálogo).

---

## 4. Requisitos funcionais

| ID | Requisito | O que faz no sistema |
|---|---|---|
| RF01 | Autenticar via OIDC Authorization Code + PKCE | Permite entrar com segurança, obter token JWT e acessar as rotas protegidas. |
| RF02 | Cadastrar e gerenciar veículos | Mantém os veículos do motorista (modelo, placa e capacidade) usados na publicação de caronas. |
| RF03 | Enviar CNH e obter decisão de verificação | Recebe a foto da CNH, valida os dados e libera a role `DRIVER` quando aprovada. |
| RF04 | Completar perfil e definir PF/PJ e papel | Registra telefone, foto, tipo PF/PJ e papel para personalizar permissões e telas. |
| RF05 | Publicar carona com preço, assentos e carga | Cria a oferta com origem, destino, data, preço, vagas e limites de carga. |
| RF06 | Solicitar reserva e aceitar/recusar | Permite ao passageiro pedir vaga e ao motorista decidir, com controle de capacidade. |
| RF07 | Cancelar reserva e liberar vaga | Cancela a reserva, devolve a vaga e dispara estorno quando a carona foi paga. |
| RF08 | Pagar reserva e encomenda via Stripe | Cria a cobrança no Stripe e confirma o pagamento de reservas e encomendas. |
| RF09 | Estornar pagamento em cancelamento | Devolve o valor pago quando a reserva ou encomenda é cancelada dentro da regra. |
| RF10 | Iniciar/finalizar carona e scheduler de status | Controla o ciclo da carona: bloqueia reservas, inicia, finaliza e promove o status automaticamente. |
| RF11 | Buscar caronas com filtros e geolocalização | Busca caronas por rota, data, preço, vagas e proximidade geográfica. |
| RF12 | Criar encomenda em carona | Permite enviar uma encomenda no espaço de carga de uma carona publicada. |
| RF13 | Publicar pedido no mural e receber ofertas | Publica pedidos no mural da região e permite que motoristas enviem ofertas. |
| RF14 | Criar frete de empresa (direto/público) | Permite à empresa criar frete direto ou público e receber ofertas de motoristas. |
| RF15 | Validar coleta/entrega por código e palavra-chave | Confirma a coleta e a entrega somente com o código e a palavra-chave corretos. |
| RF16 | Gerenciar empresas, membros e convites | Mantém empresas, membros, convites e papéis (`OWNER`/`MEMBER`). |
| RF17 | Gerenciar repasses e chaves Pix | Calcula o saldo do motorista, registra a chave Pix e marca repasses pagos. |
| RF18 | Conceder cupons e recompensas | Concede cupons de boas-vindas/anúncio e controla uso e restauração. |
| RF19 | Notificar e enviar push | Cria notificações no banco e envia push para o dispositivo do usuário. |
| RF20 | Sincronizar grupos de carona com o chat | Mantém o grupo de chat alinhado ao motorista e aos passageiros confirmados. |
| RF21 | Excluir usuário e cascatear no chat | Remove o usuário e propaga a exclusão para conversas, grupos e mídia. |

### 4.1 Requisitos complementares

| ID | Requisito | O que faz no sistema |
|---|---|---|
| RF22/RF23 | Entrega no percurso / frete exclusivo | Permite entregar no caminho da carona ou realizar um frete só de carga. |
| RF25/RF30 | Ciclo e histórico de entregas | Acompanha o status da encomenda e mantém o histórico das entregas realizadas. |
| RF34 | Papéis no token (PASSENGER/DRIVER/PF/PJ) | Sincroniza o papel escolhido no Keycloak para liberar as funcionalidades corretas. |

---

## 5. Regras de negócio

| ID | Regra | O que faz no sistema |
|---|---|---|
| RN01 | Perfil define papel e tipo (PF/PJ) | Define o papel e o tipo de conta que controlam as permissões e a experiência do usuário. |
| RN02 | Dados incompletos retornam 400 | Impede o cadastro de carona quando faltam dados obrigatórios. |
| RN03 | Assentos não podem exceder a capacidade | Garante que o número de vagas não ultrapasse a capacidade do veículo. |
| RN04 | Cancelamento de carona paga gera estorno | Dispara o estorno automático quando uma carona paga é cancelada. |
| RN05 | Carona vira `IN_PROGRESS` no horário de partida | Muda o status da carona para Em viagem no horário agendado. |
| RN06 | Cancelamento só antes do início | Impede o cancelamento depois que a viagem começou. |
| RN07 | Preço e pagamento são calculados no servidor | Calcula o preço e confirma o pagamento no servidor, sem confiar no cliente. |
| RN08 | Preço pode ser alterado em `PLANNED` | Permite alterar o preço somente enquanto a carona está planejada. |
| RN09 | Busca não expõe localização em tempo real | Não revela a posição atual do motorista nos resultados de busca. |
| RN10 | Carona pode ser publicada até 3 meses à frente | Limita o agendamento a três meses de antecedência. |
| RN11 | Bagagem tem tipo, quantidade e dimensões válidas | Valida tipo, quantidade e dimensões da bagagem declarada. |
| RN12 | Peso/volume não podem exceder a capacidade | Bloqueia o aceite quando peso ou volume excedem a capacidade da carona/veículo. |
| RN13 | Encomenda segue código de coleta e palavra-chave | Confirma coleta e entrega somente com código e palavra-chave corretos. |
| RN14 | Repasse usa preço cheio; cupom é da plataforma | Calcula o repasse sobre o preço cheio; o desconto do cupom fica com a plataforma. |
| RN15 | Admin exige role `admin` | Exige a role `admin` para acessar endpoints administrativos. |
| RN16 | JWT é validado por JWKS | Valida a assinatura do JWT com as chaves públicas do Keycloak em toda requisição protegida. |
| RN20 | Primeiro acesso é passageiro sem PF/PJ | Inicia o usuário como passageiro e exige a definição do perfil. |
| RN21 | JWT validado por JWKS | Reforça a validação local do token em todas as camadas. |
| RN22 | Admin exige role `admin` | Restringe os endpoints administrativos à role `admin`. |
| — | Anexo ≤ 10 MB e MIME permitido | Recusa arquivos acima do limite ou com tipo perigoso. |
| — | Conversa expira 3 dias após a carona | Remove o grupo da carona três dias após o fim da viagem. |

---

## 6. Requisitos não funcionais

| Categoria | Requisito | O que faz no sistema |
|---|---|---|
| Segurança | JWT RS256, papéis, PKCE e URLs assinadas | Garante que só usuários autenticados e autorizados acessem cada operação. |
| Segurança | Bloqueio de SVG/HTML e limite de 10 MB no chat | Impede upload de arquivos perigosos e acima do limite permitido. |
| Desempenho | p95 baixo em carga moderada | Mantém respostas rápidas quando o sistema recebe carga moderada. |
| Escalabilidade | Ganho quase linear de 1 → N réplicas | Permite aumentar a capacidade adicionando réplicas do chat. |
| Disponibilidade | Chat sobe sem broker | Mantém o chat no ar mesmo sem RabbitMQ, com degradação graciosa. |
| Resiliência | DLQ, retry e reprocessamento | Mantém o sistema funcionando e recupera eventos quando há falha no consumo. |
| Observabilidade | Métricas de serviço, container, banco e fila | Permite monitorar saúde, latência, filas e uso de recursos. |
| Portabilidade | Docker Compose + PWA/Android | Permite executar o sistema em containers, navegador e Android. |
| Manutenibilidade | Cobertura e mutação mínimas | Garante que as regras continuem protegidas por testes automatizados. |

---

## 7. Arquitetura (resumo)

O diagrama abaixo usa **Mermaid `flowchart TB`** com camadas (cliente → borda →
núcleo → dados), o formato mais legível para este recorte de containers e
dependências. O C4Container detalhado está em `Modelo-C4/`.

```mermaid
flowchart TB
  subgraph CLIENTE["Cliente"]
    direction LR
    PWA["PWA / Navegador"]
    AND["App Android"]
  end

  subgraph BORDA["Borda"]
    direction LR
    BFF["Next.js BFF"]
    KONG["Kong :8000"]
  end

  subgraph NUCLEO["Núcleo"]
    direction LR
    MON["Monólito<br/>Spring Boot"]
    CHAT["Chat<br/>Bun + Fastify"]
    KC["Keycloak"]
  end

  subgraph DADOS["Dados e eventos"]
    direction LR
    PG[("PostgreSQL/PostGIS")]
    MGO[("MongoDB")]
    RMQ["RabbitMQ"]
    S3[("S3 / RustFS")]
  end

  PWA -->|HTTPS/HTTP| BFF
  AND -->|HTTPS/HTTP| BFF
  BFF -->|API| KONG
  BFF -->|OIDC| KC
  KONG -->|/api| MON
  KONG -->|/chat| CHAT
  KONG -->|/realms| KC
  MON -->|JDBC| PG
  MON -->|JWKS/Admin| KC
  MON <-->|eventos| RMQ
  MON -->|mídia/CNH| S3
  CHAT -->|Mongoose| MGO
  CHAT -->|JWKS| KC
  CHAT <-->|eventos| RMQ
  CHAT -->|mídia| S3
```

| Decisão | Justificativa |
|---|---|
| Monólito modular | Time pequeno; evita custo de microsserviços prematuros |
| BFF no Next.js | Uma origem para o cliente; esconde o Kong |
| Kong | JWT, CORS e roteamento centralizados |
| Keycloak | Identidade, papéis e evento de ciclo de usuário |
| RabbitMQ | Integração assíncrona com DLQ |
| Dados separados | Postgres (domínio) × Mongo (chat) × S3 (mídia) |
| Deploy EC2 + ECR + Compose | Custo baixo e reprodutibilidade |

Detalhes em `Modelo-C4/`, `Diagramas-Sequencia-Mermaid/` e
`docs/ARQUITETURA.md`.

---

## 8. Rastreabilidade requisito → teste → evidência

| Requisito | Caso de teste | Evidência |
|---|---|---|
| RF05, RF06, RF07 | CT-030, CT-RES-01..05 | `RideApiIT`, `RideRequestApiIT`, `RideCancelApiIT` |
| RF08, RF09 | CT-PAY-01..03 | `PaymentServiceTest`, `StripeRefundApiIT` |
| RF12–RF15 | CT-DEL-01..16 | `EncomendaFluxoApiIT`, `DeliveryServiceTest`, `DeliveryCodesTest` |
| RF13, RF14 | — | `MuralFluxoApiIT`, `EmpresaFreteFluxoApiIT` |
| RF20 | CT-CHAT-14..17 | `RideChatSnapshotTest`, `ride-events.test.ts` |
| RF34 | CT-011/012/013/014 | `PerfilUsuarioApiIT` |
| Busca de caronas | CT-040..047 | `RideSearchApiIT` |
| Chat e anexos | CT-CHAT-01..18 | `routes.test.ts`, `attachment-rules` |
| Mensageria | CT-MSG-01..06 | Evidência DLQ (doc 05) |
| Segurança | CT-005/006/019/022 | `AutenticacaoApiIT`, `AutorizacaoAdminApiIT` |
| RN03, RN12 | CT-034 | `CapacityLockApiIT`, `DeliveryRideBookingsTest` |
| RN15 | CT-019 | `AutorizacaoAdminApiIT` |

---

## 9. Lacunas de requisitos

| Lacuna | Impacto | Ação |
|---|---|---|
| Requisitos não estão em formato único (RF/RN dispersos) | Dificulta rastreabilidade | Consolidar em catálogo |
| Sem critérios de aceite por história | Teste depende de interpretação | Adicionar Definition of Done |
| Sem requisitos de acessibilidade | Risco de exclusão | Definir WCAG AA |
| Sem requisitos de retenção/LGPD | Risco legal | Política de dados |
| Sem requisitos de disponibilidade (SLA) | Sem meta objetiva | Definir SLO |

---

## 10. Conclusão

A visão, os requisitos e a arquitetura estão **implementados e testados**, mas
antes estavam dispersos entre código, testes e diagramas. Este documento único
fecha a lacuna documental e serve de base para o Plano de Teste (documento 01)
e para a matriz de rastreabilidade.
