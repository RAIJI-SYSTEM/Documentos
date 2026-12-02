# Apresentação do projeto Raiji

Slides consolidados a partir de toda a documentação do projeto
(`planos de texte/`, `Documentos-Entrega/`, `Documentos-Servicos/`,
diagramas C4, sequências e modelo de dados).

## Arquivos

| Arquivo | Uso |
|---|---|
| `Raiji-Apresentacao.pptx` | Versão editável (22 slides, 16:9, com notas do apresentador) |
| `Raiji-Apresentacao.pdf` | Versão para projetar, com fontes embutidas |
| `ROTEIRO-DE-APRESENTACAO.md` | Tempos, mensagens-chave, números e perguntas prováveis |
| `gerar_apresentacao.py` | Script que gera o `.pptx` (python-pptx) |

## Estrutura da apresentação

A primeira metade é dedicada à **proposta**; a segunda prova que ela funciona
e mostra como evolui.

1. Capa
2. Agenda
3. Contexto e problema
4. Proposta de valor
5. Públicos e personas
6. Jornada do usuário
7. Cenários de uso
8. Funcionalidades (42 casos de uso)
9. Diferenciais
10. Garantias do produto
11. Arquitetura
12. Estratégia de qualidade
13. Resultados dos testes
14. Cobertura e mutação
15. Resiliência e mensageria
16. Desempenho e escalabilidade
17. Observabilidade e CI/CD
18. Gestão, prazos e custos
19. Riscos e pendências
20. Evolução da proposta
21. Lições aprendidas
22. Conclusão / Obrigado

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

- Execuções e falhas: `planos de texte/10-resumo-de-teste.md`
- Cobertura: `planos de texte/03-relatorio-cobertura.md`
- Mutação: `planos de texte/07-relatorio-mutacao.md`
- Carga e 1×N: `planos de texte/06-relatorio-carga-escalabilidade.md` e `19-comparativo-1xN.md`
- Custos: `planos de texte/13-custos-e-riscos.md`
- Governança e commits: `planos de texte/21-governanca-gitflow-kanban.md`
- Evidências brutas: `Testes-2026-12-01/`, `testes/` e `Documentos-Servicos/_evidencias/`
