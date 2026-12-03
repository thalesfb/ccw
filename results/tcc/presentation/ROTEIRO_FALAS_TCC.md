# Roteiro de falas — defesa do TCC

Roteiro do deck canônico Slidev (`presentation/slides.md`, 24 slides). As mesmas falas estão nas notas do apresentador de cada slide (tecla `P` no Slidev abre o modo apresentador). Ao alterar uma fala, altere os dois lugares; o teste `research/tests/test_presentation_script.py` confere a correspondência.

Os tempos da tabela são metas de ensaio e somam 19 min 30 s, com 30 s de margem até o limite de 20 min. A fala desenvolve os pontos mostrados na tela em linguagem oral. Use as indicações de tela para guiar a atenção da banca.

O texto falado tem cerca de 2230 palavras. Pelo relato de que a leitura do roteiro anterior levava cerca de 10 min, a referência provisória é aproximadamente 120 palavras por minuto. Nesse ritmo, esta versão tem cerca de 18 min 35 s de fala. Cronometre também os momentos de apontar, olhar para a banca e mudar de slide para conferir a duração total.

A numeração inclui a capa e segue o endereço no Slidev. Cada bloco indica o que mostrar na tela e a fala sugerida. A fonte é o LaTeX da versão `tcc-banca-2026-11-27`, enviada à banca.

| Slide | Tema | Tempo alvo | Acumulado |
|---:|---|---:|---:|
| 1 | Capa | 0:25 | 0:25 |
| 2 | Contexto — O problema: ler a aprendizagem em turmas heterogêneas | 0:40 | 1:05 |
| 3 | Objetivo geral — O que o trabalho propõe | 0:50 | 1:55 |
| 4 | Problema de pesquisa — Pergunta de pesquisa | 0:25 | 2:20 |
| 5 | Base conceitual — Cinco distinções interpretativas | 1:00 | 3:20 |
| 6 | Didática da matemática — Acertar ou errar não revela o tipo de erro | 0:45 | 4:05 |
| 7 | Objetivos específicos — Quatro objetivos, quatro produtos | 0:45 | 4:50 |
| 8 | Método — Revisão sistemática: busca em três camadas | 0:35 | 5:25 |
| 9 | Fontes — Quatro bases de indexação complementares | 0:25 | 5:50 |
| 10 | Fluxo PRISMA — Fluxo PRISMA da seleção | 0:55 | 6:45 |
| 11 | Seleção original — 15 estudos na seleção; 14 textos recuperados | 0:35 | 7:20 |
| 12 | Corte de relevância — O corte 4,0 é heurístico: havia elegíveis abaixo dele | 0:55 | 8:15 |
| 13 | Qualidade metodológica — MMAT conferido: critério a critério, sem nota global | 0:45 | 9:00 |
| 14 | Resultado — OE1 — Para que as técnicas são usadas nos 15 estudos | 0:50 | 9:50 |
| 15 | Resultado — OE2 — O que falta nos relatos: a resposta mais comum é “não é possível concluir” | 0:55 | 10:45 |
| 16 | Resultado — OE2 — Três eixos de risco viraram requisitos | 0:55 | 11:40 |
| 17 | Síntese — O que a evidência permite especificar | 0:40 | 12:20 |
| 18 | Alcance — O que o TCC entrega, e o que não entrega | 0:35 | 12:55 |
| 19 | Evidências e limites — Exemplos de limitações nos estudos consultados | 0:50 | 13:45 |
| 20 | Resultado — OE3 — Da evidência aos requisitos: uma cadeia rastreável | 1:10 | 14:55 |
| 21 | Arquitetura e saída — O professor vê indícios e incerteza, não um veredito | 1:45 | 16:40 |
| 22 | OE3 e OE4 — Regras do protocolo proposto | 1:25 | 18:05 |
| 23 | Conclusão — Resposta: uma especificação verificável antes dos dados | 1:10 | 19:15 |
| 24 | Encerramento | 0:15 | 19:30 |

## 1. Capa — 0:25

**Mostrar:** Título, autoria e orientação.

**Fala:** Boa tarde. Sou Thales Ferreira Batista. Neste trabalho, investiguei como as técnicas computacionais podem ajudar o professor a interpretar evidências de desempenho em matemática. Vou mostrar o caminho que vai da revisão da literatura até uma especificação com requisitos, exemplos de saída e critérios para avaliação futura.

## 2. Contexto — O problema: ler a aprendizagem em turmas heterogêneas — 0:40

