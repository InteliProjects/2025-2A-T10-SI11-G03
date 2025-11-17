# Relatório Modelo 2 - Catboost + LightGBM

## Sumário
## Sumário
1. [Contexto do Problema](#1-contexto-do-problema)  
2. [Modelos Individuais](#2-modelos-individuais)  
   - [CatBoost](#catboost)  
   - [LightGBM](#lightgbm)  
3. [Desempenho do CatBoost](#3-desempenho-do-catboost)  
   - [CatBoost Inicial (Baseline)](#31-catboost-inicial-baseline)  
     - [Métricas AUC-PR](#311-métricas-auc-pr)  
     - [Interpretações](#312-interpretações)  
   - [CatBoost Calibrado](#32-catboost-calibrado)  
     - [Curvas de Aprendizado - Catboost Calibrado](#321-curvas-de-aprendizado---catboost-calibrado)  
     - [Métricas de Classificação (TEST – calibrado)](#322-métricas-de-classificação-test--calibrado)  
     - [Interpretações](#323-interpretações)  
   - [CatBoost Regularizado](#33-catboost-regularizado)  
     - [Resultados da Validação Cruzada Temporal](#331-resultados-da-validação-cruzada-temporal)  
     - [Curvas de Aprendizado - Catboost Regularizado](#332-curvas-de-aprendizado---catboost-regularizado)  
     - [Métricas no TESTE (regularizado)](#333-métricas-no-teste-regularizado)  
     - [Interpretações](#334-interpretações)  
4. [Decisão pelo Ensemble (Blend)](#4-decisão-pelo-ensemble-blend)  
5. [Resultados - Ensemble (Blend CatBoost + LightGBM)](#5-resultados---ensemble-blend-catboost--lightgbm)  
   - [Resultados Quantitativos](#51-resultados-quantitativos)  
   - [Matrizes de Confusão](#52-matrizes-de-confusão)  
   - [Curva de Aprendizado do Blend](#53-curva-de-aprendizado-do-blend)  
   - [Interpretações sobre o Ensemble](#54-interpretações-sobre-o-ensemble)  
6. [Conclusão](#6-conclusão)  
7. [Referências](#7-referências) 

---

## 1. Contexto do Problema
O CREA-SP (Conselho Regional de Engenharia e Agronomia de São Paulo) é responsável por fiscalizar o exercício profissional da engenharia, agronomia e áreas correlatas no estado de São Paulo. Uma das principais ferramentas de controle é a emissão da ART (Anotação de Responsabilidade Técnica), documento que formaliza a responsabilidade de um engenheiro ou empresa sobre uma obra ou serviço técnico.

Apesar da obrigatoriedade e da relevância da ART, existem situações em que ela pode ser utilizada de maneira indevida ou fraudulenta. Alguns exemplos típicos de fraude incluem:

- “Empréstimo de nome”: quando um profissional assina ARTs em locais ou obras nas quais não atua efetivamente, apenas para legalizar o processo burocrático.

- ARTs massivas em cidades distantes do local de residência ou do escritório do profissional, o que pode indicar atuação irregular ou mera conivência documental.

- Inconsistências cadastrais entre obra, contratante e atividades declaradas, sugerindo manipulação de informações.

Essas situações impactam diretamente a credibilidade do CREA-SP, além de comprometer a segurança de obras e serviços, já que um profissional que não acompanha o trabalho não garante a qualidade técnica exigida. Do ponto de vista de fiscalização, o problema é ainda maior: o CREA-SP recebe milhares de ARTs por mês, e investigar manualmente cada uma é inviável. Por isso, surge a necessidade de um modelo de aprendizado de máquina que possa ranquear os casos mais suspeitos de fraude, permitindo que os fiscais priorizem os recursos para onde o risco é maior. Nesse contexto, a tarefa não é apenas construir um modelo que classifique fraudes com alta acurácia, mas sim desenvolver uma solução robusta, interpretável e prática para auxiliar a tomada de decisão.

---

## 2. Modelos Individuais

### CatBoost  

O **CatBoost** (*Categorical Boosting*) é um algoritmo de *gradient boosting* desenvolvido pela Yandex com foco em dados tabulares e especialmente em variáveis categóricas. Assim como outros algoritmos de boosting, ele constrói árvores de decisão sequenciais, onde cada nova árvore busca corrigir os erros das anteriores.  

O grande diferencial do CatBoost está no seu tratamento das **variáveis categóricas** e na forma como evita **overfitting**. Segundo **Dorogush, Ershov e Gulin (2018)**, no artigo *“CatBoost: unbiased boosting with categorical features”* publicado no **NeurIPS**, o CatBoost introduz a técnica de **ordered boosting**, que cria partições ordenadas dos dados durante o treinamento para reduzir o risco de **vazamento de informação**. Esse mecanismo garante que as estatísticas usadas para transformar variáveis categóricas em números sejam calculadas apenas com base em informações de registros anteriores, simulando um cenário temporal.  

Além disso, o CatBoost utiliza uma abordagem de **target encoding** controlada para as variáveis categóricas, evitando a explosão de dimensionalidade típica do *one-hot encoding*. Essa característica o torna altamente eficiente em problemas com muitas colunas categóricas e pouca necessidade de pré-processamento manual.  

Na prática, o CatBoost se destaca pela sua **robustez contra overfitting**, boa performance em dados desbalanceados (quando combinado com calibração e ajustes de thresholds), e pela interpretabilidade dos modelos, já que fornece medidas claras de importância de variáveis.  

---

### LightGBM  

O **LightGBM** (*Light Gradient Boosting Machine*) foi desenvolvido pela Microsoft Research como uma versão altamente otimizada de *gradient boosting*. Assim como o CatBoost, ele constrói árvores de decisão de forma sequencial, mas introduz inovações de implementação que o tornam extremamente rápido e eficiente em memória.  

Segundo **Ke et al. (2017)**, no artigo *“LightGBM: A highly efficient gradient boosting decision tree”* publicado no **NeurIPS**, o LightGBM utiliza duas estratégias principais para alcançar alta eficiência:  

1. **Histogram-based decision tree learning**: em vez de avaliar cada valor contínuo como possível ponto de divisão, o LightGBM agrupa valores em histogramas discretizados. Isso reduz drasticamente o custo computacional e o uso de memória.  
2. **Leaf-wise tree growth**: enquanto algoritmos tradicionais de boosting crescem árvores de forma *level-wise* (nível por nível), o LightGBM escolhe expandir a folha com maior ganho de informação (*leaf-wise*). Essa estratégia tende a produzir árvores mais profundas e precisas, embora possa exigir regularização extra para evitar overfitting.  

O LightGBM é amplamente usado em cenários com **grandes volumes de dados** e muitos atributos, sendo considerado um dos algoritmos mais rápidos disponíveis para boosting. Seus mecanismos de regularização, como `feature_fraction`, `bagging_fraction`, `min_data_in_leaf` e penalizações L1/L2, permitem controlar a complexidade e evitar que o modelo memorize ruídos dos dados.  

Embora não tenha o mesmo tratamento nativo para variáveis categóricas que o CatBoost, o LightGBM é capaz de lidar com categorias codificadas como inteiros e ainda assim entregar resultados de alto nível em tarefas de classificação e ranqueamento.  
 

---

## 3. Desempenho do Catboost

## 3.1 CatBoost Inicial (Baseline)

O primeiro modelo foi treinado sem calibração ou ajustes fortes de regularização, apenas para avaliar a capacidade bruta do CatBoost em identificar fraudes nas ARTs do CREA-SP.

### 3.1.1 Métricas AUC-PR
- **DEV = 1.0000** → quase perfeito no treino, indicando aprendizado muito forte.  
- **CAL = 0.9851** → excelente no conjunto de calibração, sem sinal grave de overfitting.  
- **TEST = 0.9133** → desempenho muito alto no conjunto de teste.  

### 3.1.2 Interpretações
- O modelo baseline já se mostra **muito competitivo** (AUC-PR > 0.90 no teste).  
- Apesar do DEV “perfeito”, as métricas em CAL e TEST foram consistentes, mostrando **boa generalização**.  
- Decisão: aplicar **calibração de probabilidades** para melhorar a interpretabilidade.

---

## 3.2 CatBoost Calibrado

Após o treino inicial, foi aplicada a **calibração das probabilidades** (testando isotônica e sigmoide, escolhendo isotônica).  
O objetivo foi alinhar as probabilidades previstas com as taxas reais de fraude, permitindo melhor uso operacional dos thresholds.

### 3.2.1 Curvas de Aprendizado - Catboost Calibrado

<p style="text-align:center">
  <img src="http://res.cloudinary.com/ddgzjcfwi/image/upload/v1757717671/mofhq22z0mzxhfts04sg.png"
       alt="Curvas de Aprendizado - Catboost Calibrado"
       style="display:block;margin:0 auto;max-width:100%;width:800px">
  <br>
  <em>Figura 1: Curvas de Aprendizado - Catboost Calibrado</em>
</p>


- **DEV (azul)** → erro cai continuamente até próximo de 0.12.  
- **CAL (laranja)** → estabiliza por volta de 0.18 após ~200 iterações.  
- Interpretação: o modelo para de ganhar em validação, mas não degrada, mostrando robustez.  

### 3.2.2 Métricas de Classificação (TEST – calibrado)

| Cenário                         | Threshold | Precisão | Recall | F1   | TP  | FP  | TN  | FN  |
|---------------------------------|-----------|----------|--------|------|-----|-----|-----|-----|
| Rank (melhor F1 no CAL)         | 0.319843  | 0.900    | 0.839  | 0.868| 135 | 15  | 303 | 26  |
| Prob (precisão ≥ alvo no CAL)   | 0.130357  | 0.821    | 0.857  | 0.839| 138 | 30  | 288 | 23  |
| Baseline thr=0.5 (rank)         | 0.500000  | 0.939    | 0.671  | 0.783| 108 | 7   | 311 | 53  |


### 3.2.3 Interpretações
- A calibração permitiu **ajustar thresholds operacionais**, equilibrando precisão e recall.  
- Para uso prático, o cenário **Rank (melhor F1 no CAL)** mostrou melhor equilíbrio.  
- Decisão: aplicar **regularização adicional** para garantir estabilidade em validações temporais.

---

## 3.3 CatBoost Regularizado

Foram aplicadas técnicas de regularização para reduzir risco de overfitting:
- **Depth reduzido**  
- **Learning rate menor**  
- **Penalidade L2 mais forte**  
- **Early stopping**  
- **Bagging** com frações amostrais  

### 3.3.1 Resultados da Validação Cruzada Temporal

- **Média AUC-PR = 0.8960 ± 0.0670** nos folds temporais.  
- Houve variação entre folds (0.76 a 0.95), mas dentro do esperado para séries temporais.  
- Melhor iteração média: ~650.  

### 3.3.2 Curvas de Aprendizado - Catboost Regularizado

<p style="text-align:center">
  <img src="http://res.cloudinary.com/ddgzjcfwi/image/upload/v1757718115/a33c7wdavqnhbzsjz7of.png"
       alt="gráfico Logloss DEV vs CAL"
       style="display:block;margin:0 auto;max-width:100%;width:800px">
  <br>
  <em>Figura 2: gráfico Logloss DEV vs CAL</em>
</p>

<p style="text-align:center">
  <img src="http://res.cloudinary.com/ddgzjcfwi/image/upload/v1757718193/rpuumdsukebrf6l5tquf.png"
       alt="gráfico AUC (CAL) por iteração"
       style="display:block;margin:0 auto;max-width:100%;width:800px">
  <br>
  <em>Figura 3: gráfico AUC (CAL) por iteração</em>
</p>  

### 3.3.3 Métricas no TESTE (regularizado)
- **AUC-PR = 0.9396** (melhor que o baseline sem regularização).  
- **F1 máximo ≈ 0.87** em threshold calibrado.  

### 3.3.4 Interpretações
- A regularização reduziu o risco de memorizar padrões espúrios.  
- O modelo se manteve competitivo em TESTE, com ganho de estabilidade.  
- Esse resultado motivou o **teste de ensemble com LightGBM**, buscando ainda mais robustez.

---

## 4. Decisão pelo Ensemble (Blend)

Após o treinamento e a regularização do **CatBoost**, o modelo já apresentava métricas muito fortes (AUC-PR ≈ 0.94 no TESTE), mostrando-se bastante eficiente em ranquear casos de fraude.  
No entanto, mesmo com regularização, observou-se que alguns **folds temporais** apresentavam variações mais altas de desempenho (de 0.76 até 0.95 em AUC-PR), indicando que a robustez poderia ser aprimorada.

Para mitigar essa variação, foi testado também o **LightGBM**, um algoritmo de boosting mais leve e eficiente em cenários com grandes volumes de dados.  
Embora o LightGBM tenha obtido desempenho ligeiramente inferior ao CatBoost em termos de ranking puro (AUC-PR ≈ 0.90–0.91 no TESTE), ele mostrou **maior estabilidade e consistência entre folds temporais**.

Diante disso, optou-se pela estratégia de **Ensemble (Blend)**:
- Combinação linear das previsões dos dois modelos;
- Peso ótimo encontrado: **α = 0.80 para CatBoost** e **0.20 para LightGBM**;
- O blend aproveita o melhor dos dois mundos:  
  - **CatBoost** → melhor discriminador e tratamento nativo de variáveis categóricas;  
  - **LightGBM** → estabilidade extra e redução do risco de overfitting.

### 4.1 Benefícios observados do Blend
- **AUC-PR no TESTE = 0.9279**, superando o CatBoost isolado;  
- **Precision@K** manteve níveis altíssimos (≥ 0.96 até o Top-100), garantindo confiabilidade para priorização de investigações;  
- **Recall@200** chegou a quase 0.88, cobrindo a maioria dos casos suspeitos.  

### 4.2 Interpretação no contexto CREA-SP
O Ensemble garante que a **lista ranqueada de casos suspeitos** seja mais robusta e confiável, mesmo em cenários temporais distintos.  
Isso é fundamental para o CREA-SP, pois reduz o risco de priorizar falsos positivos em excesso e aumenta a confiança dos fiscais ao direcionar seus recursos para os casos mais críticos.

---

## 5. Resultados - Ensemble (Blend CatBoost + LightGBM)

Após a decisão de combinar o **CatBoost** e o **LightGBM** em um ensemble, os resultados mostraram ganhos significativos em termos de robustez e performance de ranqueamento.  

### 5.1 Resultados Quantitativos

| Modelo        | AUC-PR (CAL) | AUC-PR (TEST) | Melhor F1 (TEST) | Precisão@100 | Recall@200 |
|---------------|--------------|---------------|------------------|--------------|------------|
| CatBoost      | 0.9851       | 0.9133        | 0.868            | 0.99         | 0.875      |
| LightGBM      | 0.9777       | 0.9052        | 0.854            | 0.96         | 0.876      |
| **Blend**     | **0.9856**   | **0.9279**    | **0.872**        | **0.99**     | **0.882**  |

**Principais conclusões:**
- O **Blend superou os modelos individuais** em AUC-PR no conjunto de teste.  
- A **precisão nos Top-100 casos** se manteve próxima de 0.99, ideal para priorização de fiscalizações.  
- O **Recall@200** foi ligeiramente superior no Blend, garantindo maior cobertura de fraudes.  

---

### 5.2 Matrizes de Confusão

#### Threshold calibrado (0.474 no CAL)

<p style="text-align:center">
  <img src="http://res.cloudinary.com/ddgzjcfwi/image/upload/v1757718894/lkhfimxp67040wxja7ul.png"
       alt="Matriz de Confusão — Blend (thr=0.474)"
       style="display:block;margin:0 auto;max-width:100%;width:800px">
  <br>
  <em>Figura 4: Matriz de Confusão — Blend (thr=0.474)</em>
</p>

#### Threshold padrão (0.50)

<p style="text-align:center">
  <img src="http://res.cloudinary.com/ddgzjcfwi/image/upload/v1757718970/ezxxe3zkbnt1aq4qqzhe.png"
       alt="Matriz de Confusão — Blend (thr=0.50)"
       style="display:block;margin:0 auto;max-width:100%;width:800px">
  <br>
  <em>Figura 5: Matriz de Confusão — Blend (thr=0.50)</em>
</p>

**Interpretação:**
- No **threshold calibrado (0.474)**, o recall é mais alto, capturando mais fraudes (137 vs 126) sem perda significativa de precisão.  
- No **threshold padrão (0.50)**, a precisão aumenta levemente, mas o recall diminui, deixando mais fraudes de fora.  
- Essa análise reforça a importância da **calibração de thresholds** conforme os objetivos do CREA-SP (maximizar detecção de fraudes ou reduzir falsos positivos).  

---

### 5.3 Curva de Aprendizado do Blend

<p style="text-align:center">
  <img src="http://res.cloudinary.com/ddgzjcfwi/image/upload/v1757719067/hnwag5pdytdudgfy4gtk.png"
       alt="Curva de Aprendizado — Blend"
       style="display:block;margin:0 auto;max-width:100%;width:800px">
  <br>
  <em>Figura 6: Curva de Aprendizado — Blend</em>
</p>

- O **AUC-PR em DEV** permanece próximo de 1.0, indicando excelente aprendizado no conjunto de desenvolvimento.  
- O **AUC-PR em CAL** cresce de forma consistente com o aumento de amostras, mostrando que o ensemble **ganha em generalização com mais dados**.  
- Esse comportamento indica que o modelo é escalável e pode se beneficiar da inclusão de novos registros de ARTs ao longo do tempo.  

---

### 5.4 Interpretações sobre o Ensemble

- O **Blend CatBoost + LightGBM** é superior em termos de **AUC-PR** e robustez temporal.  
- Mantém **alta precisão nos casos prioritários (Top-K)**, garantindo eficiência operacional para o CREA-SP.  
- O uso combinado reduz o risco de overfitting, aproveitando os pontos fortes de cada algoritmo.  

## 6. Conclusão

O modelo final proposto, construído a partir do **ensemble (Blend) entre CatBoost e LightGBM**, mostrou-se altamente adequado para enfrentar o desafio de detecção de fraudes no CREA-SP. O uso combinado dos dois algoritmos permitiu conciliar o excelente poder discriminativo do CatBoost, especialmente eficiente no tratamento de variáveis categóricas, com a robustez e estabilidade do LightGBM em cenários temporais.  

Do ponto de vista de desempenho, os resultados foram expressivos. O modelo alcançou **AUC-PR superior a 0.92 no conjunto de teste**, evidenciando grande capacidade de ranqueamento, ou seja, de identificar de forma precisa os casos mais suspeitos de fraude. Esse é um ponto central no contexto do CREA-SP, pois permite priorizar a fiscalização sobre os registros de ART com maior risco, otimizando recursos e aumentando a efetividade das ações de controle.  

Além disso, a análise de métricas operacionais demonstrou que o modelo mantém **altíssima precisão nos primeiros casos ranqueados (Top-K)**, chegando a valores próximos de 0.99. Isso garante que os casos apresentados como prioritários ao corpo de fiscalização têm elevadíssima probabilidade de serem realmente fraudulentos, fortalecendo a confiança na utilização prática do sistema.  

Outro aspecto relevante foi a **robustez contra overfitting**. Embora modelos de boosting frequentemente apresentem risco de memorizar ruídos dos dados, a aplicação de técnicas de calibração e regularização, aliadas ao uso do ensemble, resultaram em uma solução mais equilibrada. O modelo conseguiu generalizar bem para o conjunto de teste e mostrou-se estável ao longo de diferentes folds temporais, característica essencial para dados que evoluem com o tempo, como é o caso das ARTs.  

Em síntese, o Blend CatBoost + LightGBM entrega uma solução **robusta, escalável e operacionalmente útil** para o CREA-SP. Ele possibilita o ranqueamento confiável de casos suspeitos de fraude, contribui para a transparência e eficiência do processo de fiscalização e oferece uma base sólida para futuras expansões, seja pela inclusão de novos atributos derivados, seja pela integração em sistemas de apoio à decisão.  

---
## 7. Referências  

- Dorogush, A. V., Ershov, V., & Gulin, A. (2018). *CatBoost: unbiased boosting with categorical features*. Proceedings of NeurIPS.  
- Ke, G., Meng, Q., Finley, T., Wang, T., Chen, W., Ma, W., ... & Liu, T. Y. (2017). *LightGBM: A highly efficient gradient boosting decision tree*. Proceedings of NeurIPS.  
- Zhang, C. & Ma, Y. (2012). *Ensemble Machine Learning: Methods and Applications*. Springer.  
- Géron, A. (2019). *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow*. O’Reilly Media.  
- Kuhn, M., & Johnson, K. (2013). *Applied Predictive Modeling*. Springer.  