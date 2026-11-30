"""Gera falas originais com voz sintética; requer eSpeak NG e FFmpeg."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from reacoes import ACERTOS, ERROS, VITORIA, DERROTA

destino = Path(__file__).resolve().parent.parent / "assets" / "audios"
falas = ACERTOS + ERROS + [VITORIA, DERROTA]
if all((destino / (nome + ".wav")).exists() for nome, frase in falas):
    print("Reações já geradas.")
    sys.exit(0)

espeak = shutil.which("espeak-ng") or shutil.which("espeak")
if not espeak or not shutil.which("ffmpeg"):
    sys.exit("Instale eSpeak NG e FFmpeg para gerar as reações.")

with tempfile.TemporaryDirectory() as pasta:
    temporario = Path(pasta) / "voz.wav"
    for nome, frase in falas:
        if nome.startswith("meme_erro"):
            tom = "35"
        else:
            tom = "65"
        subprocess.run([espeak, "-v", "pt-br", "-s", "175", "-p", tom,
                        "-a", "115", "-w", str(temporario), frase], check=True)
        # Normaliza o pico e deixa as falas no mesmo formato dos efeitos.
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(temporario),
                        "-af", "alimiter=limit=0.7:level=false",
                        "-ac", "1", "-ar", "22050", "-c:a", "pcm_s16le",
                        str(destino / (nome + ".wav"))], check=True)
        print("Gerado:", nome)
