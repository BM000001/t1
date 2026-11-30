"""Converte falas OGG para WAV compatível com Safari e incorpora no HTML web."""
import base64
import json
import subprocess
from pathlib import Path

arquivos = {}
for arquivo in Path("assets/audios").iterdir():
    if arquivo.suffix == ".ogg":
        dados = subprocess.check_output([
            "ffmpeg", "-v", "error", "-i", str(arquivo),
            "-ac", "1", "-ar", "22050", "-f", "wav", "pipe:1"
        ])
        # Corrige os tamanhos RIFF do WAV produzido em pipe (sem busca).
        dados = bytearray(dados)
        dados[4:8] = (len(dados) - 8).to_bytes(4, "little")
        pos = 12
        while pos + 8 <= len(dados):
            tamanho = int.from_bytes(dados[pos + 4:pos + 8], "little")
            if dados[pos:pos + 4] == b"data":
                dados[pos + 4:pos + 8] = (len(dados) - pos - 8).to_bytes(4, "little")
                break
            pos += 8 + tamanho + tamanho % 2
    elif arquivo.suffix == ".wav":
        dados = arquivo.read_bytes()
    else:
        continue
    arquivos[arquivo.name] = base64.b64encode(dados).decode("ascii")

pagina = Path("build/web/index.html")
html = pagina.read_text(encoding="utf-8")
marcador = "const campanhaArquivos = {}; // CAMPANHA_AUDIO"
assert marcador in html and len(arquivos) == 18
pagina.write_text(html.replace(marcador, "const campanhaArquivos = " + json.dumps(arquivos) + ";"), encoding="utf-8")
