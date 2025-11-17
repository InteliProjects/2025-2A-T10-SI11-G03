# Sumário
1. [Canvas Proposta de Valor](#1-canvas-proposta-de-valor)  
2. [Matriz de Risco](#2-matriz-de-risco)  
3. [Personas e Antipersonas](#3-personas-e-antipersonas)  
4. [Jornada de Usuário](#4-jornada-de-usuário)  
5. [User Stories](#5-user-stories)  
6. [Wireframes](#6-wireframes)  
7. [Análise de Usabilidade no Front-End](#7-análise-de-usabilidade-no-front-end)  
8. [Análise Pestel](#8-análise-pestel)  
9. [Business Model Canvas](#9-business-model-canvas)  
10. [Análise Financeira](#10-análise-financeira)  
11. [Exploratória dos Dados (AED)](#11-exploratória-dos-dados-aed)  
12. [Unificação dos Dados](#12-unificação-dos-dados)  
13. [Relatório de Análise Exploratória (EDA) e Preparação de Dados](#13-relatório-de-análise-exploratória-eda-e-preparação-de-dados)  
14. [Arquitetura do Modelo de Rede Neural](#14-arquitetura-do-modelo-de-rede-neural)  
15. [Relatório da Sprint 2](#15-relatório-da-sprint-2)  
16. [Documentação do Modelo de Deep Learning](#16-documentação-do-modelo-de-deep-learning)  
17. [Relatório Modelo 2 - CatBoost + LightGBM](#17-relatório-modelo-2---catboost--lightgbm)  
18. [Protótipos de Alta Fidelidade - Sistema de Análise de Fraudes em ARTs](#18-protótipos-de-alta-fidelidade---sistema-de-análise-de-fraudes-em-arts)  
19. [Relatório Consolidado de Avaliação de Modelos de Detecção de Fraudes](#19-relatório-consolidado-de-avaliação-de-modelos-de-detecção-de-fraudes)  
20. [Relatório da Primeira Versão do Front-End](#20-relatório-da-primeira-versão-do-front-end)  
21. [Relatório Técnico de Otimização de Modelo de Rede Neural para Detecção de Fraude em Anotações de Responsabilidade Técnica (ARTs)](#21-relatório-técnico-de-otimização-de-modelo-de-rede-neural-para-detecção-de-fraude-em-anotações-de-responsabilidade-técnica-arts)  
22. [Referências Bibliográficas](#22-referências-bibliográficas)  

---



# 1. Canvas Proposta de Valor

### Introdução

&emsp;O Value Proposition Canvas (VPC), é uma ferramenta que permite o desenvolvimento e o posicionamento de produtos e serviços em alinhamento com as necessidades e desejos dos clientes. Sua importância reside na capacidade de proporcionar uma compreensão clara e visual de como uma solução gera valor, garantindo que o que está sendo desenvolvido realmente resolve problemas e atende a expectativas reais. O VPC se divide em duas partes centrais: o Perfil do Cliente, que busca entender suas tarefas, dores e ganhos, e o Mapa de Valor, que descreve como os produtos, serviços e suas funcionalidades aliviam essas dores e criam esses ganhos.

&emsp;No contexto do projeto, o Value Proposition Canvas foi aplicado para estruturar o desenvolvimento de uma solução inovadora para o Sistema Confea/Crea, focada na análise de veracidade das Anotações de Responsabilidade Técnica (ARTs). A solução visa automatizar o processo de fiscalização, que atualmente enfrenta desafios de eficiência em larga escala. O cliente, nesse cenário, é o próprio sistema de fiscalização do Confea/Crea, que tem como tarefa fundamental selecionar ARTs para fiscalização e identificar irregularidades.

### Segmento do Cliente (Customer Segments)  

#### Trabalho a ser Feito (Customer Job)  
&emsp;As tarefas principais são **"Selecionar ARTs para fiscalização"** e **"Identificar irregularidades ou comportamentos atípicos nos registros das ARTs"**.  

#### Dores (Pains)  
&emsp;O processo atual é manual, demorado e trabalhoso. A seleção de ARTs para fiscalização baseia-se em critérios subjetivos, amostragens manuais e denúncias, o que gera ineficiência. Além disso, há uma grande dificuldade em analisar o vasto volume de dados históricos, que são heterogêneos e, muitas vezes, não estruturados.  

#### Ganhos (Gains)  
&emsp;O cliente busca um **"aumento da escalabilidade e assertividade nas análises da veracidade das ARTs"**.  

&emsp;Deseja atuar de forma preventiva, identificando padrões de fraude antes que se tornem um problema maior. Outro ganho esperado é a obtenção de maior **"transparência nas análises"**, compreendendo os fatores que levam o sistema a classificar uma ART como suspeita.  

### Proposta de Valor (Value Proposition)  

#### Produtos e Serviços (Products & Services)  
&emsp;O projeto propõe o desenvolvimento de **"ferramentas de deep learning capazes de automatizar as análises de veracidade das ARTs"**.  

#### Aliviadores de Dores (Pain Relievers)  
&emsp;A solução **"automatiza a detecção de ARTs suspeitas, eliminando o processo manual, subjetivo e trabalhoso"**.  
&emsp;Além disso, **"estrutura e organiza os dados históricos e processos investigativos, tornando-os úteis para análise"**, atacando diretamente a dor da análise de dados volumosos e desestruturados.  

#### Criadores de Ganhos (Gain Creators)  
&emsp;A proposta de valor inclui um modelo de deep learning capaz de analisar um grande volume de ARTs de forma automatizada e rápida, o que promove a escalabilidade e a assertividade desejadas.  
&emsp;O sistema também terá a capacidade de **"entender padrões de fraude ainda não descobertos"**, permitindo a atuação preventiva.  
&emsp;Por fim, o modelo **"toma decisões de fiscalização baseadas em dados quantitativos e evidências"**, garantindo a transparência e a objetividade que o cliente deseja.  

### Conclusão  
&emsp;O Value Proposition Canvas demonstra uma conexão entre os desafios enfrentados pelo sistema Confea/Crea e a solução proposta. O projeto não se limita a oferecer uma nova ferramenta, mas sim a entregar uma proposta de valor que ataca diretamente as ineficiências e os pontos de dor do processo atual de fiscalização de ARTs. Ao substituir um método manual, subjetivo e demorado por um sistema automatizado, rápido e baseado em evidências, a solução não apenas alivia as frustrações existentes, mas também gera ganhos significativos em termos de assertividade, escalabilidade e capacidade de atuação preventiva. A implementação de um modelo de deep learning transformará a maneira como o Confea/Crea realiza suas fiscalizações, permitindo uma análise mais profunda e inteligente de um grande volume de dados. Isso resultará em um processo mais eficiente e transparente na identificação de irregularidades, cumprindo assim sua missão com maior excelência e segurança para a sociedade.

<br>
<div align="center">
<sub>Figura 1 - Canvas Proposta de Valor</sub>
<img src="../../assets/Value Proposition Canvas.jpg" 
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025)</sup>
</div>
<br>

# 2. Matriz de Risco

&emsp;Durante o desenvolvimento de um projeto, é essencial considerar não apenas os aspectos técnicos e operacionais, mas também os riscos envolvidos em cada etapa. A matriz de riscos é uma ferramenta estratégica utilizada para mapear eventos que podem comprometer o andamento da equipe, avaliando tanto a probabilidade quanto o impacto desses riscos.  

&emsp;Além de facilitar essa análise, a matriz também serve como base para a construção de planos de ação, que estabelecem medidas preventivas, estratégias de resposta e a designação de responsáveis. Dessa forma, a equipe consegue se organizar para mitigar problemas antes que comprometam os resultados. A proposta é transformar possíveis obstáculos em pontos de atenção gerenciáveis, promovendo um ambiente de trabalho mais eficiente e resiliente (PMI, 2017).  

<p align="center">
Figura 2 - Matriz de Riscos 
<br>
<img src="https://res.cloudinary.com/dgjhlonmk/image/upload/matrizderisco_ezkt5q.jpg">  
<br>
Fonte: Autoria própria
</p>


---

### Plano de Contingência para os Riscos

#### Atrasos no cronograma de desenvolvimento  
**Prevenção:** Estabelecer um cronograma com datas intermediárias e revisões.  
**Reação:** Reorganizar prioridades e redistribuir tarefas.  
**Responsável:** Daniel

#### Viés no modelo preditivo  
**Prevenção:** Balancear os dados e revisar a diversidade dos rótulos.  
**Reação:** Retrain com amostragem equilibrada e técnicas de fairness.  
**Responsável:** João Pedro

#### Modelo preditivo com lógica simplista que não reflete a realidade dos casos  
**Prevenção:** Validar resultados constantemente durante o desenvolvimento.  
**Reação:** Reestruturar o modelo e revisar features.  
**Responsável:** João Pedro

#### Carência técnica da equipe  
**Prevenção:** Promover estudos e uso de materiais complementares.  
**Reação:** Buscar apoio do orientador e professores.  
**Responsável:** Michel

#### Ausência de membros do grupo  
**Prevenção:** Comprometimento firmado em reuniões iniciais.  
**Reação:** Redefinir responsabilidades em equipe.  
**Responsável:** Celine

#### Falta de qualidade na preparação e tratamento dos dados  
**Prevenção:** Definir padrões claros de limpeza e validação.  
**Reação:** Revisar pipeline de dados com apoio do orientador.  
**Responsável:** Thiago

#### Má distribuição das tarefas  
**Prevenção:** Fazer planejamento conjunto e grooming eficaz.  
**Reação:** Redistribuição imediata das tarefas.  
**Responsável:** Thiago

#### Projeto não se adequar aos padrões do Escritório de Projetos  
**Prevenção:** Acompanhar checklist e exemplos fornecidos.  
**Reação:** Corrigir entregáveis com base no feedback.  
**Responsável:** Daniel

#### Dados históricos com inconsistências ou baixa qualidade  
**Prevenção:** Criar filtros e métricas de confiabilidade para os dados.  
**Reação:** Substituir ou complementar com outros dados.  
**Responsável:** Samuel

#### Falta de dedicação dos membros  
**Prevenção:** Definir metas semanais claras.  
**Reação:** Conversa individual e redistribuição de tarefas.  
**Responsável:** Samuel

#### Desentendimento entre integrantes do grupo  
**Prevenção:** Estimular comunicação respeitosa e alinhamento frequente.  
**Reação:** Mediação com apoio do orientador.  
**Responsável:** Celine

#### Má utilização das plataformas de desenvolvimento (GitHub, Trello, outros)  
**Prevenção:** Definir padrões e treinamentos básicos.  
**Reação:** Revisar workflows e reapresentar boas práticas à equipe.  
**Responsável:** Michel

#### Mudança no escopo do projeto  
**Prevenção:** Validar escopo com stakeholders periodicamente.  
**Reação:** Atualizar backlog e comunicar alteração à equipe.  
**Responsável:** João Pedro

#### Dificuldade na extração de informações de documentos não estruturados  
**Prevenção:** Testar ferramentas de OCR/PNL.  
**Reação:** Realizar extração manual seletiva (último caso).  
**Responsável:** Michel

#### Vazamento de informações sensíveis nos dados utilizados  
**Prevenção:** Aplicar anonimização.  
**Reação:** Revisar as políticas de segurança.  
**Responsável:** Daniel

---

&emsp;A partir da estrutura apresentada, o Grupo 3 assume uma postura proativa diante dos riscos identificados. Com planos de ação bem definidos e uma divisão clara de responsabilidades, a equipe busca minimizar imprevistos e manter o foco na entrega de valor ao longo do projeto. A gestão eficaz desses riscos contribui diretamente para a sustentabilidade, qualidade e sucesso da solução desenvolvida.


# 3. Personas e Antipersonas


No desenvolvimento do sistema de análise preditiva de ARTs (Anotações de Responsabilidade Técnica) do CREA-SP, conhecer as personas e antipersonas envolvidas é essencial, pois elas representam as necessidades e os desafios enfrentados pelos stakeholders. 

As **personas** podem ser entendidas como “arquétipos fictícios de usuários finais que representam suas características, necessidades e comportamentos” (Nielsen Norman Group, 2022), sendo utilizadas para guiar a tomada de decisões de design e implementação. Já as **antipersonas** são representações de perfis de usuários que, por suas características, motivações ou comportamentos, não fazem parte do público-alvo e podem até comprometer o uso adequado do sistema. A definição desses dois perfis permite não apenas compreender melhor os potenciais usuários, mas também mapear riscos e evitar armadilhas de design, contribuindo para um sistema mais robusto e eficiente.




## Persona 1 - Fiscal de ARTs  
<p align="center">
Figura 3 - Persona 1  
<br>
<img src="https://res.cloudinary.com/dgjhlonmk/image/upload/v1755439712/persona1_u40rbe.png" alt="Persona 1">  
<br>
Fonte: Autoria própria
</p>

**Nome:** Marcos Oliveira  
**Função:** Auditor de ARTs no CREA-SP  
**Idade:** 42 anos  
**Localização:** São Paulo – SP  
**Perfil socioeconômico:** Classe média alta  
**Formação:** Engenharia Civil  
**Letramento digital:** Médio-alto  

Marcos trabalha no CREA-SP há oito anos e já passou por diversas áreas da fiscalização. Conhece bem os processos, mas sente que o volume crescente de ARTs dificulta priorizar quais casos investigar. Sem ferramentas de análise avançada, depende de planilhas, buscas manuais e do próprio conhecimento acumulado. É comprometido com a segurança e a ética profissional, mas enfrenta frustração por não conseguir investigar todos os casos relevantes no tempo necessário. No tempo livre, gosta de trilhas e fotografia.

### Pontos Importantes:
- **Dores:** Volume excessivo de ARTs emitidas diariamente, difícil filtrar casos críticos.
- **Necessidades:** Dados estruturados e fáceis de consultar, saber rapidamente quais ARTs têm maior probabilidade de irregularidade.
- **Desejos:** Aumentar a assertividade nas auditorias, reduzir o retrabalho e erros por falta de informação, ser reconhecido pela eficiência no trabalho.

---

## Persona 2 - Analista de Inovações
<p align="center">
Figura 4 - Persona 2  
<br>
<img src="https://res.cloudinary.com/dgjhlonmk/image/upload/persona2_atudwh.png" alt="Persona 2">  
<br>
Fonte: Autoria própria
</p>

**Nome:** Fernanda Souza  
**Função:** Analista de Inovação  
**Idade:** 32 anos  
**Localização:** São Paulo – SP  
**Perfil socioeconômico:** Classe média alta  
**Formação:** Eng. de Produção | Pós-graduação em Inovação e Ciência de Dados  
**Letramento digital:** Alto  

Fernanda atua há 5 anos com transformação digital e melhoria de processos no CREA-SP. Costuma mapear problemas, priorizar oportunidades e acompanhar pilotos que possam gerar ganho real para as áreas. Para projetos ligados à fiscalização, apoia a organização de dados e a avaliação de soluções que tornem a análise menos empírica e mais explicável. Conecta times de auditoria, TI/dados e gestão e se preocupa com viabilidade, transparência e documentação. Estrutura processos e integra dados para facilitar a atuação das áreas de fiscalização.

### Pontos Importantes:
- **Dores:** Informações dispersas (tabelas, PDFs, textos) e pouca padronização, dificuldade de explicar por que um caso foi priorizado.
- **Necessidades:** Base de dados organizada e reutilizável, sinalização de risco com explicações (fatores que pesaram), visão simples para auditoria.
- **Desejos:** Transformar padrões detectados em melhorias de formulário/UX e regras de validação, facilitar integração futura com sistemas internos, obter feedbacks rápidos e constantes.

---

## Antipersona - Caneteira
<p align="center">
Figura 5 - Antipersona
<br>
<img src="https://res.cloudinary.com/dgjhlonmk/image/upload/antipersona_u4fqnv.png" alt="Antipersona">  
<br>
Fonte: Autoria própria
</p>

**Nome:** Patrícia Almeida  
**Idade:** 35 anos  
**Localização:** Interior de SP  
**Formação:** Engenharia de Alimentos  
**Perfil socioeconômico:** Classe média alta  
**Letramento digital:** Alto  

Patrícia é formada em Engenharia de Alimentos e atua oferecendo emissão de ARTs em diferentes áreas, sem acompanhamento técnico, atendendo clientes que buscam agilizar trâmites e regularizações. Iniciou prestando esse serviço para conhecidos e hoje mantém uma rede fixa de clientes. Possui CREA ativo e baseia sua atuação no conhecimento adquirido na graduação e em experiências informais. Não possui histórico formal de advertências ou denúncias no CREA-SP.

### Pontos Importantes:
- **Dores:** Emissão de ARTs de forma negligente, com foco na quantidade e não na qualidade.
- **Necessidades:** Minimizar os custos e o tempo para manter uma rede de clientes.
- **Desejos:** Evitar fiscalização e ser reconhecida pela rapidez no serviço.

---


As personas e antipersonas desenvolvidas demonstram diferentes desafios e oportunidades no processo de emissão e fiscalização de ARTs. Enquanto as personas, como Marcos e Fernanda, buscam soluções mais precisas, ágeis e baseadas em dados, a antipersona de Patrícia expõe os riscos associados à emissão irresponsável de ARTs, evidenciando a necessidade de medidas preventivas e de um sistema mais rigoroso para garantir a integridade do processo. O entendimento dessas figuras ajuda a moldar o sistema preditivo, assegurando que ele atenda às necessidades de fiscalização de maneira eficiente e proteja contra práticas fraudulentas.

# 4. Jornada de Usuário

A análise da jornada de usuário, em conjunto com o desenvolvimento das personas e antipersonas, constitui um recurso metodológico relevante para a compreensão da experiência dos diferentes atores envolvidos no processo de emissão, fiscalização e inovação relacionada às Anotações de Responsabilidade Técnica (ARTs). Segundo Cooper et al. (2014), a representação das jornadas possibilita identificar não apenas os pontos de contato com os sistemas, mas também as dores, necessidades e oportunidades que emergem no decorrer do fluxo de interação.  

No presente estudo, foram mapeadas as jornadas de três perfis: **Fernanda (Analista de Inovação)**, **Patrícia (Antipersona - "Caneteira")** e **Marcos (Fiscal de ARTs)**. A sistematização desses percursos permite compreender os desafios vivenciados por cada grupo e delinear caminhos para o aperfeiçoamento do sistema preditivo em desenvolvimento.

---

## Jornada do Marcos – Fiscal de ARTs  

<p align="center">
Figura 6 - Jornada do Usuário - Marcos
<br>
<img src="https://res.cloudinary.com/ddgzjcfwi/image/upload/v1755476485/jornada_marcos_htggz2.jpg" alt="Antipersona">  
<br>
Fonte: Autoria própria
</p>

A jornada de Marcos inicia-se de forma positiva, com a recepção de informações da obra e contato direto com clientes. No entanto, com o avanço do fluxo, sua experiência se torna progressivamente mais desgastante. O **preenchimento das ARTs em plataformas pouco intuitivas**, somado à presença de campos sem definição clara, torna o trabalho burocrático e sujeito a falhas.  

No momento do pagamento, Marcos enfrenta insegurança pela ausência de um **meio oficial validado pelo CREA-SP**, o que gera retrabalho e incertezas. Já na fase final de acompanhamento da obra, o processo se torna oneroso, pois exige deslocamentos frequentes para monitoramento, aumentando a sobrecarga do fiscal e reduzindo a eficiência da fiscalização.  

Essa trajetória ilustra como **ferramentas tecnológicas limitadas impactam diretamente a efetividade da atuação fiscalizatória**, conforme destacado por Shneiderman et al. (2016), ao abordar a relação entre usabilidade e desempenho em sistemas críticos.  

**Oportunidades identificadas:** otimização da plataforma digital, desenvolvimento de meios de monitoramento remoto das obras, padronização dos campos obrigatórios e fortalecimento da comunicação entre engenheiros, clientes e fiscais.  


## Jornada da Fernanda – Analista de Inovação  

<p align="center">
Figura 7 - Jornada do Usuário - Fernanda
<br>
<img src="https://res.cloudinary.com/ddgzjcfwi/image/upload/v1755476564/jornada_fernanda_adzjpr.jpg" alt="Antipersona">  
<br>
Fonte: Autoria própria
</p>

A jornada de Fernanda inicia-se com a observação dos dados disponíveis na plataforma do CREA-SP e em seu banco interno. A atividade inicial, contudo, é marcada por insatisfação, uma vez que o **volume de dados é limitado**, comprometendo a detecção de padrões estatisticamente relevantes. Essa limitação reflete um problema recorrente em contextos organizacionais, nos quais a carência de dados confiáveis impacta a tomada de decisão (DAVENPORT; KIM, 2013).  

Com o avanço do processo, Fernanda busca extrair informações e compreender padrões, mas depara-se com **falta de padronização e explicabilidade**, o que dificulta justificar os critérios de análise utilizados. Ao converter suas análises em relatórios e propor novos projetos, sua experiência se torna mais satisfatória, especialmente pela possibilidade de **traduzir problemas detectados em melhorias concretas**.  

**Oportunidades identificadas:** aprimoramento da qualidade e quantidade de dados, definição de indicadores-chave de desempenho (KPIs) transparentes e integração entre sistemas internos para maior confiabilidade.  



## Jornada da Patrícia – Antipersona (Caneteira)  

<p align="center">
Figura 8 - Jornada do Usuário - Patrícia
<br>
<img src="https://res.cloudinary.com/ddgzjcfwi/image/upload/v1755476538/jornada_patricia_ftvkyb.jpg" alt="Antipersona">  
<br>
Fonte: Autoria própria
</p>

A jornada de Patrícia representa um contraponto importante, pois revela práticas que fragilizam a integridade do processo de ART. Seu fluxo inicia-se pelo contato direto com clientes interessados, geralmente por **meios informais** (telefone, mensagens ou atendimento presencial), seguido pela coleta mínima de informações sobre a obra. Essa etapa já demonstra uma vulnerabilidade, uma vez que **dados superficiais ou inventados** podem ser utilizados para o preenchimento.  

O momento de assinatura da ART, no sistema oficial do CREA, é vivido de forma negativa, dado que os **campos obrigatórios exigem informações detalhadas que nem sempre estão disponíveis**. No entanto, a etapa de pagamento retorna a ser confortável, pois é realizada de maneira direta, sem maiores exigências formais.  

Essa jornada evidencia **lacunas regulatórias e tecnológicas** que favorecem a emissão negligente de ARTs, comprometendo a credibilidade do sistema e dificultando a fiscalização posterior.  

**Oportunidades identificadas:** criação de canais oficiais de contato com engenheiros, endurecimento da verificação das informações obrigatórias e mitigação de brechas que permitem o uso de dados imprecisos ou inexistentes.  


## Considerações Analíticas  

A comparação das três jornadas revela a complexidade do ecossistema de ARTs no CREA-SP. Enquanto **Fernanda** busca promover inovação por meio da análise de dados, enfrenta barreiras ligadas à disponibilidade e à confiabilidade das informações. **Patrícia**, enquanto antipersona, expõe os riscos do uso inadequado do sistema e evidencia pontos frágeis que precisam ser reforçados com mecanismos de verificação mais rigorosos. Já **Marcos**, representante da fiscalização, demonstra como a ausência de suporte tecnológico adequado compromete a eficácia de sua atuação e amplia o tempo de resposta a situações críticas.  

Portanto, compreender essas jornadas não apenas subsidia o desenho de soluções tecnológicas mais adequadas, mas também fortalece o alinhamento estratégico entre **inovação, fiscalização e regulamentação profissional**, pilares fundamentais para a integridade do processo de ARTs.  


# 5. User Stories
&emsp;&emsp;User stories são descrições curtas de uma necessidade do usuário, escritas do ponto de vista dele e focadas no valor (COHN, 2004). Elas ajudam a alinhar todos sobre quem precisa de quê e por quê, servindo de base para priorização e estimativa (INVEST: Independente, Negociável, Valiosa, Estimável, Pequena, Testável). Cada história deve vir com critérios de aceitação (o que precisa acontecer para considerar “pronto”) e testes de aceitação (como conferir, de forma objetiva, se atendeu). Isso reduz ambiguidade, orienta o MVP e evita retrabalho.

Além disso, cada user story recebe também prioridade (alta, média ou baixa, para indicar o que vem primeiro) e uma estimativa (em pontos de esforço, que mostram a complexidade relativa da entrega).

## Fiscal de ARTs 
<p align="center">Quadro 1 - User Story 1.1</p>

| Número                        | US1.1                                                                                                                                                                                                                                                                                                                                                                        |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Título                        | Pesquisa de ARTs por filtros gerais                                                                                                                                                                                                                                                                                                                                          |
| Persona                       | Fiscal de ARTs                                                                                                                                                                                                                                                                                                                                                               |
| História                      | Eu, como Fiscal de ARTs, desejo filtrar ARTs por cidade, especialidade do engenheiro, tipo de obra e período e visualizar em tabela a probabilidade de fraude e a possível causa de cada ART retornada, para priorizar análises.  
| Prioridade | Baixa|
| Estimativa | 8 pontos |
| Critérios de Aceitação        | CR-01: A plataforma deve exibir tabela com colunas mínimas: Nº da ART, Cidade, Especialidade do engenheiro, Tipo de Obra, Data, Probabilidade de Fraude (0–100%), Possíveis Causas; ordenar por Probabilidade (desc). <p> CR-02: A plataforma deve permitir filtrar por período, cidade, especialidade do engenheiro e tipo de obra, atualizando imediatamente a tabela; não deve exibir PII\*. |
| Testes de Aceitação **CR-01** | Critério de aceitação: <p> a. A tabela não exibe a coluna Probabilidade. <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto <p> b. A ordenação não funciona por Probabilidade (desc). <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto                                                                       |
| Testes de Aceitação **CR-02** | Critério de aceitação: <p> c. Ao aplicar Período = 2025-01-01 a 2025-03-31 e Cidade = Campinas, a tabela permanece igual. <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto <p> d. A tabela exibe dados pessoais (PII). <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto                                                    |

*PII = nomes, contatos, nº CREA, CPF/CNPJ

---

<p align="center">Quadro 2 - User Story 1.2</p>

| Número                        | US1.2                                                                                                                                                                                                                                                                                                                                  |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Título                        | Pesquisa de ART específica por número                                                                                                                                                                                                                                                                                                   |
| Persona                       | Fiscal de ARTs                                                                                                                                                                                                                                                                                                                          |
| História                      | Eu, como Fiscal de ARTs, desejo consultar uma ART específica pelo seu número e visualizar todas as informações relevantes, incluindo probabilidade de fraude e causas prováveis, para decidir a ação fiscalizatória.                                                                                                                   
| Prioridade | Alta|
| Estimativa | 5 pontos |
| Critérios de Aceitação        | CR-01: A plataforma deve permitir busca por Nº da ART e exibir detalhe contendo: Nº da ART, Cidade, Especialidade do engenheiro, Tipo de Obra, Data, Probabilidade (0–100%), causas/fatores. <p> CR-02: A tela deve exibir estados de ART inexistente/número inválido, conter ação “Voltar aos filtros” e não deve exibir PII\*.            |
| Testes de Aceitação **CR-01** | Critério de aceitação: <p> a. Ao buscar um Nº de ART existente, a tela não mostra Probabilidade e Causas. <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto <p> b. Ao buscar um Nº inexistente, não há mensagem de erro/estado vazio. <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto |
| Testes de Aceitação **CR-02** | Critério de aceitação: <p> c. O detalhe exibe PII\*. <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto <p> d. O botão “Voltar aos filtros” não retorna à tela anterior. <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto                                                               |

---

<p align="center">Quadro 3 - User Story 1.3</p>

| Número                        | US1.3                                                                                                                                                                                                                                                                                                                                                                               |
| ----------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Título                        | Pesquisa por nº do CREA (ARTs do engenheiro)                                                                                                                                                                                                                                                                                                                                        |
| Persona                       | Fiscal de ARTs                                                                                                                                                                                                                                                                                                                                                                      |
| História                      | Eu, como Fiscal de ARTs, desejo informar o nº do CREA para listar as ARTs emitidas por um engenheiro, com probabilidade de fraude e possíveis causas, aplicando filtros de cidade, tipo de obra e período, para avaliar o risco agregado sem expor dados pessoais.   
| Prioridade | Alta|
| Estimativa | 8 pontos |
| Critérios de Aceitação        | CR-01: A plataforma deve permitir informar nº do CREA + filtros (Período, Cidade, Tipo de Obra) e exibir tabela com: Nº da ART, Cidade, Tipo de Obra, Data, Probabilidade (0–100%), Possíveis Causas; ordenar por Probabilidade (desc). <p> CR-02: Não deve exibir PII\*; deve exibir resumo com Total de ARTs e Qtde de Suspeitas; filtros devem aplicar imediatamente. |
| Testes de Aceitação **CR-01** | Critério de aceitação: <p> a. Ao informar CREA válido e Período = 2025-01-01 a 2025-03-31, a tabela não atualiza. <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto <p> b. A tabela não permite ordenar por Probabilidade (desc). <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto                                                 |
| Testes de Aceitação **CR-02** | Critério de aceitação: <p> c. A tela exibe PII\*. <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto <p> d. O resumo não mostra Total de ARTs e Suspeitas. <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto                                                                                                                         |

---

<p align="center">Quadro 4 - User Story 1.4</p>

| Número                        | US1.4                                                                                                                                                                                                                                                                                                                                                                             |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Título                        | Ranking de cidades por % de ARTs suspeitas                                                                                                                                                                                                                                                                                                                                 |
| Persona                       | Fiscal de ARTs                                                                                                                                                                                                                                                                                                                                                                    |
| História                      | Eu, como Fiscal de ARTs, desejo ver quais cidades têm maior percentual de ARTs suspeitas sobre o total de ARTs no período filtrado, para priorizar a fiscalização onde o risco relativo é mais alto.                                                                                                                                                                              
| Prioridade | Média|
| Estimativa | 5 pontos |
| Critérios de Aceitação        | CR-01: A plataforma deve exibir gráfico de barras horizontal (ranking) com % de ARTs suspeitas por cidade, ordenado por % (desc) e mostrando também contagem absoluta (suspeitas e total). <p> CR-02: A plataforma deve permitir filtrar por período, especialidade do engenheiro e tipo de obra, atualizando imediatamente o ranking; deve oferecer a opção “Excluir cidades com n < 50 ARTs”. |
| Testes de Aceitação **CR-01** | Critério de aceitação: <p> a. O gráfico mostra apenas contagem, sem %. <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto <p> b. A ordenação não está por % (desc). <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto                                                                                                              |
| Testes de Aceitação **CR-02** | Critério de aceitação: <p> c. Ao habilitar “Excluir n < 50”, cidades com total < 50 permanecem no ranking. <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto <p> d. Ao aplicar Período = 2025-01-01 a 2025-03-31 e Especialidade do engenheiro = Civil, o ranking não muda. <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto                   |

---

<p align="center">Quadro 5 - User Story 1.5</p>

| Número                        | US1.5                                                                                                                                                                                                                                                                                                                                                                                            |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Título                        | Principais causas de suspeita                                                                                                                                                                                                                                                                                                                                           |
| Persona                       | Fiscal de ARTs                                                                                                                                                                                                                                                                                                                                                                                   |
| História                      | Eu, como Fiscal de ARTs, desejo ver quais são as principais causas das ARTs suspeitas para entender padrões de risco e orientar ações.                                                                                                                                                                                                                                      
| Prioridade | Alta|
| Estimativa | 8 pontos |
| Critérios de Aceitação        | CR-01: A plataforma deve exibir gráfico de barras horizontal (Top causas) com quantidade e percentual sobre o total de ARTs suspeitas na visão geral. <p> |
| Testes de Aceitação **CR-01** | Critério de aceitação: <p> a. O gráfico mostra Top 10 apenas com quantidade, sem percentual. <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto <p> b. O percentual é calculado sobre todas as ARTs (e não somente as suspeitas). <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto      

---

<p align="center">Quadro 6 - User Story 1.6</p>

| Número                        | US1.6                                                                                                                                                                                                                                                                                                                                                                             |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Título                        | Tabela de ARTs com maior probabilidade de fraude                                                                                                                                                                                                                                                                                                                        |
| Persona                       | Fiscal de ARTs                                                                                                                                                                                                                                                                                                                                                                    |
| História                      | Eu, como Fiscal de ARTs, desejo ver uma tabela ordenada por probabilidade de fraude para identificar rapidamente quais ARTs merecem prioridade de fiscalização, sem expor dados pessoais.                                                                                                                                                                                         
| Prioridade | Alta|
| Estimativa | 3 pontos |
| Critérios de Aceitação        | CR-01: A plataforma deve exibir tabela com colunas: Nº da ART, Cidade, Especialidade do engenheiro, Tipo de Obra, Data, Probabilidade (0–100%), Possíveis Causas; a ordenação padrão deve ser por Probabilidade (desc). <p> CR-02: A plataforma deve permitir filtrar por período, cidade, especialidade do engenheiro e tipo de obra, atualizando imediatamente a tabela. |
| Testes de Aceitação **CR-01** | Critério de aceitação: <p> a. A tabela não está ordenada por Probabilidade (desc) por padrão. <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto <p> b. As colunas Probabilidade e Possíveis Causas não aparecem. <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto                                                                |
| Testes de Aceitação **CR-02** | Critério de aceitação: <p> c. Ao aplicar Período = 2025-01-01 a 2025-03-31 e Especialidade do engenheiro = Civil, a tabela não atualiza. <p>  i. Passou = Errado, deve ser corrigido <p>  ii. Não passou = Correto                                                                                                                                                                              |



## Analista de Inovação


<p align="center">Quadro 7 - User Story 2.1</p>

| Número | US2.1 |
| --- | --- |
| Título | Análise de causas de inconformidades  |
| Persona | Analista de Inovação |
| História | Eu, como Analista de Inovação, desejo ver as principais causas das ARTs suspeitas em visão agregada, para direcionar melhorias de formulário/UX e regras de validação. 
| Prioridade | Alta|
| Estimativa | 8 pontos |
| Critérios de Aceitação | CR-01: A plataforma deve exibir um gráfico com o principais causas, apresentando quantidade e percentual sobre o total de ARTs suspeitas no período selecionado. <p> CR-02: A plataforma deve permitir filtrar por período, especialidade do engenheiro, tipo de obra e cidade, e não exibir PII*, mantendo a visão estritamente agregada. |
| Testes de Aceitação **CR-01** | Critério de aceitação: <p> a. O componente mostra apenas quantidade, sem percentual. <p> &emsp;i. Passou = Errado, deve ser corrigido <p> &emsp;ii. Não passou = Correto <p> b. O componente mostra principais com quantidade e percentual para o período filtrado. <p> &emsp;i. Passou = Correto <p> &emsp;ii. Não passou = Errado, deve ser corrigido |
| Testes de Aceitação **CR-02** | Critério de aceitação: <p> c. Ao aplicar o filtro Especialidade do engenheiro = Elétrica, os números não mudam. <p> &emsp;i. Passou = Errado, deve ser corrigido <p> &emsp;ii. Não passou = Correto <p> d. A tela exibe nomes ou nº CREA de profissionais. <p> &emsp;i. Passou = Errado, deve ser corrigido <p> &emsp;ii. Não passou = Correto |

*PII = nomes, contatos, nº CREA, CPF/CNPJ

<p align="center">Quadro 8 - User Story 2.2</p>

| Número | US2.2 |
| --- | --- |
| Título | Recorrência regional de ARTs suspeitas |
| Persona | Analista de Inovação |
| História | Eu, como Analista de Inovação, desejo ver um gráfico com as regiões com maior recorrência de ARTs suspeitas, com taxa normalizada pelo volume total e contagem absoluta, para priorizar ações e iniciar projetos nas localidades mais críticas. 
| Prioridade | Média|
| Estimativa | 5 pontos |
| Critérios de Aceitação | CR-01: A plataforma deve exibir gráfico com taxa normalizada de ARTs suspeitas, incluindo também a contagem absoluta por cidade e ordenação por taxa. <p> CR-02: A plataforma deve permitir filtrar por período, especialidade do engenheiro e cidade e oferecer a opção “excluir regiões com &lt; 50 ARTs no período”; a tela não deve exibir PII e deve refletir imediatamente os filtros aplicados na tabela. |
| Testes de Aceitação **CR-01** | Critério de aceitação: <p> a. O gráfico não exibe a taxa normalizada (apenas contagem). <p> &emsp;i. Passou = Errado, deve ser corrigido <p> &emsp;ii. Não passou = Correto <p> b. O gráfico exibe taxa normalizada e contagem, ordenando por taxa. <p> &emsp;i. Passou = Correto <p> &emsp;ii. Não passou = Errado, deve ser corrigido |
| Testes de Aceitação **CR-02** | Critério de aceitação: <p> c. Ao habilitar “excluir &lt; 50 ARTs”, linhas/regiões com n &lt; 50 permanecem visíveis. <p> &emsp;i. Passou = Errado, deve ser corrigido <p> &emsp;ii. Não passou = Correto <p> d. Ao aplicar Período = 2025-01-01 a 2025-03-31 e Especialidade do engenheiro = Civil, a tabela atualiza os valores e não exibe PII*. <p> &emsp;i. Passou = Correto <p> &emsp;ii. Não passou = Errado, deve ser corrigido |




&emsp;&emsp;As user stories organizam o que precisa ser feito no projeto para o CREA-SP em itens pequenos, valiosos e verificáveis. Com critérios e testes de aceitação, cada item tem definição clara de pronto e forma objetiva de validação. Isso melhora a priorização, facilita estimativas, reduz ambiguidade e permite entregas incrementais com feedback rápido — sempre tratando privacidade e segurança.

# 6. Wireframes

### Introdução

&emsp;Os wireframes constituem a primeira etapa de prototipagem no ciclo de vida do desenvolvimento de software, servindo como um esquema estrutural de baixa fidelidade para a interface do utilizador (UI). O seu objetivo principal é definir e validar a arquitetura da informação, o fluxo de interação do utilizador (user flow) e o layout dos componentes funcionais, abstraindo-se completamente dos elementos de design visual (UI), como cores, tipografia e imagens.

### Privacidade do Design

&emsp;No desenvolvimento do sistema de análise de ARTs, os wireframes foram a etapa fundamental para traduzir os complexos requisitos de negócio e de segurança num esqueleto funcional para a interface. Mais do que simples esboços, eles serviram como a planta baixa da aplicação, definindo a arquitetura da informação e o fluxo de interação antes que qualquer elemento de design visual ou linha de código fosse produzida. A privacidade, neste contexto, não foi tratada como um requisito adicional, mas como um pilar fundamental da arquitetura, definido desde esta fase inicial. Esta abordagem, conhecida como Privacy by Design, é crucial porque é no wireframe que as decisões estruturais são tomadas e é a estrutura da interface que protege os dados do utilizador.

&emsp;A importância desta integração precoce pode ser vista em decisões de design específicas que transformaram princípios éticos em regras funcionais. A tela que apresenta os KPIs, por exemplo, foi projetada para ser a mais protetiva possível, aplicando o conceito de Privacy by Default. Em vez de exibir uma lista de profissionais ou ARTs, o wireframe define que o padrão é a visualização de dados agregados e anónimos, como gráficos de "Locais com mais ARTs suspeitas", fornecendo inteligência de negócio sem expor um único dado pessoal. O acesso a dados identificáveis foi projetado para ser uma ação intencional, e não acidental. Os wireframes das telas de busca funcionam como um "portão de acesso", exigindo que o utilizador insira ativamente um número de Crea ou de ART para obter informações detalhadas, o que constitui um mecanismo de controlo de acesso incorporado na própria experiência.

&emsp;Seguindo o princípio da minimização de dados, uma das decisões mais importantes tomadas durante a fase de wireframing foi definir quais dados seriam evitados, omitindo campos que não são estritamente necessários para a análise de fraude, como informações de contato pessoal do engenheiro (telefone, e-mail) e o valor financeiro detalhado do contrato da ART. Adicionalmente, o wireframe do pop-up de Termo de Compromisso demonstra que o consentimento é uma parte funcional e obrigatória do fluxo, garantindo que seja uma ação afirmativa e informada. Em suma, os wireframes foram a ferramenta essencial para construir a privacidade na fundação do sistema, garantindo que a solução nascesse segura por padrão.

### Pop-up de Termo de Compromisso e Responsabilidade

&emsp;O pop-up de termo de compromisso é a primeira interação do usuário com o sistema e tem como objetivo garantir o consentimento explícito e informado antes do acesso a qualquer funcionalidade. Nesse espaço, o usuário declara ciência sobre a forma como os dados são tratados, bem como sua responsabilidade no uso das informações. O design privilegia a clareza e a transparência, ao colocar o texto em destaque e exigir uma ação afirmativa (“Concordo com a política dos dados”) para avançar.
A presença do botão de fechamento (“X”) reforça o controle do usuário, que pode optar por não aceitar os termos, o que, por padrão, restringe o acesso ao sistema. Essa abordagem segue os princípios de Privacy by Design, ao integrar o consentimento como parte essencial da experiência, e de Privacy by Default, já que a configuração inicial é de não acesso aos dados até que haja concordância expressa.

<div align="center">
<sub>Figura 9 - Pop-Up Termo de Compromisso</sub>
<img src="https://res.cloudinary.com/davpvmkhd/image/upload/v1756122793/termodecompromisso_n4jl9f.png"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

### Tela de Pesquisa por ART

&emsp; A tela possibilita a busca detalhada de uma Anotação de Responsabilidade Técnica (ART) específica, permitindo ao usuário acessar informações como o número do CREA do engenheiro responsável, a probabilidade de fraude associada e as causas apontadas pelo modelo. O design incorpora filtros essenciais, como cidade da obra, especialidade do engenheiro, tipo de obra e intervalo de datas, o que possibilita uma análise direcionada e controlada.

&emsp;O principal elemento da página é uma tabela que apresenta as informações essenciais de cada ART, incluindo o número do CREA do responsável pela obra, a probabilidade de fraude e a causa da suspeita.

&emsp;Os dados apresentados são restritos ao mínimo necessário para a funcionalidade de detecção de fraudes, evitando a exposição de informações sensíveis não relacionadas. A arquitetura de navegação garante que apenas usuários que realizem uma busca ativa tenham acesso a esses dados, o que traduz uma aplicação prática dos princípios de Privacy by Default, assegurando que nenhuma informação pessoal seja exibida sem uma ação deliberada do usuário.

<div align="center">
<sub>Figura 10 - Tela de Pesquisa por ART</sub>
<img src="https://res.cloudinary.com/davpvmkhd/image/upload/v1756509024/telaartv2_u6h83z.jpg"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

### Tela de Pesquisa por Número do CREA

&emsp;Na tela de pesquisa por número do CREA, o foco é fornecer uma visão sobre as ARTs de um engenheiro específico. Ao inserir o número do CREA, o sistema retorna informações em formato tabular, como o total de ARTs registradas, a quantidade com indícios de fraude e as principais causas identificadas. Assim como na tela anterior, filtros de cidade, especialidade, tipo de obra e intervalo de datas estão disponíveis para refinar a análise.

&emsp;Importante destacar que a exibição é restrita a informações não confidenciais: dados como nome do profissional ou contatos pessoais não são mostrados, garantindo a proteção da identidade do engenheiro. Essa decisão de design reforça a minimização de dados e a aplicação dos princípios de Privacy by Design, já que a interface foi construída para limitar a exposição e oferecer somente os dados relevantes para o objetivo de fiscalização e auditoria.
(O mesmo é válido para a versão em que já aparece o número pesquisado)

<div align="center">
<sub>Figura 11 - Tela de Pesquisa por Número do CREA</sub>
<img src="https://res.cloudinary.com/davpvmkhd/image/upload/v1756509015/numerocreasempesquisa_vuwfuu.jpg"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

<div align="center">
<sub>Figura 12 - Tela com Número do Crea Pesquisado</sub>
<img src="https://res.cloudinary.com/davpvmkhd/image/upload/v1756509035/numerocreaa_xa6lvx.jpg"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

### Tela de KPIs Gerais

&emsp;A tela de indicadores-chave de performance (KPIs) oferece uma visão macro e anonimizada das suspeitas de fraude no sistema. Nela, o usuário acessa gráficos de barras horizontais que mostram, de forma estatística e sem identificadores individuais, os locais com mais ARTs suspeitas e as principais causas de fraudes detectadas. Além disso, uma tabela destaca as ARTs com maior probabilidade de fraude, sempre apresentando dados agregados e não diretamente vinculados a engenheiros específicos.

&emsp;Esse design garante que o ponto de partida do sistema seja o mais protetivo possível: a visão inicial é sempre anônima e estatística, evitando exposição desnecessária de dados pessoais. Assim, o dashboard exemplifica a integração dos princípios de Privacy by Design, ao estruturar a arquitetura da informação em níveis de acesso, e de Privacy by Default, ao privilegiar a apresentação de dados agregados como configuração padrão.

<div align="center">
<sub>Figura 13 - Tela de KPIs Gerais</sub>
<img src="https://res.cloudinary.com/davpvmkhd/image/upload/v1756122772/tela_kpi_r9xv2j.png"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

### Conclusão

&emsp;Os wireframes desenvolvidos para o sistema de análise e detecção de fraudes em Anotações de Responsabilidade Técnica (ARTs) destacam-se por oferecer diferentes possibilidades de navegação, permitindo que o usuário escolha entre múltiplos caminhos de análise seja por indicadores agregados, por número da ART ou pelo CREA do engenheiro. Essa flexibilidade é reforçada pelo uso de filtros dinâmicos, presentes em todas as telas, que tornam a experiência de exploração de dados mais direcionada e eficiente, adaptando-se às necessidades de cada consulta.

&emsp;Outro aspecto relevante do design é a inclusão de partes opcionais do fluxo, como a possibilidade de refinar buscas ou visualizar estatísticas comparativas apenas quando o usuário decide aprofundar a análise. Essa abordagem modular evita a sobrecarga de informações, tornando a interface clara, objetiva e funcional, sem comprometer a proteção de dados.

&emsp;A aplicação de conceitos do Privacy by Design também está presente, ao estruturar o sistema para que informações pessoais só sejam exibidas mediante ações específicas do usuário e nunca como padrão inicial. Dessa forma, a navegação flexível convive com um modelo de proteção consistente, garantindo que a privacidade seja mantida sem reduzir a usabilidade ou a transparência.

&emsp;Em conjunto, essas escolhas de design resultam em um sistema que valoriza tanto a eficiência na detecção de fraudes quanto a responsabilidade no tratamento de dados, conciliando inovação tecnológica com boas práticas de segurança e experiência do usuário.

# 7. Análise de Usabilidade no Front-End  
## Sistema de Análise de Fraudes em ARTs — CREA-SP  

---


## 1. Introdução

O presente artefato tem como objetivo apresentar uma análise técnica do front-end do **Sistema de Análise de Fraudes em ARTs do CREA-SP**, sob o ponto de vista da **usabilidade e experiência do usuário (UX)**.  
A análise foi conduzida considerando três eixos principais: **utilização do Design System**, **aplicação das Heurísticas de Nielsen** e **aderência às recomendações de acessibilidade digital (WCAG 2.1 AA)**.

O sistema em questão tem como finalidade auxiliar **auditores e fiscais do CREA-SP** na identificação de possíveis irregularidades em Anotações de Responsabilidade Técnica (ARTs).  
Assim, a interface deve garantir não apenas clareza visual e consistência, mas também **eficiência cognitiva**, **acessibilidade universal** e **suporte ao trabalho analítico** dos usuários.

A metodologia adotada neste documento envolve:
- Avaliação qualitativa das telas fornecidas e do fluxo de interação principal.  
- Análise comparativa com princípios reconhecidos de design de interface e usabilidade.  
- Identificação de boas práticas e pontos de melhoria.  

---

## 2. Utilização do Design System

A aplicação apresenta características marcantes de **padronização visual e estrutural** que refletem os princípios fundamentais de um Design System bem planejado, ainda que de forma empírica e adaptada ao contexto institucional.  
Embora não haja a adoção explícita de um sistema amplamente reconhecido como Material Design, Carbon Design System ou Ant Design, nota-se uma clara preocupação com **consistência, reutilização e coerência visual**, aspectos essenciais para a construção de interfaces escaláveis e acessíveis.

O Design System pode ser compreendido como um conjunto de **diretrizes, componentes e padrões reutilizáveis** que orientam a criação e a manutenção de produtos digitais.  
Sob essa perspectiva, o sistema em análise demonstra uma aplicação prática desses princípios, promovendo **uniformidade na experiência do usuário** e **eficiência no desenvolvimento front-end**.

### 2.1 Estrutura e Consistência

A organização estrutural da interface segue um padrão visual estável e previsível, o que é fundamental para a usabilidade.  
Observa-se a presença de grades de alinhamento bem definidas, margens equilibradas e espaçamentos regulares entre os elementos, o que garante harmonia visual e ritmo na leitura.  

A tipografia utilizada é legível e sem serifa, com variação adequada de peso e tamanho para diferenciar hierarquias como títulos, subtítulos e textos de apoio. Isso favorece a leitura rápida e reduz o esforço cognitivo.  
As cores institucionais são aplicadas de forma coerente em botões, ícones e cabeçalhos, reforçando a identidade visual e permitindo que o usuário compreenda com clareza a função de cada elemento.

Os estados interativos, como foco e seleção, apresentam respostas visuais claras, evidenciando a preocupação em seguir boas práticas de microinteração. Esse comportamento fornece **feedback visual imediato**, elemento essencial para que o usuário se sinta no controle das ações executadas.

### 2.2 Componentização e Reutilização

A análise das telas revela o uso de **componentes reutilizáveis** aplicados de forma consistente, como cartões informativos, modais de confirmação, campos de busca e botões padronizados.  
Essa abordagem evidencia um desenvolvimento orientado a componentes, comum em frameworks modernos como React e Vue.js, o que favorece **modularidade, manutenção simplificada e escalabilidade** do código.

A componentização também reflete maturidade no design de interface, pois permite que elementos visuais compartilhem a mesma lógica estética e funcional, independentemente da página em que aparecem.  
Isso garante **consistência visual entre as seções do sistema** e reduz a possibilidade de inconsistências em futuras implementações.

Os componentes são reutilizados de forma semântica, o que significa que mantêm tanto a aparência quanto o comportamento esperado.  
Por exemplo, o botão “Buscar” e os campos de filtro mantêm funcionalidade e estilo idênticos em diferentes módulos, o que contribui para uma experiência previsível e intuitiva.

### 2.3 Hierarquia e Navegação

A estrutura de navegação apresenta uma **hierarquia clara e intuitiva**, facilitando a compreensão da arquitetura da informação.  
O uso de abas horizontais na área superior da interface (“KPIs”, “Pesquisar por ART”, “Pesquisar por CREA”, “Adicionar ARTs”) fornece uma organização lógica das funcionalidades e ajuda o usuário a formar um **modelo mental estável** do sistema.

Essa solução visual reduz a carga cognitiva e evita que o usuário precise memorizar caminhos complexos.  
Cada aba representa um módulo funcional independente, mas visualmente integrado aos demais, o que reforça a coesão da aplicação.

A interface também oferece **indicadores visuais de contexto**, como a cor azul para a aba ativa, o que auxilia na orientação espacial e evita desorientação durante o uso.

### 2.4 Identidade Visual e Clareza

A identidade visual da aplicação reflete os valores institucionais do CREA-SP, transmitindo credibilidade, precisão e profissionalismo.  
A paleta cromática é composta predominantemente por tons de azul, cor associada à confiança e estabilidade, combinada a fundos brancos e tons neutros que garantem equilíbrio e legibilidade.

Os ícones adotam um estilo linear e minimalista, o que contribui para uma aparência moderna e limpa.  
Todos os ícones são acompanhados de rótulos textuais, garantindo clareza semântica e reforçando a acessibilidade para usuários de diferentes perfis.

A interface apresenta um bom **equilíbrio entre densidade informacional e espaços em branco**, respeitando o princípio de que o design deve ser funcional e cognitivamente leve.  
Esse equilíbrio torna a interface mais confortável para uso prolongado, reduzindo a fadiga visual e aumentando a concentração do usuário em suas tarefas principais.

A coerência entre cores, tipografia e ícones estabelece uma linguagem visual própria, que comunica profissionalismo e estabilidade institucional.  
Essa harmonia cria uma base sólida para futuras evoluções do sistema e para a formalização de um Design System institucional completo.


### Exemplos visuais:

<p align="center">
Figura 14 - Tela Login  
<br>
<img src="https://res.cloudinary.com/ddgzjcfwi/image/upload/v1760020392/fvthnioi6ptuaegetd8q.png" alt="Figura X">  
<br>
Fonte: Autoria própria
</p>
Página de login com tipografia clara, campos bem delimitados e botão de ação proeminente. 


<p align="center">
Figura 15 - Tela 2 - Dashboard 
<br>
<img src="https://res.cloudinary.com/ddgzjcfwi/image/upload/v1760020434/bxt9pygef5ksflkfppzz.png" alt="Figura X">  
<br>
Fonte: Autoria própria
</p>
Painel de métricas com cartões informativos e filtros visíveis, reforçando consistência de design. 

---

## 3. Heurísticas de Nielsen

A avaliação de usabilidade do sistema foi fundamentada nas **Heurísticas de Usabilidade de Jakob Nielsen (1994)**, amplamente reconhecidas como um dos referenciais mais sólidos e duradouros no campo do design de interação.  
Essas heurísticas constituem um conjunto de dez princípios gerais que auxiliam na identificação de problemas de usabilidade e na verificação da qualidade da experiência do usuário em interfaces digitais.

Para o presente artefato, foram selecionadas três heurísticas consideradas mais relevantes ao contexto da aplicação analisada: **Visibilidade do Status do Sistema**, **Prevenção de Erros** e **Reconhecimento em vez de Memorização**.  
A escolha dessas heurísticas se justifica pelo tipo de operação desempenhada pelo público-alvo (fiscais e analistas técnicos), que exige **clareza nas informações, confiabilidade no feedback do sistema e eficiência cognitiva** nas interações.

### 3.1 Visibilidade do Status do Sistema

A **visibilidade do status do sistema** é uma das heurísticas mais fundamentais de Nielsen. Ela estabelece que o sistema deve sempre manter o usuário informado sobre o que está ocorrendo, por meio de feedbacks apropriados e em tempo hábil.  
No contexto da aplicação, essa heurística foi implementada por meio de **mensagens informativas, indicadores de carregamento e elementos visuais de estado**, que auxiliam o usuário a compreender o andamento das ações executadas.

Entre os exemplos observados, destacam-se:
- A presença do **indicador “Sistema Online”** no cabeçalho da aplicação, que comunica a disponibilidade e o funcionamento adequado da ferramenta.  
- O uso de **spinners e mensagens de progresso** em operações de busca e upload, que indicam que o sistema está processando uma requisição.  
- Os **feedbacks visuais em botões e campos interativos**, como mudanças de cor ou desativação temporária, que sinalizam a execução de uma ação.

Esses recursos são essenciais para a **manutenção da confiança do usuário**, pois eliminam incertezas sobre o estado da aplicação e garantem previsibilidade em suas respostas.  
Ao fornecer feedback em tempo real, o sistema reduz o risco de ações duplicadas, erros de interação e frustração durante o uso.

### 3.2 Prevenção de Erros

A segunda heurística analisada, **prevenção de erros**, refere-se à capacidade do sistema de evitar que o usuário cometa equívocos antes que eles ocorram.  
De acordo com Nielsen, sistemas eficazes devem priorizar a **prevenção** em vez da simples correção posterior, fornecendo mecanismos de orientação e restrição que minimizem a possibilidade de falhas.

No caso da aplicação, essa heurística é aplicada de forma perceptível em diferentes contextos:
- Os **formulários de entrada de dados** apresentam rótulos descritivos e exemplos claros de preenchimento, reduzindo a ambiguidade sobre o formato esperado.  
- O **módulo de upload de ARTs** contém mensagens orientativas que especificam o formato e o tamanho permitido dos arquivos, prevenindo erros de submissão.  
- O sistema exibe **mensagens de confirmação** antes de ações potencialmente irreversíveis, como exclusões ou envios definitivos, oferecendo ao usuário a oportunidade de revisão.  
- As validações automáticas em campos obrigatórios e formatos específicos (como números de CREA ou ART) garantem integridade e consistência dos dados inseridos.

Esses elementos demonstram uma preocupação consistente com a **redução da frustração e do retrabalho**, características essenciais em sistemas utilizados por profissionais que lidam com dados técnicos e processos formais.  
Ao prevenir erros, o sistema contribui para a eficiência e para a confiabilidade das operações realizadas.

### 3.3 Reconhecimento em vez de Memorização

A terceira heurística abordada, **reconhecimento em vez de memorização**, enfatiza que o usuário não deve depender de lembranças para realizar ações.  
As opções e informações devem estar sempre visíveis ou facilmente acessíveis, permitindo que o usuário **reconheça** os caminhos possíveis em vez de precisar **recordar** comandos ou procedimentos.

Na aplicação do CREA-SP, essa heurística é observada em diversos aspectos da interface:
- Os **filtros de busca** são exibidos de forma permanente na parte superior das telas, com campos identificados por rótulos claros (Cidade, Especialidade, Tipo, Datas), reduzindo a necessidade de memorização.  
- A navegação principal, estruturada em **abas horizontais**, permite que o usuário visualize e acesse rapidamente as seções do sistema, mantendo o contexto da operação.  
- Os **ícones acompanhados de texto**, como “Buscar” e “Ver Todos”, fornecem suporte visual e linguístico que facilita o reconhecimento de funções.  
- O uso de **padrões repetitivos de layout e interação** entre diferentes módulos contribui para o aprendizado gradual e para a previsibilidade das ações.

Essas práticas reduzem a carga cognitiva, aceleram o desempenho do usuário e fortalecem a **sensação de domínio sobre o sistema**.  
Além disso, tornam o produto mais acessível a diferentes perfis de usuários, inclusive aqueles com menor familiaridade com ferramentas digitais.

### Exemplos visuais:

<p align="center">
Figura 16 - Tela - Pesquisar ART
<br>
<img src="https://res.cloudinary.com/ddgzjcfwi/image/upload/v1760016531/mskn5aqg98flm4fon5ig.png" alt="Figura X">  
<br>
Fonte: Autoria própria
</p>
Campo de busca e filtros acessíveis, permitindo o reconhecimento imediato das opções.

<p align="center">
Figura 17 - Tela - Upload CSV 
<br>
<img src="https://res.cloudinary.com/ddgzjcfwi/image/upload/v1760020355/axq0iwdu6kf6krrbygi8.png" alt="Persona 1">  
<br>
Fonte: Autoria própria
</p>
Instruções de uso e feedbacks de validação antes do envio de arquivos. |

---

## 4. Acessibilidade

A acessibilidade constitui um pilar essencial do design inclusivo e deve ser considerada desde as etapas iniciais do desenvolvimento de interfaces digitais.  
Seu objetivo é assegurar que pessoas com diferentes condições físicas, sensoriais, cognitivas ou tecnológicas possam **acessar, compreender e interagir com o sistema de forma autônoma e eficiente**.  
Em contextos institucionais, como o do CREA-SP, a acessibilidade não é apenas uma boa prática de design, mas também um compromisso ético e legal com a inclusão digital.

A análise apresentada a seguir foi conduzida com base nas **Diretrizes de Acessibilidade para Conteúdo Web (WCAG) 2.1**, mantidas pelo *World Wide Web Consortium (W3C)*.  
As diretrizes foram consideradas no **nível de conformidade AA**, que estabelece requisitos amplamente aceitos para garantir que conteúdos e funcionalidades sejam perceptíveis, operáveis, compreensíveis e robustos — os quatro princípios fundamentais da acessibilidade digital.

---

### 4.1 Perceptível

O princípio da **perceptibilidade** assegura que as informações e os componentes da interface possam ser percebidos por todos os usuários, independentemente do meio sensorial utilizado.  
A aplicação analisada demonstra atenção a esse princípio por meio de escolhas visuais e textuais consistentes.

Os elementos gráficos apresentam **contraste adequado entre o texto e o plano de fundo**, atendendo às recomendações mínimas de contraste da WCAG (razão de 4.5:1 para textos normais e 3:1 para textos grandes).  
A paleta de cores adota predominantemente tons de azul e branco, garantindo legibilidade e evitando combinações que possam gerar confusão para pessoas com deficiência visual, como daltonismo.

Além disso, **ícones são acompanhados de descrições textuais** que reforçam seu significado funcional.  
Essa prática beneficia usuários que dependem de leitores de tela e reduz ambiguidades visuais.  
As instruções nas telas são redigidas em **linguagem objetiva e não técnica**, o que facilita a compreensão de usuários com diferentes níveis de alfabetização digital.

As informações críticas — como mensagens de erro, confirmações de ação e alertas — são apresentadas de forma destacada, tanto visualmente quanto semanticamente, permitindo que sejam identificadas por qualquer tecnologia assistiva.

---

### 4.2 Operável

O princípio da **operabilidade** refere-se à capacidade de os usuários interagirem com todos os componentes do sistema utilizando diferentes dispositivos ou métodos de navegação.  
A aplicação observada demonstra conformidade com esse princípio por meio de recursos que favorecem a navegação por teclado e a previsibilidade das interações.

A interface permite **navegação integral por teclado**, com uma sequência lógica e coerente de foco entre os elementos.  
Os botões e links possuem áreas clicáveis amplas, o que facilita o acionamento por pessoas com limitações motoras ou que utilizam dispositivos alternativos, como teclados adaptados ou leitores comutadores.

Os **modais de diálogo** mantêm o foco do cursor em seu interior até o encerramento, evitando que o usuário perca o controle da navegação.  
Ao fechar o modal, o foco retorna ao elemento que originou a ação, garantindo continuidade e previsibilidade, aspectos recomendados pelas diretrizes WCAG e pelas normas de acessibilidade da WAI-ARIA (*Web Accessibility Initiative - Accessible Rich Internet Applications*).

Os elementos interativos exibem **estados visuais distintos** (como variações de cor ou sombra ao foco e ao clique), reforçando o reconhecimento das ações disponíveis e auxiliando usuários que navegam sem mouse.  
Esses estados funcionam como sinais de orientação e reduzem o risco de confusão durante a execução de tarefas.

---

### 4.3 Compreensível

O princípio da **compreensibilidade** busca assegurar que as informações e o funcionamento da interface sejam previsíveis, consistentes e fáceis de entender.  
No sistema analisado, esse princípio é aplicado por meio da padronização de componentes e da clareza nas mensagens comunicadas ao usuário.

Os **formulários apresentam instruções e rótulos descritivos** antes da execução das ações, o que contribui para a redução de erros e o aumento da autoconfiança do usuário.  
Campos de entrada seguem **nomenclaturas consistentes** e incluem placeholders exemplificativos, tornando o preenchimento mais intuitivo.  
Mensagens de validação são expressas de forma simples e direta, evitando jargões técnicos e promovendo uma comunicação centrada no usuário.

As telas mantêm **estrutura previsível**, com elementos de navegação e botões posicionados de maneira uniforme.  
Essa previsibilidade reduz a curva de aprendizado e possibilita que o usuário desenvolva um modelo mental estável do sistema, elemento essencial para a eficiência cognitiva em tarefas repetitivas.

Além disso, as mensagens de sucesso e erro são apresentadas de modo visualmente distinto, com cores e ícones que ajudam na identificação rápida do resultado da ação.  
Essas mensagens também são semânticas, o que significa que podem ser interpretadas corretamente por leitores de tela, reforçando a inclusão de pessoas com deficiência visual.

---

### 4.4 Robusto

O princípio da **robustez** está relacionado à compatibilidade da interface com diferentes tecnologias assistivas e dispositivos.  
A robustez de um sistema acessível depende da **estrutura semântica do código** e do uso apropriado de padrões da web que garantam interoperabilidade.

A estrutura observada no front-end indica a utilização de **marcos semânticos adequados**, como `<header>`, `<main>`, `<section>` e `<footer>`, que definem claramente as regiões de conteúdo e facilitam a navegação por leitores de tela.  
Os elementos interativos são acompanhados de **atributos ARIA (Accessible Rich Internet Applications)**, como `aria-label`, `aria-labelledby` e `aria-describedby`, assegurando que as tecnologias assistivas possam interpretar corretamente o propósito e o estado de cada componente.

A aplicação também apresenta **rótulos e identificadores consistentes**, garantindo que formulários, botões e modais possam ser acessados e compreendidos por usuários de leitores de tela como NVDA e VoiceOver.  
Essas práticas favorecem a compatibilidade entre navegadores e dispositivos, aumentando a durabilidade tecnológica do sistema e sua aderência a padrões internacionais de acessibilidade.

O compromisso com a robustez torna o sistema **sustentável a longo prazo**, uma vez que novas tecnologias assistivas poderão continuar a interpretá-lo corretamente, mesmo com a evolução das plataformas digitais.

## Exemplos visuais:

<p align="center">
Figura 18 - Tela - Formulário ART Individual
<br>
<img src="https://res.cloudinary.com/ddgzjcfwi/image/upload/v1760020305/qdgmgdkkzbmr7uwakt1d.png" alt="Firgura X">  
<br>
Fonte: Autoria própria
Campos com labels explícitos e feedbacks visuais de erro.
</p>

<p align="center">
Figura 19 - Tela - Termo de Compromisso
<br>
<img src="https://res.cloudinary.com/ddgzjcfwi/image/upload/v1760020216/dppidv1g6ifocltwribj.png" alt="Firgura X">  
<br>
Fonte: Autoria própria
</p>
Modal com foco inicial e contraste adequado, facilitando a leitura. 

---

## 5. Conclusão da Seção

A análise de usabilidade do front-end do **Sistema de Análise de Fraudes em ARTs do CREA-SP** evidencia a adoção de **boas práticas de design, usabilidade e acessibilidade digital**, demonstrando uma abordagem estruturada e orientada à experiência do usuário.  
A aplicação apresenta coerência visual, clareza na disposição das informações e uma organização funcional que favorece a eficiência nas tarefas desempenhadas pelos usuários, especialmente fiscais e analistas técnicos.

O sistema reflete um cuidado notável na **padronização da interface**, com componentes consistentes e hierarquia visual bem definida, o que contribui para a previsibilidade e a redução da carga cognitiva durante o uso.  
Os feedbacks visuais e textuais fornecidos após ações de busca, upload ou preenchimento de formulários fortalecem a confiança do usuário no funcionamento da aplicação e estabelecem um fluxo de interação estável e transparente.

Em relação à acessibilidade, observa-se o alinhamento com os **princípios da WCAG 2.1**, permitindo que o sistema seja perceptível, operável, compreensível e robusto.  
Os elementos visuais apresentam contraste adequado, os componentes são navegáveis por teclado e as mensagens e rótulos são apresentados em linguagem clara, assegurando uma experiência inclusiva para diferentes perfis de usuários.

De modo geral, o sistema demonstra **maturidade no design de interface e sensibilidade às necessidades do usuário**, conciliando estética, funcionalidade e acessibilidade.  
Essas características reforçam o compromisso institucional do CREA-SP com a qualidade das soluções digitais e com a promoção de um ambiente tecnológico mais eficiente, transparente e acessível a todos os públicos.

---

# 8. Análise Pestel

### Introdução

&emsp;A análise PESTEL tem como objetivo examinar os fatores externos que podem interferir no desenvolvimento e na execução do projeto, proporcionando uma compreensão estratégica e adaptativa do ambiente em que ele está inserido. Essa metodologia possibilita a consideração de dimensões Políticas, Econômicas, Sociais, Tecnológicas, Ambientais e Legais, as quais podem exercer impacto tanto sobre a sua operacionalização quanto sobre a sua competitividade.

### - Fatores Políticos

&emsp;Do ponto de vista político, o Brasil atravessa um momento de incertezas marcado por transições regulatórias e disputas em torno da condução de reformas estruturais, como a tributária e a administrativa. A instabilidade institucional ainda afeta a previsibilidade de políticas públicas, mas a agenda de combate à corrupção e de fortalecimento da transparência segue como um eixo prioritário para governos e órgãos de fiscalização. Nesse contexto, iniciativas de modernização em conselhos profissionais, como a implementação de sistemas automatizados para detectar fraudes em ARTs, encontram respaldo político, já que se alinham com pressões por eficiência e pelo uso racional de recursos públicos. Contudo, a burocracia e o ritmo lento de adaptações internas de órgãos públicos ainda podem dificultar a velocidade de execução de projetos.

a. Impacto Potencial: Misto, com viés positivo.

Positivo: O alinhamento com a agenda de transparência e eficiência do setor público pode garantir apoio institucional e legitimar o projeto.

Negativo: A instabilidade política e a burocracia podem atrasar a liberação de recursos, aprovações e a implementação efetiva do sistema.

b. Probabilidade: Alta.

Tanto o apoio a pautas de transparência quanto os entraves burocráticos são características crônicas e presentes no cenário político-administrativo brasileiro.

c. Estratégias Sugeridas:

Capitalizar Oportunidade: Vincular o projeto explicitamente às agendas de transparência, compliance e eficiência governamental. Comunicar os resultados como um avanço na modernização do serviço público para fortalecer o apoio de órgãos de controle e da sociedade.

Mitigar Risco: Desenvolver um plano de implementação faseado (piloto) para demonstrar valor rapidamente e construir alianças com gestores-chave dentro do Conselho. Isso pode ajudar a navegar a burocracia interna com mais eficácia e justificar a expansão do projeto.

### - Fatores Econômicos

&emsp;O ambiente macroeconômico de juros elevados (com a taxa Selic em 15%) e inflação persistente encarece o custo de capital para projetos tecnológicos, tornando a implementação de um sistema de deep learning mais onerosa no curto prazo. Esse cenário se soma às restrições do orçamento público, em que a pressão fiscal pode resultar em cortes nos investimentos em fiscalização, abrindo espaço para soluções tecnológicas que entreguem maior eficiência a custos menores. Ao reduzir fraudes em ARTs, o CREA-SP pode gerar economias significativas: menos processos administrativos, menor gasto com fiscalização presencial e mais previsibilidade no setor de engenharia.

&emsp;Esse ganho financeiro tem impactos sistêmicos: obras devidamente registradas reduzem prejuízos de manutenção, riscos de acidentes e custos de má qualidade estrutural. A confiança gerada no setor pode atrair investimentos privados, inclusive internacionais, ao alinhar o Brasil a padrões globais de segurança e compliance — fator relevante para parcerias com empresas estrangeiras e importação de tecnologia. Assim, a modernização tecnológica não apenas fortalece a sustentabilidade financeira do Conselho, mas também contribui para a competitividade da engenharia nacional, setor com peso expressivo no PIB e na geração de empregos.

a. Impacto Potencial: Alto.

Negativo: O alto custo inicial de desenvolvimento e implementação é agravado pelo cenário de juros elevados, pressionando o orçamento do Conselho. No caso do projeto por ser acadêmico não há custos, mas ainda tem um grande esforço de mão de obra.

Positivo: A capacidade de gerar economia a médio e longo prazo (ROI) e de aumentar a eficiência operacional é um forte atrativo em um contexto de restrição fiscal.

b. Probabilidade: Alta.

A pressão sobre orçamentos públicos e a volatilidade econômica são realidades persistentes no Brasil, tornando o controle de custos e a busca por eficiência fatores decisivos.

c. Estratégias Sugeridas:

Mitigar Risco: Elaborar um estudo de viabilidade econômica detalhado, projetando o Retorno sobre o Investimento (ROI) a médio prazo. Propor um modelo de financiamento faseado, atrelando novos aportes à entrega de resultados parciais, para diluir o custo inicial.

Capitalizar Oportunidade: Posicionar o sistema como uma solução estratégica para a otimização de recursos. Demonstrar, com dados, como o investimento na tecnologia permitirá que o CREA-SP "faça mais com menos", liberando fiscais para atividades de maior complexidade e reduzindo custos operacionais.

### - Fatores Sociais

&emsp;A desigualdade de renda e a concentração de oportunidades ainda marcam a engenharia no Brasil. Profissionais em grandes centros têm mais facilidade de adaptação a sistemas digitais, enquanto engenheiros em regiões periféricas ou com menor acesso tecnológico podem encontrar dificuldades no processo de fiscalização informatizada. O CREA-SP precisará equilibrar modernização e inclusão, oferecendo capacitação e suporte para que a digitalização seja percebida como instrumento de justiça, e não como barreira de acesso.

&emsp;Além disso, o contexto social recente é marcado pelo aumento da pressão da sociedade por mais segurança em obras públicas, após acidentes como Brumadinho. Nesse cenário, o uso de deep learning nos processos de fiscalização tende a aumentar a confiança coletiva na engenharia, ao reduzir a presença de práticas informais ou serviços executados por pessoas não habilitadas. O fortalecimento da imagem do CREA-SP como órgão de proteção à coletividade valoriza os profissionais que atuam conforme a lei e reforça a legitimidade da engenharia como vetor de desenvolvimento social. Para manter essa legitimidade, será fundamental comunicar que o deep learning não substitui a análise humana, mas a complementa — garantindo tanto maior eficácia na fiscalização quanto respeito ao direito de defesa dos profissionais.

a. Impacto Potencial: Misto.

Positivo: O projeto responde diretamente à demanda social por mais segurança e transparência, podendo fortalecer enormemente a reputação e a relevância do CREA-SP perante a sociedade.

Negativo: Se a implementação não for inclusiva, pode gerar resistência e alienar profissionais com menor acesso ou familiaridade com tecnologias digitais, criando um conflito interno na categoria.

b. Probabilidade: Média a Alta.

A demanda por segurança é uma pauta de alta relevância (probabilidade alta). A resistência ou dificuldade de adaptação por parte de alguns profissionais é um risco conhecido em qualquer projeto de transformação digital (probabilidade média, mas com alto impacto se não for gerenciado).

c. Estratégias Sugeridas:

Capitalizar Oportunidade: Desenvolver uma campanha de comunicação externa para a sociedade e a imprensa, enfatizando como a tecnologia está sendo usada para proteger a população e aumentar a segurança de obras e serviços. Isso reforça a imagem do CREA-SP como um órgão proativo e moderno.

Mitigar Risco: Criar um programa de capacitação e suporte técnico para os profissionais, com tutoriais, webinars e canais de atendimento direto. Garantir que a interface do sistema seja intuitiva e acessível, e comunicar claramente que a tecnologia é uma ferramenta de apoio, não de substituição ou punição indiscriminada.

### - Fatores Tecnológicos

&emsp;O avanço em IA/ML (como NLP e OCR) viabiliza a triagem automatizada de ARTs, com mecanismos de explicabilidade e monitoramento contínuo de desempenho. Os principais desafios são a integração com sistemas legados, a heterogeneidade/qualidade dos dados (PDFs e texto livre), a segurança da informação e a necessidade de transparência para apoiar a atuação fiscalizatória. Um desenho modular com **human-in-the-loop** reduz riscos de decisões opacas e acelera ganhos por meio de pilotos.

a. Impacto Potencial: Alto (misto).

Positivo: Maior eficiência na priorização de casos, padronização de análises e aumento de confiança do auditor.

Negativo: Riscos de dados ruidosos, drift do modelo e opacidade se faltar governança e explicabilidade.

b. Probabilidade: Alta.

Ferramentas e serviços em nuvem estão maduros; gargalos de dados e integração são recorrentes no setor público.

c. Estratégias Sugeridas:

Capitalizar Oportunidade: Pipeline em camadas (ingestão → NLP/OCR → modelo → explicabilidade → interface) e MLOps (versionamento, métricas, monitoramento e alertas).

Mitigar Risco: Human-in-the-loop nas decisões, testes de robustez, fallback por regras, controles de acesso e criptografia, trilhas de auditoria e plano de qualidade/catalogação de dados.

### - Fatores Ambientais

&emsp;A digitalização reduz uso de papel e deslocamentos, diminuindo a pegada de carbono de fiscalizações presenciais e retrabalho. Em contrapartida, treino e inferência consomem energia; o tamanho do modelo, a arquitetura e a escolha do provedor impactam as emissões e o ciclo de vida de hardware.

a. Impacto Potencial: Moderado a Alto (viés positivo).

Positivo: Menos papel, menos deslocamentos e prevenção de impactos ambientais decorrentes de obras irregulares.

Negativo: Consumo energético do stack de IA e descarte/renovação de hardware no longo prazo.

b. Probabilidade: Média.

Benefícios são tangíveis; o impacto energético varia conforme porte do modelo e regime de uso.

c. Estratégias Sugeridas:

Capitalizar Oportunidade: Modelos eficientes, inferência sob demanda, metas de “carbon savings” e política paperless.

Mitigar Risco: Escolher regiões/nuvens com energia renovável, agendar treinos, desligar recursos ociosos e definir política de ciclo de vida de hardware.

### - Fatores Legais

&emsp;A **LGPD** exige base legal, finalidade específica, minimização de dados, segurança e garantia dos direitos dos titulares. No contexto de fiscalização, são essenciais trilhas de auditoria, possibilidade de contestação e transparência mínima do raciocínio da ferramenta. Licenças de software e direitos autorais dos documentos analisados também demandam atenção. Em escala, aquisições públicas e governança de IA podem requerer **RIPD** (Relatório de Impacto à Proteção de Dados).

a. Impacto Potencial: Alto (misto).

Positivo: Compliance reforça legitimidade institucional e segurança jurídica no uso de evidências digitais.

Negativo: Não conformidade pode paralisar o projeto, gerar sanções e dano reputacional.

b. Probabilidade: Alta.

A LGPD é vigente e fiscalizada; pedidos de transparência e due process são esperados.

c. Estratégias Sugeridas:

Capitalizar Oportunidade: Privacy-by-design, elaboração de RIPD, política clara de explicabilidade/contestação e gestão de licenças/direitos de uso.

Mitigar Risco: Anonimização/pseudonimização quando possível, controles de acesso e criptografia, logs de auditoria, políticas de retenção/descarto e validação jurídica contínua; deixar explícito que a ferramenta **apoia** (não substitui) a decisão do auditor.

### Conclusão

&emsp;A análise PESTEL indica um cenário favorável, com **oportunidades relevantes e riscos gerenciáveis**. Politicamente e socialmente há demanda por transparência e segurança; no econômico, a pressão por eficiência reforça a utilidade do projeto. Do lado tecnológico, há maturidade suficiente desde que haja governança, qualidade de dados e **human-in-the-loop**. Ambientalmente, a digitalização reduz desperdícios; no legal, **LGPD** e trilhas de auditoria são condicionantes. Em síntese, um **piloto faseado**, integração com legados e comunicação/capacitação contínuas tendem a gerar valor rápido e criar base sólida para escalar com responsabilidade.


## 9. Business Model Canvas

&emsp;&emsp;O Business Model Canvas (BMC) é uma ferramenta visual de gestão que auxilia na descrição de como um projeto ou organização cria, entrega e mantém valor (Osterwalder & Pigneur, 2010). Sua relevância está em proporcionar uma visão clara e compartilhada entre os envolvidos, permitindo alinhar expectativas, identificar pontos críticos e orientar decisões estratégicas de forma estruturada. No contexto do projeto FiscalX para o CREA-SP, o BMC foi utilizado para organizar de maneira integrada a proposta de valor, wireframe, user stories, públicos atendidos, forma de entrega e o próprio desenvolvimento, servindo como guia para a condução do projeto.


<p align="center">
Figura 20 - Business Model Canvas
<br>
<img src="https://res.cloudinary.com/dgjhlonmk/image/upload/v1757081451/White_Minimalist_Business_Model_Canvas_Brainstorm_1_dtxhjw.png" alt="Business Model Canvas">  
<br>
Fonte: Autoria própria
</p>

### Segmentos de Clientes

&emsp;&emsp;O projeto contempla dois segmentos principais de usuários dentro do CREA-SP. O primeiro são os Fiscais de ARTs, responsáveis pela análise e fiscalização de registros. Esse grupo lida diariamente com alto volume de informações e precisa de apoio para priorizar casos, reduzir esforço manual e aumentar a assertividade nas inspeções, tornando seu trabalho mais eficiente e orientado por evidências.

&emsp;&emsp;O segundo segmento são os Analistas de Inovação, profissionais que atuam na identificação de padrões, tendências e oportunidades de melhoria em processos internos. Para eles, a solução oferece uma visão consolidada das causas e recorrências de inconformidades, servindo como base para desenvolver iniciativas que modernizem práticas, revisem regras e apoiem novos projetos dentro da instituição.

### Propostas de Valor

&emsp;&emsp;A proposta de valor do sistema parte do desafio atual do CREA-SP: a seleção de ARTs para fiscalização é manual, demorada, baseada em critérios subjetivos e denúncias, além de enfrentar a dificuldade de lidar com dados históricos volumosos e heterogêneos. A solução oferece um modelo de deep learning capaz de analisar grandes volumes de ARTs de forma automatizada e rápida, atuando também na detecção de padrões de fraude ainda não descobertos. Ao substituir processos manuais por análises automatizadas, o sistema alivia dores de ineficiência, organizando dados históricos e investigações de maneira estruturada e utilizável.

&emsp;&emsp;Como ganhos, o projeto proporciona aumento da escalabilidade e assertividade das análises, possibilita uma atuação preventiva frente a padrões suspeitos e entrega transparência, mostrando os fatores que levaram à classificação de uma ART como suspeita. Além disso, oferece triagem assistida, com probabilidade (0–100%) e possíveis causas associadas; uma visão agregada, com ranking normalizado por cidade e principais causas; e promove eficiência, ao reduzir o trabalho manual e permitir que os fiscais foquem onde o risco é maior. Tudo isso é estruturado sob o princípio de Privacy by Design, garantindo que detalhes só sejam exibidos após busca ativa e sem a exposição de informações pessoais.

&emsp;&emsp;Assim, a proposta de valor está em transformar a fiscalização em um processo mais ágil, confiável e baseado em evidências, reduzindo o retrabalho e apoiando tanto as decisões operacionais dos fiscais quanto as análises estratégicas dos analistas de inovação.


### Canais

&emsp;&emsp;O sistema será disponibilizado por meio de um aplicativo web, desenvolvido com apoio da plataforma Lovable, que concentra as funcionalidades de análise e visualização previstas no projeto. Esse canal garante praticidade e centraliza o acesso à solução em um ambiente único.

&emsp;&emsp;Complementarmente, o GitHub é utilizado como repositório de código, notebooks e documentação técnica, funcionando como canal de transparência do processo de desenvolvimento e como base para a entrega final do protótipo.

&emsp;&emsp;A distribuição da solução ocorre de forma restrita ao CREA-SP, sem canal público. Isso assegura que o uso permaneça limitado ao escopo definido no projeto e que todo o acesso siga controlado, preservando a natureza acadêmica e experimental da iniciativa.

### Relacionamento com Clientes

&emsp;&emsp;O relacionamento com o CREA-SP foi estruturado em etapas que acompanham o ciclo do projeto. O primeiro contato ocorre no onboarding, por meio de um termo de compromisso que formaliza o acesso e estabelece as condições de uso da solução.

&emsp;&emsp;Durante o desenvolvimento, o suporte é prestado pela equipe FiscalX/Inteli, limitado ao período do projeto, garantindo acompanhamento e resolução de dúvidas conforme a evolução das entregas. Esse acompanhamento é reforçado pela cadência de encontros quinzenais, realizados ao término de cada sprint, nos quais são apresentados os resultados parciais e discutidos os alinhamentos necessários com o parceiro.

&emsp;&emsp;Ao final do ciclo, é feito o handover, que reúne a documentação completa, critérios de aceitação e guia de uso, assegurando que o CREA-SP disponha de todos os insumos necessários para avaliar e dar continuidade ao protótipo desenvolvido.

### Fontes de Receita

&emsp;&emsp;Por se tratar de um protótipo acadêmico, não há previsão de geração de receita financeira direta. Ainda assim, o sistema cria valor significativo em termos organizacionais e públicos, ao apoiar a fiscalização do CREA-SP com maior eficiência, priorização baseada em evidências e transparência no processo de decisão.

&emsp;&emsp;Esse valor também se traduz em redução de custos operacionais, já que a plataforma diminui o tempo gasto em triagens manuais, reduz inspeções de baixo valor agregado e otimiza deslocamentos. Além disso, há a evitação de perdas e riscos, pois reduz a probabilidade de ARTs irregulares passarem despercebidas e oferece subsídios objetivos para processos de autuação.

&emsp;&emsp;Outro aspecto é o papel do protótipo como base para futuras decisões de orçamento. Os resultados alcançados podem justificar investimentos em infraestrutura e manutenção do modelo em escala, ancorados em métricas de impacto. Entre os KPIs de valor estão a redução no tempo de triagem, o custo por caso, a diminuição do backlog e a taxa de acerto nas ARTs de maior risco (hit rate no top-N).

### Recursos-Chave

&emsp;&emsp;Os recursos essenciais do projeto combinam insumos de dados, tecnologias de análise e a atuação da equipe responsável. A base está nos dados das ARTs estruturadas e nos processos já anonimizados, que permitem treinar e validar modelos sem risco de exposição de informações sensíveis.

&emsp;&emsp;Para transformar esses dados em insumos úteis, são empregados pipelines de pré-processamento, que incluem padronização, limpeza e engenharia de atributos. Esses fluxos organizam e enriquecem os registros, tornando-os adequados para análises preditivas.

&emsp;&emsp;O modelo de inteligência artificial é outro recurso-chave: gera probabilidades de irregularidade para cada ART e incorpora componentes de explicabilidade, fundamentais para dar transparência às decisões.

&emsp;&emsp;Em termos de suporte técnico, a solução depende de infraestrutura de computação e armazenamento, necessária tanto para o treino dos modelos quanto para as inferências em tempo de uso. Repositórios e o front desenvolvido em Lovable também fazem parte desse conjunto.

&emsp;&emsp;Por fim, o projeto se sustenta no capital humano: a equipe FiscalX, composta por desenvolvedores, analistas de negócios, UX designer, Product Owner e Scrum Master, que integra competências técnicas e de gestão para garantir o andamento das atividades e a entrega do protótipo.

### Atividades-Chave

&emsp;&emsp;As atividades-chave do projeto concentram-se em três grandes frentes. A primeira é o preparo e organização dos dados, que envolve anonimização, curadoria de rótulos e criação de atributos relevantes para viabilizar análises consistentes.

&emsp;&emsp;A segunda frente é o desenvolvimento e validação do modelo preditivo, passando pelo treino com métricas adequadas, pela calibração das probabilidades e pela definição de limiares de priorização que tornam os resultados aplicáveis na prática.

&emsp;&emsp;Por fim, a terceira frente é a materialização da solução em um protótipo web, reunindo funcionalidades como filtros, tabelas, rankings e visualização de causas. Essa etapa inclui recursos de explicabilidade, testes de aceitação e princípios de Privacy by Design. O ciclo se encerra com o handover ao CREA-SP, acompanhado de documentação e guia de uso.

### Parcerias Principais

&emsp;&emsp;As parcerias principais do projeto refletem os atores que viabilizam o desenvolvimento e a validação da solução. O CREA-SP desempenha um papel central ao fornecer os dados das ARTs, definir requisitos de uso e validar os resultados obtidos, assegurando que o protótipo esteja alinhado às necessidades reais da fiscalização. Além disso, o órgão é o responsável por aplicar e dar sentido prático às funcionalidades desenvolvidas, garantindo que a solução tenha impacto concreto no processo de auditoria.

&emsp;&emsp;Por outro lado, o grupo FiscalX (Inteli) atua como responsável pelo desenvolvimento do sistema e pela transferência de conhecimento. A equipe é a encarregada de estruturar pipelines de dados, treinar e validar o modelo de IA, desenvolver o protótipo web e organizar a documentação para entrega. Essa parceria combina a experiência prática do CREA-SP com a capacidade técnica e metodológica dos estudantes, permitindo que o projeto seja conduzido de forma colaborativa e orientada à aplicação.

### Estrutura de Custos

&emsp;&emsp;A estrutura de custos do projeto está diretamente associada ao caráter experimental e acadêmico da iniciativa. O principal componente é o tempo da equipe multidisciplinar — composta por desenvolvedores, analistas de negócios, UX designer, Product Owner e Scrum Master — que dedica esforço às diferentes fases do desenvolvimento, desde a preparação dos dados até a prototipagem da interface.

&emsp;&emsp;Outro elemento importante é a infraestrutura de computação e armazenamento, necessária para o processamento dos dados e para o treino e inferência do modelo de aprendizado de máquina. Mesmo em escala reduzida, esses recursos representam uma parcela relevante do custo, dado o volume e a complexidade das ARTs.

&emsp;&emsp;Somam-se a isso os serviços e ferramentas de apoio, como repositórios de código e ambientes de prototipagem web, que viabilizam tanto a organização do desenvolvimento quanto a construção da aplicação acessível ao usuário.

&emsp;&emsp;Por fim, há os custos relacionados à governança de dados e privacidade, que envolvem processos de anonimização, padronização e definição de termos de uso. Esses aspectos não apenas representam esforço técnico adicional, mas também garantem a conformidade ética e a segurança da solução.

## 
&emsp;&emsp;O BMC desenvolvido sintetiza os principais elementos do projeto, mostrando de forma prática como a solução proposta gera valor, quais atores estão envolvidos e quais recursos são mobilizados. Essa visão contribui para dar clareza ao escopo, apoiar o acompanhamento das sprints e fortalecer o alinhamento com o CREA-SP, funcionando como um instrumento que conecta a estratégia definida à execução.


# 10. Análise Financeira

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
Figura 21 - Gráfico - ARTs lançadas por ano (2015–2025)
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
**Nota de preços/Região.** Valores de infraestrutura consultados em **setembro/2025** para a região **sa-east-1 (São Paulo)**. Preços de cloud são cotados em **USD** e podem variar por câmbio e consumo. As estimativas deste documento consideram patamares médios e uso 24/7 para componentes principais.

# 11. Exploratória dos Dados (AED)

### 1. Introdução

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
<sub>Figura 22 - Endereços dos Bairros das Obras</sub>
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
<sub>Figura 23 - Cidades_EMP</sub>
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
<sub>Figura 24 - CONTRATANTES</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755484071/2_h4qdbp.jpg"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

 &emsp;A análise da variável CONTRATANTE (conforme visualizado no notebook) mostra que as categorias mais frequentes correspondem a identificadores de pessoas jurídicas (e.g., UsuarioPJ_57016025558), todas com participação individual inferior a 1% do total. Não há uma categoria dominante, mas sim um grande número de contratantes diferentes, sugerindo alta dispersão nos registros. O raciocínio por trás dessa observação é que a natureza identificadora dessa variável indica que ela provavelmente não será usada como preditora direta em modelagens, devido à sua alta cardinalidade e à falta de um padrão claro. No entanto, pode ser útil para análises específicas de comportamento por contratante, como a identificação de contratantes que geram um grande volume de ARTs ou que estão associados a determinados tipos de irregularidades. A granularidade dessa variável pode ser explorada para análises de rede ou para identificar grupos de contratantes com características semelhantes.

#### 1.4.2.9 Variável Qualitativa - DT_BAIXA

<div align="center">
<sub>Figura 25 - DT_BAIXA</sub>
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
<sub>Figura 26 - Endereço do Profissional</sub>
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

## 12. Unificação dos Dados 

### 1. O que é Unificação de Dados

&emsp;A unificação de dados consiste em consolidar informações que estavam dispersas em múltiplos arquivos ou fontes distintas em um único conjunto estruturado. Esse processo facilita a análise, garantindo consistência, integridade e acessibilidade dos dados, permitindo extrair insights de forma mais eficiente e confiável.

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

```
# 13. Relatório de Análise Exploratória (EDA) e Preparação de Dados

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
<sub>Figura 27 - Distribuição dos Valores de Multa</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755480914/multa_yhqn77.png"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

**Distribuição dos Prazos de Defesa**
**Objetivo:** Analisar os prazos de defesa concedidos nos processos para verificar a padronização e identificar desvios que possam sinalizar casos excepcionais ou erros de registro.
<br>

<div align="center">
<sub>Figura 28 - Distribuição dos Prazos de Defesa</sub>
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
<sub>Figura 29 - Status de Condenação</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755481073/status_waglvc.png"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

**Tipos de Nulidade de ART**
**Objetivo:** Identificar os motivos mais comuns para a anulação de ARTs, o que pode revelar falhas recorrentes nos procedimentos ou no preenchimento de documentos, sendo um insight valioso para ações preventivas.
<br>

<div align="center">
<sub>Figura 30 - Tipos de Nulidade de ART</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755481171/nulidade_dnitxi.png"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

**Principais Profissionais Autuados**
**Objetivo:** Levantar os profissionais com maior número de autuações para identificar possíveis casos de reincidência, um fator de risco importante para a fiscalização e para a modelagem.
<br>

<div align="center">
<sub>Figura 31 - Principais Profissionais Autuados</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755481245/auto_yqchja.png"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

**Distribuição Geográfica e por Unidade Fiscal**
**Objetivo:** Mapear a concentração de processos por município e por unidade fiscal para entender a distribuição geográfica das autuações, o que pode ajudar a direcionar recursos de fiscalização.
<br>

<div align="center">
<sub>Figura 32 - Processos por Município</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755481292/mun_xz12lq.png"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>
<div align="center">
<sub>Figura 33 - Processos por Unidade Fiscal</sub>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1755481336/unidade_aqr9zc.png"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

**Leis Infringidas**
**Objetivo:** Identificar as leis e resoluções mais frequentemente infringidas para compreender as principais fontes de irregularidades e direcionar ações de orientação e fiscalização.
<br>

<div align="center">
<sub>Figura 34 - Leis Infringidas</sub>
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

# 14. Arquitetura do Modelo de Rede Neural

## Diagrama do Modelo
<p align="center">
Figura 35 - Arquitetura do Modelo de Rede Neural 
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

# 15. Relatório da Sprint 2

## 1. Limpeza dos Dados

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


## 2. Entrada dos Dados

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


## 3. Hipóteses sobre ARTs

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
Figura 36 - Principais causas de fraude
  <img src="https://res.cloudinary.com/ddgzjcfwi/image/upload/v1756481300/kafqulrc14vwtdrdsqza.png"
       alt="Figura 1: Principais causas de fraude"
       style="display:block;margin:0 auto;max-width:100%;width:800px">
  <br>
  <em>Fonte: Autoria própria</em>
</p>



## Conclusão

As hipóteses formuladas a partir da análise exploratória mostraram-se fundamentais para identificar **padrões consistentes de fraude** em ARTs. Algumas variáveis se confirmaram como **indicadores fortes**, como:

- **Distância anormal entre cidade do profissional e da obra** (>200 km e >150 km), altamente associada ao “empréstimo de nome”.  
- **Incompatibilidade entre título do engenheiro e serviço registrado**, com taxas de fraude próximas ou superiores a 80% em alguns cruzamentos.  
- **Emissão de muitas ARTs no mesmo dia**, que apresentou 100% de fraude nos casos detectados.  
- **Campos ausentes específicos** (ex.: `OBRA_SERV` e `CONTRATANTE`), também com alta associação a fraudes.

Por outro lado, algumas hipóteses intuitivas **não se confirmaram**, como a de **baixa imediata da ART**, que não mostrou correlação com fraude na base analisada.

De forma geral, essas hipóteses fornecem **insumos valiosos para a criação de variáveis preditivas**, guiando a construção do modelo de machine learning. Além disso, destacam critérios práticos que podem ser usados como **gatilhos de auditoria** pelos fiscais do CREA-SP, permitindo uma fiscalização mais assertiva e eficiente.


# 16. Documentação do Modelo de Deep Learning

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

# 17. Relatório Modelo 2 - Catboost + LightGBM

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
Figura 37 - Curvas de Aprendizado - Catboost Calibrado
  <img src="http://res.cloudinary.com/ddgzjcfwi/image/upload/v1757717671/mofhq22z0mzxhfts04sg.png"
       alt="Curvas de Aprendizado - Catboost Calibrado"
       style="display:block;margin:0 auto;max-width:100%;width:800px">
  <br>
  <em>Fonte: Autoria própria</em>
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
Figura 38 - gráfico Logloss DEV vs CAL
  <img src="http://res.cloudinary.com/ddgzjcfwi/image/upload/v1757718115/a33c7wdavqnhbzsjz7of.png"
       alt="gráfico Logloss DEV vs CAL"
       style="display:block;margin:0 auto;max-width:100%;width:800px">
  <br>
  <em>Fonte: Autoria própria</em>
</p>

<p style="text-align:center">
Figura 39 - gráfico AUC (CAL) por iteração
  <img src="http://res.cloudinary.com/ddgzjcfwi/image/upload/v1757718193/rpuumdsukebrf6l5tquf.png"
       alt="gráfico AUC (CAL) por iteração"
       style="display:block;margin:0 auto;max-width:100%;width:800px">
  <br>
  <em>Fonte: Autoria própria</em>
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
Figura 40 - Matriz de Confusão — Blend (thr=0.474)
  <img src="http://res.cloudinary.com/ddgzjcfwi/image/upload/v1757718894/lkhfimxp67040wxja7ul.png"
       alt="Matriz de Confusão — Blend (thr=0.474)"
       style="display:block;margin:0 auto;max-width:100%;width:800px">
  <br>
  <em>Fonte: Autoria própria</em>
</p>

#### Threshold padrão (0.50)

<p style="text-align:center">
Figura 41 - Matriz de Confusão — Blend (thr=0.50)
  <img src="http://res.cloudinary.com/ddgzjcfwi/image/upload/v1757718970/ezxxe3zkbnt1aq4qqzhe.png"
       alt="Matriz de Confusão — Blend (thr=0.50)"
       style="display:block;margin:0 auto;max-width:100%;width:800px">
  <br>
  <em>Fonte: Autoria própria</em>
</p>

**Interpretação:**
- No **threshold calibrado (0.474)**, o recall é mais alto, capturando mais fraudes (137 vs 126) sem perda significativa de precisão.  
- No **threshold padrão (0.50)**, a precisão aumenta levemente, mas o recall diminui, deixando mais fraudes de fora.  
- Essa análise reforça a importância da **calibração de thresholds** conforme os objetivos do CREA-SP (maximizar detecção de fraudes ou reduzir falsos positivos).  

---

### 5.3 Curva de Aprendizado do Blend

<p style="text-align:center">
Figura 42 - Curva de Aprendizado — Blend
  <img src="http://res.cloudinary.com/ddgzjcfwi/image/upload/v1757719067/hnwag5pdytdudgfy4gtk.png"
       alt="Curva de Aprendizado — Blend"
       style="display:block;margin:0 auto;max-width:100%;width:800px">
  <br>
  <em>Fonte: Autoria própria</em>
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


# 18. Protótipos de Alta Fidelidade - Sistema de Análise de Fraudes em ARTs

<div align="justify">

## 1. O que são Protótipos de Alta Fidelidade
&emsp;Os protótipos de alta fidelidade transformam os wireframes em versões detalhadas e navegáveis do sistema, incorporando identidade visual, interatividade e experiência do usuário. No Sistema de Análise de Fraudes em ARTs, eles garantem uma interface coesa, acessível e responsiva, permitindo validar fluxos e usabilidade antes do desenvolvimento final.

## 1.1. Introdução
  A fase de prototipagem de alta fidelidade, ou mockup, é o momento em que a estrutura esquelética definida nos wireframes ganha vida. Nesta etapa, o projeto transcende o layout funcional e incorpora a identidade visual, a interatividade e a experiência do usuário final. Para o Sistema de Análise de Fraudes em ARTs, os mockups foram desenvolvidos com um duplo foco: a criação de uma interface coesa e intuitiva, fundamentada em um Design System robusto, e a incorporação de práticas de acessibilidade, garantindo que a ferramenta seja utilizável por todos os auditores do CREA-SP. O resultado é um protótipo navegável e responsivo que simula com precisão a aplicação final, tanto em desktops quanto em dispositivos móveis.

  Para a concepção e desenvolvimento dos protótipos de alta fidelidade, foi utilizada a plataforma online Lovable.app. A escolha desta ferramenta se deu por sua capacidade de criar designs interativos e navegáveis de forma ágil, permitindo simular a experiência do usuário final com alta fidelidade e validar os fluxos de interação de maneira eficaz.

  O protótipo completo e navegável do Sistema de Análise de Fraudes em ARTs pode ser acessado publicamente através do seguinte endereço (pode colocar qualquer email e senha para login):

Link do Protótipo: https://art-sight.lovable.app/

## 1.2. Design System e Acessibilidade
  Para a construção da interface, optou-se por desenvolver um Design System próprio, fortemente inspirado nos princípios do Material Design do Google e nas diretrizes do Gov.br. A escolha se justifica pela necessidade de criar uma identidade visual única para o CREA-SP, ao mesmo tempo em que se aproveita a solidez e a familiaridade de padrões de design já consolidados. O sistema de design prioriza a clareza, com uma paleta de cores de alto contraste, tipografia legível (Roboto) e componentes consistentes, como botões, campos de formulário e cards de informação.

  A acessibilidade foi um pilar central no desenvolvimento. O protótipo implementa recursos como:

- Contraste de Cores: A paleta de cores foi validada para atender aos critérios da WCAG (Web Content Accessibility Guidelines), garantindo legibilidade para usuários com baixa visão.

- Modo Escuro: Foi projetada uma versão da interface em modo escuro para reduzir o cansaço visual em ambientes com pouca luz e atender às preferências do usuário.

- Design Responsivo: A interface se adapta fluidamente a diferentes tamanhos de tela, garantindo uma experiência de uso consistente em desktops e dispositivos móveis.

- Tipografia Escalável: O uso de unidades relativas para fontes permite que os usuários ajustem o tamanho do texto nas configurações do navegador sem quebrar o layout.

- Ícones e Textos Descritivos: Todos os elementos interativos são acompanhados de textos claros ou ícones universalmente reconhecidos para facilitar a compreensão.

## 1.3. Telas do Protótipo
### Tela de Login
  A porta de entrada do sistema. A tela de login foi desenhada para ser simples, direta e segura. Com um design limpo e focado na ação principal — acessar o sistema —, ela apresenta os campos de e-mail e senha de forma clara. O layout é centralizado e responsivo, adaptando-se perfeitamente a qualquer dispositivo. A identidade visual do CREA-SP é introduzida através do logo e da paleta de cores primária, estabelecendo um ambiente profissional e confiável desde o primeiro contato.

<p align="center">
Figura 43 - Tela de Login
<br>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1757720415/login_zkzipr.png" alt="Tela de Login">
<br>
<sup>Fonte: Autoria própria (2025)</sup>
</p>

### Pop-up de Termo de Compromisso e Responsabilidade
  Consistente com o wireframe, a primeira interação após o login é o pop-up de Termo de Compromisso. Este mockup de alta fidelidade traduz a necessidade funcional em uma interface clara e formal. O uso de um modal sobreposto ao fundo desfocado mantém o contexto do usuário na aplicação, enquanto destaca a importância da mensagem. O texto é apresentado de forma legível, e a ação principal ("Concordo com a política dos dados") é visualmente distinta, guiando o usuário a uma tomada de decisão informada, em conformidade com os princípios de Privacy by Design.

<p align="center">
Figura 44 - Pop-up de Termo de Compromisso
<br>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1757720415/termos_ensgdv.png">
<br>
<sup>Fonte: Autoria própria (2025)</sup>
</p>

### Tela de KPIs Gerais
  A tela de KPIs é o painel de controle principal do auditor. O mockup evolui o wireframe ao introduzir uma visualização de dados rica e interativa. Os cards de destaque (Total de ARTs, ARTs Suspeitas, Taxa de Suspeição) utilizam cores e ícones para comunicar o status rapidamente. Os gráficos de barras são limpos e fáceis de interpretar. A estrutura, com filtros no topo e os dados principais abaixo, cria uma hierarquia visual lógica. A implementação do modo escuro nesta tela demonstra o compromisso com a acessibilidade e o conforto do usuário durante longas sessões de análise.

<p align="center">
Figura 45 - Tela de KPIs Gerais (Modo Claro)
<br>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1757720415/kpi_ssccjl.png" alt="Tela de KPIs Gerais (Modo Claro)">
<br>
<sup>Fonte: Autoria própria (2025)</sup>
</p>

<p align="center">
Figura 46 - Tela de KPIs Gerais (Modo Escuro)
<br>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1757720415/escuro_h2vd1y.png">
<br>
<sup>Fonte: Autoria própria (2025)</sup>
</p>

### Tela de Pesquisa por ART
  Mantendo a fidelidade ao wireframe, esta tela permite buscas direcionadas por ARTs. O design de alta fidelidade adiciona clareza visual, com campos de busca bem definidos e filtros organizados em uma seção expansível. A tabela de resultados utiliza cores para destacar a "Prob. Fraude", permitindo uma identificação rápida dos casos mais críticos. O layout é espaçado e organizado, facilitando a leitura e a análise dos dados sem sobrecarregar o usuário com informações.

<p align="center">
Figura 47 - Tela de Pesquisa por ART
<br>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1757720415/art_v4rvlw.png">
<br>
<sup>Fonte: Autoria própria (2025)</sup>
</p>

### Tela de Pesquisa por Número do CREA
  Similar à pesquisa por ART, esta tela foca na análise por profissional. O mockup refina a experiência com um campo de busca proeminente e uma tabela de resultados que resume a atividade do engenheiro. A interface é consistente com as demais telas de pesquisa, utilizando os mesmos componentes de filtro e tabela, o que reforça a usabilidade e reduz a curva de aprendizado do sistema. A apresentação dos dados segue o princípio da minimização, exibindo apenas o necessário para a auditoria.

<p align="center">
Figura 48 - Tela de Pesquisa por CREA
<br>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1757720415/crea_lwmyef.png" alt="Tela de Pesquisa por CREA">
<br>
<sup>Fonte: Autoria própria (2025)</sup>
</p>

## 1.4. Conclusão
  A prototipagem de alta fidelidade do Sistema de Análise de Fraudes em ARTs cumpriu com sucesso seus objetivos, traduzindo os esquemas funcionais dos wireframes em uma interface navegável, esteticamente agradável e acessível. A escolha de um Design System inspirado em padrões consolidados garantiu consistência e usabilidade, enquanto a atenção dedicada à acessibilidade, como o modo escuro e o design responsivo, assegura que a ferramenta seja inclusiva. O protótipo final, disponível na plataforma lovable.app, não apenas valida a visão do produto, mas também serve como um guia claro e detalhado para a equipe de desenvolvimento, alinhando as expectativas e mitigando riscos na fase de implementação.


</div>


# 19. Relatório Consolidado de Avaliação de Modelos de Detecção de Fraudes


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
  Figura 49 - Curva de Aprendizado — Blend CatBoost + LightGBM
  <img src="http://res.cloudinary.com/ddgzjcfwi/image/upload/v1757719067/hnwag5pdytdudgfy4gtk.png"
       alt="Curva de Aprendizado — Blend"
       style="display:block;margin:0 auto;max-width:100%;width:800px">
  <br>
  <em>Fonte: Autoria própria</em>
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
Figura 50 - Curva ROC dos Modelos SVM
  <img src="/assets/ROC.png"
       alt="Curva ROC dos modelos SVM"
       style="display:block;margin:0 auto;max-width:100%;width:800px">
  <br>
  <em>Fonte: Autoria própria</em>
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


# 20. Relatório da Primeira Versão do Front-End

## Telas em Desenvolvimento Avançado
Foram implementadas duas telas principais, atualmente em estágio de finalização:

- **Tela de Upload de Arte**: permite cadastrar obras no sistema, com campos de título, autor, descrição e imagem. A tela segue o Design System escolhido e aplica práticas de usabilidade para minimizar erros do usuário.  

<p align="center">
Figura 51 - Tela de Upload em CSV
<br>
<img src="../../assets/upload1.jpg" alt="Tela de Pesquisa por CREA">
<br>
<sup>Fonte: Autoria própria (2025)</sup>
</p>

<p align="center">
Figura 52 - Tela de Upload por forms
<br>
<img src="../../assets/upload2.jpg" alt="Tela de Pesquisa por CREA">
<br>
<sup>Fonte: Autoria própria (2025)</sup>
</p>



- **Tela de Visualização/Listagem**: exibe as obras em uma galeria, com opção de filtrar e navegar. Essa tela é fundamental porque comprova a integração do front-end com o banco de dados no Supabase.
  
<p align="center">
Figura 53 - Tela de KPIs
<br>
<img src="../../assets/upload_kpi.jpg" alt="Tela de Pesquisa por CREA">
<br>
<sup>Fonte: Autoria própria (2025)</sup>
</p>

Ambas já possuem navegação funcional, estão conectadas ao fluxo de dados e apenas ajustes visuais pontuais ainda estão em andamento.



## Utilização do Design System
O **Material Design** foi adotado como base da padronização visual, garantindo consistência e familiaridade para o usuário. Entre os benefícios observados:

- Uso uniforme de **componentes prontos** (cards, botões, campos de formulário).  
- Definição clara de **tipografia e espaçamento**, evitando ruído visual.  
- Aplicação das **guidelines de hierarquia e responsividade**, favorecendo a adaptação a diferentes dispositivos.  

**Exemplo prático:** o card utilizado na listagem de artes segue os padrões do Material UI, mas foi customizado em cores para refletir a identidade visual do projeto.



## Integração com o Supabase
A persistência dos dados é feita em uma tabela dedicada (`artworks`), com os seguintes campos:

- `id` (chave primária)  
- `title` (texto)  
- `author` (texto)  
- `description` (texto)  
- `image_url` (string)  
- `created_at` (timestamp)  

A integração inicial foi realizada com apoio da ferramenta **Lovable**, que automatizou o mapeamento de colunas e queries.  
A comunicação com a API foi organizada em **services**, garantindo modularidade e facilitando a manutenção futura.



## Heurísticas de Nielsen Aplicadas
Três heurísticas foram priorizadas:

1. **Visibilidade do status do sistema** → mensagens de carregamento e confirmações são exibidas ao subir uma arte.  
2. **Consistência e padrões** → componentes do Material são usados de forma uniforme, mantendo coerência visual.  
3. **Prevenção de erros** → os formulários incluem validações obrigatórias antes do envio ao banco de dados.

Essas práticas contribuem para a experiência do usuário, evitando falhas comuns em sistemas de cadastro.



## Explicabilidade e Acessibilidade
O sistema foi projetado para que os fluxos de uso sejam **claros e interpretáveis**:

- Campos de formulário possuem descrições diretas, explicando a finalidade de cada dado.  
- Botões são bem identificados, com rótulos autoexplicativos.  
- Nenhuma informação essencial fica oculta; o usuário compreende por que determinada obra aparece listada.  
- Foram mantidos padrões de acessibilidade, como contraste adequado e textos auxiliares, reforçando a inclusão digital.

<p align="center">
Figura 54 - Instruções para o usuário
<br>
<img src="../../assets/upload3.jpg" alt="Tela de Pesquisa por CREA">
<br>
<sup>Fonte: Autoria própria (2025)</sup>
</p>

Esse cuidado fortalece a confiança do usuário no sistema, uma vez que cada ação e resultado possuem explicação visível e compreensível.

## Conclusão

A primeira versão do front-end estabelece uma base sólida para o sistema, demonstrando a viabilidade técnica da integração entre a interface e o banco de dados no Supabase. As telas desenvolvidas, tanto de upload quanto de visualização, já oferecem navegação funcional e respeitam as diretrizes do Design System adotado, garantindo consistência visual e familiaridade ao usuário.

A aplicação das heurísticas de Nielsen, combinada com cuidados de explicabilidade e acessibilidade, contribui para uma experiência de uso clara, intuitiva e confiável. Os fluxos de interação estão bem definidos, com feedbacks visuais e mensagens informativas que permitem ao usuário compreender cada ação realizada no sistema.

Essa implementação inicial não apenas valida conceitos de design e usabilidade, mas também cria uma estrutura organizada e modular de código, facilitando futuras expansões e refinamentos. Dessa forma, o front-end atual serve como ponto de partida robusto para as próximas etapas do projeto, garantindo que o sistema evolua de maneira consistente, acessível e alinhada às necessidades dos usuários.

# 21. Relatório Técnico de Otimização de Modelo de Rede Neural para Detecção de Fraude em Anotações de Responsabilidade Técnica (ARTs)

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



# 22. Referências Bibliográficas

AMAZON WEB SERVICES (AWS). *Pricing Calculator – Amazon EC2 and S3 (São Paulo region)*. Disponível em: <https://aws.amazon.com/pricing>. Acesso em: 18 set. 2025.  

AXELOS. *ITIL Foundation: ITIL 4 Edition*. London: The Stationery Office, 2019. Disponível em: <https://www.axelos.com/certifications/itil-service-management>. Acesso em: 19 set. 2025.  

CHOLLET, F.; ALLAIRE, J. J. *Deep Learning with R*. 2. ed. Manning Publications, 2021.  

COHN, M. *User Stories Applied: For Agile Software Development*. 1. ed. Boston: Addison-Wesley, 2004. Disponível em: <https://www.oreilly.com/library/view/user-stories-applied/0321205685/>. Acesso em: 19 ago. 2025.  

COOPER, A. *The Inmates Are Running the Asylum: Why High-Tech Products Drive Us Crazy and How to Restore the Sanity*. Indianapolis: Sams, 1999.  

COOPER, A.; REIMANN, R.; CRONIN, D.; NOESSEL, C. *About Face: The Essentials of Interaction Design*. 4. ed. Indianapolis: Wiley, 2014.  

DAVENPORT, T. H.; KIM, J. *Keeping Up with the Quants: Your Guide to Understanding and Using Analytics*. Boston: Harvard Business Review Press, 2013.  

DOROGUSH, A. V.; ERSHOV, V.; GULIN, A. *CatBoost: Unbiased boosting with categorical features*. *Proceedings of NeurIPS*, 2018.  

GÉRON, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow*. 3. ed. O’Reilly Media, 2022.  

GOODFELLOW, I.; BENGIO, Y.; COURVILLE, A. *Deep Learning*. MIT Press, 2016.  

GOOGLE. *Material Design*. Disponível em: <https://material.io/>. Acesso em: 12 set. 2025.  

GOOGLE CLOUD. *Cloud Storage Pricing*. Disponível em: <https://cloud.google.com/storage/pricing>. Acesso em: 18 set. 2025.  

GOV.BR. *Design System do Governo Brasileiro*. Disponível em: <https://www.gov.br/ds/>. Acesso em: 12 set. 2025.  

GUIDO, B. *Privacy by Design: conheça os 7 princípios e a importância de cada um deles*. 1. ed. São Paulo: Uplexis, 2024. Disponível em: <https://uplexis.com.br/blog/artigos/privacy-by-design-principios/>. Acesso em: 25 ago. 2025.  

HORNGREN, C. T.; DATAR, S. M.; RAJAN, M. V. *Cost Accounting: A Managerial Emphasis*. 15. ed. Harlow: Pearson, 2014.  

HORNGREN, C. T.; SUNDEM, G. L.; STRATTON, W. O.; BURGSTAHLER, D.; SCHATZBERG, J. *Introduction to Management Accounting*. 16. ed. Boston: Pearson Education, 2013.  

KE, G. et al. *LightGBM: A highly efficient gradient boosting decision tree*. *Proceedings of NeurIPS*, 2017.  

KUHN, M.; JOHNSON, K. *Applied Predictive Modeling*. Springer, 2013.  

MANKIW, N. G. *Principles of Economics*. 10. ed. Boston: Cengage Learning, 2024. Disponível em: <https://faculty.cengage.com/works/9780357722718>. Acesso em: 19 set. 2025.  

MEREO. *Análise PESTEL: o que é, como fazer e exemplo*. Mereo Blog, 25 jul. 2024. Disponível em: <https://mereo.com/hub/analise-pestel/>. Acesso em: 4 set. 2025.  

NIELSEN NORMAN GROUP. *Personas: What, How, Who, and Why?* 11 set. 2022. Disponível em: <https://www.nngroup.com/articles/personas-why-and-how/>. Acesso em: 11 set. 2022.  

OSTERWALDER, A.; PIGNEUR, Y. *Business Model Generation: A Handbook for Visionaries, Game Changers, and Challengers*. Hoboken: John Wiley & Sons, 2010.  

PROJECT MANAGEMENT INSTITUTE (PMI). *A Guide to the Project Management Body of Knowledge (PMBOK® Guide)*. 6. ed. Newtown Square, PA: Project Management Institute, 2017.  

ROSS, S. A.; WESTERFIELD, R. W.; JAFFE, J. F. *Administração Financeira Corporativa*. 10. ed. Porto Alegre: AMGH, 2013.  

SALARYEXPERT. *Computer Software Engineer Salary in Brazil*. Disponível em: <https://www.salaryexpert.com/salary/job/computer-software-engineer/brazil>. Acesso em: 18 set. 2025.  

SALARYEXPERT. *UX Designer Salary in Brazil*. Disponível em: <https://www.salaryexpert.com/salary/job/ux-designer/brazil>. Acesso em: 18 set. 2025.  

ERI ECONOMIC RESEARCH INSTITUTE. *Consultant Salary in Brazil*. Disponível em: <https://www.erieri.com/salary/job/consultant/brazil>. Acesso em: 18 set. 2025.  

SHNEIDERMAN, B.; PLAISANT, C.; COHEN, M.; JACOBS, S.; ELMQVIST, N.; DIAMOND, M. *Designing the User Interface: Strategies for Effective Human-Computer Interaction*. 6. ed. Boston: Pearson, 2016.  

WORLD WIDE WEB CONSORTIUM (W3C). *Web Content Accessibility Guidelines (WCAG) 2.1*. Disponível em: <https://www.w3.org/TR/WCAG21/>. Acesso em: 12 set. 2025.  

ZHANG, C.; MA, Y. *Ensemble Machine Learning: Methods and Applications*. Springer, 2012.  
