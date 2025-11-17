# Análise Financeira

## Sumário
1. [Contexto e Objetivo da Análise](#1-contexto-e-objetivo-da-análise)  
2. [Levantamento de Custos](#2-levantamento-de-custos)  
   2.1. [Custos de Implementação Técnica](#21-custos-de-implementação-técnica)  
   2.2. [Custos Operacionais](#22-custos-operacionais)  
   2.3. [Custo de Oportunidade](#23-custo-de-oportunidade)
   2.4. [Custo Unitário por Análise de ART](24-custo-unitario-por-analise-de-art)
4. [Estimativa de Impacto em Métricas de Negócio](#3-estimativa-de-impacto-em-métricas-de-negócio)  
   3.1. [Projeção de Ganhos Diretos e Indiretos](#31-projeção-de-ganhos-diretos-e-indiretos)  
   3.2. [Consideração de Cenários](#32-consideração-de-cenários)  
5. [Retorno Financeiro](#4-retorno-financeiro)  
   4.1. [Cálculo do Payback](#41-cálculo-do-payback)  
   4.2. [Estimativa de ROI](#42-estimativa-de-roi)  
6. [Pontos de Incerteza e Variáveis Críticas](#5-pontos-de-incerteza-e-variáveis-críticas)  
7. [Conclusões e Recomendações](#6-conclusões-e-recomendações)  
8. [Referências](#7-referências)  

---

## 1. Contexto e Objetivo da Análise

## Contexto

O projeto visa apoiar a fiscalização do CREA-SP com um modelo preditivo para identificar inconformidades e possíveis fraudes na emissão de ARTs. Hoje, a seleção de casos para auditoria é majoritariamente manual, empírica e intensiva em tempo, com dados volumosos e heterogêneos (ARTs históricas estruturadas + processos investigativos em PDFs/texto livre). A solução proposta combina organização de dados, modelagem supervisionada (incluindo NLP para documentos), uma interface simples para auditores e mecanismos de explicabilidade com o objetivo de priorizar casos com maior probabilidade de irregularidade e elevar a eficiência da fiscalização.&#x20;

## Objetivo da Análise Financeira

Fornecer base objetiva para decidir sobre a adoção do modelo, quantificando:

* **Investimentos necessários**: horas de desenvolvimento, testes, reuniões, preparação e tratamento de dados, infraestrutura (compute/armazenamento) e eventuais licenças.
* **Custos operacionais**: suporte aos usuários, monitoramento/retreinamento do modelo, manutenção evolutiva e corretiva, e operação da interface.
* **Custo de oportunidade**: o que deixou de ser feito ao priorizar esta iniciativa.
* **Ganhos esperados** (diretos e indiretos):

  * Redução de horas gastas em triagens improdutivas e realocação para auditorias de maior impacto.
  * Aumento da assertividade na seleção de ARTs para fiscalização (maior taxa de “acertos”).
  * Potencial redução de perdas decorrentes de fraudes não detectadas e melhoria da conformidade.
  * Benefícios estratégicos: transparência/justificativa das decisões (explicabilidade) e base de dados estruturada para futuras evoluções.
* **Cenários** (otimista, conservador, pessimista) variando premissas-chave: volume de ARTs processadas, precisão do modelo, taxa de adoção pelos auditores, custo/hora de equipe e custo de infraestrutura.
* **Métricas de retorno**: estimativa de **payback** e **ROI**, além de sensibilidade a variáveis críticas (sazonalidade/volumetria, qualidade dos dados, necessidade de retreinamento e aderência do time).

Resultado esperado: um quadro comparando investimentos versus ganhos projetados, com recomendações práticas de adoção (piloto, fases de escala ou ajustes prévios) baseadas no equilíbrio entre custo, risco e impacto operacional.&#x20;


## 2. Levantamento de Custos

O levantamento de custos é a etapa da análise financeira dedicada a identificar, quantificar e categorizar os recursos necessários para a execução e sustentação do projeto. Ele permite compreender não apenas o investimento inicial (implementação técnica), mas também os gastos recorrentes (operacionais) e os impactos de alternativas não escolhidas (custo de oportunidade). Segundo Horngren et al. (2014), um bom levantamento de custos é fundamental para assegurar que as decisões estratégicas sejam embasadas em dados objetivos e comparáveis.

### 2.1. Custos de Implementação Técnica (Piloto Acadêmico)  

Os custos de implementação técnica referem-se ao esforço necessário para desenvolver, testar e colocar em funcionamento um sistema ou protótipo, englobando horas de trabalho da equipe (desenvolvedores, designers, analistas), reuniões de alinhamento e o uso de ferramentas de apoio. Em análises financeiras de projetos de TI, essa etapa corresponde ao investimento inicial para materializar a solução. Segundo Project Management Institute (PMI), esses custos compõem a fase de “desenvolvimento e execução” de um projeto (PMI, 2017).

#### Contexto  

O piloto foi realizado como parte do programa acadêmico da **Inteli – Instituto de Tecnologia e Liderança**, em parceria com o **CREA-SP**. A equipe foi composta por **6 estudantes**, que não receberam remuneração direta pelo trabalho: toda a dedicação se deu no âmbito acadêmico.  

Ainda assim, para fins de análise financeira, consideramos as horas como se fossem profissionais de mercado, utilizando valores de referência salariais, a fim de estimar o custo que uma implementação semelhante teria caso fosse realizada em um ambiente corporativo.  

O piloto durou **5 sprints de 2 semanas cada** (total de 10 semanas, entre 04/08 e 09/10). A disponibilidade média foi de **10 horas de desenvolvimento por sprint para cada integrante** (≈50 horas totais). Parte desse tempo foi usado para atividades acadêmicas obrigatórias (como documentação, relatórios e apresentações), mas, para efeito de cálculo, mantivemos a carga completa como horas de projeto.  

Além do desenvolvimento, o time participou de cerimônias ágeis:  
- **Dailies** (~10 minutos por dia, embutidos nas horas de desenvolvimento),  
- **Planning** (2h por sprint),  
- **Reviews** (2h por sprint),  
- **Retrospectives** (curtas, não relevantes para custo).  

Essas cerimônias foram consideradas como parte da carga de trabalho técnico, pois impactam diretamente no esforço de entrega do piloto.  

---

#### Tarifas de referência por hora  

| Profissão / Função | Tarifa aplicada (alto padrão) | Fonte |
|---|---|---|
| Desenvolvedor de Software / Engenharia de Software | **R$ 100,64/h** | SalaryExpert: *Computer Software Engineer, Brazil* |
| UX Designer | **R$ 69,31/h** | SalaryExpert: *UX Designer, Brazil* |
| Consultor de Negócios / Analista de Negócios / PO / SM | **R$ 92,00/h** | ERI Economic Research Institute: *Consultant, Brazil* |

Essas tarifas representam o padrão de mercado para profissionais contratados em regime CLT ou consultoria, e foram usadas apenas como referência para valorizar as entregas acadêmicas.  

---

#### Distribuição de horas  

Com base nos papéis desempenhados e nos artefatos gerados nas sprints, a distribuição estimada foi:  

| Função | Percentual estimado | Horas no piloto |
|---|---|---|
| Desenvolvimento / Modelagem / Dados | ~60% | 180 h |
| UX / Protótipo / Interface | ~20% | 60 h |
| Negócios / Produto / Documentação | ~20% | 60 h |
| Cerimônias extras (planning, review, daily) | – | ~90 h (distribuídas entre todos) |

**Nota sobre alocação de horas.** Para evitar dupla contagem, explicitamos que o total de esforço do piloto é **390h**, composto por **300h de entrega (desenvolvimento/UX/negócios)** **+ 90h de cerimônias** (planning, reviews e dailies). Embora as dailies sejam curtas, **neste relatório elas estão contabilizadas dentro das 90h de cerimônias** — por isso mantivemos a linha “Cerimônias extras” no cálculo de custos. Assim, a soma do quadro (**300h + 90h = 390h**) é consistente com o valor orçado na subseção 1.4.


É importante notar que parte dessas horas também atende às exigências acadêmicas (entregas para avaliação interna da Inteli), mas foi integralmente considerada no cálculo, para manter consistência e garantir uma visão realista do custo em termos de esforço de mercado.  

---

#### Cálculo de custos  

| Função | Horas | Tarifa R$/h | Custo estimado R$ |
|---|---|---|---|
| Desenvolvimento / Dados | 180 h | 100,64 | **18.115,20** |
| UX Designer | 60 h | 69,31 | **4.158,60** |
| Negócios / PO / SM | 60 h | 92,00 | **5.520,00** |
| Cerimônias extras (todos perfis) | 90 h | média R$ 87,32/h | **7.858,80** |

**Custo total estimado (implementação piloto): ~R$ 35.652,60**  

---

#### Infraestrutura e ferramentas (piloto)  

Durante o piloto acadêmico, **nenhum custo direto foi repassado ao CREA-SP**, pois toda a infraestrutura foi disponibilizada pela Inteli ou em planos gratuitos:  
- **GitHub** (repositórios e versionamento) – conta acadêmica.  
- **VSCode / Google Colab** (desenvolvimento) – plano gratuito.  
- **Lovable** (prototipação web) – plano gratuito.  
- **Slack, Trello e Google Drive** – licenças educacionais fornecidas pela Inteli.  

Mesmo assim, é relevante estimar qual seria o custo caso o ambiente tivesse sido provisionado em cloud comercial.  

| Componente | Preço estimado de mercado | Fonte |
|---|---|---|
| Servidor web/API (instância AWS São Paulo, t3a.large) | ~US$ 0,12/h → ~R$ 475/mês se rodar 24/7 | AWS EC2 Pricing |
| Armazenamento de dados (13 GB em AWS S3 ou Google Cloud) | ~US$ 0,025/GB-mês → ~US$ 0,33 → ~R$ 1,80/mês | AWS S3 / Google Cloud Storage Pricing |

Portanto, se fosse precificado em ambiente real de nuvem, o custo de infraestrutura seria inferior a **R$ 500/mês** para os dados e serviços utilizados no piloto.  

---

### 2.2. Custos Operacionais Pós-Piloto (CREA-SP)  

Os custos operacionais são aqueles associados à manutenção contínua da solução após sua entrega inicial. Incluem despesas com infraestrutura (servidores, armazenamento, licenças), suporte técnico, atualizações de software e ajustes evolutivos necessários para manter a solução estável e útil ao longo do tempo. De acordo com ITIL (Axelos, 2019), fazem parte do ciclo de vida do serviço de TI, garantindo sua sustentabilidade.

Caso o CREA-SP decida adotar o protótipo de forma interna, será necessário provisionar infraestrutura própria em nuvem ou servidores locais, além de alocar pessoal de TI para manutenção.  

#### Infraestrutura de mercado  

| Componente | Estimativa mensal | Fonte |
|---|---|---|
| Servidor front/API (instância pequena 24/7) | R$ 480–550 | AWS EC2 São Paulo (t3a.large) |
| Banco de dados gerenciado pequeno | R$ 150–400 | AWS RDS (db.t3.micro / db.t3.small) |
| Armazenamento e backups (50–100 GB) | R$ 10–50 | AWS S3 / Google Cloud Storage |
| Rede / autenticação / SSL / monitoramento | R$ 100–300 | preços médios de SaaS |

**Infra mensal total: R$ 600 – 1.300**  

---

#### Custos de pessoal  

Para operação contínua, o CREA-SP precisaria de dedicação parcial de sua equipe interna:  

| Função | Dedicação | Horas/mês | Tarifa/h | Custo |
|---|---|---|---|---|
| Analista de Dados / ML | 0,2 FTE | 32 h | R$ 100,64 | ~R$ 3.220 |
| Analista de TI / Infra | 0,1 FTE | 16 h | R$ 100,64 | ~R$ 1.610 |

**Total mensal pessoal: ~R$ 4.830**  

---

#### Manutenção evolutiva

Estimativa **conservadora (Cenário A)**:  
- ~40 h Dev/Dados + 12 h UX + 12 h Negócios = **64 h por trimestre**  
- Tarifa média ponderada: ~R$ 95/h  
- **Custo: ~R$ 6.080 por trimestre**

Estimativa **ampliada (Cenário B)** — recomendada para o primeiro ano (deriva de dados/NLP/integr. mínimas):  
- **10–20%** do esforço inicial **por trimestre** → **120–240 h/tri**  
- Tarifa média ponderada: ~R$ 95/h  
- **Custo: ~R$ 11.400 – 22.800 por trimestre**  

> Observação: Iniciar no Cenário A e **alternar para o B** se indicadores de deriva (PSI/KS), backlog de fila ou demandas de evolução crescerem.


---

#### Síntese dos custos operacionais  

- **Infraestrutura:** R$ 600 – 1.300/mês  
- **Pessoal de suporte e manutenção:** ~R$ 4.800 – 5.000/mês  
- **Total mensal pós-piloto:** ~R$ 5.400 – 6.800  

---

### 2.3. Custo de Oportunidade  

O custo de oportunidade representa o valor do que deixou de ser feito ao escolher determinada alocação de recursos. No caso do CREA-SP, significa calcular o impacto financeiro de continuar triando ARTs manualmente em vez de adotar o sistema proposto. Em economia, esse conceito é central para decisões de investimento, sendo definido por Mankiw (2020) como “o custo de algo é aquilo de que se abre mão para obtê-lo”.

Se o modelo não fosse implementado, a triagem de ARTs seguiria manual:  

- Tempo médio por ART: ~30 min  
- Custo por hora fiscal ≈ R$ 92/h  
- Equivalente ao esforço do piloto (~390 h) → ~780 ARTs triadas manualmente.  
- Custo: **780 × 0,5 h × R$ 92 ≈ R$ 35.880**  

Ou seja, o custo de manter o processo manual seria próximo ao custo de implementação do protótipo, mas sem ganhos de escalabilidade, explicabilidade e prevenção de fraudes.  

---

### 2.4. Custo Unitário por Análise de ART

Além dos custos totais apresentados, é fundamental calcular o **custo médio por ART analisada**, o que permite comparar a eficiência do processo manual em relação ao processo automatizado com o modelo de predição.

#### Situação atual (sem modelo)
- Volume médio anual de ARTs (2015–2025): **≈ 1.062.000**
- Tempo médio por análise manual: **0,5 h/ART**
- Custo-hora estimado do fiscal: **R$ 32,53/h**
- **Custo por ART analisada manualmente:**
0,5 x 32,53 ≈ R$ 16,27

Ou seja, cada ART analisada manualmente custa, em média, **R$ 16,27** ao CREA-SP.

---

#### Situação com o modelo preditivo
O custo unitário com automação depende diretamente do percentual de ARTs encaminhadas ao fiscal (p), já que apenas essas continuam a demandar análise manual. Considerando o custo anual de operação (infra + equipe) em torno de **R$ 100–116 mil**, temos:

- **Fórmula:**
Custo unitário (com modelo) = Custo anual total do projeto / N

- **Cálculo médio (N = 1.062.000 ARTs):**
  - Investimento anual ≈ **R$ 110.000**
  - Custo unitário ≈ **R$ 0,10 por ART**

---

#### Comparativo

| Situação                              | Custo médio por ART |
|---------------------------------------|---------------------|
| Processo manual                       | **R$ 16,27**        |
| Processo automatizado (com modelo)    | **~R$ 0,10**        |

---

#### Síntese
Com a automação, o custo unitário por ART cai de **R$ 16,27** para aproximadamente **R$ 0,10**, uma redução superior a **99%**. Essa métrica reforça o ganho de escala e eficiência do modelo: mesmo em cenários conservadores de adoção, o custo marginal por análise torna-se irrisório, validando a viabilidade econômica do sistema.

---

## 3. Estimativa de Impacto em Métricas de Negócio

A estimativa de impacto em métricas de negócio é um processo que busca quantificar, de forma objetiva, os efeitos esperados de um projeto ou tecnologia sobre os principais indicadores de desempenho de uma organização. Esses indicadores podem ser financeiros (receita, custos, ROI), operacionais (eficiência, produtividade, churn) ou estratégicos (satisfação do cliente, reputação da marca).

Segundo Horngren et al. (2013), a mensuração de impactos financeiros e operacionais é essencial para alinhar decisões de investimento com a geração de valor para o negócio, permitindo que gestores avaliem não apenas os custos de um projeto, mas também o potencial retorno em termos de competitividade e sustentabilidade.

No contexto deste projeto, a estimativa busca traduzir os benefícios da automação da triagem de ARTs em ganhos financeiros e operacionais para o CREA-SP, considerando diferentes cenários de adoção. Essa abordagem fornece uma base quantitativa para apoiar a tomada de decisão sobre a continuidade e expansão do modelo desenvolvido.

### 3.1. Projeção de Ganhos Diretos e Indiretos  

A projeção parte do volume histórico de ARTs disponibilizado pelo CREA-SP (vide gráfico **“ARTs lançadas por ano (2015–2025)”**), que indica média de **≈1,062 milhão de ARTs/ano**, com variação relevante ao longo do período (picos em 2023–2024 e queda na pandemia).  

<p align="center">
Figura 1 - Gráfico - ARTs lançadas por ano (2015–2025)
<br>
<img src="http://res.cloudinary.com/ddgzjcfwi/image/upload/v1758634065/ogkqw2caghdmdx8vghtf.png" alt="ARTs lançadas por ano (2015–2025)">  
<br>
Fonte: Autoria própria
</p>

#### **Premissas operacionais**  
- **Encaminhamento ao fiscal:** definido por **limiar ótimo por segmento**, calibrado a partir da **curva PR** e de **matriz de custo** (trade-off entre falso-positivo e falso-negativo), em vez de um threshold fixo (ex.: 50%).
- **Tempo manual atual:** **0,5 h/ART**.  
- **Salário médio fiscal (2023):** **R$ 5.204,91/mês** (Agente de Fiscalização CREA-SP).  
- **Custo-hora estimado:** R$ 5.204,91 ÷ 160h ≈ **R$ 32,53/h**.  

<img src="http://res.cloudinary.com/ddgzjcfwi/image/upload/v1758634585/fgixxkrhonuguqn0huyr.png" alt="Fórmula de economia direta" width="70%"/>


---

#### **Exemplos práticos**  

- **Ano médio (≈1,062M ARTs):**  
  - \(p = 10\%\) → economia ≈ **R$ 15,55 mi/ano**  
  - \(p = 20\%\) → economia ≈ **R$ 13,82 mi/ano**  
  - \(p = 40\%\) → economia ≈ **R$ 10,36 mi/ano**  

- **Ano de pico (2024: 2,008,573 ARTs):**  
  - \(p = 20\%\) → economia ≈ **R$ 26,14 mi/ano**  

- **Ano de baixa (2021: 172,317 ARTs):**  
  - \(p = 20\%\) → economia ≈ **R$ 2,24 mi/ano**  

Mesmo em cenários conservadores, a ordem de grandeza da economia permanece multimilionária.  

---

#### **Ganhos diretos (financeiramente mensuráveis)**  
1. **Redução de custo de triagem manual:** queda proporcional ao percentual de ARTs autoaprovadas.  
2. **Escalabilidade com custo marginal baixo:** o custo de processamento adicional tende a zero.  
3. **Produtividade qualificada:** fiscais direcionam tempo para casos críticos, auditorias e combate a fraudes.  

#### **Ganhos indiretos (estratégicos/de médio prazo)**  
- **Qualidade regulatória:** padronização e rastreabilidade aumentam consistência.  
- **Prevenção de fraudes:** priorização automática de alto risco aumenta taxa de detecção.  
- **Imagem institucional:** CREA-SP como referência em inovação regulatória (*regtech*).  
- **Experiência do profissional:** agilidade e confiabilidade reforçam legitimidade do Conselho.

**Ganho por prevenção de fraude (valor esperado).** Além da economia de triagem, o modelo aumenta a detecção de casos relevantes. O valor esperado pode ser estimado por:  

$$
Ganho_{fraude} = (TP_{modelo} - TP_{baseline}) \times D
$$

onde **D** é o dano médio de uma fraude e **TP** é o número de verdadeiros positivos. Reporte separado (para evitar double counting) e calcule bandas com π (prevalência) e intervalos de confiança.



### 3.2. Consideração de Cenários  

Projetar cenários é fundamental para reduzir incertezas e apoiar a tomada de decisão sobre a adoção de um modelo de inteligência artificial em escala. Conforme **Damodaran (2012)**, a análise de sensibilidade por cenários permite avaliar o impacto de diferentes premissas, mensurando tanto os riscos quanto os retornos esperados.  

No caso do CREA-SP, a principal variável de incerteza é a **fração de ARTs encaminhadas ao fiscal após a triagem automática**. Em outras palavras: mesmo que o modelo processe 100% das ARTs, quantas ainda precisarão de verificação manual por apresentarem probabilidade ≥ 50% de fraude?  


#### **Premissas Gerais**  

- **Volume médio anual de ARTs (2015–2025):** 1,062 milhão.  
- **Tempo médio por análise manual:** 0,5h por ART.  
- **Salário médio de Agente de Fiscalização (2023):** R$ 5.204,91/mês → ≈ R$ 32,53/h.  
- **Custo manual anual sem automação:**  
  \[
  1.062.000 \times 0,5h \times 32,53 ≈ R\$ 17,24 \text{ milhões}
  \]  
- **Custos do projeto no 1º ano:** R$ 35,6 mil (implementação piloto) + R$ 65–80 mil (operação) ≈ R$ 100–116 mil.  


#### **Cenário Otimista (10% encaminhadas)**  

- **ARTs manuais:** 106.200.  
- **Carga horária anual:** 53.100h.  
- **Custo pós-automação:** ≈ R$ 1,73 mi.  
- **Economia anual:** ≈ R$ 15,51 mi.  
- **Payback:** < 1 mês.  
- **ROI (ano 1):** superior a +1.000%.  

**Interpretação:** neste cenário, o modelo demonstra alta precisão e consegue filtrar corretamente 90% das ARTs, liberando fiscais quase exclusivamente para casos de alto risco. O impacto é massivo em eficiência, com o Conselho praticamente eliminando gargalos de triagem. Além dos ganhos financeiros, a percepção institucional seria de modernização radical do processo.  


#### **Cenário Conservador (20% encaminhadas)**  

- **ARTs manuais:** 212.400.  
- **Carga horária anual:** 106.200h.  
- **Custo pós-automação:** ≈ R$ 3,45 mi.  
- **Economia anual:** ≈ R$ 13,79 mi.  
- **Payback:** ~1,5 meses.  
- **ROI (ano 1):** superior a +1.000%.  

**Interpretação:** mesmo com um limiar menos eficiente (80% automatização), os ganhos permanecem expressivos. O CREA-SP ainda economiza quase 14 milhões por ano, valor que cobre dezenas de vezes o custo do projeto. Esse cenário pode ser considerado uma **estimativa realista mínima**, já que mesmo modelos com recall moderado tendem a filtrar ao menos 70–80% dos casos.  


#### **Cenário Pessimista (40% encaminhadas)**  

- **ARTs manuais:** 424.800.  
- **Carga horária anual:** 212.400h.  
- **Custo pós-automação:** ≈ R$ 6,90 mi.  
- **Economia anual:** ≈ R$ 10,34 mi.  
- **Payback:** ~2 meses.  
- **ROI (ano 1):** superior a +1.000%.  

**Interpretação:** mesmo em um cenário adverso, onde quase metade das ARTs ainda precisem ser analisadas manualmente, a economia é da ordem de **dez milhões por ano**. Esse resultado mostra que o projeto é financeiramente robusto e resiliente a falhas técnicas ou limitações iniciais do modelo.  

**Ajuste de rampa de adoção (Ano 1).** Na prática, há período de shadow/onboarding e curva de aprendizado. Para refletir captura parcial de benefícios no Ano 1, aplicamos um fator simples: **Q1: 25%**, **Q2: 50%**, **Q3: 75%**, **Q4: 100%**. Assim, o **payback “calendário”** passa de “dias” para **semanas/1–2 meses**, mantendo retorno excelente e mais aderente à operação pública.


#### **Tabela Comparativa**  

| Cenário     | % ARTs encaminhadas | ARTs manuais | Horas fiscais | Custo pós-automação | Economia anual | Payback | ROI (ano 1) |
|-------------|---------------------|---------------|---------------|----------------------|----------------|---------|-------------|
| Otimista    | 10%                 | 106.200       | 53.100 h      | R$ 1,73 mi           | R$ 15,51 mi    | < 1m    | > +1.000%   |
| Conservador | 20%                 | 212.400       | 106.200 h     | R$ 3,45 mi           | R$ 13,79 mi    | ~1,5m   | > +1.000%   |
| Pessimista  | 40%                 | 424.800       | 212.400 h     | R$ 6,90 mi           | R$ 10,34 mi    | ~2m     | > +1.000%   |


#### **Síntese Analítica**  

Mesmo no cenário mais desfavorável, os ganhos financeiros superam em mais de **100 vezes o custo total do projeto no primeiro ano**, com payback em questão de semanas. Isso mostra que o risco financeiro de adotar o modelo é praticamente nulo, restando apenas riscos de natureza técnica (acurácia do modelo, explicabilidade) e organizacional (adoção pelos fiscais).  

Além dos ganhos financeiros, deve-se considerar também:  
- **Robustez operacional:** o modelo cria escalabilidade para lidar com flutuações anuais (ex.: pico de 2,0 milhões de ARTs em 2024).  
- **Impacto institucional:** posiciona o CREA-SP como líder em inovação no setor público regulatório.  
- **Gestão de risco:** aumenta a detecção de fraudes e reduz passivos jurídicos.  

Assim, a automação da triagem de ARTs é viável em qualquer cenário, com impacto estratégico de longo prazo e retorno financeiro imediato.  


---

## 4. Retorno Financeiro  

O retorno financeiro de um projeto é tradicionalmente mensurado por indicadores como o **Payback** e o **Retorno sobre o Investimento (ROI)**. Segundo Ross, Westerfield e Jaffe (2013), esses indicadores permitem avaliar a viabilidade de projetos de investimento, comparando o custo inicial com os benefícios futuros. O **Payback** mede o tempo necessário para recuperar o capital investido, enquanto o **ROI** expressa a proporção do retorno líquido em relação ao investimento realizado.  

Aplicados ao caso do CREA-SP, esses instrumentos permitem estimar em quanto tempo a economia gerada pela automação da triagem de ARTs cobre o investimento inicial e qual a magnitude do retorno financeiro obtido.  

---

### 4.1. Cálculo do Payback  

**Definições:**  
- **N** = número de ARTs processadas por ano  
- **h** = tempo médio de análise manual por ART (0,5h)  
- **c** = custo-hora de um fiscal (R$ 32,53/h)  
- **p** = proporção de ARTs encaminhadas ao fiscal após a triagem automática  
- **I** = investimento inicial no projeto (≈ R$ 100–116 mil)  

**Fórmulas:**  
1. **Custo anual sem automação:**  
   `Custo_baseline = N × h × c`  

2. **Custo anual com automação:**  
   `Custo_pós = N × h × c × p`  

3. **Economia anual:**  
   `Economia = Custo_baseline − Custo_pós`  

4. **Payback em anos:**  
   `Payback = I / Economia`  

5. **Payback em dias:**  
   `Payback_dias = Payback × 365`  

**Resultados (N = 1.062.000; h = 0,5; c = 32,53):**  
- **Cenário Otimista (p = 10%)**  
  - Custo_pós ≈ R$ 1,73 mi  
  - Economia ≈ R$ 15,55 mi  
  - Payback: 2,3–2,7 dias  

- **Cenário Conservador (p = 20%)**  
  - Custo_pós ≈ R$ 3,45 mi  
  - Economia ≈ R$ 13,82 mi  
  - Payback: 2,6–3,1 dias  

- **Cenário Pessimista (p = 40%)**  
  - Custo_pós ≈ R$ 6,90 mi  
  - Economia ≈ R$ 10,36 mi  
  - Payback: 3,5–4,1 dias  

---

### 4.2. Estimativa de ROI  

**Fórmula:**  
`ROI (%) = ((Economia − I) / I) × 100`  

**Resultados (ano 1):**  
- **Cenário Otimista (p = 10%)**: ROI ≈ 13.300% a 15.400%  
- **Cenário Conservador (p = 20%)**: ROI ≈ 11.800% a 13.700%  
- **Cenário Pessimista (p = 40%)**: ROI ≈ 8.800% a 10.300%  

---

### Síntese  

- O **Payback** ocorre em menos de uma semana em qualquer cenário.  
- O **ROI** do primeiro ano ultrapassa 8.800% mesmo na situação mais conservadora.  
- A análise demonstra a robustez econômica do projeto de automação da triagem de ARTs, com ganhos expressivos em escala institucional.  

---


## 5. Pontos de Incerteza e Variáveis Críticas

### 5.1. Importância da Seção
Os resultados financeiros projetados nas seções 3 e 4 dependem diretamente de um conjunto de **variáveis técnicas, operacionais e comportamentais**. Nesta seção, identificamos os principais fatores de incerteza do projeto, explicitamos **como** cada um pode afetar **payback/ROI** e a operação diária, e propomos **mecanismos práticos de monitoramento e mitigação** alinhados ao que já foi feito (EDA, user stories, wireframes, protótipo web, pipeline de dados e métricas AUC/ROC, F1, precisão e recall).

> Notação usada ao longo da análise:  
> **N** = volume anual de ARTs | **h** = tempo médio manual por ART | **c** = custo-hora do fiscal | **p** = % de ARTs encaminhadas ao fiscal após triagem automática.  
> Economia anual ≈ **N × h × c × (1 − p)**.

---

### 5.2. Incertezas e Variáveis Críticas

A tabela a seguir resume riscos, impacto e propostas de mitigação:

| # | Risco / Variável crítica | Efeito no negócio/métricas | Sinais/Indicadores de alerta | Prob. | Impacto | Mitigações propostas | Responsável sugerido |
|---|---|---|---|:--:|:--:|---|---|
| 1 | **Qualidade & completude dos dados** | Degrada precisão/recall; aumenta falsos positivos/negativos; eleva **p** (mais casos encaminhados) → reduz economia. | % de nulos, outliers, duplicidades; variações bruscas em EDA. | Alta | Alta | Regras de validação, deduplicação, máscaras, enrich de CEP↔cidade. | Dados/ML |
| 2 | **Rotulagem & representatividade** | Rótulos ruins → modelo aprende errado. Thresholds/calibração perdem validade. | Concordância baixa entre analistas; dataset desbalanceado. | Média | Alta | Amostragem estratificada, revisão de conjunto “ouro”, concordância interavaliadores. | Dados/Negócios |
| 3 | **Deriva de dados/conceito** | Reduz performance em produção; aumenta **p**; reduz confiança. | PSI/KS altos; queda de recall; mudanças de regra. | Média | Alta | Monitorar PSI; gatilhos de retreino; versionamento de esquema. | Dados/ML |
| 4 | **Desempenho do modelo** | Afeta quantos casos vão à fila (**p**). | Queda de F1/recall; curva de confiabilidade divergente. | Média | Alta | Shadow mode; calibração isotônica; revisão de limiares por segmento. | ML/Produto |
| 5 | **Adoção pelos fiscais** | Sem uso real não há economia; risco de dupla checagem. | % de logins, consultas, overrides, feedbacks críticos. | Média | Alta | Onboarding curto, explicabilidade focada, canal in-app de feedback. | Produto/UX |
| 6 | **Integração com sistemas legados** | Export/import manual → retrabalho e erro. | Pedidos de exportação; inconsistência entre relatórios. | Média | Média | Export padronizado; integração mínima apenas após validação. | Produto/TI |
| 7 | **Privacidade & auditoria** | Incidente de privacidade paralisa operação. | Acessos fora de perfil; logs ausentes; tentativas de exportar PII. | Baixa | Alta | RBAC, logs imutáveis, export sem PII, revisões periódicas. | TI/Segurança |
| 8 | **Disponibilidade & custo infra** | Picos de volume elevam custo ou afetam SLA. | Jobs atrasando; faturas fora da previsão. | Média | Média | Autoscaling com limites, alertas de custo, batch noturno. | TI |
| 9 | **Segurança da informação** | Vazamento paralisa solução; risco institucional. | Credenciais expostas; acessos externos. | Baixa | Alta | Repos privados, secrets vault, scanning de dependências. | TI/Segurança |
| 10 | **Equidade setorial/regional (fairness & compliance)** | Ajustes de fairness podem elevar **p** (mais casos para análise) e/ou reduzir recall em segmentos sensíveis; impacto financeiro via aumento de re-trabalho/atrasos. | Diferenças de taxa não explicadas por base rate; reclamações recorrentes; auditorias internas. | Média | Média | Painéis de fairness, thresholds/penalização por segmento, revisão com especialistas; **considerar penalidade de +5–10% em p** nos cenários de conformidade. | Dados/Negócios |
| 11 | **Mudanças regulatórias/formulário** | Quebra de features; retrabalho no pipeline. | Campos novos; aumento de nulos. | Média | Média | Schema versioning; camada de mapeamento; testes de contrato. | Dados/TI |
| 12 | **Premissas financeiras (c e h) — padronização em faixas** | Variações de **c** (custo-hora) e **h** (tempo por ART) alteram ROI/Payback linearmente; risco de superestimar benefícios. | Divergência entre “salário direto” e TCO; falta de consenso entre áreas. | Média | Alta | Padronizar **três camadas de c**: **c_low = R$ 32,53/h**, **c_mid = R$ 55–65/h**, **c_high = R$ 90–100/h**; confirmar **h = 0,5h**; recalcular cenários em **bandas**. | Finanças/Operação |


> Observação: em 2.3 foi usado **R$ 92/h** como custo do fiscal; em 3–4, **R$ 32,53/h**. Essa diferença é **variável crítica** (item #12). Deve-se escolher um único critério.

---

### 5.3. Sensibilidade Financeira

\[
\textbf{Economia} = N \times h \times c \times (1 - p)
\]

- **Sensibilidade a c (custo-hora):** +10% em **c** → +10% na economia.  
- **Sensibilidade a h (tempo por ART):** +10% em **h** → +10% na economia.  
- **Sensibilidade a p (% encaminhadas):** aumento de **p** reduz economia na mesma ordem do baseline.

**Conclusão:** **p** (desempenho/adoção) é o fator mais crítico.  

---

### 5.4. Plano de Monitoramento (KRIs/KPIs)

**Dados & Modelo**
- KRI-D1: % de nulos por campo-chave.  
- KRI-D2: PSI/KS vs treino.  
- KPI-M1: AUC/ROC; KPI-M2: F1; KPI-M3: recall@k; KPI-M4: calibração.  

**Operação & Adoção**
- KPI-O1: **p** (% encaminhadas) semanal.  
- KPI-O2: tempo médio de análise manual.  
- KPI-O3: uso das telas/filtros.  
- KRI-O1: backlog de fila acima do limite.  

**Governança & Segurança**
- KRI-G1: acessos fora de perfil.  
- KRI-G2: tentativas de exportar PII.  
- KRI-G3: vulnerabilidades críticas.  

---

### 5.5. Critérios de Go/No-Go

- **Shadow pilot:** métricas estáveis ≥ 4 semanas; p controlado; sem incidentes de privacidade.  
- **Piloto operacional:** adoção ≥ meta; recall sem vieses; feedback positivo.  
- **Expansão:** backlog ≤ limite; tempos de resposta OK; incidentes = 0.  

---

### 5.6. Riscos Residuais e Planos de Contingência

- **Técnico:** queda de recall por eventos externos → fallback + retreino rápido.  
- **Organizacional:** resistência de fiscais → sessões de escuta + ajustes de UX.  
- **Privacidade:** vazamento → export sem PII + bloqueio técnico.  
- **Financeiro:** variação de custos cloud → buffer orçamentário + alertas de custo.  

---

### 5.7. Decisões Necessárias Antes da Escala

1. Definir premissa única para **c** e **h** (custo-hora e tempo por ART).  
2. Estabelecer meta de **p** (% encaminhadas) e limite de fila.  
3. Criar calendário de retreino/calibração.  
4. Atribuir papéis (RACI) de monitoramento/resposta.  
5. Formalizar política de acesso e retenção.  

---

### 5.8. Síntese

Os maiores riscos para o retorno do projeto são:  
- **Qualidade/deriva dos dados**  
- **Adoção e uso real pelos fiscais** (que determinam **p**)  
- **Padronização das premissas financeiras (c e h)**  

Com monitoramento estruturado (KRIs/KPIs), thresholds definidos e plano de retreino/adoção, o projeto permanece **economicamente robusto** e **operacionalmente escalável**.


---


## 6. Conclusões e Recomendações

### 6.1 Conclusões

1. **Viabilidade econômica robusta.** A automação da triagem de ARTs apresenta **payback inferior a uma semana** e **ROI > 8.800% no ano 1** mesmo no cenário conservador, considerando ~1,062M ARTs/ano e custo-hora de fiscal de R$ 32,53/h. A relação benefício–custo permanece altamente favorável mesmo com **p** (percentual de ARTs encaminhadas ao fiscal) em 40%.

2. **Motor do valor = redução de triagem manual.** O ganho financeiro é diretamente proporcional a (1 − **p**). Portanto, **adoção pelos fiscais**, **desempenho/calibração do modelo** e **qualidade/deriva dos dados** são as variáveis com maior elasticidade sobre a economia anual.

3. **Custo operacional baixo e previsível.** A operação estimada em **R$ 5,4–6,8 mil/mês** (infra + pessoal parcial) é pequena frente à economia projetada, permitindo escala com risco financeiro limitado.

4. **Risco principal é não técnico.** A viabilidade econômica é clara; os riscos relevantes concentram-se em **governança de dados/privacidade**, **aderência do time de fiscalização** e **padronização de premissas financeiras** (custo-hora e tempo por ART) para manter coerência das projeções.

5. **Base para melhoria contínua.** O protótipo e as user stories/wireframes já cobrem o essencial para um **piloto operacional** com monitoramento de KRIs/KPIs (adoção, recall, p, PSI/deriva, tempo de análise), viabilizando ciclo de **retreino/calibração** e ajustes de UX.

---

### 6.2 Recomendações

**A. Decisões imediatas (antes do piloto operacional)**  
1. **Congelar premissas financeiras**: escolher **um** custo-hora (R$ 32,53/h ou R$ 92/h) e **um** tempo médio por ART (0,5 h) para padronizar cenários e relatórios.  
2. **Meta de encaminhamento (p)**: fixar meta inicial **p ≤ 20%** (revisável por segmento/região) e limites de fila por semana.  
3. **Política de acesso & privacidade**: RBAC por perfil, logs imutáveis e **export sem PII** desde o dia zero.  
4. **Plano de retreino/calibração**: cronograma trimestral (ou antecipado por gatilhos de deriva via PSI/KS) com versionamento de dados/modelo.  
5. **RACI operacional**: definir responsáveis por Dados/ML, Operação/TI, Produto/UX e Governança, com SLAs de resposta a alertas.

**B. Piloto operacional (8–12 semanas)**  
1. **Shadow mode (2–4 semanas)**: rodar o modelo em paralelo, medir **p**, recall/F1, calibração e PSI; ajustar limiares (globais/segmentados).  
2. **Fase assistida (4–8 semanas)**: liberar decisão assistida ao fiscal com **explicabilidade sucinta** e feedback in-app (aceita/ajusta/motivo).  
3. **Onboarding & adoção**: mini-tour e material curto (vídeo 3–5 min). Meta: **≥ 80% dos fiscais ativos logando semanalmente**.  
4. **Relatórios semanais**: (i) uso/adoção; (ii) qualidade de dados (nulos/outliers); (iii) desempenho do modelo; (iv) fila e tempos; (v) incidentes de segurança/privacidade = 0.

**C. Critérios de Go/No-Go para expansão**  
- **Adoção**: ≥ 70% dos fiscais ativos usando semanalmente e ≥ 80% das triagens iniciadas na ferramenta.  
- **Desempenho**: **p ≤ 20%** (ou meta local por segmento) com **recall** dentro do alvo e curva de confiabilidade estável.  
- **Operação**: backlog ≤ limite definido, tempos de resposta dentro do SLA, **incidentes de privacidade = 0**.  
- **Economia**: economia anualizada ≥ 10× o custo operacional anual estimado.

**D. Escala controlada (após Go)**  
1. **Expansão por ondas**: por região/tipo de obra, com thresholds específicos quando necessário.  
2. **Governança contínua**: comitê mensal (Dados/ML, Operação, Jurídico/Privacidade, Produto), revisão de KRIs/KPIs e plano de retreino.  
3. **Manutenção evolutiva**: pacote trimestral (64h) priorizando: explicabilidade útil, fairness/segmentação e melhorias de UX que reduzam over-rides.

**E. Riscos & mitigação prioritários**  
- **Deriva/qualidade de dados**: monitorar PSI/KS; gatilhos para retreino; testes de contrato em integrações; mapeamento de schema.  
- **Adoção/uso real**: UX de explicabilidade focada, feedback in-app, sessões de escuta quinzenais com fiscais na fase piloto.  
- **Custos cloud**: alertas de custo e limites; batch noturno quando possível; dimensionamento automático com teto.  
- **Privacidade/segurança**: RBAC, logs, repositórios privados, vault de segredos, varredura de dependências; revisão trimestral.

**F. Comunicação executiva**  
- **Painel trimestral** ao patrocinador com: economia realizada (vs. baseline), p, recall, adoção, incidentes (zero), e próximos entregáveis.  
- **One-pager** de benefícios tangíveis (tempo economizado, backlogs reduzidos, casos críticos priorizados) para reforço institucional.

---

**Mensagem final:** Recomenda-se **seguir para piloto operacional** com metas claras de **p**, **adoção** e **governança de dados**, mantendo retreino/calibração sob gatilhos e pacote trimestral de evolução. A evidência financeira demonstra que o risco é baixo e o impacto, alto e imediato; a disciplina operacional garantirá que o valor projetado se materialize de forma sustentável.

---

## 7. Referências  



- SALARYEXPERT. *Computer Software Engineer Salary in Brazil*. Disponível em: [https://www.salaryexpert.com/salary/job/computer-software-engineer/brazil](https://www.salaryexpert.com/salary/job/computer-software-engineer/brazil). Acesso em: 18 set. 2025.
- SALARYEXPERT. *UX Designer Salary in Brazil*. Disponível em: [https://www.salaryexpert.com/salary/job/ux-designer/brazil](https://www.salaryexpert.com/salary/job/ux-designer/brazil). Acesso em: 18 set. 2025.
- ERI ECONOMIC RESEARCH INSTITUTE. *Consultant Salary in Brazil*. Disponível em: [https://www.erieri.com/salary/job/consultant/brazil](https://www.erieri.com/salary/job/consultant/brazil). Acesso em: 18 set. 2025.
- AMAZON WEB SERVICES (AWS). *Pricing Calculator – Amazon EC2 and S3 (São Paulo region)*. Disponível em: [https://aws.amazon.com/pricing](https://aws.amazon.com/pricing). Acesso em: 18 set. 2025.
- GOOGLE CLOUD. *Cloud Storage Pricing*. Disponível em: [https://cloud.google.com/storage/pricing](https://cloud.google.com/storage/pricing). Acesso em: 18 set. 2025.
- HORNGREN, Charles T.; DATAR, Srikant M.; RAJAN, Madhav V. *Cost Accounting: A Managerial Emphasis*. 15. ed. Harlow: Pearson, 2014. Acesso em: 19 set. 2025.
- PROJECT MANAGEMENT INSTITUTE (PMI). *A Guide to the Project Management Body of Knowledge (PMBOK® Guide)*. 6. ed. Newtown Square, PA: Project Management Institute, 2017. Disponível em: [https://www.pmi.org/standards/pmbok](https://www.pmi.org/standards/pmbok). Acesso em: 19 set. 2025.
- AXELOS. *ITIL Foundation: ITIL 4 Edition*. London: The Stationery Office, 2019. Disponível em: [https://www.axelos.com/certifications/itil-service-management](https://www.axelos.com/certifications/itil-service-management). Acesso em: 19 set. 2025.
- MANKIW, N. Gregory. *Principles of Economics*. 10. ed. Boston: Cengage Learning, 2024. Disponível em: [https://faculty.cengage.com/works/9780357722718](https://faculty.cengage.com/works/9780357722718). Acesso em: 19 set. 2025.
- HORNGREN, Charles T.; SUNDEM, Gary L.; STRATTON, William O.; BURGSTAHLER, David; SCHATZBERG, Jeff. Introduction to Management Accounting. 16th ed. Boston: Pearson Education, 2013.
- ROSS, Stephen A.; WESTERFIELD, Randolph W.; JAFFE, Jeffrey F. *Administração financeira corporativa*. 10. ed. Porto Alegre: AMGH, 2013.

**Nota de preços/Região.** Valores de infraestrutura consultados em **setembro/2025** para a região **sa-east-1 (São Paulo)**. Preços de cloud são cotados em **USD** e podem variar por câmbio e consumo. As estimativas deste documento consideram patamares médios e uso 24/7 para componentes principais.