**Mostrar:** Começar pela ideia da média à esquerda. Usar a lista à direita para desenvolver o contexto e retomar o papel do professor.

**Fala:** Uma média resume a turma, mas dois estudantes com a mesma nota podem ter dificuldades diferentes. Esse é o desafio de uma turma em que cada um chega com conhecimentos prévios e ritmos distintos. O professor precisa interpretar os registros e planejar o que fazer, e uma única intervenção pode deixar algumas necessidades de fora. Na pesquisa, existe outro desafio: os estudos usam técnicas, alvos e contextos diferentes. Foi por isso que eu organizei essa literatura e usei os achados para definir como a tecnologia poderia apoiar a interpretação do professor.

## 3. Objetivo geral — O que o trabalho propõe — 0:50

**Mostrar:** Começar por OBJETO. Desenvolver o objetivo central e ligar PARA QUÊ ao ESCOPO.

**Fala:** Eu parti das pesquisas sobre técnicas computacionais aplicadas à educação matemática, no recorte de 2015 a 2026. Com base nesse mapeamento, propus uma especificação técnica e pedagógica de protótipo. Imagine o professor consultando evidências de uma atividade por estudante e habilidade. A proposta é mostrar o que foi observado e a incerteza dessa leitura, para que o professor decida como ajustar o ensino. É nesse sentido que falo em personalização. O que eu entrego aqui é a revisão e a especificação documental. A validação do protótipo e a avaliação de eficácia ficam para outra etapa.

## 4. Problema de pesquisa — Pergunta de pesquisa — 0:25

**Mostrar:** Acompanhar a pergunta na tela até o trecho sobre as evidências da literatura.

**Fala:** A pergunta é: como estruturar uma especificação técnica e pedagógica de protótipo para apoiar a interpretação docente da aprendizagem matemática a partir das evidências e técnicas computacionais identificadas na literatura? Para responder, eu precisava mostrar de onde vêm os requisitos, que funções os atendem e como verificar se a saída faz sentido para quem ensina.

## 5. Base conceitual — Cinco distinções interpretativas — 1:00

**Mostrar:** Percorrer as cinco distinções e terminar pela regra de leitura.

**Fala:** Desempenho observado é o que o estudante fez numa tarefa, como o número de acertos. Probabilidade preditiva é uma estimativa do modelo para um alvo definido. Proficiência estimada já exige um modelo de mensuração e evidência de validade. Competência envolve mobilizar conhecimentos, habilidades, atitudes e valores em uma situação. Aprendizagem pressupõe mudança ao longo do tempo. Essas distinções mudam o projeto: uma taxa de acertos descreve aquela atividade, e a probabilidade responde à pergunta que o modelo foi treinado para estimar. Para chamar qualquer uma dessas saídas de proficiência ou de aprendizagem, seria preciso apresentar evidência adicional. Isso fica mais claro com um exemplo de sala de aula.

## 6. Didática da matemática — Acertar ou errar não revela o tipo de erro — 0:45

**Mostrar:** Apontar o exemplo do 7º ano e comparar os dois tipos de erro antes do quadro de diagnóstico.

**Fala:** Imagine uma situação que o aluno precisa traduzir para dois x mais cinco igual a quinze. Um aluno pode interpretar mal o enunciado e escrever outra equação. Outro pode montar a equação certa e errar ao isolar o x. Os dois recebem zero num registro binário, mas as respostas pedem intervenções diferentes. Duval ajuda a entender a passagem entre os registros de representação, e Brousseau ajuda a pensar no erro como indício de um obstáculo. O professor pode examinar as estratégias escritas. A codificação desses registros fica como trabalho futuro.

## 7. Objetivos específicos — Quatro objetivos, quatro produtos — 0:45

**Mostrar:** Percorrer os quatro objetivos e associar cada um ao respectivo produto.

**Fala:** O primeiro objetivo categorizou as técnicas e finalidades nos 15 estudos. O segundo registrou sistematicamente limitações metodológicas e de relato e discutiu as dimensões técnica, pedagógica e ética. O terceiro levou os achados à especificação: são 26 grupos de requisitos, critérios para escolher dados e modelos e uma arquitetura de referência. O quarto definiu como avaliar a coerência e a viabilidade dessa especificação. O protocolo já fixa os critérios da avaliação, cuja aplicação é futura.

## 8. Método — Revisão sistemática: busca em três camadas — 0:35

**Mostrar:** Destacar os três conjuntos de termos, o total de consultas e a faixa PRISMA e MMAT.

