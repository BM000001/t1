"""Apresentações dos minigames. A confirmação passa pelas regras de funcoes.py."""
import pygame

import config as c
from dados import AMBIENTES, QUADROS_DIALOGO
from funcoes import missoes_da_regiao
from telas import botao, cabecalho, imagem, painel, rodape, texto

AUDIOS = {}
CANAL = None
ATIVO = None
FALHA_AUDIO = False


def parar_audio():
    global CANAL, ATIVO
    if CANAL is not None:
        CANAL.stop()
    CANAL = None
    ATIVO = None


def tocar_audio(missao, indice):
    global CANAL, ATIVO, FALHA_AUDIO
    parar_audio()
    try:
        if not pygame.mixer.get_init():
            pygame.mixer.init()
        arquivo = missao["audios"][indice]
        if arquivo not in AUDIOS:
            AUDIOS[arquivo] = pygame.mixer.Sound(str(c.ASSETS / "audios" / arquivo))
        CANAL = AUDIOS[arquivo].play()
        FALHA_AUDIO = CANAL is None
        if not FALHA_AUDIO:
            ATIVO = indice
    except (pygame.error, OSError):
        FALHA_AUDIO = True


def desenhar_grade(tela, ui, estado, missao):
    for indice, item in enumerate(missao["elementos"]):
        x = 36 + (indice % 3) * 302
        y = 219 + (indice // 3) * 111
        legenda = str(indice + 1)
        if estado["descricoes"]:
            legenda += " · " + item
        botao(tela, ui, (x, y, 284, 100), legenda, ("item", indice),
              selecionado=indice in estado["selecionadas"], arte=item + ".png",
              espelhar=indice % 2 == 0)
    rotulo = "Ocultar descrições" if estado["descricoes"] else "Exibir descrições"
    botao(tela, ui, (275, 570, 370, 50), rotulo, ("descricoes", None))


def desenhar_comparacao(tela, ui, estado, missao):
    for indice, arquivo in enumerate(missao["imagens"]):
        x = 36 + indice * 451
        botao(tela, ui, (x, 219, 437, 332), missao["opcoes"][indice],
              ("item", indice), selecionado=indice in estado["selecionadas"], arte=arquivo, conter=True)


def desenhar_pistas(tela, ui, estado, missao):
    largura = 888
    # A folha do dossiê separa o material publicado dos controles da campanha.
    pygame.draw.rect(tela, "#B8A982", (28, 215, 904, 318), 2)
    pygame.draw.rect(tela, "#B8A982", (28, 215, 8, 318))
    if missao["id"] == "CO2":
        largura = 575
        painel(tela, (628, 225, 296, 297), "#1A3331")
        texto(tela, "GRÁFICO PUBLICADO", 648, 244, "rotulo", c.OURO)
        pygame.draw.line(tela, c.MARFIM, (660, 440), (897, 440), 2)
        pygame.draw.line(tela, c.MARFIM, (660, 440), (660, 310), 2)
        pygame.draw.rect(tela, c.OURO, (700, 320, 54, 120))
        pygame.draw.rect(tela, c.VERDE, (815, 380, 54, 60))
        texto(tela, "Março      Abril", 700, 452, "rotulo")
        texto(tela, "0", 644, 445, "rotulo")
    for indice, item in enumerate(missao["elementos"]):
        botao(tela, ui, (36, 225 + 76 * indice, largura, 68), f"[{indice + 1}] {item}",
              ("item", indice), selecionado=indice in estado["selecionadas"])


def desenhar_orcamento(tela, ui, estado, missao):
    valores = estado["orcamento"]
    for indice, categoria in enumerate(c.CATEGORIAS):
        y = 221 + indice * 69
        valor = valores[indice]
        painel(tela, (36, y, 888, 59))
        texto(tela, categoria, 56, y + 13, "botao")
        minimo = missao["requisitos"][indice]
        maximo = missao["limites"][indice]
        texto(tela, f"Min {minimo} / Máx {maximo}", 316, y + 16, "rotulo", c.SUAVE)
        botao(tela, ui, (575, y + 6, 75, 45), "-10", ("ajustar", (indice, -c.PASSO)),
              valor >= c.PASSO)
        texto(tela, f"{valor:3} cr.", 684, y + 15, "rotulo", c.OURO)
        botao(tela, ui, (814, y + 6, 86, 45), "+10", ("ajustar", (indice, c.PASSO)),
              sum(valores) < c.ORCAMENTO)
    texto(tela, f'Restam {c.ORCAMENTO - sum(valores)} de {c.ORCAMENTO} créditos', 36, 512, "botao", c.OURO)


def desenhar_opcoes(tela, ui, estado, missao, y, x=36, largura=888):
    for indice, opcao in enumerate(missao["opcoes"]):
        botao(tela, ui, (x, y + 61 * indice, largura, 55), f'{"ABCD"[indice]}. {opcao}',
              ("item", indice), selecionado=indice in estado["selecionadas"])


def desenhar_audio(tela, ui, estado, missao):
    tocando = CANAL is not None and CANAL.get_busy()
    # Indicador visual de arquivo sonoro, não uma forma de onda medida.
    for i in range(36):
        altura = 3 + (i * 7 % 13)
        cor = c.OURO if tocando else "#547267"
        pygame.draw.rect(tela, cor, (610 + i * 8, 298 - altura // 2, 3, altura))
    for indice, rotulo in enumerate(missao["rotulos_audio"]):
        ativo = tocando and ATIVO == indice
        legenda = f'{rotulo} · ' + ("Tocando" if ativo else "Reproduzir")
        botao(tela, ui, (36 + 333 * indice, 224, 312, 48), legenda, ("audio", indice),
              not estado["mudo"], selecionado=ativo)
    botao(tela, ui, (700, 224, 224, 48), "Interromper", ("parar", None), tocando)
    aviso = "Transcrição no dossiê acima."
    if estado["mudo"]:
        aviso = "Som desligado. Use a transcrição acima."
    elif FALHA_AUDIO:
        aviso = "Áudio indisponível. Use a transcrição acima."
    texto(tela, aviso, 36, 284, "rotulo", c.SUAVE)
    desenhar_opcoes(tela, ui, estado, missao, 309)


def desenhar_dialogo(tela, ui, estado, missao):
    tipo = missao["tipo"]
    painel(tela, (36, 231, 242, 284), "#1A3331")
    if tipo == "debate":
        # Estúdio: iluminação, tarja de transmissão e dois púlpitos.
        pygame.draw.rect(tela, "#344D61", (48, 245, 218, 201))
        for x in range(57, 266, 25):
            pygame.draw.rect(tela, "#41596A", (x, 249, 4, 185))
        pygame.draw.polygon(tela, "#596F80", [(55, 247), (95, 247), (135, 378), (48, 378)])
        pygame.draw.polygon(tela, "#596F80", [(218, 247), (258, 247), (266, 378), (178, 378)])
        pygame.draw.rect(tela, "#B54D46", (55, 251, 88, 25))
        texto(tela, "AO VIVO", 60, 254, "rotulo", c.MARFIM)
        imagem(tela, "apresentador.png", (58, 297, 86, 97))
        imagem(tela, "jogador.png", (144, 291, 105, 105))
        for x in (61, 163):
            pygame.draw.rect(tela, "#675748", (x, 394, 86, 45))
            pygame.draw.rect(tela, c.OURO, (x, 394, 86, 4))
        texto(tela, "ESTÚDIO AURORA", 54, 461, "rotulo", c.OURO)
        texto(tela, "Mesa de debate", 54, 482, "rotulo", c.SUAVE, 210)
        desenhar_opcoes(tela, ui, estado, missao, 253, 298, 626)
    elif tipo == "social":
        pygame.draw.rect(tela, "#D3B779", (48, 245, 218, 40))
        texto(tela, "FAROL", 60, 249, "grande", c.FUNDO)
        imagem(tela, "jogador.png", (55, 297, 48, 48))
        texto(tela, "Campanha", 109, 296, "botao")
        texto(tela, "@candidato", 109, 319, "rotulo", c.SUAVE)
        rotulo, nota = QUADROS_DIALOGO[missao["id"]]
        texto(tela, rotulo, 55, 357, "rotulo", c.OURO, 205)
        texto(tela, nota, 55, 386, "corpo", largura=205)
        pygame.draw.line(tela, "#547267", (55, 476), (257, 476), 2)
        texto(tela, "Perfil fictício", 55, 485, "rotulo", c.SUAVE)
        texto(tela, "COMPOSITOR  /  ESCOLHA O POST", 298, 229, "rotulo", c.OURO)
        desenhar_opcoes(tela, ui, estado, missao, 253, 298, 626)
    else:
        pygame.draw.rect(tela, "#90BC9A", (48, 245, 218, 40))
        texto(tela, "ECO  /  CHAT", 59, 254, "botao", c.FUNDO)
        painel(tela, (50, 297, 212, 45), "#30423D")
        texto(tela, "Você: confirme.", 58, 308, "rotulo", largura=197)
        painel(tela, (50, 352, 212, 108), "#263C36")
        rotulo, nota = QUADROS_DIALOGO[missao["id"]]
        texto(tela, missao["fala_eco"], 58, 360, "rotulo", c.VERDE, 196)
        texto(tela, "Fonte: " + nota, 58, 418, "rotulo", c.SUAVE, 196)
        texto(tela, "Conferir na fonte", 55, 482, "rotulo", c.OURO, 207)
        texto(tela, "CORRIGIR RESPOSTA DO ASSISTENTE", 298, 229, "rotulo", c.OURO)
        desenhar_opcoes(tela, ui, estado, missao, 253, 298, 626)

def pode_confirmar(estado):
    validacao = estado["missao"]["validacao"]
    if validacao == "numerica":
        return sum(estado["orcamento"]) == c.ORCAMENTO
    return validacao == "multipla" or bool(estado["selecionadas"])


def desenhar_missao(tela, ui, estado):
    missao = estado["missao"]
    tipo = missao["tipo"]
    regulares = [m for m in missoes_da_regiao(missao["territorio"]) if m["id"] != c.ID_FINAL]
    feitas = sum(m["id"] in estado["respostas"] for m in regulares)
    etapa = "DEBATE FINAL" if missao["id"] == c.ID_FINAL else f'{missao["territorio"]} {feitas + 1}/{len(regulares)}'
    cabecalho(tela, ui, estado, f'{etapa}  /  {AMBIENTES[tipo]}', missao["titulo"])
    painel(tela, (36, 106, 888, 105))
    texto(tela, missao["contexto"], 52, 115, largura=856)
    if tipo == "captcha":
        desenhar_grade(tela, ui, estado, missao)
    elif tipo == "imagens":
        desenhar_comparacao(tela, ui, estado, missao)
    elif tipo == "noticias":
        desenhar_pistas(tela, ui, estado, missao)
    elif tipo == "recursos":
        desenhar_orcamento(tela, ui, estado, missao)
    elif tipo == "audio":
        desenhar_audio(tela, ui, estado, missao)
    else:
        desenhar_dialogo(tela, ui, estado, missao)
    rodape(tela, ui, ("Pausar", ("tela", "menu")),
           ("Confirmar", ("confirmar", None)), pode_confirmar(estado))
