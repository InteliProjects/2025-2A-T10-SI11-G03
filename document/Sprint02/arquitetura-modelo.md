## Arquitetura do Modelo de Rede Neural

## Diagrama do Modelo
<p align="center">
Arquitetura do Modelo de Rede Neural 
<br>
<img src="https://res.cloudinary.com/davpvmkhd/image/upload/v1756508343/arquitetura_mh60wn.webp" alt="Diagrama">  
<br>
Fonte: Autoria própria
</p>


### 1. Visão Geral da Arquitetura

A arquitetura da rede neural proposta para a detecção de fraudes em Anotações de Responsabilidade Técnica (ARTs) é uma rede neural densa (Fully Connected Network), projetada para lidar com dados tabulares pré-processados. A escolha de uma arquitetura densa é justificada pela natureza dos dados de entrada, que, após as etapas de engenharia de features e vetorização, se apresentam como um vetor numérico de alta dimensionalidade. Diferentemente de dados como imagens ou sequências temporais, que se beneficiam de camadas convolucionais ou recorrentes, respectivamente, dados tabulares geralmente são bem modelados por camadas densas que podem aprender relações complexas entre as features.

O modelo é composto por uma sequência de camadas densas, intercaladas com camadas de Dropout e utilizando funções de ativação ReLU nas camadas ocultas e Sigmoid na camada de saída. Esta configuração é um padrão eficaz para problemas de classificação binária, onde a saída final representa uma probabilidade.

### 2. Camadas da Rede Neural

#### 2.1. Camada de Entrada (Input Layer)

A camada de entrada da rede neural é a porta de entrada para todos os dados pré-processados que o modelo utilizará para fazer suas previsões. No contexto deste problema de detecção de fraudes em ARTs, a camada de entrada é crucial porque ela recebe um vetor de alta dimensionalidade que é o resultado de um processo complexo de engenharia de features e vetorização. Esta camada não possui neurônios no sentido tradicional de processamento, mas sim serve como um placeholder para os dados de entrada, que são então passados para a primeira camada oculta.

Representação Detalhada dos Dados de Entrada:

O vetor de entrada para a rede neural é uma concatenação de diferentes tipos de features, cada uma processada de forma específica para ser compreendida pelo modelo:

•
Features Categóricas (One-Hot Encoded): As variáveis categóricas originais (como TIPO_ART, UNIDADE_GRE_PROF, UNIDADE_GRE_OBRA, TITULO_PRINCIPAL, ATIVIDADES e OBRA_SERV) são transformadas utilizando One-Hot Encoding. Isso significa que cada categoria única dentro de uma feature é convertida em uma nova coluna binária (0 ou 1). Por exemplo, se a feature TIPO_ART tiver 5 categorias distintas, ela resultará em 5 novas colunas no vetor de entrada. Esta abordagem é fundamental para evitar que o modelo infira uma ordem ou relação numérica entre categorias que não existe na realidade, tratando cada categoria como uma entidade independente. O resultado é um conjunto de colunas esparsas, onde a maioria dos valores é zero, e apenas um valor é um para cada observação em relação a uma feature categórica específica.

•
Feature Numérica (Distância Normalizada): A feature distancia_km é uma variável numérica contínua que representa a distância geográfica. Para garantir que esta feature contribua de forma equilibrada para o aprendizado do modelo e não domine as outras features devido à sua escala, ela é normalizada para um intervalo entre 0 e 1. Além disso, foi aplicada uma lógica específica onde distâncias iguais ou superiores a 150 km são mapeadas para o valor máximo de 1. Esta transformação reflete a hipótese de que distâncias muito grandes podem ser um indicador mais forte de potencial fraude, independentemente do seu valor exato acima de um certo limiar. A normalização é vital para a estabilidade e eficiência do treinamento da rede neural.

•
Feature Textual (Processada por PLN): A coluna OBSERVACAO_ART, que contém dados textuais, é processada através de um pipeline de Processamento de Linguagem Natural (PLN). Este pipeline envolve:

1.
Limpeza: Remoção de caracteres especiais, conversão para minúsculas e eliminação de stopwords (palavras comuns sem grande valor semântico).

2.
Vetorização TF-IDF: A aplicação do TF-IDF (Term Frequency-Inverse Document Frequency) converte o texto em uma representação numérica, quantificando a importância de cada palavra no contexto do documento e do corpus total. Para gerenciar a dimensionalidade, foram selecionadas as 50 features TF-IDF mais relevantes.

