# Implantação

**Pergunta:** onde e como o sistema roda?

## Arquivos

| Arquivo | Cenário |
|---|---|
| [`C4-Implantacao-01-Local-Docker.drawio`](C4-Implantacao-01-Local-Docker.drawio) | Docker Compose local, portas, profiles, volumes e observabilidade |
| [`C4-Implantacao-02-AWS-EC2-ECR.drawio`](C4-Implantacao-02-AWS-EC2-ECR.drawio) | EC2 dev/homolog, ECR, S3, Kong público e serviços internos |
| [`C4-Implantacao-03-CICD-Guardian.drawio`](C4-Implantacao-03-CICD-Guardian.drawio) | CI, deploy reutilizável, smoke tests, rollback e Guardian |
| [`C4-Implantacao-04-Observabilidade.drawio`](C4-Implantacao-04-Observabilidade.drawio) | sondas, Prometheus, Grafana, alertas e teste 1×N |

## Observações

- No ambiente local o **FRONT-PWA** roda no host (`npm run dev` ou `next start`); o compose versionado cobre o backend, o Kong e a infraestrutura.
- O compose usa **profiles**: `chat` para Mongo + chat; `local-only` para RustFS no override AWS.
- Na AWS, PostgreSQL, MongoDB e RabbitMQ rodam na própria EC2; não há RDS, ALB ou CloudFront versionados.
- O deploy documentado cobre o monólito; o front tem `Dockerfile`, mas não tem compose versionado no repositório.
- O Guardian roda a cada 10 minutos e pode reverter para a tag `<env>-previous` no ECR.

A análise completa está em [`../00-analise-do-sistema.md`](../00-analise-do-sistema.md).
