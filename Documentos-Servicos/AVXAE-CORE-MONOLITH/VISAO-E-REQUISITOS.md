# Documento de Visão e Requisitos — Raiji

## 1. Visão do produto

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

## 2. Atores

| Ator | Principais responsabilidades |
|---|---|
| **Visitante** | Login, cadastro e recuperação de senha |
| **Passageiro** | Buscar/reservar carona, pagar, cancelar, avaliar e conversar |
| **Motorista** | Cadastrar veículo/CNH, publicar carona, aceitar reservas, iniciar/finalizar e receber repasse |
| **Remetente** | Criar encomenda, publicar no mural, acompanhar e confirmar entrega |
| **Empresa (PJ)** | Publicar fretes, gerenciar membros e contratar entregas |
| **Administrador** | Aprovar CNH, gerenciar repasses e consultar painéis/auditoria |

---

## 3. Requisitos funcionais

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

---

## 4. Regras de negócio relevantes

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

---

## 5. Requisitos não funcionais

| Categoria | Requisito | O que faz no sistema |
|---|---|---|
| Segurança | JWT RS256, papéis, PKCE e URLs assinadas | Garante que só usuários autenticados e autorizados acessem cada operação. |
| Segurança | Bloqueio de SVG/HTML e limite de 10 MB no chat | Impede upload de arquivos perigosos e acima do limite permitido. |
| Desempenho | p95 baixo em carga moderada | Mantém respostas rápidas quando o sistema recebe carga moderada. |
| Escalabilidade | Ganho quase linear de 1 → N réplicas | Permite aumentar a capacidade adicionando réplicas do chat. |
| Resiliência | DLQ, retry e reprocessamento | Mantém o sistema funcionando e recupera eventos quando há falha no consumo. |
| Observabilidade | Métricas de serviço, container, banco e fila | Permite monitorar saúde, latência, filas e uso de recursos. |
| Portabilidade | Docker Compose + PWA/Android | Permite executar o sistema em containers, navegador e Android. |
| Manutenibilidade | Cobertura e mutação mínimas | Garante que as regras continuem protegidas por testes automatizados. |

---

## 6. Arquitetura (resumo)

```
Cliente (PWA/Android)
   │ HTTP(S)
   ▼
Next.js BFF ──► Kong :8000 ──► Monólito (Spring Boot) ──► PostgreSQL/PostGIS
   │                │                    │
   │                ├──► Chat (Bun) ─────┼──► MongoDB
   │                │                    └──► RabbitMQ
   └──► Keycloak ◄──┘                         │
                                        S3/RustFS (mídia)
```

**Decisões:** monólito modular; BFF no Next.js; Kong como entrada única;
Keycloak como fonte de identidade; RabbitMQ para eventos; PostgreSQL para o
domínio, MongoDB para o chat e S3 para mídia.

---

## 7. Rastreabilidade

| Requisito | Teste/evidência |
|---|---|
| RF05, RF06, RF07 | `RideApiIT`, `RideRequestApiIT`, `RideCancelApiIT` |
| RF08, RF09 | `PaymentServiceTest`, `StripeRefundApiIT` |
| RF12–RF15 | `EncomendaFluxoApiIT`, `DeliveryServiceTest`, `DeliveryCodesTest` |
| RF13, RF14 | `MuralFluxoApiIT`, `EmpresaFreteFluxoApiIT` |
| RF20 | `RideChatSnapshotTest`, `MESSAGE-SERVICE/test/integration/ride-events.test.ts` |
| RN03, RN12 | `CapacityLockApiIT` |
| RN15 | `AutorizacaoAdminApiIT` |

O detalhamento visual está em `Modelo-C4/`, `Diagramas-Sequencia/` e
`07-casos-de-uso/`.
