# Escalabilidade (1×N) — MESSAGE-SERVICE

Compara 1 × N réplicas do chat com a **mesma carga por instância**, gravando os
resultados no Grafana (via `observability/exporter/results/scale.json`).

Variáveis:

| Variável | Efeito |
|---|---|
| `N_LIST` | configurações de N (ex.: `1 2 4`) |
| `USERS_PER_INSTANCE` | carga **por instância** (total = N × valor); padrão: `USERS` fixo |
| `PROCS` | processos Locust (`--processes`) para não limitar no gerador |
| `USE_IPS=1` | fala direto no IP do container (sem `docker-proxy`) |
| `RAIJI_SCALE_WAIT_MIN/MAX` | espera por usuário (0 = saturação) |
| `RAIJI_SCALE_TOKEN/PATH` | rota autenticada (ex.: `/conversations?limit=50`) |
| `START_INFRA=1` | sobe Mongo/Rabbit temporários na rede do compose |
| `RAIJI_SCALE_RESULTS` | JSON lido pelo probe-exporter/Grafana |

