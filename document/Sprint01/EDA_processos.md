# Relatório de Análise Exploratória (EDA) e Preparação de Dados

<div align="justify">

## 1. Introdução

Este documento detalha o processo completo de Análise Exploratória de Dados (EDA) e preparação dos dados extraídos de processos administrativos do CREA-SP. O objetivo principal é compreender a fundo as características, padrões e anomalias presentes nos dados brutos, realizando uma limpeza criteriosa e um pré-processamento robusto para, subsequentemente, viabilizar a construção de modelos preditivos de detecção de inconformidades.

O relatório abrange desde a metodologia de extração de informações de documentos PDF não estruturados até a análise estatística, visualização de padrões e a engenharia de novos atributos para enriquecer o conjunto de dados.

## 2. Extração e Estruturação dos Dados

A fase inicial do projeto consistiu em extrair informações estruturadas de um grande volume de processos administrativos em formato PDF. Dada a variabilidade e a natureza não-estruturada dos documentos, foi desenvolvido um script em Python para automatizar essa tarefa.

### 2.1. Metodologia de Extração

A solução implementada utiliza a biblioteca `PyMuPDF` (`fitz`) para a leitura e extração de texto dos arquivos PDF. Para transformar o texto bruto em dados estruturados (seguindo um modelo JSON pré-definido), foi utilizada a API do **Perplexity (modelo `sonar-pro`)**, que interpreta o conteúdo textual e preenche os campos designados, como número do processo, nome do autuado, atividade irregular, entre outros.

O script foi configurado para otimizar o processamento:
- **Leitura Seletiva:** PDFs com até 50 páginas foram lidos integralmente, enquanto para documentos maiores, apenas os 10% finais foram processados, focando nas decisões e conclusões que geralmente se encontram no final dos processos.
- **Controle de API:** Um delay entre as chamadas foi implementado para evitar sobrecarga no serviço da API.
- **Salvamento Parcial:** Para garantir a integridade dos dados em caso de interrupções, os resultados eram salvos a cada 10 PDFs processados.

### 2.2. Código de Extração

O script utilizado para a extração e estruturação dos dados está detalhado abaixo:

```python
import os
import json
import fitz  # PyMuPDF
import pandas as pd
import requests
import time
from tqdm import tqdm

# =====
# CONFIGURAções
# =====
API_KEY = "SUA_API_KEY"
URL_API = "[https://api.perplexity.ai/chat/completions](https://api.perplexity.ai/chat/completions)"
HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}
PASTA_PDFS = r"C:\Caminho\Para\Seus\PDFs"
LIMIAR_PAGINAS_COMPLETO = 50      # até 50 páginas -> lê todo o PDF
PROPORCAO_PAGINAS_GRANDES = 0.10   # PDFs acima do limiar -> lê últimos 10%
SALVAR_A_CADA = 10               # salva parcial a cada N PDF processados
DELAY_SEGUNDOS = 1               # pausa entre chamadas à API

# Modelo JSON base de extração
json_template = {
    "numero_auto": "", "os": "", "protocolo": "",
    "numero_art": "",
    "autuado_nome": "", "autuado_profissao": "", "creasp": "", "cpf": "",
    "endereco_rua": "", "endereco_bairro": "", "endereco_cidade": "",
    "endereco_uf": "", "endereco_cep": "",
    "atividade_irregular": "",
    "lei_infringida": "",
    "numero_lei": "",
    "valor_multa": "", "moeda": "BRL", "valor_multa_extenso": "",
    "prazo_defesa_dias": "", "data_lavratura": "",
    "local_lavratura": "", "agente_fiscal_nome": "",
    "agente_fiscal_reg": "", "unidade_fiscal": "",
    "foi_condenado": "",
    "tipo_nulidade": "",
    "observacoes": ""
}

# =====
# FUNÇÕES AUXILIARES
# =====
def extrair_texto_pdf(caminho_pdf):
    texto = ""
    try:
        with fitz.open(caminho_pdf) as doc:
            total_paginas = len(doc)
            if total_paginas <= LIMIAR_PAGINAS_COMPLETO:
                for p in range(total_paginas):
                    texto += doc.load_page(p).get_text()
            else:
                paginas_pegar = max(1, int(total_paginas * PROPORCAO_PAGINAS_GRANDES))
                for p in range(total_paginas - paginas_pegar, total_paginas):
                    texto += doc.load_page(p).get_text()
        return texto.strip(), None
    except Exception as e:
        return "", f"Erro ao abrir PDF: {e}"

def processar_com_api(texto):
    prompt = f"""
Extraia do texto abaixo as informações, respondendo EXCLUSIVAMENTE no formato JSON fornecido,
mantendo os nomes das chaves exatamente como estão e preenchendo com "" se não encontrado.
JSON de saída:
{json.dumps(json_template, ensure_ascii=False, indent=2)}
Regras:
- numero_lei: apenas dígitos e ponto e vírgula, ex: "5194;6496"
- foi_condenado: SIM, NAO ou ""
- numero_art: se houver várias, separar por ponto e vírgula
- Não mude estrutura nem adicione comentários.
Texto:
{texto}
""".encode("utf-8", errors="ignore").decode("utf-8", errors="ignore")
    payload = {
        "model": "sonar-pro",
        "messages": [
            {"role": "system", "content": "Você é um extrator de informações jurídicas altamente preciso e segue rigorosamente o formato solicitado."},
            {"role": "user", "content": prompt}
        ]
    }
    try:
        response = requests.post(URL_API, headers=HEADERS, json=payload, timeout=60)
        if response.status_code != 200:
            return json_template | {"observacoes": f"Erro API: {response.status_code} - {response.text[:200]}"}
        resp_json = response.json()
        conteudo = resp_json.get("choices", [{}])[0].get("message", {}).get("content", "").strip()
        return json.loads(conteudo)
    except Exception as e:
        return json_template | {"observacoes": f"Erro ao chamar API: {e}"}

def expandir_varias_arts(dados, arquivo_origem):
    numero_art_valor = dados.get("numero_art", "").strip()
    if ";" in numero_art_valor:
        arts = [a.strip() for a in numero_art_valor.split(";") if a.strip()]
        linhas = []
        for art in arts:
            registro = dados.copy()
            registro["numero_art"] = art
            registro["arquivo_origem"] = arquivo_origem
            linhas.append(registro)
        return linhas
    else:
        dados["arquivo_origem"] = arquivo_origem
        return [dados]

# =====
# FLUXO PRINCIPAL
# =====
def main():
    arquivos = [f for f in os.listdir(PASTA_PDFS) if f.lower().endswith(".pdf")]
    if not arquivos:
        print("Nenhum PDF encontrado na pasta.")
        return
    resultados = []
    for idx, arquivo in enumerate(tqdm(arquivos, desc="Processando PDFs")):
        caminho_pdf = os.path.join(PASTA_PDFS, arquivo)
        texto, erro = extrair_texto_pdf(caminho_pdf)
        if erro:
            dados = json_template | {"observacoes": erro}
            linhas_expandidas = expandir_varias_arts(dados, arquivo)
        else:
            dados_extraidos = processar_com_api(texto)
            linhas_expandidas = expandir_varias_arts(dados_extraidos, arquivo)
        resultados.extend(linhas_expandidas)
        if (idx + 1) % SALVAR_A_CADA == 0:
            pd.DataFrame(resultados).to_csv("resultados_parcial.csv", index=False, encoding="utf-8-sig")
        time.sleep(DELAY_SEGUNDOS)
    pd.DataFrame(resultados).to_csv("resultados_final.csv", index=False, encoding="utf-8-sig")
    print("✅ Processamento concluído. Resultado salvo em 'resultados_final.csv'.")

if __name__ == "__main__":
    main()
```
O resultado deste processo foi o arquivo `resultados_final.csv`, que serviu como base para toda a análise subsequente.


## 3. Análise Exploratória de Dados (EDA)

Com os dados estruturados, iniciou-se a fase de análise exploratória para identificar características, distribuições e possíveis insights.

### 3.1. Carregamento e Visão Geral
Os dados foram carregados em um DataFrame do Pandas. O conjunto de dados inicial continha **452 registros** (linhas), provenientes de **332 arquivos PDF únicos**. A diferença entre o número de registros e arquivos se deve ao fato de que um único processo (PDF) pode conter múltiplas ARTs, que foram desmembradas em linhas individuais.

