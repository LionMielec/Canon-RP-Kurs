#!/bin/sh
# Canon RP kurs — L1-10-V03 i L1-10-V05: rysunki z instrukcji PL (D-056).
# Pliki wynikowe kończą się na -canon: zostają lokalnie, poza Git i poza review/.
# Używa production/l1-07/v03/prepare_v03_canon.swift bez zmian.
# Prostokąt wycinka w punktach PDF, od lewego górnego rogu strony; skala 15 jak L1-07-V03.
#   V03 — s. 98, krok 4: dolny pasek „1/125  F4.0” i skala jasności.
#   V05 — s. 99, pierwszy rysunek: „1/500” i migające „F4.0” (za ciemno).
# Uruchamiać z katalogu głównego repozytorium.
set -eu
PDF=materials/canon-official/Canon-EOS-RP-Zaawansowana-instrukcja-PL-2019.pdf
SWIFT=production/l1-07/v03/prepare_v03_canon.swift
OUT=app/dist/assets/lessons/l1-10
mkdir -p "$OUT"
swift "$SWIFT" "$PDF" 98 15 "$OUT/l1-10-v03-czas-canon.png" 16.9 326.5 91 9.7
swift "$SWIFT" "$PDF" 99 15 "$OUT/l1-10-v05-miga-f-canon.png" 27.5 42 51.5 20
