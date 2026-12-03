# Roteiro de falas — defesa do TCC

Roteiro do deck canônico Slidev (`presentation/slides.md`, 24 slides). As mesmas falas estão nas notas do apresentador de cada slide (tecla `P` no Slidev abre o modo apresentador). Ao alterar uma fala, altere os dois lugares; o teste `research/tests/test_presentation_script.py` confere a correspondência.

Os tempos da tabela são metas de leitura e somam 16 min 00 s. No ensaio de 03/12/2026, a versão anterior (19 min 30 s de meta) levou cerca de 24 min com pausas naturais, água e transições. Esta versão deixa essa folga dentro do limite de 20 min. A fala desenvolve os pontos mostrados na tela em linguagem oral; use as indicações de tela para guiar a atenção da banca.

O texto falado tem cerca de 1603 palavras, contra 2230 na versão anterior. No ritmo medido no ensaio (cerca de 93 palavras por minuto, já com pausas), isso dá perto de 17 min. Se ainda passar, resuma em uma frase os slides 9 (Fontes) e 19 (Exemplos).

A numeração inclui a capa e segue o endereço no Slidev. Cada bloco indica o que mostrar na tela e a fala sugerida. A fonte é o LaTeX da versão `tcc-banca-2026-11-27`, enviada à banca.

| Slide | Tema | Tempo alvo | Acumulado |
|---:|---|---:|---:|
| 1 | Capa | 0:20 | 0:20 |
| 2 | Contexto — O problema: ler a aprendizagem em turmas heterogêneas | 0:30 | 0:50 |
| 3 | Objetivo geral — O que o trabalho propõe | 0:40 | 1:30 |
| 4 | Problema de pesquisa — Pergunta de pesquisa | 0:25 | 1:55 |
| 5 | Base conceitual — Cinco distinções interpretativas | 0:50 | 2:45 |
| 6 | Didática da matemática — Acertar ou errar não revela o tipo de erro | 0:40 | 3:25 |
| 7 | Objetivos específicos — Quatro objetivos, quatro produtos | 0:40 | 4:05 |
| 8 | Método — Revisão sistemática: busca em três camadas | 0:30 | 4:35 |
| 9 | Fontes — Quatro bases de indexação complementares | 0:20 | 4:55 |
| 10 | Fluxo PRISMA — Fluxo PRISMA da seleção | 0:50 | 5:45 |
| 11 | Seleção original — 15 estudos na seleção; 14 textos recuperados | 0:30 | 6:15 |
| 12 | Corte de relevância — O corte 4,0 é heurístico: havia elegíveis abaixo dele | 0:45 | 7:00 |
| 13 | Qualidade metodológica — MMAT conferido: critério a critério, sem nota global | 0:40 | 7:40 |
| 14 | Resultado — OE1 — Para que as técnicas são usadas nos 15 estudos | 0:40 | 8:20 |
| 15 | Resultado — OE2 — O que falta nos relatos: a resposta mais comum é “não é possível concluir” | 0:45 | 9:05 |
| 16 | Resultado — OE2 — Três eixos de risco viraram requisitos | 0:45 | 9:50 |
| 17 | Síntese — O que a evidência permite especificar | 0:30 | 10:20 |
| 18 | Alcance — O que o TCC entrega, e o que não entrega | 0:30 | 10:50 |
| 19 | Evidências e limites — Exemplos de limitações nos estudos consultados | 0:40 | 11:30 |
| 20 | Resultado — OE3 — Da evidência aos requisitos: uma cadeia rastreável | 0:55 | 12:25 |
| 21 | Arquitetura e saída — O professor vê indícios e incerteza, não um veredito | 1:20 | 13:45 |
| 22 | OE3 e OE4 — Regras do protocolo proposto | 1:05 | 14:50 |
| 23 | Conclusão — Resposta: uma especificação verificável antes dos dados | 0:55 | 15:45 |
| 24 | Encerramento | 0:15 | 16:00 |

## 1. Capa — 0:20

**Mostrar:** Título, autoria e orientação.

**Fala:** Boa tarde. Sou Thales Ferreira Batista. Este trabalho investiga como técnicas computacionais podem ajudar o professor a interpretar evidências de desempenho em matemática. Vou mostrar o caminho da revisão da literatura até uma especificação com requisitos e critérios de avaliação.

## 2. Contexto — O problema: ler a aprendizagem em turmas heterogêneas — 0:30

**Mostrar:** Começar pela ideia da média à esquerda e percorrer os três pontos da direita.

**Fala:** Uma média resume a turma, mas dois estudantes com a mesma nota podem ter dificuldades diferentes. O professor precisa interpretar esses registros e decidir o que fazer, com pouco tempo. E a literatura usa técnicas, alvos e contextos diferentes. Por isso organizei essa literatura e usei os achados para especificar como a tecnologia pode apoiar essa interpretação.

