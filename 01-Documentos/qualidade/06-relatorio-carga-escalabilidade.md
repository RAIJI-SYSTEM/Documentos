# Relatório de Carga, Escalabilidade e Gargalos — Raiji

**Documento:** 06 · **Data:** 29/11/2026 · **Ferramenta:** Locust 2.32+ (pika para AMQP)
**Serviço avaliado:** MESSAGE-SERVICE (chat) · **Fonte primária:** [`evidencias/carga/SCALE-chat.md`](../evidencias/carga/SCALE-chat.md) e [`evidencias/carga/RELATORIO-ESCALABILIDADE.md`](../evidencias/carga/RELATORIO-ESCALABILIDADE.md)

---

## 1. Objetivo

Responder três perguntas:

1. O chat **aguenta** a carga esperada?
2. **Escalar horizontalmente** (1 → N instâncias) aumenta a vazão de forma proporcional?
3. Quando satura, **qual recurso é o gargalo** — e como o Grafana comprova?

> **Resposta curta:** em carga moderada o chat escala quase linearmente (eficiência 0,95–0,98); no pico, o limitante é o **gerador de carga em host único**, não o serviço (réplicas com ~30% de folga). Detalhes nas seções 3–6.

---

## 2. Método

| Item | Configuração |
|---|---|
| Gerador | Locust (`run-scale.sh`), modo single e distribuído (8 processos) |
| Alvo | Chat (Bun/Fastify) via IP do container (`USE_IPS=1`, sem `docker-proxy`) |
| Réplicas | 1, 2 e 4 instâncias, mesmos Mongo/Rabbit/portas internas |
| Rota | `/health` (sem auth; mede o caminho HTTP/Node) |
| Duração | 15–20 s por rodada, após *spawn* completo |
| Métricas | RPS, p50/p95/p99, falhas (Locust); CPU/memória por container (Docker API); host (node-exporter); filas (RabbitMQ) |
| Visualização | Grafana `Raiji · Escalabilidade 1×N`, `Raiji · Gargalos`, `Raiji · Visão geral` |
| Host | 1 máquina, 16 vCPU |

**Eficiência de escala** = `(RPS_N / N) / RPS_1`. Valor 1,0 = escala linear.

---

## 3. Experimento A — carga moderada (50 usuários por instância)

Espera de 50–200 ms entre requisições, 1 processo Locust.

| N | Usuários | RPS | p50 | p95 | p99 | Falhas | CPU máx/réplica | Mem/réplica | Eficiência |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 50 | 321 | 1 ms | 1 ms | 13 ms | 0 | 6,7% | 95 MB | 1,00 |
| 2 | 100 | 632 | 1 ms | 2 ms | 4 ms | 0 | 7,8% | 103 MB | **0,98** |
| 4 | 200 | 1.225 | 1 ms | 4 ms | 14 ms | 0 | 5,2–7,8% | 93–103 MB | **0,95** |

**Leitura:** escala praticamente linear, latência baixa e CPU por réplica abaixo de 8%. **Não há gargalo neste regime.**

---

## 4. Experimento B — saturação com 1 processo Locust

Sem espera entre requisições (0–5 ms), 100 usuários por instância.

| N | Usuários | RPS | p50 | p95 | p99 | Falhas | CPU máx/réplica | CPU host |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 100 | 2.182 | 32 ms | 46 ms | 54 ms | 0 | 23% | ≤15% |
| 2 | 200 | 2.098 | 68 ms | 92 ms | 99 ms | 0 | 11% | ≤15% |
| 4 | 400 | 2.022 | 140 ms | 180 ms | 190 ms | 0 | 5–23% | ≤15% |

**Leitura:** a vazão **para de crescer** (~2 mil req/s) e a latência **dobra** a cada aumento de carga, enquanto CPU do serviço e do host ficam baixas. O limitante é o **gerador de carga** (um processo Locust), não o microsserviço.

---

## 5. Experimento C — Locust distribuído (8 processos, IPs dos containers)

Mesma carga do B, com 8 workers e conexão direta no IP do container.

| N | Usuários | RPS | p50 | p95 | p99 | Falhas | CPU réplica | Mem/réplica | Eficiência |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 100 | **12.390** | 4 ms | 6 ms | 7 ms | 0 | 100% (1 core) | 134 MB | 1,00 |
| 2 | 200 | **11.470** | 10 ms | 15 ms | 18 ms | 0 | ~68% | ~114 MB | 0,46 |
| 4 | 400 | **11.283** | 24 ms | 33 ms | 39 ms | 0 | 68–73% | 113–123 MB | 0,23 |

Host no pico: **58,6% de CPU** (~9 de 16 cores), softirq máximo **2,3%**.

---

## 6. Gargalo identificado

