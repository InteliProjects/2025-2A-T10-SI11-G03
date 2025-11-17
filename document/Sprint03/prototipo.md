# Protótipos de Alta Fidelidade - Sistema de Análise de Fraudes em ARTs

<div align="justify">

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
Figura 1 - Tela de Login
<br>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1757720415/login_zkzipr.png" alt="Tela de Login">
<br>
<sup>Fonte: Autoria própria (2025)</sup>
</p>

### Pop-up de Termo de Compromisso e Responsabilidade
  Consistente com o wireframe, a primeira interação após o login é o pop-up de Termo de Compromisso. Este mockup de alta fidelidade traduz a necessidade funcional em uma interface clara e formal. O uso de um modal sobreposto ao fundo desfocado mantém o contexto do usuário na aplicação, enquanto destaca a importância da mensagem. O texto é apresentado de forma legível, e a ação principal ("Concordo com a política dos dados") é visualmente distinta, guiando o usuário a uma tomada de decisão informada, em conformidade com os princípios de Privacy by Design.

<p align="center">
Figura 2 - Pop-up de Termo de Compromisso
<br>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1757720415/termos_ensgdv.png">
<br>
<sup>Fonte: Autoria própria (2025)</sup>
</p>

### Tela de KPIs Gerais
  A tela de KPIs é o painel de controle principal do auditor. O mockup evolui o wireframe ao introduzir uma visualização de dados rica e interativa. Os cards de destaque (Total de ARTs, ARTs Suspeitas, Taxa de Suspeição) utilizam cores e ícones para comunicar o status rapidamente. Os gráficos de barras são limpos e fáceis de interpretar. A estrutura, com filtros no topo e os dados principais abaixo, cria uma hierarquia visual lógica. A implementação do modo escuro nesta tela demonstra o compromisso com a acessibilidade e o conforto do usuário durante longas sessões de análise.

<p align="center">
Figura 3 - Tela de KPIs Gerais (Modo Claro)
<br>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1757720415/kpi_ssccjl.png" alt="Tela de KPIs Gerais (Modo Claro)">
<br>
<sup>Fonte: Autoria própria (2025)</sup>
</p>

<p align="center">
Figura 4 - Tela de KPIs Gerais (Modo Escuro)
<br>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1757720415/escuro_h2vd1y.png">
<br>
<sup>Fonte: Autoria própria (2025)</sup>
</p>

### Tela de Pesquisa por ART
  Mantendo a fidelidade ao wireframe, esta tela permite buscas direcionadas por ARTs. O design de alta fidelidade adiciona clareza visual, com campos de busca bem definidos e filtros organizados em uma seção expansível. A tabela de resultados utiliza cores para destacar a "Prob. Fraude", permitindo uma identificação rápida dos casos mais críticos. O layout é espaçado e organizado, facilitando a leitura e a análise dos dados sem sobrecarregar o usuário com informações.

<p align="center">
Figura 5 - Tela de Pesquisa por ART
<br>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1757720415/art_v4rvlw.png">
<br>
<sup>Fonte: Autoria própria (2025)</sup>
</p>

### Tela de Pesquisa por Número do CREA
  Similar à pesquisa por ART, esta tela foca na análise por profissional. O mockup refina a experiência com um campo de busca proeminente e uma tabela de resultados que resume a atividade do engenheiro. A interface é consistente com as demais telas de pesquisa, utilizando os mesmos componentes de filtro e tabela, o que reforça a usabilidade e reduz a curva de aprendizado do sistema. A apresentação dos dados segue o princípio da minimização, exibindo apenas o necessário para a auditoria.

<p align="center">
Figura 6 - Tela de Pesquisa por CREA
<br>
<img src="https://res.cloudinary.com/ddhxypadw/image/upload/v1757720415/crea_lwmyef.png" alt="Tela de Pesquisa por CREA">
<br>
<sup>Fonte: Autoria própria (2025)</sup>
</p>

## 1.4. Conclusão
  A prototipagem de alta fidelidade do Sistema de Análise de Fraudes em ARTs cumpriu com sucesso seus objetivos, traduzindo os esquemas funcionais dos wireframes em uma interface navegável, esteticamente agradável e acessível. A escolha de um Design System inspirado em padrões consolidados garantiu consistência e usabilidade, enquanto a atenção dedicada à acessibilidade, como o modo escuro e o design responsivo, assegura que a ferramenta seja inclusiva. O protótipo final, disponível na plataforma lovable.app, não apenas valida a visão do produto, mas também serve como um guia claro e detalhado para a equipe de desenvolvimento, alinhando as expectativas e mitigando riscos na fase de implementação.

Referências bibliográficas
WORLD WIDE WEB CONSORTIUM (W3C). Web Content Accessibility Guidelines (WCAG) 2.1. Disponível em: https://www.w3.org/TR/WCAG21/. Acesso em: 12 set. 2025.

GOOGLE. Material Design. Disponível em: https://material.io/. Acesso em: 12 set. 2025.

GOV.BR. Design System do Governo Brasileiro. Disponível em: https://www.gov.br/ds/. Acesso em: 12 set. 2025.

</div>