# Roteiro de falas — defesa do TCC

Roteiro do deck canônico Slidev (`presentation/slides.md`, 24 slides). As mesmas falas estão nas notas do apresentador de cada slide (tecla `P` no Slidev abre o modo apresentador). Ao alterar uma fala, altere os dois lugares; o teste `research/tests/test_presentation_script.py` confere a correspondência.

Tempo de fala planejado: 19 min 30 s, sem perguntas. A margem restante até 20 minutos cobre pausas e transições; as 24 falas abaixo já estão condensadas.

Cada bloco indica o que mostrar na tela e a fala sugerida. Os números e as formulações seguem o TCC compilado (`results/tcc/main.pdf`); a fala não acrescenta resultados que o texto não sustenta.

| Slide | Tema | Tempo |
|---:|---|---:|
| 1 | Capa | 0:25 |
| 2 | Contexto — O problema: ler a aprendizagem em turmas heterogêneas | 0:45 |
| 3 | Objetivo geral — O que o trabalho propõe | 0:35 |
| 4 | Problema de pesquisa — Pergunta de pesquisa | 0:30 |
| 5 | Base conceitual — Cinco distinções interpretativas | 1:10 |
| 6 | Didática da matemática — Acertar ou errar não revela o tipo de erro | 0:45 |
| 7 | Objetivos específicos — Quatro objetivos, quatro produtos | 0:45 |
| 8 | Método — Revisão sistemática: busca em três camadas | 0:45 |
| 9 | Fontes — Quatro bases de indexação complementares | 0:25 |
| 10 | Fluxo prisma — Fluxograma de seleção | 1:05 |
| 11 | Seleção original — 15 estudos na seleção; 14 textos recuperados | 0:35 |
| 12 | Corte de relevância — O corte 4,0 é heurístico: havia elegíveis abaixo dele | 1:00 |
| 13 | Qualidade metodológica — MMAT conferido: critério a critério, sem nota global | 0:45 |
| 14 | Resultado — oe1 — Para que as técnicas são usadas nos 15 estudos | 1:10 |
| 15 | Resultado — oe2 — O que falta nos relatos: a resposta mais comum é “não é possível concluir” | 0:55 |
| 16 | Resultado — oe2 — Três eixos de risco viraram requisitos | 0:50 |
| 17 | Síntese — O que a evidência permite especificar | 0:45 |
| 18 | Alcance — O que o TCC entrega, e o que não entrega | 0:40 |
| 19 | Evidências e limites — Exemplos de limitações nos estudos consultados | 0:55 |
| 20 | Resultado — oe3 — Da evidência aos requisitos: uma cadeia rastreável | 1:00 |
| 21 | Arquitetura e saída — O professor vê indícios e incerteza, não um veredito | 1:15 |
| 22 | Oe3 e oe4 — Regras do protocolo proposto | 1:10 |
| 23 | Conclusão — Resposta: uma especificação verificável antes dos dados | 1:05 |
| 24 | Encerramento | 0:15 |

## 1. Capa — 0:25

**Mostrar:** título e recorte empírico: 15 estudos na seleção original, 14 textos completos recuperados e a ressalva sobre Sokkhey.

**Fala:** Boa tarde. Este TCC reúne uma revisão sistemática de técnicas computacionais no ensino de matemática e a especificação documental de um protótipo para apoiar a interpretação docente. Não apresenta sistema validado em escola.

## 2. Contexto — O problema: ler a aprendizagem em turmas heterogêneas — 0:45

**Mostrar:** frase em destaque à esquerda; depois os quatro cartões, de cima para baixo.

**Fala:** Em turmas heterogêneas, a média não mostra a situação de cada estudante nem a força da evidência. A literatura sobre técnicas computacionais também está dispersa. A proposta é organizar indícios para o professor, que mantém a responsabilidade pela interpretação.

## 3. Objetivo geral — O que o trabalho propõe — 0:35

**Mostrar:** caixa central com o objetivo geral; depois PARA QUÊ e ESCOPO.

**Fala:** O objetivo é especificar, com base na literatura, um protótipo que apresente indícios de desempenho e incerteza por estudante e habilidade, sem substituir o julgamento docente. Escopo documental: sem protótipo validado ou avaliação de eficácia.

## 4. Problema de pesquisa — Pergunta de pesquisa — 0:30

**Mostrar:** ler a pergunta inteira, sem paráfrase.

**Fala:** A pergunta é: “Como estruturar uma especificação técnica e pedagógica de protótipo para apoiar a interpretação docente da aprendizagem matemática a partir das evidências e técnicas computacionais identificadas na literatura?” Busco requisitos rastreáveis, não um modelo vencedor.

