---
theme: default
layout: default
class: cover-page
colorSchema: light
fonts:
  sans: Times New Roman
  serif: Times New Roman
  provider: none
title: "Ensino Personalizado de Matemática"
info: "Defesa do TCC — revisão sistemática e especificação de protótipo"
author: "Thales Ferreira Batista"
keywords: "TCC, ensino personalizado, matemática, revisão sistemática, PRISMA, especificação"
highlighter: shiki
drawings:
  persist: false
transition: slide-left
mdc: true
---

<div class="cover-art cover-art-top-left" aria-hidden="true">p(X) = e<sup>β₀ + β₁X₁</sup> / (1 + e<sup>β₀ + β₁X₁</sup>)</div>
<div class="cover-art cover-art-top" aria-hidden="true">G = Σ<sub>k</sub> p̂<sub>mk</sub>(1 − p̂<sub>mk</sub>)</div>
<div class="cover-art cover-art-top-right" aria-hidden="true">P(Y = k | X = x) ∝ π<sub>k</sub> ∏<sub>j</sub> f<sub>kj</sub>(x<sub>j</sub>)</div>
<div class="cover-art cover-art-left" aria-hidden="true">f̂<sub>comb</sub>(x) = (1/B) Σ<sub>b</sub> f̂<sup>b</sup>(x)</div>
<div class="cover-art cover-art-right" aria-hidden="true">Σ<sub>l</sub> (1/|C<sub>l</sub>|) Σ (x<sub>ij</sub> − x<sub>i′j</sub>)²</div>
<div class="cover-art cover-art-bottom-left" aria-hidden="true">f(X) = β₀ + Σ<sub>k</sub> β<sub>k</sub> g(w<sub>k0</sub> + Σ<sub>j</sub> w<sub>kj</sub>X<sub>j</sub>)</div>
<div class="cover-art cover-art-bottom" aria-hidden="true">P(Y = j | X = x₀) = (1/k) Σ<sub>i∈N₀</sub> I(y<sub>i</sub> = j)</div>
<div class="cover-art cover-art-bottom-right" aria-hidden="true">F₁ = 2 · P · R / (P + R)</div>

<div class="ifc-mark" aria-label="Instituto Federal Catarinense — Campus Videira">
  <img class="ifc-logo" src="/branding/ifc-campus-videira-horizontal.png" alt="Instituto Federal Catarinense — Campus Videira">
</div>

<div class="cover-slide">
  <p class="cover-kicker">Trabalho de Conclusão de Curso · Bacharelado em Ciência da Computação</p>
  <h1>Ensino Personalizado de Matemática:<br><span class="cover-subtitle">revisão sistemática de técnicas computacionais e especificação de um protótipo de apoio à interpretação docente</span></h1>
  <div class="cover-rule" aria-hidden="true"></div>
  <div class="cover-credits">
    <div class="cover-person cover-person-author"><strong class="cover-author">Thales Ferreira Batista</strong></div>
    <div class="cover-person cover-person-advisor"><span class="cover-role">Orientador</span><strong>Dr. Rafael Antônio Zanin</strong></div>
    <div class="cover-person cover-person-coadvisor"><span class="cover-role">Coorientador</span><strong>Dr. Manassés Ribeiro</strong></div>
  </div>
  <p class="cover-place"><span>Instituto Federal Catarinense — Campus Videira</span><time datetime="2026-12-04">4 de dezembro de 2026</time></p>
</div>

<!--
[0:20] MOSTRAR: Título, autoria e orientação.

FALA: Boa tarde. Sou Thales Ferreira Batista. Este trabalho investiga como técnicas computacionais podem ajudar o professor a interpretar evidências de desempenho em matemática. Vou mostrar o caminho da revisão da literatura até uma especificação com requisitos e critérios de avaliação.
-->

---
layout: default
class: content-slide tcc-challenge-slide
---

<div class="slide-kicker">01 / CONTEXTO</div>

# O problema: ler a aprendizagem<br>em turmas heterogêneas

<div class="tcc-challenge-layout">
  <div class="tcc-challenge-copy">
    <p>A média da turma não mostra onde cada estudante está, nem quanta evidência sustenta essa leitura.</p>
    <p class="tcc-emphasis">Técnicas computacionais podem organizar essas evidências, desde que o professor continue responsável pela interpretação.</p>
  </div>
  <div class="tcc-challenge-list">
    <div class="tcc-challenge-item tcc-blue"><span class="tcc-line-icon" aria-hidden="true"><svg viewBox="0 0 32 32"><circle cx="11" cy="11" r="3.6"/><circle cx="21" cy="12" r="3"/><path d="M4.5 25c.8-4.1 3.1-6.2 6.5-6.2s5.7 2.1 6.5 6.2M17 20c.9-2.3 2.7-3.6 5.1-3.6 2.5 0 4.4 1.5 5.3 4.4"/></svg></span><p><strong>Pontos de partida:</strong> estudantes chegam a níveis diferentes na mesma turma.</p></div>
    <div class="tcc-challenge-item tcc-amber"><span class="tcc-line-icon" aria-hidden="true"><svg viewBox="0 0 32 32"><circle cx="16" cy="16" r="11"/><path d="M16 9v7l4.8 3M6.5 6.5l2.4 2.4m14.2-2.4-2.4 2.4"/></svg></span><p><strong>Tempo docente:</strong> analisar registros disputa espaço com o planejamento.</p></div>
    <div class="tcc-challenge-item tcc-red"><span class="tcc-line-icon" aria-hidden="true"><svg viewBox="0 0 32 32"><path d="M6 5h13a4 4 0 0 1 4 4v18H10a4 4 0 0 0-4 4zM23 27h3a2 2 0 0 0 2-2V9a4 4 0 0 0-4-4"/><path d="M10 11h8m-8 5h8m-8 5h5"/></svg></span><p><strong>Literatura dispersa:</strong> técnicas, alvos e contextos variam entre os estudos.</p></div>
  </div>
</div>

<!--
[0:30] MOSTRAR: Começar pela ideia da média à esquerda e percorrer os três pontos da direita.

FALA: Uma média resume a turma, mas dois estudantes com a mesma nota podem ter dificuldades diferentes. O professor precisa interpretar esses registros e decidir o que fazer, com pouco tempo. E a literatura usa técnicas, alvos e contextos diferentes. Por isso organizei essa literatura e usei os achados para especificar como a tecnologia pode apoiar essa interpretação.
-->

---
layout: default
class: content-slide tcc-objective-general-slide
---

