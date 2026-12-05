# Raiji · Diário de Bordo

**Data:** 4 de dezembro de 2026
**Autor:** Pablo Murilo

Registro das decisões da equipe (Pablo Murilo, Fabrício Guilherme e Alan David)
desde a ideia inicial de um app de caronas até a arquitetura, a implementação,
os testes e a entrega final do Raiji.

## 3 de agosto — Das caronas ao problema das cargas

Começamos a pensar nas diversas possibilidades para o Raiji. A primeira ideia era
um aplicativo apenas de caronas, mas logo percebemos que o tema era limitado: já
existem várias soluções parecidas e a proposta não tinha um diferencial claro.

Retomamos então uma ideia que tínhamos descartado no primeiro projeto: o
transporte pago e a dificuldade do motorista em organizar e cuidar das cargas que
leva. O exemplo que usamos foi o das vans da região do Alto Oeste Potiguar, que
transportam passageiros e, junto com eles, encomendas e volumes sem nenhum
controle organizado.

**Decisão:** o Raiji deixa de ser só caronas e passa a tratar também da carga que
viaja com as pessoas.

## 18 de agosto — Entregas para outras pessoas

Nos reunimos de novo para discutir outros princípios do projeto. A pergunta da
reunião foi: e se, além da carga que o próprio usuário leva consigo, permitíssemos
entregas, ou seja, enviar algo para outra pessoa?

O problema que apareceu foi a segurança: não havia mecanismos suficientes para
garantir que a encomenda chegasse inteira e à pessoa certa. A solução adotada foi
combinar rastreio da viagem com envio de fotos da carga.

Também discutimos como otimizar o caminho de volta dessas pessoas, para que o
motorista aproveite melhor a viagem e não volte vazio.

**Decisões:** o sistema passa a aceitar entregas para terceiros, com rastreio e
fotos como garantia; o aproveitamento da volta entra como objetivo do transporte.

## 27 de agosto — Carga por carona e palavra-chave

Encontramos uma solução melhor para dois problemas.

1. **Carga ligada a cada carona.** Em vez de trabalhar com uma capacidade fixa
   baseada no máximo que o carro aguenta, é mais simples anexar a carga a cada
   carona. Cada viagem é diferente da outra e pode levar mais ou menos carga.
   Também decidimos que cada item terá detalhes: foto, nome, descrição, medidas
   (opcionais) e o destinatário.

2. **Destinatário fora do sistema e palavra-chave.** Quem recebe a encomenda não
   precisa ter conta no Raiji. Para garantir que a entrega foi feita, adotamos a
   palavra-chave, um mecanismo já usado em vários serviços: quem envia e quem
   recebe conhecem a mesma palavra, mas o motorista não. Ele só a ouve na hora da
   entrega, dita pelo destinatário.

**Decisões:** o espaço de carga é definido por carona; cada item tem fotos,
descrição, medidas opcionais e destinatário; a entrega é confirmada pela
palavra-chave, que o motorista não conhece antes.

## 10 de setembro — Estrutura técnica

Decidimos a estrutura que o projeto vai usar.

- **Chat em Fastify no lugar de Django.** Trocamos o antigo serviço de chat,
  feito em Django, por Fastify (Node.js). Ele é mais rápido, tem um ecossistema
  mais rico para esse tipo de aplicação em tempo real e escala melhor.

- **Keycloak para identidade e acesso (IAM).** No primeiro projeto criamos um
  serviço de autenticação próprio e percebemos o trabalho que isso dá. Por isso
  escolhemos o Keycloak, que já entrega login, emissão de tokens e controle de
  papéis prontos.

**Decisões:** chat em Fastify; autenticação e autorização com Keycloak.

## 29 e 30 de setembro — Diagramas, dados e testes

Transformamos as decisões anteriores em documentação.

- **Diagrama C4 de containers:** revisamos a versão inicial, adicionamos a
  fronteira do sistema, os bancos de dados e o Stripe para pagamentos. Depois
  incluímos o RabbitMQ, que replica no Core os usuários criados no Keycloak, e o
  Redis, que guarda temporariamente as mensagens do chat.

- **Modelo de dados:** o chat só encaminha mensagens e guarda metadados, sem o
  conteúdo. Cada item pertence a um usuário e pode ser pessoal ou de entrega, e
  todos contam como carga da carona. A entrega guarda endereço, dados do
  destinatário e a palavra-chave. Por fim, simplificamos o modelo para 8
  entidades.

- **Casos de uso:** Motorista é uma especialização de Cliente, já que todo
  usuário começa como cliente.

