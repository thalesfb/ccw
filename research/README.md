# 📚 Revisão Sistemática da Literatura - CCW Research

<!-- ccw-sync:start snapshot -->
Corte da busca: 31/08/2026; adjudicação inicial: 03/09/2026; reconciliação do escopo: 20/10/2026; reconciliação de identidade e ano: 31/10/2026; cobertura documental registrada: 20/10/2026; PDFs locais conferidos por hash: 29/10/2026.

O snapshot registra 11.904 registros identificados e 29 duplicatas removidas: 27 por identidade DOI/URL e 2 relatórios confirmados manualmente como repetidos. Foram 11.875 registros únicos na triagem, dos quais 9.393 foram excluídos (79,10%). 2.482 avançaram à priorização histórica (20,90% da triagem); 2.464 não avançaram sob a regra histórica (99,27%). O corte 4,0 permanece inalterado e o relato descreve o conjunto adotado nesta versão. A priorização histórica encaminhou 18 registros à lista preliminar (0,73%), não a inclusões finais: 14 estudos empíricos analisados, todos com relatório recuperado (14 relatórios); Sokkhey, sem cópia verificável, integrava a seleção original e foi retirado após a defesa. Houve 1 exclusão após resumo. Dos 17 relatórios procurados, 2 não foram recuperados (Sokkhey (2020) e Zeng (2025)); 15 foram avaliados em texto completo, incluindo 1 protocolo excluído. Nas 14 avaliações MMAT dos estudos com texto recuperado, S1 recebeu 14 Y e S2 recebeu 13 Y e 1 CT; o autor conferiu essas respostas. Sokkhey, sem cópia verificável do texto completo, foi retirado do conjunto analisado sem apreciação MMAT. Nos três estudos de métodos mistos, o autor não conferiu separadamente as respostas dos componentes qualitativo e quantitativo; elas permanecem identificadas como assistidas por IA. Não há escore agregado.
<!-- ccw-sync:end snapshot -->

Em 20/10/2026, a conferência suplementar do texto integral do registro excluído
após o resumo confirmou a decisão de escopo; não criou uma nova etapa nem
alterou as contagens do fluxo PRISMA.
A apreciação atual registra 14 estudos com texto recuperado; Sokkhey permanece na seleção original sem apreciação MMAT, por falta de cópia verificável do texto completo. O estudo 8 (tese de MacLellan) é apreciado nos componentes matemáticos dos capítulos 5–6, e os estudos 5, 7, 8 e 14 usam rotas descritas no TCC. Os snapshots anteriores são históricos.

A reconciliação detalhada da população vigente, incluindo deduplicação, decisões
de escopo e separação entre candidatos empíricos e contexto, está em
[`docs/RECONCILIACAO-POPULACAO-ADJUDICADA-2026-09-03.md`](../docs/RECONCILIACAO-POPULACAO-ADJUDICADA-2026-09-03.md).

O manifesto histórico [`research/data/protocol_execution_2025.json`](data/protocol_execution_2025.json) preserva a estratégia e os limites da execução de 2025. Ele é evidência histórica, não a fonte de verdade do snapshot atual; em particular, registra a divergência não resolvida entre 2.517 duplicatas reportadas e `total_removed=2494` no artefato SQLite histórico.

## 🎯 Visão Geral

Sistema modular para revisão sistemática da literatura em educação matemática com técnicas computacionais, com relato orientado pelo PRISMA 2020.

O software e seus testes verificam operações e contratos documentais. A seleção
científica e a cobertura das fontes têm os limites descritos no registro vigente.
As respostas MMAT de 14 estudos com texto recuperado foram propostas com apoio de
ferramentas de IA e conferidas pelo autor em 13/11/2026 contra as evidências
localizadas; a apreciação é apresentada por critério, sem escore agregado. Um
teste aprovado não certifica validade metodológica.

---

## ⚡ Quick Start

```bash
# A partir da raiz deste checkout, com o ambiente Python ativado
python -m pip install -r research/requirements.txt

# Conferir os artefatos versionados, sem nova busca nem SQLite
python -m research.src.validation.versioned_snapshot
python -m research.src.validation.derived_assets --check
python -m research.src.processing.adjudicated_snapshot --check
python scripts/sync_project_docs.py --check
```