<div class="slide-kicker">02 / OBJETIVO GERAL</div>

# O que o trabalho propõe

<div class="tcc-objective-layout">
  <div class="tcc-objective-box tcc-action"><span>OBJETO</span><p>Técnicas computacionais aplicadas à educação matemática, 2015–2026.</p></div>
  <div class="tcc-objective-core">Propor uma especificação técnica e pedagógica de protótipo para apoiar a interpretação docente da aprendizagem matemática, fundamentada no mapeamento e na análise da literatura científica.</div>
  <div class="tcc-objective-box tcc-impact"><span>PARA QUÊ</span><p>Oferecer ao professor indícios pontuais de desempenho e incerteza por estudante e habilidade.</p></div>
  <div class="tcc-objective-box tcc-scope"><span>ESCOPO</span><p>Revisão sistemática e especificação documental. Não inclui protótipo validado nem avaliação de eficácia.</p></div>
</div>

<!--
[0:40] MOSTRAR: Começar por OBJETO. Desenvolver o objetivo central e ligar PARA QUÊ ao ESCOPO.

FALA: Parti das pesquisas sobre técnicas computacionais na educação matemática, de 2015 a 2026, e propus uma especificação técnica e pedagógica de protótipo. Imagine o professor consultando, por estudante e habilidade, o que foi observado e a incerteza dessa leitura, para decidir como ajustar o ensino. É nesse sentido que falo em personalização. Entrego a revisão e a especificação documental. A validação do protótipo e a avaliação de eficácia ficam para outra etapa.
-->

---
layout: default
class: content-slide tcc-problem-slide
---

<div class="slide-kicker">03 / PROBLEMA DE PESQUISA</div>

# Pergunta de pesquisa

<div class="rq-grid tcc-question-grid"><p class="tcc-question-text">Como estruturar uma especificação técnica e pedagógica de protótipo para apoiar a interpretação docente da aprendizagem matemática a partir das evidências e técnicas computacionais identificadas na literatura?</p></div>

<!--
[0:25] MOSTRAR: Acompanhar a pergunta na tela até o trecho sobre as evidências da literatura.

FALA: A pergunta é: como estruturar uma especificação técnica e pedagógica de protótipo para apoiar a interpretação docente da aprendizagem matemática a partir das evidências e técnicas computacionais identificadas na literatura? Para responder, mostro de onde vêm os requisitos, que funções os atendem e como verificar a saída.
-->

---
layout: default
class: content-slide
---

<div class="slide-kicker">04 / BASE CONCEITUAL</div>

# Cinco distinções interpretativas

<div class="interpretation-ladder">
  <div class="interpretation-level level-blue"><b>01</b><strong>Desempenho observado</strong><span>Acertos, notas, tentativas, estratégias ou tempo registrados em uma tarefa.</span></div>
  <div class="interpretation-level level-purple"><b>02</b><strong>Probabilidade preditiva</strong><span>Saída de um modelo, para um alvo definido e com os dados usados; não é proficiência.</span></div>
  <div class="interpretation-level level-green"><b>03</b><strong>Proficiência estimada</strong><span>Posição em uma escala; exige modelo de mensuração e evidência de validade.</span></div>
  <div class="interpretation-level level-orange"><b>04</b><strong>Competência</strong><span>Mobilização de conhecimentos, habilidades, atitudes e valores diante de demandas.</span></div>
  <div class="interpretation-level level-red"><b>05</b><strong>Aprendizagem</strong><span>Neste TCC: mudanças no que o estudante sabe e consegue fazer ao longo do tempo.</span></div>
</div>

<div class="concept-note"><strong>Regra de leitura:</strong> uma saída computacional organiza evidências e produz estimativas; sozinha, não observa os processos cognitivos, sociais e afetivos da aprendizagem nem demonstra eficácia pedagógica.</div>

<div class="tcc-caption">Elaboração do autor com base em National Research Council (2001), OECD (2023) e Brasil / BNCC (2018); não é uma escala validada.</div>

<!--
[0:50] MOSTRAR: Percorrer as cinco distinções e terminar pela regra de leitura.

FALA: Desempenho observado é o que o estudante fez numa tarefa, como os acertos. Probabilidade preditiva é a estimativa de um modelo para um alvo definido. Proficiência estimada exige modelo de mensuração e evidência de validade. Competência envolve mobilizar conhecimentos, habilidades, atitudes e valores. Aprendizagem pressupõe mudança ao longo do tempo. Na prática, uma taxa de acertos descreve aquela atividade. Chamá-la de proficiência ou de aprendizagem exigiria evidência adicional.
-->

---
layout: default
class: content-slide tcc-mission-slide
---

<div class="slide-kicker">05 / DIDÁTICA DA MATEMÁTICA</div>

# Acertar ou errar não revela o tipo de erro

<div class="tcc-mission-layout">
  <div class="tcc-mission-copy">
    <p><strong>Duval (2012):</strong> compreender exige coordenar ao menos dois registros de representação, como língua natural, escrita simbólica, figura e gráfico.</p>
    <p><strong>Brousseau (1989):</strong> o erro pode manifestar um obstáculo, e não apenas a falta de um saber.</p>
    <div class="tcc-reading-lens"><span>EXEMPLO DO 7º ANO</span><strong>“O dobro da quantia de Carlos somado a R$ 5,00 resulta em R$ 15,00”</strong><p>Errar a conversão para <em>2x + 5 = 15</em> ou errar ao isolar <em>x</em> são erros distintos, mas ambos viram o mesmo 0 em um registro binário.</p></div>
  </div>
  <div class="tcc-rigor-card">
    <h2>Consequência para a especificação</h2>
    <div class="tcc-rigor-mark">0 / 1<br><b>≠ diagnóstico</b></div>
    <p><span>✓</span> As saídas organizam indícios por habilidade, com incerteza.</p>
    <p><span>✓</span> O tipo de erro e o obstáculo ficam com o professor, na revisão docente (F06).</p>
    <p><span>✓</span> Codificar itens por registro de representação é trabalho futuro.</p>
    <small>Fundamentação: Duval (2012); Brousseau (1989).</small>
  </div>
</div>

<!--
[0:40] MOSTRAR: Apontar o exemplo do 7º ano e comparar os dois tipos de erro antes do quadro de diagnóstico.

