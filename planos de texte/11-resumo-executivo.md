# Resumo Executivo — Qualidade do Produto Raiji

## 1. O que foi entregue

O Raiji é uma plataforma de **caronas e entregas** com três serviços (PWA, monólito Java e chat em Bun), integrados por HTTP (Kong) e eventos (RabbitMQ). A entrega de qualidade estruturou **quatro camadas** de verificação — unitária, integração, sistema/E2E e transversal (mensageria, carga, mutação) — e as integrou ao pipeline.

---

## 2. Scorecard de qualidade (autoavaliação)

| Dimensão | Nota | Base |
|---|---|---|
| Funcional | **A** | Execuções verdes acima de 98% |
| Cobertura | **A** | Front, chat e deliveries acima da meta |
| Mutação | **B** | Chat forte; front ligeiramente abaixo da meta |
| Resiliência | **A** | DLQ, retenção e reprocessamento comprovados |
| Desempenho | **B+** | Curva 1×N medida, com gerador em host único |
| Automação | **A−** | CI/CD completo; E2E/mutação manuais |
| Segurança | **B** | JWT/roles e anexos cobertos; falta TLS e outbox |
| Documentação | **A** | Documentos e evidências rastreáveis |

---

## 3. Principais conquistas técnicas

1. **Pirâmide real, não teórica** — base larga de unitários, integração com Testcontainers e topo E2E enxuto e estável.
2. **Evidência, não promessa** — cada número tem relatório, log ou dashboard reproduzível em `testes/`.
3. **Resiliência demonstrada** — o chat sobrevive sem broker, retém mensagens com consumidor fora, envia payload inválido para DLQ e reprocessa sem perda.
4. **Capacidade medida** — a curva 1×N mostra ganho quase linear em carga moderada e identifica corretamente o **gargalo no gerador**, não no serviço.
5. **Mutação como bússola** — o front executa quase toda a linha, mas a mutação revela defeitos de fronteira que a cobertura sozinha não mostra.

---

## 4. Por que isso importa para o negócio

- **Dinheiro:** preço, pagamento, estorno e repasse são calculados e validados no servidor, com testes dedicados.
- **Segurança:** JWT validado em todas as camadas, isolamento entre conversas e bloqueio de anexos perigosos validado por mutação.
- **Operação:** falhas de fila são visíveis e recuperáveis; o deploy tem smoke, guardian e rollback.
- **Confiança:** a banca vê não só “passou”, mas **o que passou, como, com qual margem e o que ainda falta**.

---
