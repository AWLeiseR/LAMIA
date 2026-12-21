
Primeiro artigo 
# Inteligencia Artificial e aprendizado de Máquina

- Inteligencia Artificial: é um campo de ciência da computadção que  estuda e implementa sistema que executam tarefas que antes exigiam uma inteligência humana.

- O seu objetivo é construir modelos e algoritmos para que as máquinas ajam de forma inteliggente, aprendendo com os dados, tomando decisões e resolvendo problemas até mesmo compreendendo e interpretando linguagem humana.

- Aprendizado de Máquina (Machine Learning) é uma das técnicas de IA usadas para se atingir o objetivo acima.

- ML permite que a máquina aprenda apartir dos dados sem explicitamente serem programados ou fixadas regras. O algoritmo aprende padrões e relaçoes entre os dados para fazer previsões ou tomar decisões.

## Conceitos:
- Conjunto de Dados (dataset): exemplos que o algoritmo usa pra aprender, cada exemplo é composto por um input (caracteristicas ou dados de entradas) e um output (saída, resposta conhecida).
- Aprendizado - Processo de analise do conjunto de dados para identificar padrões e relações, assim quando testado com novos dados ele podera aplicar os padrões aplicados
- Modelo - Representação do modelo adquirido com o algoritmo de ML a partir do aprendizado sobre o dataset
- Treinamento - processo que o algoritmo é exposto ao conjunto de dados para aprender a partir dele, durante esse processo o modelo é alteado iterativamente para melhor se adaptar aos dados.
- Teste - Processo onde o modelo é observado ou avalidado ao ter contato com dados que não foram usados no treinamento. Isso permite verificar se o modelo se comporta de forma estavel com novos dados e se é capaz de fazer previsões e decisões.

## Tipos de ML

### Aprendizado supervisionado (Supervised Learning)
- Nessa técnica o dataset vem com os input e os output esperado.
- Classificação: classificar se o email é spam ou não spam
- Regressão: prever o preço de um casa com base em suas caracteristicas

### Aprendizado Não Supervisionado (Unsupervised Learning)
- O algoritmo recebe um dataset sem os rótulos, seu objetivo é encontrar os padrões ocultos nos dado. Não são fornecidos os outputs
- Agrupamento (Clustering): agrupar clientes em segmentos com base em padrões de compras
- Redução de Dimensionalidade: compactar os dados, reduzindo suas caracteristicas sem perder muita informação

### Aprendizado por Reforço (Reinforcement Learning)
- O algoritmo recebe uma recompensa (positiva ou negativa) acada ação que toma, assim aprende com o objetivo de obter a maior recompensa possível.
- Exemplo: algoritmo de jogar xadrez, robo aprendendo a navegar em um ambiente

## Desafios

- Disponibilidade e qualidade dos dados: Para ser feito o treinamento é preciso de dados de qualidade para fazer o treinamento e muitas vezes não é possível coletar dados relevantes e suficientes por causa de restrições e por serem dispersos entre várias fontes de dados

- Overfitting e underfitting: Ajustar o modelo com a quantidade certa de treinamento é um desafio, caso o modelo seja muito complexo não consegue generalizar (Overfitting) e caso seja muito simples pode ignorar padões importantes (undefitting)

- Interpretabilidade dos Modelos: Modelos de aprendizado com redes neurais profundas podem ser complexos e difíceis de interpretar, o que é muito importante em setores como a área médica onde é preciso entender o porque o modelo chegou a esse resultado.

- Escalabilidade: Os conjuntos de dados crescem a cada dia, um desafio é fazer o conjunto continuar funcionaldo nominalmente independente da quantidade de dados.

## Possíveis integrações 

- Medicina e Saúde: detecção de doenças, diagnosticos precisos, tratamentos personalizados para a genética do paciente

- Stor Financeiro: Detecção de fraudes, análise de riscos de crédito e previsão de tendendicas de mercado.

- Transporte e logistica: otimização de rotas, gerenciar estoques e planejar distribuição de eficiente de mercado.

- Agricultura inteligente: monitorar safras, prever pragas e doenças, otimizar o uso de recursos agrícolas

- PLN: chatbots inteligentes, análise de sentimentos em mídias sociais, tradução automatica e resumo de textos

- Visão computacional: reconhecimento de objetos, pessoas e imagens médicas

