# Materiais de apresentação do TCC

Este diretório reúne o material de apoio à defesa do TCC **Ensino Personalizado
de Matemática: revisão sistemática de técnicas computacionais e especificação
de um protótipo de apoio à interpretação docente**. A apresentação em si tem
uma única fonte: o deck Slidev em
[`presentation/slides.md`](../../../presentation/slides.md).

## Papéis dos artefatos

- [`presentation/slides.md`](../../../presentation/slides.md) é a fonte do deck
  canônico Slidev da defesa, com 24 slides. O build público fica em
  `presentation/dist/`.
- `defesa-tcc.pptx` é o PPTX da defesa, exportado do deck Slidev
  (`npm run export:pptx` em `presentation/`): um slide em imagem por página,
  com as notas do apresentador em cada slide. O arquivo não é versionado; o
  CI o gera a cada execução e o publica no GitHub Pages.
- [`ROTEIRO_FALAS_TCC.md`](ROTEIRO_FALAS_TCC.md) é o roteiro de falas do deck
  canônico Slidev: o que mostrar, a fala e o tempo de cada um dos 24 slides,
  além de perguntas prováveis da banca. Repete as notas do apresentador de
  `presentation/slides.md`; `research/tests/test_presentation_script.py`
  confere a correspondência.
- [`material de apresentação do PTC histórico`](../../../results/ptc/presentation/APRESENTACAO_SLIDES_CONTEUDO.md)
  é uma apresentação de uma etapa anterior. Serve como contexto narrativo e
  visual, nunca como fonte dos números do TCC vigente.

Após merge e deploy bem-sucedido, os endereços públicos são:

- [apresentação Slidev](https://thalesfb.github.io/ccw/presentation/);
- [PPTX da defesa, exportado do Slidev](https://thalesfb.github.io/ccw/presentation/defesa-tcc.pptx);
- [PPTX histórico do PTC](https://thalesfb.github.io/ccw/results/ptc/presentation/ensino_personalizado_de_matematica.pptx).

Esses URLs descrevem o destino do artefato publicado; não confirmam que o
deploy já ocorreu. Cada execução do workflow `TCC quality` também anexa o PPTX
como artefato `defesa-tcc-pptx`.

## Proveniência do conteúdo

O conteúdo do TCC usa o texto atual em [`results/tcc/`](../) e os artefatos
versionados em [`research/exports/`](../../../research/exports/). As figuras
canônicas vêm de
[`research/exports/visualizations/`](../../../research/exports/visualizations/).
O PTC histórico não é fonte desses dados. Referências teóricas, pedagógicas,
metodológicas e técnicas pertencem à bibliografia própria do TCC e permanecem
separadas das referências resultantes do processamento automatizado.

O deck apresenta uma especificação conceitual, não uma aplicação funcional.
Não afirma treinamento com base definitiva, eficácia pedagógica ou validação
com participantes.
