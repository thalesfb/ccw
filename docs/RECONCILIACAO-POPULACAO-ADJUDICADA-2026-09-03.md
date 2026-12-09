# Reconciliação da População Adjudicada da Revisão Sistemática

**Adjudicação inicial:** 03/09/2026
**Reconciliação do escopo:** 14/10/2026; cobertura documental atualizada em 20/10/2026; identidade e anos bibliográficos reconciliados em 31/10/2026
**Atualização da cobertura MMAT:** 07/11/2026
**Commit da consolidação inicial:** `5d72bf6` (PR #55)
**Fonte versionada:** `research/exports/analysis/papers.csv`, `summary.json` e
`research/data/current_synthesis_scope.csv`
**Auditoria de identidade:** `research/exports/analysis/deduplication_identity_audit.csv`
**Ledger de decisões:** `research/data/adjudicated_population_decisions.csv`

## Escopo deste documento

Este documento descreve a população resultante das decisões de escopo aprovadas
no PR #54 e implementadas no PR #55, com a disposição atual registrada no
manifesto de escopo. Ele distingue a lista inicial de candidatos do núcleo
empírico provisório atual. A execução local do SQLite permanece útil para diagnóstico operacional,
mas não contém as decisões adjudicadas e não deve substituir os artefatos
versionados.

O manuscrito do TCC ainda é uma unidade de trabalho separada. Este documento
não autoriza inserir no TCC o histórico de PRs, discussões internas ou detalhes
de implementação que não sejam necessários ao relato científico.

Em 31/10/2026, uma reconciliação posterior confirmou 6952 como o mesmo artigo
de 155 e 6977 como a mesma tese de 8, além de corrigir os anos de publicação
dos registros 361 (2005) e 7001 (1997). Evidências e disposições estão em
`research/data/adjudicated_record_corrections.csv`. O corte 4,0 permanece
inalterado, sem nova seleção ou incorporação de estudos adicionais; por
isso, os 15 estudos abaixo continuam representando a seleção histórica.

O arquivo `research/data/prisma_population_reconciliation.csv` não é a fonte do
snapshot vigente. Ele preserva uma reconciliação histórica datada de
31/08/2026, com a população operacional anterior de 16 registros. Para os
valores atuais, devem ser usados o `summary.json`, o `papers.csv`, o escopo de
síntese e a auditoria de identidade indicados acima.

## Fluxo PRISMA vigente

<!-- ccw-sync:start flow -->
| Etapa | Quantidade | Interpretação |
| --- | --- | --- |
| Identificação | 11.904 | Registros no snapshot versionado |
| Duplicatas removidas | 29 | 27 por DOI/URL; 2 relatórios iguais confirmados manualmente |
| Triagem | 11.875 | 9.393 excluídos |
| Priorização histórica | 2.482 | 2.464 não avançaram sob as regras históricas: 2.459 por pontuação e cinco por escopo |
| Lista preliminar | 18 | 1 exclusão após resumo |
| Relatórios procurados | 17 | 2 não recuperados: Sokkhey e Zeng |
| Relatórios avaliados em texto completo | 15 | 1 protocolo excluído; 14 relatórios empíricos recuperados |
| Relatórios empíricos recuperados | 14 | Os 14 relatórios com texto recuperado; protocolo excluído não incluído |
| Estudos empíricos analisados | 14 | Os 14 relatórios recuperados; Sokkhey, sem cópia verificável, foi retirado após a defesa; corte 4,0 preservado |
<!-- ccw-sync:end flow -->

Dos **11.904 identificados**, 9.393 (78,91%) foram excluídos na triagem; 2.482
(20,85%) avançaram à priorização histórica; e 18 (0,15%) compuseram a lista
preliminar. Dos 11.875 registros triados, 79,10% foram excluídos. Entre os
2.482 priorizados, 2.464 (99,27%) não avançaram sob a regra anterior e 18
(0,73%) seguiram à lista preliminar. Os 15 estudos empíricos e as taxas de
seleção descrevem o fluxo histórico; não representam uma seleção revista nem uma medida de qualidade metodológica.

### Deduplicação

A reconciliação totaliza 29 duplicatas removidas antes da triagem. A auditoria
determinística confirmou 27 registros:

- 25 linhas excedentes em 25 grupos de DOI normalizado;
- 2 linhas excedentes em 2 grupos de URL exata;
- 0 linhas removidas apenas pela flag persistida do SQLite.

Além dessas linhas, a revisão manual confirmou dois relatórios iguais: 6952 →
155 (PDF idêntico) e 6977 → 8 (relação `IsIdenticalTo` da DataCite). Essas
duas decisões estão em ledger separado e completam o total PRISMA de 29.
Também há 177 grupos de título normalizado, com 257 excedentes brutos; após as
27 remoções DOI/URL, a auditoria registrou 232 excedentes apenas por título.
Esse total descreve candidatos, não duplicatas confirmadas: igualdade de
título, sem evidência adicional, não causa remoção automática. Os 257
excedentes brutos incluem as 27 linhas determinísticas; os dois relatórios
confirmados manualmente são contados uma única vez no total de 29.

## Como 16 registros se tornaram 18 candidatos na adjudicação inicial

A mudança não é uma simples substituição do número 16 por 18. A auditoria
histórica preservou um universo de 23 candidatos: 16 registros retidos no
snapshot operacional anterior e 7 overrides manuais. As oito decisões de
escopo aprovadas no PR #54 foram aplicadas em nível de linha:

| ID | Disposição na adjudicação inicial | Consequência |
| ---: | --- | --- |
| 14 | `include` | recuperado como candidato empírico provisório |
| 15 | `exclude_computational_centrality` | permanece fora por ausência de técnica computacional avaliada |
| 6915 | `include` | recuperado como candidato empírico provisório; publicações agregadas não são contadas novamente sem extração independente |
| 6918 | `exclude_temporal` | ano bibliográfico corrigido para 2014; fora do recorte 2015--2026 |
| 6919 | `include` | recuperado como candidato empírico provisório |
| 6922 | `exclude_document_type` | relatório final de projeto; não é estudo empírico elegível |
| 6925 | `exclude_outcome_specificity` | desfecho STEM composto sem resultado matemático separável |
| 6926 | `exclude_domain` | matemática é apenas variável preditora em estudo de educação moral |

Assim, o efeito líquido foi `16 - 1 + 3 = 18`. O ledger registra as fontes, a
regra aplicada, o estado da decisão e a data de verificação. A decisão de
escopo não é uma nota de qualidade e não substitui a avaliação metodológica.

## População retida e papel na síntese

Os 18 IDs do snapshot são:

```text
1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
14, 6915, 6916, 6917, 6919, 6920, 6921, 6923
```

O arquivo `current_synthesis_scope.csv` distingue atualmente 15 inclusões
empíricas provisórias, o registro 9 excluído após resumo, o relatório 6923 não
recuperado no fluxo histórico e o protocolo 6921 excluído após texto completo.
Os três últimos não integram o denominador empírico MMAT. A reconciliação de
14/10 registrava 14 conjuntos de respostas S1/S2; esse valor é histórico. Na
atualização de 07/11, os 15 registros têm respostas S1/S2: S1 recebeu Y nos
15, e S2 recebeu Y em 14 e CT em um. Onze têm apreciação por categoria; o
registro de Sokkhey conserva apenas o julgamento histórico, sem cópia verificável.
Os delineamentos de 5, 7 e 14 e a unidade/elegibilidade de 8 permanecem pendentes.
A disponibilidade atual de PDFs é uma dimensão distinta, registrada na
[matriz de cobertura](tcc/SOURCE-COVERAGE-AND-CONTRIBUTIONS.md).

O artigo identificado pelo ID 6918 não pertence à população atual: a fonte
institucional confirma o ano 2014, fora do recorte 2015--2026. A ocorrência
permanece auditável no export, mas não deve ser citada como estudo incluído.

## MMAT e referências

O ledger MMAT atual foi alinhado aos 18 registros para impedir que a tabela
histórica de 17 estudos seja usada como denominador atual. Essa etapa é
**preliminar**: os critérios, fontes e localizadores ainda exigem consolidação
e adjudicação pelo supervisor. Não há nota média, ranking ou conclusão de
qualidade metodológica final.

`research/exports/references/included_papers.bib` contém somente as referências
derivadas da população do pipeline. As referências teóricas, pedagógicas,
metodológicas e técnicas usadas na fundamentação do TCC permanecem na
bibliografia completa e não devem ser removidas por não pertencerem ao fluxo de
descoberta.

## Reprodução sem distribuir o SQLite

Os artefatos versionados podem ser verificados e regenerados sem distribuir o
banco local:

```bash
python -m research.src.validation.versioned_snapshot
python -m research.src.processing.adjudicated_snapshot --check
python -m research.src.processing.adjudicated_snapshot
```

O manifesto `research/exports/reports/reproducibility_manifest.json` registra os
hashes, o ledger de decisões, a separação entre o snapshot versionado e o
diagnóstico local do SQLite e a limitação da reavaliação MMAT.

## Histórico preservado

Os valores 9.431 identificados, 2.517 duplicatas e 17 incluídos pertencem à
execução histórica anterior. Eles continuam preservados para rastreabilidade,
mas não são contagens do snapshot vigente. A documentação legada
`docs/RECONCILIACAO-BASELINE-2026-08-31.md` deve ser lida com esse escopo
histórico; ela não substitui este documento.

## Próximas unidades

1. consolidar a recuperação das fontes e a adjudicação final do MMAT;
2. sincronizar o TCC com esta população, sem expor histórico interno de
   desenvolvimento;
3. revisar e reconstruir a apresentação Slidev a partir do TCC e dos artefatos
   vigentes.

> Atualização (14/11/2026): por decisão do autor, as respostas MMAT anteriores de Sokkhey et al. (2020) foram retiradas; o estudo permanece na seleção original sem apreciação MMAT, por falta de cópia verificável. O texto acima registra o estado da data do documento.