## 5. Base conceitual — Cinco distinções interpretativas — 1:10

**Mostrar:** a escada de 01 a 05, em ordem; ao final, a regra de leitura.

**Fala:** Distingo desempenho observado, probabilidade preditiva, proficiência estimada, competência e aprendizagem. Uma previsão depende de alvo e dados; não equivale a proficiência. Proficiência requer modelo de mensuração e validade. Competência envolve mobilizar conhecimentos, habilidades, atitudes e valores. Aqui, aprendizagem significa mudança ao longo do tempo. Uma saída computacional organiza evidências, mas não observa sozinha a aprendizagem nem demonstra eficácia.

## 6. Didática da matemática — Acertar ou errar não revela o tipo de erro — 0:45

**Mostrar:** o exemplo do 7º ano; depois o cartão 0/1 ≠ diagnóstico.

**Fala:** Duval destaca a coordenação entre registros de representação; Brousseau, que erros podem expressar obstáculos. No exemplo, errar a tradução para 2x + 5 = 15 difere de errar ao isolar x, embora ambos virem zero no registro binário. A especificação mostra indícios e incerteza; o diagnóstico permanece com o professor, e codificar registros é trabalho futuro.

## 7. Objetivos específicos — Quatro objetivos, quatro produtos — 0:45

**Mostrar:** os quatro passos e, em cada um, o produto indicado pela seta.

**Fala:** OE1 categoriza técnicas e finalidades nos 15 estudos; OE2 codifica limites metodológicos e de relato pelo MMAT e discute riscos; OE3 produz 26 grupos de requisitos e arquitetura; OE4 propõe um protocolo para avaliar coerência e viabilidade. O protocolo ainda não foi aplicado.

## 8. Método — Revisão sistemática: busca em três camadas — 0:45

**Mostrar:** os hexágonos (três camadas); o cartão de 72 consultas; a faixa PRISMA/MMAT.

**Fala:** A busca combinou termos de matemática, técnica computacional e educação: 72 consultas, 48 em inglês e 24 em português, em quatro bases, para 2015 a 2026. A busca terminou em 31 de agosto de 2026. PRISMA 2020 orienta o relato e MMAT 2018, a apreciação metodológica.

## 9. Fontes — Quatro bases de indexação complementares — 0:25

**Mostrar:** os quatro cartões com as contagens; a legenda.

**Fala:** As fontes foram Semantic Scholar, OpenAlex, Crossref e CORE. Após remover 29 duplicatas, restaram 11.875 registros. As contagens indicam a origem da versão mantida, não cobertura exclusiva.

## 10. Fluxo prisma — Fluxograma de seleção — 1:05

**Mostrar:** percorrer o fluxograma de cima para baixo, apontando cada caixa.

**Fala:** O fluxo parte de 11.904 registros; após 29 duplicatas, 11.875 foram triados. Regras automáticas excluíram 9.393, em geral por resumo ausente ou curto. Dos 2.482 priorizados, o corte 4,0 deixou 18; um saiu após o resumo. Dois dos 17 relatórios procurados não foram recuperados. Quinze textos foram avaliados; um protocolo sem resultados saiu. A seleção original manteve 15 estudos.

## 11. Seleção original — 15 estudos na seleção; 14 textos recuperados — 0:35

**Mostrar:** o número 15 e a divisão 14 + 1.

**Fala:** A seleção original reúne 15 estudos: 14 textos foram recuperados e conferidos. Sokkhey permanece sem texto verificável e sua síntese usa apenas o resumo, sem MMAT. Zeng não foi recuperado e ficou fora dos 15.

## 12. Corte de relevância — O corte 4,0 é heurístico: havia elegíveis abaixo dele — 1:00

**Mostrar:** as três barras; o número 4,0; o aviso de limitação.

**Fala:** O corte 4,0 priorizou a leitura, mas havia elegíveis abaixo dele: 13 de 45 no censo entre 3,75 e 3,95; 29 de 54 na seleção dirigida entre 3,50 e 3,74; e 5 de 30 na amostra entre 3,00 e 3,49. Como os desenhos diferem, não somo proporções nem estimo perda total. O recorte não é censo, e o escore mede relevância, não qualidade.

## 13. Qualidade metodológica — MMAT conferido: critério a critério, sem nota global — 0:45

**Mostrar:** S1 e S2; a legenda Y/N/CT; a faixa de estado embaixo.