**Fala:** Combinei três conjuntos de termos: matemática, técnica computacional e educação. Foram 72 consultas, 48 em inglês e 24 em português, em quatro bases, com recorte de 2015 a 2026. A busca terminou em 31 de agosto de 2026. O PRISMA 2020 orienta como relato as etapas da revisão. O MMAT 2018 orienta a apreciação metodológica dos textos recuperados. São tarefas diferentes: uma torna a seleção transparente, a outra examina o material disponível.

## 9. Fontes — Quatro bases de indexação complementares — 0:25

**Mostrar:** Apontar o conjunto das quatro fontes e a legenda das contagens.

**Fala:** Usei Semantic Scholar, OpenAlex, Crossref e CORE. Após remover 29 duplicatas, ficaram 11.875 registros na triagem. Cada contagem indica a base de origem da versão que ficou no conjunto. Um mesmo trabalho podia aparecer em mais de uma fonte, por isso essas contagens não medem a cobertura exclusiva de cada base.

## 10. Fluxo PRISMA — Fluxo PRISMA da seleção — 0:55

**Mostrar:** Percorrer primeiro a triagem e a priorização, depois a recuperação e a avaliação dos textos completos.

**Fala:** O fluxo começou com 11.904 registros. Depois de retirar as duplicatas, as regras de triagem excluíram 9.393, principalmente por resumo ausente ou curto. Restaram 2.482 para a priorização. Nessa etapa, 2.459 não avançaram pelo escore e cinco pelo escopo, o que deixou uma lista preliminar de 18. Um saiu após a leitura do resumo. Dos 17 relatórios procurados, dois não foram recuperados. Entre os 15 textos avaliados, um era protocolo sem resultados concluídos. Isso deixa 14 textos empíricos recuperados. O quadro seguinte explica por que a seleção original reúne 15 estudos.

## 11. Seleção original — 15 estudos na seleção; 14 textos recuperados — 0:35

**Mostrar:** Apontar o total de 15 e a divisão entre 14 textos e um estudo sem cópia verificável.

**Fala:** Dos 15 estudos da seleção original, 14 têm texto completo recuperado. O estudo de Sokkhey permanece na seleção porque ela não foi refeita após a conferência. Para esse estudo, a síntese se baseia apenas no resumo publicado e não houve apreciação MMAT. O relatório de Zeng também não foi recuperado, mas está fora dos 15. Essa distinção explica por que os resultados de categorização e do MMAT usam totais diferentes.

## 12. Corte de relevância — O corte 4,0 é heurístico: havia elegíveis abaixo dele — 0:55

**Mostrar:** Apontar o corte 4,0, comparar os três grupos e concluir pela limitação do recorte.

**Fala:** O escore de relevância serviu para priorizar a leitura. Para examinar o efeito do corte 4,0, o trabalho registra três verificações abaixo dele. Na faixa mais próxima do corte, apareceram 13 elegíveis entre 45 examinados por censo. Na faixa seguinte, foram 29 entre 54 de uma seleção dirigida. Na terceira, cinco entre 30 de uma amostra aleatória estratificada. Os denominadores vêm do levantamento original, antes das correções de duplicatas e anos. Como os procedimentos de seleção diferem, não combino essas proporções para estimar o que ficou de fora. O resultado é suficiente para mostrar que havia elegíveis abaixo do corte e delimitar a cobertura da revisão.

## 13. Qualidade metodológica — MMAT conferido: critério a critério, sem nota global — 0:45

**Mostrar:** Apontar S1, S2, a legenda e a faixa sobre a conferência do autor.

**Fala:** O MMAT começa com duas perguntas de triagem, aplicadas a todos os textos, e depois usa critérios próprios de cada categoria. Nos 14 textos, a primeira pergunta teve 14 respostas Sim. A segunda teve 13 Sim e uma inconclusiva. As respostas aparecem critério a critério, sem nota global. Fiz a conferência como revisor único. Nos três estudos mistos, as apreciações separadas dos componentes quantitativo e qualitativo ficaram fora dessa conferência e seguem identificadas como assistidas por IA.

## 14. Resultado — OE1 — Para que as técnicas são usadas nos 15 estudos — 0:50

**Mostrar:** Começar pela categoria mais frequente e usar as demais barras para mostrar a variedade de usos.

