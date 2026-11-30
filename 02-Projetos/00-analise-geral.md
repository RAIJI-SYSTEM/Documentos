# Análise geral do projeto

**Data:** 29/11/2026

## 1. Repositórios analisados

| Repositório | Branch | Commit | Papel |
|---|---|---|---|
| `AVXAE-CORE-MONOLITH` | `test/perf-escalabilidade` | `a1e2d3f` | backend modular Java/Spring Boot |
| `MESSAGE-SERVICE` | `test/perf-escalabilidade` | `62f8bfe` | chat Bun/Fastify com MongoDB |
| `FRONT-PWA` | `test/perf-escalabilidade` | `d014128` | web/PWA/Android Next.js + BFF |

### AVXAE-CORE-MONOLITH

Monólito modular com seis módulos Maven:

- `raiji-common`: entidades base, enums, `CargoDetails`, `Roles`, notificações.
- `raiji-security`: resource server JWT, roles do Keycloak, CORS.
- `raiji-users`: perfil, veículos, CNH, empresas, e-mail, Admin API do Keycloak.
- `raiji-rides`: caronas, reservas, bagagem, pagamentos, repasses, notificações, push, recompensas, chat sync.
- `raiji-deliveries`: encomendas, mural e frete.
- `raiji-app`: bootstrap Spring Boot, `MeController`, tratamento de erros.

Aproximadamente 22 classes de controller/advice, 17 entidades e 26 migrações Flyway (V1–V27). Persistência em PostgreSQL/PostGIS; integrações com Keycloak, Stripe, FCM, Resend, Infosimples, BrasilAPI e S3.

### MESSAGE-SERVICE

Serviço de chat em Bun + Fastify 5 + Mongoose 9:

- conversas diretas e grupos;
- mensagens de texto, foto, áudio e documento;
- upload em 3 passos com URL pré-assinada no S3;
- grupos de carona criados por evento;
- expiração de conversas (3 dias após o fim da carona);
- consumo de `raiji.users` e `raiji.rides`; publicação em `raiji.chat`.

### FRONT-PWA

Next.js 16 + React 19 + MUI 9 + Capacitor 8:

- 45 páginas no App Router;
- BFF em `/api/raiji`, `/api/chat` e `/api/auth`;
- login OIDC Authorization Code + PKCE;
- app Android com exportação estática e BFF acessado pela rede;
- push via Capacitor/FCM;
- Mapbox, Stripe.js e AdMob.

---

## 2. Serviços de infraestrutura

| Serviço | Porta local | Função |
|---|---|---|
| Kong | 8000 | única entrada pública; JWT e roteamento |
| Monólito | 8080 (interno) | regras de negócio e persistência |
| Chat | 3000 (interno) | conversas e mensagens |
| Keycloak | 8180 (admin local) | OIDC, roles e eventos |
| PostgreSQL/PostGIS | 5433 → 5432 | dados do monólito e do Keycloak |
| MongoDB | 27017 (interno) | dados do chat |
| RabbitMQ | 15672 (painel local) | eventos |
| RustFS | 9010/9001 (local) | S3 de desenvolvimento |
| Prometheus/Grafana | 9090/3300 | observabilidade |

O Kong é a única porta pública. O monólito, o chat, os bancos e o broker não publicam portas no host.

---

## 3. Integrações

### HTTP

```
Navegador/Android → FRONT-PWA (BFF) → Kong → Monólito | Chat | Keycloak | RustFS
```

### Eventos AMQP

| Exchange | Produtor | Consumidor | Eventos |
|---|---|---|---|
| `raiji.users` | Keycloak | Chat | `user.created`, `user.deleted` |
| `raiji.rides` | Monólito | Chat | `ride.synced` |
| `raiji.chat` | Chat | Monólito | `message.created` |

### Serviços externos

- **Keycloak:** login, cadastro, Google, roles e Admin API.
- **Stripe:** PaymentIntent, webhook e estorno.
- **Firebase:** push.
- **Resend:** e-mail transacional.
- **Infosimples:** OCR da CNH e SENATRAN.
- **BrasilAPI:** consulta de CNPJ.
- **Mapbox:** mapas, geocoding e rotas.
- **AdMob/AdSense:** anúncios e SSV.
- **S3/RustFS:** mídia e documentos temporários.

---

## 4. Propriedade de dados

| Dado | Dono | Store |
|---|---|---|
| identidade, roles, senha, CNH verificada | Keycloak | PostgreSQL `raiji_keycloak` |
| perfil, veículos, empresas, CNH | monólito | PostgreSQL `raiji_app` |
| caronas, reservas, bagagem, pagamentos, repasses | monólito | PostgreSQL `raiji_app` |
| encomendas, mural, frete | monólito | PostgreSQL `raiji_app` |
| conversas, mensagens, anexos | chat | MongoDB `raiji` |
| mídia e documentos | S3/RustFS | buckets |
| eventos em trânsito | RabbitMQ | filas |

Não há acesso cruzado a banco: a integração é HTTP ou evento.

---

## 5. Decisões arquiteturais

1. **Monólito modular**, não microsserviços de domínio.
2. **BFF no Next.js** para uma única origem no cliente e para esconder o Kong.
3. **Kong como única entrada**, com JWT validado também no monólito e no chat.
4. **Keycloak como fonte de identidade**, com listener de eventos para o chat.
5. **RabbitMQ para integração assíncrona**, com DLQ nos consumidores do chat.
6. **Dados separados**: PostgreSQL para o monólito, MongoDB para o chat.
7. **Mídia fora da aplicação**: URLs pré-assinadas para S3/RustFS.
8. **Preço, pagamento e repasse no servidor**; o app nunca informa valor pago.
9. **Deploy EC2 + ECR + Compose**, com rollback e guardian.
10. **Observabilidade por sondas** (Prometheus + Grafana + probe-exporter).

---

## 6. Riscos e limitações observados

| Tema | Observação |
|---|---|
| Sem outbox | Keycloak e monólito podem perder eventos se o RabbitMQ estiver fora |
| Credenciais de desenvolvimento | Compose/realm usam senhas de teste |
| Preferências de notificação | Ainda em memória no BFF |
| Push | Somente Android; depende de `google-services.json` |
| Métricas de aplicação | Monólito/chat não expõem métricas Prometheus próprias |
| Backup | Não há backup automatizado de PostgreSQL/MongoDB no compose |
| Acoplamento | `raiji-deliveries` depende de `raiji-rides` |
| Android | `MOBILE_API_URL` e login via IP da LAN exigem configuração manual |
| Front em produção | O Dockerfile do front não tem compose versionado no repositório |

---

## 7. Como os diagramas refletem esta análise

| Nível | Arquivos |
|---|---|
| Contexto | `01-contexto/C4-Nivel-1-Contexto-Sistema.drawio` |
| Containers | `02-containers/C4-Nivel-2-Containers-*.drawio` |
| Componentes | `03-componentes/C4-Nivel-3-Componentes-*.drawio` |
| Código | `04-codigo/C4-Nivel-4-Codigo-*.drawio` |
| Dinâmicas | `05-dinamicas/C4-Dinamica-*.drawio` |
| Implantação | `06-implantacao/C4-Implantacao-*.drawio` |
