# Relatório de Avaliação de Modelos SVM

## Sumário

- [Relatório de Avaliação de Modelos SVM](#relatório-de-avaliação-de-modelos-svm)
  - [Sumário](#sumário)
  - [1. Introdução](#1-introdução)
  - [2. Preparação e Pré-processamento](#2-preparação-e-pré-processamento)
  - [3. Desenvolvimento dos Modelos](#3-desenvolvimento-dos-modelos)
  - [4. Avaliação dos Modelos](#4-avaliação-dos-modelos)
    - [4.1 Resultados em Métricas Globais](#41-resultados-em-métricas-globais)
    - [4.2 Matrizes de Confusão (síntese dos erros)](#42-matrizes-de-confusão-síntese-dos-erros)
    - [4.3 AUC e Capacidade de Discriminação](#43-auc-e-capacidade-de-discriminação)
  - [5. Discussão](#5-discussão)
  - [6. Conclusão](#6-conclusão)

## 1. Introdução

Este relatório apresenta o desenvolvimento, a preparação dos dados e a avaliação de diferentes modelos Support Vector Machine (SVM) aplicados à classificação de transações financeiras como **fraudulentas** ou **legítimas**. O foco foi compreender como diferentes escolhas de hiperparâmetros afetam a capacidade do modelo de generalizar e de detectar fraudes em cenários reais.

## 2. Preparação e Pré-processamento

O pré-processamento seguiu um fluxo claro para evitar vieses e assegurar a reprodutibilidade:

1. **Tratamento de valores ausentes:** a variável `distancia_km` foi imputada pela média, evitando perda de registros e preservando a distribuição geral.
2. **Integração:** os dois datasets foram unificados em um único DataFrame, facilitando a manipulação e o versionamento.
3. **Divisão treino/teste:** utilizou-se a proporção 80/20 para avaliar os modelos em dados não vistos. Essa divisão foi realizada de forma estratificada, garantindo a manutenção do balanceamento entre fraudes e não fraudes em ambos os subconjuntos.
4. **Escalonamento:** aplicou-se o `StandardScaler`, uma vez que o SVM é sensível a magnitudes distintas. Sem a normalização, variáveis com valores absolutos maiores poderiam dominar o processo de otimização.

Os conjuntos resultantes foram armazenados em arquivos CSV para facilitar a replicação dos experimentos.

## 3. Desenvolvimento dos Modelos

Foram testadas três configurações de SVM:

- **Modelo 1:** Kernel linear, C=1  
  Um modelo mais simples, adequado para dados potencialmente separáveis de forma linear.

- **Modelo 2:** Kernel RBF, C=1, gamma='scale'  
  O kernel radial permite capturar relações não lineares. O parâmetro gamma definido como `'scale'` segue a heurística padrão do scikit-learn, considerando variância e número de features.

- **Modelo 3:** Kernel RBF, C=10, gamma=0.1  
  Essa configuração aumenta a penalização de erros (C alto) e define um gamma fixo. A expectativa era verificar se uma maior complexidade levaria a ganhos em recall, ainda que com risco de overfitting.

Todos os modelos foram treinados e salvos em arquivos `.pkl`, assegurando reuso posterior.

## 4. Avaliação dos Modelos

A performance foi avaliada em **acurácia, precisão, recall, F1-score, matriz de confusão** e **AUC**. A escolha dessas métricas não foi casual: em detecção de fraude, é crucial compreender não apenas a acurácia global, mas principalmente o equilíbrio entre **falsos positivos (FP)** e **falsos negativos (FN)**.

### 4.1 Resultados em Métricas Globais

| Modelo | Acurácia | Precisão | Recall | F1-Score |
|--------|----------|----------|--------|----------|
| Linear (C=1) | 0.866 | 0.854 | 0.883 | 0.868 |
| RBF (C=1, γ=scale) | 0.866 | 0.849 | 0.891 | 0.870 |
| RBF (C=10, γ=0.1) | 0.847 | 0.996 | 0.696 | 0.820 |

### 4.2 Matrizes de Confusão (síntese dos erros)

![SVM - Modelo 1](/assets/SVM_m1.png)

- **Modelo 1 (Linear):** FP = 54, FN = 42  

![SVM - Modelo 2](/assets/SVM_m2.png)
- **Modelo 2 (RBF, scale):** FP = 57, FN = 39  

![SVM - Modelo 3](/assets/SVM_m3.png)
- **Modelo 3 (RBF, γ=0.1):** FP = 1, FN = 109  

Percebe-se o dilema: o **Modelo 3** praticamente elimina falsos positivos, mas às custas de **109 fraudes não detectadas**, o que seria inaceitável em um ambiente real. Já o **Modelo 2** alcança o menor número de falsos negativos, o que na prática significa maior proteção contra fraudes efetivas.

### 4.3 AUC e Capacidade de Discriminação

![Curva ROC dos modelos SVM](/assets/ROC.png)

- Linear (C=1): **0.89**  
- RBF (C=1, γ=scale): **0.94**  
- RBF (C=10, γ=0.1): **0.92**

O **Modelo 2** também apresentou a maior área sob a curva ROC, reforçando sua capacidade de separar fraudes de transações legítimas em diferentes limiares de decisão.

## 5. Discussão

A análise dos três modelos indica que a escolha do kernel e da regularização afeta diretamente a natureza dos erros cometidos:

- **Modelo Linear (C=1):** apresentou desempenho consistente, com boa generalização e risco menor de overfitting. É competitivo, mas não se destacou em recall.
- **Modelo RBF (C=1, γ=scale):** obteve o melhor recall (0.891), a maior AUC (0.94) e o menor número de falsos negativos (39). Em um sistema antifraude, isso significa maior segurança, mesmo com alguns falsos alertas adicionais.
- **Modelo RBF (C=10, γ=0.1):** teve precisão quase perfeita (0.996), mas sacrificou recall, deixando muitas fraudes passarem. Esse tipo de modelo poderia ser útil apenas em cenários onde falsos positivos têm custo altíssimo (por exemplo, bloqueios automáticos em tempo real), mas não seria adequado como única barreira contra fraude.

Do ponto de vista prático, o **Modelo 2** oferece o melhor equilíbrio. Ele garante alta identificação de fraudes (minimizando prejuízos financeiros) sem comprometer tanto a experiência do usuário com excesso de falsos positivos.

## 6. Conclusão

Os experimentos mostraram que, embora todos os modelos tenham alcançado acurácia próxima de 85%, o desempenho deve ser analisado em termos de **erros críticos**. No caso da detecção de fraudes:

- **Minimizar falsos negativos** é mais relevante do que reduzir falsos positivos.  
- O **Modelo 2 (RBF, C=1, γ=scale)** foi o mais eficaz, com recall elevado, AUC superior e o menor número de fraudes não detectadas.  

Assim, ele representa a configuração mais promissora para aplicações reais em sistemas de monitoramento de transações financeiras.  
Este relatório reforça a importância de avaliar métricas além da acurácia, destacando o impacto direto das escolhas de modelagem no contexto de uso final.