3.
Redução de Dimensionalidade: Para simplificar ainda mais a entrada textual, as 50 features TF-IDF são agregadas em uma única feature, calculada como a "força média" do texto (a média dos valores TF-IDF). Embora esta seja uma simplificação que pode perder nuances, ela fornece uma representação numérica compacta da informação textual para o modelo. Em futuras iterações, a exploração de embeddings de texto mais sofisticados poderia capturar um contexto semântico mais rico.



O diagrama ilustra a camada de entrada como um conjunto de muitos neurônios (ou nós), representando a alta dimensionalidade resultante da concatenação de todas essas features pré-processadas. Cada um desses nós de entrada corresponde a uma feature específica no vetor de dados, e todos eles são conectados à primeira camada oculta da rede, transmitindo as informações para o processamento subsequente.

"força média" do texto. Embora essa simplificação possa perder nuances, ela fornece uma representação numérica para o texto.

#### 2.2. Camadas Ocultas (Hidden Layers)

O modelo utiliza três camadas densas ocultas, com as seguintes configurações:

•
Primeira Camada Oculta: Dense(128, activation='relu')

•
Número de Neurônios (128): Um número relativamente grande de neurônios para a primeira camada permite que a rede capture padrões complexos e de alta ordem a partir do vetor de entrada de alta dimensionalidade. É comum que as primeiras camadas tenham mais neurônios para aprender representações ricas dos dados.

•
Função de Ativação (ReLU - Rectified Linear Unit): A função ReLU (f(x) = max(0, x)) é amplamente utilizada em redes neurais profundas devido à sua simplicidade computacional e eficácia em mitigar o problema do gradiente evanescente (vanishing gradient problem), permitindo que a rede aprenda mais rapidamente e com maior estabilidade. Ela introduz não-linearidade no modelo, o que é essencial para aprender relações complexas nos dados.



•
Camada de Dropout (0.3): Dropout(0.3)

•
Taxa de Dropout (0.3): O Dropout é uma técnica de regularização que desativa aleatoriamente uma fração dos neurônios (neste caso, 30%) durante o treinamento. Isso impede que os neurônios se tornem excessivamente dependentes uns dos outros, forçando a rede a aprender representações mais robustas e generalizáveis. É uma ferramenta eficaz para combater o overfitting, especialmente em modelos com muitos parâmetros ou em conjuntos de dados com tamanho limitado.



•
Segunda Camada Oculta: Dense(64, activation='relu')

•
Número de Neurônios (64): A redução no número de neurônios nesta camada (de 128 para 64) é uma prática comum que permite à rede aprender representações mais abstratas e compactas dos dados. À medida que a informação flui através da rede, as camadas mais profundas tendem a focar em características de nível superior.

•
Função de Ativação (ReLU): Mantém a não-linearidade e a eficiência de aprendizado.



•
Camada de Dropout (0.2): Dropout(0.2)

•
Taxa de Dropout (0.2): Uma taxa de dropout ligeiramente menor (20%) é aplicada aqui. A aplicação de dropout em múltiplas camadas ajuda a reforçar a regularização e a prevenir o overfitting em diferentes níveis de abstração da rede.



•
Terceira Camada Oculta: Dense(32, activation='relu')

•
Número de Neurônios (32): Uma nova redução no número de neurônios (para 32) continua o processo de extração de características de alto nível e compressão da informação. Esta camada final antes da saída foca nas representações mais discriminativas para o problema de classificação.

•
Função de Ativação (ReLU): Continua a fornecer a não-linearidade necessária.



#### 2.3. Camada de Saída (Output Layer)

•
Camada de Saída: Dense(1, activation='sigmoid')

•
Número de Neurônios (1): Para um problema de classificação binária (fraude vs. não fraude), um único neurônio na camada de saída é suficiente. A saída deste neurônio representará a probabilidade de a ART ser fraudulenta.

•
Função de Ativação (Sigmoid): A função Sigmoid (f(x) = 1 / (1 + e^(-x))) é a escolha padrão para problemas de classificação binária. Ela comprime a saída do neurônio para um valor entre 0 e 1, que pode ser interpretado diretamente como uma probabilidade. Um valor próximo de 1 indica alta probabilidade de fraude, enquanto um valor próximo de 0 indica baixa probabilidade.



### 3. Justificativa da Arquitetura para Detecção de Fraudes

