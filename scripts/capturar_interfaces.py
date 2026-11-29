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
        estado["territorio"] = regiao
        estado["tela"] = "regiao"
        capturar(tela, estado, "regiao-" + regiao, destino)
    for missao in MISSOES:
        estado["tela"] = "missao"
        estado["missao"] = missao
        capturar(tela, estado, missao["id"], destino)
    estado["missao"] = next(missao for missao in MISSOES if missao["tipo"] == "captcha")
    estado["descricoes"] = True
    capturar(tela, estado, "captcha-descricoes", destino)
    pygame.quit()


if __name__ == "__main__":
    main()
