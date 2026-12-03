# GitHub Actions: publicação e validação

## Publicação em GitHub Pages

O workflow [publish-reports.yml](publish-reports.yml), denominado **Deploy
Reports to GitHub Pages**, executa após a conclusão bem-sucedida do workflow
**TCC quality** na `main` ou por acionamento manual. Assim, a publicação espera
os gates de qualidade, incluindo o build do LaTeX, antes de montar o site. Ele
publica relatórios previamente gerados e versionados. Não consulta o
SQLite nem executa uma nova coleta.

O job de preparação:

1. verifica os diretórios de relatórios e visualizações e os três relatórios
   HTML obrigatórios;
2. valida as seis imagens canônicas, suas cópias no TCC e na apresentação e o
   manifesto de entradas versionadas;
3. instala as dependências com `npm ci`, valida o conteúdo e compila o Slidev;
4. monta `_site/` com as páginas, exports e resultados versionados;
5. envia o artefato para o job de implantação em GitHub Pages.

```text
_site/
├── index.html
├── research/
│   ├── index.html
│   └── exports/
├── results/
│   ├── ptc/
│   └── tcc/
└── presentation/
```

O workflow separa fonte e exportação:

- [`presentation/slides.md`](../../presentation/slides.md) é a fonte do deck
  Slidev. O deploy compila essa fonte e publica `presentation/dist/` em
  `/ccw/presentation/`.
- O PPTX do TCC em
  [`results/tcc/presentation/`](../../results/tcc/presentation/) e o material do
  PTC em [`results/ptc/presentation/`](../../results/ptc/presentation/) são
  artefatos versionados mantidos separadamente. O PTC é histórico e não é
  fonte dos dados atuais.
- O export PPTX paralelo é produzido e validado por
  [`generate_tcc_presentation.py`](../../scripts/generate_tcc_presentation.py).
  O storyboard TCC em
  [`APRESENTACAO_TCC_SLIDES_CONTEUDO.md`](../../results/tcc/presentation/APRESENTACAO_TCC_SLIDES_CONTEUDO.md)
  é documentação de apoio: o gerador não lê storyboard nem arquivos TeX
  automaticamente.
- Slidev e gerador PPTX são fontes paralelas, sem sincronização automática.
  Mudanças compartilhadas exigem revisão e validação dos dois decks.
- `presentation/validate.mjs` valida os 25 slides do deck vigente; o job
  `tcc-editable-pptx-validation` valida separadamente o export editável paralelo
  de 19 slides.
- O build Slidev não incorpora PPTX local: o arquivo só chega ao Pages porque o
  job copia `results/ptc` e `results/tcc` para `_site/results/`.
- O deck da defesa em PPTX é exportado do próprio Slidev (`npm run export:pptx`,
  um slide em imagem por página e as notas do apresentador em cada slide). O job
  `presentation-validation` confere 24 slides e 24 notas e anexa o arquivo como
  artefato `defesa-tcc-pptx`; o deploy publica a mesma exportação em
  `/ccw/presentation/defesa-tcc.pptx`. Esse arquivo não é versionado
  (`presentation/exports/` está no `.gitignore`).

Após merge e deploy bem-sucedido, os endereços públicos esperados são [Slidev](https://thalesfb.github.io/ccw/presentation/),
[PPTX da defesa, exportado do Slidev](https://thalesfb.github.io/ccw/presentation/defesa-tcc.pptx),
[PPTX do TCC](https://thalesfb.github.io/ccw/results/tcc/presentation/ensino_personalizado_de_matematica_tcc.pptx)
e [PPTX histórico do PTC](https://thalesfb.github.io/ccw/results/ptc/presentation/ensino_personalizado_de_matematica.pptx).
Os URLs não confirmam publicação antes de um deploy concluído.

## Preparação dos artefatos

Para conferir a população publicada e as imagens sem distribuir o banco:

```bash
python -m research.src.validation.versioned_snapshot
python -m research.src.processing.adjudicated_snapshot --check
python -m research.src.validation.derived_assets --check
python scripts/sync_project_docs.py --check
```

O último comando verifica os blocos documentais gerados e os vínculos da revisão
de consistência dos resumos e imagens. O job `source-validation` de `TCC quality`
executa essa conferência em modo somente leitura. Após mudar os insumos, siga o
[contrato de sincronização](../../docs/tcc/DOCUMENTATION_SYNC.md): atualizar
blocos não renova automaticamente a revisão dos resumos manuais. O controle
detecta desatualização, mas não certifica validade científica ou aprovação humana.

Quando necessário, regenere os relatórios a partir do snapshot adjudicado:

```bash
python -m research.src.processing.adjudicated_snapshot
```

Revise e versione os artefatos produzidos em um PR. O SQLite permanece local;
não deve ser comitado para viabilizar a publicação. Uma exportação de execução
local precisa incorporar as decisões científicas aplicáveis antes de substituir
o snapshot publicado.

O comando `python -m research.src.validation.derived_assets --sync` copia as
imagens canônicas para os consumidores e atualiza o manifesto. Ele não gera os
gráficos: use-o após a regeneração e confira o resultado. O check de sincronização
verifica hashes e entradas, mas não constitui validação científica do conteúdo
das figuras.

## Qualidade do TCC

O workflow [tcc-quality.yml](tcc-quality.yml) executa em PRs, push na `main` e
acionamento manual. Ele verifica fontes Python, snapshot, adjudicação,
bibliografia, tabelas MMAT, testes de pesquisa e protótipo, apresentação Slidev,
PPTX e compilação LaTeX. Em PRs do próprio repositório, a etapa
`canonical-pdf-sync` executa `python scripts/check_canonical_pdf.py` em modo
somente leitura. Ela verifica a proveniência do PDF versionado, não cria commits,
não faz push e não dispara uma nova execução do workflow. Quando o PDF estiver
desatualizado, o autor deve compilá-lo, conferir o resultado e incluí-lo no PR
com os fontes correspondentes; o CI não altera a branch.
Arquivos de `results/tcc` que não entram na compilação (`README.md`,
`index.html`, `presentation/`, `images/README.md` e
`images/project_overview_*.png`) não exigem novo PDF.

Checks aprovados demonstram as propriedades verificadas pelo código. A leitura
das fontes primárias, o julgamento metodológico e a revisão do texto continuam
necessários para aprovação acadêmica.

## Configuração e diagnóstico

Em **Settings → Pages**, selecione **GitHub Actions** como fonte de publicação.
O workflow declara `contents: read`, `pages: write` e `id-token: write`. Para
acionamento manual, abra **Actions → Deploy Reports to GitHub Pages → Run
workflow** e selecione a referência desejada.

- **Export ausente:** regenere, revise e versione o artefato exigido; o workflow
  interrompe a publicação quando um relatório obrigatório falta.
- **Imagem ou manifesto divergente:** regenere os gráficos a partir das entradas
  corretas, sincronize as cópias e examine o diff antes de abrir o PR.
- **Falha no Slidev:** reproduza `npm ci`, `npm run validate` e
  `npm run build -- --base /ccw/presentation/` no diretório `presentation/`.
- **Página desatualizada:** confira o commit e os logs do último deploy; a
  aprovação do PR, isoladamente, não demonstra publicação bem-sucedida.
