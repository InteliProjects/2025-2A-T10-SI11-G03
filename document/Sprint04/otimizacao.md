# Relatório Técnico de Otimização de Modelo de Rede Neural para Detecção de Fraude em Anotações de Responsabilidade Técnica (ARTs)

## 1. Introdução e Contextualização do Projeto

Este relatório técnico detalha o processo de otimização de uma rede neural profunda (DNN) desenvolvida para a classificação binária de risco de **fraude em Anotações de Responsabilidade Técnica (ARTs)**. O objetivo primário é construir um modelo que não apenas apresente alta acurácia, mas que demonstre eficácia na identificação da classe minoritária (fraude, aqui representada por ARTs com *status* `ANULADA`).

O desenvolvimento do modelo se baseou em um *pipeline* robusto de engenharia de *features*, incluindo a transformação de variáveis categóricas via One-Hot Encoding e o escalonamento numérico por **StandardScaler**, etapa crucial para a convergência eficiente de redes neurais. Dado o contexto de detecção de anomalias, onde o custo de um Falso Negativo (deixar passar uma fraude) é elevado, a estratégia de otimização foi explicitamente direcionada para a maximização do **F1-Score**.

## 2. Estratégia de Otimização e Metodologia

A otimização dos hiperparâmetros da Rede Neural Artificial (RNA) foi conduzida por meio da técnica de **Grid Search** (Busca em Grade). Esta escolha metodológica permitiu a avaliação exaustiva de todas as combinações em uma grade pré-definida, garantindo que o ponto ótimo dentro do espaço de busca delimitado fosse identificado. A busca foi executada com **Cross-Validation (CV) de 3 *folds***, proporcionando uma estimativa mais estável da performance do modelo para cada combinação.

### 2.1. Arquitetura Base do Modelo

A rede neural utilizada é uma arquitetura sequencial simples com uma única camada oculta. Sua estrutura é composta por:
1.  **Camada Densa Oculta:** `Dense` com ativação ReLU.
2.  **Camada de Regularização:** `Dropout` para mitigar o *overfitting*.
3.  **Camada de Saída:** `Dense` com ativação Sigmoid para classificação binária.
4.  **Função de Perda:** `binary_crossentropy`.

### 2.2. Hiperparâmetros Testados

A tabela a seguir lista os hiperparâmetros do Keras e os parâmetros do treinamento (*fit*) explorados no Grid Search:

| Hiperparâmetro | Parâmetro Keras/Treino | Valores Testados (Grade) |
| :--- | :--- | :--- |
| **Neurônios** | `model__neurons` | `32, 64` |
| **Taxa de Dropout** | `model__dropout_rate` | `0.3, 0.5` |
| **Otimizador** | `model__optimizer` | `'adam', 'rmsprop'` |
| **Tamanho do Lote** | `batch_size` | `32, 64` |
| **Épocas de Treinamento** | `epochs` | `20, 30` |

## 3. Análise de Impacto das Variações de Hiperparâmetros

O Grid Search explorou um total de $2^5 = 32$ combinações de parâmetros. A análise dos resultados intermediários (avaliados pelo `mean_test_score` do F1) permite extrair *insights* específicos sobre a dinâmica do modelo:

| Ranking | F1-Score Médio | Dropout | Neurônios | Otimizador | Batch Size | Epochs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1º | **0.8663** | 0.3 | **64** | **rmsprop** | 32 | **30** |
| 2º | 0.8650 | 0.5 | 32 | rmsprop | 32 | 30 |
| 3º | 0.8637 | 0.3 | 64 | adam | 32 | 30 |

### Discussão Específica dos Hiperparâmetros:

* **Impacto dos Neurônios (Capacidade do Modelo):** O modelo com **64 neurônios** na camada oculta tendeu a superar a versão com 32 neurônios, sugerindo que o aumento da capacidade de representação da rede foi necessário para capturar as complexidades inerentes ao padrão de fraude, que se manifesta em 95 *features* após o *encoding*.
* **Impacto do Otimizador:** O otimizador **RMSprop** demonstrou ser marginalmente superior ao Adam nas melhores iterações. Este pode ter se adaptado melhor ao cenário de *features* esparsas geradas pelo One-Hot Encoding das colunas categóricas.

* **Impacto de Épocas e Batch Size:** As combinações mais bem-sucedidas ocorreram com **30 épocas**. O aumento forneceu tempo de treinamento adicional que permitiu ao modelo convergir para um mínimo de perda mais profundo. O *batch size* de **32** (o menor testado) foi predominante nos resultados de topo, indicando que lotes menores ajudaram o modelo a evitar mínimos locais e a obter uma otimização mais refinada.
  
* **Impacto do Dropout:** A taxa de `Dropout` de **0.3** foi encontrada na combinação campeã. Isso indica que uma regularização moderada foi suficiente para balancear a capacidade de generalização sem sacrificar demasiadamente a capacidade de aprendizado do modelo de 64 neurônios.

## 4. Modelo Otimizado e Justificativa dos Hiperparâmetros Finais

A combinação de hiperparâmetros que atingiu o maior **F1-Score médio de 0.8663** durante a validação cruzada foi selecionada como a configuração final do modelo:

| Hiperparâmetro | Valor Final |
| :--- | :--- |
| **Neurônios** | 64 |
| **Taxa de Dropout** | 0.3 |
| **Otimizador** | 'rmsprop' |
| **Batch Size** | 32 |
| **Épocas** | 30 |

## 5. Avaliação de Desempenho

O modelo otimizado foi avaliado no conjunto de teste. O desempenho do modelo demonstrou as seguintes métricas (baseadas na previsão com os melhores parâmetros):

O **F1-Score de 0.8682** e o **AUC de 0.94** confirmam a eficiência da otimização. O alto valor de Recall indica que o modelo é altamente eficaz em identificar casos de fraude (87.57% das fraudes reais são corretamente sinalizadas), o que é um resultado de grande valor operacional para a detecção de anomalias.


## 6. Conclusão
   
O processo de otimização via Grid Search demonstrou ser eficiente, fornecendo insights concretos sobre a relação entre a complexidade do modelo e seu desempenho. A escolha dos parâmetros finais — 64 neurônios e RMSprop em 30 épocas com batch size 32 — resultou em um modelo robusto. A clareza na análise reside na justificativa de que um aumento na capacidade da rede (64 neurônios) exigiu uma regularização sutil (Dropout 0.3) e um método de otimização adaptativo (RMSprop) para convergir eficazmente.