- **Plano de testes (1ª entrega):** pirâmide 70/20/10, CI no GitHub Actions,
  critérios de entrada e saída com Dead Letter Queue no RabbitMQ e 32 casos de
  teste derivados de 7 histórias de usuário.

## 4 de outubro — Divisão do trabalho e início do código

Com a documentação da primeira entrega pronta, passamos para a implementação.
Criamos a organização RAIJI-SYSTEM no GitHub e dividimos o sistema em repositórios
por serviço.

- **Pablo:** front-end como PWA em Next.js (FRONT-PWA), começando pela home e pelo
  login.

- **Fabrício:** monólito Java (AVXAE-CORE-MONOLITH), com os models e a integração
  com o Keycloak.

- **Alan:** módulo de usuários e cadastro de veículos dentro do monólito.

**Decisões:** um repositório por serviço; front em Next.js como PWA; o núcleo do
sistema em um monólito Java modular, separado do chat.

## 14 de outubro — Primeiras telas, models e gateway

Revisamos o que cada um tinha enviado. O front já tinha home com ações rápidas,
login e os fluxos de compra de passagem, envio de encomendas e caronas, além das
primeiras rotas do chat. Para a navegação não ficar pesada, o Pablo aplicou
carregamento sob demanda (lazy loading) nas páginas.

No monólito, o Fabrício subiu os models e passou o cadastro de usuários para o
Keycloak. Discutimos como expor os serviços para o front e escolhemos o Kong como
API gateway, na frente do monólito e do chat.

**Decisões:** Kong como gateway único; o Alan começa o cadastro de veículos (RF02)
com meta de 70% de cobertura de testes no módulo de usuários.

## 23 de outubro — Usuários, veículos e caronas no backend

O Alan concluiu o cadastro de veículos, com testes da API e do serviço, e atingiu
os 70% de cobertura no raiji-users. O Fabrício entregou as APIs de publicação de
caronas e de busca com filtros.

Com essa base pronta, planejamos a sprint 2 em torno das reservas, já que é nelas
que a carga entra de verdade: o passageiro precisa declarar a bagagem ao pedir a
vaga.

**Decisões:** a sprint 2 cobre o ciclo da reserva (bagagem declarada, aceite,
capacidade, cancelamento, estorno e bloqueio no horário de saída); o Alan assume a
edição do perfil e as solicitações de reserva.

## 5 de novembro — Sprint 2: reservas com bagagem e pipeline

Fechamos a sprint 2. O Fabrício entregou a declaração obrigatória de bagagem na
solicitação de vaga, o aceite ou recusa considerando essa bagagem e a trava de
capacidade de assentos e de carga (RN03/RN12). Também entraram o cancelamento com
liberação da vaga, o estorno automático pelo Stripe e o bloqueio da reserva no
horário de saída, com mudança automática de status. O fluxo de reservas ficou
coberto por um teste E2E de ponta a ponta.

Na infraestrutura, montamos o pipeline de CI/CD com deploy na AWS em dois
ambientes (dev e homolog), smoke tests em paralelo e rollback automático.

**Decisões:** o Pablo começa o serviço de mensagens (MESSAGE-SERVICE) em Fastify;
o Alan prepara o módulo de entregas (RF21, RF25 e RF30).

## 12 de novembro — Integração entre front, monólito e chat

A reunião foi sobre ligar as peças. O monólito passou a se comunicar pelo Kong, a
ouvir o Keycloak pelo RabbitMQ e a guardar arquivos no S3. O chat recebeu os
usuários do monólito pela mesma fila e a mídia também foi para o S3. No dia
seguinte, o front foi conectado ao backend: login, caronas, encomendas, empresas e
fretes.

Três mudanças de regra saíram daqui:

1. **Motorista também é passageiro.** Ajustamos todas as funcionalidades para que
   um motorista possa reservar vaga em carona de outra pessoa sem conflito.

2. **Verificação de CNH pela Infosimples.** O cadastro de motorista passa a
   consultar a CNH em um serviço externo.

3. **Caronas próximas e intenções de carona.** O Alan implementou a busca por
   proximidade e o registro de intenção, para quem quer viajar e ainda não achou
   carona; a resposta mostra a distância calculada.

**Decisões:** encomendas passam a ser tratadas como espaço de carga dentro da
carona; empresas e fretes entram no escopo; as caronas ganham mapa no front.

## 21 de novembro — Entregas, pagamentos e comunidade

