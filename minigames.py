"""Apresentações dos minigames. A confirmação passa pelas regras de funcoes.py."""
import pygame

import config as c
from dados import AMBIENTES, QUADROS_DIALOGO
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
        botao(tela, ui, (x, y, 284, 100), f"{indice + 1}  {item}", ("item", indice),
              selecionado=indice in estado["selecionadas"], arte=item + ".png")


def desenhar_comparacao(tela, ui, estado, missao):
    for indice, arquivo in enumerate(missao["imagens"]):
        x = 36 + indice * 451
        botao(tela, ui, (x, 231, 437, 278), f'{"AB"[indice]}  ·  {missao["opcoes"][indice]}',
              ("item", indice), selecionado=indice in estado["selecionadas"], arte=arquivo)


def desenhar_pistas(tela, ui, estado, missao):
    largura = 888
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
        botao(tela, ui, (36, 225 + 76 * indice, largura, 68), f"{indice + 1}. {item}",
              ("item", indice), selecionado=indice in estado["selecionadas"])


def desenhar_orcamento(tela, ui, estado, missao):
    valores = estado["orcamento"]
    for indice, categoria in enumerate(c.CATEGORIAS):
        y = 221 + indice * 69
        valor = valores[indice]
        painel(tela, (36, y, 888, 59))
        texto(tela, categoria, 56, y + 13, "botao")
        texto(tela, f'Mínimo {missao["requisitos"][indice]}', 336, y + 16, "rotulo", c.SUAVE)
        botao(tela, ui, (575, y + 6, 75, 45), "-10", ("ajustar", (indice, -c.PASSO)),
              valor >= c.PASSO)
        texto(tela, f"{valor:3} cr.", 684, y + 15, "rotulo", c.OURO)
        botao(tela, ui, (814, y + 6, 86, 45), "+10", ("ajustar", (indice, c.PASSO)),
              sum(valores) < c.ORCAMENTO)
    texto(tela, f'Restam {c.ORCAMENTO - sum(valores)} de {c.ORCAMENTO} créditos', 36, 512, "botao", c.OURO)


def desenhar_opcoes(tela, ui, estado, missao, y, x=36, largura=888):
    for indice, opcao in enumerate(missao["opcoes"]):
        botao(tela, ui, (x, y + 72 * indice, largura, 64), f'{"ABC"[indice]}. {opcao}',
              ("item", indice), selecionado=indice in estado["selecionadas"])


def desenhar_audio(tela, ui, estado, missao):
    tocando = CANAL is not None and CANAL.get_busy()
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
    desenhar_opcoes(tela, ui, estado, missao, 316)


def desenhar_dialogo(tela, ui, estado, missao):
    tipo = missao["tipo"]
    painel(tela, (36, 231, 242, 284), "#1A3331")
    if tipo == "debate":
        pygame.draw.rect(tela, "#344D61", (48, 245, 218, 201))
        for x in range(57, 266, 25):
            pygame.draw.rect(tela, "#41596A", (x, 249, 4, 185))
        imagem(tela, "apresentador.png", (58, 297, 86, 97))
        imagem(tela, "jogador.png", (144, 291, 105, 105))
        pygame.draw.rect(tela, "#675748", (61, 394, 189, 45))
        pygame.draw.rect(tela, c.OURO, (61, 394, 189, 4))
        texto(tela, "ESTÚDIO AURORA", 54, 461, "rotulo", c.OURO)
        texto(tela, "Mesa de debate", 54, 482, "rotulo", c.SUAVE, 210)
    else:
        marca = "FAROL" if tipo == "social" else "ECO"
        pygame.draw.rect(tela, c.OURO if tipo == "social" else c.VERDE, (57, 252, 198, 50))
        texto(tela, marca, 72, 258, "grande", c.FUNDO)
        rotulo, nota = QUADROS_DIALOGO[missao["id"]]
        texto(tela, rotulo, 57, 325, "rotulo", c.OURO)
        texto(tela, nota, 57, 359, largura=198)
        pygame.draw.line(tela, "#547267", (57, 447), (255, 447), 2)
        rotulo = "Rascunhos de post" if tipo == "social" else "Conferir resposta"
        texto(tela, rotulo, 57, 467, "rotulo", c.SUAVE)
    desenhar_opcoes(tela, ui, estado, missao, 258, 298, 626)


def pode_confirmar(estado):
    validacao = estado["missao"]["validacao"]
    if validacao == "numerica":
        return sum(estado["orcamento"]) == c.ORCAMENTO
    return validacao == "multipla" or bool(estado["selecionadas"])


def desenhar_missao(tela, ui, estado):
    missao = estado["missao"]
    tipo = missao["tipo"]
    cabecalho(tela, ui, estado, f'{AMBIENTES[tipo]}  /  {missao["id"]}', missao["titulo"])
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
    rodape(tela, ui, ("Voltar às missões", ("tela", "regiao")),
           ("Confirmar", ("confirmar", None)), pode_confirmar(estado))
