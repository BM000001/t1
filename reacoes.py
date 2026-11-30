"""Reações humorísticas; não interferem na pontuação nem nas perguntas."""

ACERTOS = [
    ("meme_acerto_1", "Aí sim, patrão!"),
    ("meme_acerto_2", "Amassou!"),
    ("meme_acerto_3", "É sobre isso!"),
    ("meme_acerto_4", "O candidato tá on!")
]
ERROS = [
    ("meme_erro_1", "Errou, miserável!"),
    ("meme_erro_2", "Fááá!"),
    ("meme_erro_3", "Aí complicou!"),
    ("meme_erro_4", "Foi de base!")
]
VITORIA = ("meme_vitoria", "É o brabo! Deu bom!")
DERROTA = ("meme_derrota", "Fááá! Foi de base!")


def da_missao(estado, acertou):
    quantidade = 0
    for registro in estado["respostas"].values():
        if registro["acertou"] == acertou:
            quantidade += 1
    if acertou:
        lista = ACERTOS
    else:
        lista = ERROS
    return lista[(quantidade - 1) % len(lista)]


def da_eleicao(estado):
    if estado["resultado"] == "Vitória":
        return VITORIA
    return DERROTA
