# Resultados Parciais, Lições Aprendidas e Roteiro de Demonstração

**Documento:** 15 · **Data:** 29/11/2026
**Complementa:** documentos 10 (Resumo de Teste) e 11 (Resumo Executivo)

---

## 1. Evolução entre as entregas

| Dimensão | 1ª entrega (planejamento) | 2ª entrega (execução) |
|---|---|---|
| Escopo | Definição de escopo, pirâmide e critérios | Escopo executado e medido |
| Ferramentas | Escolha da stack | Stack em uso com evidências |
| Casos de teste | Casos iniciais derivados das histórias | 893 execuções automatizadas |
| Cobertura | Meta definida (80% monólito, 70% front) | 98,5% front, 89,9% chat, 93,6% deliveries |
| Mensageria | Plano de DLQ/retry | DLQ, retenção e reprocessamento comprovados |
| Carga | Parâmetros planejados | Curva 1×N executada e gargalo explicado |
| Qualidade avançada | Métricas previstas | Mutação e regressão medidas |
| CI/CD | Pipeline inicial | Build, lint, testes, cobertura, deploy, guardian e rollback |

---

## 2. Resultados parciais por etapa

| Etapa | O que já estava pronto | O que faltava | Evidência |
|---|---|---|---|
| Iniciação | Repositórios, Git Flow, primeiros módulos | Board formalizado, proteção de branch | Commits de 05–15/10 |
| 1ª entrega | Arquitetura, requisitos, casos iniciais | Execução e métricas | Documentos 01 e 02 |
| Desenvolvimento | Monólito, chat e front integrados | Testes sistemáticos | Commits de 10–23/11 |
| Qualidade | Primeiras suítes (users, rides, deliveries) | Cobertura do chat/front, E2E, mutação | `test/coverage-vitest-jacoco` |
| Carga | Locust do monólito | Comparativo 1×N e observabilidade | `test/perf-escalabilidade` |
| Entrega final | Suítes verdes, E2E, mutação, DLQ | Correções pontuais (INC-01/02) | Documentos 03–10 |

### 2.1 Problemas encontrados e correções

| Problema | Correção aplicada | Situação |
|---|---|---|
| Conflito de peer dependency no front | `npm ci --legacy-peer-deps` no CI e na documentação | Mitigado (INC-03) |
| Stryker incompatível com TypeScript 7 | Pin `typescript@5.9.3` no `devDependencies` | Mitigado (INC-04) |
| ESLint varrendo `.venv` e artefatos | `globalIgnores` para `load-tests`, `e2e`, `coverage` | Corrigido |
| E2E sem suíte de navegador | Suíte Playwright com 13 cenários | Corrigido |
| Sem CI no chat/front | Workflows `ci.yml` criados | Corrigido |
| IDs de casos duplicados | Documentado para renumerar | Aberto (INC-05) |
| Modelo de usuário morto no chat | Documentado para remoção | Aberto (INC-06) |
| Fake de OCR desatualizado | Diagnóstico e correção documentados | Aberto (INC-02) |
| Fake de Stripe sem registro de refund | Diagnóstico documentado | Aberto (INC-09) |

---

## 3. Lições aprendidas

1. **Cobertura não é qualidade.** O front tem 98,5% de linha e 79,44% de mutação — 72 mutantes sobreviveram. A métrica de mutação mudou a priorização dos testes.
2. **Teste de integração é obrigatório em arquitetura distribuída.** O maior risco não estava na regra isolada, mas no contrato PWA → BFF → Kong → serviço e nos eventos AMQP.
3. **Stub de teste também é código.** O fake de OCR sem o campo `validade` derrubou 12 ITs em cascata — o contrato fake × serviço precisa ser versionado junto com a regra de negócio.
4. **Ambiente reproduzível vale ouro.** Docker Compose + seed + scripts reduziram o “na minha máquina funciona”.
5. **Observabilidade acelera o diagnóstico.** O Grafana mostrou que o gargalo era o gerador de carga, não o chat — conclusão impossível só com RPS.
6. **DLQ não basta; é preciso runbook.** Saber que a mensagem vai para a DLQ é metade; a outra metade é drenar, corrigir e reprocessar com segurança.
7. **Pipeline deve falhar cedo.** Lint + typecheck + unitários em paralelo dão feedback em minutos; E2E e mutação ficam em jobs manuais/noturnos.
8. **Documentar durante o processo é mais barato.** Reconstruir decisões e números no fim custa tempo e gera inconsistência.
9. **Concentração de conhecimento é risco.** Front com bus factor 1 e testes concentrados em sessões assistidas exigem revisão cruzada.
10. **Transparência fortalece a entrega.** Registrar falhas conhecidas (INC-01/02) e metas não atingidas (mutação do front) é mais defensável do que esconder.

