# Sprint 3 - Negócios

## Sumário

1. [Análise PESTEL](#c1)

2. [Business Model Canvas](#c2)


## <a id="c2"></a> 2. Business Model Canvas

&emsp;&emsp;O Business Model Canvas (BMC) é uma ferramenta visual de gestão que auxilia na descrição de como um projeto ou organização cria, entrega e mantém valor (Osterwalder & Pigneur, 2010). Sua relevância está em proporcionar uma visão clara e compartilhada entre os envolvidos, permitindo alinhar expectativas, identificar pontos críticos e orientar decisões estratégicas de forma estruturada. No contexto do projeto FiscalX para o CREA-SP, o BMC foi utilizado para organizar de maneira integrada a proposta de valor, wireframe, user stories, públicos atendidos, forma de entrega e o próprio desenvolvimento, servindo como guia para a condução do projeto.


<p align="center">
Figura 1 - Business Model Canvas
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



### Referência Bibliográfica  
OSTERWALDER, Alexander; PIGNEUR, Yves. Business Model Generation: A Handbook for Visionaries, Game Changers, and Challengers. Hoboken: John Wiley & Sons, 2010.