O Alan apresentou o módulo de entregas: regras de negócio, histórico de status com
rastreamento, gerenciamento de fretes, aceite e recusa de encomendas e frete
exclusivo. O Pablo mostrou a gestão de status de pagamento para entregas e
caronas, o modo de teste para aprovação de motoristas, as telas de perfil, termos
de uso e privacidade, e o painel de repasses do administrador.

Discutimos como aproximar as pessoas que viajam juntas e chegamos a três funções
novas:

- **Grupo da carona no chat:** passageiros e motorista conversam no mesmo grupo,
  com notificações push pelo Firebase.

- **Cupons e recompensas:** desconto aplicado no pagamento.

- **Mural:** um quadro público onde se publicam pedidos e ofertas de entregas e de
  caronas.

**Decisões:** o Alan fecha o ciclo de confirmação da entrega (timeline, histórico
paginado e integração com a corrida); o Fabrício integra os pagamentos de entregas
ao modelo novo da develop; as conversas diretas substituem o modelo antigo de
mensagens.

## 24 de novembro — Estratégia de qualidade e observabilidade

Com as funcionalidades principais prontas, a prioridade passou a ser provar a
qualidade dos três serviços. O Fabrício conduziu a reunião e definimos uma bateria
igual para front, monólito e chat:

| Tipo de teste | Ferramenta |
|---|---|
| Unidade e cobertura | JUnit + JaCoCo (monólito), Vitest (front e chat) |
| Mutação | PIT (monólito), StrykerJS (front e chat) |
| E2E | Playwright, com vídeo dos fluxos; no front, uma por tela (45 telas) |
| Carga | Locust, com comparativo de 1 instância contra N |
| Mensageria | Locust sobre AMQP, com evidência de Dead Letter Queue |
| Regressão | Quebra controlada e análise de falhas |

Para acompanhar os resultados, montamos Prometheus e Grafana com um painel por
serviço, e uma trilha de auditoria com Loki, eventos do Keycloak e o usuário do
JWT nos logs.

**Decisões:** relatórios em HTML padronizados por tipo e serviço; pipeline de CI
com cobertura, mutação, E2E, carga e regressão rodando em paralelo, em push de
qualquer branch; DLQ no consumidor de mensagens do monólito.

## 28 de novembro — Empresas e deploy na AWS

O Pablo apresentou a gestão de empresas: painel próprio, telefone, convite de
membros por código e publicação de frete no mural. Durante os testes apareceu um
conflito na fila do chat, que foi renomeada para monolith.chat-messages.v2 em todos
os serviços.

Discutimos como colocar o sistema no ar sem estourar o Free Tier da AWS.
Escolhemos separar em três máquinas c7i-flex.large na região de Ohio (us-east-2):

- **Borda:** front e gateway.
- **Monólito:** núcleo Java, Keycloak e bancos.
- **Chat:** serviço de mensagens.

**Decisões:** antes do deploy real, uma prova local com cada serviço em uma
máquina separada; login com Google e envio de e-mails pela Resend ficam
opcionais; o deploy de testes tem modos de teste para CNH e pagamento.

## 1º de dezembro — Documentação e apresentação

Criamos o repositório Documentos para concentrar a entrega final. O Fabrício
consolidou visão do produto, requisitos e arquitetura em um único documento, e
entrega, governança e RACI em outro. Os casos de uso passaram a se chamar
requisitos funcionais (RF), e os 41 diagramas foram convertidos para Mermaid (C4,
sequência e ER), com zoom no HTML.

Fizemos várias passadas de revisão para tirar repetições e seções que não
agregavam. Registramos a execução completa dos testes dos três serviços em 01/12 e
montamos a apresentação, com um slide por tipo de teste e as métricas apuradas.

**Decisões:** retrospectivas quinzenais; o CI do front e do chat passa a subir a
stack de E2E e carga com a develop do monólito; os testes rodam no horário de
Brasília para não depender do fuso do aparelho.

## 4 de dezembro — Últimos ajustes antes da entrega

Revisamos o que ainda faltava ligar na AWS. A verificação de CNH foi ativada com
Infosimples e S3, com limite de 5 verificações por conta por dia para controlar
custo. A mídia do chat foi para um bucket S3 privado, criado já no bootstrap da
infraestrutura.

No front, três ajustes de uso:

- Anexos do chat guardados no aparelho, com a opção de apagar só dali.
- A seção "Acontecendo agora" da home passou a mostrar apenas dados reais.
- "Silenciar notificações" por aparelho, sem depender do servidor.

**Decisões:** a documentação ganha o diagrama de casos de uso em Mermaid; a versão
em produção na AWS é a que será apresentada.