A escolha desta arquitetura de rede neural densa é altamente adequada para o problema de detecção de fraudes em ARTs, considerando as características dos dados e os objetivos do modelo:

•
Natureza dos Dados Tabulares: Após o pré-processamento, os dados se tornam um vetor numérico de alta dimensionalidade. Redes densas são eficazes em aprender padrões e relações complexas dentro desses vetores, sem a necessidade de estruturas espaciais ou temporais específicas que seriam exigidas por CNNs ou RNNs.

•
Captura de Relações Não-Lineares: A detecção de fraude é inerentemente um problema não-linear. As relações entre as diversas features (categóricas, numéricas, textuais) que indicam fraude provavelmente não são lineares. As camadas densas com ativação ReLU permitem que o modelo aprenda e represente essas relações complexas e não-lineares, o que é crucial para identificar padrões sutis de fraude.

•
Mitigação de Overfitting (Dropout): Em problemas de detecção de fraude, onde a classe minoritária (fraude) pode ser rara, o overfitting é uma preocupação significativa. O Dropout é uma técnica robusta para regularização, garantindo que o modelo generalize bem para dados não vistos e não memorize apenas os exemplos de treinamento. Isso é vital para a aplicabilidade do modelo em cenários reais, onde novas formas de fraude podem surgir.

•
Saída Probabilística (Sigmoid): A saída probabilística da camada Sigmoid é extremamente importante para a detecção de fraudes. Em vez de uma simples classificação binária (fraude/não fraude), o modelo fornece uma pontuação de risco. Isso permite que os analistas de fraude definam limiares de decisão flexíveis com base no apetite a risco da organização, priorizem casos para investigação manual e compreendam a confiança do modelo em suas previsões. Por exemplo, casos com probabilidade de fraude de 90% podem ser tratados com mais urgência do que casos com 55%.

•
Escalabilidade e Flexibilidade: A arquitetura densa é relativamente flexível e escalável. O número de camadas e neurônios pode ser ajustado conforme a complexidade dos dados e a disponibilidade de recursos computacionais. A modularidade das camadas permite experimentação e otimização futuras.

•
Tratamento de Dados Desbalanceados: Embora a arquitetura em si não trate diretamente o desbalanceamento de classes, a combinação com técnicas como o cálculo de pesos de classe (compute_class_weight) durante o treinamento (conforme descrito no notebook) garante que o modelo dê a devida atenção à classe minoritária (fraude), evitando que ela seja negligenciada devido à sua baixa representatividade.

Em resumo, a arquitetura de rede neural densa com camadas ReLU e Dropout, culminando em uma saída Sigmoid, é uma escolha sólida e justificada para o problema de detecção de fraudes em ARTs. Ela é capaz de aprender relações complexas em dados tabulares de alta dimensionalidade, mitigar o overfitting e fornecer saídas probabilísticas que são essenciais para a tomada de decisão em um contexto de detecção de fraude.

### 4. Preparação de Dados para o Modelo de Detecção de Fraudes

A qualidade e o formato dos dados de entrada são cruciais para o desempenho de qualquer modelo de machine learning, especialmente redes neurais. Para o problema de detecção de fraudes em ARTs, um processo rigoroso de pré-processamento foi implementado para transformar os dados brutos em um formato adequado para a rede neural. Este processo garante que o modelo receba informações padronizadas, numéricas e relevantes, minimizando ruídos e otimizando o aprendizado.

#### 4.1. Carregamento e Combinação de Dados

Inicialmente, os dados são carregados de dois arquivos CSV distintos: dados_analise.csv (contendo informações gerais sobre as ARTs) e art_distancias.csv (com a distância geográfica associada a cada ART). A combinação desses dois conjuntos de dados em um único DataFrame (df) é realizada através da coluna comum NR_ART. Esta etapa é fundamental para consolidar todas as informações pertinentes a cada ART em uma única estrutura, permitindo que o modelo considere a interrelação entre diferentes tipos de dados ao identificar padrões de fraude.

#### 4.2. Seleção e Limpeza de Features

Nem todas as colunas presentes no DataFrame original são diretamente úteis ou relevantes para o modelo de rede neural. Algumas colunas, como identificadores (CREASP, NR_ART), datas (DT_REGISTRO_ART, DT_STATUS_ART), status final (STATUS_ART, MOTIVO_BAIXA) ou informações geográficas já processadas, podem introduzir redundância ou ruído. A remoção dessas colunas (df.drop(...)) simplifica o conjunto de dados, direcionando o foco do modelo para as características com maior poder preditivo em relação à fraude. A coluna alvo, Fraude, que inicialmente contém valores textuais ("sim", "não"), é convertida para um formato numérico binário (1 para fraude, 0 para não fraude) utilizando o método map. Esta conversão é essencial, pois redes neurais operam com entradas numéricas.

