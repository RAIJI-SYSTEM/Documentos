# Relatório Técnico de Testes e Observabilidade

## 1. Sumário executivo

Este trabalho adicionou ao projeto Raiji uma **estratégia de qualidade em camadas** — cobertura de código, mensageria, escalabilidade e observabilidade — sem alterar o código de produção.

---

## 2. Estratégia adotada

A pirâmide, as camadas e a justificativa da stack estão no **Plano de Teste
(documento 01, seções 4 e 5)**. Esta seção registra apenas o que era específico da
primeira rodada.

### 2.1 Separação por branches

| Branch | Conteúdo | Motivo |
|---|---|---|
| `test/coverage-vitest-jacoco` | testes de cobertura | permite rodar cobertura isolada, sem infraestrutura |
| `test/mensageria-locust` | testes AMQP | depende de RabbitMQ e dos serviços no ar |
| `test/perf-escalabilidade` | escala 1×N + observabilidade | depende de containers/metricas |

---

## 3. Análise crítica e limitações

1. **Ambiente único** nos testes de carga: mede concorrência, não elasticidade real. Para capacidade de produção, distribuir geradores/múltiplos hosts.
2. **`/health` como carga padrão**: trivial; para números de negócio, usar token + rotas reais (`RAIJI_SCALE_TOKEN`/`RAIJI_SCALE_PATH`).
3. **ITs do monólito**: 14 falhas **pré-existentes** nos stubs de Infosimples/Stripe; não foram introduzidas aqui, mas precisam ser corrigidas antes de virar gate.
4. **Sem tracing/logs centralizados**: a correlação é por métricas e `correlation-id`; Loki/Tempo seriam a evolução.
5. **Métricas internas de banco**: o exporter usa consultas pontuais; exporters dedicados dariam mais profundidade.
6. **Cobertura não é suficiência**: 90% de linha não garante todos os caminhos; a priorização por impacto de negócio orienta o que importa.

---

## 4. Conclusão

O conjunto implementado transforma qualidade em **processo mensurável**: os testes de cobertura protegem o domínio, os de mensageria protegem a integração assíncrona, os de escala respondem “aguenta quanto?”, e a observabilidade responde “o que está acontecendo agora?”. Tudo foi construído **sem alterar o código de produção**, com branches isoladas, resultados reproduzíveis e documentação — condição essencial para que professores possam avaliar e o time possa evoluir com segurança.
