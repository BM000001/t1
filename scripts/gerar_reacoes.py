"""Prepara efeitos de gravações licenciadas, sem síntese de voz."""
import subprocess
import tempfile
import time
from pathlib import Path
from urllib.request import Request, urlopen

DESTINO = Path(__file__).resolve().parent.parent / "assets" / "audios"
BASE = "https://upload.wikimedia.org/wikipedia/commons/"
FONTES = {
    "palmas": BASE + "0/09/Applause_ii.ogg",
    "risada": BASE + "e/eb/Small_group_laughter.ogg",
    "trombone": BASE + "3/3e/Sad_Trombone.wav",
    "grito": BASE + "3/32/UncleSigmund_-_ahhh_%28cc0%29_%28freesound%29.mp3",
    "surpresa": BASE + "5/51/Whoot_sound.ogg",
    "festa": BASE + "c/cb/Cartoon_Laugh.ogg",
}
EFEITOS = [
    ("meme_acerto_1", "palmas", 0, 1.4),
    ("meme_acerto_2", "risada", 0.5, 1.2),
    ("meme_acerto_3", "palmas", 3, 1.5),
    ("meme_acerto_4", "festa", 1, 1.2),
    ("meme_erro_1", "trombone", 0, 2.5),
    ("meme_erro_2", "grito", 0, 1.3),
    ("meme_erro_3", "surpresa", 0, 1.0),
    ("meme_erro_4", "risada", 2, 1.3),
    ("meme_vitoria", "palmas", 1, 3.0),
    ("meme_derrota", "trombone", 0, 4.5),
]
MARCA = DESTINO / ".reacoes-gravadas-v1"

def baixar(url, caminho):
    for tentativa in range(3):
        try:
            pedido = Request(url, headers={"User-Agent": "CampanhaPresidencial/1.0 (educational game; https://github.com/BM000001/t1)"})
            with urlopen(pedido, timeout=35) as resposta:
                caminho.write_bytes(resposta.read())
            return
        except Exception:
            if tentativa == 2:
                raise
            time.sleep(2 ** tentativa)

def main():
    if MARCA.exists() and all((DESTINO / (nome + ".wav")).exists() for nome, _, _, _ in EFEITOS):
        return
    with tempfile.TemporaryDirectory() as pasta:
        pasta = Path(pasta)
        for nome, url in FONTES.items():
            baixar(url, pasta / nome)
        for nome, fonte, inicio, duracao in EFEITOS:
            saida = pasta / (nome + ".wav")
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(inicio),
                            "-i", str(pasta / fonte), "-t", str(duracao),
                            "-af", "afade=t=in:d=0.015,afade=t=out:st=" + str(max(0, duracao - 0.09)) + ":d=0.09,alimiter=limit=0.65:level=false",
                            "-ac", "1", "-ar", "22050", "-c:a", "pcm_s16le", str(saida)], check=True)
            print("Efeito preparado:", nome)
        for nome, _, _, _ in EFEITOS:
            (DESTINO / (nome + ".wav")).write_bytes((pasta / (nome + ".wav")).read_bytes())
    MARCA.write_text("Gravações licenciadas; ver docs/RECURSOS.md.", encoding="utf-8")

if __name__ == "__main__":
    main()