Uma nova coleta é uma operação diferente: consulta APIs, grava o SQLite local e
pode gerar resultados distintos. Se for deliberadamente necessária, configure
as credenciais localmente, sem publicá-las, e use:

```bash
python -m research.src.cli run-pipeline
```

`export` lê esse banco e escreve os relatórios. Não o execute para simplesmente
conferir os arquivos de referência. Qualquer regeneração ou reclassificação
exige revisão das diferenças e de todos os consumidores, conforme
[`DOCUMENTATION_SYNC.md`](../docs/tcc/DOCUMENTATION_SYNC.md).

O exportador sincroniza automaticamente as seis visualizações canônicas para
`results/tcc/images/` e `presentation/public/images/`. O CI compara esses
arquivos por SHA-256 e valida o manifesto versionado
`research/exports/reports/derived_assets_manifest.json`. Se uma alteração no
código ou nos dados versionados puder mudar os gráficos, execute
`python -m research.src.validation.derived_assets --sync` após regenerar o
export e versione as alterações produzidas.

---

## 🏗️ Arquitetura do Sistema

```text
research/
├── src/                          # Código fonte modular
│   ├── config.py                 # Configuração centralizada
│   ├── cli.py                    # CLI principal
│   ├── database/                 # Gerenciamento SQLite
│   │   ├── manager.py            # Interface do banco
│   │   └── schema.py             # Schema + migrations
│   ├── ingestion/                # Coleta de dados
│   │   ├── semantic_scholar.py  # Semantic Scholar API
│   │   ├── openalex.py           # OpenAlex API
│   │   ├── crossref.py           # Crossref API
│   │   └── core.py               # CORE API (instável)
│   ├── processing/               # Processamento de dados
│   │   ├── dedup.py              # Identidade DOI/URL + auditoria de títulos
│   │   ├── scoring.py            # Score de relevância
│   │   ├── selection.py          # Filtragem e priorização operacional
│   │   └── language_utils.py     # Detecção de idioma
│   ├── analysis/                 # Análise e visualização
│   │   ├── visualizations.py     # Gráficos PRISMA
│   │   └── reports.py            # Relatórios HTML
│   ├── exports/                  # Exportação de dados
│   │   └── excel.py              # Excel + CSV + JSON
│   └── pipeline/                 # Orquestração
│       └── run.py                # Pipeline completo
├── tests/                        # Testes automatizados
│   ├── test_prisma_stages.py     # Regras de estágios implementadas no software
│   ├── test_adjudicated_snapshot.py # Replay dos artefatos versionados
│   └── test_documentation_sync.py # Contrato de coerência documental
├── exports/                      # Saídas versionadas do snapshot
│   ├── analysis/                 # Dados estruturados
│   ├── visualizations/           # Gráficos PNG
│   └── reports/                  # HTMLs e manifestos da revisão
├── data/                         # Escopo, fontes, protocolo e apreciação MMAT
├── private/                      # Acervo operacional privado; não versionado
└── systematic_review.sqlite      # Diagnóstico operacional local; não é o snapshot publicado
```

---

## 🔍 Metodologia PRISMA

### Bases de Dados Integradas

| API | Cobertura registrada no pipeline |
|-----|----------------------------------|
| **Semantic Scholar** | Computação e busca multidisciplinar |
| **OpenAlex** | Busca multidisciplinar de publicações |
| **Crossref** | Metadados de DOI |
| **CORE** | Busca de textos em acesso aberto |

Não há, nesta documentação versionada, janela de observação e denominador
reprodutível para publicar taxas de sucesso por API. Por isso, a disponibilidade
dos conectores não é apresentada como desempenho medido.

### Estratégia de Busca

**72 queries bilíngues estruturadas** (48 inglês + 24 português) combinando:

**Termos Primários** (6 termos - domínio educacional):

- "mathematics education", "math learning", "mathematics teaching"
- "educação matemática", "aprendizagem matemática", "ensino de matemática"

**Termos Secundários** (22 termos - técnicas computacionais):

- Machine learning, artificial intelligence, deep learning, neural networks
- Adaptive learning, personalized learning, intelligent tutoring systems
- Learning analytics, educational data mining, predictive analytics
- Student modeling, competency identification, automated assessment
- E mais 10 termos relacionados