FALA: Imagine um problema que o aluno precisa traduzir para dois x mais cinco igual a quinze. Um aluno interpreta mal o enunciado e monta outra equação. Outro monta a equação certa e erra ao isolar o x. Os dois recebem zero num registro binário, mas pedem intervenções diferentes. Duval ajuda a entender a passagem entre registros de representação, e Brousseau, o erro como indício de obstáculo. O exame das estratégias escritas fica com o professor; codificar esses registros é trabalho futuro.
-->

---
layout: default
class: content-slide tcc-objectives-slide
---

<div class="slide-kicker">06 / OBJETIVOS ESPECÍFICOS</div>

# Quatro objetivos, quatro produtos

<div class="tcc-objective-roadmap">
  <div class="tcc-objective-step"><span>01</span><strong>Categorizar</strong><p>Técnicas e finalidades pedagógicas na literatura mapeada.</p><em>→ tipologia de finalidades dos 15 estudos</em></div>
  <div class="tcc-objective-step"><span>02</span><strong>Identificar limites</strong><p>Codificação sistemática de limitações metodológicas e de relato; discussão dos eixos técnico, pedagógico e ético.</p><em>→ lacunas de relato pelo MMAT</em></div>
  <div class="tcc-objective-step"><span>03</span><strong>Formular a especificação</strong><p>Requisitos, critérios de dados e modelos e arquitetura de referência.</p><em>→ 26 grupos de requisitos e regra de modelo</em></div>
  <div class="tcc-objective-step"><span>04</span><strong>Propor o protocolo</strong><p>Avaliar viabilidade e coerência da especificação, com fundamentos, requisitos e condições de execução.</p><em>→ regra docente e conferência técnica</em></div>
</div>

<div class="tcc-caption">Meios: revisão de 2015–2026 relatada com o PRISMA 2020, apreciação MMAT conferida pelo autor e fluxo de processamento versionado. O protocolo está proposto; sua aplicação está pendente.</div>

<!--
[0:40] MOSTRAR: Percorrer os quatro objetivos e associar cada um ao respectivo produto.

FALA: O primeiro objetivo categorizou técnicas e finalidades nos 15 estudos. O segundo registrou limitações metodológicas e de relato, nas dimensões técnica, pedagógica e ética. O terceiro levou os achados à especificação: 26 grupos de requisitos, critérios para dados e modelos e uma arquitetura de referência. O quarto definiu como avaliar essa especificação. A aplicação dessa avaliação é futura.
-->

---
layout: default
class: content-slide tcc-search-slide
---

<div class="slide-kicker">07 / MÉTODO</div>

# Revisão sistemática: busca em três camadas

<div class="tcc-search-layout">
  <div class="tcc-search-figure" aria-label="Busca em três camadas: matemática, técnicas e educação">
    <div class="tcc-search-hex tcc-search-outer"><span>EDUCAÇÃO</span><div class="tcc-search-hex tcc-search-middle"><span>TÉCNICAS</span><div class="tcc-search-hex tcc-search-core"><b>MATEMÁTICA</b></div></div></div>
  </div>
  <div class="tcc-query-card"><strong>72 consultas<br>canônicas</strong><p>48 em inglês + 24 em português</p><small>Quatro bases, 2015–2026, busca até 31/08/2026.</small></div>
</div>

<div class="tcc-method-strip"><span><b>Relato</b> PRISMA 2020 — Page et al. (2021)</span><span><b>Qualidade</b> MMAT 2018 — Hong et al. (2018)</span><span><b>Consulta</b> “matemática” AND “técnica” AND “educação”</span></div>

<!--
[0:30] MOSTRAR: Destacar os três conjuntos de termos, o total de consultas e a faixa PRISMA e MMAT.

FALA: Combinei termos de matemática, técnica computacional e educação em 72 consultas, 48 em inglês e 24 em português, em quatro bases, de 2015 a 2026. A busca terminou em 31 de agosto de 2026. O PRISMA 2020 orienta o relato da seleção, e o MMAT 2018, a apreciação metodológica dos textos recuperados.
-->

---
layout: default
class: content-slide tcc-sources-slide
---

<div class="slide-kicker">08 / FONTES</div>

# Quatro bases de indexação complementares

<div class="tcc-source-grid">
  <div><span class="tcc-source-icon" aria-hidden="true"><svg viewBox="0 0 32 32"><circle cx="8" cy="16" r="3"/><circle cx="24" cy="9" r="3"/><circle cx="24" cy="23" r="3"/><path d="m10.8 14.8 10.4-4.6m-10.4 7 10.4 4.6"/></svg></span><p><strong>Semantic Scholar</strong><br>Computação e métricas de influência.<small>1.931 registros</small></p></div>
  <div><span class="tcc-source-icon" aria-hidden="true"><svg viewBox="0 0 32 32"><ellipse cx="16" cy="8" rx="10" ry="4"/><path d="M6 8v14c0 2.2 4.5 4 10 4s10-1.8 10-4V8M6 15c0 2.2 4.5 4 10 4s10-1.8 10-4"/></svg></span><p><strong>OpenAlex</strong><br>Cobertura ampla e aberta.<small>3.057 registros</small></p></div>
  <div><span class="tcc-source-icon" aria-hidden="true"><svg viewBox="0 0 32 32"><path d="M12 20 9 23a5 5 0 0 1-7-7l4-4a5 5 0 0 1 7 0m7-4 3-3a5 5 0 0 1 7 7l-4 4a5 5 0 0 1-7 0M11 21l10-10"/></svg></span><p><strong>Crossref</strong><br>Metadados e DOIs.<small>5.049 registros</small></p></div>
  <div><span class="tcc-source-icon" aria-hidden="true"><svg viewBox="0 0 32 32"><path d="M4 7h9a4 4 0 0 1 3 1.4A4 4 0 0 1 19 7h9v19h-9a4 4 0 0 0-3 1.4 4 4 0 0 0-3-1.4H4zM16 9v18"/><path d="M8 12h5m-5 4h5m6-4h5m-5 4h5"/></svg></span><p><strong>CORE</strong><br>Literatura de acesso aberto.<small>1.838 registros</small></p></div>
</div>

<div class="tcc-caption">11.875 registros após a remoção histórica de 29 duplicatas (27 por DOI/URL e 2 confirmadas manualmente). A base indicada é a origem da versão mantida; não mede cobertura exclusiva. Teses e dissertações também podiam ser elegíveis.</div>

<!--
[0:20] MOSTRAR: Apontar o conjunto das quatro fontes e a legenda das contagens.

