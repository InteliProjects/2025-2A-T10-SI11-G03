
# API de Detecção de Fraudes — Documentação Técnica Completa

Esta API, desenvolvida em **Flask (Python)**, realiza **detecção automatizada de fraudes em ARTs (Anotações de Responsabilidade Técnica)**, com base em um modelo de **Máquina de Vetores de Suporte (SVM)** treinado previamente.  

O objetivo dessa API é permitir que sistemas externos e parceiros **integrem o modelo de predição de fraudes de forma padronizada, segura e escalável.** A API atualmente é utilizada pelo site desenvolvido pelo serviço da Lovable, criado pelo grupo FiscaIX.

## Visão Geral do Projeto

A API recebe como entrada um objeto JSON contendo dados de uma ART e devolve uma **predição binária de fraude (`1` = suspeita / `0` = legítima)**, acompanhada de uma **probabilidade de confiança**.

Internamente, o sistema executa uma série de **etapas de pré-processamento** e **engenharia de atributos (features)**, que incluem:

- Normalização de texto e codificação de variáveis categóricas;
- Mapeamento geográfico de municípios brasileiros (via `geobr`);
- Cálculo de distância geodésica (Haversine) entre o local do profissional e o da obra;
- Extração de características textuais com **TF-IDF**;
- Inferência de probabilidade com modelo **SVM** treinado e persistido em `.pkl`.

## Estrutura e Decisões de Projeto

| Componente | Biblioteca | Motivo da Escolha |
|-------------|-------------|-------------------|
| **Flask** | `flask` | Framework leve e rápido para servir APIs REST. |
| **Manipulação de dados** | `pandas`, `numpy` | Estruturas robustas para manipular DataFrames e vetores numéricos. |
| **Geoprocessamento** | `geobr`, `geopandas` | Fornecem shapefiles e coordenadas oficiais dos municípios brasileiros. |
| **Texto e NLP** | `nltk`, `TfidfVectorizer` | Pré-processamento de textos e extração de relevância de termos. |
| **Modelo de Machine Learning** | `joblib`, `sklearn` | Persistência e inferência do modelo SVM. |
| **Auxiliares** | `tqdm`, `unidecode`, `re` | Feedback de progresso, normalização e limpeza textual. |

Essas escolhas garantem **portabilidade, explicabilidade e reprodutibilidade** dos resultados, além de simplificar a manutenção e integração com outras linguagens e frameworks.


## Estrutura Interna

O fluxo de execução principal é o seguinte:

1. **Recepção de JSON via `/pipeline`**
   - O Flask recebe um objeto JSON representando os dados de uma ART.

2. **Pré-processamento (`preprocess_json`)**
   - Normaliza nomes de cidades e UFs (remoção de acentos e padronização);
   - Obtém coordenadas (latitude/longitude) usando `geobr`;
   - Calcula a **distância entre profissional e obra** usando a fórmula de Haversine;
   - Faz *one-hot encoding* de colunas categóricas;
   - Normaliza variáveis numéricas (como distância);
   - Extrai atributos textuais da descrição (`observacao_art`) usando **TF-IDF**.

3. **Inferência com SVM**
   - O modelo SVM é carregado via `joblib`;
   - É executada uma predição (`predict`) e, se disponível, uma probabilidade (`predict_proba`).

4. **Resposta JSON**
   - Retorna todos os campos originais + campos calculados:
     ```json
     {
       "fraude": "0",
       "prob": "0.12"
     }
     ```

Em relação ao modelo utilizado nessa API, a sua mudança pode ser feita de maneira simples, antendendo o requisito de input estabelecido, qualquer modelo pode ser implementado para usufrir da estrutura da API.

## Instalação e Configuração

Clone o repositório e instale as dependências necessárias:

```bash
pip install -r requirements.txt
```

Certifique-se de que os arquivos abaixo estão na raiz do projeto:
- `app.py`
- `svm_model_2.pkl` → modelo treinado
- `dados_modelados.csv` → dataset de referência usado para alinhar colunas