- Cidades Inteligentes: melhroar eficiência de gerenciamento de tráfego, sistemas transporte público, previsão e prevenção de aciedentes

## Conclusão
- IA área abrangente, existe diversas áreas e tipos de abordagens. Aprendizado de Máquina é uma das abordagens usadas em IA.

---

Segundo artigo
# Inteligência artificial (IA) x machine learning (ML)

- IA e ML são usados como sinonimos pois existe uma relação forte, mas são tecnologias diferentes

## Inteligência Artificial

- Campo da computação que usa tecnologia para criar maquinas e computadores capazes de imitar funções cognitivas associadas à inteligencia humana.

- Tipos de IA:

    - Inteligencia Artifical Estreita (ANI): IA especializada do nosso cotidiano (como reconhecimento de imagens)

    - Inteligencia artificial Geral (AGI): IA com nível humano capaz de realizar qualquer tarefa intelectual.

    - Superinteliência artificial (ASI): IA teórica que supera o intelecto humano.

* A ANI predomina, mas a grande busca é pela AGI

- Muitas vezes a IA é considerada um sistema só mas sãoum conjunto de sistemas que permiti aprender, agir e resolver um problema complexo

## Machine Learning
- Subconjunto de inteligência artificial que permite a máquina ou sistema aprender ou melhorar com base na experiência.

- Os modelos de machine learninf melhoram o desempenho ao longo do tempo conforme são treinados.

- Os modelos de ML são a saída ou o que aprenderam com a execução dos algoritmos de  dados de treino.

- IA conceito mais amplo, que busca que a máquina aja , detecte, motiva e se adapte com um humano

- ML é uma aplicação de IA que permite a maquina extrair e aprender com os dados de maneira autonoma

## Diferenças entre AI e ML

### IA
- Ideia de que a máquina reproduz padrões da inteligencia humana
    - Simular inteligencia humana para resolver problemas
    - Desenvolver sistemas para realizar tarefas complexas como uma intervenção humana
    - muitos aplicativos
    - usa tecnologia em um sistema para imitar a tomada de decisão humana
    - Funciona com todo o tipo de dados: estruturados, semiestruturados e não estruturados
    - Usa a lógica e arvore de decisão para aprender, raciocinar e se corrigir

### ML
- Ensinar uma máquina realizar uma tarefa específica e fornecer resultados precisos identificando padrões.
    - Aprende de maneira autonoma com os dados passados
    - criação de máquinas que possam aprender com os dados para aumentar a precisão de saida
    - Treinar as máquinas com dados para realizar tarefas específicas e fornecer resultados precisos.
    - O machine learning tem um escopo limitado de usos.
    - O ML usa algoritmos de autoaprendizado para produzir modelos preditivos.
    - O ML só pode usar dados estruturados e semiestruturados.
    - Os sistemas de ML dependem de modelos estatísticos para aprender e podem fazer correções automaticamente quando recebem novos dados.

## Beneficios
- Intervalos de dados mais amplos: Analisa e ativa mais fontes de dados estruturados e não estruturados.

- Mais rapidez na tomada de decisões: Melhora a integridade de dados, acelera o tratamento de dados e reduz erros humanos para tomar decisões mais rápidas e fundamentadas.

- Eficiência: Aumenta a eficiência operacional e reduz custos.

- Integração analítica: Permite capacitar os funcionários ao integrar insights e análises preditivas a relatórios e aplicativos empresariais.

Recursos de IA e ML
A inteligência artificial e o machine learning raramente funcionam de maneira isolada. O ML funciona como o mecanismo que permite que o sistema de IA mais amplo aprenda, se adapte e melhore seu desempenho ao longo do tempo.

As capacidades atuais dos sistemas de IA que integram ML são definidas por várias áreas principais:

IA multimodal: esse recurso integra diversas fontes de dados, incluindo texto, imagens, vídeo, código e áudio, além do texto tradicional. Os modelos de ML são treinados com esses dados variados, permitindo que os aplicativos de IA ofereçam aos clientes experiências muito sofisticadas e personalizadas, como a pesquisa de informações usando uma combinação de comandos de texto e voz.

Raciocínio aprimorado e IA agêntica: os modelos de IA modernos estão ganhando recursos de raciocínio avançados. Com isso, eles vão além do reconhecimento básico de padrões para tomar decisões complexas e criar planos detalhados para atingir metas. A IA agêntica usa modelos treinados com ML para executar e orquestrar fluxos de trabalho de várias etapas de forma autônoma em nome de pessoas ou empresas.