**Fala:** O MMAT combina duas perguntas de triagem e cinco critérios da categoria, respondidos como Sim, Não ou Não é possível concluir. Nos 14 textos, S1 teve 14 Sim; S2, 13 Sim e um resultado inconclusivo. Apresento critério a critério, sem nota global. Nos três estudos mistos, respostas dos componentes seguem identificadas como assistidas por IA.

## 14. Resultado — oe1 — Para que as técnicas são usadas nos 15 estudos — 1:10

**Mostrar:** as cinco barras; depois o aviso de categorias não homogêneas.

**Fala:** No OE1, as finalidades principais foram predição ou classificação em oito estudos, personalização ou tutoria em três, intervenção didática em dois, modelagem cognitiva em um e integração curricular em um. Em predição, a finalidade pedagógica é inferida pelo alvo. As categorias não são homogêneas; descrevem apenas este recorte.

## 15. Resultado — oe2 — O que falta nos relatos: a resposta mais comum é “não é possível concluir” — 0:55

**Mostrar:** a grade; destacar a linha quantitativo descritivo (Q2 a Q4 com 7 de 7).

**Fala:** No OE2, Q2, Q3 e Q4 foram inconclusivos nos sete estudos quantitativos descritivos. Isso indica falta de informação nos relatos, não falha demonstrada. A especificação exige declarar alvo, população, transformações dos dados e avaliação.

## 16. Resultado — oe2 — Três eixos de risco viraram requisitos — 0:50

**Mostrar:** as três colunas e os códigos R e F de cada uma; o rodapé de equidade.

**Fala:** Os riscos viraram requisitos. Tecnicamente, R20 registra quando o desfecho é definido e quais atributos estão disponíveis; F03 bloqueia vazamento. Pedagogicamente, previsão não deve ser chamada de proficiência; o professor interpreta. Eticamente, prevê-se finalidade, minimização e pseudonimização, considerando o art. 14 da LGPD para crianças e adolescentes. R23, equidade, não foi operacionalizado sem colunas de subgrupo aprovadas.

## 17. Síntese — O que a evidência permite especificar — 0:45

**Mostrar:** a frase de título do bloco e os três pontos numerados.

**Fala:** Como populações, alvos e métricas variam, não ranqueio modelos. A evidência sustenta condições de projeto: alvo explícito, regressão logística como referência simples e incerteza visível, sobretudo quando há poucas respostas.

## 18. Alcance — O que o TCC entrega, e o que não entrega — 0:40

**Mostrar:** as duas colunas; o rodapé de limitações.

**Fala:** O TCC entrega mapa auditável e especificação rastreável, mas não demonstra eficácia nem validação escolar. Limites: revisor único; triagem e extração apoiadas por IA; 14 de 15 textos recuperados; elegíveis abaixo do corte; e ausência de aplicação com participantes. O autor conferiu, critério a critério, o MMAT dos 14 textos; nos três estudos mistos, componentes seguem assistidos por IA.

## 19. Evidências e limites — Exemplos de limitações nos estudos consultados — 0:55

**Mostrar:** os dois cartões: relato e implicação de cada um.

**Fala:** Dois exemplos ilustram limites, sem indicar frequência. He et al. relatam oito turmas de 45 e amostras de 90 por comparação sem esclarecer a relação; um professor atende as duas turmas de controle, o que motiva declarar denominador e unidade de análise. Nyantah et al. descrevem alocação como aleatória e quase experimental; os grupos já diferiam no pré-teste e a intervenção combinava animação e jigsaw. Não se atribui o resultado à animação isolada.

## 20. Resultado — oe3 — Da evidência aos requisitos: uma cadeia rastreável — 1:00

**Mostrar:** a cadeia da esquerda para a direita; depois o exemplo R04 e o quadro das duas matrizes.

**Fala:** A Figura 3 liga revisão, 26 grupos de requisitos, sete funções, critérios de aceitação e protocolo. No exemplo, R04 exige finalidade, minimização e acesso controlado; F04 limita consultas e F07 registra versões. As matrizes relacionam 15 estudos a 18 grupos; seis são citados diretamente em sete grupos. Isso motiva decisões, não valida requisitos.

## 21. Arquitetura e saída — O professor vê indícios e incerteza, não um veredito — 1:15

**Mostrar:** o fluxo F01 a F06 à esquerda; no cartão, apontar o intervalo 0,30–0,90 na régua.

