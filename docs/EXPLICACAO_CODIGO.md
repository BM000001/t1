# Explicação do código

## Do menu até a eleição

`main.py` inicializa Pygame, abre uma janela, prepara as fontes e cria o estado da partida. Um só laço fica ativo até fechar a janela. As telas são funções de desenho chamadas pelo laço. A transição consiste em trocar o valor de `estado["tela"]`.

```python
if estado["tela"] == "missao":
    m.desenhar_missao(tela, ui, estado)
else:
    telas.TELAS[estado["tela"]](tela, ui, estado)
```

`TELAS` é um dicionário que relaciona um nome a uma função. A função recebe a superfície, os controles do quadro e os dados da partida. O relógio limita o laço a 30 quadros por segundo. `await asyncio.sleep(0)` devolve o controle ao runtime do navegador entre quadros. A particularidade assíncrona fica no ponto de entrada.

## Eventos e controles

`pygame.event.get()` entrega a fila de eventos. O `for` examina cada evento. O jogo trata fechamento, teclas, clique e toque. O desenho do botão registra o mesmo `pygame.Rect` usado na interação.

```python
if ativo:
    ui["botoes"].append((rect, acao))
```

`acao_do_evento` devolve uma tupla como `("item", 2)` ou `None`. `acionar` interpreta a ação. Aceitamos uma ação por quadro para evitar que o mesmo lote de cliques use os botões de uma tela que acabou de mudar. O toque simulado como clique também é filtrado. Tab percorre os botões e Espaço executa o botão em foco. Enter confirma ou avança do feedback e Esc usa a rota de retorno. A área lógica de 960 × 640 mantém a proporção, e as coordenadas da janela são convertidas antes da colisão.

## Estado e banco de missões

`nova_partida` devolve um dicionário novo. Ele guarda a tela, a missão ativa, a região inicial, regiões liberadas, pontos por região, seleção, som e recorde. `respostas` é um dicionário em que a chave é o ID da missão. Cada registro guarda acerto, variação de pontos e a resposta. Reiniciar cria listas e dicionários novos, preservando o recorde e a preferência de som.

`dados.py` tem uma lista de 24 dicionários. Cada missão usa campos comuns, incluindo título, ID, território, contexto e feedback. Campos específicos guardam os elementos selecionáveis, as mídias. Um laço constrói `POR_ID` para consultar o dicionário de uma missão pelo seu código. Índices começam em zero. Assim, a alternativa C corresponde ao índice 2.

## Dois validadores

```python
def validar_unica(selecionadas, correta):
    return selecionadas == [correta]


def validar_multipla(selecionadas, correta):
    return sorted(selecionadas) == sorted(correta)
```

A escolha única compara a lista de um item com o gabarito. `sorted` produz novas listas. A comparação aceita qualquer ordem e mantém os gabaritos intactos.

| Mecânica | Como interage e como corrige |
| --- | --- |
| CAPTCHA | O laço usa resto e divisão inteira para posicionar os cartões numa grade 3 × 3. Um segundo toque desmarca. O validador múltiplo confere os índices. |
| Imagens | Dois quadros mostram fotografias de origem documentada. Uma escolha é comparada com o gabarito, e a explicação aponta a origem. |
| Rede Farol | Quatro textos propõem publicações. O índice também identifica o comentário fictício no feedback. A nota é calculada pela regra geral. |
| Notícias | Cada pista funciona como cartão de seleção múltipla. O relatório do CO2 exibe o gráfico incoerente junto das pistas. |
| Debate | O estúdio mostra candidato e apresentador. As falas propostas passam pelo validador de escolha única. O ID CO6 tem uma condição extra de abertura. |
| Assistente Eco | Uma resposta fictícia aparece com uma fonte de referência. A correção é escolhida entre quatro opções. |
| Áudios | Cada gravação pode ser tocada, repetida e interrompida. Transcrição e procedência permitem escolher a alternativa mesmo com o som desligado. |


## Pontos, regiões e apuração

```python
delta = PONTOS_ACERTO if acertou else PONTOS_ERRO
registro = {"acertou": acertou, "delta": delta, "resposta": resposta.copy()}
estado["respostas"][missao["id"]] = registro
estado["pontos"] += delta
```

O registro copia a resposta. Antes de validar, `disponivel` confere se a partida está em andamento, a região está desbloqueada e o ID ainda não tem registro. A pontuação máxima é o número de missões vezes os pontos por acerto. Pontos negativos continuam na apuração. A apresentação do apoio usa zero como piso.

```python
passou = 100 * estado["pontos_regionais"][regiao] >= LIMIAR_REGIONAL * maximo
regulares = [missao for missao in missoes if missao["id"] != ID_FINAL]
concluiu = all(missao["id"] in estado["respostas"] for missao in regulares)
if passou or concluiu:
    estado["liberadas"] = REGIOES.copy()
```

A expansão nacional ocorre por desempenho ou pela conclusão da rota inicial. No Centro-Oeste, CO6 entra no máximo regional e fica fora da condição de conclusão da rota inicial. Depois de 23 respostas registradas, CO6 abre. Só a resposta do debate final calcula Vitória ou Derrota. Com 17 acertos e 7 erros, o total é 270. Com 16 acertos e 8 erros, é 240.