1. **A vazão não aumenta com N** (12,4k → 11,3k) e o p95 sobe de 6 ms para 33 ms.
2. **CPU por réplica fica em 68–73% de um core** — Node é single-thread; cada réplica tem folga e a soma do serviço é ~2,8 cores.
3. **CPU do host em 58,6%** — os 8 workers do Locust consomem ~8 cores; o **gerador de carga** ocupa o host.
4. **Softirq baixo (2,3%)** e sem aumento relevante de rede → não é a pilha de rede.
5. Aumentar apenas o número de réplicas **não** melhora a vazão, porque o gerador (master + workers no mesmo host) já está no limite de CPU e na agregação de estatísticas.

**Conclusão técnica:** no regime saturado, o gargalo é o **ambiente de geração de carga**, não o chat. Em carga moderada o serviço escala de forma quase linear (eficiência 0,95–0,98) e, no pico, ainda tinha ~30% de folga por réplica.

### 6.1 O que isso significa para a operação

| Pergunta | Resposta |
|---|---|
| Preciso escalar o chat agora? | Em carga moderada, não: 1 réplica sustenta 321 req/s com 6,7% de CPU. |
| Escalar para 4 resolve o pico? | Só se o gerador também escalar; no experimento C a vazão ficou limitada pelo host. |
| Qual o primeiro recurso a saturar? | O **gerador de carga** (8 workers no mesmo host), depois a CPU single-thread de cada réplica. |
| O que medir em produção? | p95/p99, CPU por réplica, profundidade das filas e conexões do Mongo. |
| Quando escalar? | Quando p95 > alvo (ex.: 200 ms) com CPU da réplica > 70% ou fila crescendo. |

> Os números acima usam `/health` (caminho HTTP/Node). Rotas com Mongo/Rabbit tendem a saturar antes; a recomendação é repetir com `RAIJI_SCALE_PATH=/conversations`.

---

## 7. Correlação no Grafana

| Painel | Métrica | Leitura |
|---|---|---|
| *Escalabilidade 1×N* | `raiji_scale_rps` | Plano com N no experimento C |
| *Escalabilidade 1×N* | `raiji_scale_p95_ms` | 6 → 33 ms conforme N cresce |
| *Gargalos* | CPU por container | Réplicas < 80%, host ~59% |
| *Gargalos* | Memória por container | 113–134 MB estável |
| *Visão geral* | Filas RabbitMQ | Estáveis (o `/health` não usa broker) |
| *Visão geral* | Latência HTTP | Acompanha o gerador, não o serviço |

Os dashboards são provisionados como código em `AVXAE-CORE-MONOLITH/observability/` (90 painéis em 10 temas) e podem ser abertos em `http://localhost:3300`.

---

## 8. Comparativo 1 × N — resumo para a banca

| Cenário | 1 instância | 2 instâncias | 4 instâncias | Conclusão |
|---|---:|---:|---:|---|
| Moderado (50 usuários/inst.) | 321 req/s | 632 req/s | 1.225 req/s | Escala ~linear |
| Saturação (1 gerador) | 2.182 req/s | 2.098 req/s | 2.022 req/s | Gerador satura |
| Saturação (8 geradores) | 12.390 req/s | 11.470 req/s | 11.283 req/s | Host do gerador satura |

---

## 9. Limitações

1. **Um host** para geradores e serviço: mede concorrência, não elasticidade real.
2. **`/health` é trivial**: mede o caminho HTTP/Node, não o custo de Mongo/Rabbit. Para números de negócio, usar `RAIJI_SCALE_TOKEN` e `RAIJI_SCALE_PATH=/conversations`.
3. **Uma rodada por configuração**, sem repetição estatística.
4. **Sem autoscaling**: o comparativo é manual (docker compose com N réplicas).

---

## 10. Recomendações

1. Distribuir o Locust (workers em outras máquinas) e repetir o experimento C.
2. Medir rotas reais (`/conversations`, envio de mensagem) para incluir Mongo/Rabbit.
3. Em produção, usar orquestrador (HPA/KEDA) com limites de p95/erro.
4. Adicionar smoke de carga no CI (poucos usuários, limite de p95).

---

## 11. Reprodução

```bash
# observabilidade
cd AVXAE-CORE-MONOLITH/observability
docker compose -p raiji-observability -f docker-compose.observability.yml up -d --build

# comparativo 1×N
cd ../../MESSAGE-SERVICE/load-tests
N_LIST="1 2 4" USERS_PER_INSTANCE=100 SPAWN=400 HOLD=20 PROCS=8 USE_IPS=1 \
RAIJI_SCALE_WAIT_MIN=0 RAIJI_SCALE_WAIT_MAX=0.005 START_INFRA=1 \
RAIJI_SCALE_RESULTS=../../AVXAE-CORE-MONOLITH/observability/exporter/results/scale.json \
./run-scale.sh
```