## Execução da API

Inicie o servidor Flask:

```bash
python app.py
```

Por padrão, a aplicação executa em:
```
http://localhost:5000
```

Durante o desenvolvimento, `debug=True` está habilitado para permitir *hot reload* e logs detalhados.

## Endpoints Disponíveis

### **1. Health Check**
Verifica o funcionamento básico da API.

**Request:**
```bash
curl http://localhost:5000/
```

**Response:**
```
API de previsão está funcionando com sucesso!
```

### **2. Predição de Fraude (`/pipeline`)**

Recebe os dados de uma ART e retorna a classificação de fraude.

**Exemplo de Request:**
```bash
curl -X POST http://localhost:5000/pipeline   -H "Content-Type: application/json"   -d '{
    "nr_art": "123456",
    "unidade_gre_prof": "GRE1",
    "unidade_gre_obra": "GRE2",
    "uf_prof": "SP",
    "cidade_prof": "São Paulo",
    "cidade_obra": "Campinas",
    "titulo_principal": "Engenharia Civil",
    "tipo_art": "Obra/Serviço",
    "atividades": "Execução",
    "obra_serv": "Construção",
    "observacao_art": "Obra de pequeno porte"
  }'
```

**Resposta esperada:**
```json
{
  "nr_art": "123456",
  "unidade_gre_prof": "GRE1",
  "unidade_gre_obra": "GRE2",
  "uf_prof": "SP",
  "cidade_prof": "São Paulo",
  "cidade_obra": "Campinas",
  "titulo_principal": "Engenharia Civil",
  "tipo_art": "Obra/Serviço",
  "atividades": "Execução",
  "obra_serv": "Construção",
  "observacao_art": "Obra de pequeno porte",
  "fraude": "0",
  "prob": "0.12"
}
```

**Campos:**
- `fraude`: `1` = suspeita de fraude, `0` = ausência.
- `prob`: `predict_proba`.

## Detalhes do Processamento

- **Normalização Geográfica:**  
  Cada cidade e UF são transformadas em chaves únicas (`CITY - UF`) e mapeadas para coordenadas do IBGE, permitindo o cálculo da distância entre a origem e o destino da ART.

- **Distância Haversine:**  
  Mede a distância em quilômetros entre dois pontos geográficos na Terra, usada como *feature* de plausibilidade entre o local da obra e o do profissional.

- **TF-IDF:**  
  A variável `observacao_art` passa por limpeza textual (remoção de acentos, stopwords e caracteres especiais) e é vetorizada para capturar a relevância semântica das palavras.

- **Padronização das Colunas:**  
  O DataFrame final é reindexado de acordo com as mesmas colunas do dataset de treinamento, garantindo compatibilidade total com o modelo SVM.

---

## Boas Práticas e Observações

- Sempre envie **todas as chaves esperadas** no JSON para garantir a integridade da predição.
- Cidades e UFs devem estar **corretamente escritas** para que o mapeamento geográfico funcione.
- Caso alguma coordenada não seja encontrada, a distância é marcada como `NaN` e não influencia negativamente o modelo.
- A API pode ser facilmente containerizada com **Docker** para implantação em ambientes produtivos.

## Integração com Outros Sistemas

O endpoint `/pipeline` pode ser consumido diretamente por:
- Aplicações web (via `fetch` ou `axios`);
- Sistemas ERP (como SAP Business One);
- Robôs RPA;
- Dashboards de monitoramento de risco.

A arquitetura REST garante **independência de plataforma**, permitindo integração via HTTP/HTTPS em qualquer linguagem (Java, C#, Node.js, etc.).

## Próximos Passos e Extensões Futuras

- Adicionar **autenticação via token JWT**;
- Criar **documentação automática** com Swagger (`flasgger`);
- Disponibilizar **endpoint de batch prediction** para múltiplas ARTs;
- Adicionar logs estruturados e versionamento de modelo.

## Versionamento
  
**Versão do modelo:** `svm_model_2.pkl`  
**Última atualização:** Outubro de 2025
