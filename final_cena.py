"""Quadrinhos finais: texto, sprites e formas simples em pixel art."""
import pygame
import config as c
import telas as t

VITORIA = [
    ("A última apuração", "Mara acompanha os números. A campanha inteira chega ao momento decisivo.", "gabinete"),
    ("ELEITO!", "O resultado saiu: você venceu a eleição fictícia! Mara comemora ao seu lado.", "telão"),
    ("A festa da vitória", "A notícia chega às ruas. O público comemora a vitória da campanha.", "palco"),
    ("O primeiro discurso", "Candidato: Vamos usar a tecnologia com responsabilidade, transparência e respeito às pessoas.", "discurso"),
    ("Um novo capítulo", "A vitória é só o começo. Cada decisão responsável pode fazer a diferença.", "amanhecer")
]
DERROTA = [
    ("A última apuração", "Mara acompanha os números. O resultado da eleição está prestes a sair.", "gabinete"),
    ("Não foi desta vez", "A campanha não alcançou o apoio necessário. O candidato recebe o resultado.", "telão"),
    ("Uma nova chance", "Mara: Ainda podemos aprender com nossas escolhas. Revise as decisões e tente novamente.", "amanhecer")
]
DURACAO = 5500


def quadros(estado):
    if estado["resultado"] == "Vitória":
        return VITORIA
    return DERROTA


def publico(tela):
    cores = ["#385D55", "#718B72", "#A18B64", "#4D6668"]
    for linha in range(2):
        for i in range(18):
            x = 42 + i * 50 + linha * 10
            y = 404 + linha * 26
            pygame.draw.rect(tela, cores[(i + linha) % 4], (x, y, 26, 30))
            pygame.draw.rect(tela, "#C5A486", (x + 6, y - 12, 14, 15))


def confetes(tela):
    cores = [c.OURO, c.MARFIM, c.VERDE, "#D48667"]
    tempo = pygame.time.get_ticks() // 45
    for i in range(48):
        x = 42 + (i * 97) % 870
        y = 106 + (i * 41 + tempo * (1 + i % 3)) % 300
        pygame.draw.rect(tela, cores[i % 4], (x, y, 6, 9))


def desenhar(tela, ui, estado):
    lista = quadros(estado)
    indice = estado["pagina"]
    titulo, frase, cenario = lista[indice]
    venceu = estado["resultado"] == "Vitória"
    t.cabecalho(tela, ui, estado, f"EPÍLOGO · QUADRO {indice + 1}/{len(lista)}", titulo)
    t.painel(tela, (36, 102, 888, 350), "#182F2F", c.OURO)
    if cenario == "gabinete":
        t.imagem(tela, "gabinete.png", (40, 106, 880, 342))
        t.imagem(tela, "jogador.png", (210, 222, 182, 182))
        t.imagem(tela, "assessora.png", (530, 228, 145, 162))
        t.painel(tela, (320, 120, 320, 70), "#142D29")
        t.texto(tela, "APURAÇÃO EM CURSO...", 343, 139, "botao", c.OURO)
    elif cenario == "telão":
        t.imagem(tela, "gabinete.png", (40, 106, 880, 342))
        t.imagem(tela, "jogador.png", (160, 235, 184, 184))
        t.imagem(tela, "assessora.png", (650, 246, 138, 154))
        t.painel(tela, (274, 132, 412, 110), "#142D29", c.OURO)
        manchete = "ELEITO!" if venceu else "DERROTA"
        cor = c.VERDE if venceu else "#F1A9A0"
        t.texto(tela, manchete, 310, 145, "titulo", cor)
        t.texto(tela, f"{estado['pontos']} pontos na campanha", 310, 201, "rotulo")
        if venceu:
            confetes(tela)
    elif cenario in ("palco", "discurso"):
        pygame.draw.rect(tela, "#213D42", (40, 106, 880, 342))
        for x in (82, 795):
            pygame.draw.polygon(tela, "#3C5853", [(x, 110), (x + 40, 110), (480, 390)])
        pygame.draw.rect(tela, "#756344", (88, 355, 784, 28))
        t.painel(tela, (286, 119, 388, 77), "#142D29", c.OURO)
        t.texto(tela, "IA RESPONSÁVEL", 317, 135, "grande", c.OURO)
        t.imagem(tela, "jogador.png", (390, 202, 170, 170))
        t.imagem(tela, "assessora.png", (600, 230, 105, 118))
        if cenario == "discurso":
            pygame.draw.rect(tela, "#755E43", (419, 312, 120, 63))
            pygame.draw.rect(tela, c.OURO, (419, 312, 120, 5))
        publico(tela)
        if cenario == "palco":
            confetes(tela)
    else:
        pygame.draw.rect(tela, "#29494A", (40, 106, 880, 342))
        pygame.draw.rect(tela, "#E1BF77" if venceu else "#ABB8B1", (660, 145, 82, 82))
        for i in range(12):
            altura = 55 + (i * 47) % 110
            pygame.draw.rect(tela, "#213934", (40 + i * 73, 448 - altura, 66, altura))
        t.imagem(tela, "jogador.png", (315, 242, 174, 174))
        t.imagem(tela, "assessora.png", (490, 255, 132, 148))
    # Legenda independente da arte: legível e sem texto gravado na imagem.
    t.painel(tela, (36, 465, 888, 90), "#263C36")
    t.texto_area(tela, frase, (54, 478, 848, 65))
    t.rodape(tela, ui, ("Pular história", ("pular_final", None)),
             ("Ver placar" if indice == len(lista) - 1 else "Próximo quadro", ("quadro_final", None)))
    for i in range(len(lista)):
        cor = c.OURO if i == indice else "#527063"
        pygame.draw.rect(tela, cor, (440 + i * 18, 592, 11, 11))