### Critérios de Seleção

Os itens abaixo são os critérios planejados para o protocolo da revisão. Eles
não devem ser confundidos com gates que foram efetivamente aplicados a cada
registro no snapshot operacional.

**Critérios planejados de inclusão (não equivalentes aos gates executados)**:

- Publicações acadêmicas revisadas por pares no intervalo 2015--2026
- Foco em técnicas computacionais + educação matemática
- Metodologia e evidências empíricas claras
- Idiomas: inglês ou português

**Regras efetivamente aplicadas no snapshot vigente**:

- na triagem, heurísticas de resumo/metadados excluíram abstracts muito curtos,
  ausência de sinais metodológicos, conteúdo não relacionado e itens não
  científicos;
- o seletor automático exigiu `year_range`, `math_focus` e
  `computational_techniques`;
- idioma e presença de abstract foram registrados, mas não foram gates
  obrigatórios nessa configuração (`abstract_required=false`);
- a priorização operacional aplicou score de relevância `>=4,0`, seguida da auditoria
  manual dos 23 candidatos e dos sete overrides registrados no ledger.

Revisão por pares, tipo documental, texto completo e evidência empírica
continuam critérios de confirmação científica: a seleção operacional não os
verificou individualmente para todos os 18 registros. Essa distinção explica
por que o conjunto atual é chamado de operacional/provisório e por que o MMAT
e a adjudicação dos overrides permanecem sob revisão.

**Critérios planejados de exclusão**:

- Metodologia insuficiente (abstract <50 palavras)
- Foco não-educacional (biologia, física sem contexto educacional)
- Conteúdo não-científico (editoriais, comentários)
- Baixa relevância (score <4.0)

### Fluxo PRISMA

O fluxo operacional documentado é: identificação → remoção determinística de
registros com identidade repetida → triagem → priorização operacional →
adjudicação de escopo. A priorização operacional não corresponde à avaliação
de elegibilidade de relatórios em texto completo do PRISMA 2020; por isso, as
contagens vigentes abaixo não são apresentadas como se reproduzissem esse
fluxo padrão.

**Snapshot operacional pré-adjudicação (31/08/2026; histórico)**:

- **Identificação**: 11.904 registros brutos no snapshot operacional
- **Deduplicação determinística**: 27 registros removidos (25 DOI + 2 URL exata; um grupo de URL é misto quanto ao DOI)
- **Triagem**: 11.877 registros; 9.391 excluídos; 2.486 encaminhados à priorização operacional
- **Priorização operacional pré-adjudicação**: 2.486 registros; 2.470 excluídos; 16 retidos antes da adjudicação
- **Auditoria de candidatos**: 23 candidatos operacionais; 7 overrides manuais registrados, dos quais 4 aguardam adjudicação de escopo
- **Auditoria de identidade**: 25 excedentes DOI e 2 excedentes URL removidos deterministicamente; a auditoria bruta tem 257 excedentes em títulos, dos quais 232 permanecem apenas por título após a remoção DOI/URL e sem remoção automática
- **Retidos antes da adjudicação**: 16 registros operacionais; 15 eram provisoriamente empíricos (6918 em hold por conflito temporal) e o protocolo 6921 permanecia contextual

As oito decisões que alteram a população atual estão no ledger
research/data/adjudicated_population_decisions.csv. Elas aplicam as regras de
domínio, centralidade computacional, completude empírica, especificidade do
desfecho e tipo documental. O efeito não é uma simples troca de 16 por 18:
três registros foram recuperados para a população, um foi retirado por ano
fora do recorte e os demais permaneceram excluídos por razões científicas
explícitas. O SQLite permanece local e não versionado; para reconstituir o
snapshot sem distribuir o banco, use os exports versionados e
research/src/processing/adjudicated_snapshot.py.

**População do snapshot de busca (03/09/2026), com escopo atualizado em 20/10/2026**:

- **Reconciliação de 31/10/2026**: 11.904 registros identificados; 29 duplicatas removidas (27 por DOI/URL e 2 relatórios repetidos confirmados manualmente); 11.875 registros únicos na triagem.
- **Triagem**: 9.393 excluídos; 2.482 avançaram à priorização histórica (20,85% da identificação e 20,90% da triagem).
- **Prioridade histórica**: 2.464 dos 2.482 registros não avançaram sob as regras então usadas (99,27%; 2.459 por pontuação e cinco por outros motivos de escopo); 18 seguiram à lista preliminar (0,73%). O corte 4,0 permanece inalterado.
- **Fluxo atual de recuperação**: 1 registro excluído após resumo; 17 relatórios procurados; 2 sem cópia verificável; 15 avaliados em texto completo; 1 protocolo excluído e 14 relatórios empíricos recuperados. A seleção original mantém 15 estudos, incluindo Sokkhey sem cópia verificável.
- **Percentuais**: 78,91% dos identificados foram excluídos na triagem; 79,10% dos registros triados foram excluídos; 0,15% dos identificados chegaram à lista preliminar; 0,13% compõem a seleção original empírica.
- **Identidade**: a auditoria determinística removeu 25 excedentes DOI + 2 URL; a reconciliação manual confirmou mais 2 relatórios iguais. A auditoria de título sinalizou 257 excedentes brutos e 232 após as 27 remoções DOI/URL; títulos sem confirmação de identidade não foram removidos automaticamente.

**Baseline histórico (25/11/2025; não vigente)**:

- **Identificação**: 9.431 registros coletados
- **Duplicatas Removidas**: 2.517 (26,6%)
- **Screening**: 6.914 linhas preservadas
- **Elegibilidade**: 1.883 avaliados em profundidade (excluídos na elegibilidade: 1.866 / 99,1%)
- **Incluídos**: 17 estudos (pontuação de relevância ≥ 4,0)

Os contadores históricos acima são preservados para rastreabilidade e não
validam a execução atual. O manifesto histórico registra a divergência entre
2.517 duplicatas documentadas e `total_removed=2494` no único resumo SQLite
preservado da execução original. Os rótulos de etapas desse relato de 2025 são
mantidos como reconstrução histórica e não devem ser transferidos para o fluxo
operacional vigente.

Para conferir o snapshot publicado, consulte
`research/exports/reports/summary.json` e valide sua correspondência com o CSV
e o registro de escopo:

```bash
python -m research.src.validation.versioned_snapshot
python -m research.src.processing.adjudicated_snapshot --check
```

Para diagnóstico da execução no SQLite local, use os comandos abaixo. Essas
contagens podem divergir do snapshot publicado quando o banco não incorpora as
decisões adjudicadas; não devem substituir os números versionados no TCC:

```bash
# Mostrar contagens PRISMA diretamente do banco
python -m research.src.cli stats

# Ou consultar via SQL:
sqlite3 research/systematic_review.sqlite "SELECT COUNT(*) FROM papers;"
sqlite3 research/systematic_review.sqlite "SELECT COUNT(*) FROM papers WHERE selection_stage='included';"
```

Arquivos de exportação e relatórios em `research/exports/` contêm as versões
renderizadas (CSV/HTML/PNG) usadas para publicações e para o README. Sempre
consulte esses artefatos para números fixos gerados em uma execução específica.

---

## 🚀 Como Usar

### CLI Completo

```bash
# Nova coleta com parâmetros explícitos; altera o banco operacional
python -m research.src.cli run-pipeline --apis semantic_scholar openalex crossref core --min-score 4.5 --limit-per-query 100

# Ver estatísticas
python -m research.src.cli stats

# Mostrar amostra de papers
python -m research.src.cli show

# Importar dados externos
python -m research.src.cli import-csv dados.csv

# Exportar com relatórios e visualizações
python -m research.src.cli export -o research/exports/

# Exportar incluindo extração de texto completo dos PDFs
python -m research.src.cli export --fetch-fulltext

# Extrair apenas artigos sem full_text no banco
python -m research.src.cli export --fetch-fulltext --only-missing

# Normalizar estágios PRISMA (se necessário)
python -m research.src.cli normalize-prisma
```

### Utilitários de Auditoria (Centralizados no CLI)

Use estes comandos em vez dos scripts avulsos em `tools/` e `research/scripts/`:

```bash
# Auditoria cruzada DB → Exports → PTC (legado; ver observação abaixo)
python -m research.src.cli audit

# Diagnóstico de consistência entre o SQLite local e seus exports
python -m research.src.cli validate-exports

# Checagem ampla de exports, incluindo parsing dos relatórios HTML
python -m research.src.cli check-exports

# Verificação de duplicatas/ausências/irrelevância no CSV (gera CSV de relatório)
python -m research.src.cli verify-papers --csv research/exports/analysis/papers.csv

# Regenera summary.json a partir do banco operacional local, não do snapshot versionado
python -m research.src.cli regenerate-summary

# Gera o manifesto versionado do snapshot sem copiar o SQLite para o Git
python -m research.src.cli generate-manifest

# Diagnostica por que um paper foi incluído (busca por título)
python -m research.src.cli diagnose-included --title "parte do título"
```

> atômico próprio, use `validate-exports`, `check-exports`, `verify-papers` e
> `generate-manifest`, que são os checks executados e registrados nesta
> reconciliação.

O manifesto e os exports representam o snapshot sem distribuir o SQLite. O
escopo de hashes do manifesto é o snapshot de pesquisa; a reconciliação
editorial e os artefatos compilados do TCC aparecem como documentos
acompanhantes, verificados pelos PRs que os possuem. O arquivo de referências
derivadas do pipeline é `research/exports/references/included_papers.bib` e
contém os 18 registros shortlistados, não 18 estudos incluídos. O núcleo
empírico vigente tem 15 estudos; um registro aguarda texto integral, um
foi excluído após resumo e um protocolo após texto completo. Referências
pedagógicas, metodológicas, de avaliação e técnicas usadas na fundamentação
permanecem na bibliografia completa do TCC; são externas ao conjunto da revisão
e não entram na contagem PRISMA.

`check-exports` ainda pode listar grupos repetidos no banco bruto. Isso é
esperado: a fonte SQLite local preserva as linhas de ingestão e não é
versionada. Para o fluxo PRISMA, a auditoria usa DOI normalizado (incluindo
variações de caixa e pontuação), URL exata como chave independente e a união
dessas identidades; um dos grupos de URL é misto quanto à presença de DOI.
Por isso os números científicos vigentes são 25 grupos DOI, 2 grupos URL e 27
linhas removidas no export analítico. O CSV exportado é a representação
deduplicada usada nas etapas seguintes.

Observação: os scripts antigos `tools/*.py` e `research/scripts/*.py` estão
obsoletos e serão removidos em breve. Todos os fluxos foram centralizados no
CLI.

### Uso Programático

```python
from research.src.pipeline.run import SystematicReviewPipeline
from research.src.config import load_config

config = load_config()
pipeline = SystematicReviewPipeline(config)

# Pipeline completo
results = pipeline.run_full_pipeline(
    export=True,
    min_relevance_score=4.0
)

# Ou por etapas
pipeline.generate_search_queries()
pipeline.collect_data(apis=["semantic_scholar", "openalex"])
pipeline.process_data()
pipeline.apply_selection_criteria(min_relevance_score=4.5)
files = pipeline.export_results()
```

---

## 📊 Outputs Gerados

### Arquivos de Exportação

**Em `research/exports/`** (arquivos fixos, data no conteúdo):

1. **summary_report.html**: Relatório resumido com estatísticas gerais
2. **papers_report_included.html**: Lista de papers incluídos com detalhes
3. **gap_analysis.html**: Análise de lacunas de pesquisa
4. **index.html**: Índice navegável de todos os relatórios

**Em `research/exports/analysis/`**:

- `papers.xlsx`: Dados completos em Excel
- `papers.csv`: Dados em CSV
- `papers.json`: Dados em JSON

**Em `research/exports/visualizations/`**:

- `prisma_flow.png`: Diagrama de fluxo PRISMA
- `selection_funnel.png`: Funil de seleção
- `papers_by_year.png`: Distribuição temporal
- `techniques_distribution.png`: Técnicas computacionais
- `database_coverage.png`: Cobertura por API
- `relevance_distribution.png`: Distribuição de relevância

### Dados nos Papers Incluídos

Cada paper incluído registra:

- **Sinais/critérios registrados**: year_range, language, math_focus,
  computational_techniques; nem todos são gates obrigatórios no snapshot atual
- **Pontuação de relevância**: 0–10 (incluídos ≥ 4,0)
- **Motivo de inclusão**: Lista de critérios que qualificaram o paper
- **Fonte**: API de origem (semantic_scholar, openalex, crossref, core)
- **Metadados completos**: título, abstract, autores, ano, DOI, etc.

---

## 📄 Extração de Texto Completo

### Funcionalidade Integrada

A partir da versão atual, a extração de texto completo dos PDFs foi **integrada ao comando `export`**, eliminando a necessidade de executar comandos separados. O sistema agora oferece:

**Uso**:

```bash
# Exportar + extrair texto completo de todos os papers
python -m research.src.cli export --fetch-fulltext

# Processar apenas papers sem texto já extraído (incremental)
python -m research.src.cli export --fetch-fulltext --only-missing
```

### Estratégias de Extração

O sistema utiliza múltiplas estratégias para maximizar a taxa de sucesso:

1. **Resolvedores de PDF**:
   - IEEE Stamp URLs (papers do IEEE Xplore)
   - Unpaywall API (open access papers)
   - Crossref metadata links
   - CORE API (repositórios acadêmicos)
   - HTML scraping para publishers open access

2. **Fallbacks Inteligentes**:
   - Tentativa de múltiplos protocolos (HTTPS → HTTP)
   - Rotação de User-Agents
   - Cache de resultados para evitar reprocessamento

3. **Validação Robusta**:
   - Verificação HEAD antes do download completo
   - Detecção de content-type (PDF vs HTML)
   - Extração de texto com PyPDF2 + pdfplumber

### Informações nos Relatórios

Os relatórios HTML gerados agora incluem:

**Em `summary_report.html`**:
- Card de cobertura com percentual de extração
- Total de papers extraídos vs falhas
- Top 5 causas de falha mais frequentes

**Em `papers_report_included.html`**:
- Badge de status (✅ Extraído / ❌ Não extraído)
- Tamanho do texto extraído (em KB)
- Palavras-chave detectadas automaticamente
- Motivos de falha quando aplicável

### Situação Atual da Recuperação e da Apreciação

A taxa de extração automática do pipeline descreve o processamento técnico do
snapshot e não equivale à recuperação ou à avaliação científica de fontes
primárias. A conferência de cobertura de 29/10/2026 identifica 16 PDFs locais
entre os 18 candidatos; faltam os registros 3 e 6923. A seleção original mantém
15 estudos empíricos; a apreciação atual abrange 14 fontes recuperadas, com
respostas conferidas pelo autor em 13/11/2026. Sokkhey permanece na seleção
original sem apreciação MMAT, por falta de cópia verificável do texto completo; Zeng não recebeu respostas.
Os estudos 5, 7, 8 e 14 têm rotas operacionais com limitações explícitas. O replay
textual congelado cobre 12 fontes e 484 trechos, não os 16 PDFs atuais. Consulte a
[matriz de cobertura](../docs/tcc/SOURCE-COVERAGE-AND-CONTRIBUTIONS.md) para
localizadores e limites, sem converter disponibilidade em elegibilidade.

**Principais Causas de Falha**:
- `connection_exhausted`: Timeout após múltiplas tentativas
- `head_error`: Erro na verificação HEAD do URL
- `ieee_no_fallback_link`: IEEE sem link de fallback disponível
- `html_no_pdf_link`: Página HTML sem link direto para PDF

### Cache e Persistência

- **Cache JSON**: `research/exports/full_texts_cache.json`
- **Banco de dados**: Campo `full_text` na tabela `papers`
- **Incremental**: Flag `--only-missing` processa apenas novos papers

---

## 🧪 Testes Automatizados

### Executar Testes

```bash
# A partir da raiz do repositório, sem o teste de rede
python -m pytest research/tests -m "not integration" -q

# Regras de estágios implementadas no software
python -m pytest research/tests/test_prisma_stages.py -v

# Coerência documental e contagens mostradas na defesa
python -m pytest research/tests/test_documentation_sync.py research/tests/test_defense_consistency.py -q
```

### Suite de Testes