---

## 4. Roteiro de demonstração (20–25 min)

### 4.1 Antes da apresentação — checklist

- [ ] `docker compose up -d` no monólito; chat, Mongo e front no ar
- [ ] `curl http://localhost:8000/actuator/health` → `UP`
- [ ] Login `teste/teste123` validado em aba anônima
- [ ] Grupo de carona semeado visível em `/mensagens`
- [ ] Grafana aberto em `http://localhost:3300`
- [ ] Relatório E2E aberto (`FRONT-PWA/e2e/report/index.html`)
- [ ] Relatórios de mutação abertos (front e chat)
- [ ] Terminal com comandos de DLQ prontos
- [ ] Plano B: prints/vídeos e relatórios HTML caso a rede falhe

### 4.2 Roteiro

| Tempo | Bloco | Quem | O que mostrar |
|---:|---|---|---|
| 2 min | Abertura | Gestão | Problema, escopo e arquitetura em 1 slide |
| 3 min | Login e perfil | Pablo | Login OIDC no Keycloak, homepage, perfil |
| 4 min | Jornada de carona | Alan | Busca, detalhe da carona, reserva/aceite |
| 3 min | Encomenda | Alan | Publicar encomenda, mural, código de coleta |
| 3 min | Chat e push | Pablo | Conversa do grupo, envio de mensagem, notificação |
| 3 min | Administração | Pablo | Repasses/pagamentos (se aplicável ao seed) |
| 6 min | Qualidade ao vivo | Fabricio | E2E (1 cenário), cobertura, mutação, DLQ |
| 3 min | Carga e observabilidade | Fabricio | Gráfico 1×N, CPU/memória/latência no Grafana |
| 3 min | CI/CD | Fabricio | Actions: CI, deploy, guardian, rollback |
| 5 min | Arguição | Todos | Perguntas da banca |

### 4.3 Demonstração de qualidade (sugestão de comandos)

```bash
# E2E de um cenário (30 s)
cd FRONT-PWA/e2e
npx playwright test tests/01-auth.spec.ts --project=desktop-chromium

# Mutação (relatório já gerado)
xdg-open ../reports/mutation/front/index.html

# DLQ (mostrar fila e reprocessar)
docker exec raiji-rabbitmq rabbitmqctl list_queues name messages
```

---

## 5. Perguntas prováveis da banca (e respostas curtas)

| Pergunta | Resposta |
|---|---|
| “Por que não 100% de cobertura?” | Cobertura mede execução, não detecção. Mutação e matriz de risco priorizam o que importa; 100% seria caro e frágil. |
| “Por que o E2E é pequeno?” | Pirâmide: E2E é caro e instável. Cobrimos os fluxos de usuário; o domínio é coberto por unitários/integração. |
| “Como provam a DLQ?” | Evidência real: fila retém com consumidor parado; payload inválido vai para `chat.user-events.dlq`; reprocessamento cria o usuário e zera a DLQ. |
| “Qual o gargalo?” | No pico, o gerador de carga (8 workers no mesmo host) satura; as réplicas do chat ficam em 68–73% de 1 core. |
| “O que falta para produção?” | Outbox, TLS, backup, RDS, compose completo de front/chat e testes de caos. |
| “Qual o custo?” | ~US$ 39–43/mês para dois ambientes; ~US$ 117–128 em 3 meses. |
| “O que vocês fariam diferente?” | Isolar massa desde o início, medir mutação mais cedo e distribuir o conhecimento do front. |

---

## 6. Plano de contingência da demonstração

| Falha | Ação |
|---|---|
| Internet/AWS indisponível | Usar ambiente local (mesmo compose) |
| Keycloak não responde | Reiniciar container; se persistir, usar vídeo do login |
| Chat sem seed | Rodar script de seed; se falhar, mostrar relatório E2E e mensageria |
| Grafana fora | Mostrar prints e o relatório de escalabilidade |
| Projetor sem áudio | Narrar; vídeos têm legenda/roteiro |

---

## 7. Conclusão

A entrega evoluiu de **planejamento documental** para **execução medida**: 893 execuções, 98,32% de sucesso, evidências de resiliência e um pipeline que automatiza o ciclo. As lições aprendidas e o roteiro acima fecham o ciclo de gestão: o que foi feito, o que foi aprendido e como defender o resultado.