#### 4.3. Pré-processamento de Features Categóricas (One-Hot Encoding)

Modelos de machine learning, e redes neurais em particular, exigem que as variáveis de entrada sejam numéricas. As colunas categóricas nominais, como TIPO_ART, UNIDADE_GRE_PROF, UNIDADE_GRE_OBRA, TITULO_PRINCIPAL, ATIVIDADES e OBRA_SERV, são transformadas utilizando a técnica de One-Hot Encoding. Esta técnica converte cada categoria única em uma nova coluna binária (0 ou 1). Por exemplo, se a coluna TIPO_ART tiver as categorias "Cargo/Função" e "Obra/Serviço", ela será transformada em duas novas colunas: TIPO_ART_Cargo/Função e TIPO_ART_Obra/Serviço. Se uma ART for do tipo "Cargo/Função", a primeira coluna terá valor 1 e a segunda 0, e vice-versa. Este processo, embora aumente a dimensionalidade do DataFrame, é crucial para evitar que o modelo interprete categorias como tendo uma ordem ou relação numérica que não existe na realidade, garantindo que cada categoria seja tratada como uma entidade independente.

#### 4.4. Pré-processamento da Feature Numérica (distancia_km)

A distância geográfica (distancia_km) é uma feature numérica que pode ser um forte indicador de fraude. Para otimizar sua utilidade para o modelo, uma transformação específica é aplicada. Distâncias iguais ou superiores a 150 km são normalizadas para um valor máximo de 1, enquanto distâncias inferiores a 150 km são normalizadas proporcionalmente a esse limite. Esta abordagem hipotetiza que distâncias muito grandes podem ser um indicador mais forte de potencial fraude do que a variação linear dentro de distâncias menores. A normalização garante que esta feature contribua para o modelo em uma escala comparável às outras, sem dominar o processo de aprendizado devido à sua magnitude.

#### 4.5. Pré-processamento da Feature de Texto (OBSERVACAO_ART) - Processamento de Linguagem Natural (PLN)

A coluna OBSERVACAO_ART contém informações textuais que podem ser valiosas para a detecção de fraude. Para integrar essa informação ao modelo, um pipeline de Processamento de Linguagem Natural (PLN) é aplicado:

1.
Limpeza do Texto: Uma função limpar_texto é utilizada para remover caracteres especiais, converter o texto para minúsculas e remover stopwords (palavras comuns como artigos e preposições que geralmente não agregam valor semântico). A manutenção da acentuação é uma decisão importante para preservar o significado em português, o que é crucial para a precisão da análise textual.

2.
Vetorização TF-IDF: Após a limpeza, o texto é vetorizado usando a técnica TF-IDF (Term Frequency-Inverse Document Frequency). O TF-IDF quantifica a importância de uma palavra em relação a um documento específico e ao conjunto total de documentos, atribuindo pesos maiores a palavras que são frequentes em um documento, mas raras no restante do corpus. Para controlar a dimensionalidade, o TfidfVectorizer é limitado a 50 features mais relevantes (max_features=50).

3.
Redução da Dimensionalidade do Texto: Em vez de usar todas as 50 features TF-IDF individualmente, optou-se por simplificar a representação textual, criando uma única feature que representa a "força média" do texto. Isso é calculado como a média dos valores TF-IDF para cada observação. Embora essa simplificação possa perder nuances importantes, ela fornece uma representação numérica compacta da informação textual para o modelo. Para experimentos futuros, considerar a manutenção de mais features TF-IDF ou a exploração de técnicas de embeddings de texto mais avançadas poderia capturar mais informações contextuais.

Após todas essas etapas de pré-processamento, o DataFrame de features (df_fetures) está pronto para ser utilizado como entrada para a rede neural. A dimensionalidade final do vetor de entrada é significativamente maior devido ao One-Hot Encoding, o que reforça a necessidade de uma arquitetura de rede neural capaz de lidar com um grande número de features, como a rede densa proposta.

### 5. Treinamento do Modelo de Rede Neural

