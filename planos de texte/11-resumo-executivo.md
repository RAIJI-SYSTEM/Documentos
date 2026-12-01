# Resumo Executivo — Qualidade do Produto Raiji

**Documento:** 11 · **Data:** 29/11/2026 · **Público:** banca avaliadora e gestão

---

## 1. O que foi entregue

O Raiji é uma plataforma de **caronas e entregas** com três serviços (PWA, monólito Java e chat em Bun), integrados por HTTP (Kong) e eventos (RabbitMQ). A entrega de qualidade estruturou **quatro camadas** de verificação — unitária, integração, sistema/E2E e transversal (mensageria, carga, mutação) — e as integrou ao pipeline.

---

## 2. Resultados em uma página

| Dimensão | Resultado |
|---|---|
| **Testes automatizados** | **893 execuções** (238 front, 134 chat, 340 Java unit, 155 IT, 26 E2E) |
| **Taxa de sucesso** | **98,32%** (15 falhas, todas de teste/ambiente) |
| **ITs (Testcontainers)** | **140/155 = 90,3%** |
| **Cobertura** | Front **98,5%**, chat **89,9%**, deliveries **93,6%** de linhas |
| **Mutação** | Chat **86,84%**, front **79,44%** |
| **Regressão** | Quebra proposital detectada por **5 testes (3,73%)**, revertida para 100% |
| **Mensageria** | Retenção com consumidor parado, **DLQ** e reprocessamento comprovados |
| **Carga** | 1×N: 321 → 632 → **1.225 req/s** (eficiência 0,95–0,98) |
| **Observabilidade** | Prometheus + Grafana (90 painéis) correlacionando CPU, memória e latência |
| **CI/CD** | Build, lint, testes, cobertura, imagem, deploy, smoke e rollback automático |

---

## 3. Scorecard de qualidade (autoavaliação)

| Dimensão | Nota | Base |
|---|---|---|
| Funcional | **A** | 98,32% de execuções verdes |
| Cobertura | **A** | 98,5% front, 89,9% chat, 93,6% deliveries |
| Mutação | **B** | 86,8% chat (A) e 79,4% front (B) |
| Resiliência | **A** | DLQ, retenção e reprocessamento comprovados |
| Desempenho | **B+** | Curva 1×N medida, mas com gerador em host único |
| Automação | **A−** | CI/CD completo; E2E/mutação manuais |
| Segurança | **B** | JWT/roles e anexos cobertos; falta TLS e outbox |
| Documentação | **A** | 21 documentos + evidências rastreáveis |

> Notas subjetivas da equipe, ancoradas nas métricas dos documentos 03–10.

---

## 4. Principais conquistas técnicas

1. **Pirâmide real, não teórica** — base larga de unitários, integração com Testcontainers, topo E2E enxuto e estável (26/26 em 32 s).
2. **Evidência, não promessa** — cada número tem relatório, log ou dashboard reproduzível em `Documentos/evidencias/`.
3. **Resiliência demonstrada** — o chat sobrevive sem broker, retém mensagens com consumidor fora, envia payload inválido para DLQ e reprocessa sem perda.
4. **Capacidade medida** — a curva 1×N mostra ganho quase linear em carga moderada e identifica corretamente o **gargalo no gerador**, não no serviço.
5. **Mutação como bússola** — o front tem 98,5% de cobertura, mas 79,44% de mutação: os testes executam muito e ainda deixam passar defeitos de fronteira. É exatamente o tipo de insight que cobertura sozinha não dá.

---

## 5. Pontos de atenção (transparência)

| Ponto | Impacto | Plano |
|---|---|---|
| 1 teste de deliveries com mock incompleto | Gate vermelho em 1 módulo | Correção de 1 linha (INC-01) |
| 12 por stub de CNH (6 driver + 5 reserva + 1 catálogo) + 2 por stub de Stripe | 14 ITs vermelhos | Atualizar fakes de OCR/Stripe (INC-02/09) |
| Sem outbox no Keycloak/monólito | Evento pode ser perdido | Outbox/reconciliação (INC-08) |
| Front/chat fora do compose de deploy | Passo manual no deploy | Compose completo (INC-07) |
| Mutação do front 0,56 p.p. abaixo da meta | Risco baixo | +15 casos de fronteira |

---

## 6. Por que isso importa para o negócio

- **Dinheiro:** preço, pagamento, estorno e repasse são calculados e validados no servidor, com testes dedicados.
- **Segurança:** JWT validado em todas as camadas, isolamento entre conversas e bloqueio de anexos perigosos (100% de mutação).
- **Operação:** falhas de fila são visíveis e recuperáveis; o deploy tem smoke, guardian e rollback.
- **Confiança:** a banca vê não só “passou”, mas **o que passou, como, com qual margem e o que ainda falta**.

---

## 7. Próximos passos

1. Corrigir INC-01 e INC-02 e deixar a suíte 100% verde.
2. Adicionar casos de valor-limite e elevar a mutação do front a ≥ 85%.
3. Versionar o compose completo (front + chat) e incluir no deploy.
4. Evoluir para outbox + tracing (OpenTelemetry) e caos (Rabbit/Mongo fora).
5. Rodar carga em múltiplos hosts para medir capacidade real.

---

## 8. Frase de encerramento

> O Raiji entrega um sistema **funcional, observável e testado**, com uma estratégia de qualidade que não se limita a executar testes: mede a eficácia deles, prova a resiliência sob falha e explica o desempenho sob carga.
