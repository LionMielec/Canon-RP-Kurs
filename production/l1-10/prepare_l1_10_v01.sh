#!/bin/bash
# Canon RP kurs — L1-10-V01: ten sam strumień wody przy 1/60 i 1/500,
# pełne kadry i wycinki dołu strumienia (D-102).
#
# Wejście: oryginały z Higgsfield (Nano Banana 3, 17.12.2026, 4992 × 3328),
# zapisane jako
#   production/l1-10/renders/l1-10-v01-160-oryginal.png
#     (1/60, generacja 0eb1353f-6fa2-4424-b4dd-e6f524145295)
#   production/l1-10/renders/l1-10-v01-1500-oryginal.png
#     (1/500, generacja 27ba77a9-c1d9-451e-a164-b8823c8a9109)
# Folder renders jest poza Git (D-078); oryginały pobiera się ręcznie.
#
# Wyjście (app/dist/assets/lessons/l1-10/):
#   l1-10-v01-160.jpg, l1-10-v01-1500.jpg         — pełny kadr, 1200 × 800,
#   l1-10-v01-160-dol.jpg, l1-10-v01-1500-dol.jpg — dół strumienia, 1200 × 800.
#
# Jakość JPEG 85 i osadzony profil sRGB — jak production/l1-09/prepare_l1_09_v01.sh.
# Oryginały nie mają profilu kolorów.
#
# Uruchomienie z katalogu repozytorium:
#   bash production/l1-10/prepare_l1_10_v01.sh

set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$HERE/../.." && pwd)"
RENDERS="$HERE/renders"
OUT="$REPO/app/dist/assets/lessons/l1-10"
PROFILE="/System/Library/ColorSync/Profiles/sRGB Profile.icc"
QUALITY=85

SRC_W=4992
SRC_H=3328
FULL_W=1200
FULL_H=800

# Wycinek dołu strumienia — współrzędne w pikselach oryginału 4992 × 3328,
# od lewego górnego rogu. Ten sam prostokąt w obu obrazach. Przy 1/500 widać
# w nim kilka całych kropel, przy 1/60 gładką smugę; na dole brzeg blatu.
# 1650 × 1100 → 1200 × 800 (proporcja 3:2).
CUT_X=1658
CUT_Y=1640
CUT_W=1650
CUT_H=1100

[ -f "$PROFILE" ] || { echo "BRAK profilu sRGB: $PROFILE" >&2; exit 1; }

dim() { sips -g "$1" "$2" | awk -v k="$1:" '$1 == k { print $2 }'; }

mkdir -p "$OUT"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

for n in 160 1500; do
  SRC="$RENDERS/l1-10-v01-$n-oryginal.png"
  [ -f "$SRC" ] || { echo "BRAK oryginału: $SRC" >&2; exit 1; }
  if [ "$(dim pixelWidth "$SRC")" != "$SRC_W" ] || [ "$(dim pixelHeight "$SRC")" != "$SRC_H" ]; then
    echo "Oryginał $SRC nie ma ${SRC_W} × ${SRC_H}" >&2
    exit 1
  fi

  # Pełny kadr.
  sips -s format jpeg -s formatOptions "$QUALITY" --embedProfile "$PROFILE" \
    -z "$FULL_H" "$FULL_W" "$SRC" --out "$OUT/l1-10-v01-$n.jpg" >/dev/null

  # Dół strumienia: najpierw przycięcie, potem zmniejszenie — w dwóch
  # wywołaniach, bo sips w jednym wywołaniu skaluje przed przycięciem.
  sips -c "$CUT_H" "$CUT_W" --cropOffset "$CUT_Y" "$CUT_X" "$SRC" --out "$TMP/dol-$n.png" >/dev/null
  sips -s format jpeg -s formatOptions "$QUALITY" --embedProfile "$PROFILE" \
    -z "$FULL_H" "$FULL_W" "$TMP/dol-$n.png" --out "$OUT/l1-10-v01-$n-dol.jpg" >/dev/null
done

for f in l1-10-v01-160.jpg l1-10-v01-160-dol.jpg l1-10-v01-1500.jpg l1-10-v01-1500-dol.jpg; do
  echo "$f: $(dim pixelWidth "$OUT/$f") × $(dim pixelHeight "$OUT/$f")"
done