### 3.2. Análise de Valores Ausentes
Uma análise inicial revelou uma alta porcentagem de valores nulos em diversas colunas. Isso é esperado, pois nem todos os processos contêm todos os campos do nosso modelo de dados (ex: nem todo processo resulta em multa) e a extração automática pode não ter localizado a informação em alguns documentos.

**Objetivo:** Identificar as colunas com maior ausência de dados para definir estratégias de limpeza e pré-processamento. Colunas com mais de 50% de dados nulos foram destacadas para uma avaliação mais criteriosa sobre sua relevância e possível descarte ou imputação.

| Coluna | Percentual de Nulos | 
 | ----- | ----- | 
| os | 86.73% | 
| tipo_nulidade | 68.36% | 
| valor_multa_extenso | 63.27% | 
| protocolo | 61.95% | 
| valor_multa | 61.73% | 
| prazo_defesa_dias | 59.29% | 
| cpf | 58.85% | 
| numero_auto | 57.30% | 
| creasp | 55.31% | 
| agente_fiscal_reg | 54.87% | 
| endereco_bairro | 54.87% | 
| endereco_cep | 54.87% | 
| atividade_irregular | 54.87% | 
| endereco_rua | 54.20% | 
| autuado_profissao | 53.76% | 
| local_lavratura | 53.54% | 
| agente_fiscal_nome | 53.54% | 
| numero_art | 52.88% | 
| data_lavratura_dt | 52.65% | 
| data_lavratura | 52.65% | 
| ano_lavratura | 52.65% | 
| endereco_cidade | 52.43% | 
| unidade_fiscal | 51.99% | 
| foi_condenado_bin | 51.77% | 
| endereco_uf | 51.77% | 
| numero_lei | 51.11% | 
| lei_infringida | 51.11% | 
| autuado_nome | 50.66% | 

### 3.3. Análise de Variáveis Quantitativas

As colunas `valor_multa` e `prazo_defesa_dias` foram convertidas para formato numérico para análise estatística.

**Distribuição dos Valores de Multa**
**Objetivo:** Compreender a distribuição dos valores de multa aplicados para identificar as faixas de valores mais comuns e a presença de outliers, o que pode indicar a severidade padrão das penalidades.
<br>

<div align="center">
<sub>Figura 1 - Distribuição dos Valores de Multa</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755480914/multa_yhqn77.png"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

**Distribuição dos Prazos de Defesa**
**Objetivo:** Analisar os prazos de defesa concedidos nos processos para verificar a padronização e identificar desvios que possam sinalizar casos excepcionais ou erros de registro.
<br>

<div align="center">
<sub>Figura 2 - Distribuição dos Prazos de Defesa</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755481031/prazo_x8lfck.png"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

### 3.4. Análise de Variáveis Categóricas

**Status de Condenação**
**Objetivo:** Verificar a proporção de processos que resultam em condenação versus os que não resultam. Este é um indicador chave da efetividade da fiscalização e uma variável alvo importante para modelos preditivos.
<br>

<div align="center">
<sub>Figura 3 - Status de Condenação</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755481073/status_waglvc.png"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

**Tipos de Nulidade de ART**
**Objetivo:** Identificar os motivos mais comuns para a anulação de ARTs, o que pode revelar falhas recorrentes nos procedimentos ou no preenchimento de documentos, sendo um insight valioso para ações preventivas.
<br>

<div align="center">
<sub>Figura 4 - Tipos de Nulidade de ART</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755481171/nulidade_dnitxi.png"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

**Principais Profissionais Autuados**
**Objetivo:** Levantar os profissionais com maior número de autuações para identificar possíveis casos de reincidência, um fator de risco importante para a fiscalização e para a modelagem.
<br>

<div align="center">
<sub>Figura 5 - Principais Profissionais Autuados</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755481245/auto_yqchja.png"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

**Distribuição Geográfica e por Unidade Fiscal**
**Objetivo:** Mapear a concentração de processos por município e por unidade fiscal para entender a distribuição geográfica das autuações, o que pode ajudar a direcionar recursos de fiscalização.
<br>

<div align="center">
<sub>Figura 6 - Processos por Município</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755481292/mun_xz12lq.png"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>
<div align="center">
<sub>Figura 7 - Processos por Unidade Fiscal</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755481336/unidade_aqr9zc.png"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

