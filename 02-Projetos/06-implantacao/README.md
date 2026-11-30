# Implantação

**Pergunta:** onde cada container roda e como o sistema é entregue?

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [`C4-Implantacao-01-Local.drawio`](C4-Implantacao-01-Local.drawio) | máquina de desenvolvimento, Docker Compose, portas e volumes |
| [`C4-Implantacao-02-AWS.drawio`](C4-Implantacao-02-AWS.drawio) | EC2, ECR, Kong público, bancos, RabbitMQ e S3 |
| [`C4-Implantacao-03-CICD.drawio`](C4-Implantacao-03-CICD.drawio) | CI, build/ECR, deploy, smoke, release e rollback |

## Ambientes

| Ambiente | Branch | Porta pública | Keycloak admin |
|---|---|---|---|
| `dev` | `develop` | 8000 | 8180 |
| `homolog` | `main` | 9000 | 9180 |

O **guardian** roda smoke tests a cada 10 minutos e aciona rollback automático se necessário.
