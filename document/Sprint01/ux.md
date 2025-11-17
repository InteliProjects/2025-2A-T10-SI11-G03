# Sprint 1 - Documentação UX

## Sumário

1. [Personas e Antipersonas](#c1)
2. [Jornada de Usuário](#c2)

## <a id="c1"></a> 1. Canvas Proposta de Valor

# 1 - Personas e Antipersonas


No desenvolvimento do sistema de análise preditiva de ARTs (Anotações de Responsabilidade Técnica) do CREA-SP, conhecer as personas e antipersonas envolvidas é essencial, pois elas representam as necessidades e os desafios enfrentados pelos stakeholders. 

As **personas** podem ser entendidas como “arquétipos fictícios de usuários finais que representam suas características, necessidades e comportamentos” (Nielsen Norman Group, 2022), sendo utilizadas para guiar a tomada de decisões de design e implementação. Já as **antipersonas** são representações de perfis de usuários que, por suas características, motivações ou comportamentos, não fazem parte do público-alvo e podem até comprometer o uso adequado do sistema. A definição desses dois perfis permite não apenas compreender melhor os potenciais usuários, mas também mapear riscos e evitar armadilhas de design, contribuindo para um sistema mais robusto e eficiente.




## Persona 1 - Fiscal de ARTs  
<p align="center">
Figura 1 - Persona 1  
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
Figura 2 - Persona 2  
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
Figura 3 - Antipersona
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

# 2 - Jornada de Usuário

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
Figura 4 - Jornada do Usuário - Fernanda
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
Figura 5 - Jornada do Usuário - Patrícia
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



# Referência bibliográfica
Nielsen Norman Group. “Personas: What, How, Who, and Why?” 11 Setembro 2022. *Nielsen Norman Group*.  

Cooper, A. (1999). *The Inmates Are Running the Asylum: Why High-Tech Products Drive Us Crazy and How to Restore the Sanity*. Indianapolis: Sams.  

COOPER, A.; REIMANN, R.; CRONIN, D.; NOESSEL, C. *About Face: The Essentials of Interaction Design*. 4. ed. Indianapolis: Wiley, 2014.  

DAVENPORT, T. H.; KIM, J. *Keeping Up with the Quants: Your Guide to Understanding and Using Analytics*. Harvard Business Review Press, 2013.  

SHNEIDERMAN, B.; PLAISANT, C.; COHEN, M.; JACOBS, S.; ELMQVIST, N.; DIAMOND, M. *Designing the User Interface: Strategies for Effective Human-Computer Interaction*. 6. ed. Boston: Pearson, 2016.  