**Fala:** Predição ou classificação foi a categoria principal em oito dos 15 estudos. Personalização ou tutoria apareceu em três. Intervenção didática apareceu em dois, modelagem cognitiva em um e integração curricular em um. A primeira categoria é definida pela tarefa computacional. As outras descrevem finalidades de uso. Essa diferença importa: saber que um estudo usou um classificador diz pouco sobre seu papel em sala. Para interpretar o resultado, precisamos saber o que ele tentou prever, para quem e em que contexto. Essa é uma das razões para explicitar alvo e população na especificação.

## 15. Resultado — OE2 — O que falta nos relatos: a resposta mais comum é “não é possível concluir” — 0:55

**Mostrar:** Destacar Q2 a Q4 na linha dos sete estudos quantitativos descritivos e ligar o padrão às exigências de projeto.

**Fala:** Nos sete estudos quantitativos descritivos, Q2, Q3 e Q4 ficaram inconclusivos. Essa resposta indica que a evidência disponível ao revisor não foi suficiente para decidir sobre o critério, por exemplo, sobre representatividade, medidas ou não resposta. O resultado ajuda a dizer o que uma futura aplicação precisa documentar. Precisamos saber quem compõe a população, como os dados foram selecionados e transformados, o que o modelo prevê e com que avaliação o resultado foi obtido. Sem essa informação, o desempenho reportado tem alcance restrito ao contexto descrito.

## 16. Resultado — OE2 — Três eixos de risco viraram requisitos — 0:55

**Mostrar:** Percorrer as três colunas de risco e terminar pelo rodapé de equidade.

**Fala:** Esses três eixos vêm da discussão conceitual. No eixo técnico, é preciso registrar o momento em que o desfecho é definido e quais dados estariam disponíveis naquele ponto. O requisito evita usar, na previsão, informação que só aparece depois do desfecho. No eixo pedagógico, a saída identifica a previsão como previsão, e o professor interpreta os indícios com o contexto da turma. No eixo ético, a especificação prevê finalidade, minimização, pseudonimização e controle de acesso. A análise de equidade por subgrupos ficou pendente porque o contrato de dados vigente não declara colunas aprovadas para isso.

## 17. Síntese — O que a evidência permite especificar — 0:40

**Mostrar:** Acompanhar os três pontos numerados, do alvo à incerteza.

**Fala:** Os estudos lidam com populações, alvos e métricas diferentes. Em vez de tentar produzir um ranking entre resultados de contextos distintos, a especificação começa por declarar qual alvo será previsto e para qual população. Depois, fixa uma referência simples para uma comparação futura. E, na apresentação dos resultados, exige que o professor veja quanto foi observado, a partir de quantas respostas, e qual incerteza acompanha essa observação. Esses são critérios de projeto derivados da discussão integrada.

## 18. Alcance — O que o TCC entrega, e o que não entrega — 0:35

**Mostrar:** Comparar as duas colunas e terminar com as limitações do rodapé.

**Fala:** O produto é uma revisão com contagens auditáveis e uma especificação que permite rastrear decisões. Houve uma implementação exploratória para verificar o fluxo técnico com dados sintéticos. A validação em escola e a avaliação de eficácia ficaram como trabalho futuro. A revisão teve um único revisor. A triagem em texto completo e a extração usaram IA, e eu conferi o MMAT dos 14 textos recuperados. O corte deixou elegíveis de fora, e a especificação ainda não foi aplicada com participantes.

## 19. Evidências e limites — Exemplos de limitações nos estudos consultados — 0:50

**Mostrar:** Em cada exemplo, ligar a informação do relato à consequência para a interpretação.

**Fala:** No primeiro exemplo, He e colegas relatam oito turmas de 45 e amostras de 90 nas comparações. A relação entre esses números não fica clara, e o mesmo professor atende as duas turmas de controle. Isso motiva explicitar o denominador e a unidade de análise. No segundo, Nyantah e colegas descrevem a alocação das escolas ora como aleatória, ora como quase experimental. Era uma escola por condição, com diferenças já presentes no pré-teste. A intervenção combina animação e jigsaw. Logo, o resultado se refere à intervenção combinada e às condições daquele estudo. Os dois exemplos ilustram por que delimitei as inferências na especificação.

## 20. Resultado — OE3 — Da evidência aos requisitos: uma cadeia rastreável — 1:10

**Mostrar:** Ler a cadeia da esquerda para a direita. Explicar a diferença entre as duas matrizes e fechar com R04, F04 e F07.

