# Análise de Gargalos com Grafana

## 1. Objetivo

Correlacionar **CPU, memória e latência** durante o teste de carga de 1.200 usuários para identificar o recurso saturado e explicar tecnicamente o gargalo.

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

## 4. Correlação no chat com 1.200 usuários (1, 2 e 4 réplicas)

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

---

## 5. Conclusão

Os painéis confirmam que o limitante com 1.200 usuários foi o **gerador de carga**, não o chat: vazão plana a partir de 2 réplicas, latência estável e réplicas com folga de CPU. A recomendação é distribuir o Locust e repetir com rotas reais.