FALA: Usei Semantic Scholar, OpenAlex, Crossref e CORE. Após remover 29 duplicatas, ficaram 11.875 registros. As contagens indicam a base de origem da versão mantida, não a cobertura exclusiva de cada base.
-->

---
layout: center
class: image-slide tcc-prisma-slide
---

<div class="slide-kicker">09 / FLUXO PRISMA</div>

<h1>Fluxo PRISMA da seleção</h1>
<p class="sr-only" id="prisma-flow-description">Fluxo: 11.904 registros identificados; 29 duplicatas removidas; 11.875 triados; 9.393 excluídos na triagem; 2.482 priorizados; 2.464 excluídos na priorização; 18 relatórios na lista; 1 excluído após resumo; 17 relatórios procurados; 2 não recuperados; 15 avaliados em texto completo; 1 protocolo excluído; 14 textos recuperados; 15 estudos na seleção original.</p>

<img src="/images/prisma_flow.png" alt="Fluxograma de seleção dos estudos da revisão" aria-describedby="prisma-flow-description" class="feature-image prisma-image tcc-prisma-image" />

<!--
[0:50] MOSTRAR: Percorrer primeiro a triagem e a priorização, depois a recuperação e a avaliação dos textos completos.

FALA: O fluxo começou com 11.904 registros. Sem as duplicatas, a triagem excluiu 9.393, principalmente por resumo ausente ou curto. Restaram 2.482 para a priorização. Nela, 2.464 não avançaram: 2.459 pelo escore e cinco pelo escopo. Ficou uma lista preliminar de 18. Um saiu após a leitura do resumo. Dos 17 relatórios procurados, dois não foram recuperados. Dos 15 avaliados, um era protocolo sem resultados concluídos. Restam 14 textos empíricos recuperados.
-->

---
layout: default
class: content-slide tcc-retained-slide
---

<div class="slide-kicker">10 / SELEÇÃO ORIGINAL</div>

# 15 estudos na seleção; 14 textos recuperados

<div class="tcc-retained-layout">
  <div class="tcc-retained-number"><strong>15</strong><span>estudos na<br>seleção original</span><div class="tcc-retained-rule"></div><p>14 com texto recuperado</p></div>
  <div class="tcc-retained-copy">
    <div class="tcc-retained-strata" aria-label="Na seleção original, 14 textos recuperados e Sokkhey sem cópia verificável"><strong>14</strong><span>textos recuperados e conferidos</span><strong>1</strong><span>Sokkhey, sem cópia verificável</span></div>
    <h2>Uma inclusão sem cópia verificável</h2>
    <p>Sokkhey (E10) permanece na seleção original sem apreciação MMAT, por falta de cópia verificável; sua linha na síntese baseia-se no resumo publicado. Zeng não integra os 15 estudos e não recebeu apreciação.</p>
  </div>
</div>

<!--
[0:30] MOSTRAR: Apontar o total de 15 e a divisão entre 14 textos e um estudo sem cópia verificável.

FALA: Dos 15 estudos da seleção original, 14 têm texto completo recuperado. Sokkhey permanece porque a seleção não foi refeita após a conferência. Sua linha na síntese usa só o resumo publicado, sem apreciação MMAT. Zeng também não foi recuperado, mas está fora dos 15. Por isso a categorização usa 15 estudos e o MMAT usa 14.
-->

---
layout: default
class: content-slide tcc-score-slide
---

<div class="slide-kicker">11 / CORTE DE RELEVÂNCIA</div>

# O corte 4,0 é heurístico: havia elegíveis abaixo dele

<div class="tcc-score-layout">
  <div class="tcc-sensitivity" aria-label="Exploração abaixo do corte 4,0 em três estratos">
    <div class="tcc-sensitivity-row"><span>3,75–3,95<small>censo</small></span><div class="tcc-sensitivity-bar"><i style="width: 28.9%"></i></div><b>13 de 45</b></div>
    <div class="tcc-sensitivity-row"><span>3,50–3,74<small>seleção dirigida</small></span><div class="tcc-sensitivity-bar"><i style="width: 53.7%"></i></div><b>29 de 54</b></div>
    <div class="tcc-sensitivity-row"><span>3,00–3,49<small>amostra estratificada</small></span><div class="tcc-sensitivity-bar"><i style="width: 16.7%"></i></div><b>5 de 30</b></div>
    <p class="tcc-sensitivity-note">Registros classificados como elegíveis em cada estrato explorado.</p>
  </div>
  <div class="tcc-score-copy">
    <div class="tcc-score-threshold">4,0</div>
    <h2>Recorte, não censo da literatura.</h2>
    <p>O corte priorizou a leitura e foi mantido. A exploração mostra que ele deixou estudos elegíveis de fora.</p>
    <div class="tcc-guardrail"><span>!</span><strong>Limitação declarada, sem estimativa de perda</strong></div>
  </div>
</div>

<div class="tcc-caption">Os estratos usam desenhos amostrais diferentes; as frações não se somam nem estimam a perda total. O escore não mede qualidade metodológica.</div>

<!--
[0:45] MOSTRAR: Apontar o corte 4,0, comparar os três grupos e concluir pela limitação do recorte.

FALA: O escore serviu para priorizar a leitura. Para examinar o corte 4,0, fiz três verificações abaixo dele: 13 elegíveis entre 45 na faixa mais próxima, por censo; 29 entre 54 na seguinte, por seleção dirigida; e cinco entre 30 numa amostra aleatória estratificada. Os denominadores vêm do levantamento original. Como os procedimentos diferem, não combino essas proporções. Elas mostram que havia elegíveis abaixo do corte e delimitam a cobertura da revisão.
-->

---
layout: default
class: content-slide tcc-mmat-slide
---

<div class="slide-kicker">12 / QUALIDADE METODOLÓGICA</div>

# MMAT conferido: critério a critério, sem nota global

<div class="tcc-mmat-layout">
  <div class="tcc-mmat-visual" aria-hidden="true"><div class="tcc-mmat-scale">⚖</div><span>MMAT 2018</span><small>leitura por critério</small></div>
  <div class="tcc-mmat-copy">
    <h2>Duas perguntas de triagem, depois os critérios da categoria</h2>
    <div class="tcc-mmat-screening" aria-label="Perguntas de triagem do MMAT 2018">
      <div><b>S1</b><span>Há perguntas de pesquisa claras?</span></div>
      <div><b>S2</b><span>Os dados coletados permitem responder às perguntas de pesquisa?</span></div>
    </div>
    <div class="tcc-mmat-key">
      <div><b>Y</b><span><strong>Y = Sim</strong> critério atendido segundo a evidência disponível.</span></div>
      <div><b>N</b><span><strong>N = Não</strong> critério não atendido na apreciação documental.</span></div>
      <div><b>CT</b><span><strong>CT = Não é possível concluir</strong> informação insuficiente para concluir.</span></div>
    </div>
  </div>
