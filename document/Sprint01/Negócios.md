# Sprint 1 - Documentação

## Sumário

1. [Canvas Proposta de Valor](#c1)

2. [Matriz de Risco](#c2)

## <a id="c1"></a> 1. Canvas Proposta de Valor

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
<sub>Canvas Proposta de Valor</sub>
<img src="../../assets/Value Proposition Canvas.jpg" width="100%" >
<sup>Fonte: Material produzido pelos autores (2025)</sup>
</div>
<br>

## <a id="c2"></a> 2. Matriz de Risco

&emsp;Durante o desenvolvimento de um projeto, é essencial considerar não apenas os aspectos técnicos e operacionais, mas também os riscos envolvidos em cada etapa. A matriz de riscos é uma ferramenta estratégica utilizada para mapear eventos que podem comprometer o andamento da equipe, avaliando tanto a probabilidade quanto o impacto desses riscos.  

&emsp;Além de facilitar essa análise, a matriz também serve como base para a construção de planos de ação, que estabelecem medidas preventivas, estratégias de resposta e a designação de responsáveis. Dessa forma, a equipe consegue se organizar para mitigar problemas antes que comprometam os resultados. A proposta é transformar possíveis obstáculos em pontos de atenção gerenciáveis, promovendo um ambiente de trabalho mais eficiente e resiliente (PMI, 2017).  

<p align="center">
Figura 1 - Matriz de Riscos 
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

### Referência Bibliográfica  

PROJECT MANAGEMENT INSTITUTE. *A Guide to the Project Management Body of Knowledge (PMBOK® Guide)*. 6. ed. Newtown Square, PA: Project Management Institute, 2017.



