# Casos de Uso — versão Mermaid

**Arquivo:** `Diagrama-Casos-de-Uso-Completo-Mermaid.md`
**Fonte:** [`Diagrama-Casos-de-Uso-Completo-Mermaid.mmd`](Diagrama-Casos-de-Uso-Completo-Mermaid.mmd)
**Render:** [`Diagrama-Casos-de-Uso-Completo-Mermaid.svg`](Diagrama-Casos-de-Uso-Completo-Mermaid.svg) · [`PNG`](Diagrama-Casos-de-Uso-Completo-Mermaid.png)

> O Mermaid não possui notação nativa de diagrama de casos de uso UML. Esta versão usa
> `flowchart` com subgrafos por módulo, atores, herança (`-.->|herda|`), `include`/`extend`
> e sistemas externos. Para navegar com zoom, abra o `.svg` ou o `.mmd` no
> [Mermaid Live Editor](https://mermaid.live/).

```mermaid
flowchart TB
  classDef actor fill:#E8F0F8,stroke:#2F4858,stroke-width:1px,color:#1F2D3D
  classDef sys fill:#FFFFFF,stroke:#2F4858,stroke-dasharray:4 3,color:#1F2D3D
  classDef uc fill:#F4F7FB,stroke:#2F4858,color:#1F2D3D
  classDef ghost fill:#FFFFFF,stroke:#FFFFFF,color:#FFFFFF

  Usuario([Usuário autenticado]):::actor
  Passageiro([Passageiro]):::actor
  Motorista([Motorista]):::actor
  Remetente([Remetente]):::actor
  Empresa([Empresa PJ]):::actor
  Visitante([Visitante]):::actor
  Admin([Administrador]):::actor

  KC[[Keycloak]]:::sys
  Stripe[[Stripe]]:::sys
  Mapbox[[Mapbox]]:::sys
  FCM[[FCM]]:::sys
  OCR[[Infosimples]]:::sys
  Brasil[[BrasilAPI]]:::sys
  S3[[S3 / RustFS]]:::sys
  MQ[[RabbitMQ]]:::sys

  subgraph Conta["1. Conta e acesso"]
    UC01([Autenticar]):::uc
    UC02([Cadastrar-se]):::uc
    UC03([Completar perfil]):::uc
    UC04([Gerenciar veículo]):::uc
    UC05([Enviar CNH]):::uc
    UC06([Aprovar CNH]):::uc
    UC07([Gerenciar contato]):::uc
    UC08([Gerenciar conta]):::uc
  end

  subgraph Caronas["2. Caronas e reservas"]
    UC09([Publicar carona]):::uc
    UC10([Buscar carona]):::uc
    UC11([Reservar vaga]):::uc
    UC12([Aceitar/recusar solicitação]):::uc
    UC13([Cancelar reserva]):::uc
    UC14([Iniciar/finalizar carona]):::uc
    UC15([Consultar histórico]):::uc
  end

  subgraph Pagamento["3. Pagamento e repasse"]
    UC16([Pagar reserva]):::uc
    UC17([Aplicar cupom]):::uc
    UC18([Solicitar estorno]):::uc
    UC19([Receber repasse]):::uc
    UC20([Gerenciar repasses]):::uc
    UC32([Pagar encomenda]):::uc
  end

  subgraph Entregas["4. Entregas e fretes"]
    UC21([Criar encomenda]):::uc
    UC22([Publicar no mural]):::uc
    UC23([Ofertar frete]):::uc
    UC24([Aceitar oferta/frete]):::uc
    UC25([Coletar encomenda]):::uc
    UC26([Validar código de coleta]):::uc
    UC27([Entregar encomenda]):::uc
    UC28([Validar palavra-chave]):::uc
    UC29([Cancelar encomenda]):::uc
    UC30([Gerenciar empresa]):::uc
    UC31([Consultar CNPJ]):::uc
  end

  subgraph Chat["5. Chat"]
    UC33([Abrir conversa]):::uc
    UC34([Gerenciar grupo]):::uc
    UC35([Enviar mensagem]):::uc
    UC36([Enviar anexo]):::uc
    UC37([Marcar como lida]):::uc
    UC38([Sincronizar grupo da carona]):::uc
  end

  subgraph Notif["6. Notificações e administração"]
    UC39([Receber push]):::uc
    UC40([Consultar notificações]):::uc
    UC41([Consultar painéis/auditoria]):::uc
    UC42([Configurar preferências]):::uc
  end

  %% Herança
  Passageiro -.->|herda| Usuario
  Motorista -.->|herda| Usuario
  Remetente -.->|herda| Usuario
  Empresa -.->|herda| Usuario

  %% Conta
  Visitante --> UC01
  Visitante --> UC02
  Usuario --> UC03
  Usuario --> UC07
  Usuario --> UC08
  Motorista --> UC04
  Motorista --> UC05
  Admin --> UC06

  %% Caronas
  Motorista --> UC09
  Motorista --> UC12
  Motorista --> UC14
  Motorista --> UC15
  Passageiro --> UC10
  Passageiro --> UC11
  Passageiro --> UC13
  Passageiro --> UC15

  %% Pagamento
  Passageiro --> UC16
  Passageiro --> UC17
  Passageiro --> UC18
  Motorista --> UC19
  Admin --> UC20
  Remetente --> UC32

  %% Entregas
  Remetente --> UC21
  Remetente --> UC22
  Remetente --> UC27
  Remetente --> UC29
  Empresa --> UC21
  Empresa --> UC22
  Empresa --> UC23
  Empresa --> UC24
  Empresa --> UC30
  Empresa --> UC31
  Motorista --> UC23
  Motorista --> UC24
  Motorista --> UC25
  Motorista --> UC27

  %% Chat
  Usuario --> UC33
  Usuario --> UC35
  Usuario --> UC36
  Usuario --> UC37
  Motorista --> UC34
  Empresa --> UC34
  Admin --> UC34

  %% Notificações
  Usuario --> UC39
  Usuario --> UC40
  Usuario --> UC42
  Admin --> UC41

  %% Sistemas externos
  UC01 -.->|include| KC
  UC02 -.->|include| KC
  UC03 -.->|include| KC
  UC08 -.->|include| KC
  UC05 -.->|include| OCR
  UC06 -.->|include| OCR
  UC09 -.->|include| Mapbox
  UC10 -.->|include| Mapbox
  UC21 -.->|include| Mapbox
  UC23 -.->|include| Mapbox
  UC31 -.->|include| Brasil
  UC16 -.->|include| Stripe
  UC32 -.->|include| Stripe
  UC25 -.->|include| UC26
  UC27 -.->|include| UC28
  UC38 -.->|include| UC34
  UC35 -.->|include| MQ
  MQ -.->|evento| UC38
  UC36 -.->|include| S3
  UC39 -.->|include| FCM

  %% Extends
  UC17 -.->|extend| UC16
  UC18 -.->|extend| UC13
  UC32 -.->|extend| UC21


  style Conta fill:#FAFBFD,stroke:#8C9BA8,stroke-width:1px
  style Caronas fill:#FAFBFD,stroke:#8C9BA8,stroke-width:1px
  style Pagamento fill:#FAFBFD,stroke:#8C9BA8,stroke-width:1px
  style Entregas fill:#FAFBFD,stroke:#8C9BA8,stroke-width:1px
  style Chat fill:#FAFBFD,stroke:#8C9BA8,stroke-width:1px
  style Notif fill:#FAFBFD,stroke:#8C9BA8,stroke-width:1px
```
