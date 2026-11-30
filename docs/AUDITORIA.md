# Auditoria da publicação anterior

Base inspecionada em 29 de novembro de 2026 — `157ef4008cbbe7601bf2636d86e5d36159dfbbc8`. O HTML publicado carregava `pygame-web-readable-20261122.apk`. O arquivo ZIP continha `assets/main.py`, `assets/src/{config,dados,funcoes,jogo,sprites}.py`, o sprite e textos de recorde. A branch principal e o pacote histórico foram preservados.

| Achado no pacote anterior | Mudança na candidata |
| --- | --- |
| ND1 a ND4 repetiam contexto, título e opções de N1 a N4. | 24 enunciados distintos, com quatro missões próprias do Nordeste. |
| As questões textuais repetiam conteúdos e tinham poucas alternativas. | As questões textuais foram revisadas para apresentar quatro opções; as comparações de imagem mantêm duas opções visuais. |
| Python disponível dentro do APK. | Seis módulos Python na raiz com compilação web reproduzível. |
| Trechos antigos comentados em `funcoes.py`, `config.py` e `sprites.py`. | Módulos ativos e comentários ligados à execução. |
| `main.py` e `jogo.executar_jogo` continham laços. O primeiro era o ponto de entrada do APK. | Um único laço principal. |
| `dados.py` definia duas funções de recorde; `funcoes.py` tinha sua própria implementação. | Arquivos TXT tratados em `funcoes.py`. |
| `jogo.py` repetia coordenadas de mapa, missão e opções no desenho e no clique. | Cada botão registra o retângulo usado na interação. |
| O desenho do menu chamava `ler_recorde` a cada quadro. | Leitura ao iniciar o desktop e recorde mantido no estado. |
| Títulos longos em barras fixas e feedback de largura 580 e altura 72 faziam o texto depender de fonte e encaixe. A captura do HUD anterior mostra o texto de missões sob a barra de apoio. | Quebra por largura, painéis maiores e feedback em tela própria. |
| As telas de missão e mapa dependiam de Esc para retornar antes da resposta. | Botões de retorno visíveis e Escape como atalho. |
| Os comentários registravam 500 e 275 junto a fórmulas que calculavam 480 e 264. | Máximo derivado da contagem e meta calculada pela regra de 55%. |
| `verificar_fim_de_jogo` encerrava ao atingir a meta antes do final. | Eleição apurada após CO6 e percurso obrigatório de 24 missões. |
| Pontuação baixa podia esgotar a região inicial e encerrar a partida sem acesso nacional. | Ao concluir as missões regulares da rota inicial, todas as regiões são liberadas. |

A versão publicada já tinha cinco regiões, 24 IDs distintos, resolução lógica 960 × 640 e regra de +20/−10. A candidata mantém esses elementos e o sprite do candidato. O progresso passa por situações interativas e a tela final inclui revisão das respostas.

## Validação da candidata

- Python 3.12 e pygame-ce 2.5.8. Os 20 testes cobrem seis grupos de verificação: banco, validadores, progressão, persistência, interface e mídia. O ponto de entrada iniciou, desenhou e encerrou no SDL. O percurso pelos botões atravessou as 24 missões e revisou erros.
- O pacote Pygbag 0.9.2 abriu no Chromium desktop. O ensaio percorreu menu, prólogo, mapa, comparação de imagens, confirmação e feedback correto.
- O pacote também abriu no WebKit com perfil iPhone 13 em paisagem. O roteiro utilizou toques no CAPTCHA, verificou o feedback correto, acionou a gravação, confirmou seu estado de reprodução e respondeu à missão com som desligado usando a transcrição.
- O ensaio móvel foi feito por emulação. Ficam para verificação em aparelho físico a apresentação na versão de Safari instalada e a saída de som.
