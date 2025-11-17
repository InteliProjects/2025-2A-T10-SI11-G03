# Relatório da Primeira Versão do Front-End

## Telas em Desenvolvimento Avançado
Foram implementadas duas telas principais, atualmente em estágio de finalização:

- **Tela de Upload de Arte**: permite cadastrar obras no sistema, com campos de título, autor, descrição e imagem. A tela segue o Design System escolhido e aplica práticas de usabilidade para minimizar erros do usuário.  

<p align="center">
Figura 1 - Tela de Upload em CSV
<br>
<img src="../../assets/upload1.jpg" alt="Tela de Pesquisa por CREA">
<br>
<sup>Fonte: Autoria própria (2025)</sup>
</p>

<p align="center">
Figura 2 - Tela de Upload por forms
<br>
<img src="../../assets/upload2.jpg" alt="Tela de Pesquisa por CREA">
<br>
<sup>Fonte: Autoria própria (2025)</sup>
</p>



- **Tela de Visualização/Listagem**: exibe as obras em uma galeria, com opção de filtrar e navegar. Essa tela é fundamental porque comprova a integração do front-end com o banco de dados no Supabase.
  
<p align="center">
Figura 3 - Tela de KPIs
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
Figura 4 - Instruções para o usuário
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