**Fala:** A arquitetura cobre ingestão (F01), preparação (F02), modelagem (F03), avaliação (F05) e apresentação com revisão docente (F04 e F06); F07 registra e exporta. A saída fictícia mostra 4 acertos em 6, taxa 0,67 e intervalo de Wilson de 95% entre 0,30 e 0,90. Não permite concluir sobre o estudante; a média das probabilidades previstas não tem intervalo próprio, calibração não foi examinada e o alerta de risco está desabilitado. A professora decide o próximo passo.

## 22. Oe3 e oe4 — Regras do protocolo proposto — 1:10

**Mostrar:** painel esquerdo, condições i a iii; painel direito, regra docente e conferência técnica.

**Fala:** Antes de dados reais, defini regressão logística regularizada como referência. Um modelo mais complexo precisa melhorar a perda logarítmica com intervalo de 95% por reamostragem pareada por estudante, não piorar Brier nem erro de calibração, e oferecer explicação local conferível; caso contrário, fica a referência. No OE4, cinco docentes avaliam cada requisito em duas rodadas; exige-se ao menos quatro notas 3 ou 4 por dimensão e nenhum problema crítico. A conferência técnica é separada. Nada foi aplicado; isso depende de parecer ético.

## 23. Conclusão — Resposta: uma especificação verificável antes dos dados — 1:05

**Mostrar:** as quatro contribuições; depois os próximos passos.

**Fala:** Respondendo à pergunta: a especificação liga alvo e população à evidência, transforma achados em requisitos e define a leitura docente das saídas. OE1 mapeou finalidades; OE2 evidenciou lacunas de relato; OE3 converteu-as em exigências; OE4 definiu avaliação futura. Próximos passos: parecer ético e aplicação com docentes, teste em dados documentados, correspondência com a BNCC e codificação dos registros de representação.

## 24. Encerramento — 0:15

**Mostrar:** o QR do repositório.

**Fala:** Obrigado. O texto, os dados derivados e o código estão no repositório pelo QR. Fico à disposição para perguntas.

## Perguntas prováveis da banca

- **Por que o corte 4,0 e não outro?** O corte priorizou a leitura e foi mantido. A exploração abaixo dele (13 de 45, 29 de 54 e 5 de 30) mostrou elegíveis de fora; isso é limitação declarada, sem estimativa de perda, e o recorte não é censo da literatura.
- **Por que manter Sokkhey sem texto completo?** A seleção original não foi refeita depois das conferências. Sokkhey permanece nela, sem apreciação MMAT, e sua linha na síntese se baseia no resumo publicado. Zeng não foi recuperado e está fora dos 15.
- **Qual foi o papel da IA?** A triagem em texto completo, a extração de dados e as respostas MMAT foram conduzidas com apoio de ferramentas de IA generativa (Apêndice E). O autor conferiu as respostas MMAT dos 14 estudos com texto recuperado, critério a critério; nos três mistos, os componentes separados não foram conferidos e seguem identificados como assistidos por IA. A síntese depende da fidedignidade dessas etapas.
- **Por que não há protótipo validado?** O escopo é documental. A implementação exploratória serviu só como verificação técnica do fluxo, com dados sintéticos. Validação em escola e avaliação de eficácia são trabalhos futuros.
- **Por que a regressão logística como referência?** É simples, produz probabilidades e é interpretável. Um candidato mais complexo só é adotado se melhorar a perda logarítmica com intervalo de 95% abaixo de zero, sem piorar Brier nem calibração, e com explicação local conferível.
- **De onde vem a regra de quatro em cinco docentes?** É uma escolha de projeto (80%) para o painel, não validação estatística do instrumento nem estimativa para uma população docente. Há duas rodadas individuais e uma reunião para discutir divergências sem forçar consenso.
- **Como ficam os dados de crianças e adolescentes?** A aplicação depende de parecer ético e de base legal; o art. 14 da LGPD exige o melhor interesse do titular. A especificação prevê finalidade, minimização e pseudonimização, que não equivale a anonimização.
- **O protótipo usa a BNCC?** O adaptador atual aceita só o ASSISTments, com habilidades de um currículo estrangeiro. A correspondência com as habilidades da BNCC não foi construída nem validada e precede qualquer uso no Brasil.
- **Por que o MMAT sem nota global?** A apreciação é apresentada por critério, sem escore agregado. CT indica informação insuficiente na evidência disponível ao revisor, não falha demonstrada do estudo.
- **Duval e Brousseau foram operacionalizados?** Não. Eles delimitam o que uma saída binária não capta. O diagnóstico do tipo de erro fica com o professor (F06), e a codificação por registro de representação é trabalho futuro.
