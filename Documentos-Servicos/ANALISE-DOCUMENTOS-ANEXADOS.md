# Análise dos documentos anexados

**Data:** 30/11/2026
**Objetivo:** verificar, para cada PDF/imagem enviado, se já existe um documento
equivalente no repositório atual. Quando existe, nada foi recriado. Quando não
existe, foi gerada uma versão alinhada ao código atual.

---

## 1. Resultado da verificação

| Documento anexado | Equivalente atual | Existe? | Ação |
|---|---|---|---|
| `Documento de Visão e Especificação do Sistema RajiMobi.pdf` | `planos de texte/17-visao-requisitos-arquitetura.md` e `Documentos-Servicos/AVXAE-CORE-MONOLITH/VISAO-E-REQUISITOS.md` | **Sim** | **Nada foi recriado** |
| `Plano de Gerenciamento de Projeto.pdf` | — | **Não** | **Criado** `PLANO-DE-GERENCIAMENTO-DE-PROJETO.md` |
| `raiji-casos-de-uso-completo(2).pdf` | `projetos/07-casos-de-uso/` (42 casos) | **Sim** | **Nada foi recriado** |
| `raiji-der-slide.pdf` | `Entidade relacionamento/` e `Documentos/Modelo-Dados/` | **Sim** | **Nada foi recriado** |
| `Raiji_Plano_de_Testes.pdf` | `planos de texte/01-plano-de-teste.md` | **Sim** | **Nada foi recriado** |
| `Untitled - Untitled.pdf` (Diário de Bordo) | — | **Não** | **Criado** `DIARIO-DE-BORDO.md` |
| Imagem `raiji-containers(4).png` (C4 containers) | `Documentos/Modelo-C4/`, `Modelo-C4-Mermaid/` e `Diagramas-C4-Completos/` | **Sim** | **Nada foi recriado** |
| Imagem `raiji-relacional-2.png` (DER) | `Entidade relacionamento/` | **Sim** | **Nada foi recriado** |

---

## 2. Por que os documentos existentes não foram recriados

Os PDFs anexados são de uma **versão anterior/planejada** do projeto e não
descrevem o código atual:

| Tema | PDF antigo | Projeto atual |
|---|---|---|
| Mensageria | Kafka / Redis | **RabbitMQ** (sem Kafka/Redis) |
| Chat | Node.js + Socket.IO + Redis | **Bun + Fastify + MongoDB** |
| Armazenamento | MinIO | **RustFS/S3** |
| Testes | Jest, K6, PIT | **Vitest, Playwright, Locust, StrykerJS** |
| Modelo de dados | 8 entidades conceituais (`usuario`, `motorista`, `item`, `espaco_carga`, `mensagem` etc.) | **22 tabelas PostgreSQL + 6 coleções MongoDB** |
| Funcionalidades | PIN de embarque, linhas recorrentes, POD, rastreio público, desvio de rota, filtros com IA | **não implementadas** no código atual |
| Nome | RajiMobi | **Raiji** |

Recriar os PDFs antigos “como estão” faria a documentação divergir do código.
Os documentos atuais já refletem o projeto recente e foram mantidos.

---

## 3. Documentos criados

### `PLANO-DE-GERENCIAMENTO-DE-PROJETO.md`

Não havia um plano de gerenciamento integrado. O documento cobre:

- identificação, problema, objetivo e valor;
- escopo dentro/fora do MVP atual;
- partes interessadas;
- abordagem e ciclo de vida;
- cronograma e marcos reais;
- papéis e RACI (resumo);
- riscos atuais;
- qualidade e testes;
- comunicação, mudanças e indicadores;
- situação atual e checklist de encerramento.

### `DIARIO-DE-BORDO.md`

Não havia um diário de bordo/registro de decisões. O documento reconstrói a
linha do tempo e registra as decisões **realmente adotadas**, incluindo as
mudanças em relação ao plano original (RabbitMQ em vez de Kafka, MongoDB em vez
de Redis, RustFS em vez de MinIO etc.).