O treinamento da rede neural é um processo iterativo onde o modelo ajusta seus pesos e vieses para minimizar a função de perda e otimizar seu desempenho na tarefa de classificação de fraudes. Este processo envolve várias etapas cruciais, desde a divisão dos dados até a avaliação final do modelo.

#### 5.1. Divisão dos Dados em Treino e Teste

Antes do treinamento, o conjunto de dados é dividido em conjuntos de treino e teste utilizando a função train_test_split do sklearn. Esta divisão é fundamental para avaliar a capacidade de generalização do modelo em dados não vistos. O conjunto de treino é utilizado para ajustar os parâmetros do modelo, enquanto o conjunto de teste é reservado para uma avaliação imparcial do desempenho final. A estratificação (stratify=df_target) é aplicada durante a divisão para garantir que a proporção de classes (fraude vs. não fraude) seja mantida tanto no conjunto de treino quanto no de teste. Isso é particularmente importante em problemas de detecção de fraude, onde a classe minoritária (fraude) é frequentemente sub-representada, e a estratificação ajuda a evitar que o modelo seja enviesado para a classe majoritária.

#### 5.2. Normalização das Features

As features numéricas dos conjuntos de treino e teste (X_train e X_test) são padronizadas utilizando o StandardScaler. A padronização transforma os dados para que tenham média zero e desvio padrão um. Este passo é vital para redes neurais, pois:

•
Acelera a Convergência: Garante que todas as features contribuam igualmente para o cálculo do gradiente, evitando que features com escalas maiores dominem o processo de otimização.

•
Melhora a Estabilidade: Previne problemas numéricos durante o treinamento, como gradientes explosivos ou evanescentes, que podem ocorrer com dados não escalados.

#### 5.3. Pesos para Classes Desbalanceadas

Problemas de detecção de fraude são tipicamente caracterizados por um desbalanceamento significativo de classes, onde o número de casos de não fraude é muito maior do que o de casos de fraude. Para mitigar o impacto desse desbalanceamento no treinamento, são calculados pesos de classe (compute_class_weight). Esses pesos atribuem maior importância às amostras da classe minoritária (fraude) durante o treinamento. Ao dar mais "atenção" aos exemplos de fraude, o modelo é incentivado a aprender a reconhecer esses casos raros de forma mais eficaz, em vez de simplesmente prever a classe majoritária para a maioria das instâncias.

#### 5.4. Compilação do Modelo

Após a definição da arquitetura, o modelo é compilado, o que envolve a configuração de três elementos chave:

•
Otimizador (adam): O otimizador Adam (Adaptive Moment Estimation) é uma escolha popular e eficiente para o treinamento de redes neurais. Ele combina as vantagens de outros otimizadores, como RMSprop e Adagrad, adaptando as taxas de aprendizado para cada parâmetro individualmente. Isso resulta em uma convergência mais rápida e robusta, especialmente em conjuntos de dados complexos.

•
Função de Perda (binary_crossentropy): Para problemas de classificação binária, a binary_crossentropy é a função de perda apropriada. Ela mede a diferença entre as probabilidades previstas pelo modelo e os rótulos verdadeiros, penalizando o modelo por previsões incorretas. O objetivo do treinamento é minimizar essa função de perda.

•
Métricas de Avaliação (accuracy): A acurácia é utilizada como métrica de avaliação durante o treinamento. Embora a acurácia possa ser enganosa em conjuntos de dados desbalanceados, ela fornece uma indicação geral do desempenho do modelo. Métricas mais robustas, como precisão, recall, F1-score e AUC-ROC, são avaliadas após o treinamento no conjunto de teste.

#### 5.5. Treinamento com Early Stopping

O modelo é treinado utilizando os dados de treino, com uma parte do conjunto de treino separada para validação (validation_split=0.2). O EarlyStopping é um callback crucial que monitora o desempenho do modelo no conjunto de validação (neste caso, val_loss). Se a perda de validação parar de melhorar por um determinado número de épocas (patience=10), o treinamento é interrompido prematuramente, e os pesos do modelo que resultaram no melhor desempenho de validação são restaurados (restore_best_weights=True). Esta técnica é fundamental para:

•
Prevenir Overfitting: Evita que o modelo memorize os dados de treino e perca a capacidade de generalizar para novos dados.

•
Economizar Tempo Computacional: Interrompe o treinamento quando melhorias significativas não são mais observadas, otimizando o uso de recursos.