**`test_prisma_stages.py`** verifica contratos de software, não certifica PRISMA:

- Critérios de inclusão/exclusão
- Fases PRISMA (screening, eligibility, inclusion)
- Consistência de estatísticas
- Registro de motivos de exclusão/inclusão

**`test_versioned_snapshot.py`** e **`test_adjudicated_snapshot.py`** verificam
o material versionado e o replay das decisões registradas, sem validar o mérito
científico dessas decisões. **`test_documentation_sync.py`** exercita a atualização
dos trechos espelhados e a detecção de revisões desatualizadas. A suíte não
substitui a leitura das fontes, a revisão humana ou a defesa dos argumentos.

---

## ⚙️ Configuração

### Variáveis de Ambiente (.env)

```bash
# APIs (opcionais - funcionam sem chaves)
SEMANTIC_SCHOLAR_API_KEY=your_key
CORE_API_KEY=your_key
USER_EMAIL=your_email@domain.com

# Rate limits (segundos entre requests)
SEMANTIC_SCHOLAR_RATE_DELAY=4.0
OPENALEX_RATE_DELAY=6.0
CROSSREF_RATE_DELAY=4.0
```

### Personalizar Termos de Busca

Edite `research/src/config/search_terms.py`:

```python
# Adicionar novos termos
COMPUTATIONAL_TECHNIQUES_EN.append("new_technique")
EDUCATIONAL_CONTEXTS_PT.append("novo_contexto")

# Sistema gera automaticamente todas as combinações
```

---

## 🔧 Funcionalidades Técnicas

### Sistema de Cache Inteligente

- Cache local por query em JSON
- Speedup até 22x em execuções repetidas
- Evita sobrecarga nas APIs
- Armazenamento eficiente por fonte

### Deduplicação Avançada

O módulo contém helpers legados para uma estratégia em três níveis, mas essa
não é a lógica usada para reconstruir o snapshot vigente. O caminho canônico
da execução atual usa `find_duplicates()` para identificar identidade exata por
DOI normalizado e URL exata; a exportação remove a união dessas identidades e
preserva um CSV linha a linha dos representantes e excedentes.

**Helpers legados/documentais**:

1. DOI/URL idênticos (remoção direta)
2. Similaridade TF-IDF de títulos (limiar 0,9)
3. Preservação da melhor fonte (DOI > abstract completo)

A similaridade de título continua apenas como auditoria de candidatos no
snapshot atual: títulos iguais podem representar versões ou obras distintas e
não são removidos automaticamente.

### Scoring Multi-Critério

O score é uma escala operacional limitada a 0--10, baseada em sinais de
domínio matemático, técnica computacional, sinais metodológicos, recência e
metadados (por exemplo, comprimento do resumo, DOI e indicador simplificado de
veículo). Ele não mede qualidade metodológica, impacto, citações ou H-index.
No snapshot vigente, os valores observados variaram de 0 a 4,5, sem
renormalização. O corte `>=4,0` foi aplicado à soma ponderada para manter o
registro como candidato à leitura, sujeito aos demais critérios. A manutenção
do corte e do conjunto foi confirmada com a orientação. O PTC e o código
registram o valor, mas não uma calibração ou justificativa empírica para a
escolha exata de 4,0. Não se trata de percentual ou nota de qualidade científica.

### Detecção Robusta de Idioma

**Estratégia híbrida**:

1. `langdetect` em título + abstract + keywords
2. Fallback regex para português/inglês
3. Cache de resultados para performance

### Logging Estruturado

**Único arquivo de log ativo**:

- `research/logs/ingestion.base.log`: Log consolidado de todas as operações
- Rotação automática quando atinge 10MB
- 3 backups mantidos
- Formato: `timestamp | level | module | message`

---

## 🐛 Troubleshooting

### Problemas Comuns

**Rate Limiting (HTTP 429)**:

```bash
# Aumentar delays no .env
SEMANTIC_SCHOLAR_RATE_DELAY=6.0
OPENALEX_RATE_DELAY=8.0
```

**Logs Detalhados**:

```bash
# Habilitar debug
export DEBUG=1
python -m research.src.cli run-pipeline
```

**Performance Lenta**:

- Usar cache em execuções subsequentes (automático)
- Reduzir número de queries (`--limit-per-query 50`)
- Usar apenas APIs estáveis (`--apis semantic_scholar openalex`)

---

## 📈 Métricas de Qualidade

### Indicadores do snapshot e limites das métricas operacionais

- **Taxa de sucesso das APIs**: não reportada; não há janela e denominador versionados para reproduzir o cálculo
- **Tempo de execução**: depende das APIs, dos limites e do cache; não há benchmark versionado nesta referência
- **Deduplicação**: 29 registros removidos no fluxo vigente (27 por DOI/URL, sendo 25 excedentes por DOI e 2 por URL exata, e 2 relatórios repetidos confirmados manualmente); a flag persistida está zerada
- **Shortlist operacional**: 0,15% dos registros identificados (18/11.904)
- **Núcleo empírico incluído provisoriamente**: 0,13% dos registros identificados (15/11.904); proporção do snapshot, não estimativa de prevalência nem medida de eficácia
- **Recorte temporal**: 2015–2026, com 2026 parcial e corte da busca em 31/08/2026
- **Cache**: contadores acumulados e dependentes do histórico; não são uma métrica fixa de reprodutibilidade

### Qualidade dos Dados

- **Papers com abstract**: 11.885/11.904 (99,8%)
- **Papers com DOI**: 10.682/11.904 (89,7%)
- **Papers com ano preenchido**: 11.904/11.904 (100%) no banco bruto; 255 registros do export versionado estão fora do intervalo analítico 2015--2026 após a correção de 6918 para 2014
- **Reprodutibilidade**: o snapshot é representado por exports, manifesto e registros de decisões versionados; nova coleta pode variar. A apreciação MMAT atual abrange 14 estudos com texto recuperado, com respostas propostas por IA e conferidas pelo autor em 13/11/2026. Sokkhey (estudo 3) permanece na seleção original sem apreciação MMAT, por falta de cópia verificável do texto completo.

---

## 🎓 Contribuição para o TCC

### Entregáveis Prontos

1. ✅ Snapshot representado por exports versionados e manifesto de reprodutibilidade (o SQLite é local e não versionado)
2. ✅ Análises estatísticas automatizadas
3. ✅ Visualizações profissionais (PNG)
4. ✅ Relatórios HTML completos
5. ✅ Pipeline reexecutável e auditável

### Metodologia Científica

- ✅ Relato estruturado conforme as diretrizes PRISMA 2020 (não um registro prospectivo ou protocolo completo)
- ✅ Código e artefatos derivados versionados são públicos; o SQLite operacional é local, dois textos integrais não foram recuperados (Sokkhey e Zeng) e a apreciação MMAT é apresentada por critério para os 14 estudos com texto recuperado
- ✅ Reprodutibilidade do snapshot documentada por exports e manifesto
- ✅ Auditoria por exports e ledgers versionados
- ✅ Rastreabilidade dos 18 registros shortlistados e da decisão de escopo de cada um; isso não equivale a suporte arquivado para todas as afirmações do manuscrito

### Insights para o Protótipo

**Técnicas Mais Utilizadas**:

- Machine learning para modelagem
- Learning analytics para personalização
- Sistemas adaptativos baseados em competências
- Avaliação automatizada com feedback

**Lacunas Identificadas**:

- Integração de múltiplas técnicas
- Escalabilidade para grandes turmas
- Adaptação cultural e pedagógica
- Métricas padronizadas de avaliação

---

## 👥 Créditos

**Autor**: Thales Ferreira
**TCC - Ciência da Computação**
**Instituição**: IFC Videira
**Período**: 2025-2026

### 📚 Referências

- [PRISMA Guidelines](http://www.prisma-statement.org/)
- [Semantic Scholar API](https://api.semanticscholar.org/)
- [OpenAlex API](https://docs.openalex.org/)
- [Crossref API](https://github.com/CrossRef/rest-api-doc)
- [CORE API](https://core.ac.uk/docs/)

---

*📅 Última atualização documental: 14 de novembro de 2026*
*🟡 Status: snapshot histórico preservado | 15 estudos na seleção original, 14 textos recuperados | MMAT conferido por critério nos 14 estudos com fonte disponível*