Hiperpersonalização e otimização em tempo real: no e-commerce e no varejo, os algoritmos de ML analisam grandes quantidades de dados de clientes para identificar padrões e prever a demanda, enquanto o sistema geral de IA usa essas previsões para fornecer recomendações personalizadas sobre produtos e otimizar os processos da cadeia de suprimentos em tempo real.

Ampliação dos diagnósticos: na área da saúde, os modelos de ML são treinados com milhões de imagens médicas e registros de pacientes para identificar com precisão condições como câncer ou doenças cardiovasculares. Os sistemas de IA usam esses insights baseados em ML para ajudar no diagnóstico e oferecer dados de monitoramento de pacientes em tempo real aos médicos.

Aplicativos de IA e ML
A inteligência artificial e o machine learning podem ser aplicados de várias maneiras, permitindo que as organizações automatizem processos manuais ou repetitivos que ajudam a tomar decisões fundamentadas.
Empresas de todos os setores estão usando a IA e o ML de várias maneiras para transformar o trabalho e os negócios. Incorporar os recursos de IA e ML nas estratégias e sistemas ajuda as organizações a repensar o uso dos dados e os recursos disponíveis, impulsionar a produtividade e a eficiência, melhorar a tomada de decisões baseada em dados com análises preditivas e aprimorar a experiência dos clientes e funcionários.

Veja a seguir alguns dos usos mais comuns de IA e ML:

Saúde e ciências biológicas
Análise e insights de históricos de saúde de pacientes, previsão e modelagem de resultados, desenvolvimento acelerado de medicamentos, diagnóstico aprimorado, monitoramento de pacientes e extração de informações de notas clínicas.

Fabricação
Monitoramento de máquinas de produção, manutenção preditiva, análise de IoT e eficiência operacional.

E-commerce e varejo
Otimização de inventário e da cadeia de suprimentos, previsão de demanda, pesquisa visual, ofertas e experiências personalizadas e mecanismos de recomendação.

Serviços financeiros
Avaliação e análise de riscos, detecção de fraudes, negociação automatizada e otimização de processamento de serviços.

Telecomunicações
Redes inteligentes e otimização de rede, manutenção preditiva, automação de processos de negócios, planejamento de upgrade e previsão de capacidade.

# Relatório em si

Relatório 3 - O que é Inteligência Artificial e Aprendizado de Máquina?
Alan Willy Leiser

1. Introdução
Os termos Inteligência Artificial (IA) e Aprendizado de Máquina ou Machine Learning (ML) muitas vezes são usados como palavras sinônimas, entretanto não representam o mesmo conceito. O objetivo dessa aula foi entender o que é cada uma das áreas, qual sua relação e como se diferenciam. A tarefa consistia em ler e extrair as informações de dois artigos relacionados ao tema.
2. Desenvolvimento
Os artigos referentes a essa tarefa retratavam a confusão que ocorre entre os termos Inteligência Artificial e Aprendizado de Máquina. Esse fenômeno acontece pois os dois conceitos são muito próximos. Com o objetivo de evitar o uso errôneo é preciso que se saiba o significado de cada um.

2.1 Inteligência Artificial e Machine Learning
Inteligência Artificial é o termo usado para uma área de estudo da ciência da computação que busca explorar e desenvolver máquinas que atuem como humanos, tanto nas ações como nos pensamentos. 
O setor pode ser dividido em alguns grupos:
Inteligência Artificial Estreita (ANI): IA especializada do nosso cotidiano (como reconhecimento de imagens).
Inteligência Artificial Geral (AGI): IA com nível humano capaz de realizar qualquer tarefa intelectual.
Superinteligência Artificial (ASI): IA teórica que supera o intelecto humano.
Já o conceito de Machine Learning representa uma técnica dentre várias que a Inteligência Artificial usa para atingir seu objetivo.
Essa técnica busca fazer com que o algoritmo não precise ter as regras fixas como nos programas determinísticos que usam a lógica de programação. O Machine Learning permite que, através da exposição aos dados, a própria máquina descubra ou identifique essas regras. 
As regras, por sua vez, são os padrões identificados ao analisar todos os dados fornecidos como input para o algoritmo.
Buscando encontrar esses padrões, foram desenvolvidas algumas técnicas, entre elas estão:
•	Aprendizado Supervisionado (Supervised Learning): O algoritmo recebe os dados que são compostos por input (entrada) e output (saída esperada), por exemplo uma foto de um cachorro como entrada e a saída a classificação “cachorro”.

