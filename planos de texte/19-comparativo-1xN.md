# Comparativo de Escalabilidade 1 × N — Raiji

**Documento:** 19 · **Data:** 30/11/2026
**Serviço:** MESSAGE-SERVICE (chat) · **Ferramenta:** Locust
**Evidência:** [`evidencias/carga/SCALE-chat.md`](../evidencias/carga/SCALE-chat.md) e [`evidencias/carga/RELATORIO-ESCALABILIDADE.md`](../evidencias/carga/RELATORIO-ESCALABILIDADE.md)

---

## 1. Objetivo

Medir o ganho de vazão ao passar de **1 para N instâncias** do chat e calcular a **eficiência de escala**:

```
eficiência = (RPS_N / N) / RPS_1
```

- `1,0` = escala linear;
- `< 1,0` = ganho sublinear (gargalo compartilhado ou gerador saturado).

---

## 2. Método

| Item | Configuração |
|---|---|
| Gerador | Locust (`run-scale.sh`) |
| Alvo | Chat via IP do container (`USE_IPS=1`) |
| Réplicas | 1, 2 e 4 |
| Rota | `/health` (sem auth; caminho HTTP/Node) |
| Duração | 15–20 s por rodada |
| Métricas | RPS, p50/p95/p99, falhas; CPU/memória por container; host; filas |
| Host | 16 vCPU, Docker bridge |

---

## 3. Experimento A — carga moderada (50 usuários/instância)

Espera de 50–200 ms, 1 processo Locust.

| N | Usuários | RPS | p95 | p99 | Falhas | CPU/réplica | Eficiência |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 50 | 321 | 1 ms | 13 ms | 0 | 6,7% | 1,00 |
| 2 | 100 | 632 | 2 ms | 4 ms | 0 | 7,8% | **0,98** |
| 4 | 200 | 1.225 | 4 ms | 14 ms | 0 | 5,2–7,8% | **0,95** |

**Leitura:** escala praticamente linear; latência baixa; CPU por réplica < 8%.

---

## 4. Saturação e gerador distribuído

Os experimentos B (saturação com um gerador) e C (Locust distribuído em 8
processos) estão no **documento 06**, que é o relatório completo de carga. Eles
mostram que a vazão estabiliza porque o **gerador** satura, não o serviço.

---

## 5. Conclusão

- **Carga moderada:** 1 réplica sustenta 321 req/s com 6,7% de CPU; 4 réplicas chegam a 1.225 req/s com eficiência 0,95.
- **Saturação:** a vazão estabiliza porque o **gerador de carga** satura; as
  réplicas do chat ficam com folga (detalhe no documento 06).
- **Não é gargalo do serviço:** sem saturação de rede, memória estável e sem
  falhas.
- **Recomendação:** distribuir o Locust em outros hosts e repetir com rotas reais (`/conversations`) para medir a capacidade de produção.

---

## 6. Reprodução

```bash
cd AVXAE-CORE-MONOLITH/observability
docker compose -p raiji-observability -f docker-compose.observability.yml up -d --build

cd ../../MESSAGE-SERVICE/load-tests
N_LIST="1 2 4" USERS_PER_INSTANCE=100 SPAWN=400 HOLD=20 PROCS=8 USE_IPS=1 \
RAIJI_SCALE_WAIT_MIN=0 RAIJI_SCALE_WAIT_MAX=0.005 START_INFRA=1 \
RAIJI_SCALE_RESULTS=../../AVXAE-CORE-MONOLITH/observability/exporter/results/scale.json \
./run-scale.sh
```

> Uma rodada por configuração, sem repetição estatística; números de um host único.
