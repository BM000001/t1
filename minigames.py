"""Apresentações dos minigames. A confirmação passa pelas regras de funcoes.py."""
import pygame
import sys

WEB = sys.platform == "emscripten"

import config as c
from dados import AMBIENTES, QUADROS_DIALOGO
from funcoes import missoes_da_regiao
from telas import botao, cabecalho, imagem, painel, rodape, texto, texto_area

AUDIOS = {}
CANAL = None
CANAL_EFEITO = None
ATIVO = None
FALHA_AUDIO = False


def atualizar_musica(estado):
    """Trilha em repetição, mais baixa nas missões de áudio."""
    volume = 0.18
    if estado["tela"] in ("feedback", "resultado", "final"):
        volume = 0.07
    if estado["tela"] == "missao" and estado["missao"]["tipo"] == "audio":
        volume = 0.035
    try:
        if WEB:
            import platform
            platform.window.campanhaMusica(not estado["mudo"], volume)
        else:
            if estado["mudo"]:
                if pygame.mixer.get_init():
                    pygame.mixer.music.stop()
                return
            if not pygame.mixer.get_init():
                pygame.mixer.init()
            pygame.mixer.music.set_volume(volume)
            if not pygame.mixer.music.get_busy():
                pygame.mixer.music.load(str(c.ASSETS / "audios" / "trilha.wav"))
                pygame.mixer.music.play(-1)
    except Exception:
        # Se o áudio estiver indisponível, o jogo continua.
        pass


def parar_audio():
    global CANAL, ATIVO, CANAL_EFEITO
    if WEB:
        try:
            import platform
            platform.window.campanhaParar()
        except Exception:
            pass
    if CANAL is not None:
        CANAL.stop()
    CANAL = None
    if CANAL_EFEITO is not None:
        CANAL_EFEITO.stop()
    CANAL_EFEITO = None
    ATIVO = None


def tocar_audio(missao, indice):
    global CANAL, ATIVO, FALHA_AUDIO
    parar_audio()
    try:
        arquivo = missao["audios"][indice]
        if WEB:
            import platform
            FALHA_AUDIO = not bool(platform.window.campanhaTocar(arquivo, False))
            if not FALHA_AUDIO:
                ATIVO = indice
            return
        if not pygame.mixer.get_init():
            pygame.mixer.init()
        if arquivo not in AUDIOS:
            AUDIOS[arquivo] = pygame.mixer.Sound(str(c.ASSETS / "audios" / arquivo))
        CANAL = AUDIOS[arquivo].play()
        FALHA_AUDIO = CANAL is None
        if not FALHA_AUDIO:
            ATIVO = indice
    except Exception:
        FALHA_AUDIO = True


def audio_tocando():
    if WEB:
        try:
            import platform
            return str(platform.window.campanhaEstadoAudio()) == "tocando"
        except Exception:
            return False
    return CANAL is not None and CANAL.get_busy()


def falha_web():
    try:
        import platform
        return str(platform.window.campanhaEstadoAudio()) == "erro"
    except Exception:
        return True


def tocar_reacao(nome, alternativa):
    if WEB or (c.ASSETS / "audios" / (nome + ".wav")).exists():
        tocar_efeito(nome)
    else:
        tocar_efeito(alternativa)


def tocar_efeito(nome):
    global CANAL_EFEITO
    arquivo = nome + ".wav"
    try:
        if WEB:
            import platform
            platform.window.campanhaTocar(arquivo, True)
        else:
            if not pygame.mixer.get_init():
                pygame.mixer.init()
            if arquivo not in AUDIOS:
                AUDIOS[arquivo] = pygame.mixer.Sound(str(c.ASSETS / "audios" / arquivo))
            if CANAL_EFEITO is not None:
                CANAL_EFEITO.stop()
            CANAL_EFEITO = AUDIOS[arquivo].play()
    except Exception:
        # O som é opcional; a campanha permanece jogável.
        pass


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


def desenhar_opcoes(tela, ui, estado, missao, y, x=36, largura=888):
    for indice, opcao in enumerate(missao["opcoes"]):
        botao(tela, ui, (x, y + 61 * indice, largura, 55), f'{"ABCD"[indice]}. {opcao}',
              ("item", indice), selecionado=indice in estado["selecionadas"])


def desenhar_audio(tela, ui, estado, missao):
    tocando = audio_tocando()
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
    elif FALHA_AUDIO or (WEB and ATIVO is not None and not tocando and falha_web()):
        aviso = "Áudio indisponível. Use a transcrição acima."
    texto(tela, aviso, 36, 284, "rotulo", c.SUAVE)
    desenhar_opcoes(tela, ui, estado, missao, 309)


def desenhar_dialogo(tela, ui, estado, missao):
    tipo = missao["tipo"]
    if tipo != "chat":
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
        texto_area(tela, nota, (55, 386, 205, 80))
        pygame.draw.line(tela, "#547267", (55, 476), (257, 476), 2)
        texto(tela, "Perfil fictício", 55, 485, "rotulo", c.SUAVE)
        texto(tela, "COMPOSITOR  /  ESCOLHA O POST", 298, 229, "rotulo", c.OURO)
        desenhar_opcoes(tela, ui, estado, missao, 253, 298, 626)
    else:
        # Dois cartões horizontais, sem texto espremido na coluna lateral.
        painel(tela, (36, 222, 437, 82), "#263C36")
        painel(tela, (487, 222, 437, 82), "#263C36")
        texto(tela, "FONTE ORIGINAL", 49, 230, "rotulo", c.OURO, 410)
        texto_area(tela, missao["fonte_chat"], (49, 255, 410, 42), "corpo")
        texto(tela, "RESPOSTA DO ECO", 500, 230, "rotulo", c.VERDE, 410)
        texto_area(tela, missao["fala_eco"].removeprefix("Eco: "), (500, 255, 410, 42), "corpo")
        desenhar_opcoes(tela, ui, estado, missao, 311)



def pode_confirmar(estado):
    validacao = estado["missao"]["validacao"]
    return validacao == "multipla" or bool(estado["selecionadas"])


def desenhar_missao(tela, ui, estado):
    missao = estado["missao"]
    tipo = missao["tipo"]
    regulares = [m for m in missoes_da_regiao(missao["territorio"]) if m["id"] != c.ID_FINAL]
    feitas = sum(m["id"] in estado["respostas"] for m in regulares)
    etapa = "DEBATE FINAL" if missao["id"] == c.ID_FINAL else f'{missao["territorio"]} {feitas + 1}/{len(regulares)}'
    cabecalho(tela, ui, estado, f'{etapa}  /  {AMBIENTES[tipo]}', missao["titulo"])
    painel(tela, (36, 106, 888, 105))
    texto_area(tela, missao["contexto"], (52, 115, 856, 85))
    if tipo == "captcha":
        desenhar_grade(tela, ui, estado, missao)
    elif tipo == "imagens":
        desenhar_comparacao(tela, ui, estado, missao)
    elif tipo == "noticias":
        desenhar_pistas(tela, ui, estado, missao)
    elif tipo == "audio":
        desenhar_audio(tela, ui, estado, missao)
    else:
        desenhar_dialogo(tela, ui, estado, missao)
    rodape(tela, ui, ("Pausar", ("tela", "menu")),
           ("Confirmar", ("confirmar", None)), pode_confirmar(estado))