</div>

<div class="tcc-mmat-result"><strong>Estado:</strong> nos 14 textos recuperados, o autor conferiu S1 (14 Y) e S2 (13 Y; 1 CT). Sokkhey (E10) permanece na seleção original sem apreciação MMAT, por falta de cópia verificável do texto completo. Nos três estudos de métodos mistos, respostas dos componentes qualitativo e quantitativo seguem identificadas como assistidas por IA. Q1–Q5 variam por categoria; sem escore agregado.</div>

<!--
[0:40] MOSTRAR: Apontar S1, S2, a legenda e a faixa sobre a conferência do autor.

FALA: O MMAT começa com duas perguntas de triagem e segue com critérios por categoria. Nos 14 textos, a primeira teve 14 respostas Sim; a segunda, 13 Sim e uma inconclusiva. As respostas aparecem critério a critério, sem nota global. Conferi como revisor único. Nos três estudos mistos, os componentes separados seguem como apreciação assistida por IA.
-->

---
layout: default
class: content-slide tcc-typology-slide
---

<div class="slide-kicker">13 / RESULTADO — OE1</div>

# Para que as técnicas são usadas nos 15 estudos

<div class="tcc-typology-layout">
  <div class="tcc-typology-bars" aria-label="Finalidade principal dos 15 estudos">
    <div class="tcc-typology-row"><span>Predição/classificação</span><div><i style="width: 100%"></i><b>8</b></div><small>árvores de decisão, Random Forest, SVM, redes neurais, regressão logística, Naive Bayes</small></div>
    <div class="tcc-typology-row"><span>Personalização ou STI</span><div><i style="width: 37.5%"></i><b>3</b></div><small>grafos de conhecimento, redes profundas, aprendizagem por reforço</small></div>
    <div class="tcc-typology-row"><span>Intervenção didática</span><div><i style="width: 25%"></i><b>2</b></div><small>animação com aprendizagem cooperativa; GeoGebra</small></div>
    <div class="tcc-typology-row"><span>Modelagem cognitiva</span><div><i style="width: 12.5%"></i><b>1</b></div><small>agentes simulados de aprendizagem (Apprentice Learner)</small></div>
    <div class="tcc-typology-row"><span>Integração curricular</span><div><i style="width: 12.5%"></i><b>1</b></div><small>análise de Fourier e PCA em contexto aplicado</small></div>
  </div>
  <div class="tcc-typology-copy">
    <h2>Predição domina; a finalidade pedagógica aparece indiretamente.</h2>
    <p>Nos estudos de predição, a finalidade pedagógica só aparece pelo alvo previsto, como nota ou desempenho posterior.</p>
    <div class="tcc-guardrail"><span>!</span><strong>Categorias não homogêneas: uma é tarefa computacional; quatro são finalidades de uso</strong></div>
  </div>
</div>

<div class="tcc-caption">Uma finalidade principal por estudo, sem dupla contagem (Tabela 2 e Quadro 4 do TCC). Frequências descrevem o recorte; não indicam eficácia nem predominância na literatura.</div>

<!--
[0:40] MOSTRAR: Começar pela categoria mais frequente e usar as demais barras para mostrar a variedade de usos.

FALA: Predição ou classificação foi a categoria principal em oito dos 15 estudos; personalização ou tutoria, em três; intervenção didática, em dois; modelagem cognitiva e integração curricular, em um cada. A primeira descreve a tarefa computacional; as outras, finalidades de uso. Saber que um estudo usou um classificador diz pouco sobre seu papel em sala. Por isso a especificação exige declarar alvo e população.
-->

---
layout: default
class: content-slide tcc-reporting-slide
---

<div class="slide-kicker">14 / RESULTADO — OE2</div>

# O que falta nos relatos: a resposta mais comum é “não é possível concluir”

<div class="tcc-reporting-layout">
  <div class="tcc-ct-grid" role="table" aria-label="Respostas CT por categoria MMAT e critério">
    <div class="tcc-ct-head" role="row"><span role="columnheader">Categoria (n)</span><span role="columnheader">Q1</span><span role="columnheader">Q2</span><span role="columnheader">Q3</span><span role="columnheader">Q4</span><span role="columnheader">Q5</span></div>
    <div role="row"><span role="rowheader">Quantitativo descritivo (7)</span><b class="ct-mid" role="cell">2</b><b class="ct-all" role="cell">7</b><b class="ct-all" role="cell">7</b><b class="ct-all" role="cell">7</b><b class="ct-high" role="cell">6</b></div>
    <div role="row"><span role="rowheader">Não randomizado (4)</span><b class="ct-all" role="cell">4</b><b class="ct-mid" role="cell">2</b><b class="ct-mid" role="cell">2</b><b class="ct-mid" role="cell">2</b><b class="ct-high" role="cell">3</b></div>
    <div role="row"><span role="rowheader">Métodos mistos (3)</span><b class="ct-none" role="cell">0</b><b class="ct-mid" role="cell">1</b><b class="ct-mid" role="cell">1</b><b class="ct-mid" role="cell">1</b><b class="ct-mid" role="cell">1</b></div>
    <p class="tcc-ct-note">Número de respostas CT em cada critério. Q1–Q5 seguem a rubrica de cada categoria.</p>
  </div>
  <div class="tcc-reporting-copy">
    <h2>Falta informação, mais do que falha demonstrada.</h2>
    <p>CT predomina em representatividade, medidas, completude, controle e análise.</p>
    <p><strong>Consequência:</strong> a especificação exige descrever alvo, população, transformações dos dados e forma de avaliação.</p>
  </div>
</div>

<div class="tcc-caption">Tabela 3 do TCC. Respostas conferidas pelo autor (revisor único); não somadas em escore. Nenhum estudo na categoria randomizada.</div>

<!--
[0:45] MOSTRAR: Destacar Q2 a Q4 na linha dos sete estudos quantitativos descritivos e ligar o padrão às exigências de projeto.

FALA: Nos sete estudos quantitativos descritivos, Q2, Q3 e Q4 ficaram inconclusivos. Isso indica que a evidência disponível ao revisor não bastou para decidir sobre representatividade, medidas ou não resposta. Não indica falha demonstrada do estudo. Daí o que uma aplicação futura precisa documentar: a população, a seleção e a transformação dos dados, o que o modelo prevê e como foi avaliado.
-->