## 3. Objetivo geral — O que o trabalho propõe — 0:40

**Mostrar:** Começar por OBJETO. Desenvolver o objetivo central e ligar PARA QUÊ ao ESCOPO.

**Fala:** Parti das pesquisas sobre técnicas computacionais na educação matemática, de 2015 a 2026, e propus uma especificação técnica e pedagógica de protótipo. Imagine o professor consultando, por estudante e habilidade, o que foi observado e a incerteza dessa leitura, para decidir como ajustar o ensino. É nesse sentido que falo em personalização. Entrego a revisão e a especificação documental. A validação do protótipo e a avaliação de eficácia ficam para outra etapa.

## 4. Problema de pesquisa — Pergunta de pesquisa — 0:25

**Mostrar:** Acompanhar a pergunta na tela até o trecho sobre as evidências da literatura.

**Fala:** A pergunta é: como estruturar uma especificação técnica e pedagógica de protótipo para apoiar a interpretação docente da aprendizagem matemática a partir das evidências e técnicas computacionais identificadas na literatura? Para responder, mostro de onde vêm os requisitos, que funções os atendem e como verificar a saída.

## 5. Base conceitual — Cinco distinções interpretativas — 0:50

**Mostrar:** Percorrer as cinco distinções e terminar pela regra de leitura.

**Fala:** Desempenho observado é o que o estudante fez numa tarefa, como os acertos. Probabilidade preditiva é a estimativa de um modelo para um alvo definido. Proficiência estimada exige modelo de mensuração e evidência de validade. Competência envolve mobilizar conhecimentos, habilidades, atitudes e valores. Aprendizagem pressupõe mudança ao longo do tempo. Na prática, uma taxa de acertos descreve aquela atividade. Chamá-la de proficiência ou de aprendizagem exigiria evidência adicional.

## 6. Didática da matemática — Acertar ou errar não revela o tipo de erro — 0:40

**Mostrar:** Apontar o exemplo do 7º ano e comparar os dois tipos de erro antes do quadro de diagnóstico.

**Fala:** Imagine um problema que o aluno precisa traduzir para dois x mais cinco igual a quinze. Um aluno interpreta mal o enunciado e monta outra equação. Outro monta a equação certa e erra ao isolar o x. Os dois recebem zero num registro binário, mas pedem intervenções diferentes. Duval ajuda a entender a passagem entre registros de representação, e Brousseau, o erro como indício de obstáculo. O exame das estratégias escritas fica com o professor; codificar esses registros é trabalho futuro.

## 7. Objetivos específicos — Quatro objetivos, quatro produtos — 0:40

**Mostrar:** Percorrer os quatro objetivos e associar cada um ao respectivo produto.

**Fala:** O primeiro objetivo categorizou técnicas e finalidades nos 15 estudos. O segundo registrou limitações metodológicas e de relato, nas dimensões técnica, pedagógica e ética. O terceiro levou os achados à especificação: 26 grupos de requisitos, critérios para dados e modelos e uma arquitetura de referência. O quarto definiu como avaliar essa especificação. A aplicação dessa avaliação é futura.

## 8. Método — Revisão sistemática: busca em três camadas — 0:30

**Mostrar:** Destacar os três conjuntos de termos, o total de consultas e a faixa PRISMA e MMAT.

**Fala:** Combinei termos de matemática, técnica computacional e educação em 72 consultas, 48 em inglês e 24 em português, em quatro bases, de 2015 a 2026. A busca terminou em 31 de agosto de 2026. O PRISMA 2020 orienta o relato da seleção, e o MMAT 2018, a apreciação metodológica dos textos recuperados.

## 9. Fontes — Quatro bases de indexação complementares — 0:20

**Mostrar:** Apontar o conjunto das quatro fontes e a legenda das contagens.

**Fala:** Usei Semantic Scholar, OpenAlex, Crossref e CORE. Após remover 29 duplicatas, ficaram 11.875 registros. As contagens indicam a base de origem da versão mantida, não a cobertura exclusiva de cada base.

## 10. Fluxo PRISMA — Fluxo PRISMA da seleção — 0:50

**Mostrar:** Percorrer primeiro a triagem e a priorização, depois a recuperação e a avaliação dos textos completos.

**Fala:** O fluxo começou com 11.904 registros. Sem as duplicatas, a triagem excluiu 9.393, principalmente por resumo ausente ou curto. Restaram 2.482 para a priorização. Nela, 2.464 não avançaram: 2.459 pelo escore e cinco pelo escopo. Ficou uma lista preliminar de 18. Um saiu após a leitura do resumo. Dos 17 relatórios procurados, dois não foram recuperados. Dos 15 avaliados, um era protocolo sem resultados concluídos. Restam 14 textos empíricos recuperados.

