# Relatório de Carga, Escalabilidade e Gargalos

## 1. Objetivo

Responder três perguntas, com **1.200 usuários totais** por configuração:

1. O chat e o front **aguentam** a carga, e a API do monólito também?
2. **Escalar horizontalmente** (1 → N instâncias) aumenta a vazão de forma proporcional?
3. Quando satura, **qual recurso é o gargalo** — e como o Grafana comprova?

---

## 2. Método

| Item | Configuração |
|---|---|
| Carga | **1.200 usuários totais** por configuração, carga fixa (spawn de 100 usuários/s), 30 s por rodada |
| Gerador | Locust 2.47.0 (`run-scale.sh`): 1 processo para chat e front; 1 e 4 processos para o monólito |
| Alvos | Chat (Bun/Fastify) via IP do container (`USE_IPS=1`); front (PWA); monólito (API Spring Boot) |
| Réplicas | Chat e front: 1, 2 e 4 instâncias (front: 1.200 / 600 / 300 usuários por instância). Monólito: 1 instância |
| Rotas | Chat: `GET /health` (sem auth). Front: `GET /login` (peso 6) e `GET /` (peso 4). Monólito: `GET /actuator/health` |
| Espera entre requisições | Chat e monólito: 50–200 ms. Front: 100–400 ms |
| Métricas | RPS, p50/p95/p99, falhas (Locust); CPU/memória por container (Docker API); host (node-exporter); filas (RabbitMQ) |
| Visualização | Grafana `Raiji · Escalabilidade 1×N`, `Raiji · Gargalos`, `Raiji · Visão geral` |
| Host | 1 máquina, 16 vCPU |

**Eficiência de escala** = `(RPS_N / N) / RPS_1`. Valor 1,0 = escala linear.

---

## 3. Experimento A — chat com 1.200 usuários (1 → N réplicas)

Espera de 50–200 ms entre requisições, 1 processo Locust.

| N | Usuários | RPS | p50 | p95 | p99 | Falhas | Eficiência |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.200 | 1.563 | 350 ms | 510 ms | 560 ms | 0 | 1,00 |
| 2 | 1.200 | 1.635 | 330 ms | 480 ms | 520 ms | 0 | **0,52** |
| 4 | 1.200 | 1.602 | 340 ms | 490 ms | 550 ms | 0 | **0,26** |

**Leitura:** a vazão **estabiliza a partir de 2 réplicas** (~1,6 mil req/s), a latência não cresce com N e não há falhas. O Locust chegou a mais de 90% de CPU, o que limita a carga gerada. A tabela e os painéis de CPU estão nos documentos 19 e 20.

---

## 4. Experimento B — front com 1.200 usuários (1 → N instâncias)

Os 1.200 usuários são divididos entre as instâncias (1.200 / 600 / 300 por instância), com 1 processo Locust.

| N | Usuários por instância | RPS | p50 | p95 | p99 | Falhas | Eficiência |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.200 | 1.133 | 490 ms | 660 ms | 740 ms | 0 | 1,00 |
| 2 | 600 | 1.172 | 470 ms | 640 ms | 760 ms | 0 | **0,52** |
| 4 | 300 | 1.070 | 490 ms | 730 ms | 800 ms | 0 | **0,24** |

**Leitura:** o front ganha pouco com 2 instâncias e **cai com 4**. Não houve falhas, mas o Locust também chegou a mais de 90% de CPU: o gerador limita o teste.

---

## 5. Experimento C — monólito com 1.200 usuários (1 × 4 processos Locust)

Esta é a única rodada com o monólito, em 1 instância. O que muda entre as duas configurações é o gerador de carga, não a API.

| Processos Locust | Usuários | RPS | p50 | p95 | p99 | Falhas |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.200 | 1.422 | 330 ms | 520 ms | 4.700 ms | **178 (0,39%)** |
| 4 | 1.200 | **3.929** | 64 ms | 120 ms | 150 ms | **0** |

**Leitura:** com 1 processo, o gerador saturou (CPU acima de 90%) e as 178 falhas foram `RemoteDisconnected`: o próprio gerador fechou conexões. Com 4 processos, a vazão subiu 2,8 vezes, a latência caiu e não houve falhas.

---

## 6. Gargalo identificado

1. **O chat não ganha vazão além de 2 réplicas** (1.563 → 1.635 → 1.602 req/s), enquanto a latência fica estável.
2. **O front escala até 2 instâncias e cai com 4** (1.133 → 1.172 → 1.070 req/s), sem falhas.
3. **O monólito sobe de 1.422 para 3.929 req/s só ao distribuir o gerador**: o mesmo serviço responde com p95 de 120 ms quando o gerador não satura.
4. **CPU das réplicas baixa**: no chat, cada réplica fica abaixo de 21% de CPU, e o host em torno de 24% (ver documento 20).
5. Aumentar apenas o número de réplicas **não** melhora a vazão, porque o gerador (um processo no mesmo host) já está no limite de CPU.

**Conclusão técnica:** com 1.200 usuários, o gargalo é o **ambiente de geração de carga**, não os serviços. O chat e o front têm CPU por réplica baixa e latência estável, e o monólito dobra de vazão ao usar 4 processos Locust.

### 6.1 O que isso significa para a operação

| Pergunta | Resposta |
|---|---|
| Preciso escalar o chat agora? | Não pelos dados desta rodada: vazão e latência não mudam com mais réplicas e a CPU por réplica fica abaixo de 21%. Os ~500 ms de p95 provavelmente vêm do gerador saturado; refazer a medição com mais processos antes de decidir. |
| Escalar para 4 resolve o pico? | Não com este gerador: o chat não ganha vazão e o front piora com 4 instâncias. Só faz sentido se o gerador também escalar. |
| Qual o primeiro recurso a saturar? | O **gerador de carga** (1 processo Locust no mesmo host), depois a CPU single-thread de cada réplica do chat. |
| O que medir em produção? | p95/p99, CPU por réplica, profundidade das filas e conexões do Mongo. |
| Quando escalar? | Quando p95 > alvo (ex.: 200 ms) com CPU da réplica > 70% ou fila crescendo. |

---

## 7. Limitações

1. **Um host** para geradores e serviço: mede concorrência, não elasticidade real.
2. **Rotas triviais**: `/health` e `/actuator/health` medem o caminho HTTP, não o custo de Mongo, Rabbit ou Postgres. O front mediu só páginas públicas (`/` e `/login`), sem BFF autenticado.
3. **Gerador com 1 processo** no chat e no front: o limite medido é do gerador. Só o monólito foi repetido com 4 processos.
4. **Uma rodada por configuração**, de 30 s, sem repetição estatística.
5. **Sem autoscaling**: o comparativo é manual (docker compose com N réplicas).
6. **Monólito com 1 instância**: não há comparação 1×N para a API.

---

## 8. Recomendações

1. Distribuir o Locust em 4 ou mais processos (ou hosts) também para chat e front, e repetir as rodadas de 1.200 usuários.
2. Medir rotas autenticadas e de escrita (`/conversations`, envio de mensagem, `/api/me` do monólito) para incluir Mongo, Rabbit e Postgres.
3. Em produção, usar orquestrador (HPA/KEDA) com limites de p95/erro.
4. Adicionar smoke de carga no CI (poucos usuários, limite de p95).