---
layout: default
class: content-slide tcc-axes-slide
---

<div class="slide-kicker">15 / RESULTADO — OE2</div>

# Três eixos de risco viraram requisitos

<div class="tcc-axes-grid">
  <div class="tcc-axis axis-tech"><span>TÉCNICO</span><h2>Validar sem vazar informação</h2><p>Separar treino, validação e teste por estudante; examinar calibração e não só acurácia.</p><b>→ R20, F03</b></div>
  <div class="tcc-axis axis-ped"><span>PEDAGÓGICO</span><h2>Não chamar previsão de proficiência</h2><p>Declarar o alvo; manter o professor na interpretação; proibir uso somativo.</p><b>→ R02, F05, F06</b></div>
  <div class="tcc-axis axis-eth"><span>ÉTICO</span><h2>Proteger dados de estudantes</h2><p>Finalidade explícita, minimização e pseudonimização; dados de crianças e adolescentes exigem base legal (LGPD, art. 14).</p><b>→ R04, F04, F07</b></div>
</div>

<div class="tcc-axes-foot"><strong>Equidade:</strong> a análise por subgrupos (R23) não foi operacionalizada, pois o contrato de dados vigente não declara colunas de subgrupo aprovadas.</div>

<!--
[0:45] MOSTRAR: Percorrer as três colunas de risco e terminar pelo rodapé de equidade.

FALA: Esses três eixos vêm da discussão conceitual. No técnico, é preciso registrar quando o desfecho é definido e que dados existiam naquele momento, para não usar informação posterior na previsão. No pedagógico, a saída se apresenta como previsão, e o professor a interpreta com o contexto da turma. No ético, a especificação prevê finalidade, minimização, pseudonimização e controle de acesso. A análise de equidade por subgrupos ficou pendente porque o contrato de dados não declara colunas aprovadas para isso.
-->

---
layout: default
class: content-slide tcc-synthesis-slide
---

<div class="slide-kicker">16 / SÍNTESE</div>

# O que a evidência permite especificar

<div class="tcc-synthesis-layout">
  <div class="tcc-synthesis-orbit" aria-label="Relação entre desempenho, proficiência e modelagem"><div class="tcc-orbit-ring ring-one"></div><div class="tcc-orbit-ring ring-two"></div><div class="tcc-orbit-ring ring-three"></div><strong>15</strong><span>estudos na<br>seleção original</span><i>evidências<br>relacionadas</i></div>
  <div class="tcc-synthesis-copy">
    <h2>Condições de projeto, não ranking de modelos.</h2>
    <p>Os estudos classificam e predizem resultados matemáticos com populações, alvos e métricas diferentes. Categorias operacionais de desempenho não equivalem a níveis de proficiência validados.</p>
    <div class="tcc-synthesis-points"><div><b>01</b><span><strong>Alvo explícito</strong> o que a saída prevê, para quem e com que dados.</span></div><div><b>02</b><span><strong>Modelo simples primeiro</strong> regressão logística como referência; outro só com ganho e explicação.</span></div><div><b>03</b><span><strong>Incerteza visível</strong> poucas respostas não sustentam conclusões sobre o estudante.</span></div></div>
  </div>
</div>

<div class="tcc-caption">A síntese organiza o recorte examinado; não estabelece eficácia pedagógica geral.</div>

<!--
[0:30] MOSTRAR: Acompanhar os três pontos numerados, do alvo à incerteza.

FALA: Com populações, alvos e métricas diferentes, não faz sentido um ranking de modelos. A especificação declara alvo e população, fixa uma referência simples para comparação futura e exige mostrar ao professor quanto foi observado, com quantas respostas e com que incerteza.
-->

---
layout: default
class: content-slide tcc-boundary-slide
---

<div class="slide-kicker">17 / ALCANCE</div>

# O que o TCC entrega, e o que não entrega

<div class="tcc-boundary-layout">
  <div class="tcc-boundary-column boundary-yes"><div class="tcc-boundary-mark">✓</div><span>ENTREGA</span><h2>Um mapa auditável e uma especificação</h2><p>Seleção documentada, síntese, lacunas de relato, requisitos rastreáveis e regras de avaliação definidas antes dos dados.</p></div>
  <div class="tcc-boundary-divider"></div>
  <div class="tcc-boundary-column boundary-no"><div class="tcc-boundary-mark">?</div><span>NÃO ENTREGA</span><h2>Evidência de eficácia</h2><p>Não compara modelos em dados reais, não valida um protótipo em escolas e não mede efeito sobre a aprendizagem.</p></div>
</div>

<div class="tcc-boundary-foot"><strong>Limitações:</strong> revisor único, com triagem e extração produzidas por IA e MMAT conferido pelo autor; 14 de 15 com texto recuperado; sensibilidade abaixo de 4,0 com 13/45, 29/54 e 5/30; sem aplicação com participantes.</div>

<!--
[0:30] MOSTRAR: Comparar as duas colunas e terminar com as limitações do rodapé.

FALA: O produto é uma revisão com contagens auditáveis e uma especificação rastreável. Uma implementação exploratória verificou o fluxo técnico com dados sintéticos. A validação em escola e a avaliação de eficácia são trabalho futuro. Os limites são o revisor único, a triagem em texto completo e a extração com apoio de IA, elegíveis abaixo do corte e a especificação ainda não aplicada com participantes.
-->

---
layout: default
class: content-slide tcc-gaps-slide
---

<div class="slide-kicker">18 / EVIDÊNCIAS E LIMITES</div>

# Exemplos de limitações nos estudos consultados

<p class="tcc-gaps-intro">Dois exemplos dos textos recuperados; ilustram limites, não sua frequência no corpus.</p>
<div class="tcc-gaps-grid">
  <div><div class="tcc-gap-copy"><h2>He et al. (2025)</h2><p><strong>Relato:</strong> oito turmas de 45 estudantes e amostra de 90 por comparação, sem explicitar a relação; um professor responde pelas duas turmas de controle.</p><p><strong>Implicação:</strong> explicitar denominadores e unidade de análise ao interpretar resultados.</p></div></div>
  <div><div class="tcc-gap-copy"><h2>Nyantah et al. (2025)</h2><p><strong>Relato:</strong> alocação das escolas descrita como aleatória e depois como quase-experimental; grupos já diferiam no pré-teste; animação combinada com jigsaw.</p><p><strong>Implicação:</strong> não presumir randomização nem atribuir o resultado à animação isoladamente.</p></div></div>
