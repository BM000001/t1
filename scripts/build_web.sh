#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python scripts/gerar_reacoes.py
estagio=$(mktemp -d)
trap 'rm -rf "$estagio"' EXIT
mkdir "$estagio/campanha"
cp ./*.py favicon.png "$estagio/campanha/"
cp -R assets "$estagio/campanha/"
python -m pygbag --build --no_opt --width 960 --height 640 "$estagio/campanha"
mkdir -p build/web
cp "$estagio/campanha/build/web/campanha.apk" build/web/
cp index.html favicon.png .nojekyll build/web/
python scripts/integrar_audio.py