•	Aprendizado Não Supervisionado (Unsupervised Learning): O algoritmo recebe apenas as entradas (dados) sem nenhuma identificação de saída; essa técnica busca estimular o algoritmo a achar padrões ocultos nos dados. Pode-se colocar como exemplo várias fotos de gatos e cachorros e o algoritmo vai identificar as diferenças entre elas por agrupamento.

•	Aprendizado por Reforço (Reinforcement Learning): Esse método recompensa positivamente ou negativamente o modelo a cada ação que toma, assim ele busca meios de obter a maior recompensa. Um exemplo são os jogos como o de xadrez, em que, conforme a jogada e a sua influência no jogo, recebe uma pontuação.

2.2 Características

Critério	Inteligência Artificial (IA)	Machine Learning  (ML)
Objetivo	Simular inteligência humana para resolver problemas	Aprende de maneira autônoma com os dados passados
Escopo	Amplo, múltiplas aplicações	Tarefas específicas baseadas em dados
Tipos de dados	Estruturados, semiestruturados e não estruturados	Estruturados e semiestruturados
Forma de funcionamento	Usa a lógica e árvore de decisão para aprender, raciocinar e se corrigir	Depende de modelos estatísticos para aprender e pode fazer correções automaticamente quando recebe novos dados


2.3 Funcionamento do Machine Learning
●	Conjunto de Dados (Dataset): Exemplos de dados usados pelo algoritmo para aprender, são compostos por um exemplo de entrada (input) e podem ou não ter exemplo de saída (output).
●	Treinamento: Processo em que o algoritmo é exposto ao conjunto de dados para aprender a partir dele; durante esse processo o modelo é alterado iterativamente para melhor se adaptar aos dados.
●	Aprendizado: Processo de análise do conjunto de dados para identificar padrões e relações; assim, quando testado com novos dados, ele poderá aplicar os padrões aprendidos.
●	Modelo: Representação do conhecimento adquirido com o algoritmo de ML a partir do aprendizado sobre o dataset.
●	Teste: Processo em que o modelo é exposto a novos dados e é possível observar se ele é capaz de generalizar ou aplicar os padrões aprendidos em dados novos.
2.4 Benefícios, Recursos Atuais e Aplicações

Ao aplicar a Inteligência Artificial e o Aprendizado de Máquina, pode-se abranger uma gama maior de dados (estruturados, semiestruturados ou não estruturados), ainda é possível diminuir o tempo de tomada de decisão, os custos operacionais tendem a diminuir e a eficiência aumentar.
Além disso, quando é usada a IA, é comum usar a técnica de ML para que o sistema como um todo aprenda e, ao decorrer das suas execuções, melhore seu desempenho.
Atualmente, é possível usar juntamente com a IA e o ML diversas fontes e tipos de dados como: vídeos, áudio, texto, código etc. Além disso, o seu raciocínio e recursos estão aumentando e sendo melhorados a cada dia. Assim, é possível listar algumas áreas que podem e já têm se beneficiado do avanço da IA em geral.
Uma das áreas é a área da saúde, que pode se beneficiar dos recursos de IA através da melhoria de detecção de doenças, aumento da precisão nos diagnósticos e possibilidade de customização e personalização do atendimento baseado na genética do paciente.
Outro setor que pode e já se beneficia é a agricultura, através da detecção e prevenção de pragas e doenças, monitoramento das safras e do solo, além de gerenciar o uso dos recursos naturais e de insumos. 
Finalmente, entre os setores listados nesse relatório, temos as finanças, que podem ser influenciadas com a melhora da detecção de fraudes, previsão de tendência de mercado e análises financeiras, como de crédito e de risco financeiro.
3. Conclusão
A Inteligência Artificial e o Machine Learning são conceitos comumente usados como semelhantes, mas possuem significados distintos. Ambos buscam resolver problemas de forma otimizada em relação a programas determinísticos. A principal conclusão é que a IA é uma área da computação e o ML é uma técnica usada pela IA para resolver um problema.