</div>

<div class="tcc-gaps-foot"><strong>Escopo:</strong> exemplos ilustrativos, sem estimativa de prevalência.</div>

<!--
[0:40] MOSTRAR: Em cada exemplo, ligar a informação do relato à consequência para a interpretação.

FALA: He e colegas relatam oito turmas de 45 e amostras de 90 por comparação, sem explicar a relação, e o mesmo professor atende as duas turmas de controle. Isso pede denominador e unidade de análise explícitos. Nyantah e colegas descrevem a alocação ora como aleatória, ora como quase experimental, com diferenças já no pré-teste, e combinam animação com jigsaw. O resultado vale para a intervenção combinada, naquele contexto.
-->

---
layout: default
class: content-slide tcc-specification-slide
---

<div class="slide-kicker">19 / RESULTADO — OE3</div>

# Da evidência aos requisitos: uma cadeia rastreável

<div class="tcc-chain" aria-label="Cadeia de rastreabilidade da revisão à avaliação">
  <div class="chain-node"><small>OE1 · OE2</small><strong>Revisão</strong><span>15 estudos</span></div><i>→</i>
  <div class="chain-node chain-key"><small>OE3</small><strong>Requisitos</strong><span>26 grupos (R01–R26)</span></div><i>→</i>
  <div class="chain-node"><small>OE3</small><strong>Funções</strong><span>F01–F07</span></div><i>→</i>
  <div class="chain-node"><small>OE3</small><strong>Aceitação</strong><span>critérios e cenários</span></div><i>→</i>
  <div class="chain-node"><small>OE4</small><strong>Protocolo</strong><span>não aplicado</span></div>
</div>

<div class="tcc-spec-layout">
  <div class="tcc-requirement-examples"><h2>Exemplo: proteção de dados</h2><p><strong>R04:</strong> finalidade, minimização e controle de acesso.</p><p><strong>Funções:</strong> F04 limita a consulta individual; F07 registra e exporta versões, decisões e saídas.</p><p><strong>Aceitação proposta:</strong> perfil autorizado, identificadores pseudonimizados e sem dados pessoais desnecessários.</p><small>Vínculos parciais; critérios ainda não testados.</small></div>
  <div class="tcc-spec-delivery"><h2>Duas matrizes, duas leituras</h2><p>Os 15 estudos se relacionam a 18 grupos R; outra matriz cita diretamente seis estudos em sete grupos.</p><small>Esses vínculos motivam decisões de projeto; não demonstram validação empírica dos requisitos.</small></div>
</div>

<!--
[0:55] MOSTRAR: Ler a cadeia da esquerda para a direita. Explicar a diferença entre as duas matrizes e fechar com R04, F04 e F07.

FALA: Este é o centro da contribuição. A cadeia liga a revisão a 26 grupos de requisitos, sete funções, critérios de aceitação e um protocolo. A matriz de origem cita diretamente seis estudos em sete grupos. A matriz por estudo relaciona os 15 trabalhos a 18 grupos, como decisões de projeto motivadas por eles. Outros requisitos vêm de teoria, normas ou engenharia. Por exemplo, na proteção de dados, F04 limita a consulta individual a perfis autorizados, e F07 exporta a saída com identificadores pseudonimizados e sem dados pessoais desnecessários. Assim a justificativa vira uma condição conferível.
-->

---
layout: default
class: content-slide tcc-architecture-slide
---

<div class="slide-kicker">20 / ARQUITETURA E SAÍDA</div>

# O professor vê indícios e incerteza, não um veredito

<div class="tcc-architecture-layout">
  <div class="tcc-architecture-path"><div class="arch-node arch-data"><b>F01</b><strong>Ingestão</strong><span>fonte, licença, dicionário</span></div><i>↓</i><div class="arch-node arch-prep"><b>F02</b><strong>Preparação</strong><span>vínculo curricular</span></div><i>↓</i><div class="arch-node arch-model"><b>F03</b><strong>Modelagem</strong><span>alvo e candidatos</span></div><i>↓</i><div class="arch-node arch-eval"><b>F03/F05</b><strong>Avaliação</strong><span>métricas e explicações</span></div><i>↓</i><div class="arch-node arch-present"><b>F04/F05</b><strong>Apresentação</strong><span>indícios e incerteza</span></div><i>↓</i><div class="arch-node arch-present"><b>F06</b><strong>Revisão docente</strong><span>decisão e justificativa</span></div></div>
  <div class="tcc-output-card" aria-label="Exemplo fictício de saída por estudante e habilidade">
    <div class="tcc-output-head">F07 · registro e exportação · saída fictícia, sem treino real</div>
    <p class="tcc-output-who"><strong>Estudante A</strong> · comparação de frações</p>
    <div class="tcc-output-metric"><span>Taxa de acertos observada</span><strong>4 de 6 = 0,67</strong><small>intervalo de Wilson de 95%: 0,30–0,90</small></div>
    <div class="tcc-output-scale" aria-hidden="true"><i class="scale-band" style="left: 30%; width: 60%"></i><i class="scale-dot" style="left: 66.7%"></i><i class="scale-cross" style="left: 65%">×</i><span style="left: 0">0</span><span style="left: 50%">0,5</span><span style="left: 100%">1</span></div>
    <div class="tcc-output-metric"><span>Média das probabilidades previstas</span><strong>0,65</strong><small>sem intervalo próprio</small></div>
    <ul><li>calibração em dados reais ainda não avaliada</li><li>alerta de risco desabilitado; não usar como nota</li><li>professora registra: examinar as estratégias escritas (F06)</li></ul>
  </div>
</div>

<div class="tcc-caption">Figuras 4 e 5 do TCC. Com 6 respostas, o intervalo cobre de 0,30 a 0,90: pouca evidência não sustenta conclusão sobre o estudante.</div>

<!--
[1:20] MOSTRAR: Percorrer o fluxo à esquerda. Na saída fictícia, apontar os seis itens, a taxa observada, o intervalo de Wilson e a previsão separada.