## Mídias e arquivos

As fontes são carregadas antes do laço. Uma imagem é carregada e redimensionada no primeiro uso de cada tamanho. Depois, seu `Surface` fica no cache `IMAGENS`. As falas são lidas no primeiro toque em reproduzir e guardadas em `AUDIOS`. O mixer devolve um canal para consultar se a faixa toca e para interrompê-la. Uma falha de áudio mantém a missão acessível pelo texto.

`ler_recorde` usa `read_text` e `int` uma vez na inicialização desktop. Arquivos ausentes ou inválidos dão recorde zero. Ao fim, `salvar_resultado` escreve o recorde num temporário e o substitui. Abre o histórico com modo `"a"`, que acrescenta uma partida e suas respostas ao final do TXT. O tratamento de `OSError` mantém o recorde em memória se o disco falhar. Na web a campanha usa localStorage.

## Polimento das missões

O CAPTCHA começa com cartões numerados. A ação `descricoes` altera um booleano do estado para exibir descrições textuais quando necessário. `imagem` usa a chave de cache também para versões espelhadas dos cartões. O desenho e o gabarito permanecem separados.


Na comparação de imagens, os cartões têm rótulos neutros; a identificação é explicada pelo registro fictício de edição após a escolha. As três comparações usam fotografias e imagens de IA com origem documentada.

## Sequência regional

`proxima_missao(estado, regiao)` percorre a lista com `for` e retorna a primeira missão disponível. `abrir_proxima_missao` limpa a seleção e abre essa missão. Quando não há mais missões disponíveis, a função retorna ao mapa. O debate final permanece condicionado às 23 missões anteriores.

A função `imagem` mantém a proporção das fotografias com `min(largura/..., altura/...)`. O parâmetro `conter` é usado apenas nas comparações; a imagem redimensionada é guardada em cache. As questões textuais têm quatro alternativas A–D; a comparação tem A e B.

## Legibilidade

`ajustar_texto` experimenta fontes já carregadas, mede a largura de cada linha e verifica a altura total antes de desenhar. `texto_area` usa essa lógica para manter o conteúdo nos painéis. Os botões usam a mesma função. A comparação de dados em S4 e a decisão agrícola em CO1 reutilizam o validador de escolha única; N2 e ND2 também reutilizam a escolha única.

## Persistência no navegador

`persistencia.py` transforma o dicionário de estado em texto JSON usando `json.dumps` e salva pelo `localStorage.setItem`. Guarda apenas o ID da missão, não os recursos gráficos. `carregar` usa `json.loads`, valida o formato e recupera a missão pelo ID. O loop chama `salvar` depois de cada ação, não a cada quadro. Falhas de armazenamento não impedem jogar. Recorde e preferências sobrevivem a uma nova partida.

A versão 2 do salvamento preserva as respostas e a pontuação das antigas missões de orçamento, marcando-as como concluídas na versão anterior. Uma missão ainda não concluída é apresentada no novo formato.

## Correção explícita e som

`formatar_resposta` percorre os índices selecionados e associa cada um ao texto ou número do cartão; `resposta_correta` lê o gabarito original. O feedback de erro e a revisão exibem a escolha, a resposta correta e a explicação. `tocar_efeito` reproduz WAVs curtos de acerto, erro e seleção; no desktop usa o mixer. No navegador o HTML usa Web Audio, liberado pelo toque real. O script de compilação converte OGG em WAV e incorpora os dados para compatibilidade com Safari. O mecanismo web fica separado das regras Python e não precisa de servidor extra.

## Música de fundo

`atualizar_musica` usa `pygame.mixer.music.play(-1)` para repetir a trilha no computador. Na web, a função `campanhaMusica` do HTML usa um buffer Web Audio com `loop = true`. A música é mais baixa nas missões de áudio e para quando o jogador desliga o som. O arquivo é carregado uma vez e não reinicia a cada clique.

## Reações humorísticas

`reacoes.py` possui duas listas de pares (arquivo, frase). A função `da_missao` conta os acertos ou erros registrados e usa o resto da divisão para alternar as quatro frases. `main.py` chama a reação só depois de registrar uma resposta ou ao abrir a apuração pela primeira vez. Não dispara durante o desenho da tela nem ao recarregar uma partida. O som é interrompido ao avançar, e respeita o botão de mudo. Os WAVs são produzidos antes da compilação; o Python do jogo só os reproduz.

## Epílogo em quadrinhos

`final_cena.py` usa duas listas de tuplas (título, legenda, cenário). O índice `pagina` indica o quadro atual. O loop compara `pygame.time.get_ticks()` com o início do quadro; após 5500 ms chama a mesma ação do botão Próximo quadro. Os sprites são reaproveitados, e os confetes usam retângulos e resto da divisão. Nenhuma classe ou vídeo externo é necessário. O placar permanece separado da história.

As reações agora reproduzem gravações reais de efeitos sonoros, com frases humorísticas somente na interface. O script de preparação baixa e recorta os arquivos antes da compilação; não há download durante o jogo.
