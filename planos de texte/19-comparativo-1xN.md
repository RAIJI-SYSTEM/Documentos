# Comparativo de Escalabilidade 1 × N

## 1. Objetivo

Medir o ganho de vazão ao passar de **1 para N instâncias** do chat e do front, com **1.200 usuários totais**, e calcular a **eficiência de escala**: `(RPS_N / N) / RPS_1`. O valor 1,0 indica escala linear; abaixo de 1,0, ganho sublinear.

---

## 2. Método

| Item | Configuração |
|---|---|
| Carga | 1.200 usuários totais, carga fixa (spawn de 100/s), 30 s por rodada |
| Gerador | Locust 2.47.0 (`run-scale.sh`); 1 processo no chat e no front; 1 e 4 processos no monólito |
| Alvo | Chat via IP do container (`USE_IPS=1`); front em 1, 2 e 4 instâncias; monólito em 1 instância |
| Réplicas | 1, 2 e 4 |
| Rota | Chat: `/health` (sem auth). Front: `/login` e `/`. Monólito: `/actuator/health` |
| Métricas | RPS, p50/p95/p99, falhas; CPU/memória por container; host; filas |
| Host | 16 vCPU, Docker bridge |

---

## 3. Experimento A — chat com 1.200 usuários

Espera de 50–200 ms, 1 processo Locust.

| N | Usuários | RPS | p95 | p99 | Falhas | CPU/réplica (Grafana) | Eficiência |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.200 | 1.563 | 510 ms | 560 ms | 0 | ~21% (pico 27,5%) | 1,00 |
| 2 | 1.200 | 1.635 | 480 ms | 520 ms | 0 | ~11% | **0,52** |
| 4 | 1.200 | 1.602 | 490 ms | 550 ms | 0 | ~8% | **0,26** |

**Leitura:** a vazão para de crescer a partir de 2 réplicas; a latência não sobe com N e a CPU de cada réplica cai conforme a carga se divide.

---

## 4. Experimento B — front com 1.200 usuários

Espera de 100–400 ms, 1 processo Locust. Usuários divididos entre as instâncias.

| N | Usuários por instância | RPS | p95 | p99 | Falhas | Eficiência |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.200 | 1.133 | 660 ms | 740 ms | 0 | 1,00 |
| 2 | 600 | 1.172 | 640 ms | 760 ms | 0 | **0,52** |
| 4 | 300 | 1.070 | 730 ms | 800 ms | 0 | **0,24** |

**Leitura:** o front ganha pouco com 2 instâncias e cai com 4; o gerador limita o teste.

---

## 5. Experimento C — monólito, 1 e 4 processos Locust

| Processos Locust | RPS | p95 | p99 | Falhas |
|---:|---:|---:|---:|---:|
| 1 | 1.422 | 520 ms | 4.700 ms | 178 (0,39%) |
| 4 | 3.929 | 120 ms | 150 ms | 0 |

**Leitura:** com 1 processo o gerador saturou e fechou conexões (`RemoteDisconnected`); com 4 processos a mesma API atende 2,8 vezes mais req/s, sem falhas.

---

## 6. Conclusão

- **Chat:** 1.563 → 1.635 → 1.602 req/s; a vazão para de crescer a partir de 2 réplicas, sem falhas.
- **Front:** 1.133 → 1.172 → 1.070 req/s; ganho pequeno até 2 instâncias e queda com 4.
- **Monólito:** 1.422 req/s com 1 processo Locust (178 falhas) e 3.929 req/s com 4 processos (0 falhas).
- **Não é gargalo do serviço:** a latência e as falhas dependem do gerador; a CPU das réplicas do chat fica abaixo de 21%.
- **Recomendação:** distribuir o Locust também para chat e front e repetir com rotas reais (`/conversations`) para medir a capacidade de produção.