FALA: À esquerda está o fluxo: fonte, licença e dicionário dos dados; vínculo entre item e habilidade; modelagem e avaliação; apresentação com o significado da previsão; revisão, em que o professor registra a decisão; e registro das versões, para rastrear a saída. À direita, um cartão fictício. Na habilidade de comparar frações, o estudante acertou quatro de seis itens, uma taxa de 0,67. O intervalo de Wilson de 95 por cento vai de 0,30 a 0,90. É amplo porque há poucas respostas, por isso o denominador aparece junto da taxa. Em separado, a média das probabilidades previstas é 0,65, sem intervalo próprio. Sem evidência de calibração em dados reais, o alerta de risco fica desabilitado. A professora examinaria as estratégias escritas antes de escolher a próxima atividade, sem transformar seis respostas em diagnóstico.
-->

---
layout: default
class: content-slide tcc-rules-slide
---

<div class="slide-kicker">21 / OE3 E OE4</div>

# Regras do protocolo proposto

<div class="tcc-rules-layout">
  <div class="tcc-rule-panel">
    <h2>Escolha de modelo <em>OE3</em></h2>
    <p class="tcc-rule-start">Referência: regressão logística regularizada</p>
    <ol class="tcc-rule-steps"><li><b>i</b> na validação, limite superior do IC 95% da diferença de perda logarítmica abaixo de zero</li><li><b>ii</b> Brier não piora; ECE não aumenta</li><li><b>iii</b> explicação local conferível (F05)</li></ol>
    <div class="tcc-rule-outcomes"><span class="ok">três condições → adota o candidato</span><span class="keep">se falhar → mantém a referência</span></div>
    <small>Regra para um único candidato; não aplicada a dados educacionais reais.</small>
  </div>
  <div class="tcc-rule-panel">
    <h2>Avaliação da especificação <em>OE4</em></h2>
    <div class="tcc-rule-tracks">
      <div><strong>Regra docente</strong><p>5 docentes, duas rodadas; coerente se ao menos 4 de 5 derem 3 ou 4 em cada dimensão, sem problema crítico.</p><span class="ok">coerente</span><span class="keep">revisar</span></div>
      <div><strong>Conferência técnica</strong><p>Examina rastreabilidade, consistência da arquitetura e condições de viabilidade.</p><span class="ok">atendido</span><span class="keep">pendente</span></div>
    </div>
    <small>A regra docente também examina a correspondência conceitual com a fonte. A aplicação exige parecer ético.</small>
  </div>
</div>

<div class="tcc-caption">Fluxogramas 2 e 3 do TCC. Nenhuma das regras foi aplicada: não houve treinamento com dados reais nem painel docente.</div>

<!--
[1:05] MOSTRAR: Comparar o painel de escolha de modelo com a avaliação da especificação. Destacar as três condições e a regra do painel docente.

FALA: São duas decisões futuras. Na escolha de modelo, a referência é a regressão logística regularizada. Um candidato só entra se cumprir três condições na validação: melhorar a perda logarítmica, com o limite superior do intervalo de 95 por cento da diferença abaixo de zero na reamostragem pareada por estudante; não piorar Brier nem o erro de calibração esperado; e oferecer explicação local conferível. Se falhar, fica a referência. Na avaliação da especificação, cinco docentes participariam de duas rodadas. Ela é coerente se ao menos quatro derem três ou quatro em cada dimensão, sem problema crítico. Uma conferência técnica examina a origem dos requisitos, a arquitetura e a viabilidade. As regras foram fixadas antes da aplicação, que depende de tramitação ética.
-->

---
layout: default
class: content-slide tcc-next-slide
---

<div class="slide-kicker">22 / CONCLUSÃO</div>

# Resposta: uma especificação verificável antes dos dados

<div class="tcc-next-layout">
  <div class="tcc-next-list"><div><b>01</b><span><strong>Tipologia</strong> de finalidades, com limite declarado (OE1).</span></div><div><b>02</b><span><strong>Rastreabilidade</strong> da evidência a 26 grupos de requisitos (OE2, OE3).</span></div><div><b>03</b><span><strong>Regras pré-fixadas</strong> de escolha de modelo e de avaliação (OE3, OE4).</span></div><div><b>04</b><span><strong>Lacunas de relato</strong> como orientação para estudos primários (MMAT conferido pelo autor).</span></div></div>
  <div class="tcc-next-decision"><span>PRÓXIMOS PASSOS</span><ul><li>Aplicar o protocolo com docentes, após parecer ético.</li><li>Testar a regra de modelo em dados reais documentados.</li><li>Construir e validar a correspondência com a BNCC.</li><li>Codificar itens por registro de representação.</li></ul></div>
</div>

<div class="tcc-caption">Contribuições delimitadas pelo escopo documental. Dados, código e testes versionados permitem reproduzir as contagens e os quadros.</div>

<!--
[0:55] MOSTRAR: Retomar a pergunta de pesquisa, percorrer as quatro contribuições e concluir com os próximos passos.

FALA: Respondendo à pergunta: a especificação começa vinculando alvo e população às evidências, transforma as observações em requisitos com origem explícita e define como o professor examina as saídas. As contribuições são a tipologia de finalidades, as matrizes que tornam as decisões rastreáveis, as regras fixadas antes dos dados e as lacunas de relato do MMAT como orientação para estudos futuros. Os próximos passos são aplicar o protocolo com docentes após a tramitação ética, testar a regra de modelo com dados documentados, construir e validar a correspondência com a BNCC e estudar a codificação dos registros de representação.
-->

---
layout: center
class: closing-slide
---

<div class="closing-slide-content">
  <div class="close-mark" aria-hidden="true">∫</div>
  <h1>Obrigado</h1>
  <h2>Perguntas e discussão</h2>
  <div class="close-rule" aria-hidden="true"></div>
  <p class="close-title">
    <strong>Ensino Personalizado de Matemática:</strong>
    <span>revisão sistemática de técnicas computacionais e especificação de um protótipo de apoio à interpretação docente</span>
  </p>
  <div class="close-repository">
    <img class="repo-qr" src="/branding/ccw-repository-qr.svg" alt="QR code que abre o repositório público do projeto no GitHub">
    <div class="close-repository-copy">
      <p>Código, dados derivados e apresentação versionados</p>
      <div class="close-links">
        <a href="https://thalesfb.github.io/ccw/results/tcc/main.pdf">TCC em PDF</a>
        <a href="https://github.com/thalesfb/ccw">Repositório</a>
      </div>
    </div>
  </div>
</div>

<!--
[0:15] MOSTRAR: Apontar o QR e a referência ao texto do TCC.

FALA: Obrigado pela atenção. O QR leva ao repositório, onde estão o texto, os dados derivados e o código. Fico à disposição para as perguntas.
-->
