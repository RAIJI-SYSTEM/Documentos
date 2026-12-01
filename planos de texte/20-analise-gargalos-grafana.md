# Análise de Gargalos com Grafana — Raiji

**Documento:** 20 · **Data:** 30/11/2026
**Stack:** Prometheus 2.55 + Grafana 11.3 + node-exporter + probe-exporter
**Evidência:** [`evidencias/carga/RELATORIO-ESCALABILIDADE.md`](../evidencias/carga/RELATORIO-ESCALABILIDADE.md)

---

## 1. Objetivo

Correlacionar **CPU, memória e latência** durante o teste de carga para identificar o recurso saturado e explicar tecnicamente o gargalo.

---

## 2. Painéis utilizados

| Dashboard | Painéis | Para que serve |
|---|---|---|
| `Raiji · Escalabilidade 1×N` | RPS, p95, p99, eficiência | Ver se a vazão cresce com N |
| `Raiji · Gargalos` | CPU/memória por container, host, latência | Localizar o recurso saturado |
| `Raiji · Visão geral` | Serviços UP, latência HTTP, filas | Confirmar saúde geral |
| `Raiji · Bancos` | Postgres/Mongo | Descartar banco como gargalo |
| `Raiji · Mensageria` | Filas/DLQ | Descartar broker como gargalo |

Acesso local: `http://localhost:3300` (admin/admin).

---

## 3. Coleta

- **Locust** → RPS/latência/falhas.
- **probe-exporter** (5 s) → HTTP dos 5 serviços, containers via Docker API, Rabbit/Kong/Postgres/Mongo.
- **node-exporter** → CPU, RAM, disco, load, rede do host.
- **Prometheus** → séries e regras de alerta.

---

## 4. Correlação no experimento C (8 geradores)

| Métrica | N=1 | N=2 | N=4 | Leitura |
|---|---:|---:|---:|---|
| RPS | 12.390 | 11.470 | 11.283 | Vazão **plana** com N |
| p95 | 6 ms | 15 ms | 33 ms | Latência **cresce** com N |
| CPU/réplica | 100% de 1 core | ~68% | 68–73% | Réplica com folga |
| CPU/host | — | — | **58,6%** | Gerador consome ~8 cores |
| Softirq | — | — | **2,3%** | Não é rede |
| Mem/réplica | 134 MB | ~114 MB | 113–123 MB | Estável |

**Interpretação:**

1. A vazão não aumenta com N e a latência sobe → o recurso limitante **não é o chat**.
2. As réplicas ficam em 68–73% de **um** core (Node é single-thread) → sobra ~30%.
3. O host em 58,6% com 8 workers do Locust → o **gerador** ocupa ~8 cores.
4. Softirq baixo e memória estável → não é rede nem memória.

---

## 5. Evidência nos painéis

| Painel | Série | Comportamento |
|---|---|---|
| Escalabilidade 1×N | `raiji_scale_rps` | Plano com N no experimento C |
| Escalabilidade 1×N | `raiji_scale_p95_ms` | 6 → 15 → 33 ms |
| Gargalos | CPU por container | Réplicas < 80%, host ~59% |
| Gargalos | Memória por container | 113–134 MB |
| Visão geral | Filas RabbitMQ | Estáveis (o `/health` não usa broker) |
| Visão geral | Latência HTTP | Acompanha o gerador, não o serviço |

---

## 6. Conclusão técnica

- **Gargalo identificado:** ambiente de geração de carga (Locust em host único), não o microsserviço.
- **Capacidade observada:** em carga moderada, 1 réplica = 321 req/s com 6,7% de CPU; 4 réplicas = 1.225 req/s com eficiência 0,95.
- **Ação recomendada:** distribuir o Locust (workers em outros hosts) e repetir com rotas reais; em produção, usar HPA/KEDA com limites de p95/erro.

---

## 7. Limitações

1. Um host para gerador e serviço.
2. Rota `/health` trivial (não inclui Mongo/Rabbit).
3. Uma rodada por configuração.
4. Métricas de container via Docker API (5 s), não instrumentação da aplicação.
