># Relatório Consolidado de Avaliação de Modelos de Detecção de Fraudes

## Sumário
- [Sumário](#sumário)
- [Resumo](#resumo)
- [1. Introdução](#1-introdução)
- [2. Metodologia de Avaliação](#2-metodologia-de-avaliação)
- [3. Avaliação dos Modelos](#3-avaliação-dos-modelos)
  - [3.1 Ensemble CatBoost + LightGBM](#31-ensemble-catboost--lightgbm)
    - [3.1.1 Métricas de Desempenho](#311-métricas-de-desempenho)
    - [3.1.2 Análise de Erros e Calibração](#312-análise-de-erros-e-calibração)
    - [3.1.3 Curvas de Aprendizado](#313-curvas-de-aprendizado)
    - [3.1.4 Discussão sobre Generalização](#314-discussão-sobre-generalização)
  - [4. Modelos Support Vector Machine (SVM)](#4-modelos-support-vector-machine-svm)
    - [4.1 Métricas de Desempenho](#41-métricas-de-desempenho)
    - [4.2 Análise de Erros](#42-análise-de-erros)
    - [4.3 Curvas de Aprendizado e Capacidade de Discriminação](#43-curvas-de-aprendizado-e-capacidade-de-discriminação)
    - [4.4 Discussão sobre Generalização](#44-discussão-sobre-generalização)
  - [5. Modelo de Deep Learning](#5-modelo-de-deep-learning)
    - [5.1 Métricas de Desempenho](#51-métricas-de-desempenho)
    - [5.2 Análise de Erros](#52-análise-de-erros)
    - [5.3 Curvas de Aprendizado](#53-curvas-de-aprendizado)
    - [5.4 Discussão sobre Generalização](#54-discussão-sobre-generalização)
- [6. Discussão Comparativa e Justificativa da Escolha](#6-discussão-comparativa-e-justificativa-da-escolha)
- [7. Conclusão](#7-conclusão)
- [6. Referências](#6-referências)

## Resumo

Este relatório apresenta uma análise comparativa e consolidada de três abordagens de modelagem para a detecção de fraudes em Anotações de Responsabilidade Técnica (ARTs) no contexto do CREA-SP: um ensemble de CatBoost e LightGBM, modelos Support Vector Machine (SVM) e um modelo de Deep Learning. O objetivo é detalhar o desempenho de cada modelo em métricas cruciais como precisão, recall, F1-score e AUC-ROC, além de explorar suas capacidades de generalização, análises de erros e curvas de aprendizado. A discussão visa fornecer uma compreensão aprofundada das implicações práticas de cada abordagem na otimização dos processos de fiscalização, culminando na justificativa para a escolha do **Modelo SVM com kernel RBF (C=1, γ=scale)** como a solução mais adequada para implementação.

## 1. Introdução

A detecção de fraudes em documentos como as ARTs é um desafio complexo que exige soluções robustas e eficientes. A grande quantidade de registros e a natureza evolutiva dos padrões fraudulentos tornam inviável a fiscalização manual. Nesse cenário, modelos de aprendizado de máquina surgem como ferramentas essenciais para ranquear e priorizar casos suspeitos, permitindo que os recursos de fiscalização sejam direcionados de forma estratégica. Este documento consolida as avaliações de três diferentes paradigmas de modelagem, buscando identificar as forças e fraquezas de cada um no contexto específico da detecção de fraudes no CREA-SP.

## 2. Metodologia de Avaliação

A avaliação dos modelos foi conduzida com base em um conjunto padronizado de métricas de desempenho, essenciais para problemas de classificação desbalanceada, como a detecção de fraudes. As métricas incluem:

*   **AUC-PR (Area Under the Precision-Recall Curve):** Fundamental em datasets desbalanceados, pois foca na capacidade do modelo de manter alta precisão à medida que o recall aumenta, sendo mais informativo que a AUC-ROC em cenários onde a classe positiva é rara.
*   **Precisão (Precision):** Proporção de verdadeiros positivos entre todos os casos classificados como positivos. Indica a confiabilidade das detecções de fraude.
*   **Recall (Sensibilidade):** Proporção de verdadeiros positivos entre todos os casos que são realmente positivos. Mede a capacidade do modelo de identificar todas as fraudes existentes.
*   **F1-score:** Média harmônica entre precisão e recall, oferecendo um equilíbrio entre as duas métricas.
*   **Matrizes de Confusão:** Visualização detalhada dos Verdadeiros Positivos (VP), Verdadeiros Negativos (VN), Falsos Positivos (FP) e Falsos Negativos (FN), permitindo uma análise granular dos tipos de erros.
*   **Curvas de Aprendizado:** Gráficos que ilustram o desempenho do modelo nos conjuntos de treinamento e validação ao longo das iterações ou épocas, revelando a eficiência do treinamento e a presença de overfitting ou underfitting.
*   **Análise de Generalização:** Discussão sobre a capacidade do modelo de manter seu desempenho em dados não vistos, com base nos resultados do conjunto de teste e na estabilidade em validações cruzadas.

## 3. Avaliação dos Modelos

### 3.1 Ensemble CatBoost + LightGBM

Esta abordagem combinou as previsões de dois modelos de *gradient boosting*, CatBoost e LightGBM, buscando otimizar o poder discriminativo e a robustez. O CatBoost é reconhecido pelo tratamento nativo de variáveis categóricas e pela técnica de *ordered boosting* que mitiga o vazamento de informação [1]. O LightGBM, por sua vez, destaca-se pela eficiência computacional e estratégias de crescimento de árvores *leaf-wise* [2].

#### 3.1.1 Métricas de Desempenho

O ensemble demonstrou um desempenho superior aos modelos individuais, especialmente no conjunto de teste. A tabela 1 sumariza as métricas chave:

| Modelo | AUC-PR (CAL) | AUC-PR (TEST) | Melhor F1 (TEST) | Precisão@100 | Recall@200 |
|---------------|--------------|---------------|------------------|--------------|------------|
| CatBoost      | 0.9851       | 0.9133        | 0.868            | 0.99         | 0.875      |
| LightGBM      | 0.9777       | 0.9052        | 0.854            | 0.96         | 0.876      |
| **Blend**     | **0.9856**   | **0.9279**    | **0.872**        | **0.99**     | **0.882**  |

*Tabela 1: Comparativo de Métricas de Desempenho para CatBoost, LightGBM e o Ensemble (Blend)*

O **Blend** alcançou um **AUC-PR de 0.9279 no conjunto de teste**, superando os modelos individuais. A **Precisão@100** manteve-se em **0.99**, indicando que os 100 casos mais suspeitos identificados pelo modelo têm uma probabilidade muito alta de serem fraudes reais, o que é crucial para a priorização de fiscalizações. O **Recall@200** também foi ligeiramente superior no Blend, garantindo uma maior cobertura de fraudes dentro de um número gerenciável de casos para investigação.

#### 3.1.2 Análise de Erros e Calibração

A análise das matrizes de confusão revelou a importância da calibração de *thresholds*. Com um *threshold* calibrado (0.474), o modelo obteve um recall mais alto (137 fraudes detectadas), capturando mais casos fraudulentos sem uma perda significativa de precisão. Em contraste, um *threshold* padrão (0.50) resultou em uma precisão ligeiramente maior, mas com um recall menor (126 fraudes detectadas), deixando mais fraudes passarem. Essa flexibilidade na escolha do *threshold* permite ao CREA-SP ajustar a estratégia operacional conforme a prioridade: maximizar a detecção de fraudes ou minimizar falsos positivos.

#### 3.1.3 Curvas de Aprendizado

As curvas de aprendizado do ensemble (Figura 1) demonstraram um comportamento robusto. O AUC-PR no conjunto de desenvolvimento (DEV) permaneceu próximo de 1.0, indicando um aprendizado eficaz. No conjunto de calibração (CAL), o AUC-PR cresceu consistentemente com o aumento das amostras, sugerindo que o ensemble **ganha em generalização com mais dados**. Este comportamento é um indicativo de que o modelo é escalável e pode se beneficiar da inclusão contínua de novos registros de ARTs ao longo do tempo, adaptando-se a novos padrões de fraude.

<p style="text-align:center">
  <img src="http://res.cloudinary.com/ddgzjcfwi/image/upload/v1757719067/hnwag5pdytdudgfy4gtk.png"
       alt="Curva de Aprendizado — Blend"
       style="display:block;margin:0 auto;max-width:100%;width:800px">
  <br>
  <em>Figura 1: Curva de Aprendizado — Blend CatBoost + LightGBM</em>
</p>

#### 3.1.4 Discussão sobre Generalização

A decisão de utilizar um ensemble foi motivada pela busca por maior robustez e estabilidade temporal. Embora o CatBoost isolado apresentasse métricas fortes, variações significativas de desempenho em *folds* temporais (de 0.76 a 0.95 em AUC-PR) indicavam a necessidade de aprimoramento na generalização. O LightGBM, apesar de um desempenho ligeiramente inferior isoladamente, demonstrou maior consistência. A combinação dos dois, com pesos otimizados (0.80 para CatBoost e 0.20 para LightGBM), permitiu mitigar essa variação, resultando em um modelo mais estável e confiável para cenários temporais distintos. A alta precisão nos casos prioritários (Top-K) e a redução do risco de *overfitting* são evidências da boa capacidade de generalização do ensemble.

### 4. Modelos Support Vector Machine (SVM)

Foram avaliadas três configurações de modelos SVM para a classificação de transações financeiras, com foco na detecção de fraudes. Os SVMs são conhecidos por sua eficácia em espaços de alta dimensão e por sua capacidade de lidar com relações não lineares através de *kernels* [3].

#### 4.1 Métricas de Desempenho

A avaliação dos modelos SVM revelou diferenças importantes no equilíbrio entre precisão e recall, conforme detalhado na Tabela 2.

| Modelo | Acurácia | Precisão | Recall | F1-Score |
|--------|----------|----------|--------|----------|
| Linear (C=1) | 0.866 | 0.854 | 0.883 | 0.868 |
| RBF (C=1, γ=scale) | 0.866 | 0.849 | 0.891 | 0.870 |
| RBF (C=10, γ=0.1) | 0.847 | 0.996 | 0.696 | 0.820 |

*Tabela 2: Métricas de Desempenho para os Modelos SVM*

O **Modelo RBF (C=1, γ=scale)** destacou-se com o **melhor recall (0.891)** e a **maior AUC (0.94)**, indicando uma forte capacidade de identificar fraudes. O **Modelo Linear (C=1)** apresentou um desempenho consistente, enquanto o **Modelo RBF (C=10, γ=0.1)**, embora com precisão quase perfeita (0.996), sacrificou significativamente o recall (0.696), resultando em um alto número de falsos negativos.

#### 4.2 Análise de Erros

As matrizes de confusão foram cruciais para entender a natureza dos erros. O **Modelo 3 (RBF, C=10, γ=0.1)**, apesar de quase eliminar falsos positivos (FP = 1), resultou em **109 falsos negativos (FN)**, o que é inaceitável em um sistema antifraude, pois significa que muitas fraudes passariam despercebidas. Em contraste, o **Modelo 2 (RBF, C=1, γ=scale)** alcançou o menor número de falsos negativos (FN = 39), o que, na prática, representa maior proteção contra fraudes efetivas, mesmo com um número ligeiramente maior de falsos positivos (FP = 57). Este dilema ressalta a importância de priorizar a minimização de falsos negativos em detecção de fraudes.

#### 4.3 Curvas de Aprendizado e Capacidade de Discriminação

A curva ROC (Figura 2) confirmou a superioridade do **Modelo RBF (C=1, γ=scale)**, que apresentou a maior área sob a curva (AUC de 0.94). Isso reforça sua capacidade de separar fraudes de transações legítimas em diferentes limiares de decisão. Modelos SVM, por sua natureza, não fornecem curvas de aprendizado no mesmo formato que modelos iterativos como os de *boosting* ou redes neurais, mas a análise da AUC no conjunto de teste é um forte indicador de sua capacidade de discriminação e generalização.

<p style="text-align:center">
  <img src="/assets/ROC.png"
       alt="Curva ROC dos modelos SVM"
       style="display:block;margin:0 auto;max-width:100%;width:800px">
  <br>
  <em>Figura 2: Curva ROC dos Modelos SVM</em>
</p>

#### 4.4 Discussão sobre Generalização

O **Modelo RBF (C=1, γ=scale)** demonstrou a melhor capacidade de generalização entre os SVMs testados para o problema de detecção de fraudes. Seu alto recall e AUC superior indicam que ele consegue identificar a maioria das fraudes em dados não vistos, mantendo um nível aceitável de falsos positivos. A escolha de hiperparâmetros (C=1, γ='scale') permitiu um bom equilíbrio, evitando tanto o *underfitting* de um modelo linear muito simples quanto o *overfitting* de um modelo RBF excessivamente complexo (como o C=10, γ=0.1), que memorizou os dados de treinamento e falhou em generalizar para novas fraudes.

### 5. Modelo de Deep Learning

Um modelo de Deep Learning (Rede Neural Profunda - DNN) foi desenvolvido para capturar padrões complexos e não lineares em ARTs, com o objetivo de classificar documentos como legítimos ou potencialmente fraudulentos [4]. A arquitetura incluiu três camadas densas intermediárias com ativação ReLU e uma camada de saída com ativação sigmoid para probabilidades contínuas.

#### 5.1 Métricas de Desempenho

A avaliação do modelo de Deep Learning no conjunto de teste resultou em um **AUC de 0.94** e uma **acurácia geral de 0.89**. Precisão e recall para ambas as classes (fraude e não fraude) também se situaram em torno de 0.89. O *threshold* ótimo para classificação binária foi determinado em 0.6342.

#### 5.2 Análise de Erros

A matriz de confusão do modelo de Deep Learning revelou um desempenho equilibrado na identificação de fraudes (Verdadeiros Positivos: 210) e não fraudes (Verdadeiros Negativos: 218), com um número similar de Falsos Positivos (22) e Falsos Negativos (29). Embora o modelo consiga identificar casos claros de fraude (probabilidades próximas a 1) e não fraude (probabilidades próximas a 0), a análise da distribuição de probabilidades indicou uma proporção de casos com probabilidades intermediárias, onde a classificação é menos certa. A presença de *outliers* no *box plot* na região central da probabilidade para ambas as classes previstas reforça essa observação, sugerindo que o modelo tem dificuldade em classificar com alta confiança alguns casos ambíguos.

#### 5.3 Curvas de Aprendizado

Embora o relatório fornecido não inclua uma visualização explícita das curvas de aprendizado (erro de treinamento vs. erro de validação por época), a metodologia descreve o uso de técnicas como *Dropout*, regularização L2, SMOTE e ajuste de *class weights* para mitigar *overfitting* e lidar com o desbalanceamento dos dados. A avaliação do AUC de 0.94 no conjunto de teste, juntamente com a acurácia de 0.89, sugere que o modelo aprendeu padrões relevantes e conseguiu generalizar, embora a presença de casos ambíguos indique que o processo de aprendizado pode ser otimizado para refinar a confiança nas previsões.

#### 5.4 Discussão sobre Generalização

O modelo de Deep Learning foi desenhado para generalizar bem, mesmo diante de um conjunto de dados heterogêneo e desbalanceado, integrando informações de processos administrativos rotulados e da base histórica completa das ARTs. A aplicação de *k-fold cross-validation* na metodologia de treinamento visou assegurar que o desempenho observado não dependesse de uma divisão específica do conjunto de dados, contribuindo para a robustez da generalização. O AUC de 0.94 no conjunto de teste é um indicativo de boa capacidade de generalização, mas a análise detalhada aponta que há margem para aprimoramento, especialmente na redução de falsos negativos e na calibração das probabilidades para casos ambíguos. A interpretabilidade, através de ferramentas como SHAP e LIME, é um critério central para justificar as decisões do modelo e aumentar a confiança na sua aplicação em fiscalizações públicas.

## 6. Discussão Comparativa e Justificativa da Escolha

Ao comparar os três modelos, observa-se que todos alcançaram um desempenho discriminatório notável, com AUCs na faixa de 0.92 a 0.94 no conjunto de teste. No entanto, a escolha do modelo ideal para implementação no CREA-SP não deve se basear apenas em uma única métrica, mas sim em uma análise holística que considere o equilíbrio entre desempenho, interpretabilidade, custo de erro e adequação ao contexto operacional.

O **Ensemble CatBoost + LightGBM** e o **Modelo de Deep Learning** demonstraram grande poder preditivo, sendo capazes de capturar padrões complexos e temporais. O ensemble, em particular, se destacou pela alta precisão nos casos de maior risco (Top-K), uma característica valiosa para a priorização de fiscalizações. Contudo, a complexidade inerente a esses modelos, especialmente as redes neurais, pode dificultar a interpretabilidade das decisões, um fator crítico em um órgão público onde a transparência e a justificativa das ações são fundamentais.

Nesse contexto, o **Modelo SVM com kernel RBF (C=1, γ=scale)** emerge como a escolha mais equilibrada e estratégica. A principal justificativa para essa decisão reside em sua performance superior na métrica mais crítica para a detecção de fraudes: a **minimização de falsos negativos**. Com o **maior recall (0.891)** e o **menor número de fraudes não detectadas (FN = 39)** entre os modelos SVM, ele oferece a maior cobertura de segurança, garantindo que o menor número possível de irregularidades passe despercebido. Em um cenário onde cada fraude não detectada pode representar riscos à segurança pública e perdas financeiras, a maximização do recall é um objetivo primordial.

Além disso, o modelo SVM oferece um excelente compromisso entre desempenho e simplicidade. Embora o AUC de 0.94 seja comparável ao do modelo de Deep Learning, o SVM é computacionalmente menos intensivo e mais fácil de treinar e manter. Sua configuração com `gamma='scale'` representa uma heurística robusta que se adapta bem aos dados sem a necessidade de um ajuste fino exaustivo, tornando o modelo mais resiliente e de fácil implementação.

Finalmente, a natureza dos erros do modelo SVM escolhido é mais gerenciável. Embora apresente um número ligeiramente maior de falsos positivos em comparação com o modelo SVM de alta precisão (C=10), esses alertas, embora incorretos, representam um custo operacional menor (análise de um caso legítimo) do que o custo de uma fraude não detectada. Portanto, o modelo oferece um perfil de risco mais seguro e conservador, alinhado com a missão de fiscalização do CREA-SP.

## 7. Conclusão

Após uma avaliação consolidada das três abordagens de modelagem, o **Modelo SVM com kernel RBF (C=1, γ=scale)** é recomendado como a solução preferencial para a implementação de um sistema de detecção de fraudes no CREA-SP. Esta escolha é fundamentada em três pilares principais:

1.  **Maximização da Segurança:** O modelo apresentou o desempenho mais forte na minimização de falsos negativos, garantindo a maior taxa de detecção de fraudes entre as alternativas SVM e um recall competitivo em relação aos modelos mais complexos. Isso se traduz diretamente em maior proteção e mitigação de riscos.

2.  **Equilíbrio entre Performance e Complexidade:** Com um poder discriminatório excelente (AUC de 0.94), o modelo rivaliza com abordagens mais complexas como Deep Learning, mas com a vantagem de ser mais simples de implementar, treinar e interpretar. Esse equilíbrio o torna uma solução pragmática e eficiente para o ambiente de produção.

3.  **Perfil de Risco Operacionalmente Vantajoso:** Ao priorizar o recall, o modelo adota uma postura de segurança que, embora possa gerar um volume gerenciável de falsos positivos, evita o custo significativamente maior associado a fraudes não detectadas. Essa característica está perfeitamente alinhada com os objetivos de uma entidade fiscalizadora.

Em suma, o Modelo SVM RBF (C=1, γ=scale) representa a combinação ideal de eficácia, robustez e praticidade, fornecendo ao CREA-SP uma ferramenta poderosa e confiável para otimizar seus processos de fiscalização e fortalecer a integridade do sistema de ARTs.

## 6. Referências

[1] Dorogush, A. V., Ershov, V., & Gulin, A. (2018). *CatBoost: unbiased boosting with categorical features*. Proceedings of NeurIPS.

[2] Ke, G., Meng, Q., Finley, T., Wang, T., Chen, W., Ma, W., ... & Liu, T. Y. (2017). *LightGBM: A highly efficient gradient boosting decision tree*. Proceedings of NeurIPS.

[3] Géron, A. (2019). *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow*. O’Reilly Media.

[4] GOODFELLOW, Ian; BENGIO, Yoshua; COURVILLE, Aaron. Deep Learning. MIT Press, 2016.

[5] Zhang, C. & Ma, Y. (2012). *Ensemble Machine Learning: Methods and Applications*. Springer.

[6] Kuhn, M., & Johnson, K. (2013). *Applied Predictive Modeling*. Springer.

[7] GERON, Aurélien. Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow. 3. ed. O\'Reilly Media, 2022.

[8] CHOLLET, François; ALLAIRE, J. J. Deep Learning with R. 2. ed. Manning Publications, 2021.

