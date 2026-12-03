# Apresentação do projeto Raiji

Slides consolidados a partir da documentação do projeto, em uma versão
**simplificada e voltada à proposta** — sem termos técnicos de arquitetura,
cobertura ou infraestrutura no palco. Os detalhes ficam nos documentos de
evidência para a arguição.

## Arquivos

| Arquivo | Uso |
|---|---|
| `Raiji-Apresentacao.pptx` | Versão editável (28 slides, 16:9, com notas do apresentador) |
| `Raiji-Apresentacao.pdf` | Versão para projetar, com fontes embutidas |
| `ROTEIRO-DE-APRESENTACAO.md` | Tempos, mensagens-chave, números e perguntas prováveis |
| `gerar_apresentacao.py` | Script que gera o `.pptx` (python-pptx) |
| `assets/` | Diagramas ER e sequências usados nos slides |
| `diagramas-simplificados/` | Diagramas de arquitetura simplificados (contexto, serviços, módulos e dados) |
| `gerar-diagramas-simplificados.py` | Script que gera os diagramas simplificados |

## Estrutura da apresentação

O foco é a proposta: o que o Raiji propõe, para quem, como funciona e o que já
está pronto. A parte técnica aparece apenas como consequência.

1. Capa
2. Agenda
3. O problema
4. A proposta
5. Para quem
6. Como funciona
7. Na prática
8. Por que o Raiji é diferente
9. Confiança
10. O que já está funcionando
11–20. Anexo: arquitetura simplificada, ER e sequências
21–27. Anexo: um slide por tipo de teste
28. Conclusão / Obrigado

## Regenerar

```bash
cd Apresentacao
python3 gerar_apresentacao.py

# PDF (opcional)
soffice --headless --convert-to pdf Raiji-Apresentacao.pptx --outdir .
```

Requisitos: Python 3 e `python-pptx` (`pip install python-pptx`).
O PDF usa a fonte **Inter**; se ela não estiver instalada na máquina que for
editar o `.pptx`, o PowerPoint substitui automaticamente sem quebrar o layout.

## Fonte dos números

- Casos de uso e públicos: `17-visao-requisitos-arquitetura.md`
- Execuções e falhas: `planos de texte/10-resumo-de-teste.md`
- Jornadas completas: `Testes-2026-12-01/FRONT-PWA/`
- Custos: `planos de texte/13-custos-e-riscos.md`
- Pendências: `Documentos-Servicos/CHECKLIST-ENTREGA-FINAL.md`