## 11. Seleção original — 15 estudos na seleção; 14 textos recuperados — 0:30

**Mostrar:** Apontar o total de 15 e a divisão entre 14 textos e um estudo sem cópia verificável.

**Fala:** Dos 15 estudos da seleção original, 14 têm texto completo recuperado. Sokkhey permanece porque a seleção não foi refeita após a conferência. Sua linha na síntese usa só o resumo publicado, sem apreciação MMAT. Zeng também não foi recuperado, mas está fora dos 15. Por isso a categorização usa 15 estudos e o MMAT usa 14.

## 12. Corte de relevância — O corte 4,0 é heurístico: havia elegíveis abaixo dele — 0:45

**Mostrar:** Apontar o corte 4,0, comparar os três grupos e concluir pela limitação do recorte.

**Fala:** O escore serviu para priorizar a leitura. Para examinar o corte 4,0, fiz três verificações abaixo dele: 13 elegíveis entre 45 na faixa mais próxima, por censo; 29 entre 54 na seguinte, por seleção dirigida; e cinco entre 30 numa amostra aleatória estratificada. Os denominadores vêm do levantamento original. Como os procedimentos diferem, não combino essas proporções. Elas mostram que havia elegíveis abaixo do corte e delimitam a cobertura da revisão.

## 13. Qualidade metodológica — MMAT conferido: critério a critério, sem nota global — 0:40

**Mostrar:** Apontar S1, S2, a legenda e a faixa sobre a conferência do autor.

**Fala:** O MMAT começa com duas perguntas de triagem e segue com critérios por categoria. Nos 14 textos, a primeira teve 14 respostas Sim; a segunda, 13 Sim e uma inconclusiva. As respostas aparecem critério a critério, sem nota global. Conferi como revisor único. Nos três estudos mistos, os componentes separados seguem como apreciação assistida por IA.

## 14. Resultado — OE1 — Para que as técnicas são usadas nos 15 estudos — 0:40

**Mostrar:** Começar pela categoria mais frequente e usar as demais barras para mostrar a variedade de usos.

**Fala:** Predição ou classificação foi a categoria principal em oito dos 15 estudos; personalização ou tutoria, em três; intervenção didática, em dois; modelagem cognitiva e integração curricular, em um cada. A primeira descreve a tarefa computacional; as outras, finalidades de uso. Saber que um estudo usou um classificador diz pouco sobre seu papel em sala. Por isso a especificação exige declarar alvo e população.

## 15. Resultado — OE2 — O que falta nos relatos: a resposta mais comum é “não é possível concluir” — 0:45

**Mostrar:** Destacar Q2 a Q4 na linha dos sete estudos quantitativos descritivos e ligar o padrão às exigências de projeto.

**Fala:** Nos sete estudos quantitativos descritivos, Q2, Q3 e Q4 ficaram inconclusivos. Isso indica que a evidência disponível ao revisor não bastou para decidir sobre representatividade, medidas ou não resposta. Não indica falha demonstrada do estudo. Daí o que uma aplicação futura precisa documentar: a população, a seleção e a transformação dos dados, o que o modelo prevê e como foi avaliado.

## 16. Resultado — OE2 — Três eixos de risco viraram requisitos — 0:45

**Mostrar:** Percorrer as três colunas de risco e terminar pelo rodapé de equidade.

**Fala:** Esses três eixos vêm da discussão conceitual. No técnico, é preciso registrar quando o desfecho é definido e que dados existiam naquele momento, para não usar informação posterior na previsão. No pedagógico, a saída se apresenta como previsão, e o professor a interpreta com o contexto da turma. No ético, a especificação prevê finalidade, minimização, pseudonimização e controle de acesso. A análise de equidade por subgrupos ficou pendente porque o contrato de dados não declara colunas aprovadas para isso.

## 17. Síntese — O que a evidência permite especificar — 0:30

**Mostrar:** Acompanhar os três pontos numerados, do alvo à incerteza.

**Fala:** Com populações, alvos e métricas diferentes, não faz sentido um ranking de modelos. A especificação declara alvo e população, fixa uma referência simples para comparação futura e exige mostrar ao professor quanto foi observado, com quantas respostas e com que incerteza.

## 18. Alcance — O que o TCC entrega, e o que não entrega — 0:30

**Mostrar:** Comparar as duas colunas e terminar com as limitações do rodapé.

**Fala:** O produto é uma revisão com contagens auditáveis e uma especificação rastreável. Uma implementação exploratória verificou o fluxo técnico com dados sintéticos. A validação em escola e a avaliação de eficácia são trabalho futuro. Os limites são o revisor único, a triagem em texto completo e a extração com apoio de IA, elegíveis abaixo do corte e a especificação ainda não aplicada com participantes.

