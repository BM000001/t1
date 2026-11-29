"""Captura reproduzível de todas as missões, sem depender de um monitor."""
import os
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pygame
import config as c
import funcoes as f
import minigames as m
import telas
from dados import MISSOES


def capturar(tela, estado, nome, destino):
    ui = {"botoes": [], "mouse": (-1, -1), "foco": None}
    telas.fundo(tela)
    if estado["tela"] == "missao":
        m.desenhar_missao(tela, ui, estado)
    else:
        telas.TELAS[estado["tela"]](tela, ui, estado)
    pygame.image.save(tela, destino / (nome + ".png"))


def main():
    pygame.init()
    tela = pygame.display.set_mode(c.TAMANHO)
    telas.carregar_fontes()
    destino = Path("build/capturas")
    destino.mkdir(parents=True, exist_ok=True)
    estado = f.nova_partida()
    for nome in ("menu", "ajuda", "creditos", "prologo", "mapa"):
        estado["tela"] = nome
        capturar(tela, estado, nome, destino)
    for regiao in c.REGIOES:
        estado = f.nova_partida()
        f.escolher_regiao(estado, regiao)
        estado["tela"] = "regiao"
        capturar(tela, estado, "regiao-" + regiao, destino)
    estado = f.nova_partida()
    f.escolher_regiao(estado, "Norte")
    for missao in MISSOES:
        estado["tela"] = "missao"
        estado["missao"] = missao
        capturar(tela, estado, missao["id"], destino)
    estado["missao"] = next(missao for missao in MISSOES if missao["tipo"] == "captcha")
    estado["descricoes"] = True
    capturar(tela, estado, "captcha-descricoes", destino)
    # Partida completa com erros e acertos para as telas de retorno e apuração.
    estado = f.nova_partida()
    f.escolher_regiao(estado, "Norte")
    for indice, missao in enumerate(MISSOES):
        if missao["validacao"] == "numerica":
            valores = missao["requisitos"].copy()
            valores[0] += c.ORCAMENTO - sum(valores)
        elif missao["validacao"] == "multipla":
            valores = missao["correta"].copy()
        else:
            valores = [missao["correta"]]
        if indice in (2, 7, 12, 16, 21):
            if missao["validacao"] == "numerica":
                valores = [100, 0, 0, 0]
            elif missao["validacao"] == "multipla":
                valores = []
            else:
                valores = [(missao["correta"] + 1) % len(missao["opcoes"])]
        estado["missao"] = missao
        registro = f.registrar_resposta(estado, missao, valores)
        assert registro is not None, missao["id"]
        estado["tela"] = "feedback"
        capturar(tela, estado, "feedback-" + missao["id"], destino)
    estado["recorde"] = estado["pontos"]
    estado["tela"] = "resultado"
    capturar(tela, estado, "apuracao", destino)
    estado["tela"] = "revisao"
    capturar(tela, estado, "revisao", destino)

    lista = ["menu", "prologo", "mapa", "regiao-Centro-Oeste", "N1", "ND1",
             "N2", "ND3", "CO2", "S4", "ND4", "CO6", "feedback-CO4",
             "apuracao", "revisao"]
    painel = pygame.Surface((960, 5 * 238))
    painel.fill(c.FUNDO)
    for i, nome in enumerate(lista):
        x, y = (i % 3) * 320, (i // 3) * 238
        captura = pygame.image.load(str(destino / (nome + ".png")))
        painel.blit(pygame.transform.scale(captura, (312, 208)), (x + 4, y + 4))
        telas.texto(painel, nome, x + 4, y + 213, "rotulo", c.MARFIM, 310)
    pygame.image.save(painel, destino / "painel.png")
    pygame.quit()


if __name__ == "__main__":
    main()
