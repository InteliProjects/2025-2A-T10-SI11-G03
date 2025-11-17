# Sprint 1 - Documentação

## Sumário

1. [Exploratória dos Dados (AED) ](#c1)

2. [Unificação dos Dados) ](#c2)

## <a id="c1"></a> 1. Exploratória dos Dados (AED)

### 1. Análise Exploratória dos Dados (AED)

&emsp;A Análise Exploratória dos Dados (AED) é a fase inicial e fundamental de qualquer projeto de ciência de dados, dedicada a compreender a estrutura, identificar padrões, detectar anomalias e sumarizar as principais características de um conjunto de dados. No contexto das Anotações de Responsabilidade Técnica (ARTs) do CREA-SP, a AED é importante para desvendar o comportamento subjacente dos dados, que, por sua vez, subsidiará a construção de modelos preditivos eficazes na detecção de inconformidades e fraudes. Este documento detalha as etapas e os insights obtidos durante a AED, com foco na preparação dos dados e na visualização de suas propriedades.

### 1.1 Descrição dos Dados Disponíveis

&emsp;O conjunto de dados históricos das ARTs do CREA-SP é uma fonte abrangente de informações, englobando detalhes sobre profissionais, empresas, obras e contratos. Cada registro de ART é enriquecido com identificadores únicos (como número de registro e número da ART), dados cadastrais e geográficos (endereços, bairros, cidades, estados), descrições de atividades e serviços, informações contratuais (valor pago, datas de emissão e baixa) e o status atual da ART. A riqueza e a granularidade desses dados são essenciais para a identificação de padrões e anomalias, fornecendo a base para o desenvolvimento de modelos preditivos que visam aprimorar a fiscalização e combater possíveis fraudes.

### 1.2 Pré-processamento

&emsp;O pré-processamento de dados é uma etapa indispensável em projetos de ciência de dados, cujo propósito é transformar dados brutos em um formato limpo, consistente e estruturado, otimizado para análises e modelagem. Este processo abrange a identificação e o tratamento de valores ausentes, a correção de inconsistências, a padronização de formatos e, quando aplicável, a codificação de variáveis categóricas e a criação de novas variáveis por meio de engenharia de atributos. A eficácia do pré-processamento é diretamente proporcional à qualidade dos modelos preditivos subsequentes, garantindo que a base de dados esteja em condições ideais para a extração de padrões e a geração de insights acionáveis.

#### 1.2.1 Duplicatas

&emsp;A verificação de duplicatas é um dos primeiros e mais importantes passos no pré-processamento de dados. Registros duplicados podem introduzir vieses nas análises estatísticas e nos modelos de aprendizado de máquina, levando a resultados superestimados ou subestimados. No contexto do conjunto de dados das ARTs, uma análise foi realizada para identificar a presença de linhas inteiras duplicadas. O resultado dessa verificação indicou que não foram encontradas linhas duplicadas no dataset, o que é um indicativo positivo da integridade inicial dos dados e simplifica as etapas subsequentes de limpeza. A ausência de duplicatas garante que cada ART seja tratada como um registro único, fundamental para a precisão das fiscalizações e auditorias.

#### 1.2.2 Panorama de Valores Ausentes

&emsp;A presença de valores ausentes é uma questão comum em conjuntos de dados reais e sua gestão é importante para a qualidade das análises e a robustez dos modelos. Uma análise detalhada do panorama de valores ausentes foi realizada, revelando a contagem e a porcentagem de dados faltantes para cada variável. Essa etapa é fundamental para identificar quais colunas são mais afetadas e, consequentemente, definir as estratégias de tratamento mais apropriadas.

&emsp;A tabela de valores ausentes (conforme observado no notebook) destacou que algumas variáveis possuem uma proporção significativa de dados faltantes. Por exemplo, DT_BAIXA e MOTIVO_BAIXA apresentam mais de 73% de valores nulos, o que é esperado, pois essas informações só são preenchidas quando uma ART é baixada. Variáveis relacionadas a informações da empresa (BAIRRO_EMP, CEP_EMP, CIDADE_EMP, UF_EMP, NR_EMP) também mostram mais de 50% de ausência, indicando que muitas ARTs podem não estar vinculadas a empresas ou que esses dados não foram registrados. OBSERVACAO_ART, BAIRRO_OBRA, CEP_OBRA, CIDADE_OBRA, e UF_OBRA também possuem percentuais consideráveis de nulos, variando entre 18% e 22%. Por outro lado, variáveis como TITULO_PRINCIPAL e ATIVIDADES possuem uma quantidade mínima de valores ausentes (inferior a 0.01%), o que as torna mais confiáveis para análises diretas.

&emsp;O raciocínio por trás da análise desses valores ausentes é que a proporção de dados faltantes em cada coluna orienta a decisão sobre como tratá-los. Para colunas com alta porcentagem de nulos, como as relacionadas à baixa da ART ou informações da empresa, a remoção direta pode não ser a melhor abordagem, pois implicaria na perda de uma grande quantidade de dados. Nesses casos, é mais adequado considerar a imputação de valores (por exemplo, com um valor sentinela como 'Não Informado' para categóricas, ou a mediana para numéricas, se aplicável) ou a criação de variáveis indicadoras de ausência, que podem ser úteis para o modelo. Para colunas com poucos nulos, a remoção das linhas afetadas ou a imputação simples (média, mediana, moda) pode ser suficiente. A escolha da estratégia final será detalhada na seção de tratamento de outliers e valores ausentes, mas a compreensão deste panorama inicial é vital para um planejamento eficaz.

#### 1.2.3 Cardinalidade e “Colunas Problemáticas”

&emsp;A cardinalidade de uma variável, que representa o número de valores únicos que ela contém, é um indicador importante para entender a natureza e a utilidade de cada coluna em um conjunto de dados. Variáveis com alta cardinalidade podem ser identificadores únicos ou campos de texto livre, enquanto variáveis com baixa cardinalidade podem indicar categorias ou, em casos extremos, colunas quase constantes que oferecem pouca informação. A análise da cardinalidade é essencial para identificar “colunas problemáticas” – aquelas que, por sua estrutura ou conteúdo, podem exigir tratamento especial ou serem descartadas.

&emsp;No conjunto de dados das ARTs, a análise de cardinalidade revelou que NR_ART possui a maior quantidade de valores únicos (11.681.429), o que é consistente com sua função de identificador único para cada Anotação de Responsabilidade Técnica. Isso confirma que cada registro no dataset representa uma ART distinta, o que é fundamental para a integridade da base de dados. A coluna OBSERVACAO_ART também apresenta uma cardinalidade muito alta (8.181.191 valores únicos), o que é esperado para um campo de texto livre, onde os profissionais podem inserir descrições variadas sobre a ART. Embora a alta cardinalidade em OBSERVACAO_ART possa dificultar a análise direta, ela pode ser valiosa para técnicas de processamento de linguagem natural (PLN) ou para identificar padrões em descrições específicas.

&emsp;Outras colunas, como CONTRATANTE, ENDERECO_OBRA, CEP_OBRA, OBRA_SERV, BAIRRO_OBRA, CREASP, CEP_PROF, ENDERECO_PROF, NR_EMP, CEP_EMP, ATIVIDADES, ENDERECO_EMP, e BAIRRO_PROF, exibem cardinalidades variadas, que refletem a diversidade de informações cadastrais e descritivas presentes no dataset. É importante notar que a análise não identificou nenhuma coluna quase-constante (com dois ou menos valores distintos), o que significa que todas as variáveis presentes no dataset contribuem com alguma variabilidade e, portanto, são potencialmente úteis para a análise. O raciocínio por trás dessa avaliação é que colunas com cardinalidade extremamente baixa (quase constantes) geralmente não fornecem informações discriminatórias para modelos preditivos e podem ser removidas para simplificar o dataset. A ausência dessas colunas problemáticas simplifica o pré-processamento e otimiza o uso dos dados para a modelagem.

### 1.3 Classificação das Variáveis

&emsp;A classificação das variáveis é um pilar fundamental na Análise Exploratória de Dados, pois direciona a escolha das técnicas de pré-processamento, análise estatística e modelagem preditiva. Compreender a natureza de cada variável – se é quantitativa (numérica) ou qualitativa (categórica) – e suas subdivisões (discreta, contínua, nominal, ordinal, data/hora, identificadora) é importante para extrair insights precisos e evitar a aplicação inadequada de métodos analíticos. O raciocínio por trás dessa classificação reside na necessidade de tratar cada tipo de dado de forma específica, maximizando seu potencial informativo.

&emsp;No contexto do projeto, foi implementada uma abordagem sistemática para inferir o tipo de cada variável, baseada em regras heurísticas e características dos dados. Essa metodologia considera aspectos como o tipo de dado nativo (Dtype), a cardinalidade (número de valores únicos) e a presença de padrões específicos. Por exemplo, variáveis que são do tipo datetime são classificadas como Data/Hora, permitindo análises de sazonalidade e tendências temporais. Para variáveis numéricas, a distinção entre Numérica Discreta e Numérica Contínua é feita com base na presença de valores inteiros e na sua cardinalidade em relação ao total de registros. Se uma variável numérica possui alta cardinalidade e seus valores são quase todos únicos, ela é classificada como Identificadora, como é o caso de NR_ART.

&emsp;Para variáveis categóricas (do tipo object ou categorical), a classificação se aprofunda na análise da cardinalidade e da possibilidade de ordenação. Variáveis com poucas categorias e que podem ser logicamente ordenadas (como STATUS_ART ou TIPO_ART, que podem seguir uma sequência de processamento ou um nível de complexidade) são classificadas como Categórica Ordinal. O limiar utilizado para essa inferência foi de até 20 valores únicos, sugerindo que um número limitado de categorias pode indicar uma ordem intrínseca. Já as variáveis categóricas com muitas categorias ou sem uma ordem natural (como ATIVIDADES, BAIRRO_EMP, CIDADE_PROF, CONTRATANTE, etc.) são classificadas como Categórica Nominal. Para essas, a justificativa é que categorias sem ordem natural exigem codificação (e.g., one-hot encoding ou target encoding) para serem utilizadas em modelos.

&emsp;A tabela de classificação gerada no notebook (conforme exibido na página 8 do PDF) detalha essa categorização para cada coluna do dataset, fornecendo uma justificativa clara para cada inferência. Por exemplo, CREASP e NR_ART são classificadas como Numérica Discreta e Identificadora, respectivamente, devido à sua natureza de contagem inteira e alta cardinalidade. Variáveis como VL_PAGO são Numérica Contínua, pois representam valores em escala contínua, adequados para cálculos de média e desvio padrão. As variáveis de endereço (ENDERECO_PROF, ENDERECO_EMP, ENDERECO_OBRA) e de observação (OBSERVACAO_ART) são classificadas como Categórica Nominal ou Identificadora textual devido à sua alta cardinalidade e natureza descritiva, sem uma ordem inerente. Essa classificação rigorosa é o alicerce para as próximas etapas da análise, garantindo que as técnicas aplicadas sejam compatíveis com a natureza dos dados e que os insights derivados sejam válidos e significativos para o projeto.

### 1.4 Estatística Descritiva

&emsp;A estatística descritiva é uma etapa importante na Análise Exploratória de Dados, pois permite resumir e caracterizar as principais propriedades de um conjunto de dados. O objetivo é obter uma compreensão inicial da distribuição, variabilidade e tendências das variáveis, o que é fundamental para identificar padrões, detectar anomalias e preparar os dados para modelagens mais complexas. Para uma análise mais eficaz, as variáveis são categorizadas e tratadas de acordo com sua natureza: quantitativas (numéricas) e qualitativas (categóricas).

#### 1.4.1 Variáveis Quantitativas

&emsp;As variáveis quantitativas, que representam medidas ou contagens, são essenciais para entender a magnitude e a dispersão dos fenômenos observados. A análise dessas variáveis envolve a computação de métricas como média, desvio padrão, valores mínimo e máximo, e quartis, que fornecem uma visão abrangente da distribuição dos dados. No contexto das ARTs, as variáveis quantitativas identificadas para análise foram: CEP_EMP, CEP_OBRA, CEP_PROF, CREASP, NR_ART, NR_EMP, e VL_PAGO.

#### 1.4.1.1 Tabela de Estatísticas Descritivas das Variáveis Quantitativas

&emsp;A tabela de estatísticas descritivas para as variáveis quantitativas (conforme exibido no notebook) oferece um panorama conciso de suas propriedades. O raciocínio por trás da criação dessa tabela é consolidar informações fundamentais que, de outra forma, exigiriam consultas individuais para cada variável. As métricas apresentadas incluem:

•
count: Número de observações não nulas, indicando a completude dos dados para cada variável.

•
mean: Média aritmética dos valores, fornecendo uma medida de tendência central.

•
std: Desvio padrão, que quantifica a dispersão dos dados em torno da média.

•
min: Valor mínimo observado na variável.

•
25% (Q1): Primeiro quartil, abaixo do qual se encontram 25% dos dados.

•
50% (Mediana): Segundo quartil, ou mediana, que divide os dados em duas metades iguais.

•
75% (Q3): Terceiro quartil, abaixo do qual se encontram 75% dos dados.

•
max: Valor máximo observado na variável.

•
missing: Contagem de valores ausentes, reforçando a análise de completude.

&emsp;A análise dessa tabela permite inferir, por exemplo, que VL_PAGO possui uma média de aproximadamente 307.98, mas um desvio padrão muito alto (3600.96), indicando uma grande variabilidade e a provável presença de valores extremos (outliers). O valor máximo de VL_PAGO é significativamente maior que a média e o terceiro quartil, o que reforça essa hipótese. Já para os CEPs, os valores médios e a grande dispersão sugerem a necessidade de validação e padronização, uma vez que CEPs são valores discretos e devem seguir um formato específico. O CREASP e NR_ART, sendo identificadores, apresentam alta cardinalidade e valores que se estendem por uma vasta gama, o que é esperado para campos únicos.

#### 1.4.1.2 Gráficos para Análise das Variáveis Quantitativas

&emsp;Para complementar a análise numérica, foram gerados histogramas e boxplots para cada variável quantitativa. O raciocínio por trás do uso desses gráficos é que eles oferecem uma representação visual intuitiva da distribuição dos dados, facilitando a identificação de assimetrias, multimodalidades e, principalmente, a presença de outliers, que podem não ser imediatamente óbvios apenas com as estatísticas descritivas. Cada gráfico é acompanhado de uma interpretação detalhada, que orienta as próximas etapas de tratamento de dados.

#### 1.4.1.2.1 Variável Quantitativa - CEP_EMP

&emsp;O histograma para CEP_EMP (conforme visualizado no notebook) revela uma alta concentração de valores em uma faixa mais baixa, que corresponde aos CEPs válidos e esperados. No entanto, a cauda longa da distribuição, estendendo-se para valores muito altos, indica a presença de dados que não se alinham com o formato usual de CEPs. O boxplot corrobora essa observação, mostrando uma quantidade significativa de outliers à direita. O raciocínio aqui é que esses valores extremos podem ser decorrentes de erros de digitação, codificações incorretas ou, em alguns casos, a inserção de dados de outros campos no lugar do CEP. A implicação é a necessidade de um tratamento rigoroso, que pode incluir a filtragem por faixas válidas de CEP, a padronização para o formato de 8 dígitos e a exclusão de registros que claramente fogem do padrão, a fim de evitar distorções em análises geográficas ou de localização.

#### 1.4.1.2.2 Variável Quantitativa - CEP_OBRA

&emsp;Similar a CEP_EMP, a variável CEP_OBRA (conforme visualizado no notebook) exibe uma concentração majoritária de valores em faixas baixas, que representam CEPs válidos. Contudo, o histograma também mostra registros espalhados que atingem valores incomuns e muito altos para um CEP. O boxplot reforça essa observação com uma presença acentuada de outliers à direita. O raciocínio é que esses desvios podem ser atribuídos a erros de preenchimento ou digitação, comprometendo a precisão das informações de localização da obra. A recomendação é a padronização para o formato de 8 dígitos e a filtragem/exclusão de registros que estejam fora do intervalo plausível, garantindo a integridade dos dados geográficos para análises futuras.

#### 1.4.1.2.3 Variável Quantitativa - CEP_PROF

&emsp;Para CEP_PROF (conforme visualizado no notebook), a distribuição mostra uma maior concentração em faixas compatíveis com CEPs válidos, mas com a presença de registros isolados que excedem significativamente o esperado. O boxplot evidencia uma expressiva quantidade de outliers à direita. O raciocínio é que esses valores atípicos podem ser resultado de erros de digitação, CEPs incompletos ou códigos que não correspondem a CEPs reais. A interpretação é que a validação e padronização são essenciais para assegurar que apenas valores plausíveis de CEP sejam mantidos, evitando que ruídos nos dados prejudiquem a acurácia de análises ou modelos que dependam da localização do profissional.

#### 1.4.1.2.4 Variável Quantitativa - CREASP

&emsp;A análise da variável CREASP (conforme visualizado no notebook) revela uma distribuição com predominância de valores concentrados em duas faixas distintas: uma mais baixa e outra extremamente alta, próxima ao limite máximo do campo. Essa bimodalidade não é típica para identificadores sequenciais e sugere a presença de inconsistências. O boxplot confirma a existência de muitos outliers, especialmente valores muito altos que destoam do padrão principal. O raciocínio é que, como CREASP é um identificador do profissional, esses valores fora do intervalo típico podem indicar erros de digitação, formatação ou registros que não seguem o padrão numérico usual. A implicação é a necessidade de investigar esses valores para confirmar se são registros válidos ou inconsistências que precisam ser corrigidas, pois a integridade desse identificador é importante para a rastreabilidade e a unicidade dos profissionais.

#### 1.4.1.2.5 Variável Quantitativa - NR_ART

 &emsp;Para a variável NR_ART (conforme visualizado no notebook), a distribuição apresenta picos de concentração em alguns intervalos específicos, o que pode ser um reflexo da forma como os números de ART são gerados ou de períodos de maior volume de emissões. O boxplot, por sua vez, pode indicar a presença de outliers, embora a natureza de um identificador único como NR_ART torne a interpretação de outliers pode ser menos relevante, uma vez que seu propósito principal é a identificação única de cada registro. No entanto, a análise da distribuição pode revelar padrões de emissão ou possíveis anomalias no processo de registro que merecem investigação.

#### 1.4.1.2.6 Variável Quantitativa - NR_EMP

 &emsp;A variável NR_EMP (conforme visualizado no notebook) representa o número de registro da empresa. O histograma e o boxplot para esta variável podem indicar a distribuição dos registros de empresas no dataset. Se houver picos ou concentrações em determinados intervalos, isso pode sugerir a existência de empresas com múltiplos registros ou a predominância de certas faixas de numeração. A presença de outliers pode apontar para registros de empresas atípicos ou erros de digitação. O raciocínio é que, como NR_EMP é um identificador, a análise de sua distribuição é importante para verificar a consistência dos dados e identificar possíveis irregularidades, como empresas com números de registro fora do padrão esperado.

#### 1.4.1.2.7 Variável Quantitativa - VL_PAGO

&emsp;A variável VL_PAGO (conforme visualizado no notebook) representa o valor pago pela ART. O histograma para VL_PAGO provavelmente exibirá uma distribuição altamente assimétrica, com a maioria dos valores concentrados em faixas mais baixas e uma longa cauda à direita, indicando a presença de algumas ARTs com valores significativamente mais altos. O boxplot, por sua vez, deverá mostrar uma grande quantidade de outliers na parte superior, confirmando a existência de valores extremos. O raciocínio por trás dessa análise é que a distribuição do valor pago é naturalmente enviesada, com a maioria das ARTs tendo valores menores e poucas com valores muito elevados. Esses valores extremos, embora possam ser legítimos, merecem atenção especial, pois podem distorcer análises de média e desvio padrão. A identificação desses outliers é importante para decidir sobre estratégias de tratamento, como a transformação logarítmica para normalizar a distribuição ou a análise separada desses casos de alto valor, que podem ser indicativos de projetos de grande porte ou, em alguns casos, de possíveis irregularidades que merecem investigação mais aprofundada.

#### 1.4.2 Variáveis Qualitativas

 &emsp;As variáveis qualitativas, ou categóricas, descrevem atributos ou categorias e são fundamentais para entender a composição e a diversidade do conjunto de dados. A análise dessas variáveis foca na distribuição de frequência de suas categorias, permitindo identificar as classes mais comuns, a representatividade de cada uma e possíveis desequilíbrios. Para cada variável qualitativa, são geradas tabelas de frequência absoluta e relativa, complementadas por gráficos de barras, que visualizam as categorias mais frequentes. O raciocínio por trás dessa abordagem é que a compreensão da distribuição categórica é vital para identificar padrões de comportamento, como os tipos de atividades mais realizadas ou os status mais comuns das ARTs, e para planejar estratégias de codificação para modelos preditivos.

 &emsp;As variáveis qualitativas identificadas para análise foram: ATIVIDADES, BAIRRO_EMP, BAIRRO_OBRA, BAIRRO_PROF, CIDADE_EMP, CIDADE_OBRA, CIDADE_PROF, CONTRATANTE, DT_BAIXA, DT_PGTO, DT_REGISTRO_ART, DT_STATUS_ART, ENDERECO_EMP, ENDERECO_OBRA, ENDERECO_PROF, MOTIVO_BAIXA, OBRA_SERV, OBSERVACAO_ART, TITULO_PRINCIPAL, UF_EMP, UF_OBRA, UF_PROF, STATUS_ART, TIPO_ART, UNIDADE_GRE_EMP, UNIDADE_GRE_OBRA, e UNIDADE_GRE_PROF.

#### 1.4.2.1 Variável Qualitativa - ATIVIDADES

 &emsp;A análise da variável ATIVIDADES (conforme visualizado no notebook) revela uma distribuição concentrada em algumas categorias principais. As atividades de Especificação (14,31%), Projeto (10,09%) e Laudo (9,04%) são as mais frequentes, representando, juntas, mais de 33% do total de registros. Embora essas três categorias dominem, a presença de diversas outras atividades com menor participação indica uma rica diversidade de serviços registrados nas ARTs. O raciocínio por trás dessa observação é que a predominância de poucas categorias pode influenciar a performance de modelos preditivos, potencialmente enviesando-os para as classes mais frequentes. Isso sugere a necessidade de considerar técnicas de balanceamento de classes ou de agrupamento de categorias menos representativas, caso o objetivo seja prever o tipo de atividade. A compreensão dessa distribuição é importante para focar esforços de fiscalização nas atividades de maior volume e para entender o perfil de atuação dos profissionais.

#### 1.4.2.2 Variável Qualitativa - BAIRRO_EMP

 &emsp;Para a variável BAIRRO_EMP (conforme visualizado no notebook), a análise destaca um desafio significativo: mais da metade dos registros (53,99%) não possui informação preenchida (None), evidenciando uma alta taxa de dados ausentes. Entre os registros preenchidos, as categorias CENTRO (7,17%), CAMBUCI (1,68%) e VILA ENDO (0,84%) são as mais frequentes. O raciocínio é que a grande quantidade de valores ausentes limita a capacidade de realizar análises geográficas detalhadas por bairro de empresa. Além disso, a concentração em poucos bairros entre os registros válidos pode indicar um viés geográfico na base de dados, talvez refletindo a localização de grandes empresas ou escritórios de engenharia. Para a modelagem, a alta taxa de nulos exigirá um tratamento cuidadoso, como a criação de uma categoria específica para valores ausentes ou a imputação baseada em outras variáveis, para evitar a perda de informações valiosas.

#### 1.4.2.3 Variável Qualitativa - BAIRRO_OBRA

<div align="center">
<sub>Endereços dos Bairros das Obras</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755484072/bairro_obra_ajh1lh.png"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

 &emsp;A variável BAIRRO_OBRA (conforme visualizado no notebook) apresenta um cenário similar ao BAIRRO_EMP em relação à presença de valores ausentes, embora em menor proporção. A análise de frequência para BAIRRO_OBRA revela que, mesmo com uma parcela considerável de nulos, as categorias preenchidas mostram a concentração de obras em determinados bairros. O raciocínio é que a identificação dos bairros com maior volume de obras pode direcionar a fiscalização para áreas de maior atividade construtiva. A diversidade de bairros, mesmo com a presença de nulos, indica a abrangência geográfica das ARTs. O tratamento dos valores ausentes será fundamental para análises espaciais mais precisas e para a identificação de padrões geográficos de risco ou conformidade.

#### 1.4.2.4 Variável Qualitativa - BAIRRO_PROF

 &emsp;A análise da variável BAIRRO_PROF (conforme visualizado no notebook) revela uma forte concentração de profissionais no bairro CENTRO, que sozinho responde por 11,77% dos registros. As demais categorias, como CAMBUCI (0,74%) e JARDIM PAULISTA (0,64%), apresentam frequências significativamente menores e mais próximas entre si. O raciocínio por trás dessa distribuição é que ela pode refletir a centralização geográfica de escritórios e atividades profissionais em áreas urbanas consolidadas. Essa predominância do bairro CENTRO pode influenciar análises geográficas e de densidade profissional, sugerindo que a fiscalização e o planejamento de recursos do CREA-SP podem se beneficiar de um foco maior nessas áreas de alta concentração. A compreensão dessa distribuição é vital para entender o perfil de localização dos profissionais registrados e otimizar estratégias de atuação.

#### 1.4.2.5 Variável Qualitativa - CIDADE_EMP

<div align="center">
<sub>Cidades_EMP</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755484072/Imagem_do_WhatsApp_de_2025-08-17_%C3%A0_s_23.21.12_4f03c845_couhuh.jpg"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

 &emsp;Para a variável CIDADE_EMP (conforme visualizado no notebook), a análise destaca, novamente, uma proporção considerável de valores ausentes (None), representando 53,89% dos registros. Entre as cidades preenchidas, São Paulo se destaca com 14,41% dos registros, seguida por Pilar do Sul (1,53%) e Campinas (1,36%). O raciocínio é que a alta taxa de nulos limita a capacidade de inferir a localização das empresas, mas a predominância de São Paulo entre os registros válidos pode refletir a concentração de atividades econômicas e empresas na capital paulista. Essa concentração pode indicar um viés na base de dados ou a realidade do mercado, sendo importante considerar essa característica ao planejar análises geográficas ou segmentações por cidade de empresa. O tratamento dos valores ausentes será importante para qualquer análise que dependa dessa variável.

#### 1.4.2.6 Variável Qualitativa - CIDADE_OBRA

 &emsp;A variável CIDADE_OBRA (conforme visualizado no notebook) mostra que São Paulo concentra 21,15% dos registros, seguida por 18,23% de valores ausentes (None). Outras cidades como Campinas (2,35%), Guarulhos (1,68%) e Ribeirão Preto (1,37%) aparecem com participações menores. O raciocínio por trás dessa distribuição é que ela evidencia uma forte centralização das obras na capital paulista, o que pode ser um reflexo da realidade do mercado de construção civil ou de um viés de cadastro. A elevada proporção de valores nulos também compromete análises espaciais detalhadas, exigindo estratégias de tratamento para garantir a precisão das informações geográficas das obras. A compreensão dessa concentração é fundamental para direcionar os esforços de fiscalização e entender a dinâmica do setor em diferentes regiões.

#### 1.4.2.7 Variável Qualitativa - CIDADE_PROF

 &emsp;Para a variável CIDADE_PROF (conforme visualizado no notebook), a análise revela que São Paulo concentra 22,78% dos registros de profissionais, seguida por Campinas (3,06%) e São José do Rio Preto (2,26%). As demais cidades apresentam participações abaixo de 2,1%, evidenciando uma forte concentração de profissionais na capital paulista. O raciocínio é que essa predominância de São Paulo pode refletir a real concentração de profissionais no estado ou um viés na distribuição dos cadastros. Essa informação é valiosa para o CREA-SP no planejamento de suas ações, permitindo focar recursos em regiões com maior densidade de profissionais registrados e, consequentemente, maior volume de ARTs.

#### 1.4.2.8 Variável Qualitativa - CONTRATANTE

<div align="center">
<sub>CONTRATANTES</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755484071/2_h4qdbp.jpg"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

 &emsp;A análise da variável CONTRATANTE (conforme visualizado no notebook) mostra que as categorias mais frequentes correspondem a identificadores de pessoas jurídicas (e.g., UsuarioPJ_57016025558), todas com participação individual inferior a 1% do total. Não há uma categoria dominante, mas sim um grande número de contratantes diferentes, sugerindo alta dispersão nos registros. O raciocínio por trás dessa observação é que a natureza identificadora dessa variável indica que ela provavelmente não será usada como preditora direta em modelagens, devido à sua alta cardinalidade e à falta de um padrão claro. No entanto, pode ser útil para análises específicas de comportamento por contratante, como a identificação de contratantes que geram um grande volume de ARTs ou que estão associados a determinados tipos de irregularidades. A granularidade dessa variável pode ser explorada para análises de rede ou para identificar grupos de contratantes com características semelhantes.

#### 1.4.2.9 Variável Qualitativa - DT_BAIXA

<div align="center">
<sub>DT_BAIXA</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755484071/3_mpsmlb.jpg"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

 &emsp;A variável DT_BAIXA (conforme visualizado no notebook) apresenta uma alta proporção de valores ausentes (None), com 73,47% dos registros sem data de baixa, indicando que a maioria das ARTs ainda está ativa ou não teve esse campo preenchido. Entre as datas preenchidas, as mais frequentes incluem 07/05/2020 (0,15%), 28/03/2025 (0,12%) e 05/08/2019 (0,09%), com valores relativamente próximos entre si. O raciocínio é que a predominância de valores nulos reduz a utilidade dessa variável para análises temporais amplas, mas ela pode ser relevante para estudos específicos de encerramento de ARTs. A análise das datas de baixa pode revelar padrões de conclusão de obras ou serviços, bem como identificar períodos de maior volume de encerramentos. Para a modelagem, a alta taxa de nulos sugere que essa variável pode ser mais útil como um indicador binário (ART baixada ou não) ou para análises de sobrevivência.

#### 1.4.2.10 Variável Qualitativa - DT_PGTO

 &emsp;Para a variável DT_PGTO (conforme visualizado no notebook), a análise indica que as datas mais frequentes possuem uma proporção relativamente baixa, variando entre 0,07% e 0,09% dos registros, o que demonstra uma considerável dispersão nos valores. As principais datas, como 19/12/2022 (0,09%), 02/03/2022 (0,08%) e 15/12/2022 (0,08%), não mostram uma concentração significativa em um único período. O raciocínio por trás dessa dispersão é que ela reflete a natureza contínua do registro de pagamentos, que ocorre ao longo do tempo sem grandes picos. Essa variável pode ser útil para análises de fluxo de caixa ou para identificar padrões de pagamento, mas sua alta dispersão sugere que não há um período específico de maior volume de pagamentos. Para a modelagem, a conversão para um formato de data/hora e a extração de características temporais (mês, ano, dia da semana) podem ser mais informativas do que a data bruta.

#### 1.4.2.11 Variável Qualitativa - DT_REGISTRO_ART

 &emsp;A variável DT_REGISTRO_ART (conforme visualizado no notebook) apresenta uma distribuição onde as datas mais recorrentes possuem baixa representatividade individual, variando entre 0,07% e 0,09% dos registros, sem um pico dominante. As principais datas, como 19/12/2022 (0,09%), 02/03/2022 (0,08%) e 15/12/2022 (0,08%), aparecem no topo, mas com pequenas diferenças em relação às demais. O raciocínio é que essa dispersão indica que as ARTs são registradas de forma relativamente contínua ao longo do tempo, sem concentração acentuada em períodos específicos. Essa variável é fundamental para análises temporais, permitindo a construção de séries temporais para monitorar o volume de registros, identificar tendências e sazonalidades. A conversão para um formato de data/hora é essencial para extrair informações como o dia da semana, mês, ano, e o tempo de vida da ART, que podem ser preditores importantes para a detecção de anomalias.

#### 1.4.2.12 Variável Qualitativa - DT_STATUS_ART

 &emsp;A variável DT_STATUS_ART (conforme visualizado no notebook) exibe uma grande dispersão de datas, com as dez mais frequentes correspondendo a períodos específicos, como 28/03/2025 (0,17%), 07/05/2020 (0,15%) e 02/06/2025 (0,13%). As frequências são relativamente baixas, todas abaixo de 0,20%, indicando uma ampla diversidade de registros. O raciocínio é que as datas de alteração do status da ART estão bastante distribuídas ao longo do tempo, sem concentração significativa em poucos momentos. Essa variável é importante para rastrear o ciclo de vida da ART e identificar transições de status. A análise de sua distribuição pode revelar padrões de conformidade ou não conformidade ao longo do tempo, sendo um indicador valioso para a fiscalização. Assim como as outras variáveis de data, a conversão para um formato de data/hora e a extração de características temporais são recomendadas.

#### 1.4.2.13 Variável Qualitativa - ENDERECO_EMP

 &emsp;Na variável ENDERECO_EMP (conforme visualizado no notebook), observa-se que mais da metade dos registros (53,89%) não possuem informação preenchida. Entre os endereços registrados, AVENIDA DO ESTADO se destaca com 1,58% do total, seguida por ALAMEDA CHUJIRO MATSUDA (0,84%) e RUA PRESBÍTERO JOVINO GOMES RIBEIRO (0,73%). As demais localidades apresentam participações inferiores a 1%, indicando uma grande dispersão entre os endereços preenchidos. O raciocínio é que o alto volume de dados ausentes limita a utilidade dessa variável para análises diretas, mas a diversidade de endereços, mesmo com baixa representatividade individual, sugere a necessidade de padronização e melhor qualidade no preenchimento dos dados. Para a modelagem, a criação de uma categoria para valores ausentes e a agregação de endereços por bairros ou cidades podem ser estratégias eficazes para extrair valor dessa variável.

#### 1.4.2.14 Variável Qualitativa - ENDERECO_OBRA

 &emsp;A variável ENDERECO_OBRA (conforme visualizado no notebook) apresenta que quase um quinto dos registros (18,21%) estão ausentes (None). Entre os endereços preenchidos, ÁREA RURAL é o mais frequente, com 0,49% dos casos, seguido por vias de grande relevância como AVENIDA DAS NAÇÕES UNIDAS, AVENIDA PAULISTA e AVENIDA BRASIL, todas com menos de 0,30% de participação individual. O raciocínio é que essa distribuição altamente concentrada na categoria nula e a pulverização dos endereços preenchidos indicam que a variável pode ter uso limitado para análises diretas, a menos que seja enriquecida ou tratada para lidar com a ausência de informação. A identificação de ÁREA RURAL como o endereço mais frequente entre os preenchidos pode indicar um volume significativo de obras em zonas rurais, o que é uma informação relevante para a fiscalização.

#### 1.4.2.15 Variável Qualitativa - ENDERECO_PROF

<div align="center">
<sub>Endereço do Profissional</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755484071/4_yyaulf.jpg"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

 &emsp;Na variável ENDERECO_PROF (conforme visualizado no notebook), observa-se que os registros estão altamente concentrados em poucos endereços, sendo a AVENIDA LACERDA FRANCO o mais frequente, representando 0,64% do total. Outros endereços como AVENIDA DAS INDÚSTRIAS, AVENIDA SANTOS DUMONT e RUA PRUDENTE DE MORAES aparecem com frequências semelhantes, cada um abaixo de 0,30%. O raciocínio é que a distribuição é bastante pulverizada, indicando que não há um endereço predominante absoluto, mas sim uma grande diversidade de localizações, ainda que com baixa representatividade individual. Essa informação pode ser útil para análises de densidade de profissionais em determinadas áreas, mas a alta cardinalidade e a pulverização sugerem que a agregação por bairros ou cidades pode ser mais eficaz para a modelagem.

#### 1.4.2.16 Variável Qualitativa - MOTIVO_BAIXA

 &emsp;A análise da variável MOTIVO_BAIXA (conforme visualizado no notebook) revela que a maioria absoluta dos registros (73,31%) não possui informação preenchida (None). Entre os casos informados, o motivo mais recorrente é OBRA/SERVICO CONCLUIDO, representando 25,56% do total, indicando que a finalização dos trabalhos é a principal razão de baixa registrada. Os demais motivos têm participação pouco expressiva, como FALECIMENTO DO PROFISSIONAL (0,37%), RESCISÃO CONTRATUAL (0,29%) e BAIXA DE CARGO TÉCNICO E/OU FUNÇÃO TÉCNICA (0,18%). O raciocínio é que a alta taxa de nulos limita a análise direta dessa variável, mas a predominância de OBRA/SERVICO CONCLUIDO é um insight importante sobre o ciclo de vida das ARTs. Para a modelagem, essa variável pode ser convertida em um indicador binário (motivo de baixa conhecido/desconhecido) ou as categorias podem ser agrupadas para simplificar a análise. A identificação de motivos de baixa menos comuns pode ser relevante para a detecção de anomalias ou para investigações específicas.

### 1.5 Outliers

 &emsp;Outliers, ou valores atípicos, são observações que se desviam significativamente do padrão geral de um conjunto de dados. Eles podem ser o resultado de erros de medição, entrada de dados, ou podem representar eventos raros, mas legítimos, que carregam informações fundamentais. A identificação e o tratamento adequado de outliers são de suma importância, pois sua presença pode distorcer estatísticas descritivas, comprometer a validade de modelos preditivos e levar a conclusões equivocadas. Uma análise criteriosa é necessária para determinar se um outlier deve ser removido, transformado ou mantido, sempre considerando o contexto e os objetivos da análise.

### 1.5.1 Identificação de Outliers

 &emsp;A identificação de outliers foi realizada tanto por meio de análises visuais (histogramas e boxplots, conforme detalhado na seção 1.5.1.2) quanto pela detecção de valores que se comportam como placeholders ou que estão fora de um domínio esperado. O raciocínio por trás dessa abordagem multifacetada é que diferentes tipos de anomalias podem ser mais facilmente detectados por métodos distintos. Por exemplo, os boxplots foram essenciais para visualizar a dispersão e a presença de pontos extremos em variáveis como CEP_EMP, CEP_OBRA, CEP_PROF, CREASP, NR_EMP e VL_PAGO, onde a cauda longa da distribuição e os pontos isolados indicaram a existência de valores atípicos.

 &emsp;Além da análise visual, uma verificação específica foi realizada para identificar valores que, embora numericamente válidos, funcionam como placeholders ou códigos de preenchimento. Essa análise revelou que:

•
VL_PAGO: Aproximadamente 13,93% dos registros nesta variável apresentavam valores de 0.0 ou 1.0. O raciocínio é que esses valores são altamente suspeitos para representar um valor pago real em uma ART, sugerindo que podem ser lançamentos incompletos, testes ou registros automáticos onde o custo da obra não foi informado. A alta porcentagem de ocorrência desses placeholders indica um impacto significativo na distribuição e nas estatísticas de VL_PAGO, podendo distorcer médias e análises de valor.

•
CEP_OBRA: Um número mínimo de ocorrências (aproximadamente 0.000031%) com o valor 0.0 foi detectado. Embora o impacto seja pequeno devido à baixa frequência, a presença de 0.0 em um campo de CEP é um claro indicativo de um valor não preenchido ou incorretamente registrado. O raciocínio é que, mesmo em pequena escala, esses valores podem introduzir ruído e inconsistências em análises geográficas, reforçando a necessidade de padronização e validação dos CEPs.

 &emsp;A identificação desses placeholders é de extrema importância porque eles, embora não sejam outliers no sentido estatístico tradicional, representam dados inválidos ou incompletos que precisam ser tratados para garantir a qualidade e a confiabilidade do dataset. A detecção desses valores, combinada com a análise visual dos boxplots, forneceu uma compreensão abrangente das anomalias presentes no conjunto de dados, pavimentando o caminho para a definição de uma estratégia de tratamento eficaz.

#### 1.5.2 Estratégia de Tratamento de Outliers e Valores Ausentes

 &emsp;A definição de uma estratégia para o tratamento de outliers e valores ausentes é um momento crítico no pipeline de dados, exigindo um equilíbrio entre a correção de inconsistências e a preservação da integridade e do volume de informações. No presente projeto, optou-se por uma estratégia branda e conservadora, fundamentada em quatro pilares principais, com o objetivo de corrigir erros evidentes, padronizar formatos e tratar valores ausentes de forma explícita, sem comprometer a completude do dataset para análises futuras. O raciocínio por trás dessa escolha é que, dado o tamanho e a relevância histórica do conjunto de dados das ARTs, uma abordagem agressiva (como a remoção indiscriminada de linhas ou colunas) poderia resultar em uma perda significativa de informações valiosas, inviabilizando análises mais aprofundadas.

 1. Preservação da Base de Dados: A prioridade foi manter o máximo de registros íntegros. Uma remoção direta de outliers ou a exclusão de registros com valores ausentes, especialmente em variáveis-chave como CEP_EMP, CEP_OBRA e NR_EMP, resultaria em uma perda substancial de dados. A estratégia branda visa mitigar essa perda, garantindo que a riqueza informacional do dataset seja preservada para futuras análises e modelagens.

 2. Natureza dos Valores Atípicos: A análise aprofundada revelou que muitos dos

“outliers” identificados eram, na verdade, códigos ou placeholders (como 0 e 1 em VL_PAGO, ou CEPs inválidos). Além disso, muitos valores extremos eram plausíveis, especialmente em VL_PAGO, onde custos de obras podem variar significativamente. A exclusão desses valores poderia descartar casos reais de alto valor, que são de grande interesse para a fiscalização. Portanto, a estratégia focou em marcar esses valores com flags, em vez de removê-los, permitindo que análises futuras decidam como tratá-los.

 3. Tratamento dos Valores Ausentes: A estratégia para valores ausentes foi diferenciada por tipo de variável. Para variáveis numéricas específicas, como CREASP e NR_ART, os nulos foram tratados como 0, e os valores foram convertidos para inteiros positivos. Para NR_EMP, os nulos, negativos ou zeros foram substituídos pelo mínimo aceitável (1). Para os CEPs (CEP_PROF, CEP_EMP, CEP_OBRA), os nulos foram convertidos em 0, e foram criadas flags e versões formatadas para indicar a alteração. VL_PAGO não foi imputado; apenas os placeholders (0 e 1) foram marcados com uma flag. Para todas as demais colunas, os valores ausentes foram substituídos por rótulos explícitos no formato "Sem <coluna>" (por exemplo, "Sem MUNICIPIO", "Sem BAIRRO"). Essa abordagem preserva os registros e torna a ausência de informação transparente, evitando a ambiguidade entre um dado realmente nulo e um dado imputado.

 4. Flexibilidade para Análises Futuras: Ao corrigir formatações, normalizar campos e substituir placeholders, a estratégia garante uma consistência mínima sem perder a granularidade dos dados. O uso de flags e rótulos explícitos permite que análises posteriores decidam, caso a caso, sobre tratamentos mais específicos. Isso reduz o risco de introduzir um viés prematuro na análise, causado por filtros excessivamente rígidos nesta fase inicial. A estratégia branda e conservadora adotada, portanto, corrige erros evidentes, padroniza formatos, trata valores ausentes de forma explícita e preserva a completude do dataset, atingindo um equilíbrio entre qualidade, integridade e transparência no tratamento da base de dados.

### 1.6 Visualizações Diferenciadas

 &emsp;As visualizações desempenham um papel insubstituível na Análise Exploratória de Dados, transformando números brutos em insights compreensíveis e acionáveis. Elas permitem a detecção de padrões, tendências, relações e anomalias que seriam difíceis de identificar apenas com estatísticas descritivas. Nesta seção, exploramos visualizações mais avançadas para aprofundar a compreensão do conjunto de dados das ARTs, com foco em correlações, relações bivariadas e a distribuição de valores ausentes, além de gráficos interativos que facilitam a exploração.

#### 1.6.1 Heatmap de Correlação (Variáveis Numéricas)

 &emsp;Um heatmap de correlação é uma ferramenta visual poderosa que ilustra a força e a direção da relação linear entre pares de variáveis numéricas. O raciocínio por trás de seu uso é triplo: (1) identificar redundâncias e multicolinearidade, que podem simplificar modelos preditivos; (2) revelar relações úteis que podem inspirar a criação de novas features ou a formulação de hipóteses; e (3) auditar a qualidade dos dados, especialmente quando correlações fortes aparecem entre variáveis e suas flags de pré-processamento, sinalizando artefatos do tratamento. No contexto do projeto, o heatmap (conforme visualizado no notebook) funcionou mais como uma checagem de qualidade, dado o predomínio de identificadores e variáveis com placeholders.

 A análise do heatmap revelou alguns pontos importantes:

•
IDs não informativos: Variáveis como NR_ART e CREASP apresentaram correlações próximas de zero com quase todas as outras variáveis. O raciocínio é que, por serem identificadores únicos, não se espera que tenham uma relação linear forte com outras características do dataset. Essa observação confirma que são, de fato, identificadores e não variáveis com poder preditivo direto em termos de correlação.

•
CEPs numéricos não são medidas contínuas: As correlações entre as variáveis de CEP (CEP_EMP, CEP_OBRA, CEP_PROF) e outras variáveis não possuem significado analítico direto. O que se observa são correlações fortes com suas próprias flags de placeholder (ex: CEP_EMP com CEP_EMP_flag_placeholder). O raciocínio é que CEPs, embora numéricos, são códigos postais e não representam uma escala contínua. A correlação observada é um artefato do pré-processamento, indicando que os valores de CEPs que foram marcados como placeholders estão, de fato, correlacionados com a presença desses placeholders.

•
Flags fazem o esperado: As flags criadas durante o pré-processamento, como NR_EMP_flag_floor e VL_PAGO_flag_placeholder, mostraram correlações fortes (em módulo) com suas respectivas variáveis originais (NR_EMP e VL_PAGO). O raciocínio é que isso valida a lógica do tratamento, confirmando que as flags estão corretamente indicando a presença de valores que foram ajustados ou marcados. Por exemplo, uma alta correlação entre VL_PAGO e VL_PAGO_flag_placeholder significa que os valores de VL_PAGO que são 0 ou 1 (os placeholders) estão fortemente associados à ativação dessa flag.

•
Variáveis sem variância: Algumas linhas no heatmap, como as de *_flag_len_invalid e algumas *_abs_fix, apareceram em branco ou com valores NaN. O raciocínio é que essas flags são quase sempre 0 após a normalização, indicando que não há variância suficiente para calcular uma correlação significativa. Isso é um bom sinal de que o pré-processamento está funcionando conforme o esperado, pois essas condições de erro são raras.

•
Pouco insight de negócio direto: O heatmap não revelou relações lineares relevantes entre variáveis de negócio como custos e prazos. O raciocínio é que o conjunto de dados, nesta fase, é dominado por identificadores, CEPs e flags de pré-processamento, que naturalmente não possuem correlações lineares fortes entre si. Isso sugere que relações mais complexas ou não lineares podem existir e exigirão outras técnicas de análise.

#### 1.6.2 Scatter Matrix (Relações Bivariadas)

 &emsp;Um Scatter Matrix (ou matriz de dispersão) é uma visualização que apresenta, em uma única grade, a relação bivariada entre cada par de variáveis numéricas, além da distribuição univariada de cada variável na diagonal. O raciocínio por trás de seu uso é a capacidade de identificar padrões não lineares, a formação de clusters (agrupamentos de dados) e a presença de outliers que não seriam evidentes apenas com a análise de correlação. Além disso, auxilia na identificação de redundâncias (como variáveis temporais que medem o mesmo evento), na confirmação de efeitos de transformações (como a aplicação de log em VL_PAGO) e na visualização de discretizações por ano/mês. Isso orienta a seleção e remoção de features, a criação de novas variáveis e a verificação da qualidade dos dados antes da modelagem.

 &emsp;Para a construção do Scatter Matrix (conforme visualizado no notebook), foram criadas variáveis derivadas para enriquecer a análise, como VL_PAGO_log (transformação logarítmica de VL_PAGO para reduzir a assimetria), dias_ate_pgto, dias_ate_baixa, dias_ate_status (diferenças de dias entre datas importantes) e ano_registro, mes_registro (extraídos de DT_REGISTRO_ART). O raciocínio é que essas variáveis derivadas podem capturar melhor a dinâmica temporal e a magnitude dos valores, tornando as relações mais visíveis.

 A análise do Scatter Matrix revelou:

•
Relação entre prazos: A visualização entre dias_ate_status e dias_ate_baixa formou uma diagonal quase 1:1. O raciocínio é que, para muitos registros, a data de status coincide ou está muito próxima da data de baixa da ART. Pontos fora dessa diagonal sugerem um descompasso, indicando que o status da ART foi atualizado antes ou depois da baixa, ou que há registros sem data de baixa. Essa observação é fundamental para entender o fluxo de vida da ART e identificar possíveis inconsistências no registro de datas.

•
Sazonalidade/Tempo: A inclusão de mes_registro e ano_registro no Scatter Matrix permite visualizar padrões sazonais ou tendências ao longo do tempo. O raciocínio é que a distribuição dos registros por mês ou ano pode revelar períodos de maior ou menor atividade, o que é valioso para o planejamento de fiscalizações e para a identificação de padrões de fraude que possam estar ligados a épocas específicas.

•
Efeito da transformação logarítmica em VL_PAGO: A comparação da distribuição de VL_PAGO com VL_PAGO_log na diagonal do Scatter Matrix demonstra o efeito da transformação. O raciocínio é que a transformação logarítmica (especificamente log1p, que lida com valores zero) reduz a assimetria da distribuição, tornando-a mais próxima de uma distribuição normal. Isso é benéfico para muitos modelos de aprendizado de máquina que assumem normalidade ou que são sensíveis a distribuições enviesadas, melhorando seu desempenho e a interpretabilidade dos resultados.

 &emsp;Em suma, o Scatter Matrix, ao combinar distribuições univariadas e bivariadas, oferece uma visão holística das relações entre as variáveis, permitindo a identificação de padrões complexos e a validação das transformações de dados, o que é essencial para a construção de modelos preditivos mais precisos.

#### 1.6.3 Mapa de Calor de Valores Ausentes

 &emsp;O mapa de calor de valores ausentes é uma visualização que permite identificar padrões de ausência de dados em um conjunto. O raciocínio por trás dessa ferramenta é que a ausência de dados nem sempre é aleatória; muitas vezes, ela pode ser sistemática e fornecer informações valiosas sobre o processo de coleta ou a natureza dos dados. Ao visualizar a distribuição de nulos por coluna e, em alguns casos, por linha, é possível identificar se a ausência de dados está correlacionada com outras variáveis ou se segue algum padrão temporal ou estrutural.

 &emsp;No contexto do dataset das ARTs, o mapa de calor de valores ausentes (conforme visualizado no notebook) provavelmente reforçaria as observações feitas na seção 1.3.2 sobre o panorama de valores ausentes. Ele visualizaria claramente as colunas com alta porcentagem de nulos, como DT_BAIXA, MOTIVO_BAIXA e as informações da empresa (BAIRRO_EMP, CEP_EMP, CIDADE_EMP, UF_EMP, NR_EMP). O raciocínio é que a representação visual dessas lacunas ajuda a confirmar a extensão do problema e a priorizar as estratégias de tratamento. Por exemplo, se o mapa de calor mostrasse que a ausência de MOTIVO_BAIXA está fortemente correlacionada com a ausência de DT_BAIXA, isso reforçaria a ideia de que essas variáveis estão ligadas e que a ausência de uma implica na ausência da outra, o que é esperado para ARTs ativas. Essa visualização é fundamental para guiar as decisões sobre imputação ou remoção de dados, garantindo que o tratamento seja adequado à natureza da ausência.

#### 1.6.4 Gráficos Interativos com Plotly (Barras e Dispersão)

 &emsp;A utilização de gráficos interativos, como os gerados com a biblioteca Plotly, representa um avanço significativo na análise exploratória de dados. O raciocínio por trás da interatividade é que ela permite uma exploração mais dinâmica e aprofundada dos dados, possibilitando ao analista (ou ao usuário final) realizar zoom, pan, selecionar pontos específicos e visualizar informações detalhadas ao passar o mouse sobre os elementos gráficos. Isso é particularmente útil para conjuntos de dados grandes e complexos, como o das ARTs, onde a visualização estática pode ocultar nuances importantes.

 Gráficos de barras interativos (para variáveis categóricas) e gráficos de dispersão interativos (para variáveis numéricas) podem ser utilizados para:

•
Exploração de Categorias: Para variáveis como ATIVIDADES, TITULO_PRINCIPAL ou STATUS_ART, um gráfico de barras interativo permite visualizar as frequências de cada categoria e, ao clicar ou passar o mouse, obter a contagem exata e o percentual. O raciocínio é que isso facilita a identificação rápida das categorias mais e menos representativas, bem como a detecção de possíveis erros de digitação ou categorias raras que podem precisar de agrupamento.

•
Relações Bivariadas e Multivariadas: Gráficos de dispersão interativos, especialmente quando coloridos por uma terceira variável categórica, permitem explorar relações entre duas variáveis numéricas e como essa relação varia entre diferentes grupos. Por exemplo, um gráfico de dispersão de VL_PAGO versus dias_ate_status, colorido por STATUS_ART, pode revelar se ARTs com status específicos tendem a ter valores pagos mais altos ou menores prazos. O raciocínio é que a interatividade permite isolar subconjuntos de dados e identificar padrões que seriam invisíveis em gráficos estáticos, como clusters de ARTs com características semelhantes ou outliers que se destacam em um contexto específico. A capacidade de adicionar tooltips com informações detalhadas de cada ponto enriquece ainda mais a análise, fornecendo contexto imediato para cada observação.

 &emsp;A aplicação de gráficos interativos no projeto das ARTs é fundamental para uma análise exploratória mais rica e para a comunicação eficaz dos insights, permitindo que os stakeholders explorem os dados de forma intuitiva e compreendam as complexidades do fenômeno das ARTs de maneira mais aprofundada.

### 1.7 Conclusões

 &emsp;A Análise Exploratória dos Dados (AED) do conjunto de ARTs do CREA-SP revelou uma riqueza de informações e desafios inerentes a dados do mundo real, mas também pavimentou o caminho para a construção de modelos preditivos mais eficazes. O raciocínio central que guiou esta fase foi o de compreender profundamente a estrutura dos dados, identificar suas particularidades e preparar o terreno para as etapas subsequentes de modelagem, sempre com o objetivo de aprimorar a detecção de inconformidades e fraudes.

&emsp;As etapas de pré-processamento foram importantes. A verificação de duplicatas confirmou a unicidade dos registros, um ponto fundamental para a integridade da base. O panorama de valores ausentes destacou a necessidade de estratégias de tratamento diferenciadas, especialmente para variáveis como DT_BAIXA e informações da empresa, onde a alta proporção de nulos exige abordagens que preservem a informação sem introduzir vieses. A análise de cardinalidade, por sua vez, validou a natureza de identificadores como NR_ART e CREASP, e confirmou a ausência de colunas quase constantes, o que simplifica o processo de seleção de features.

 &emsp;A classificação das variáveis, com a distinção clara entre quantitativas e qualitativas, e suas subdivisões, foi essencial para orientar as análises estatísticas e as visualizações. O raciocínio por trás dessa categorização é que cada tipo de variável demanda abordagens específicas, e a compreensão de suas propriedades é o primeiro passo para a aplicação correta de técnicas de modelagem. A estatística descritiva, tanto para variáveis quantitativas quanto qualitativas, forneceu um retrato detalhado das distribuições, tendências e concentrações, como a predominância de São Paulo em diversas variáveis geográficas e a assimetria de VL_PAGO.

 &emsp; A identificação e a estratégia de tratamento de outliers e valores ausentes foram pontos de destaque. A decisão por uma abordagem branda e conservadora, que prioriza a marcação de placeholders e a imputação explícita de nulos com rótulos como "Sem <coluna>", reflete o compromisso com a preservação da integridade do dataset. O raciocínio é que essa metodologia permite que futuras análises e modelos decidam como lidar com essas particularidades, sem descartar informações potencialmente valiosas. A detecção de placeholders em VL_PAGO e CEP_OBRA é um exemplo claro de como a análise aprofundada revelou nuances que poderiam passar despercebidas.

 &emsp;As visualizações diferenciadas, incluindo o heatmap de correlação, o scatter matrix e a menção a gráficos interativos, foram fundamentais para extrair insights complexos. O heatmap, embora não tenha revelado correlações de negócio diretas, validou o pré-processamento e a natureza dos identificadores. O scatter matrix, com suas variáveis derivadas, permitiu a visualização de relações temporais e o impacto da transformação logarítmica em VL_PAGO, revelando padrões que serão importantes para a construção de modelos. O raciocínio por trás da ênfase em visualizações é que elas não apenas comunicam os achados de forma eficaz, mas também permitem a descoberta de padrões e anomalias que são a base para a detecção de fraudes e inconformidades.

 &emsp;a AED forneceu uma base sólida de conhecimento sobre o conjunto de dados das ARTs. Os insights obtidos sobre a qualidade dos dados, a distribuição das variáveis, a presença de outliers e a natureza dos valores ausentes são fundamentais para as próximas fases do projeto. O raciocínio por trás de cada decisão e aprofundamento na análise garantem que o desenvolvimento de modelos preditivos seja embasado em uma compreensão profunda e precisa dos dados, maximizando as chances de sucesso na identificação de padrões atípicos e irregularidades nas ARTs do CREA-SP

## <a id="c2"></a> 2. Unificação dos Dados 

### 2. Unificação dos Dados

#### 2.1 Introdução

&emsp;Os dados originais estavam fragmentados em múltiplos arquivos no formato Parquet, segregados por períodos entre 2015 e 2025.

&emsp;O principal objetivo foi centralizar todas as informações em um único arquivo (`arts_unificado.parquet`) para otimizar e viabilizar análises de dados em larga escala.

#### 2.2 Ferramentas e Ambiente

Para a execução deste projeto, foi utilizado o seguinte ambiente:

* **Linguagem de Programação:** Python 

* **Bibliotecas Principais:**
    * `pandas`: Para a manipulação, leitura e escrita dos DataFrames.
    * `pyarrow`: Como motor de backend para a manipulação eficiente de arquivos Parquet pelo pandas.

#### 2.3 Metodologia Aplicada

&emsp;O processo de consolidação foi dividido em três etapas sequenciais, orquestradas por um único script.

#### Etapa 1: Carregamento dos Dados

&emsp;Inicialmente, cada arquivo `.parquet` individual foi carregado na memória como um objeto DataFrame do pandas. Foi adotada uma nomeclatura de variáveis explícita para cada período, garantindo a clareza e a rastreabilidade dos dados durante o processo.

#### Etapa 2: Concatenação dos DataFrames

&emsp;Após o carregamento de todos os arquivos, os DataFrames individuais foram empilhados verticalmente em um único DataFrame mestre. Isso foi realizado por meio da função `pandas.concat()`, que recebeu uma lista ordenada de todos os DataFrames.

* O parâmetro `ignore_index=True` foi utilizado para descartar os índices originais de cada arquivo e gerar um novo índice sequencial e contínuo para a base de dados consolidada.

#### Etapa 3: Exportação do Resultado

Por fim, o DataFrame unificado foi exportado para um novo arquivo Parquet.

* O método `.to_parquet()` foi utilizado para essa finalidade, com o parâmetro `index=False` para evitar a escrita de uma coluna de índice desnecessária no arquivo final, mantendo o schema dos dados original.

#### 2.4 Script de Unificação Utilizado

&emsp;O código a seguir foi o artefato central desenvolvido para executar a metodologia descrita.

```python
# -*- coding: utf-8 -*-

"""
Script desenvolvido para a consolidação de múltiplos arquivos Parquet de ARTs
em um único arquivo de dados unificado.

Este script documenta o processo de ETL (Extract, Transform, Load) realizado
para a centralização dos dados históricos.
"""

import pandas as pd

def executar_consolidacao_arts():
    """
    Função que encapsula todo o processo de unificação de dados.
    """
    print(">>> Processo de unificação de arquivos Parquet iniciado.")

    # ETAPA 1: Carregamento dos arquivos Parquet individuais na memória.
    # Cada variável representa um DataFrame de um período específico.
    print("--> Fase 1: Carregando todos os arquivos de origem...")
    
    # Período 2015 – 2019
    jan_jun_2015 = pd.read_parquet('arts_parquet/2015 ARTs de janeiro a junho.parquet')
    jul_dez_2015 = pd.read_parquet('arts_parquet/2015 ARTs de julho a dezembro.parquet')
    jan_jun_2016 = pd.read_parquet('arts_parquet/2016 ARTs de janeiro a junho.parquet')
    jul_dez_2016 = pd.read_parquet('arts_parquet/2016 ARTs de julho a dezembro.parquet')
    jan_jun_2017 = pd.read_parquet('arts_parquet/2017 ARTs de janeiro a junho.parquet')
    jul_dez_2017 = pd.read_parquet('arts_parquet/2017 ARTs de julho a dezembro.parquet')
    jan_jun_2018 = pd.read_parquet('arts_parquet/2018 ARTs de janeiro a junho.parquet')
    jul_dez_2018 = pd.read_parquet('arts_parquet/2018 ARTs de julho a dezembro.parquet')
    jan_jun_2019 = pd.read_parquet('arts_parquet/2019 ARTs de janeiro a junho.parquet')
    jul_dez_2019 = pd.read_parquet('arts_parquet/2019 ARTs de julho a dezembro.parquet')

    # Período 2022 - 2025
    jan_abr_2022 = pd.read_parquet('arts_parquet/_2022 ARTs de janeiro a abril com nr art.parquet')
    mai_ago_2022 = pd.read_parquet('arts_parquet/_2022 ARTs de maio a agosto com nr art.parquet')
    set_dez_2022 = pd.read_parquet('arts_parquet/_2022 ARTs de setembro a dezembro com nr art.parquet')
    jan_abr_2023 = pd.read_parquet('arts_parquet/_2023 ARTs de janeiro a abril com nr art.parquet')
    mai_ago_2023 = pd.read_parquet('arts_parquet/_2023 ARTs de maio a agosto com nr art.parquet')
    set_dez_2023 = pd.read_parquet('arts_parquet/_2023 ARTs de setembro a dezembro com nr art.parquet')
    jan_abr_2024 = pd.read_parquet('arts_parquet/_2024 ARTs de janeiro a abril com nr art.parquet')
    mai_ago_2024 = pd.read_parquet('arts_parquet/_2024 ARTs de maio a agosto com nr art.parquet')
    set_dez_2024 = pd.read_parquet('arts_parquet/_2024 ARTs de setembro a dezembro com nr art.parquet')
    jan_abr_2025 = pd.read_parquet('arts_parquet/_2025 ARTs de janeiro a abril com nr art.parquet')
    mai_jun_2025 = pd.read_parquet('arts_parquet/_2025 ARTs de maio e junho com nr art.parquet')
    
    print("    ... carregamento concluído.")

    # ETAPA 2: Consolidação dos DataFrames em uma única estrutura.
    print("--> Fase 2: Concatenando DataFrames...")
    
    lista_de_dataframes = [
        jan_jun_2015, jul_dez_2015,
        jan_jun_2016, jul_dez_2016,
        jan_jun_2017, jul_dez_2017,
        jan_jun_2018, jul_dez_2018,
        jan_jun_2019, jul_dez_2019,
        jan_abr_2022, mai_ago_2022, set_dez_2022,
        jan_abr_2023, mai_ago_2023, set_dez_2023,
        jan_abr_2024, mai_ago_2024, set_dez_2024,
        jan_abr_2025, mai_jun_2025
    ]
    
    # A unificação é feita aqui.
    all_arts = pd.concat(lista_de_dataframes, ignore_index=True)
    print("    ... concatenação concluída.")

    # ETAPA 3: Exportação do DataFrame resultante para um novo arquivo.
    arquivo_de_saida = 'arts_unificado.parquet'
    print(f"--> Fase 3: Exportando dados para '{arquivo_de_saida}'...")
    all_arts.to_parquet(arquivo_de_saida, index=False)
    print("    ... exportação concluída.")

    print("\n" + "="*50)
    print("✅ PROCESSO FINALIZADO COM SUCESSO")
    print(f"Total de registros no arquivo final: {len(all_arts):,}".replace(",", "."))
    print("="*50)

# Ponto de execução do script
if __name__ == "__main__":
    executar_consolidacao_arts()