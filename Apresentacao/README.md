# Apresentação do projeto Raiji

Slides consolidados a partir da documentação do projeto, em uma versão
**simplificada e voltada à proposta** — sem termos técnicos de arquitetura,
cobertura ou infraestrutura no palco. Os detalhes ficam nos documentos de
evidência para a arguição.

## Arquivos

| Arquivo | Uso |
|---|---|
| `Raiji-Apresentacao.pptx` | Versão editável (17 slides, 16:9, com notas do apresentador) |
| `Raiji-Apresentacao.pdf` | Versão para projetar, com fontes embutidas |
| `ROTEIRO-DE-APRESENTACAO.md` | Tempos, mensagens-chave, números e perguntas prováveis |
| `gerar_apresentacao.py` | Script que gera o `.pptx` (python-pptx) |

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
9. Onde o Raiji se posiciona
10. Confiança
11. O que já está funcionando
12. Qualidade: o que foi testado
13. Como o Raiji pode se sustentar
14. Quem construiu o Raiji
15. O que ainda precisa melhorar
16. Próximos passos
17. Conclusão / Obrigado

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