## 19. Evidências e limites — Exemplos de limitações nos estudos consultados — 0:40

**Mostrar:** Em cada exemplo, ligar a informação do relato à consequência para a interpretação.

**Fala:** He e colegas relatam oito turmas de 45 e amostras de 90 por comparação, sem explicar a relação, e o mesmo professor atende as duas turmas de controle. Isso pede denominador e unidade de análise explícitos. Nyantah e colegas descrevem a alocação ora como aleatória, ora como quase experimental, com diferenças já no pré-teste, e combinam animação com jigsaw. O resultado vale para a intervenção combinada, naquele contexto.

## 20. Resultado — OE3 — Da evidência aos requisitos: uma cadeia rastreável — 0:55

**Mostrar:** Ler a cadeia da esquerda para a direita. Explicar a diferença entre as duas matrizes e fechar com R04, F04 e F07.

**Fala:** Este é o centro da contribuição. A cadeia liga a revisão a 26 grupos de requisitos, sete funções, critérios de aceitação e um protocolo. A matriz de origem cita diretamente seis estudos em sete grupos. A matriz por estudo relaciona os 15 trabalhos a 18 grupos, como decisões de projeto motivadas por eles. Outros requisitos vêm de teoria, normas ou engenharia. Por exemplo, na proteção de dados, F04 limita a consulta individual a perfis autorizados, e F07 exporta a saída com identificadores pseudonimizados e sem dados pessoais desnecessários. Assim a justificativa vira uma condição conferível.

## 21. Arquitetura e saída — O professor vê indícios e incerteza, não um veredito — 1:20

**Mostrar:** Percorrer o fluxo à esquerda. Na saída fictícia, apontar os seis itens, a taxa observada, o intervalo de Wilson e a previsão separada.

**Fala:** À esquerda está o fluxo: fonte, licença e dicionário dos dados; vínculo entre item e habilidade; modelagem e avaliação; apresentação com o significado da previsão; revisão, em que o professor registra a decisão; e registro das versões, para rastrear a saída. À direita, um cartão fictício. Na habilidade de comparar frações, o estudante acertou quatro de seis itens, uma taxa de 0,67. O intervalo de Wilson de 95 por cento vai de 0,30 a 0,90. É amplo porque há poucas respostas, por isso o denominador aparece junto da taxa. Em separado, a média das probabilidades previstas é 0,65, sem intervalo próprio. Sem evidência de calibração em dados reais, o alerta de risco fica desabilitado. A professora examinaria as estratégias escritas antes de escolher a próxima atividade, sem transformar seis respostas em diagnóstico.

## 22. OE3 e OE4 — Regras do protocolo proposto — 1:05

**Mostrar:** Comparar o painel de escolha de modelo com a avaliação da especificação. Destacar as três condições e a regra do painel docente.

**Fala:** São duas decisões futuras. Na escolha de modelo, a referência é a regressão logística regularizada. Um candidato só entra se cumprir três condições na validação: melhorar a perda logarítmica, com o limite superior do intervalo de 95 por cento da diferença abaixo de zero na reamostragem pareada por estudante; não piorar Brier nem o erro de calibração esperado; e oferecer explicação local conferível. Se falhar, fica a referência. Na avaliação da especificação, cinco docentes participariam de duas rodadas. Ela é coerente se ao menos quatro derem três ou quatro em cada dimensão, sem problema crítico. Uma conferência técnica examina a origem dos requisitos, a arquitetura e a viabilidade. As regras foram fixadas antes da aplicação, que depende de tramitação ética.

## 23. Conclusão — Resposta: uma especificação verificável antes dos dados — 0:55

**Mostrar:** Retomar a pergunta de pesquisa, percorrer as quatro contribuições e concluir com os próximos passos.

**Fala:** Respondendo à pergunta: a especificação começa vinculando alvo e população às evidências, transforma as observações em requisitos com origem explícita e define como o professor examina as saídas. As contribuições são a tipologia de finalidades, as matrizes que tornam as decisões rastreáveis, as regras fixadas antes dos dados e as lacunas de relato do MMAT como orientação para estudos futuros. Os próximos passos são aplicar o protocolo com docentes após a tramitação ética, testar a regra de modelo com dados documentados, construir e validar a correspondência com a BNCC e estudar a codificação dos registros de representação.

## 24. Encerramento — 0:15

**Mostrar:** Apontar o QR e a referência ao texto do TCC.

**Fala:** Obrigado pela atenção. O QR leva ao repositório, onde estão o texto, os dados derivados e o código. Fico à disposição para as perguntas.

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
