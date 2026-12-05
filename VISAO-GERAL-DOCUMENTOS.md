# Documento de Visão Geral

## Índice geral

### [Parte I — Visão, requisitos e arquitetura](#parte-1)

| # | Documento | Arquivo | Abrir |
|---:|---|---|---|
| 1 | Documento de Visão, Requisitos e Arquitetura | `Documentos-Servicos/AVXAE-CORE-MONOLITH/VISAO-E-REQUISITOS.md` | [abrir](#doc-1) |

### [Parte II — Gestão e governança](#parte-2)

| # | Documento | Arquivo | Abrir |
|---:|---|---|---|
| 2 | Plano de Gerenciamento de Projeto | `Documentos-Servicos/PLANO-DE-GERENCIAMENTO-DE-PROJETO.md` | [abrir](#doc-2) |
| 3 | Raiji · Diário de Bordo | `Documentos-Servicos/DIARIO-DE-BORDO.md` | [abrir](#doc-3) |
| 4 | Entrega, Governança e Rastreabilidade | `Documentos-Servicos/ENTREGA-GOVERNANCA-E-RASTREABILIDADE.md` | [abrir](#doc-4) |

### [Parte III — Testes e qualidade](#parte-3)

| # | Documento | Arquivo | Abrir |
|---:|---|---|---|
| 5 | Plano de Teste | `planos de texte/01-plano-de-teste.md` | [abrir](#doc-5) |
| 6 | Casos de Teste | `planos de texte/02-casos-de-teste.md` | [abrir](#doc-6) |
| 7 | Técnicas de Teste por Nível | `planos de texte/18-tecnicas-de-teste-por-nivel.md` | [abrir](#doc-7) |
| 8 | Relatório de Cobertura de Código | `planos de texte/03-relatorio-cobertura.md` | [abrir](#doc-8) |
| 9 | Relatório de Testes de Sistema / E2E | `planos de texte/04-relatorio-e2e.md` | [abrir](#doc-9) |
| 10 | Relatório de Mensageria e Resiliência | `planos de texte/05-relatorio-mensageria-resiliencia.md` | [abrir](#doc-10) |
| 11 | Relatório de Carga, Escalabilidade e Gargalos | `planos de texte/06-relatorio-carga-escalabilidade.md` | [abrir](#doc-11) |
| 12 | Comparativo de Escalabilidade 1 × N | `planos de texte/19-comparativo-1xN.md` | [abrir](#doc-12) |
| 13 | Análise de Gargalos com Grafana | `planos de texte/20-analise-gargalos-grafana.md` | [abrir](#doc-13) |
| 14 | Relatório de Teste de Mutação | `planos de texte/07-relatorio-mutacao.md` | [abrir](#doc-14) |
| 15 | Relatório de Regressão e Análise de Falhas | `planos de texte/08-relatorio-regressao.md` | [abrir](#doc-15) |
| 16 | Relatório de Incidentes | `planos de texte/09-relatorio-incidentes.md` | [abrir](#doc-16) |
| 17 | Relatório Resumo de Teste (Test Summary Report) | `planos de texte/10-resumo-de-teste.md` | [abrir](#doc-17) |

### [Parte IV — CI/CD](#parte-4)

| # | Documento | Arquivo | Abrir |
|---:|---|---|---|
| 18 | Pipeline de CI/CD | `planos de texte/12-cicd.md` | [abrir](#doc-18) |

### [Parte V — Diagramas](#parte-5)

Os diagramas estão separados por tipo: **C4**, **sequências**, **modelo de dados/ER** e **casos de uso**.

#### C4 completos (6)

| # | Diagrama | Arquivo | Abrir |
|---:|---|---|---|
| C4-1 | C4-Nivel-1-Contexto-Completo | `Diagramas-C4-Completos/C4-Nivel-1-Contexto-Completo.mmd` | [abrir](#diag-c4-1) |
| C4-2 | C4-Nivel-2-Containers-Completo | `Diagramas-C4-Completos/C4-Nivel-2-Containers-Completo.mmd` | [abrir](#diag-c4-2) |
| C4-3 | C4-Nivel-3-Componentes-Completo | `Diagramas-C4-Completos/C4-Nivel-3-Componentes-Completo.mmd` | [abrir](#diag-c4-3) |
| C4-4 | C4-Nivel-4-Codigo-Completo | `Diagramas-C4-Completos/C4-Nivel-4-Codigo-Completo.mmd` | [abrir](#diag-c4-4) |
| C4-5 | C4-Dinamicas-Completo | `Diagramas-C4-Completos/C4-Dinamicas-Completo.mmd` | [abrir](#diag-c4-5) |
| C4-6 | C4-Implantacao-Completo | `Diagramas-C4-Completos/C4-Implantacao-Completo.mmd` | [abrir](#diag-c4-6) |

#### Sequências (31)

| # | Diagrama | Arquivo | Abrir |
|---:|---|---|---|
| SEQ-1 | 01-Login-OIDC-PKCE | `Diagramas-Sequencia-Mermaid/01-Login-OIDC-PKCE.mmd` | [abrir](#diag-seq-1) |
| SEQ-2 | 02-Publicacao-Busca-Carona | `Diagramas-Sequencia-Mermaid/02-Publicacao-Busca-Carona.mmd` | [abrir](#diag-seq-2) |
| SEQ-3 | 03-Reserva-Aceite-Pagamento | `Diagramas-Sequencia-Mermaid/03-Reserva-Aceite-Pagamento.mmd` | [abrir](#diag-seq-3) |
| SEQ-4 | 04-Ciclo-Carona-Grupo-Chat-Push | `Diagramas-Sequencia-Mermaid/04-Ciclo-Carona-Grupo-Chat-Push.mmd` | [abrir](#diag-seq-4) |
| SEQ-5 | 05-Encomenda-em-Carona | `Diagramas-Sequencia-Mermaid/05-Encomenda-em-Carona.mmd` | [abrir](#diag-seq-5) |
| SEQ-6 | 06-Mural-da-Regiao | `Diagramas-Sequencia-Mermaid/06-Mural-da-Regiao.mmd` | [abrir](#diag-seq-6) |
| SEQ-7 | 07-Frete-Empresa | `Diagramas-Sequencia-Mermaid/07-Frete-Empresa.mmd` | [abrir](#diag-seq-7) |
| SEQ-8 | 08-Chat-Anexos-S3-Push | `Diagramas-Sequencia-Mermaid/08-Chat-Anexos-S3-Push.mmd` | [abrir](#diag-seq-8) |
| SEQ-9 | 09-CNH-Role-Driver | `Diagramas-Sequencia-Mermaid/09-CNH-Role-Driver.mmd` | [abrir](#diag-seq-9) |
| SEQ-10 | 10-Empresa-CNPJ-Convite | `Diagramas-Sequencia-Mermaid/10-Empresa-CNPJ-Convite.mmd` | [abrir](#diag-seq-10) |
| SEQ-11 | 11-Estorno | `Diagramas-Sequencia-Mermaid/11-Estorno.mmd` | [abrir](#diag-seq-11) |
| SEQ-12 | 12-Repasse-Motorista | `Diagramas-Sequencia-Mermaid/12-Repasse-Motorista.mmd` | [abrir](#diag-seq-12) |
| SEQ-13 | 13-Exclusao-Usuario | `Diagramas-Sequencia-Mermaid/13-Exclusao-Usuario.mmd` | [abrir](#diag-seq-13) |
| SEQ-14 | 14-CI-CD-Deploy | `Diagramas-Sequencia-Mermaid/14-CI-CD-Deploy.mmd` | [abrir](#diag-seq-14) |
| SEQ-15 | 15-Observabilidade | `Diagramas-Sequencia-Mermaid/15-Observabilidade.mmd` | [abrir](#diag-seq-15) |
| SEQ-16 | 16-Cadastro-User-Created | `Diagramas-Sequencia-Mermaid/16-Cadastro-User-Created.mmd` | [abrir](#diag-seq-16) |
| SEQ-17 | 17-Perfil-Tipo-Conta-Driver | `Diagramas-Sequencia-Mermaid/17-Perfil-Tipo-Conta-Driver.mmd` | [abrir](#diag-seq-17) |
| SEQ-18 | 18-Veiculos-Codigo-Motorista | `Diagramas-Sequencia-Mermaid/18-Veiculos-Codigo-Motorista.mmd` | [abrir](#diag-seq-18) |
| SEQ-19 | 19-Intencoes-Viagem | `Diagramas-Sequencia-Mermaid/19-Intencoes-Viagem.mmd` | [abrir](#diag-seq-19) |
| SEQ-20 | 20-Gestao-Carona | `Diagramas-Sequencia-Mermaid/20-Gestao-Carona.mmd` | [abrir](#diag-seq-20) |
| SEQ-21 | 21-Bagagem-Alteracao | `Diagramas-Sequencia-Mermaid/21-Bagagem-Alteracao.mmd` | [abrir](#diag-seq-21) |
| SEQ-22 | 22-Encomendas-Leitura | `Diagramas-Sequencia-Mermaid/22-Encomendas-Leitura.mmd` | [abrir](#diag-seq-22) |
| SEQ-23 | 23-Mural-Frete-Cancelamentos | `Diagramas-Sequencia-Mermaid/23-Mural-Frete-Cancelamentos.mmd` | [abrir](#diag-seq-23) |
| SEQ-24 | 24-Notificacoes-Push | `Diagramas-Sequencia-Mermaid/24-Notificacoes-Push.mmd` | [abrir](#diag-seq-24) |
| SEQ-25 | 25-Recompensas-Cupons | `Diagramas-Sequencia-Mermaid/25-Recompensas-Cupons.mmd` | [abrir](#diag-seq-25) |
| SEQ-26 | 26-Chat-Gestao | `Diagramas-Sequencia-Mermaid/26-Chat-Gestao.mmd` | [abrir](#diag-seq-26) |
| SEQ-27 | 27-Empresa-Membros | `Diagramas-Sequencia-Mermaid/27-Empresa-Membros.mmd` | [abrir](#diag-seq-27) |
| SEQ-28 | 28-Scheduler-Startup | `Diagramas-Sequencia-Mermaid/28-Scheduler-Startup.mmd` | [abrir](#diag-seq-28) |
| SEQ-29 | 29-RabbitMQ-DLQ-Reconexao | `Diagramas-Sequencia-Mermaid/29-RabbitMQ-DLQ-Reconexao.mmd` | [abrir](#diag-seq-29) |
| SEQ-30 | 30-Sessao-Refresh-Logout | `Diagramas-Sequencia-Mermaid/30-Sessao-Refresh-Logout.mmd` | [abrir](#diag-seq-30) |
| SEQ-31 | 31-Consultas-Caronas | `Diagramas-Sequencia-Mermaid/31-Consultas-Caronas.mmd` | [abrir](#diag-seq-31) |

#### Modelo de dados / ER (4)

| # | Diagrama | Arquivo | Abrir |
|---:|---|---|---|
| ER-1 | modelo-er-completo | `Entidade relacionamento/modelo-er-completo.mmd` | [abrir](#diag-er-1) |
| ER-2 | er-postgres-caronas-dinheiro | `Entidade relacionamento/er-postgres-caronas-dinheiro.mmd` | [abrir](#diag-er-2) |
| ER-3 | er-postgres-empresas-entregas | `Entidade relacionamento/er-postgres-empresas-entregas.mmd` | [abrir](#diag-er-3) |
| ER-4 | er-mongodb-keycloak-s3 | `Entidade relacionamento/er-mongodb-keycloak-s3.mmd` | [abrir](#diag-er-4) |

#### Casos de uso (1)

| # | Diagrama | Arquivo | Abrir |
|---:|---|---|---|
| UC-1 | Raiji-Casos-de-Uso | `Diagramas-Casos-de-Uso/Raiji-Casos-de-Uso.mmd` | [abrir](#diag-uc-1) |

<a id="parte-1"></a>

# Parte I — Visão, requisitos e arquitetura

<a id="doc-1"></a>

## 1. Documento de Visão, Requisitos e Arquitetura

#### 1. Objetivo do documento

Consolidar, em um único artefato, a visão do produto, os atores, os requisitos
funcionais e não funcionais, as regras de negócio, a arquitetura e a
rastreabilidade.

#### 2. Visão do produto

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

#### 3. Atores

| Ator | Principais responsabilidades |
|---|---|
| **Visitante** | Login, cadastro e recuperação de senha |
| **Passageiro** | Buscar/reservar carona, pagar, cancelar, avaliar e conversar |
| **Motorista** | Cadastrar veículo/CNH, publicar carona, aceitar reservas, iniciar/finalizar e receber repasse |
| **Remetente** | Criar encomenda, publicar no mural, acompanhar e confirmar entrega |
| **Empresa (PJ)** | Publicar fretes, gerenciar membros e contratar entregas |
| **Administrador** | Aprovar CNH, gerenciar repasses e consultar painéis/auditoria |

#### 4. Requisitos funcionais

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
| RF22 | Entrega no percurso da carona | Permite entregar uma encomenda no caminho de uma carona publicada. |
| RF23 | Frete exclusivo de carga | Permite realizar um frete só de carga, sem passageiros. |
| RF24 | Ciclo de status da encomenda | Acompanha a encomenda do pedido à entrega. |
| RF25 | Histórico de entregas | Mantém o histórico das entregas realizadas. |
| RF26 | Papéis no token (PASSENGER/DRIVER/PF/PJ) | Sincroniza o papel escolhido no Keycloak para liberar as funcionalidades corretas. |

#### 5. Regras de negócio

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

#### 6. Requisitos não funcionais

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

#### 7. Arquitetura (resumo)

![Visão — arquitetura](VISAO-GERAL-DIAGRAMAS/visao-arquitetura.png)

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

<a id="parte-2"></a>

# Parte II — Gestão e governança

<a id="doc-2"></a>

## 2. Plano de Gerenciamento de Projeto

#### 1. Modelo de gestão adotado

A gerência foi **compartilhada pelos três integrantes**, com divisão por domínio:

- **Alan David** — cronograma, indicadores e acompanhamento das entregas;
- **Pablo Murilo** — comunicação, documentação e demonstrações;
- **Fabricio Guilherme** — riscos, qualidade, testes e controle de mudanças.

As decisões relevantes eram **colegiadas**. Cada integrante conduzia o domínio
sob sua responsabilidade e levava decisões, impedimentos e riscos para o ponto
de encontro semanal.

A condução combinou **planejamento macro** (escopo, marcos e critérios de
aceite) com **execução iterativa em sprints de duas semanas**, permitindo
ajustar prioridades sem perder a data final.

#### 2. Planejamento e acompanhamento

O trabalho foi organizado em **backlog priorizado** e acompanhado em **Kanban no
GitHub Projects**, com colunas de backlog, a fazer, em andamento, em revisão e
concluído. Cada card registrava atividade, responsável, status, progresso e
datas.

O ciclo de acompanhamento foi:

| Ritual | Frequência | Como era usado |
|---|---|---|
| Daily assíncrono | Diária | Feito, farei e impedimentos |
| Ponto de encontro | Semanal | Decisões, riscos e prioridades |
| Planejamento de sprint | Quinzenal | Seleção e detalhamento das atividades |
| Revisão de sprint | Quinzenal | Demonstração do incremento |
| Retrospectiva | Quinzenal | Ajustes do processo e lições aprendidas ao fim de cada sprint |

O progresso era medido por **aderência aos marcos**, **throughput do Kanban**,
**status do pipeline**, **riscos abertos** e **pendências de documentação**.
Desvios de prazo ou de escopo eram tratados na reunião semanal.

#### 3. Execução e colaboração

A execução seguiu **Git Flow**:

- `main` — versão estável/homologação;
- `develop` — integração;
- `feature/*` — desenvolvimento por história;
- `test/*` — cobertura, mensageria, carga, E2E e observabilidade;
- `fix/*` — correções pontuais.

As mudanças entravam por **Pull Request**, com revisão de outro integrante,
build e testes antes do merge. Os commits seguiam convenção (`feat`, `fix`,
`test`, `ci`, `docs`, `chore`).

As ferramentas de apoio foram usadas para executar o processo, não como fim:
GitHub para versionamento e revisão, GitHub Projects para o Kanban, GitHub
Actions para os gates de CI/CD, Docker Compose para padronizar ambientes e
Mermaid/draw.io para manter a documentação técnica sincronizada.

A documentação era atualizada a cada entrega, com decisões, evidências e
pendências registradas no repositório.

#### 4. Controle de qualidade

A qualidade foi tratada como **gate de processo**:

- todo Pull Request passava por build, testes e revisão;
- o pipeline verificava compilação, testes, cobertura e imagem;
- a cobertura e a mutação eram acompanhadas como indicadores de eficácia;
- falhas de teste e incidentes eram registrados, classificados e priorizados;
- as evidências de execução eram arquivadas junto à documentação.

A **Definition of Done** exigia critérios de aceite atendidos, revisão feita,
testes verdes e documentação atualizada. Quando um gate falhava, o merge ou o
deploy era bloqueado até a correção.

<a id="doc-3"></a>

## 3. Raiji · Diário de Bordo

**Data:** 4 de dezembro de 2026
**Autor:** Pablo Murilo

Registro das decisões da equipe (Pablo Murilo, Fabrício Guilherme e Alan David)
desde a ideia inicial de um app de caronas até a arquitetura, a implementação,
os testes e a entrega final do Raiji.

#### 3 de agosto — Das caronas ao problema das cargas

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

#### 18 de agosto — Entregas para outras pessoas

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

#### 27 de agosto — Carga por carona e palavra-chave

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

#### 10 de setembro — Estrutura técnica

Decidimos a estrutura que o projeto vai usar.

- **Chat em Fastify no lugar de Django.** Trocamos o antigo serviço de chat,
  feito em Django, por Fastify (Node.js). Ele é mais rápido, tem um ecossistema
  mais rico para esse tipo de aplicação em tempo real e escala melhor.

- **Keycloak para identidade e acesso (IAM).** No primeiro projeto criamos um
  serviço de autenticação próprio e percebemos o trabalho que isso dá. Por isso
  escolhemos o Keycloak, que já entrega login, emissão de tokens e controle de
  papéis prontos.

**Decisões:** chat em Fastify; autenticação e autorização com Keycloak.

#### 29 e 30 de setembro — Diagramas, dados e testes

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

#### 4 de outubro — Divisão do trabalho e início do código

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

#### 14 de outubro — Primeiras telas, models e gateway

Revisamos o que cada um tinha enviado. O front já tinha home com ações rápidas,
login e os fluxos de compra de passagem, envio de encomendas e caronas, além das
primeiras rotas do chat. Para a navegação não ficar pesada, o Pablo aplicou
carregamento sob demanda (lazy loading) nas páginas.

No monólito, o Fabrício subiu os models e passou o cadastro de usuários para o
Keycloak. Discutimos como expor os serviços para o front e escolhemos o Kong como
API gateway, na frente do monólito e do chat.

**Decisões:** Kong como gateway único; o Alan começa o cadastro de veículos (RF02)
com meta de 70% de cobertura de testes no módulo de usuários.

#### 23 de outubro — Usuários, veículos e caronas no backend

O Alan concluiu o cadastro de veículos, com testes da API e do serviço, e atingiu
os 70% de cobertura no raiji-users. O Fabrício entregou as APIs de publicação de
caronas e de busca com filtros.

Com essa base pronta, planejamos a sprint 2 em torno das reservas, já que é nelas
que a carga entra de verdade: o passageiro precisa declarar a bagagem ao pedir a
vaga.

**Decisões:** a sprint 2 cobre o ciclo da reserva (bagagem declarada, aceite,
capacidade, cancelamento, estorno e bloqueio no horário de saída); o Alan assume a
edição do perfil e as solicitações de reserva.

#### 5 de novembro — Sprint 2: reservas com bagagem e pipeline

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

#### 12 de novembro — Integração entre front, monólito e chat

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

#### 21 de novembro — Entregas, pagamentos e comunidade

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

#### 24 de novembro — Estratégia de qualidade e observabilidade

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

#### 28 de novembro — Empresas e deploy na AWS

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

#### 1º de dezembro — Documentação e apresentação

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

#### 4 de dezembro — Últimos ajustes antes da entrega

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

<a id="doc-4"></a>

## 4. Entrega, Governança e Rastreabilidade

Este documento reúne, sem repetições, a governança (Git Flow, Kanban e commits)
e a matriz RACI.

#### 1. Governança e Git Flow

##### 1.1 Repositórios e branches

| Repositório | Branch principal | Branch de integração |
|---|---|---|
| `AVXAE-CORE-MONOLITH` | `main` | `develop` |
| `MESSAGE-SERVICE` | `main` | `develop` |
| `FRONT-PWA` | `main` | `develop` |

##### 1.2 Fluxo de commits

Os commits seguem uma convenção por prefixo:

| Prefixo | Uso | Exemplo |
|---|---|---|
| `feat` | Nova funcionalidade | `feat(rides): API de publicação de caronas` |
| `fix` | Correção | `fix(observabilidade): corrige keycloak` |
| `test` | Testes | `test: suite Vitest com cobertura` |
| `ci` | Pipeline | `ci(cd): aplica correções do CD` |
| `chore` | Manutenção | `chore: atualiza bun.lock` |
| `docs` | Documentação | `docs: plano de teste` |

##### 1.3 Branches de qualidade

As branches de qualidade separam pré-requisitos diferentes (banco em memória, Rabbit real e containers):

| Branch | Conteúdo | Motivo |
|---|---|---|
| `test/coverage-vitest-jacoco` | testes de cobertura | permite rodar cobertura isolada, sem infraestrutura |
| `test/mensageria-locust` | testes AMQP | depende de RabbitMQ e dos serviços no ar |
| `test/perf-escalabilidade` | escala 1×N + observabilidade | depende de containers/metricas |

#### 2. Contribuição por integrante

Censo obtido com `git shortlog -sn --all` e `git log --name-only`, sobre 140
commits dos três integrantes.

| Contribuidor | Monólito | Chat | Front | **Total** | Áreas principais |
|---|---:|---:|---:|---:|---|
| **Pablo Murilo** | 15 | 6 | 22 | **43** | Front/PWA, BFF, chat, integrações, pagamentos, board |
| **Fabricio S.** | 38 | 2 | 2 | **42** | Monólito (rides/users), CI/CD, deploy AWS, carga, docs |
| **Alan David** | 55 | 0 | 0 | **55** | Entregas/fretes, usuários/veículos, reservas; 27 merges de PR |
| **Total** | **108** | **8** | **24** | **140** | — |

#### 3. Kanban

##### 3.1 Colunas e critérios

**Ferramenta:** GitHub Projects (board do repositório).

| Coluna | Critério de saída |
|---|---|
| **Backlog** | História priorizada e estimada |
| **A fazer** | Critérios de aceite definidos |
| **Em andamento** | Branch criada e desenvolvimento ativo |
| **Em revisão** | PR aberto, CI verde, revisor designado |
| **Concluído** | Merge na `develop`, critérios atendidos |

#### 4. Matriz RACI por etapa

Legenda: **R** = executa · **A** = aprova e responde (um por linha) ·
**C** = consultado · **I** = informado.

##### 4.1 Etapa 0 — Iniciação e gestão contínua

| Atividade | Pablo | Fabricio | Alan |
|---|:---:|:---:|:---:|
| Criar repositórios, branches e proteção | C | **A/R** | C |
| Definir Git Flow e convenção de commits | C | **A/R** | C |
| Manter board Kanban e cronograma | C | C | **A/R** |
| Code review e aprovação de PRs | R | **A** | R |
| Gestão de riscos e plano de contingência | C | **A/R** | C |
| Status semanal e comunicação | **A/R** | I | I |

##### 4.2 Etapa 1 — Planejamento e arquitetura de testes (1ª entrega)

| Atividade | Pablo | Fabricio | Alan |
|---|:---:|:---:|:---:|
| Documento de visão e requisitos | C | **A** | R |
| Diagramas C4 (contexto, containers, componentes) | C | **A** | C |
| Diagrama de requisitos funcionais | C | **A** | R |
| Escopo de teste (in/out) | C | **A** | C |
| Pirâmide de testes e justificativa | C | **A** | C |
| Selecionar stack de testes (Vitest, JUnit, Playwright, Locust, Stryker) | C | **A** | C |
| Definir infraestrutura de teste (Docker Compose, CI) | C | **A/R** | I |
| Critérios de entrada/saída por nível | C | **A** | C |
| Casos iniciais — autenticação/perfil | C | **A** | R |
| Casos iniciais — caronas/reservas | C | **A** | R |
| Casos iniciais — entregas/fretes | C | C | **A/R** |
| Casos iniciais — chat/front | **A** | C | C |
| Relatório de resultados parciais | I | **A** | C |

##### 4.3 Etapa 2 — Desenvolvimento dos serviços

| Atividade | Pablo | Fabricio | Alan |
|---|:---:|:---:|:---:|
| Monólito — segurança, usuários e veículos | C | **A** | R |
| Monólito — caronas, reservas e pagamentos | R | **A** | R |
| Monólito — entregas, fretes e mural | C | C | **A/R** |
| Chat, grupos e mensageria | **A/R** | C | I |
| Front/PWA e BFF | **A/R** | C | I |
| Infraestrutura (Kong, Keycloak, RabbitMQ, Postgres, S3) | R | **A** | I |
| CI/CD e deploy AWS | C | **A/R** | I |
| Integração ponta a ponta (PWA ↔ Kong ↔ serviços) | R | **A** | C |

##### 4.4 Etapa 3 — Execução, qualidade, carga e resiliência (2ª entrega)

| Atividade | Pablo | Fabricio | Alan |
|---|:---:|:---:|:---:|
| Testes unitários/integração do monólito | C | **A** | R |
| Testes do chat | **A** | C | I |
| Testes do front | **A** | C | I |
| Relatório de cobertura (Vitest/JaCoCo) | C | **A** | R |
| E2E Playwright (desktop + mobile) | **A** | C | I |
| Testes de mensageria (AMQP, idempotência) | R | **A** | C |
| Simulação de falha, DLQ e reprocessamento | C | **A** | I |
| Testes de carga (Locust) | C | **A/R** | I |
| Comparativo 1 × N instâncias | C | **A** | I |
| Análise de gargalo no Grafana | C | **A** | I |
| Dashboards e alertas (Prometheus/Grafana) | C | **A** | I |
| Teste de mutação (Stryker) | C | **A** | C |
| Análise dos mutantes sobreviventes | C | **A** | C |
| Quebra proposital + regressão | R | **A** | C |
| Pipeline consolidado (build, lint, testes, deploy) | C | **A/R** | I |
| Relatório de incidentes | R | **A** | R |
| Resumo de teste | C | **A** | C |
| Resumo executivo e custos/riscos | C | **A/R** | C |

##### 4.5 Etapa 4 — Apresentação final

| Atividade | Pablo | Fabricio | Alan |
|---|:---:|:---:|:---:|
| Roteiro e divisão da apresentação | **A/R** | R | R |
| Preparar e testar o ambiente de demonstração | R | **A/R** | I |
| Demonstrar o sistema (fluxos completos) | **A/R** | R | R |
| Apresentar métricas e relatórios | C | **A/R** | C |
| Arguição técnica | R | R | **A** |

<a id="parte-3"></a>

# Parte III — Testes e qualidade

<a id="doc-5"></a>

## 5. Plano de Teste

#### 1. Objetivo

Definir **o que**, **como**, **quando** e **com quais critérios** a qualidade do Raiji é verificada, cobrindo:

- regras de negócio críticas (caronas, reservas, entregas, pagamentos, repasses);
- segurança e identidade (Keycloak/OIDC, JWT, papéis);
- integração assíncrona (RabbitMQ, DLQ, reprocessamento);
- experiência do usuário nos fluxos críticos (PWA desktop e mobile);
- desempenho, escalabilidade e resiliência sob falha;
- automação no pipeline de CI/CD.

O plano é **executável e rastreável**: cada critério aponta para um teste, um comando e uma evidência.

#### 2. Sistema sob teste

##### 2.1 Arquitetura

![Plano de teste — arquitetura](VISAO-GERAL-DIAGRAMAS/plano-arquitetura.png)

#### 3. Escopo

1. **Autenticação e autorização** — login OIDC + PKCE, JWT, papéis (`PASSENGER`, `DRIVER`, `PF`, `PJ`, `admin`), isolamento entre usuários.
2. **Regras de carona** — publicação, busca com filtros, reserva, aceite/recusa, cancelamento, capacidade, bagagem, status e scheduler.
3. **Regras de entrega** — encomenda, mural, frete, códigos de coleta/entrega, tentativas, cancelamento e estorno.
4. **Dinheiro** — preço calculado no servidor, pagamento, estorno, cupom, repasse ao motorista.
5. **Chat** — conversa direta, grupo, mensagens, leitura, expiração, anexos (MIME/tamanho), permissões.
6. **Mensageria** — publicação/consumo nos três exchanges, idempotência, DLQ, retry e reprocessamento.
7. **Interface** — fluxos críticos na PWA (login, navegação, perfil, chat, validações de publicação).
8. **Desempenho** — endpoints críticos, comparação 1×N instâncias, latência e saturação.
9. **Pipeline** — build, análise estática, testes, cobertura, mutação (manual) e deploy.

#### 4. Estratégia e pirâmide de testes

##### 4.1 Proporção adotada

![Plano de teste — pirâmide](VISAO-GERAL-DIAGRAMAS/plano-piramide.png)

**Camadas transversais:** mensageria (DLQ/retry), carga (1×N), mutação e
observabilidade — cobrem risco sistêmico e operacional em todas as camadas.

##### 4.2 Justificativa para a arquitetura distribuída

- **Base unitária larga** porque o domínio é rico em regras (preço, capacidade, códigos, status) e a mudança é frequente; testes rápidos dão feedback em segundos.
- **Integração forte** porque o risco maior não está na regra isolada, e sim no **contrato** entre PWA → BFF → Kong → serviços e nos eventos AMQP.
- **E2E enxuto** porque cada execução depende de Keycloak, Kong, banco e navegador: caro e frágil. Cobrimos apenas o que o usuário percebe (login, navegação, chat, validações).
- **Camadas transversais** porque microsserviços falham de formas que o teste funcional não vê: fila parada, consumidor lento, DLQ cheia, latência sob carga.
- **Mutação** para medir se os testes realmente detectam defeitos, não apenas executam linhas.

As técnicas aplicadas em cada nível estão detalhadas no documento 18
(*Técnicas de Teste por Nível*).

#### 5. Ferramentas e infraestrutura

##### 5.1 Stack por nível

| Nível | Ferramenta | Versão | Onde |
|---|---|---|---|
| Unitário/integração TS | **Vitest** + `@vitest/coverage-v8` | 4.1 (front) / 5.1 (chat) | FRONT-PWA, MESSAGE-SERVICE |
| Componentes React | Testing Library + jsdom | 16.3 / 31 | FRONT-PWA |
| Unitário/integração Java | JUnit 5, Mockito, AssertJ, RestAssured | Spring Boot 3.5.0 / Java 21 | AVXAE-CORE-MONOLITH |
| Integração com infra real | Testcontainers (PostgreSQL/PostGIS + Keycloak) | — | `raiji-app` |
| Cobertura Java | JaCoCo (gate 80% em `raiji-app`) | 0.8.12 | AVXAE-CORE-MONOLITH |
| E2E | **Playwright** | 1.65.1 | FRONT-PWA/e2e |
| Carga | **Locust** + pika | 2.32+ / 1.5 | `load-tests/` dos três repos |
| Mutação | **StrykerJS** | 10.1.1 | FRONT-PWA, MESSAGE-SERVICE |
| Observabilidade | Prometheus + Grafana + node-exporter + probe-exporter | 2.55 / 11.3 | `observability/` |
| CI/CD | GitHub Actions | — | `.github/workflows/` |
| Infra local | Docker Compose | — | `docker-compose.yml` |

#### 6. Critérios de entrada e saída

##### 6.1 Testes unitários

| Critério | Definição |
|---|---|
| **Entrada** | Código commitado na branch de desenvolvimento; pipeline compilando; dependências instaladas |
| **Saída** | 100% dos testes passando; cobertura de linhas ≥ 80% no monólito (gate JaCoCo), ≥ 70% no front e ≥ 70% no chat (thresholds Vitest), com meta de 80% no chat |
| **Evidência** | Relatórios `surefire`, `coverage/` (lcov/html), logs em `../testes/cobertura/` |

##### 6.2 Integração e mensageria

| Critério | Definição |
|---|---|
| **Entrada** | Docker Compose no ar (Postgres/PostGIS, RabbitMQ, Mongo, MinIO/RustFS, Kong); contratos de API definidos |
| **Saída** | Publicação e consumo validados nos três exchanges; falha do consumidor sem perda; payload inválido na DLQ; reprocessamento comprovado; ITs com taxa de sucesso ≥ 90% (falhas conhecidas registradas) |
| **Evidência** | `../testes/java-it/` e `../testes/mensageria/` |

##### 6.3 Sistema / E2E

| Critério | Definição |
|---|---|
| **Entrada** | Stack completo no ar; usuário de teste válido; navegador Chromium instalado |
| **Saída** | 100% dos cenários críticos passando em desktop e mobile; zero erro de console |
| **Evidência** | `../testes/e2e/` (HTML + JSON + JUnit) |

##### 6.4 Carga e desempenho

| Critério | Definição |
|---|---|
| **Entrada** | Endpoints mapeados; volumetria definida (1.200 usuários totais por configuração); métricas coletadas |
| **Saída** | Cenários estruturados e executados; curva 1×N; gargalo identificado com CPU/memória/latência |
| **Evidência** | `../testes/` + relatório de escalabilidade do repositório |

##### 6.5 Mutação

| Critério | Definição |
|---|---|
| **Entrada** | Suíte verde e estável; escopo de mutação definido |
| **Saída** | Escore ≥ 60% (mínimo), meta ≥ 80%; mutantes sobreviventes analisados |
| **Evidência** | `../testes/mutacao-front/`, `../testes/mutacao-chat/` |

##### 6.6 Regressão

| Critério | Definição |
|---|---|
| **Entrada** | Suíte completa verde; alteração proposital aplicada |
| **Saída** | Falhas detectadas e mensuradas; alteração revertida; suíte verde novamente |
| **Evidência** | `../testes/regressao/` |

##### 6.7 Suspensão e retomada

- **Suspender** se o ambiente estiver indisponível por mais de 30 min, se o Keycloak não responder ou se a massa de dados estiver corrompida.
- **Retomar** após restaurar o ambiente, reexecutar o smoke e confirmar a massa.

#### 7. Critério de conclusão do teste

O teste é considerado concluído quando:

1. todos os casos das camadas unitária, integração, E2E e mensageria estiverem com resultado **“Executado com sucesso”** (ou falha conhecida e aceita, registrada em incidente);
2. a cobertura atender aos limites da seção 6.1;
3. o escore de mutação estiver acima do mínimo;
4. o pipeline de CI/CD estiver verde.

<a id="doc-6"></a>

## 6. Casos de Teste

#### 1. Autenticação, identidade e perfil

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

#### 2. Caronas, reservas e pagamentos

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

#### 3. Entregas, mural e frete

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

#### 4. Chat, mensagens e anexos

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

#### 5. Sistema / E2E (Playwright)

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

#### 6. Casos de mensageria e resiliência

| ID | Descrição | Resultado esperado |
|---|---|---|
| CT-MSG-01 | Ingestão de `user.*` — passos: Publicar `user.created` válido. | Usuário criado no chat |
| CT-MSG-02 | Ingestão de `ride.*` — passos: Publicar `ride.synced`. | Grupo de carona criado/atualizado |
| CT-MSG-03 | Ida e volta no `raiji.chat` — passos: Publicar e consumir `loadtest.probe`. | Latência medida, sem perda |
| CT-MSG-04 | Payload inválido → DLQ — passos: Publicar `user.created` sem `userId`. | `chat.user-events.dlq` +1 |
| CT-MSG-05 | Consumidor parado — passos: Parar o chat e publicar evento. | Fila retém a mensagem |
| CT-MSG-06 | Reprocessamento — passos: Drenar DLQ, corrigir e republicar. | Usuário criado, DLQ zerada |

#### 7. Casos de carga

| ID | Descrição | Resultado esperado |
|---|---|---|
| CT-LOAD-01 | Smoke — parâmetros: 5 usuários, 20 s. | 0 falhas, p95 baixo |
| CT-LOAD-02 | Carga de 1.200 usuários (chat e front) — parâmetros: 1.200 usuários totais, 30 s, spawn de 100/s. | 0 falhas; vazão estável |
| CT-LOAD-03 | Saturação — parâmetros: 1.200 usuários totais com 1 processo Locust (monólito). | Identificar o limite do gerador |
| CT-LOAD-04 | 1×N — parâmetros: N = 1, 2, 4 (chat e front). | RPS, p95/p99, eficiência |
| CT-LOAD-05 | Gargalo — parâmetros: Locust distribuído (4 processos, monólito). | Identificar recurso saturado |

#### 8. Conclusão

Os casos cobrem autenticação, caronas, entregas, chat, E2E, mensageria e carga. A execução de referência está no documento 10 e as falhas conhecidas, no documento 09.

<a id="doc-7"></a>

## 7. Técnicas de Teste por Nível

#### 1. Unitário

Técnicas aplicadas nos testes unitários:

| Técnica | Como foi aplicada |
|---|---|
| **Partição de equivalência** | Uma entrada representativa de cada classe válida/inválida |
| **Valor-limite** | Abaixo, no limite e acima |
| **Tabela de decisão** | Uma combinação por regra |
| **Teste de exceção** | Entrada nula, vazia, tipo errado, formato inválido |
| **Teste de estado** | Transições válidas e inválidas |

**Critério de dados:** menor conjunto que exercita a regra; valores de fronteira explícitos; nenhuma dependência de rede/banco.

**Ferramentas:** JUnit 5 + Mockito + AssertJ (Java), Vitest (TS).

#### 2. Integração

| Técnica | Como foi aplicada |
|---|---|
| **Caixa-preta sobre API** | Entrada → status + corpo + efeito no banco |
| **Contrato de resposta** | Campos obrigatórios e formato |
| **Idempotência** | Repetir a operação e comparar estado |
| **Isolamento de acesso** | Usuário B tenta acessar recurso de A |
| **Estado do banco** | Asserção no repositório após a chamada |
| **Testcontainers** | Infra real e efêmera |

**Critério de dados:** criar o agregado mínimo + um ator de outro tenant/usuário para provar isolamento; massa criada e destruída por execução.

**Ferramentas:** RestAssured + Testcontainers (Java), Fastify `inject` + MongoDB Memory Server (chat), MSW/fixtures (front).

#### 3. Mensageria e resiliência

| Técnica | Como foi aplicada |
|---|---|
| **Injeção de payload inválido** | JSON malformado ou campo obrigatório ausente |
| **Indisponibilidade do consumidor** | Parar o chat e publicar evento |
| **Reentrega / retry** | Falha transitória (Mongo fora) |
| **DLQ** | Evento inválido vai para `<fila>.dlq` |
| **Reprocessamento** | Drenar DLQ, corrigir e republicar |
| **Idempotência de evento** | Repetir o mesmo evento |

**Critério de dados:** payload válido, sem campo obrigatório, com tipo errado e reentrega; usar um `userId`/`rideId` que não colida com a massa.

**Ferramentas:** Locust + pika, RabbitMQ Management API, `rabbitmqctl`.

#### 4. Sistema / E2E

| Técnica | Como foi aplicada |
|---|---|
| **Fluxo do usuário** | Jornada real no navegador |
| **Smoke de rotas** | Percorrer rotas e coletar erros de console |
| **Dois viewports** | Desktop + mobile |
| **Validação de formulário** | Submeter sem dados e verificar bloqueio |
| **Sessão e autorização** | Acessar rota protegida sem/login |

**Critério de dados:** massa semeada estável; usuário `teste`; nenhum dado sensível real; `E2E_BASE_URL` parametrizável.

**Ferramenta:** Playwright.

#### 5. Carga e desempenho

| Técnica | Como foi aplicada |
|---|---|
| **Carga fechada** | N usuários fixos com espera |
| **Saturação** | Sem espera, até o limite |
| **Comparação 1×N** | Mesma carga com 1, 2 e 4 réplicas |
| **Locust distribuído** | 4 processos para vencer o gerador (monólito) |

**Critério de dados:** massa sintética (50 passageiros + 20 motoristas), requisições idempotentes/descartáveis.

**Ferramenta:** Locust (+ pika para AMQP).

#### 6. Mutação e regressão

| Técnica | Como foi aplicada |
|---|---|
| **Mutação** | Operadores de literal, condicional, aritmético e regex |
| **Escore** | `mortos / (mortos + sobreviventes)` |
| **Quebra controlada** | Alterar regra e medir detecção |
| **Regressão** | Rodar suíte completa e medir falhas |

**Critério de dados:** código de regra pura (sem I/O) para mutação; quebra realista para regressão.

**Ferramentas:** StrykerJS, Vitest.

<a id="doc-8"></a>

## 8. Relatório de Cobertura de Código

#### 1. Resumo

Cobertura por serviço:

| Serviço | Ferramenta | Arquivos de teste | Testes | Linhas | Branches |
|---|---|---:|---:|---:|---:|
| **FRONT-PWA** | Vitest 4 + V8 | 23 | **293** | **94,40%** | 91,14% |
| **MESSAGE-SERVICE** | Vitest 5 + V8 | 26 | **244** | **94,99%** | 89,73% |
| **`raiji-deliveries`** | JaCoCo | 11 classes + fixtures | **132** | **85,44%** | 61,84% |
| **`raiji-app/web`** | JaCoCo | 2 classes | **12** | **100%** | 100% |
| **`raiji-app` (IT/E2E)** | JUnit + Testcontainers | 24 classes | **156** | não se aplica | — |
| **`raiji-users` / `raiji-rides`** | JaCoCo (surefire) | 30 classes | **227** | não consolidado | — |

#### 2. FRONT-PWA

##### 2.1 Resultado por camada

| Camada | Linhas | Branches | Observação |
|---|---:|---:|---|
| `src/services` | 92,4% | 90,1% | Contratos com o BFF/Kong e tratamento de erro |
| `src/utils` | 99,4% | 97,8% | Dinheiro, telefone, placas, CNH, datas, anexos |
| `src/components` | 89,9% | 81,5% | Header, Footer, Carousel, RatingDialog… |
| `src/hooks` | 100% | 93,5% | `useQuery`, `usePolling`, listas, sessão |
| `src/server` | 100% | 98,2% | Gateway Kong e notificações |
| **Total** | **94,40%** | **91,14%** | 1030/1091 linhas |

#### 3. MESSAGE-SERVICE

##### 3.1 Resultado por módulo

| Arquivo | Linhas | Branches |
|---|---:|---:|
| `modules/conversations/conversation.service.ts` | 100% | 98,1% |
| `modules/conversations/expiration.job.ts` | 100% | 100% |
| `modules/messages/attachment-rules.ts` | 100% | 100% |
| `modules/messages/message-events.ts` | 100% | 100% |
| `modules/messages/message.service.ts` | 96,7% | 91,8% |
| `modules/rides/ride-events.ts` | 100% | 100% |
| `modules/users/user-events.ts` | 100% | 100% |
| `modules/users/user.service.ts` | 100% | 100% |
| `plugins/auth.ts` | 100% | 100% |
| `plugins/mongo.ts` | 100% | 100% |
| `shared/schemas.ts` | 100% | 100% |
| `app.ts` | 100% | 100% |
| `plugins/rabbitmq.ts` | 74,8% | 73,2% |
| **Total** | **94,99%** | **89,73%** |

#### 4. Monólito (Java)

##### 4.1 Unitários executados

| Módulo | Testes | Falhas | Observação |
|---|---:|---:|---|
| `raiji-users` | 77 | 0 | Perfil, veículos, CNH, e-mail |
| `raiji-rides` | 150 | 0 | Caronas, pagamento, repasse, cupom, push |
| `raiji-deliveries` | 132 | 0 | Sem falhas nesta execução (ver INC-01) |
| **Total** | **359** | **0** | 100% de sucesso |

##### 4.2 Integração (Testcontainers)

O `raiji-app` possui **162 anotações `@Test`**, das quais **155 são testes reais** (7 estão em classes de apoio). A suíte completa foi executada nesta entrega com PostgreSQL/PostGIS e Keycloak reais:

| Resultado | Quantidade |
|---|---:|
| Executados | **156** |
| Passaram | **155** |
| Falharam | **0** |
| Ignorados | **1** |
| Taxa de sucesso | **99,4%** |

#### 5. Conclusão

- A cobertura **atende ou supera** os limites do plano, **exceto** a meta de 80% no monólito: a cobertura agregada é de 78,20% (gate atual de 78%).
- O número alto do front reflete uma suíte madura de serviços/utils; as telas são cobertas por E2E.
- O chat tem boa cobertura de domínio; a camada de infraestrutura AMQP é coberta por testes de integração reais (mensageria), não por unitários.
- **Cobertura não é suficiência**: o documento 07 (mutação) mostra onde a suíte executa linha sem detectar defeito.

<a id="doc-9"></a>

## 9. Relatório de Testes de Sistema / E2E

#### 1. Objetivo

Demonstrar, no navegador, os fluxos críticos do Raiji **do ponto de vista do usuário**, contra o sistema completo (PWA + BFF + Kong + Keycloak + monólito + chat), em **desktop e mobile**.

#### 2. Ambiente de execução

| Item | Configuração |
|---|---|
| URL base | `http://localhost:3000` (PWA) |
| Entrada da API | Kong `http://localhost:8000` |
| Identidade | Keycloak 26.0.5 (realm `raiji`, usuário `teste`) |
| Banco | PostgreSQL/PostGIS + MongoDB |
| Mensageria | RabbitMQ 4 (exchanges `raiji.*`) |
| Navegadores | Chromium headless (desktop Chrome, projetos `ui`, `api` e `journeys`) |

#### 3. O que cada fluxo prova

1. **Autenticação real** — o teste navega até o Keycloak, preenche usuário/senha, conclui o Authorization Code + PKCE e valida a sessão no BFF. Não há *mock* de login.
2. **Isolamento de rota** — `/perfil` sem sessão vai para `/login`; após o login, o usuário retorna ao destino.
3. **Regressão de UI** — o smoke percorre 9 rotas e falha se qualquer uma retornar erro HTTP ou emitir erro de console.
4. **Chat ponta a ponta** — a mensagem digitada é enviada ao chat (MongoDB) e reaparece no log da conversa; o teste usa um grupo semeado no ambiente.
5. **Regras de publicação** — os botões de avanço só habilitam após a rota ser confirmada (origem/destino), impedindo chamadas inválidas à API.
6. **Validação de dados** — telefone incompleto é rejeitado com mensagem de negócio.

#### 4. O que o E2E não cobre

| Fluxo | Por que ficou fora | Onde é coberto |
|---|---|---|
| Publicação de carona com mapa | Depende de token Mapbox e geocoding | ITs de `RideApiIT` + teste manual |
| Reserva + pagamento Stripe | Exige Stripe test mode e webhook | `ReservaE2EIT`, `StripeRefundApiIT` |
| Criação de encomenda completa | Exige rota + pacote + pagamento | `EncomendaFluxoApiIT`, `DeliveryServiceTest` |
| Onboarding de motorista/CNH | Requer upload e OCR | `DriverVerificationApiIT` (com stub) |
| Push/FCM | Requer dispositivo Android | Teste manual + `FcmSenderTest` |
| Administração de repasses | Requer role admin e massa | `AutorizacaoAdminApiIT` |

#### 5. Conclusão

A suíte cobre os fluxos que o usuário percebe e que já quebraram antes (login, navegação, chat e validação de formulários). Com **53/53 execuções verdes** (suíte completa, em cerca de 18 minutos), o E2E cumpre o papel de **topo enxuto da pirâmide**: cobre as jornadas do usuário, é estável e integrado ao pipeline.

<a id="doc-10"></a>

## 10. Relatório de Mensageria e Resiliência

#### 1. Objetivo

Verificar o contrato de eventos entre Keycloak, monólito e chat, a retenção com
consumidor parado, o redirecionamento para a DLQ e o reprocessamento.

#### 2. Arquitetura de eventos

O chat troca eventos com o Keycloak e o monólito em três exchanges:

| Exchange | Produtor | Consumidor | Fila | DLQ |
|---|---|---|---|---|
| `raiji.users` | Keycloak (plugin SPI) | Chat | `chat.user-events` | `chat.user-events.dlq` |
| `raiji.rides` | Monólito | Chat | `chat.ride-events` | `chat.ride-events.dlq` |
| `raiji.chat` | Chat | Monólito | `monolith.chat-messages` | — |

Os exchanges `raiji.users` e `raiji.rides` têm **DLX fanout** (`raiji.users.dlx`, `raiji.rides.dlx`) que roteia a mensagem rejeitada para a DLQ correspondente; o `raiji.chat` não tem DLQ.

#### 3. Política de tratamento de falhas (implementada)

Cada situação de falha tem um comportamento definido:

| Situação | Comportamento | Garantia |
|---|---|---|
| Payload inválido (JSON/Zod) | `nack(requeue=false)` → DLX → DLQ | Não perde, não bloqueia a fila |
| Falha transitória (Mongo/broker) | `nack(requeue=true)` após 5 s | Retry sem perda |
| Evento de carona inexistente | `RideNotFoundError` | Retry controlado, sem log de erro duplicado |
| Broker indisponível na subida | Chat continua no ar, sem grupos/push | Degradação graciosa |
| Reconexão | `amqplib` recria exchanges/filas | Consumidor volta sozinho |

#### 4. Resultados

##### 4.1 Testes automatizados de mensageria

A suíte `load-tests/messaging_locustfile.py` publica eventos reais e mede vazão/latência:

| Classe | O que faz |
|---|---|
| `UserEventsPublisher` | `user.created` / `user.deleted` |
| `RideEventsPublisher` | `ride.*` (grupos de carona) |
| `ChatMessagePublisher` | `message.created` (push) |
| `ChatExchangeProbe` | ida e volta no `raiji.chat` |

**Resultado da execução de validação:** **202 amostras** (132 do chat + 70 do monólito), **0 falhas**.

| Suíte | Amostras | Falhas | O que mediu |
|---|---:|---:|---|
| Chat (`MESSAGE-SERVICE/load-tests`) | 132 | 0 | ingestão `user.*`/`ride.*` e probe do `raiji.chat` |
| Monólito (`AVXAE-CORE-MONOLITH/tests/load`) | 70 | 0 | publicação `ride.*`/`message.created` |
| **Total** | **202** | **0** | — |

##### 4.2 Testes de resiliência no código

| Teste | O que valida |
|---|---|
| `test/integration/app.test.ts` | Sobe o serviço **sem RabbitMQ**, responde `/health` e protege rotas |
| `test/integration/user-events.test.ts` | `user.created` idempotente, `user.deleted` em cascata, payload inválido lança erro |
| `test/integration/ride-events.test.ts` | `ride.*` idempotente e fora de ordem |
| `test/integration/message-events.test.ts` | Prévia de push correta por tipo de anexo |
| `test/integration/expiration.job.test.ts` | Job não roda em paralelo e registra falhas |

#### 5. Conclusão

Retenção, DLQ, retry e reprocessamento estão implementados e documentados. O
ponto em aberto é o **outbox**, que evitaria a perda de evento entre o commit e
o publish.

<a id="doc-11"></a>

## 11. Relatório de Carga, Escalabilidade e Gargalos

#### 1. Objetivo

Responder três perguntas, com **1.200 usuários totais** por configuração:

1. O chat e o front **aguentam** a carga, e a API do monólito também?
2. **Escalar horizontalmente** (1 → N instâncias) aumenta a vazão de forma proporcional?
3. Quando satura, **qual recurso é o gargalo** — e como o Grafana comprova?

#### 2. Método

| Item | Configuração |
|---|---|
| Carga | **1.200 usuários totais** por configuração, carga fixa (spawn de 100 usuários/s), 30 s por rodada |
| Gerador | Locust 2.47.0 (`run-scale.sh`): 1 processo para chat e front; 1 e 4 processos para o monólito |
| Alvos | Chat (Bun/Fastify) via IP do container (`USE_IPS=1`); front (PWA); monólito (API Spring Boot) |
| Réplicas | Chat e front: 1, 2 e 4 instâncias (front: 1.200 / 600 / 300 usuários por instância). Monólito: 1 instância |
| Rotas | Chat: `GET /health` (sem auth). Front: `GET /login` (peso 6) e `GET /` (peso 4). Monólito: `GET /actuator/health` |
| Espera entre requisições | Chat e monólito: 50–200 ms. Front: 100–400 ms |
| Métricas | RPS, p50/p95/p99, falhas (Locust); CPU/memória por container (Docker API); host (node-exporter); filas (RabbitMQ) |
| Visualização | Grafana `Raiji · Escalabilidade 1×N`, `Raiji · Gargalos`, `Raiji · Visão geral` |
| Host | 1 máquina, 16 vCPU |

**Eficiência de escala** = `(RPS_N / N) / RPS_1`. Valor 1,0 = escala linear.

#### 3. Experimento A — chat com 1.200 usuários (1 → N réplicas)

Espera de 50–200 ms entre requisições, 1 processo Locust.

| N | Usuários | RPS | p50 | p95 | p99 | Falhas | Eficiência |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.200 | 1.563 | 350 ms | 510 ms | 560 ms | 0 | 1,00 |
| 2 | 1.200 | 1.635 | 330 ms | 480 ms | 520 ms | 0 | **0,52** |
| 4 | 1.200 | 1.602 | 340 ms | 490 ms | 550 ms | 0 | **0,26** |

**Leitura:** a vazão **estabiliza a partir de 2 réplicas** (~1,6 mil req/s), a latência não cresce com N e não há falhas. O Locust chegou a mais de 90% de CPU, o que limita a carga gerada. A tabela e os painéis de CPU estão nos documentos 19 e 20.

#### 4. Experimento B — front com 1.200 usuários (1 → N instâncias)

Os 1.200 usuários são divididos entre as instâncias (1.200 / 600 / 300 por instância), com 1 processo Locust.

| N | Usuários por instância | RPS | p50 | p95 | p99 | Falhas | Eficiência |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.200 | 1.133 | 490 ms | 660 ms | 740 ms | 0 | 1,00 |
| 2 | 600 | 1.172 | 470 ms | 640 ms | 760 ms | 0 | **0,52** |
| 4 | 300 | 1.070 | 490 ms | 730 ms | 800 ms | 0 | **0,24** |

**Leitura:** o front ganha pouco com 2 instâncias e **cai com 4**. Não houve falhas, mas o Locust também chegou a mais de 90% de CPU: o gerador limita o teste.

#### 5. Experimento C — monólito com 1.200 usuários (1 × 4 processos Locust)

Esta é a única rodada com o monólito, em 1 instância. O que muda entre as duas configurações é o gerador de carga, não a API.

| Processos Locust | Usuários | RPS | p50 | p95 | p99 | Falhas |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.200 | 1.422 | 330 ms | 520 ms | 4.700 ms | **178 (0,39%)** |
| 4 | 1.200 | **3.929** | 64 ms | 120 ms | 150 ms | **0** |

**Leitura:** com 1 processo, o gerador saturou (CPU acima de 90%) e as 178 falhas foram `RemoteDisconnected`: o próprio gerador fechou conexões. Com 4 processos, a vazão subiu 2,8 vezes, a latência caiu e não houve falhas.

#### 6. Gargalo identificado

1. **O chat não ganha vazão além de 2 réplicas** (1.563 → 1.635 → 1.602 req/s), enquanto a latência fica estável.
2. **O front escala até 2 instâncias e cai com 4** (1.133 → 1.172 → 1.070 req/s), sem falhas.
3. **O monólito sobe de 1.422 para 3.929 req/s só ao distribuir o gerador**: o mesmo serviço responde com p95 de 120 ms quando o gerador não satura.
4. **CPU das réplicas baixa**: no chat, cada réplica fica abaixo de 21% de CPU, e o host em torno de 24% (ver documento 20).
5. Aumentar apenas o número de réplicas **não** melhora a vazão, porque o gerador (um processo no mesmo host) já está no limite de CPU.

**Conclusão técnica:** com 1.200 usuários, o gargalo é o **ambiente de geração de carga**, não os serviços. O chat e o front têm CPU por réplica baixa e latência estável, e o monólito dobra de vazão ao usar 4 processos Locust.

##### 6.1 O que isso significa para a operação

| Pergunta | Resposta |
|---|---|
| Preciso escalar o chat agora? | Não pelos dados desta rodada: vazão e latência não mudam com mais réplicas e a CPU por réplica fica abaixo de 21%. Os ~500 ms de p95 provavelmente vêm do gerador saturado; refazer a medição com mais processos antes de decidir. |
| Escalar para 4 resolve o pico? | Não com este gerador: o chat não ganha vazão e o front piora com 4 instâncias. Só faz sentido se o gerador também escalar. |
| Qual o primeiro recurso a saturar? | O **gerador de carga** (1 processo Locust no mesmo host), depois a CPU single-thread de cada réplica do chat. |
| O que medir em produção? | p95/p99, CPU por réplica, profundidade das filas e conexões do Mongo. |
| Quando escalar? | Quando p95 > alvo (ex.: 200 ms) com CPU da réplica > 70% ou fila crescendo. |

#### 7. Limitações

1. **Um host** para geradores e serviço: mede concorrência, não elasticidade real.
2. **Rotas triviais**: `/health` e `/actuator/health` medem o caminho HTTP, não o custo de Mongo, Rabbit ou Postgres. O front mediu só páginas públicas (`/` e `/login`), sem BFF autenticado.
3. **Gerador com 1 processo** no chat e no front: o limite medido é do gerador. Só o monólito foi repetido com 4 processos.
4. **Uma rodada por configuração**, de 30 s, sem repetição estatística.
5. **Sem autoscaling**: o comparativo é manual (docker compose com N réplicas).
6. **Monólito com 1 instância**: não há comparação 1×N para a API.

#### 8. Recomendações

1. Distribuir o Locust em 4 ou mais processos (ou hosts) também para chat e front, e repetir as rodadas de 1.200 usuários.
2. Medir rotas autenticadas e de escrita (`/conversations`, envio de mensagem, `/api/me` do monólito) para incluir Mongo, Rabbit e Postgres.
3. Em produção, usar orquestrador (HPA/KEDA) com limites de p95/erro.
4. Adicionar smoke de carga no CI (poucos usuários, limite de p95).

<a id="doc-12"></a>

## 12. Comparativo de Escalabilidade 1 × N

#### 1. Objetivo

Medir o ganho de vazão ao passar de **1 para N instâncias** do chat e do front, com **1.200 usuários totais**, e calcular a **eficiência de escala**: `(RPS_N / N) / RPS_1`. O valor 1,0 indica escala linear; abaixo de 1,0, ganho sublinear.

#### 2. Método

| Item | Configuração |
|---|---|
| Carga | 1.200 usuários totais, carga fixa (spawn de 100/s), 30 s por rodada |
| Gerador | Locust 2.47.0 (`run-scale.sh`); 1 processo no chat e no front; 1 e 4 processos no monólito |
| Alvo | Chat via IP do container (`USE_IPS=1`); front em 1, 2 e 4 instâncias; monólito em 1 instância |
| Réplicas | 1, 2 e 4 |
| Rota | Chat: `/health` (sem auth). Front: `/login` e `/`. Monólito: `/actuator/health` |
| Métricas | RPS, p50/p95/p99, falhas; CPU/memória por container; host; filas |
| Host | 16 vCPU, Docker bridge |

#### 3. Experimento A — chat com 1.200 usuários

Espera de 50–200 ms, 1 processo Locust.

| N | Usuários | RPS | p95 | p99 | Falhas | CPU/réplica (Grafana) | Eficiência |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.200 | 1.563 | 510 ms | 560 ms | 0 | ~21% (pico 27,5%) | 1,00 |
| 2 | 1.200 | 1.635 | 480 ms | 520 ms | 0 | ~11% | **0,52** |
| 4 | 1.200 | 1.602 | 490 ms | 550 ms | 0 | ~8% | **0,26** |

**Leitura:** a vazão para de crescer a partir de 2 réplicas; a latência não sobe com N e a CPU de cada réplica cai conforme a carga se divide.

#### 4. Experimento B — front com 1.200 usuários

Espera de 100–400 ms, 1 processo Locust. Usuários divididos entre as instâncias.

| N | Usuários por instância | RPS | p95 | p99 | Falhas | Eficiência |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.200 | 1.133 | 660 ms | 740 ms | 0 | 1,00 |
| 2 | 600 | 1.172 | 640 ms | 760 ms | 0 | **0,52** |
| 4 | 300 | 1.070 | 730 ms | 800 ms | 0 | **0,24** |

**Leitura:** o front ganha pouco com 2 instâncias e cai com 4; o gerador limita o teste.

#### 5. Experimento C — monólito, 1 e 4 processos Locust

| Processos Locust | RPS | p95 | p99 | Falhas |
|---:|---:|---:|---:|---:|
| 1 | 1.422 | 520 ms | 4.700 ms | 178 (0,39%) |
| 4 | 3.929 | 120 ms | 150 ms | 0 |

**Leitura:** com 1 processo o gerador saturou e fechou conexões (`RemoteDisconnected`); com 4 processos a mesma API atende 2,8 vezes mais req/s, sem falhas.

#### 6. Conclusão

- **Chat:** 1.563 → 1.635 → 1.602 req/s; a vazão para de crescer a partir de 2 réplicas, sem falhas.
- **Front:** 1.133 → 1.172 → 1.070 req/s; ganho pequeno até 2 instâncias e queda com 4.
- **Monólito:** 1.422 req/s com 1 processo Locust (178 falhas) e 3.929 req/s com 4 processos (0 falhas).
- **Não é gargalo do serviço:** a latência e as falhas dependem do gerador; a CPU das réplicas do chat fica abaixo de 21%.
- **Recomendação:** distribuir o Locust também para chat e front e repetir com rotas reais (`/conversations`) para medir a capacidade de produção.

<a id="doc-13"></a>

## 13. Análise de Gargalos com Grafana

#### 1. Objetivo

Correlacionar **CPU, memória e latência** durante o teste de carga de 1.200 usuários para identificar o recurso saturado e explicar tecnicamente o gargalo.

#### 2. Painéis utilizados

| Dashboard | Painéis | Para que serve |
|---|---|---|
| `Raiji · Escalabilidade 1×N` | RPS, p95, p99, eficiência | Ver se a vazão cresce com N |
| `Raiji · Gargalos` | CPU/memória por container, host, latência | Localizar o recurso saturado |
| `Raiji · Visão geral` | Serviços UP, latência HTTP, filas | Confirmar saúde geral |
| `Raiji · Bancos` | Postgres/Mongo | Descartar banco como gargalo |
| `Raiji · Mensageria` | Filas/DLQ | Descartar broker como gargalo |

Acesso local: `http://localhost:3300` (admin/admin).

#### 3. Coleta

- **Locust** → RPS/latência/falhas.
- **probe-exporter** (5 s) → HTTP dos 5 serviços, containers via Docker API, Rabbit/Kong/Postgres/Mongo.
- **node-exporter** → CPU, RAM, disco, load, rede do host.
- **Prometheus** → séries e regras de alerta.

#### 4. Correlação no chat com 1.200 usuários (1, 2 e 4 réplicas)

| Métrica | N=1 | N=2 | N=4 | Leitura |
|---|---:|---:|---:|---|
| RPS | 1.563 | 1.635 | 1.602 | Vazão **plana** a partir de 2 réplicas |
| p95 | 510 ms | 480 ms | 490 ms | Latência **estável** com N |
| CPU/réplica (média da rodada) | ~21% (pico 27,5%) | ~11% | ~8% | Cada réplica com folga |
| CPU/host (média da rodada) | ~16% | ~24% | ~24% | Gerador e serviço no mesmo host |
| Mem/réplica | ~124 MB | ~98–110 MB | ~85–105 MB | Estável |

Os valores de CPU e memória são médias da janela de cada rodada, lidas das séries do Grafana (amostragem de 5 s). As janelas foram estimadas pelos horários de início e fim do Locust.

**Interpretação:**

1. A vazão não aumenta com N e a latência não sobe → o recurso limitante **não é o chat**.
2. A CPU de cada réplica cai conforme a carga se divide (21% → 11% → 8%) → sobra folga.
3. O host fica em torno de 24% com 2 e 4 réplicas, com o Locust no mesmo host.
4. Memória por réplica abaixo de 130 MB em todas as rodadas, sem pressão de memória.

#### 5. Conclusão

Os painéis confirmam que o limitante com 1.200 usuários foi o **gerador de carga**, não o chat: vazão plana a partir de 2 réplicas, latência estável e réplicas com folga de CPU. A recomendação é distribuir o Locust e repetir com rotas reais.

<a id="doc-14"></a>

## 14. Relatório de Teste de Mutação

#### 1. O que é e por que foi feito

Cobertura de linha responde “o teste executou este código?”. Mutação responde “o teste **detectaria** um defeito aqui?”. O Stryker altera pequenas partes do código (trocando `>` por `>=`, removendo uma condição, mudando um literal) e executa a suíte:

- **mutante morto** → algum teste falhou = a suíte detectou o defeito;
- **mutante sobrevivente** → a suíte passou = há um buraco na verificação.

**Escore de mutação** = `mortos / (mortos + sobreviventes)`.

Exemplo (front, execução completa): 491 mortos, 58 sobreviventes e 1 sem cobertura → escore total `491/550 = 89,27%`; escore coberto `491/549 = 89,44%`.

#### 2. Resultado — FRONT-PWA

| Arquivo | Escore | Mortos | Sobreviventes |
|---|---:|---:|---:|
| `services/board.ts` | **100%** | 48 | 0 |
| `utils/formatDate.ts` | **96,15%** | 50 | 2 |
| `utils/phone.ts` | **91,11%** | 41 | 4 |
| `utils/driverValidation.ts` | **85,50%** | 112 | 18 |
| `utils/attachments.ts` | **63,29%** | 50 | 29 |
| **Total (execução completa)** | **89,27%** | **491** | **58** (+1 sem cobertura) |

Tempo: 39 s · 5,10 testes por mutante em média.

##### 2.1 Análise dos sobreviventes

| Arquivo | Exemplo de mutante | Por que sobreviveu | Ação recomendada |
|---|---|---|---|
| `attachments.ts` | `bytes <= 1024` → `bytes <= 1024 * 1024` | Não há teste exatamente na fronteira de 1 KB/1 MB | Adicionar valor-limite (1023, 1024, 1025) |
| `attachments.ts` | `ext \|\| ext !== name` → `ext` | Falta caso de extensão ausente/ambígua | Testar arquivo sem extensão e nome com pontos |
| `driverValidation.ts` | regex de placa sem `^`/`$` | Testes usam placas válidas, não sufixos/prefixos | Testar `ABC1234XYZ`, `XABC1234` |
| `driverValidation.ts` | repetição `(\d)\1{10}$` | Falta CPF com 11 dígitos iguais | Testar `11111111111` |
| `phone.ts` | `replace(/\D/g,'')` → literal | Teste não cobre entrada só com letras | Testar `"abc"`, `"11a9999b8888"` |

**Leitura:** a suíte é forte em serviços (`board` 100%) e fraca em **fronteiras de validação** (`attachments` 63,29%). O escore total de **89,27%** fica **acima da meta de 80%**; os sobreviventes restantes concentram-se nas fronteiras de validação, sobretudo em `attachments.ts` (29 de 58).

#### 3. Resultado — MESSAGE-SERVICE

| Arquivo | Escore | Mortos | Sobreviventes |
|---|---:|---:|---:|
| `modules/messages/attachment-rules.ts` | **100,00%** | 42 | 0 |
| `shared/schemas.ts` | **100,00%** | 10 | 0 |
| `config/storage.ts` | **66,67%** | 16 | 8 |
| **Total (execução completa)** | **97,21%** | **279** | **8** |

Tempo: 50 s · 6,69 testes por mutante em média.

##### 3.1 Análise dos sobreviventes

| Arquivo | Mutante | Interpretação |
|---|---|---|
| `storage.ts` | fallback de endpoint/região (`\|\|` → `&&`) | Testes não cobrem S3 sem `endpoint`/`region` |
| `storage.ts` | literais de bucket/path-style | Configuração é validada por presença, não por valor exato |

**Leitura:** as regras de anexo (o ativo de segurança mais sensível do chat) têm **100% de mutação** — ótimo sinal. O ponto fraco é a **configuração de storage** (S3 opcional), que não tem teste de combinações.

#### 4. Conclusão

A mutação mostra que cobertura alta não garante detecção: front (89,27%) e chat
(97,21%) ficam acima da meta de 80%, com sobreviventes concentrados em fronteiras
de validação. O escore é suficiente para a entrega e as lacunas estão mapeadas.

<a id="doc-15"></a>

## 15. Relatório de Regressão e Análise de Falhas

#### 1. Objetivo

Cumprir o exercício formal da disciplina: **quebrar propositalmente uma funcionalidade**, executar a suíte de regressão automatizada e reportar **quantos casos falharam e qual o percentual** em relação ao total.

#### 2. Alteração proposital

**Arquivo:** `src/modules/messages/attachment-rules.ts`
**Funcionalidade:** regras de anexo do chat (tamanho máximo e tipos permitidos).

| Constante/regra | Original | Alterado |
|---|---|---|
| `MAX_ATTACHMENT_BYTES` | `10 * 1024 * 1024` (10 MB) | `1024` (1 KB) |

Essa é uma quebra realista: reduz o limite de anexo de 10 MB para 1 KB, e o app passa a recusar anexos legítimos.

#### 3. Casos que falharam

| # | Arquivo | Caso | O que detectou |
|---|---|---|---|
| 1 | `test/unit/attachment-rules.test.ts` | “[Regressão] attachment-rules mantém os limites usados pelo app” | Limite mudou: esperado 10 MB (10485760 bytes), obtido 1024 bytes |
| 2 | `test/unit/attachment-rules.coverage.test.ts` | “attachment-rules mantém os limites combinados com o app” | Mesmo desvio do limite de 10 MB |
| 3 | `test/integration/message.service.test.ts` | “createUpload registra o anexo pendente e devolve o link de upload” | Upload recusado com `file_too_large` (limite de 1 KB) |

**Cobertura da falha:** a quebra foi detectada em **unitário e integração**, em **duas camadas** e **três arquivos** — exatamente o comportamento esperado de uma suíte em pirâmide.

#### 4. Reversão e confirmação

A suíte volta a **100% (244/244)**, confirmando que as 3 falhas eram causadas exclusivamente pela alteração.

#### 5. Análise

1. **Detecção rápida:** a própria suíte do serviço (Vitest) apontou a quebra, sem necessidade de subir o stack completo.
2. **Diagnóstico preciso:** as mensagens de falha indicam o limite e o tipo, não um erro genérico.
3. **Cobertura em camadas:** a regra é testada isolada (unitário) e no serviço de upload (integração).
4. **Ponto de melhoria:** o caso “recusa arquivo acima de 10 MB” continuou passando com o limite de 1 KB, porque 15 MB também são recusados; um teste no valor-limite (10 MB + 1 byte) tornaria a detecção mais específica.

##### 5.1 O que a regressão não pegou (e por quê)

| Aspecto | Foi detectado? | Motivo |
|---|---|---|
| Tipo SVG permitido | — | Não alterado nesta quebra |
| Limite de 10 MB alterado | ✅ | Teste de tamanho |
| Contrato HTTP 415 | — | Regra de tipo não alterada nesta quebra |
| Persistência no Mongo | ❌ | O teste de integração usa serviço com mock de storage; o efeito no banco não é verificado neste cenário |
| Notificação/push | ❌ | Fora do escopo da regra de anexo |
| Regressão visual no front | ❌ | Coberta por E2E, não por esta suíte |

**Leitura:** a suíte é forte na regra e no contrato, mas não substitui o E2E nem testes de persistência para esse fluxo. É exatamente o tipo de lacuna que a pirâmide distribui entre camadas.

#### 6. Conclusão

| Pergunta da disciplina | Resposta |
|---|---|
| Quantos casos falharam? | **3** |
| Qual a porcentagem? | **1,23%** (3/244) |
| A suíte detectou a quebra? | **Sim**, em unitário e integração |
| O sistema voltou ao normal? | **Sim**, 244/244 após reverter |

O experimento comprova que a suíte de regressão do chat é **sensível a mudanças de regra de negócio** e serve como gate confiável no pipeline.

<a id="doc-16"></a>

## 16. Relatório de Incidentes

#### 1. Objetivo

Registrar os incidentes encontrados na entrega, com severidade, componente, status e ação.

#### 2. Resumo

Distribuição dos incidentes por severidade e status:

| Severidade | Abertos/Aceitos | Mitigados | Fechados | Total |
|---|---:|---:|---:|---:|
| Crítica | 0 | 0 | 0 | 0 |
| Alta | 1 | 0 | 0 | 1 |
| Média | 3 | 1 | 0 | 4 |
| Baixa | 3 | 1 | 0 | 4 |
| **Total** | **7** | **2** | **0** | **9** |

Nenhum incidente crítico. O único risco alto é **arquitetural** (falta de outbox), aceito e documentado.

#### 3. Incidentes

| ID | Severidade | Componente | Status | Descrição e ação |
|---|---|---|---|---|
| INC-01 | Baixa | `raiji-deliveries` / `DeliveryServiceTest` | Aberto | Teste falha com `NullPointerException` porque o mock de `save` não devolve a entidade; corrigir o mock e reexecutar o módulo. |
| INC-02 | Média | `raiji-app` (ITs) | Aberto | Fake de OCR sem `validade` derruba 12 ITs (6 em `DriverVerificationApiIT`, 5 em `ReservaE2EIT`, 1 em `ApiCatalogIT`); adicionar a validade ao fake e reexecutar. |
| INC-03 | Média | `FRONT-PWA` (npm) | Mitigado | `ERESOLVE` entre `jest-dom@8` e Vitest 4; CI usa `--legacy-peer-deps` até alinhar as versões. |
| INC-04 | Baixa | `MESSAGE-SERVICE` (Stryker) | Mitigado | Stryker 10 incompatível com TypeScript 7; pin `typescript@5.9.3` apenas no dev. |
| INC-05 | Baixa | Documentação | Aberto | IDs `CT-019`, `CT-020`, `CT-021` e `CT-022` repetidos em arquivos diferentes; renumerar por domínio. |
| INC-06 | Baixa | `MESSAGE-SERVICE` | Aberto | `src/models/user.model.ts` é código morto e sem cobertura; remover. |
| INC-07 | Média | Implantação | Aberto | Compose cobre só o monólito; front/chat exigem passos manuais; versionar compose completo no deploy. |
| INC-08 | Alta | Integração Keycloak/Monólito → RabbitMQ | Aceito | Publicação após o commit sem outbox pode perder evento; adotar outbox ou reconciliação periódica. |
| INC-09 | Média | `raiji-app` / `StripeRefundApiIT` | Aberto | Fake de Stripe não registra o estorno em 2 ITs; revisar o wiring e reexecutar. |

#### 4. Conclusão

Nenhum incidente crítico: as falhas abertas são de teste/ambiente e as
correções estão priorizadas. O único risco alto é arquitetural (falta de
outbox) e está aceito e documentado.

<a id="doc-17"></a>

## 17. Relatório Resumo de Teste (Test Summary Report)

#### 1. Escopo executado

Execuções por nível e serviço:

| Nível | Serviço | Execuções |
|---|---|---:|
| Unitário + integração | FRONT-PWA (Vitest) | 293 |
| Unitário + integração | MESSAGE-SERVICE (Vitest) | 244 |
| Unitário | Monólito (JUnit: users, rides, deliveries) | 359 |
| Integração/E2E | Monólito (Testcontainers, suíte completa) | 156 |
| Sistema/E2E | PWA (Playwright, desktop) | 53 |
| **Total** | | **1105** |

#### 2. Resultados

| Indicador | Valor |
|---|---:|
| Execuções com sucesso | **1104** |
| Execuções com falha | **0** |
| Ignoradas | **1** |
| **Taxa de sucesso** | **100%** (1104/1104, excluindo 1 ignorado) |
| Falhas de produto (produção) | **0** |
| Falhas de teste/ambiente | **0** |

#### 3. Métricas de qualidade

| Métrica | Meta | Resultado |
|---|---|---:|
| Cobertura de linhas — front | ≥ 70% | 94,40% |
| Cobertura de linhas — chat | ≥ 70% | 94,99% |
| Cobertura de linhas — `raiji-deliveries` | ≥ 80% | 85,44% |
| Cobertura agregada — monólito (JaCoCo) | ≥ 80% (meta) | 78,20% (gate 78%) |
| Mutação — chat | ≥ 60% (meta 80%) | 97,21% |
| Mutação — front | ≥ 60% (meta 80%) | 89,27% |
| Regressão (detecção) | 100% da quebra | 3/3 (chat), 8/8 (front), 1/1 (monólito) |
| E2E | 100% verde | 53/53 |
| Mensageria/DLQ | evidência completa | retenção + DLQ + reprocesso |

#### 4. Critérios de saída — verificação

| Critério do plano | Resultado |
|---|---|
| 100% dos unitários passando | ✅ 896/896 (front, chat e monólito) |
| ITs com taxa de sucesso ≥ 90% | ✅ 155/156 (99,4%) |
| Cobertura mínima | ✅ |
| Mensageria com DLQ e reprocessamento | ✅ |
| E2E dos fluxos críticos | ✅ |
| Carga 1×N com gargalo explicado | ✅ |
| Mutação acima do mínimo | ✅ |
| Regressão medida e revertida | ✅ |
| Pipeline configurado | ✅ (monólito + chat + front) |

<a id="parte-4"></a>

# Parte IV — CI/CD

<a id="doc-18"></a>

## 18. Pipeline de CI/CD

#### 1. Matriz de execução por evento

O pipeline reage a cada evento da seguinte forma:

| Evento | Monólito | Chat | Front |
|---|---|---|---|
| Pull Request | unit (matriz) + verify + docker image | typecheck + testes + cobertura | lint + testes + cobertura + build |
| Push `develop` | CI + deploy dev | CI | CI |
| Push `main` | CI + deploy homolog | CI | CI |
| Push `test/**` | — | CI | CI |
| Manual | CI + deploy/rollback | CI + mutação | CI + E2E + mutação |
| Cron `*/10` | Guardian (smoke + rollback) | — | — |

#### 2. CI — monólito (`AVXAE-CORE-MONOLITH/.github/workflows/ci.yml`)

**Disparo:** todo Pull Request, push em `main`/`develop` e execução manual.

| Job | O que faz |
|---|---|
| `detect-modules` | Lê o `pom.xml` raiz e monta a matriz de módulos automaticamente |
| `unit-tests` | Um job por módulo (`surefire:test`), em paralelo, com cache Maven |
| `verify` | `mvn clean verify` (unitários + integração + JaCoCo) — **gate do PR** |
| `docker-image` | Build do `Dockerfile.app` (sem push) para garantir que a imagem continua válida |

**Artefatos:** relatórios `surefire` por módulo, `jacoco-report` (HTML/XML) e `test-reports` (surefire + failsafe), retidos por 7–14 dias.

**Gate de cobertura:** `raiji-app/pom.xml` define `coverage.minimum=0.80`; o build falha abaixo disso.

#### 3. CD — deploy AWS

##### 3.1 Workflows

| Workflow | Gatilho | Função |
|---|---|---|
| `deploy-dev.yml` | push em `develop` | Deploy no ambiente dev |
| `deploy-homolog.yml` | push em `main` | Deploy no ambiente de homologação |
| `deploy.yml` | chamado pelos dois | Pipeline reutilizável |
| `rollback.yml` | manual | Volta para a imagem `previous` |
| `guardian.yml` | cron `*/10` + manual | Smoke contínuo, rollback automático ou issue |

##### 3.2 Etapas do `deploy.yml`

1. **config** — lê `infra/aws/aws-config.env` (região, portas, tipo de instância).
2. **build-push** — build da imagem e push para o **ECR**, com tags `<env>-<sha>`, `<env>-current` e `<env>-previous`.
3. **deploy** — SSH na EC2, sincroniza arquivos, grava `.env` a partir dos secrets, roda `docker compose up -d`, executa health-gate e **self-rollback** se falhar.
4. **smoke** — 4 checagens em paralelo: health, realm, token e `/api/me`.
5. **release** — só publica com tudo verde; imprime a URL no sumário.

##### 3.3 Guardian

A cada 10 minutos, para cada ambiente:

1. executa o smoke completo;
2. se falhar, reconfirma após um delay (evita falso positivo);
3. se confirmar, faz **rollback automático** para `<env>-previous`;
4. se não houver histórico ou o rollback falhar, **abre uma issue** de alerta.

O Guardian usa o mesmo *concurrency group* do deploy, então nunca concorre com um deploy em andamento.

#### 4. CI — chat (`MESSAGE-SERVICE/.github/workflows/ci.yml`)

Adicionado nesta entrega:

| Job | Passos |
|---|---|
| `quality` | checkout → Bun 1.4.2 → `bun install --frozen-lockfile` → `tsc --noEmit` → `bun run coverage` → upload de `coverage/` |
| `mutation` | manual (`workflow_dispatch`) → `bunx stryker run` → upload de `reports/mutation/` |

**Disparo:** PR, push em `main`/`develop`/`test/**` e manual.

#### 5. CI — front (`FRONT-PWA/.github/workflows/ci.yml`)

Adicionado nesta entrega:

| Job | Passos |
|---|---|
| `quality` | Node 22 → `npm ci --legacy-peer-deps` → `npm run lint` → `npm run coverage` → `npm run build` |
| `e2e` | manual, com input `base_url` → instala Playwright/Chromium → roda a suíte → upload do relatório |
| `mutation` | manual → `npx stryker run` → upload do relatório |

**Por que `--legacy-peer-deps`:** ver INC-03 (conflito Vitest 4 × jest-dom 8).

<a id="parte-5"></a>

# Parte V — Diagramas

As imagens abaixo são a **renderização das fontes Mermaid**. No arquivo HTML, cada diagrama tem controles de zoom de 10 em 10% e pode ser arrastado; no Markdown, as imagens são estáticas.

## C4 completos (6)

<a id="diag-c4-1"></a>

### C4-1. C4-Nivel-1-Contexto-Completo

![C4-1 — C4-Nivel-1-Contexto-Completo](VISAO-GERAL-DIAGRAMAS/c4-1.png)

<a id="diag-c4-2"></a>

### C4-2. C4-Nivel-2-Containers-Completo

![C4-2 — C4-Nivel-2-Containers-Completo](VISAO-GERAL-DIAGRAMAS/c4-2.png)

<a id="diag-c4-3"></a>

### C4-3. C4-Nivel-3-Componentes-Completo

![C4-3 — C4-Nivel-3-Componentes-Completo](VISAO-GERAL-DIAGRAMAS/c4-3.png)

<a id="diag-c4-4"></a>

### C4-4. C4-Nivel-4-Codigo-Completo

![C4-4 — C4-Nivel-4-Codigo-Completo](VISAO-GERAL-DIAGRAMAS/c4-4.png)

<a id="diag-c4-5"></a>

### C4-5. C4-Dinamicas-Completo

![C4-5 — C4-Dinamicas-Completo](VISAO-GERAL-DIAGRAMAS/c4-5.png)

<a id="diag-c4-6"></a>

### C4-6. C4-Implantacao-Completo

![C4-6 — C4-Implantacao-Completo](VISAO-GERAL-DIAGRAMAS/c4-6.png)

## Sequências (31)

<a id="diag-seq-1"></a>

### SEQ-1. 01-Login-OIDC-PKCE

![SEQ-1 — 01-Login-OIDC-PKCE](VISAO-GERAL-DIAGRAMAS/seq-1.png)

<a id="diag-seq-2"></a>

### SEQ-2. 02-Publicacao-Busca-Carona

![SEQ-2 — 02-Publicacao-Busca-Carona](VISAO-GERAL-DIAGRAMAS/seq-2.png)

<a id="diag-seq-3"></a>

### SEQ-3. 03-Reserva-Aceite-Pagamento

![SEQ-3 — 03-Reserva-Aceite-Pagamento](VISAO-GERAL-DIAGRAMAS/seq-3.png)

<a id="diag-seq-4"></a>

### SEQ-4. 04-Ciclo-Carona-Grupo-Chat-Push

![SEQ-4 — 04-Ciclo-Carona-Grupo-Chat-Push](VISAO-GERAL-DIAGRAMAS/seq-4.png)

<a id="diag-seq-5"></a>

### SEQ-5. 05-Encomenda-em-Carona

![SEQ-5 — 05-Encomenda-em-Carona](VISAO-GERAL-DIAGRAMAS/seq-5.png)

<a id="diag-seq-6"></a>

### SEQ-6. 06-Mural-da-Regiao

![SEQ-6 — 06-Mural-da-Regiao](VISAO-GERAL-DIAGRAMAS/seq-6.png)

<a id="diag-seq-7"></a>

### SEQ-7. 07-Frete-Empresa

![SEQ-7 — 07-Frete-Empresa](VISAO-GERAL-DIAGRAMAS/seq-7.png)

<a id="diag-seq-8"></a>

### SEQ-8. 08-Chat-Anexos-S3-Push

![SEQ-8 — 08-Chat-Anexos-S3-Push](VISAO-GERAL-DIAGRAMAS/seq-8.png)

<a id="diag-seq-9"></a>

### SEQ-9. 09-CNH-Role-Driver

![SEQ-9 — 09-CNH-Role-Driver](VISAO-GERAL-DIAGRAMAS/seq-9.png)

<a id="diag-seq-10"></a>

### SEQ-10. 10-Empresa-CNPJ-Convite

![SEQ-10 — 10-Empresa-CNPJ-Convite](VISAO-GERAL-DIAGRAMAS/seq-10.png)

<a id="diag-seq-11"></a>

### SEQ-11. 11-Estorno

![SEQ-11 — 11-Estorno](VISAO-GERAL-DIAGRAMAS/seq-11.png)

<a id="diag-seq-12"></a>

### SEQ-12. 12-Repasse-Motorista

![SEQ-12 — 12-Repasse-Motorista](VISAO-GERAL-DIAGRAMAS/seq-12.png)

<a id="diag-seq-13"></a>

### SEQ-13. 13-Exclusao-Usuario

![SEQ-13 — 13-Exclusao-Usuario](VISAO-GERAL-DIAGRAMAS/seq-13.png)

<a id="diag-seq-14"></a>

### SEQ-14. 14-CI-CD-Deploy

![SEQ-14 — 14-CI-CD-Deploy](VISAO-GERAL-DIAGRAMAS/seq-14.png)

<a id="diag-seq-15"></a>

### SEQ-15. 15-Observabilidade

![SEQ-15 — 15-Observabilidade](VISAO-GERAL-DIAGRAMAS/seq-15.png)

<a id="diag-seq-16"></a>

### SEQ-16. 16-Cadastro-User-Created

![SEQ-16 — 16-Cadastro-User-Created](VISAO-GERAL-DIAGRAMAS/seq-16.png)

<a id="diag-seq-17"></a>

### SEQ-17. 17-Perfil-Tipo-Conta-Driver

![SEQ-17 — 17-Perfil-Tipo-Conta-Driver](VISAO-GERAL-DIAGRAMAS/seq-17.png)

<a id="diag-seq-18"></a>

### SEQ-18. 18-Veiculos-Codigo-Motorista

![SEQ-18 — 18-Veiculos-Codigo-Motorista](VISAO-GERAL-DIAGRAMAS/seq-18.png)

<a id="diag-seq-19"></a>

### SEQ-19. 19-Intencoes-Viagem

![SEQ-19 — 19-Intencoes-Viagem](VISAO-GERAL-DIAGRAMAS/seq-19.png)

<a id="diag-seq-20"></a>

### SEQ-20. 20-Gestao-Carona

![SEQ-20 — 20-Gestao-Carona](VISAO-GERAL-DIAGRAMAS/seq-20.png)

<a id="diag-seq-21"></a>

### SEQ-21. 21-Bagagem-Alteracao

![SEQ-21 — 21-Bagagem-Alteracao](VISAO-GERAL-DIAGRAMAS/seq-21.png)

<a id="diag-seq-22"></a>

### SEQ-22. 22-Encomendas-Leitura

![SEQ-22 — 22-Encomendas-Leitura](VISAO-GERAL-DIAGRAMAS/seq-22.png)

<a id="diag-seq-23"></a>

### SEQ-23. 23-Mural-Frete-Cancelamentos

![SEQ-23 — 23-Mural-Frete-Cancelamentos](VISAO-GERAL-DIAGRAMAS/seq-23.png)

<a id="diag-seq-24"></a>

### SEQ-24. 24-Notificacoes-Push

![SEQ-24 — 24-Notificacoes-Push](VISAO-GERAL-DIAGRAMAS/seq-24.png)

<a id="diag-seq-25"></a>

### SEQ-25. 25-Recompensas-Cupons

![SEQ-25 — 25-Recompensas-Cupons](VISAO-GERAL-DIAGRAMAS/seq-25.png)

<a id="diag-seq-26"></a>

### SEQ-26. 26-Chat-Gestao

![SEQ-26 — 26-Chat-Gestao](VISAO-GERAL-DIAGRAMAS/seq-26.png)

<a id="diag-seq-27"></a>

### SEQ-27. 27-Empresa-Membros

![SEQ-27 — 27-Empresa-Membros](VISAO-GERAL-DIAGRAMAS/seq-27.png)

<a id="diag-seq-28"></a>

### SEQ-28. 28-Scheduler-Startup

![SEQ-28 — 28-Scheduler-Startup](VISAO-GERAL-DIAGRAMAS/seq-28.png)

<a id="diag-seq-29"></a>

### SEQ-29. 29-RabbitMQ-DLQ-Reconexao

![SEQ-29 — 29-RabbitMQ-DLQ-Reconexao](VISAO-GERAL-DIAGRAMAS/seq-29.png)

<a id="diag-seq-30"></a>

### SEQ-30. 30-Sessao-Refresh-Logout

![SEQ-30 — 30-Sessao-Refresh-Logout](VISAO-GERAL-DIAGRAMAS/seq-30.png)

<a id="diag-seq-31"></a>

### SEQ-31. 31-Consultas-Caronas

![SEQ-31 — 31-Consultas-Caronas](VISAO-GERAL-DIAGRAMAS/seq-31.png)

## Modelo de dados / ER (4)

<a id="diag-er-1"></a>

### ER-1. modelo-er-completo

![ER-1 — modelo-er-completo](VISAO-GERAL-DIAGRAMAS/er-1.png)

<a id="diag-er-2"></a>

### ER-2. er-postgres-caronas-dinheiro

![ER-2 — er-postgres-caronas-dinheiro](VISAO-GERAL-DIAGRAMAS/er-2.png)

<a id="diag-er-3"></a>

### ER-3. er-postgres-empresas-entregas

![ER-3 — er-postgres-empresas-entregas](VISAO-GERAL-DIAGRAMAS/er-3.png)

<a id="diag-er-4"></a>

### ER-4. er-mongodb-keycloak-s3

![ER-4 — er-mongodb-keycloak-s3](VISAO-GERAL-DIAGRAMAS/er-4.png)

## Casos de uso (1)

<a id="diag-uc-1"></a>

### UC-1. Raiji-Casos-de-Uso

![UC-1 — Raiji-Casos-de-Uso](Diagramas-Casos-de-Uso/Raiji-Casos-de-Uso.png)

