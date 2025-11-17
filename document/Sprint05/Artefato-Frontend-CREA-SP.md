# Análise de Usabilidade no Front-End  
## Sistema de Análise de Fraudes em ARTs — CREA-SP  

---

## Sumário
1. [Introdução](#1-introdução)  
2. [Utilização do Design System](#2-utilização-do-design-system)  
3. [Heurísticas de Nielsen](#3-heurísticas-de-nielsen)  
4. [Acessibilidade](#4-acessibilidade)  
5. [Conclusão da Seção](#5-conclusao-da-secao)  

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
Figura X - Tela Login  
<br>
<img src="https://res.cloudinary.com/ddgzjcfwi/image/upload/v1760020392/fvthnioi6ptuaegetd8q.png" alt="Figura X">  
<br>
Fonte: Autoria própria
</p>
Página de login com tipografia clara, campos bem delimitados e botão de ação proeminente. 


<p align="center">
Tela 2 - Dashboard 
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
Tela - Pesquisar ART
<br>
<img src="https://res.cloudinary.com/ddgzjcfwi/image/upload/v1760016531/mskn5aqg98flm4fon5ig.png" alt="Figura X">  
<br>
Fonte: Autoria própria
</p>
Campo de busca e filtros acessíveis, permitindo o reconhecimento imediato das opções.

<p align="center">
Tela - Upload CSV 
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
Tela - Formulário ART Individual
<br>
<img src="https://res.cloudinary.com/ddgzjcfwi/image/upload/v1760020305/qdgmgdkkzbmr7uwakt1d.png" alt="Firgura X">  
<br>
Fonte: Autoria própria
Campos com labels explícitos e feedbacks visuais de erro.
</p>

<p align="center">
Tela - Termo de Compromisso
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