**Leis Infringidas**
**Objetivo:** Identificar as leis e resoluções mais frequentemente infringidas para compreender as principais fontes de irregularidades e direcionar ações de orientação e fiscalização.
<br>

<div align="center">
<sub>Figura 8 - Leis Infringidas</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755481378/leis_lvj2dx.png"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>



## 4. Limpeza e Pré-processamento de Dados

Com base nos insights da EDA, foi realizado um processo de limpeza e pré-processamento para preparar os dados para a modelagem.

- **Tratamento de Nulos:**
  - A coluna `os` (Ordem de Serviço), com mais de 85% de valores ausentes, foi removida.
  - Colunas categóricas com nulos foram preenchidas com o valor "MISSING" para manter a informação da ausência.
  - Colunas numéricas como `valor_multa_num` e `prazo_defesa_dias_num` tiveram seus valores nulos preenchidos com a mediana e zero, respectivamente.
  - Campos de data ausentes foram preenchidos com uma data sentinela (`1900-01-01`) e o ano com `-1`.

- **Limpeza de Texto:** Todas as colunas de texto passaram por um processo de remoção de espaços extras e padronização de caixa (maiúsculas/minúsculas).

- **Remoção de Duplicatas:** Foram removidos registros que eram duplicatas exatas, considerando o `numero_art` e o `arquivo_origem`.

## 5. Engenharia de Atributos

Para enriquecer o dataset, foram criadas novas variáveis (features) a partir dos dados existentes:
- `multa_aplicada`: Uma flag binária (1 ou 0) indicando se o processo teve um valor de multa maior que zero.
- `reincidente`: Uma flag binária que identifica se um profissional autuado aparece mais de uma vez no conjunto de dados.
- `ano_lavratura`: O ano extraído da `data_lavratura`, permitindo análises temporais.

## 6. Conclusões e Próximos Passos

A Análise Exploratória de Dados permitiu um entendimento aprofundado sobre a natureza e a distribuição dos dados de processos do CREA-SP. Foram identificados padrões importantes relacionados a condenações, tipos de nulidade, reincidência de profissionais e concentração geográfica das autuações. A alta incidência de valores ausentes, uma consequência direta da extração automatizada de PDFs com formatos variáveis, foi tratada com estratégias de imputação que buscam preservar a integridade informacional sem introduzir vieses significativos.

A qualidade dos dados extraídos, embora suficiente para uma análise macro, reflete os desafios inerentes ao processamento de documentos não estruturados. A ausência de um campo específico num registro pode tanto significar que a informação não constava no documento original quanto uma falha do extrator em localizá-la. Essa dualidade foi considerada na engenharia de atributos, onde a ausência de informação foi, em alguns casos, transformada em uma categoria própria ("MISSING"), permitindo que o modelo aprenda com essa característica.

Os insights gerados nesta fase terão um impacto direto na construção do modelo preditivo. As features criadas, como `reincidente` e `multa_aplicada`, provavelmente terão um peso significativo na determinação de risco. A alta cardinalidade em campos como `autuado_profissao` e `lei_infringida` exigirá técnicas de pré-processamento mais sofisticadas, como o agrupamento de categorias menos frequentes ou o uso de embeddings. A concentração de processos em certas unidades fiscais e municípios também sugere que variáveis geográficas podem ser preditores relevantes.

Um ponto de atenção crucial para os próximos passos é a gestão de outliers, como os PDFs que continham um número desproporcional de processos. Esses casos podem introduzir um viés significativo no treino do modelo, fazendo-o superestimar a importância de características presentes apenas nesses documentos. Será necessário avaliar o impacto desses outliers e decidir sobre a melhor abordagem, seja através de uma investigação manual para entender sua natureza, seja aplicando técnicas de reamostragem ou tratando-os como uma categoria à parte.

Por fim, esta etapa de EDA e preparação de dados estabeleceu uma base realista para o desenvolvimento de uma solução preditiva. O dataset resultante, embora com suas limitações, está agora limpo, enriquecido e bem compreendido. A próxima fase do projeto focará na construção de um modelo que não apenas alcance uma boa acurácia preditiva, mas que também seja interpretável, utilizando os padrões aqui descobertos para fornecer uma ferramenta de apoio à decisão que seja verdadeiramente útil e alinhada aos objetivos estratégicos de fiscalização do CREA-SP.

</div>
