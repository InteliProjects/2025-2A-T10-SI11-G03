# Relatório da Sprint 2

# Sumário

- [Relatório da Sprint 2](#relatório-da-sprint-2)
- [Sumário](#sumário)
- [1. Limpeza dos Dados](#1-limpeza-dos-dados)
  - [1.1 Importação e inspeção inicial](#11-importação-e-inspeção-inicial)
  - [1.2 Seleção de colunas relevantes](#12-seleção-de-colunas-relevantes)
  - [1.4 Verificação de duplicatas](#14-verificação-de-duplicatas)
  - [1.5 Tratamento de valores ausentes e inconsistências](#15-tratamento-de-valores-ausentes-e-inconsistências)
  - [1.6 Outliers](#16-outliers)
  - [1.7 Conclusão da Limpeza dos Dados](#17-conclusão-da-limpeza-dos-dados)
- [2. Entrada dos Dados](#2-entrada-dos-dados)
  - [2.1 Importação dos Dados](#21-importação-dos-dados)
  - [2.2 Seleção dos Dados e Criação da Coluna *Fraude*](#22-seleção-dos-dados-e-criação-da-coluna-fraude)
  - [2.3 Salvamento do Dataset de Entrada](#23-salvamento-do-dataset-de-entrada)
  - [2.4 Conclusão da Entrada dos Dados](#24-conclusão-da-entrada-dos-dados)
- [3. Hipóteses sobre ARTs](#3-hipóteses-sobre-arts)
  - [3.2 Localização](#32-localização)
    - [3.2.1 Hipótese de Distância Anormal (\>200 km)](#321-hipótese-de-distância-anormal-200-km)
    - [3.2.2 Hipótese de Distância Anormal (\>150 km)](#322-hipótese-de-distância-anormal-150-km)
  - [3.3 Perfil do Profissional](#33-perfil-do-profissional)
    - [3.3.1 Título do Engenheiro Incompatível com Serviço (Exorbitância)](#331-título-do-engenheiro-incompatível-com-serviço-exorbitância)
      - [**Resultados**](#resultados)
    - [3.3.2 Profissionais com Muitas ARTs no Mesmo Dia](#332-profissionais-com-muitas-arts-no-mesmo-dia)
  - [3.4 Temporalidade](#34-temporalidade)
    - [3.4.1 Tempo Muito Curto entre Registro e Baixa](#341-tempo-muito-curto-entre-registro-e-baixa)
      - [Resumo Global (Baixa imediata)](#resumo-global-baixa-imediata)
      - [Por CREASP](#por-creasp)
      - [**Em resumo**](#em-resumo)
  - [3.5 Dados Ausentes](#35-dados-ausentes)
    - [Principais Resultados](#principais-resultados)
    - [Conclusão](#conclusão)
  - [3.6 Resumo das Principais Causas de Fraude](#36-resumo-das-principais-causas-de-fraude)
  - [Conclusão](#conclusão-1)
- [Documentação do Modelo de Deep Learning](#documentação-do-modelo-de-deep-learning)
  - [1. Introdução](#1-introdução)
  - [2. Escolha e Fundamentação do Modelo](#2-escolha-e-fundamentação-do-modelo)
  - [3. Metodologia e Fluxo de Treinamento](#3-metodologia-e-fluxo-de-treinamento)
  - [4. Avaliação e Resultados Esperados](#4-avaliação-e-resultados-esperados)
  - [6. Referências](#6-referências)




# 1. Limpeza dos Dados

Antes de avançar para a etapa de modelagem, foi realizada uma **limpeza do dataset**, assegurando maior qualidade e consistência das informações. Esse processo é importante para reduzir ruídos, eliminar redundâncias e estruturar os dados de maneira adequada para análises preditivas.


## 1.1 Importação e inspeção inicial
Para fazer a Limpeza houve o carregamento do arquivo `arts_unificado.parquet` — previamente consolidado e explorado na Sprint 1 — em um **DataFrame**, disponibilizando as informações em formato tabular. Nessa etapa inicial, foram inspecionadas as dimensões do conjunto e visualizadas amostras dos registros.

## 1.2 Seleção de colunas relevantes
Para otimizar o processamento e manter o foco em atributos realmente relevantes para a construção do modelo, foram selecionadas apenas as colunas consideradas úteis. A escolha buscou equilibrar informações de **identificação**, **localização**, **temporalidade**, **escopo técnico** e **desfechos oficiais**.  

Entre as variáveis descartadas, destacam-se dados redundantes de localidade (bairro, CEP, endereço, múltiplas referências de UF e cidade) referentes ao profissional, à empresa e à obra. Optou-se por manter apenas as colunas de **cidade** como referência geográfica para a análise de potenciais fraudes, garantindo simplicidade sem perder a capacidade de detecção.  

As colunas selecionadas foram:  

- `CREASP`  
- `NR_ART`  
- `UNIDADE_GRE_PROF`  
- `UNIDADE_GRE_OBRA`  
- `UF_PROF`  
- `CIDADE_PROF`  
- `CIDADE_OBRA`  
- `TITULO_PRINCIPAL`  
- `DT_REGISTRO_ART`  
- `DT_STATUS_ART`  
- `TIPO_ART`  
- `ATIVIDADES`  
- `OBRA_SERV`  
- `CONTRATANTE`  
- `STATUS_ART`  
- `MOTIVO_BAIXA`  
- `OBSERVACAO_ART`  

A definição desse conjunto de variáveis assegura um **balanceamento entre simplicidade e poder analítico**, eliminando redundâncias e preservando os eixos mais relevantes para investigação. Com essas colunas, torna-se possível formular hipóteses robustas sobre indícios de fraude em ARTs, explorando padrões de mobilidade, incompatibilidade técnica, comportamento temporal e vínculos atípicos entre profissionais, obras e contratantes.


## 1.4 Verificação de duplicatas 

Após a seleção das variáveis, a base de dados ficou com **17 colunas**. Em seguida, foi realizada a identificação de registros duplicados, totalizando **1.257.996 ocorrências**.  

Optou-se pela remoção dessas duplicatas, de modo a preservar apenas observações únicas e consistentes no conjunto. Após essa etapa, o dataset passou a conter **15.105.234 registros distribuídos em 17 colunas**.  

Esse procedimento assegura maior qualidade e confiabilidade da base, evitando redundâncias que poderiam enviesar análises estatísticas e impactar negativamente o desempenho dos modelos preditivos.

## 1.5 Tratamento de valores ausentes e inconsistências

Também é preciso realizar a análise de valores ausentes na base. Constatou-se a presença de **dados faltantes em 9 das 17 colunas**.  

As proporções de ausentes foram:  
  - `UF_PROF`: 6.493 (0,04%)  
  - `CIDADE_PROF`: 6.493 (0,04%)  
  - `CIDADE_OBRA`: 2.942.641 (19,48%)  
  - `TITULO_PRINCIPAL`: 115 (menor 1%)   
  - `ATIVIDADES`: 77 (0.000510%)  
  - `OBRA_SERV`: 309.007 (2,05%)  
  - `CONTRATANTE`: 27.689 (0,18%)  
  - `MOTIVO_BAIXA`: 11.094.558 (73,45%)  
  - `OBSERVACAO_ART`: 3.545.951 (23,47%)  

Considerando que a maior parte dessas variáveis deveria ser obrigatória no preenchimento das ARTs, optou-se por **não descartar os registros**. A estratégia aplicada foi a substituição dos valores ausentes pela expressão **“sem \<nome da coluna\>”**, garantindo que o modelo não perca informações relevantes e que as lacunas sejam tratadas de forma padronizada. Esse procedimento assegura consistência ao dataset, ao mesmo tempo em que preserva a rastreabilidade de possíveis falhas no processo de registro das ARTs.

## 1.6 Outliers

Por fim, foi conduzida a análise de valores extremos (outliers). Constatou-se que **não há outliers relevantes**, uma vez que as únicas colunas numéricas presentes na base correspondem a **identificadores** (ex.: `CREASP`, `NR_ART`), que não possuem significado quantitativo para esse tipo de análise. Dessa forma, não foi necessário aplicar nenhum procedimento de tratamento de outliers.

## 1.7 Conclusão da Limpeza dos Dados  

Com a execução das etapas de importação, seleção de colunas, remoção de duplicatas, tratamento de valores ausentes e análise de outliers, obtivemos um **dataset consistente, padronizado e livre de redundâncias**. As decisões tomadas priorizaram a preservação de informações relevantes para a modelagem, ao mesmo tempo em que eliminaram ruídos que poderiam comprometer a qualidade das análises. O resultado final é uma base de dados mais enxuta, composta por **15.105.234 registros distribuídos em 17 colunas**, pronta para servir de insumo a próxima etapa de fazer o dataset de Entrada de Dados.


# 2. Entrada dos Dados

Nesta etapa foi construída e preparada a base de **entrada de dados** que servirá como insumo para o treinamento do modelo de detecção de possíveis fraudes em ARTs. A partir de uma base extensa de registros, organizamos, selecionamos e balanceamos os dados de forma a criar um conjunto adequado para o aprendizado supervisionado.

## 2.1 Importação dos Dados
O dataset limpo (`ARTs_limpo.parquet`), produzido na etapa anterior, foi carregado em um **DataFrame**. Nessa fase inicial, conferimos as dimensões do conjunto e visualizamos amostras dos registros, garantindo a correta leitura das informações.

## 2.2 Seleção dos Dados e Criação da Coluna *Fraude*
Para tornar o conjunto de dados mais apropriado ao treinamento, foi necessário **reduzir e balancear** as classes.  

- **Classe positiva (fraude)**: todas as ARTs com status **ANULADA** foram assumidas como casos de fraude.  
- **Classe negativa (não fraude)**: para equilibrar a base, foram amostradas **1196 ARTs com status BAIXADA**.  

Assim, foi criada a nova coluna **`Fraude`**, com valores:  
- `"sim"` → ARTs ANULADA  
- `"não"` → ARTs BAIXADA  

Esse processo resultou em um dataset **balanceado** entre classes positivas e negativas.

## 2.3 Salvamento do Dataset de Entrada
O dataset final foi salvo em formato **Parquet** com o nome `df_fraude.parquet`, assegurando eficiência no armazenamento e leitura posterior.

## 2.4 Conclusão da Entrada dos Dados
A base original, que possuía **mais de 15 milhões de registros**, foi reduzida para **2392 linhas**. Essa nova versão inclui a coluna **`Fraude`**, que representa nossa variável alvo. A decisão de assumir **ANULADA = fraude** foi uma hipótese inicial necessária, pois havia apenas 1196 ARTs anuladas. Para balancear o conjunto, selecionamos aleatoriamente o mesmo número de ARTs baixadas. O resultado final é um dataset **enxuto, equilibrado (50% sim / 50% não)** e pronto para a etapa seguinte de exploração de hipóteses e desenvolvimento do modelo preditivo.


# 3. Hipóteses sobre ARTs

Nesta seção são descritas as hipóteses elaboradas a partir da análise exploratória das ARTs, com foco na identificação de **padrões atípicos e potenciais indícios de fraude**. Essas hipóteses servem como base para a criação de variáveis preditivas e orientam a modelagem, permitindo que o sistema de detecção seja mais sensível a comportamentos suspeitos e anomalias nos registros.

## 3.2 Localização

### 3.2.1 Hipótese de Distância Anormal (>200 km)

Profissionais com **obras localizadas a mais de 200 km da cidade de residência** podem estar emprestando o nome ou atuando sem presença real. Esse deslocamento é logisticamente improvável e, portanto, fortemente associado a fraude.

**Resultados da Análise**  
A aplicação do critério confirmou a robustez da hipótese:  
- Todos os casos identificados com **distância superior a 200 km** foram classificados como **fraude (100%)**.  
- Foram observados profissionais com **dezenas ou até centenas de ARTs** distribuídas em diversos municípios, o que reforça o padrão de atuação irregular e a incompatibilidade com a prática profissional legítima.  

**Conclusão**  
A hipótese de distância anormal (>200 km) mostrou-se um **indicador altamente confiável de fraude**, sugerindo que esse fator deve ser incorporado como variável-chave no modelo preditivo.

### 3.2.2 Hipótese de Distância Anormal (>150 km)

Para investigar até que ponto um profissional pode registrar ARTs em municípios diferentes sem ser considerado suspeito, o limite de distância foi reduzido de **200 km para 150 km**. A expectativa era capturar deslocamentos menos extremos, mas ainda improváveis na prática profissional.

**Resultados**  
Ao aplicar o novo corte, o critério se mostrou **mais sensível**, aumentando a quantidade de registros suspeitos detectados.

---

**Concentração em casos graves**  
- **CREASP 5061471280**: caso mais crítico, com **119 ARTs anormais** e **227 ARTs fraudulentas (100%)**, indicando um padrão recorrente e sistemático de fraude.  

---

**Volumes intermediários**  
- **CREASP 685047397**: 27 ARTs anormais, 29 fraudes (100%).  
- **CREASP 5062894273**: 22 ARTs anormais, 29 fraudes (100%).  
- **CREASP 5069839940**: 20 ARTs anormais, 20 fraudes (100%).  
→ Padrão de **alto volume associado à fraude sistemática**.  

---

**Casos médios e baixos**  
- **CREASPs 5063011450, 682494384, 601204799, 5069424840, 5069762374**: entre **4 e 12 ARTs anormais**, todas classificadas como fraude (100%).  
→ Confirma a **consistência do critério** mesmo em volumes menores.  

---

**Casos menores mas recorrentes**  
- **CREASPs 605216562, 5069440998, 5063006201, 5060279688, 5063277970, 5063888467, 5062346258, 5062174438**: entre **2 e 18 ARTs anormais**, todas associadas a fraude (100%).  
→ Mesmo em baixa escala, a **irregularidade persiste**.  

---

**Exceções (falsos positivos)**  
- **CREASP 5069885375** e **CREASP 5068971271** apresentaram ARTs anormais **sem associação com fraude (0%)**.  
→ Indica que o corte em **150 km** também captura deslocamentos legítimos, introduzindo **falsos positivos**.  

---

**Em resumo**  
A redução do limiar para **150 km** manteve a hipótese **robusta**, já que a maioria dos profissionais sinalizados apresentou **100% de fraudes** nas ARTs anormais.  
Entretanto, o maior nível de sensibilidade trouxe consigo alguns **falsos positivos**, mostrando que este critério deve ser utilizado como **variável complementar** e não como regra exclusiva.

## 3.3 Perfil do Profissional

### 3.3.1 Título do Engenheiro Incompatível com Serviço (Exorbitância)  

Uma das hipóteses testadas considera que a **incompatibilidade entre o título do engenheiro e o serviço registrado na ART** pode indicar fraude ou irregularidade. Esse tipo de ocorrência é conhecido como **exorbitância**, caracterizando situações em que o profissional atua fora da sua área de competência legal.  

#### **Resultados**

- Foram detectadas **523 incompatibilidades** entre título e serviço.  
- Dessas, **335 estavam associadas a fraude**, resultando em uma taxa de **64,1% de fraude confirmada**.  
- Em termos práticos, isso significa que **2 em cada 3 incompatibilidades detectadas correspondem a fraude real**.  

---

**Principais cruzamentos com fraude quase determinística:**  
- Mecânica → Elétrica (**98,8%**)  
- Civil → Elétrica (**67%**)  
- Ambiental → Seg.Trab (**100%**)  
- Civil → Ambiental (**79%**)  
- Civil → Mecânica (**88,9%**)  
- Agrimensura → Seg.Trab (**100%**)  

**Cruzamentos ruidosos (sem associação com fraude):**  
- Elétrica → Telecom (**0%**)  
- Civil → Agrimensura (**0%**)  
- Produção → Ambiental (**0%**)  

---

**Em resumo:**  
- A hipótese é **forte e altamente relevante**, cobrindo uma parcela expressiva das fraudes identificadas.  
- Alguns pares de incompatibilidade funcionam como **indicadores quase determinísticos de fraude** (≥ 80%).  
- Outros pares parecem **ruído estatístico** e devem ser tratados como exceções para evitar falsos positivos.  


### 3.3.2 Profissionais com Muitas ARTs no Mesmo Dia

A hipótese considera que a emissão de um **número elevado de ARTs em um único dia** é um comportamento atípico, já que dificilmente um profissional conseguiria exercer adequadamente a responsabilidade técnica sobre tantas obras em tão pouco tempo. Esse padrão pode indicar **empréstimo de nome** ou registros apenas formais.

**Em resumo:**  
Apenas **dois CREASPs** ultrapassaram o limiar de ≥ 5 ARTs no mesmo dia no período analisado. Em ambos os casos, **todas as ARTs foram classificadas como fraude (100%)**, confirmando que este critério é um **indicador extremamente forte de comportamento fraudulento**.

## 3.4 Temporalidade

### 3.4.1 Tempo Muito Curto entre Registro e Baixa

A hipótese avaliou se ARTs **baixadas imediatamente após o registro** poderiam indicar comportamento fraudulento, considerando que prazos muito curtos poderiam representar registros apenas formais, sem execução real do serviço.

#### Resumo Global (Baixa imediata)

- **Total de ARTs com baixa imediata:** 19  
- **Fraudes nesses casos:** 0  
- **Percentual de fraudes:** 0,0%  

**Resultado:** nenhuma das ARTs baixadas imediatamente foi classificada como fraude.  
Isso demonstra que, ao contrário do esperado, esse critério **não possui associação com fraude** na base analisada.

---

#### Por CREASP

O ranking de profissionais com ARTs de baixa imediata revelou apenas **ocorrências pontuais**:

- **CREASP 5070233905** → 3 ARTs baixadas imediatamente, 0 fraudes.  
- Outros CREASPs → 1 ART cada, todas sem fraude.  

O padrão se repetiu em todos os casos: **nenhuma das ARTs com baixa imediata foi considerada fraude**.

---

#### **Em resumo**

A hipótese de baixa imediata **não se confirmou**:  

- Foram identificadas **19 ARTs** nesse perfil, com **0 fraudes (0%)**.  
- Diferente de outros sinais fortes (ex.: distância anormal, incompatibilidade título×serviço, muitas ARTs no mesmo dia), **não há evidência de risco** nesse critério.  

Esse achado é relevante, pois evidencia que **nem toda hipótese intuitiva se traduz em padrão real de fraude**.  
Portanto, o critério de baixa imediata deve ser **descartado ou tratado com cautela** no modelo preditivo.

## 3.5 Dados Ausentes

Valores ausentes em campos teoricamente obrigatórios podem sinalizar falhas no preenchimento intencionais ou negligência, servindo como indicativo indireto de fraude.

### Principais Resultados
- **OBRA_SERV** ausente → **61% fraude** (49 casos, 30 fraudes).  
- **CONTRATANTE** ausente → **100% fraude**, mas em apenas 2 casos.  
- **CIDADE_PROF** ausente → 1 caso, fraude confirmada (100%).  
- **CIDADE_OBRA** ausente → comum (209 casos), mas pouco informativo (≈1% fraude).  

### Conclusão
- **Forte sinal de fraude**: ausência em `OBRA_SERV` e `CONTRATANTE`.  
- **Pouco relevante**: ausência em `CIDADE_OBRA`.  
- **Uso recomendado**: incluir como variáveis binárias no modelo e como **gatilho de auditoria** quando concentradas em determinados profissionais.

## 3.6 Resumo das Principais Causas de Fraude
As hipóteses levantadas permitem agrupar potenciais indícios de fraude em diferentes dimensões:  

- **Localização**: distâncias anormais entre profissional e obra.  
- **Perfil do profissional**: incompatibilidade entre título e atividade, excesso de ARTs emitidas em curtos períodos.  
- **Temporalidade**: tempos irrealisticamente curtos entre registro e baixa.  
- **Dados ausentes**: campos críticos sem preenchimento adequado.  

Esses padrões funcionam como **sinais de alerta** que podem ser traduzidos em variáveis preditivas para aumentar a efetividade do modelo de detecção de fraudes.

**Visualição Gráfica**

Abaixo apresentamos um **gráfico síntese** que ilustra, de forma visual, as **principais causas potenciais de fraude** identificadas nas análises anteriores. Esse resumo permite comparar rapidamente quais hipóteses apresentam maior associação com irregularidades e, portanto, devem receber maior peso no modelo de detecção e na priorização de auditorias.


<p style="text-align:center">
  <img src="https://res.cloudinary.com/ddgzjcfwi/image/upload/v1756481300/kafqulrc14vwtdrdsqza.png"
       alt="Figura 1: Principais causas de fraude"
       style="display:block;margin:0 auto;max-width:100%;width:800px">
  <br>
  <em>Figura 1: Principais causas de fraude</em>
</p>



## Conclusão

As hipóteses formuladas a partir da análise exploratória mostraram-se fundamentais para identificar **padrões consistentes de fraude** em ARTs. Algumas variáveis se confirmaram como **indicadores fortes**, como:

- **Distância anormal entre cidade do profissional e da obra** (>200 km e >150 km), altamente associada ao “empréstimo de nome”.  
- **Incompatibilidade entre título do engenheiro e serviço registrado**, com taxas de fraude próximas ou superiores a 80% em alguns cruzamentos.  
- **Emissão de muitas ARTs no mesmo dia**, que apresentou 100% de fraude nos casos detectados.  
- **Campos ausentes específicos** (ex.: `OBRA_SERV` e `CONTRATANTE`), também com alta associação a fraudes.

Por outro lado, algumas hipóteses intuitivas **não se confirmaram**, como a de **baixa imediata da ART**, que não mostrou correlação com fraude na base analisada.

De forma geral, essas hipóteses fornecem **insumos valiosos para a criação de variáveis preditivas**, guiando a construção do modelo de machine learning. Além disso, destacam critérios práticos que podem ser usados como **gatilhos de auditoria** pelos fiscais do CREA-SP, permitindo uma fiscalização mais assertiva e eficiente.


# Documentação do Modelo de Deep Learning

## 1. Introdução

Este documento descreve o desenvolvimento de um modelo de Deep Learning voltado para a detecção de fraudes e inconformidades na emissão de Anotações de Responsabilidade Técnica (ARTs), atendendo às necessidades do Conselho Regional de Engenharia e Agronomia do Estado de São Paulo (CREA-SP).

Atualmente, a fiscalização enfrenta desafios significativos: a seleção das ARTs a serem auditadas depende de métodos manuais, empíricos e subjetivos, o que limita a eficiência dos recursos disponíveis e dificulta a identificação de padrões fraudulentos. A ausência de ferramentas automatizadas reduz a capacidade da instituição de atuar de forma proativa, tornando a prevenção de irregularidades mais lenta e dependente de intuições individuais.

O modelo proposto tem como objetivo classificar ARTs entre documentos legítimos e potencialmente fraudulentos, atribuindo uma probabilidade contínua de fraude a cada caso. Essa abordagem permite que auditores priorizem documentos suspeitos de forma estratégica, otimizando a alocação de recursos e fortalecendo o controle institucional. Considerando a sensibilidade dos dados, o modelo também incorpora técnicas de interpretabilidade e transparência, como SHAP, LIME e análise de feature importance, permitindo que cada decisão seja compreendida e justificada.

## 2. Escolha e Fundamentação do Modelo

Optou-se por uma rede neural profunda (Deep Neural Network — DNN) devido à sua capacidade de capturar padrões complexos e não lineares presentes nos dados históricos de ARTs e nos registros investigativos rotulados pelo CREA-SP. Diferentemente de modelos lineares ou baseados em árvores, a DNN é capaz de reconhecer interações sutis entre múltiplos atributos, como atividade técnica, perfil do profissional, valores declarados e frequência de emissão, que são essenciais para identificar fraudes.

A função de ativação sigmoid na camada de saída transforma os valores do modelo em probabilidades contínuas, permitindo interpretar a saída como a chance de uma ART ser fraudulenta. Essa característica é particularmente relevante para o CREA-SP, pois possibilita definir limiares dinâmicos de auditoria, priorizando os casos com maior risco e evitando esforços desnecessários em documentos de baixo potencial de fraude. Por exemplo, uma probabilidade de 0,87 indica um caso crítico a ser auditado imediatamente, enquanto 0,15 sugere baixo risco.

O modelo foi desenhado para generalizar bem, mesmo diante de um conjunto de dados heterogêneo e desbalanceado. Ele integra informações provenientes de processos administrativos investigativos rotulados, que indicam confirmações ou suspeitas de fraude, e da base histórica completa das ARTs emitidas, contendo registros detalhados sobre profissionais, contratantes, empresas e características dos serviços. Essa combinação permite que o modelo aprenda padrões complexos, reduzindo a dependência de regras manuais e melhorando a capacidade preditiva em casos novos.

A interpretabilidade é outro critério central na escolha do modelo. Considerando que decisões automatizadas impactam processos de fiscalização pública, a capacidade de explicar cada previsão aumenta a confiabilidade e permite que auditores entendam a contribuição de cada variável, fortalecendo a transparência do sistema. Ferramentas como SHAP e LIME permitem analisar localmente as decisões, destacando variáveis críticas e justificando a classificação de documentos como suspeitos ou legítimos.

## 3. Metodologia e Fluxo de Treinamento

O desenvolvimento do modelo envolveu um fluxo contínuo, articulando coleta de dados, pré-processamento, engenharia de atributos, treinamento, validação e interpretação dos resultados. Inicialmente, unificaram-se as bases estruturadas com os processos administrativos rotulados. Em seguida, realizou-se o pré-processamento, que incluiu limpeza, tratamento de valores nulos, extração de informações de PDFs via OCR e análise de texto por técnicas de NLP, além da codificação de variáveis categóricas.

A engenharia de atributos foi fundamental para enriquecer os dados brutos com informações derivadas, como taxa de reincidência de profissionais, inconsistências de valores declarados e padrões temporais de emissão. Esses atributos adicionais permitem que o modelo identifique comportamentos atípicos que indicam possíveis fraudes.

O treinamento do modelo utilizou uma arquitetura com três camadas densas intermediárias (256, 128 e 64 neurônios), ativadas por ReLU, enquanto a camada de saída utilizou sigmoid para estimar probabilidades. A função de perda escolhida foi Binary Cross-Entropy, otimizada pelo algoritmo Adam com taxa de aprendizado adaptativa. Para mitigar overfitting e lidar com o desbalanceamento natural dos dados, aplicou-se Dropout, regularização L2, técnicas de SMOTE e ajuste de class weights.

Durante a validação, avaliou-se a capacidade do modelo de generalizar para dados não vistos, usando métricas robustas como AUC-ROC, recall, precisão e F1-Score, priorizando a identificação de fraudes (minimização de falsos negativos) sem sobrecarregar os auditores com casos irrelevantes. A aplicação de k-fold cross-validation assegurou que o desempenho observado não dependesse de uma divisão específica do conjunto de dados.

Finalmente, a explicabilidade foi integrada de forma contínua ao treinamento, permitindo que cada previsão pudesse ser analisada em termos das variáveis mais relevantes, garantindo transparência e suporte à tomada de decisão.

## 4. Avaliação e Resultados Esperados


O modelo de rede neural construído foi avaliado utilizando um conjunto de dados de teste separado, garantindo que o desempenho reportado reflita a capacidade do modelo em generalizar para ARTs não vistas durante o treinamento. A avaliação focou em métricas relevantes para problemas de classificação desbalanceada e na análise da capacidade do modelo de distinguir entre ARTs fraudulentas e não fraudulentas.

**Métricas de Avaliação:**

*   **Curva ROC (Receiver Operating Characteristic) e AUC (Area Under the Curve):** A curva ROC foi utilizada para visualizar a capacidade do modelo de discriminar entre as classes positiva (fraude) e negativa (não fraude) em diferentes thresholds. A métrica AUC sumariza essa capacidade, com um valor mais próximo de 1 indicando melhor poder discriminatório.
*   **Relatório de Classificação:** Este relatório forneceu métricas detalhadas como Precisão, Recall (Sensibilidade) e F1-score para cada classe.
    *   **Precisão:** A proporção de ARTs classificadas como fraudulentas que são realmente fraudulentas.
    *   **Recall:** A proporção de ARTs fraudulentas que foram corretamente identificadas pelo modelo.
    *   **F1-score:** A média harmônica da precisão e do recall, oferecendo um equilíbrio entre as duas métricas.
*   **Matriz de Confusão:** A matriz de confusão visualizou o número de verdadeiros positivos (fraudes corretamente identificadas), verdadeiros negativos (não fraudes corretamente identificadas), falsos positivos (não fraudes classificadas como fraudes) e falsos negativos (fraudes classificadas como não fraudes).

**Resultados Obtidos:**

A avaliação do modelo no conjunto de teste resultou em um AUC de **0.94**, indicando um bom poder discriminatório. A matriz de confusão e o relatório de classificação mostraram que o modelo alcançou uma acurácia geral de **0.89**, com precisão e recall para ambas as classes (fraude e não fraude) também em torno de **0.89**. O threshold ótimo para classificação binária foi determinado em **0.6342**.

**Análise e Interpretação:**

*   A curva ROC e o AUC demonstram que o modelo tem uma capacidade razoável de separar as classes, mas ainda há espaço para melhoria, especialmente em casos mais ambíguos (indicado pela área entre a curva e a diagonal).
*   A matriz de confusão revelou que o modelo teve um desempenho similar na identificação de fraudes (Verdadeiros Positivos: 210) e não fraudes (Verdadeiros Negativos: 218), com um número equilibrado de Falsos Positivos (22) e Falsos Negativos (29).
*   A distribuição das probabilidades de fraude (visualizada no histograma e box plot) mostrou que, embora o modelo consiga identificar casos claros de fraude (probabilidades próximas a 1) e não fraude (probabilidades próximas a 0), existe uma proporção de casos com probabilidades intermediárias, onde a classificação é menos certa. A presença de outliers no box plot na região central da probabilidade para ambas as classes previstas reforça essa observação, indicando que há casos que o modelo tem dificuldade em classificar com alta confiança.

**Resultados Esperados vs. Obtidos e Implicações:**

Os resultados obtidos mostram que o modelo inicial já demonstra potencial na identificação de fraudes, com métricas de desempenho promissoras. A capacidade de gerar probabilidades contínuas permite, como esperado, a definição de estratégias de fiscalização baseadas no risco. No entanto, a análise detalhada aponta que há margem significativa para aprimoramento, especialmente na redução de falsos negativos (fraudes não detectadas), o que é crucial para um sistema de detecção de fraude eficaz.

A próxima etapa, como detalhado na seção de "Próximos Passos" presente no notebook, envolverá o refinamento do modelo e das features para melhorar a performance, particularmente na calibração das probabilidades e na minimização de erros de classificação, visando um sistema mais assertivo e confiável para o CREA-SP.

## 6. Referências

- GOODFELLOW, Ian; BENGIO, Yoshua; COURVILLE, Aaron. Deep Learning. MIT Press, 2016.

- GERON, Aurélien. Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow. 3. ed. O'Reilly Media, 2022.

- CHOLLET, François; ALLAIRE, J. J. Deep Learning with R. 2. ed. Manning Publications, 2021.

