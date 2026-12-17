#!/bin/sh
# Canon RP kurs — L1-10-V02: pokrętło trybów, oznaczenie napisu Tv (D-102).
# Ten sam wycinek co L1-07-V02 i L1-04-V02 (620 × 620 px, lewy górny róg
# x 900, y 700 w zdjęciu fbe2fd62…, 2048 × 1592 px), te same ustawienia sips
# co production/l1-07/v02/prepare_v02.sh. Oznaczenie napisu Tv rysuje aplikacja
# jako znacznik „halo”: środek x 49,2 %, y 32,8 %, szerokość 8,5 %, wysokość 11 %.
# Uruchamiać z katalogu głównego repozytorium.
set -eu
SRC=materials/camera-source-pack-2026-09-24/raw/fbe2fd62-e8ab-465b-b340-b6d0b4458622.jpg
OUT=app/dist/assets/lessons/l1-10/l1-10-v02-pokretlo-tv.jpg
mkdir -p "$(dirname "$OUT")"
sips -s format jpeg -s formatOptions 92 -c 620 620 --cropOffset 700 900 "$SRC" --out "$OUT" >/dev/null
sips -g pixelWidth -g pixelHeight "$OUT"
