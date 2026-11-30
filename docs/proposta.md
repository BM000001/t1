# Proposta do projeto — Campanha Presidencial: IA Responsável

## Identificação

- **Disciplina:** Introdução a Algoritmos
- **Projeto:** desenvolvimento de jogo em Python e Pygame
- **Integrantes:** preencher com os nomes completos de todos os integrantes do grupo (máximo de quatro)
- **Template de referência:** [IntroAlgs_pygame_template](https://github.com/ICEI-PUC-Minas-PPL-CDIA/IntroAlgs_pygame_template)

> Antes de enviar ao Canvas, substituam a linha de integrantes pelos nomes do grupo. Essa informação não aparece no repositório consultado e não deve ser inventada.

## Tema e recorte

O jogo aborda **Inteligência Artificial no Cotidiano e Uso Responsável**, com foco em como verificar informações e tomar decisões responsáveis quando ferramentas de IA aparecem em notícias, campanhas públicas e serviços. A história usa uma campanha eleitoral fictícia percorrida por cinco regiões até um debate final e a apuração.

O tema faz parte das regras e dos desafios: o jogador avalia alertas automatizados, compara imagens com registros de procedência, identifica sinais de desinformação, confere respostas de um chatbot contra uma fonte, analisa áudios fora de contexto e decide quando consultar outras evidências. As decisões alteram a pontuação e o avanço da campanha. O jogo simula situações com regras e dados definidos; não treina nem consulta um modelo de IA.

## Objetivo e público

O objetivo do jogador é concluir as missões da campanha, avaliar criticamente as evidências e chegar ao debate final com apoio suficiente para vencer a eleição fictícia. O jogo foi pensado como uma experiência curta de aprendizagem e demonstração dos conceitos de programação da disciplina.

## Estilo, plataforma e controles

- Jogo 2D em Python com Pygame, arte em estilo pixel e interface adaptável à janela.
- No computador, o jogador usa mouse ou teclado. `Tab` e `Shift+Tab` percorrem os controles, `Espaço` aciona o controle em foco, `Enter` confirma ou avança após o feedback e `Esc` retorna quando a tela permite.
- A compilação web com Pygbag também aceita toque. No celular, recomenda-se orientação horizontal.
- O botão no cabeçalho permite silenciar o áudio. As missões sonoras também apresentam transcrição e contexto para que possam ser resolvidas sem som.

## Regras e mecânicas

1. O jogador escolhe uma região inicial; as demais regiões são liberadas conforme o desempenho ou após concluir as missões regulares da região inicial.
2. Em cada região, as missões são apresentadas em sequência. O jogador responde por escolha única, seleção múltipla, comparação de imagens, análise de notícia, CAPTCHA didático, debate ou áudio.
3. Cada acerto acrescenta 20 pontos e cada erro subtrai 10 pontos. O feedback explica a resposta e a evidência relevante.
4. Após as 23 missões regulares, abre-se o debate final. A apuração acontece na 24ª missão.
5. A pontuação máxima possível é 480. A meta de vitória é 264 pontos; abaixo dela, a campanha termina em derrota. A barra de apoio é um indicador fictício derivado da pontuação.
6. A campanha pode ser pausada e retomada. O progresso, as respostas, o recorde e as preferências são salvos no navegador quando disponível; no desktop, o recorde e o histórico são registrados em arquivos TXT.

Os candidatos, casos, instituições, marcas e resultados do jogo são fictícios. Os exercícios de imagens são materiais de estudo e não identificam pessoas ou eventos da campanha.

## Elementos previstos e escopo entregue

- Menu, prólogo, mapa de cinco regiões, telas de missão e feedback, debate final, apuração e revisão de erros.
- Banco com 24 missões e sete mecânicas, incluindo questões textuais com quatro alternativas e comparações de duas imagens.
- Pontuação, condição de encerramento, persistência, arquivos locais no desktop e salvamento local no navegador.
- Código separado em módulos, documentação, arquivos auxiliares, recursos de áudio e imagem e testes de lógica.

## Organização do código

| Arquivo ou pasta | Responsabilidade |
| --- | --- |
| `main.py` | Inicialização, eventos, navegação e laço principal |
| `config.py` | Constantes de janela, cores e parâmetros |
| `dados.py` | Situações, perguntas, opções e feedbacks das missões |
| `funcoes.py` | Validação das respostas, pontuação, progresso e regras da campanha |
| `persistencia.py` | Salvamento e recuperação do progresso no navegador |
| `telas.py` e `minigames.py` | Telas, interface e mecânicas interativas |
| `assets/` | Imagens, fontes e áudios utilizados |
| `tests/` | Testes de lógica, persistência e interface |
| `docs/` | Proposta, explicação do código, apresentação, auditoria e procedência dos recursos |

## Recursos externos e originalidade

O projeto toma como referência o template oficial da disciplina e a documentação de Pygame. As missões, a narrativa e as regras do jogo foram adaptadas para esta proposta. Imagens, fontes, áudios e demais recursos com origem externa estão descritos em [`RECURSOS.md`](RECURSOS.md), com as licenças identificadas quando disponíveis. O README deve acompanhar o projeto no envio para que essas atribuições permaneçam junto dos arquivos.

## Dificuldades e decisões de escopo

Os principais desafios são organizar várias mecânicas sem repetir lógica, manter os textos legíveis na janela, salvar o progresso entre sessões e permitir interação por teclado, mouse e toque. Para manter o escopo adequado à disciplina, as situações de IA são simuladas localmente; o jogo não depende de serviços externos, contas ou conexão para funcionar no desktop.

## Melhorias possíveis

Como extensões futuras, o grupo pode acrescentar novas missões com fontes verificáveis, mais opções de acessibilidade e uma tela de resultados que compare decisões por tema. Essas melhorias não são necessárias para completar a versão final entregue.

## Declaração de autoria e originalidade

O grupo declara que esta versão foi desenvolvida para a disciplina a partir do template indicado, com adaptação significativa da proposta, das situações, das regras e da implementação. Recursos de terceiros estão identificados na documentação de procedência. Cada integrante deve estar preparado para explicar o trabalho que realizou e as principais rotinas do jogo.
