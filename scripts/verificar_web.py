"""Ensaio opcional com o canvas real. Requer Playwright e Pillow."""
import argparse
from io import BytesIO
from pathlib import Path
from time import monotonic

from PIL import Image
from playwright.sync_api import sync_playwright

OURO = (211, 183, 121)
GRAFITE = (48, 66, 61)
PAINEL = (32, 59, 53)
CAMINHO = Path("build") / "capturas-web"


def esperar_cor(canvas, x, y, cor, limite=12):
    prazo = monotonic() + limite
    while monotonic() < prazo:
        captura = Image.open(BytesIO(canvas.screenshot(timeout=6000))).convert("RGB")
        ponto = (x * captura.width // 960, y * captura.height // 640)
        if captura.getpixel(ponto) == cor:
            return
    raise AssertionError(f"Canvas em {x},{y}: esperado {cor}, visto {captura.getpixel(ponto)}")


def verificar_acerto(canvas):
    captura = Image.open(BytesIO(canvas.screenshot())).convert("RGB")
    faixa = captura.crop((0, 0, captura.width, captura.height // 3))
    cores = faixa.getcolors(faixa.width * faixa.height)
    assert any(cor == (144, 188, 154) and total > 20 for total, cor in cores)


def tocar(pagina, canvas, x, y, celular):
    caixa = canvas.bounding_box()
    destino = (caixa["x"] + x * caixa["width"] / 960,
               caixa["y"] + y * caixa["height"] / 640)
    if celular:
        pagina.touchscreen.tap(*destino)
    else:
        pagina.mouse.click(*destino)
        pagina.mouse.move(1, 1)
    pagina.wait_for_timeout(110)


def verificar(navegador, dispositivo, url, nome):
    celular = dispositivo is not None
    opcoes = dict(dispositivo) if celular else {"viewport": {"width": 1100, "height": 720}}
    pagina = navegador.new_page(ignore_https_errors=True, **opcoes)
    erros = []
    pagina.on("pageerror", lambda erro: erros.append(str(erro)))
    pagina.on("console", lambda msg: erros.append(msg.text) if "Traceback" in msg.text else None)
    pagina.goto(url, timeout=60000)
    canvas = pagina.locator("#canvas")
    pagina.wait_for_function('document.querySelector("#canvas").width === 960', timeout=60000)
    esperar_cor(canvas, 100, 390, OURO, limite=45)
    canvas.screenshot(path=CAMINHO / f"{nome}-menu.png")
    tocar(pagina, canvas, 250, 382, celular)
    esperar_cor(canvas, 700, 603, OURO)
    tocar(pagina, canvas, 796, 595, celular)
    esperar_cor(canvas, 580, 172, GRAFITE)
    caixa = canvas.bounding_box()
    assert abs(caixa["width"] / caixa["height"] - 1.5) < 0.02
    canvas.screenshot(path=CAMINHO / f"{nome}-mapa.png")
    if celular:
        tocar(pagina, canvas, 720, 230, celular)
    else:
        tocar(pagina, canvas, 720, 171, celular)
    esperar_cor(canvas, 65, 164, GRAFITE)
    tocar(pagina, canvas, 315, 167, celular)
    if celular:
        esperar_cor(canvas, 50, 530, GRAFITE)
        tocar(pagina, canvas, 150, 270, celular)
        esperar_cor(canvas, 49, 304, OURO)
        tocar(pagina, canvas, 450, 382, celular)
        tocar(pagina, canvas, 750, 490, celular)
    else:
        esperar_cor(canvas, 45, 500, GRAFITE)
        tocar(pagina, canvas, 223, 360, celular)
        esperar_cor(canvas, 46, 500, OURO)
    canvas.screenshot(path=CAMINHO / f"{nome}-missao.png")
    tocar(pagina, canvas, 800, 596, celular)
    esperar_cor(canvas, 45, 519, PAINEL)
    verificar_acerto(canvas)
    canvas.screenshot(path=CAMINHO / f"{nome}-feedback.png")
    if celular:
        tocar(pagina, canvas, 800, 596, celular)
        esperar_cor(canvas, 580, 228, GRAFITE)
        tocar(pagina, canvas, 720, 230, celular)
        esperar_cor(canvas, 55, 372, GRAFITE)
        tocar(pagina, canvas, 315, 373, celular)
        esperar_cor(canvas, 55, 250, GRAFITE)
        tocar(pagina, canvas, 182, 247, celular)
        esperar_cor(canvas, 55, 257, OURO, limite=3)
        canvas.screenshot(path=CAMINHO / f"{nome}-audio.png")
        tocar(pagina, canvas, 842, 45, celular)  # silenciar
        tocar(pagina, canvas, 370, 342, celular)
        tocar(pagina, canvas, 800, 596, celular)
        esperar_cor(canvas, 45, 519, PAINEL)
        verificar_acerto(canvas)
        print(f"{nome}: toque, áudio ativo, silenciamento e resposta por transcrição aprovados.")
    assert not erros, erros
    print(f"{nome}: menu, prólogo, mapa, seleção, confirmação e feedback aprovados.")
    pagina.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", default="http://localhost:8000")
    parser.add_argument("--chromium", help="executável alternativo do Chromium")
    parser.add_argument("--motor", choices=["chromium", "webkit", "ambos"], default="ambos")
    args = parser.parse_args()
    CAMINHO.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as playwright:
        if args.motor in ("chromium", "ambos"):
            navegador = playwright.chromium.launch(executable_path=args.chromium)
            verificar(navegador, None, args.url, "chromium")
            navegador.close()
        if args.motor in ("webkit", "ambos"):
            navegador = playwright.webkit.launch()
            verificar(navegador, playwright.devices["iPhone 13 landscape"], args.url, "webkit")
            navegador.close()


if __name__ == "__main__":
    main()
