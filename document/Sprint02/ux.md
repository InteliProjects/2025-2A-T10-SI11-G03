
# Sprint 2 - Documentação UX

## Sumário

1. [User Stories](#c1)

2. [Wireframe](#c2)


## <a id="c1"></a> 1. User Stories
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

## <a id="c2"></a> 2. Wireframes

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
<sub>Pop-Up Termo de Compromisso</sub>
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
<sub>Tela de Pesquisa por ART</sub>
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
<sub>Tela de Pesquisa por Número do CREA</sub>
<img src="https://res.cloudinary.com/davpvmkhd/image/upload/v1756509015/numerocreasempesquisa_vuwfuu.jpg"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

<div align="center">
<sub>Tela com Número do Crea Pesquisado</sub>
<img src="https://res.cloudinary.com/davpvmkhd/image/upload/v1756509035/numerocreaa_xa6lvx.jpg"
width="100%" >
<sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>
<br>

### Tela de KPIs Gerais

&emsp;A tela de indicadores-chave de performance (KPIs) oferece uma visão macro e anonimizada das suspeitas de fraude no sistema. Nela, o usuário acessa gráficos de barras horizontais que mostram, de forma estatística e sem identificadores individuais, os locais com mais ARTs suspeitas e as principais causas de fraudes detectadas. Além disso, uma tabela destaca as ARTs com maior probabilidade de fraude, sempre apresentando dados agregados e não diretamente vinculados a engenheiros específicos.

&emsp;Esse design garante que o ponto de partida do sistema seja o mais protetivo possível: a visão inicial é sempre anônima e estatística, evitando exposição desnecessária de dados pessoais. Assim, o dashboard exemplifica a integração dos princípios de Privacy by Design, ao estruturar a arquitetura da informação em níveis de acesso, e de Privacy by Default, ao privilegiar a apresentação de dados agregados como configuração padrão.

<div align="center">
<sub>Tela de KPIs Gerais</sub>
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

## Referências bibliográficas

* COHN, Mike. User Stories Applied: For Agile Software Development. 1. ed. Boston: Addison-Wesley, 2004. Disponível em: https://www.oreilly.com/library/view/user-stories-applied/0321205685/
. Acesso em: 19 ago. 2025.

* GUIDO, Bárbara. Privacy by Design: conheça os 7 princípios e a importância de cada um deles. 1. ed. São Paulo: Uplexis, 2024. Disponível em: https://uplexis.com.br/blog/artigos/privacy-by-design-principios/
. Acesso em: 25 ago. 2025.