#### 5.6. Avaliação do Modelo e Determinação do Threshold Ótimo

Após o treinamento, o modelo prevê as probabilidades de fraude para o conjunto de teste. A avaliação do modelo vai além da simples acurácia e inclui:

•
Curva ROC e AUC: A curva Receiver Operating Characteristic (ROC) e a Area Under the Curve (AUC) são métricas robustas para avaliar a capacidade do modelo de distinguir entre as classes positiva (fraude) e negativa (não fraude). Uma AUC alta indica um bom poder discriminatório.

•
Threshold Ótimo: Em problemas de classificação binária, um threshold (limiar) é necessário para converter as probabilidades de saída do modelo em classes binárias (0 ou 1). Um threshold ótimo é determinado maximizando a diferença entre a taxa de verdadeiros positivos (True Positive Rate - TPR) e a taxa de falsos positivos (False Positive Rate - FPR) na curva ROC. A escolha do threshold é crítica e pode ser ajustada com base no custo relativo de falsos positivos e falsos negativos no contexto de detecção de fraude.

#### 5.7. Relatórios de Desempenho e Visualizações

Para uma compreensão completa do desempenho do modelo, são gerados:

•
Relatório de Classificação (classification_report): Fornece métricas detalhadas como precisão, recall e F1-score para cada classe, oferecendo uma visão mais granular do desempenho do modelo em relação a cada tipo de previsão.

•
Matriz de Confusão (confusion_matrix): Uma tabela que resume o número de acertos e erros por classe, permitindo visualizar facilmente os verdadeiros positivos, verdadeiros negativos, falsos positivos e falsos negativos.

•
Visualizações Gráficas: Gráficos da curva ROC, da matriz de confusão e distribuições/relações entre as probabilidades previstas e as classes são gerados. Essas visualizações são essenciais para uma análise intuitiva do desempenho do modelo, identificando áreas de força e fraqueza, e auxiliando na comunicação dos resultados para stakeholders não técnicos.

Este processo abrangente de treinamento e avaliação garante que o modelo seja robusto, generalizável e eficaz na identificação de fraudes em ARTs, fornecendo insights para a tomada de decisões. A documentação detalhada de cada etapa é crucial para a reprodutibilidade e aprimoramento contínuo do modelo.

### 6. Conclusão

A construção de um modelo de rede neural para detecção de fraudes em ARTs, conforme detalhado, demonstra uma abordagem sistemática para lidar com um problema complexo e de alta relevância. A arquitetura de rede neural densa, com suas camadas ocultas ReLU e camadas de Dropout, combinada com uma camada de saída Sigmoid, é intrinsecamente adequada para a natureza dos dados tabulares e para a tarefa de classificação binária. A capacidade da rede de aprender relações não-lineares e a sua resiliência ao overfitting, graças ao Dropout, são características essenciais para a eficácia em um domínio onde a detecção de padrões sutis de fraude é crucial.

O processo de pré-processamento de dados, que inclui One-Hot Encoding para variáveis categóricas, normalização inteligente para a distância geográfica e um pipeline de PLN para a feature textual, é fundamental para transformar dados brutos em um formato que a rede neural pode efetivamente aprender. Cada etapa de pré-processamento foi cuidadosamente considerada para maximizar a relevância e a qualidade das features de entrada, minimizando ruídos e vieses.

O treinamento do modelo, com a utilização de técnicas como Early Stopping e o tratamento de classes desbalanceadas através de pesos de classe, garante que o modelo não apenas aprenda os padrões de fraude, mas também generalize bem para novos dados, evitando a memorização excessiva do conjunto de treinamento. A avaliação abrangente, que vai além da acurácia e inclui métricas como AUC-ROC, relatórios de classificação e matrizes de confusão, fornece uma visão completa do desempenho do modelo e de suas áreas de força e fraqueza.

Em suma, este projeto não apenas entrega um modelo funcional para a detecção de fraudes, mas também estabelece uma base sólida para futuras melhorias e refinamentos. A compreensão clara da relação entre a arquitetura da rede neural e o problema específico de detecção de fraudes, aliada à adequação das escolhas de design e pré-processamento, posiciona este modelo como uma ferramenta valiosa para o CREA na identificação e mitigação de atividades fraudulentas em ARTs. A natureza probabilística da saída do modelo permite uma tomada de decisão flexível e informada, capacitando os analistas a priorizar investigações e a otimizar a alocação de recursos no combate à fraude.