**Fala:** O centro da contribuição é este caminho da revisão até algo que possa ser verificado. A cadeia liga a evidência analisada a 26 grupos de requisitos, sete funções, critérios de aceitação e um protocolo. A matriz de origem diz por que existe cada requisito e até onde vai sua justificativa. Nela, seis estudos são citados diretamente em sete grupos. A matriz por estudo percorre os 15 trabalhos e os relaciona a 18 grupos. Essa leitura mais ampla registra decisões de projeto motivadas pelos trabalhos. Há também requisitos baseados em teoria, normas ou escolhas de engenharia. Por exemplo, a proteção de dados tem fundamento normativo. Em F04, o critério limita a consulta individual a perfis autorizados. Em F07, o pacote de exportação deve permitir rastrear a saída usando identificadores pseudonimizados e evitando dados pessoais desnecessários. Assim, a justificativa ganha uma condição concreta que pode ser conferida.

## 21. Arquitetura e saída — O professor vê indícios e incerteza, não um veredito — 1:45

**Mostrar:** Percorrer o fluxo à esquerda. Na saída fictícia, apontar os seis itens, a taxa observada, o intervalo de Wilson e a previsão separada.

**Fala:** À esquerda, a arquitetura começa com a fonte, a licença e o dicionário dos dados. Na preparação, é preciso documentar o vínculo entre o item e a habilidade. Depois vêm a modelagem e a avaliação. A apresentação mostra os indícios e explica o que a previsão significa e em que contexto pode ser interpretada. Na etapa de revisão, o professor registra sua decisão e a justificativa. O registro e a exportação guardam as versões para que a saída possa ser rastreada. À direita, imagine uma professora olhando a habilidade de comparar frações. O estudante acertou quatro de seis itens, o que dá uma taxa observada de 0,67. O intervalo de Wilson de 95 por cento vai de 0,30 a 0,90. Ele é amplo porque temos poucas respostas. Isso mostra por que o denominador precisa aparecer junto da taxa. Em separado, a tela mostra a média das probabilidades previstas. No exemplo, essa média é 0,65 e não tem intervalo próprio. Ainda não há evidência de calibração em dados educacionais reais, e o alerta de risco fica desabilitado. O cartão é fictício. Numa conversa pedagógica, a professora poderia examinar as estratégias escritas antes de escolher a atividade seguinte. É assim que a saída apoia uma decisão docente sem converter seis respostas em diagnóstico.

## 22. OE3 e OE4 — Regras do protocolo proposto — 1:25

**Mostrar:** Comparar o painel de escolha de modelo com a avaliação da especificação. Destacar as três condições e a regra do painel docente.

**Fala:** Há duas decisões futuras distintas. A primeira é a escolha de modelo. A referência é uma regressão logística regularizada. Um candidato mais complexo só entra se cumprir três condições na validação: melhorar a perda logarítmica, com o limite superior do intervalo de 95 por cento da diferença abaixo de zero na reamostragem pareada por estudante, não piorar Brier nem o erro de calibração esperado e oferecer uma explicação local que possa ser conferida. Se uma condição falhar, fica a referência. O conjunto de teste fica reservado para relatar o modelo escolhido. A segunda decisão examina a especificação documental. Cinco docentes participariam de duas rodadas. A regra exige que pelo menos quatro deem nota três ou quatro em cada dimensão, sem problema crítico. A conferência técnica examina separadamente a origem do requisito, a consistência com a arquitetura e as condições técnicas de execução. Os dois procedimentos foram definidos antes da aplicação. O painel depende de tramitação ética.

## 23. Conclusão — Resposta: uma especificação verificável antes dos dados — 1:10

**Mostrar:** Retomar a pergunta de pesquisa, percorrer as quatro contribuições e concluir com os próximos passos.

**Fala:** Voltando à pergunta de pesquisa, a especificação começa por vincular o alvo e a população às evidências disponíveis. Em seguida, transforma as observações em requisitos com origem explícita e estabelece como o professor poderá examinar as saídas. A tipologia organiza as finalidades dos estudos. As matrizes tornam as decisões de projeto rastreáveis. As regras definidas com antecedência dizem como comparar um modelo e como avaliar a coerência da especificação. E as lacunas do MMAT ajudam a orientar o que estudos futuros precisam relatar. Agora, o próximo passo é aplicar o protocolo com docentes após a tramitação ética e testar a regra de modelo com dados documentados. Para aproximar a proposta da sala de aula brasileira, também é preciso construir e validar a correspondência com a BNCC e estudar a codificação dos registros de representação.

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
