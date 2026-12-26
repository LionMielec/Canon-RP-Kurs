# Canon RP kurs — SPIS OBRAZKÓW (obecnych i przyszłych)

Stan na: 2026-11-22. Dokument roboczy do zaplanowania generowania w Higgsfield. To tylko spis: żadna lekcja ani żaden obrazek nie zostały zmienione. Aktualne statusy materiałów nadal prowadzi `docs/16_ASSET_MANIFEST.md` (D-074); ten plik ich nie zastępuje.

Aktualizacja 17.12.2026: lekcja L1-10 jest gotowa i opublikowana (D-104), jej materiały są w docs/16_ASSET_MANIFEST.md. Liczby w tabeli niżej obejmują lekcje L1-01–L1-09. Nienapisane są teraz L1-11–L1-14.

## Podsumowanie

| Grupa | Liczba identyfikatorów | Bez pliku |
|---|---|---|
| A — scena możliwa do zrobienia w AI | 16 | **0** |
| B — musi być prawdziwe (aparat, przycisk, ekran, menu, obiektyw) | 16 | 2 (L1-04-V18, L1-05-V03) |
| C — nie da się jednoznacznie przypisać | 11 | 7 kart UI bez pliku z założenia (to komponent aplikacji, nie obrazek) |
| D — rysunek lub ekran z instrukcji Canon | 12 | 0 (wszystkie pliki tylko lokalnie, poza Git) |
| **Razem** | **55** | |

- Z grupy A **żaden** obrazek nie jest bez pliku — wszystkie sceny A w lekcjach 1–9 są już gotowe (rendery Blender albo Higgsfield).
- Lekcje zaplanowane, jeszcze nienapisane: **5** (L1-10–L1-14, Poziom 1). Dla Poziomów 2 i 3 w repo nie ma spisu lekcji.
- Materiały przyszłych lekcji zapisane w repo: tylko kierunkowo dla L1-10 (V01–V04, D-099). Dla L1-11–L1-14 w repo nie ma planu obrazków.

## Jak liczono

- Przejrzane: wszystkie lekcje w repo, czyli Poziom 1, lekcje L1-01–L1-09 (`docs/L1-0x_*.md`), dane aplikacji `app/dist/lessons.js` i manifest `docs/16_ASSET_MANIFEST.md`. Innych poziomów ani lekcji w repo nie ma.
- Sekcje „Materiał dla Ani” są w tekstach L1-03–L1-09. Teksty L1-01 i L1-02 takich sekcji nie mają — opis dla nich pochodzi z kart wizualno-produkcyjnych (`docs/L1-01_KARTA_WIZUALNO_PRODUKCYJNA.md`, `docs/L1-02_KARTA_WIZUALNO_PRODUKCYJNA.md`).
- Każdy identyfikator liczony raz, w lekcji, do której należy. Ponowne użycia w innych lekcjach są w osobnej tabeli niżej.
- Kolumna „Opis” to cytat słowo w słowo; w nawiasie plik źródłowy: (lekcja) = tekst lekcji, sekcja „Materiał dla Ani”; (karta) = karta wizualno-produkcyjna; (manifest) = `docs/16_ASSET_MANIFEST.md`, kolumna „Zastosowanie” — tylko gdy tekst lekcji nie opisuje materiału.
- Ścieżki plików są względem `app/dist/`. „(lokalnie)” = plik istnieje na Macu, ale nie jest w Git i nie trafia do wersji publicznej (D-056, D-057).
- „Osoba”: na podstawie opisu w lekcji i manifeście; przy rysunkach Canon sprawdzone na plikach.

## CZĘŚĆ 1 — obrazki w gotowych lekcjach

### L1-01 — Robię swoje pierwsze zdjęcie

| ID | Miejsce | Opis (słowo w słowo) | Grupa | Osoba | Plik |
|---|---|---|---|---|---|
| L1-01-V01 | S01 „Włącz aparat” | „Cel: pokazać dokładnie gdzie i jak włączyć aparat.” (karta) | B | nie | `assets/lessons/l1-01/l1-01-v01-power-switch.jpg` |
| L1-01-V02 | S02 „Ustaw A+” | „Cel: natychmiastowe rozpoznanie pozycji A+.” (karta) | B | nie | `assets/lessons/l1-01/l1-01-v02-mode-a-plus.jpg` |
| L1-01-V03 | S03 „Weź aparat stabilnie” | „Cel: prawa dłoń na uchwycie, lewa pod obiektywem, łokcie bliżej tułowia.” (karta) | C | tak (dłonie, kobiece — D-079) | `assets/lessons/l1-01/l1-01-v03-camera-hold.jpg` |
| L1-01-V04 | S05 „Naciśnij spust do połowy” | „Cel: pokazać różnicę między pierwszym i drugim etapem naciśnięcia.” (karta) | D | nie | `assets/lessons/l1-01/l1-01-v04-shutter-canon.png` (lokalnie) |
| L1-01-V05 | S05 „Naciśnij spust do połowy” | „Cel: pokazać dokładnie, czego Ania ma szukać na ekranie.” (karta) | D | tak (twarz na rysunku Canon) | `assets/lessons/l1-01/l1-01-v05-af-before-canon.png`, `l1-01-v05-af-confirmed-canon.png` (lokalnie) |
| L1-01-V06 | S08 pomoc „Jeśli aparat nie chce ustawić ostrości” | „Cztery przykłady: wyraźny napis/krawędź; jednolita powierzchnia; za ciemno; zbyt blisko.” (karta) | A | nie | `assets/lessons/l1-01/l1-01-v06-af-easy-hard-1-napis.jpg`, `-2-gladka-sciana.jpg`, `-3-ciemno.jpg`, `-4-za-blisko.jpg` |

### L1-02 — Sprawdzam, czy zdjęcie jest ostre

| ID | Miejsce | Opis (słowo w słowo) | Grupa | Osoba | Plik |
|---|---|---|---|---|---|
| L1-02-V01 | S01 „Najpierw zobacz, co znaczy »ostre«” | „Cel: nauczyć, że ważny jest konkretny element, a nie samo występowanie ostrości gdziekolwiek w kadrze.” (karta) | A | nie | `assets/lessons/l1-02/l1-02-v01-focus-reference-dobra.jpg`, `-przesunieta.jpg` |
| L1-02-V02 | S02 „Mały podgląd może oszukiwać” | „Cel: pokazać, dlaczego mały podgląd całego zdjęcia nie wystarcza do kontroli ostrości.” (karta) | A | nie | `assets/lessons/l1-02/l1-02-v02-full-vs-detail-cale.jpg`, `-szczegol.jpg` |
| L1-02-V03 | S03 „Otwórz zdjęcie na Canon EOS RP” | „Cel: najpierw wskazać przycisk odtwarzania, a następnie pokazać okrągły tylny wybierak z kierunkami po prawej stronie ekranu.” (karta) | B | nie | `assets/lessons/l1-02/l1-02-v03-playback-button.jpg`, `l1-02-selector.jpg` |
| L1-02-V04 | S04 „Powiększ ważny szczegół” | „Cel: pokazać kolejno gdzie uruchomić powiększenie, czym zmienić jego skalę i czym przesunąć powiększony fragment.” (karta) | B | nie | `assets/lessons/l1-02/l1-02-magnify-button.jpg`, `l1-02-main-dial.jpg`, `l1-02-selector.jpg` |
| L1-02-V05 | S05 „Sprawdź swoje pierwsze zdjęcie” | „Cel: podczas pracy z własnym zdjęciem Ania może zerknąć na wzorzec `ostry szczegół / nieostry szczegół` bez opuszczania kroku.” (karta) | A | nie | `assets/lessons/l1-02/l1-02-v05-sharpness-reference-card-wyrazny.jpg`, `-mniej-wyrazny.jpg` |

### L1-03 — Układam zdjęcie bez zmiany ustawień

| ID | Miejsce | Opis (słowo w słowo) | Grupa | Osoba | Plik |
|---|---|---|---|---|---|
| L1-03-V01 | S01 | „Gotowa para porównawcza L1-03-V01: ten sam przedmiot, podobna wielkość w kadrze, ale inne ustawienie aparatu względem tła.” (lekcja) | A | nie | `assets/lessons/l1-03/l1-03-v01-background-position-przed.jpg`, `-po.jpg` |
| L1-03-V02 | S02 | „L1-03-V02: jedno gotowe zdjęcie z kilkoma łatwymi do zauważenia rozpraszaczami przy brzegach oraz druga, uporządkowana wersja. Wskazania statyczne i wyraźne.” (lekcja) | A | nie | `assets/lessons/l1-03/l1-03-v02-frame-edges-a.jpg`, `-b.jpg` |
| L1-03-V03 | S03 | „L1-03-V03: ten sam przedmiot sfotografowany z tego samego miejsca — raz poziomo, raz pionowo.” (lekcja) | A | nie | `assets/lessons/l1-03/l1-03-v03-horizontal-vertical-poziomo.jpg`, `-pionowo.jpg` |
| L1-03-V04A | S04 | „L1-03-V04A: para „przed / po” pokazująca wyłącznie zmianę pozycji na boki.” (lekcja) | A | nie | `assets/lessons/l1-03/l1-03-v04a-step-sideways-1.jpg`, `-2.jpg` |
| L1-03-V04B | S05 | „L1-03-V04B: trzy gotowe kadry tego samego przedmiotu z trzech wysokości aparatu.” (lekcja) | A | nie | `assets/lessons/l1-03/l1-03-v04b-camera-height-1.jpg`, `-2.jpg`, `-3.jpg` |
| L1-03-V05 | S06 | „L1-03-V05: - rzeczywiste zdjęcie obiektywu Ani, - prosta informacja „50 mm — stała ogniskowa”, - prosty diagram: fotograf dalej → więcej otoczenia; fotograf bliżej → przedmiot większy w kadrze. Bez oznaczania pierścienia jako zoomu.” (lekcja) | B (część A: zdjęcie obiektywu; część B to własny diagram SVG) | nie | `assets/lessons/l1-03/l1-03-v05-fixed-50mm-a.jpg`, `-b.svg` |
| L1-03-V06 | S07, przed ćwiczeniem | „Karta „poziomo/pionowo → brzegi/tło → miejsce → zdjęcie”” (manifest) | C | nie | brak (komponent aplikacji) |

### L1-04 — Wybieram, co ma być ostre

| ID | Miejsce | Opis (słowo w słowo) | Grupa | Osoba | Plik |
|---|---|---|---|---|---|
| L1-04-V01 | S01 | „L1-04-V01: para „ostry bliższy / ostry dalszy” — ta sama scena, zmienia się tylko miejsce ostrości.” (lekcja) | A | nie | `assets/lessons/l1-04/l1-04-v01-blizej.jpg`, `l1-04-v01-dalej.jpg` |
| L1-04-V02 | S03 | „L1-04-V02: pokrętło trybów z wyraźnie zaznaczoną literą P.” (lekcja) | B | nie | `assets/lessons/l1-04/l1-04-v02-pokretlo-p.jpg` |
| L1-04-V03 | S04, podpunkt 1 | „przy podpunkcie 1: L1-04-V03 — przycisk Q/SET,” (lekcja) | B | nie | `assets/lessons/l1-04/l1-04-v03-przycisk-q.jpg` |
| L1-04-V04 | S04, podpunkt 2 | „przy podpunkcie 2: L1-04-V04 — ekran szybkich ustawień z zaznaczonym napisem Metoda AF,” (lekcja) | D | nie | `assets/lessons/l1-04/l1-04-v04-ekran-q-canon.png` (lokalnie) |
| L1-04-V05 | S04, podpunkt 3 (i odwołanie w podpunkcie 5) | „przy podpunkcie 3: L1-04-V05 — ikona z jednym małym kwadratem, podpis 1-punktowy AF i punkt ostrości na środku,” (lekcja) | D | nie (tramwaj na ulicy; daleko w tle mała postać przechodnia) | `assets/lessons/l1-04/l1-04-v05-1-punktowy-af-canon.png` (lokalnie) |
| L1-04-V06 | S05, przy akapicie „Wolisz przyciski?” | „L1-04-V06: przycisk lupy, Q/SET i przycisk kosza na tylnej ściance.” (lekcja) | B | nie | `assets/lessons/l1-04/l1-04-v06-przycisk-punktu-af.jpg` |
| L1-04-V07 | S05, przy akapicie „Wolisz przyciski?” | „L1-04-V07: ekran po naciśnięciu przycisku lupy — punkt ostrości jeszcze na środku.” (lekcja) | D | nie | `assets/lessons/l1-04/l1-04-v07-przesuwanie-punktu-canon.png` (lokalnie) |
| L1-04-V08 | S06 | „L1-04-V08: ekran z zielonym punktem ostrości na przedmiocie po ustawieniu ostrości.” (lekcja) | D | nie | `assets/lessons/l1-04/l1-04-v08-zielony-punkt-canon.png` (lokalnie) |
| L1-04-V09 | Pomoc, „Dotknęłam ekranu…” | „„Dotknęłam ekranu…”: L1-04-V09 — ikona w lewym dolnym rogu,” (lekcja) | D | tak (kobieta na ekranie i rysunek dłoni z palcem) | `assets/lessons/l1-04/l1-04-v09-migawka-dotykowa-canon.png` (lokalnie) |
| L1-04-V10 | S07, przed ćwiczeniem | „Karta przed ćwiczeniem: „P → jeden punkt → punkt na przedmiot → spust do połowy → zielony punkt → zdjęcie → powiększ”” (manifest) | C | nie | brak (komponent aplikacji) |
| L1-04-V11 | S04, podpunkt 4 | „przy podpunkcie 4: L1-04-V11 — napis ONE SHOT na ekranie szybkich ustawień,” (lekcja) | D | nie | `assets/lessons/l1-04/l1-04-v04-ekran-q-canon.png` (lokalnie; plik wspólny z V04) |
| L1-04-V12 | Pomoc, menu, podpunkt 1 i 6 | „menu, podpunkt 1 i 6: L1-04-V12 — przycisk MENU,” (lekcja) | B | nie | `assets/lessons/l1-04/l1-04-v12-przycisk-menu.jpg` |
| L1-04-V13 | Pomoc, menu, podpunkt 2 | „menu, podpunkt 2: L1-04-V13 — czerwona część menu z ikoną aparatu,” (lekcja) | B | nie | `assets/lessons/l1-04/l1-04-v13-menu-czerwona-czesc.jpg` |
| L1-04-V14 | Pomoc, menu, podpunkt 3 | „menu, podpunkt 3: L1-04-V14 — strona menu z napisem Metoda AF,” (lekcja) | B | nie | `assets/lessons/l1-04/l1-04-v14-menu-metoda-af.jpg` |
| L1-04-V15 | Pomoc, menu, podpunkt 4 | „menu, podpunkt 4: L1-04-V15 — wybór ikony z jednym małym kwadratem w menu,” (lekcja) | D | nie | `assets/lessons/l1-04/l1-04-v05-1-punktowy-af-canon.png` (lokalnie; plik wspólny z V05) |
| L1-04-V16 | Pomoc, menu, podpunkt 5 | „menu, podpunkt 5: L1-04-V16 — napis Działanie AF i wybór One-Shot AF,” (lekcja) | B | nie | `assets/lessons/l1-04/l1-04-v16-dzialanie-af-menu.jpg`, `l1-04-v16-one-shot-af.jpg` |
| L1-04-V17 | Pomoc, „Widzę dużą ramkę ostrości…” | „„Widzę dużą ramkę ostrości…”: L1-04-V17 — ekran z dużą ramką ostrości lub ramką ostrości na twarzy,” (lekcja) | D | tak (twarz na rysunku Canon) | `assets/lessons/l1-04/l1-04-v17-ramka-na-twarzy-canon.png` (lokalnie) |
| L1-04-V18 | Pomoc, „Punkt ostrości robi się czerwony” | „„Punkt ostrości robi się czerwony”: L1-04-V18 — ekran z czerwonym punktem ostrości.” (lekcja) | B | nie | brak — według manifestu „brak źródła — zdjęcia nie robimy (D-080); w aplikacji bez obrazu i bez zamiennika” |

### L1-05 — Robię zdjęcie jaśniejsze lub ciemniejsze

| ID | Miejsce | Opis (słowo w słowo) | Grupa | Osoba | Plik |
|---|---|---|---|---|---|
| L1-05-V01 | S01 | „L1-05-V01: trzy wersje tej samej sceny (ciemniej, tak jak aparat, jaśniej). Zmienia się tylko jasność.” (lekcja) | A | nie | `assets/lessons/l1-05/l1-05-v01-minus1.jpg`, `l1-05-v01-zero.jpg`, `l1-05-v01-plus1.jpg` |
| L1-05-V02 | S02 (i Pomoc „Obracam pokrętło…”) | „L1-05-V02: góra aparatu z oznaczonym pokrętłem przy LOCK i napisem LOCK.” (lekcja) | B | nie | `assets/lessons/l1-05/l1-05-v02-pokretlo-przy-lock.jpg` |
| L1-05-V03 | S03 (i Pomoc „Nagle wszystkie zdjęcia…”) | „L1-05-V03: ekran aparatu w trybie P ze skalą jasności i znacznikiem przy 0.” (lekcja) | B | nie | brak — według manifestu w aplikacji jawne miejsce na brakujący materiał, bez zamiennika |
| L1-05-V04 | S04 | „L1-05-V04: dwie skale jasności, znacznik przesunięty w stronę plusa (jaśniej) i w stronę minusa (ciemniej).” (lekcja) | D | nie | `assets/lessons/l1-05/l1-05-v04-skala-jasnosci-canon.png` (lokalnie) |
| L1-05-V05 | S06, przed ćwiczeniem | „Karta przed ćwiczeniem: „0 → minus 1 → plus 1 → porównaj → wróć do 0”” (manifest) | C | nie | brak (komponent aplikacji) |

### L1-06 — Szukam lepszego światła

| ID | Miejsce | Opis (słowo w słowo) | Grupa | Osoba | Plik |
|---|---|---|---|---|---|
| L1-06-V01 | S01 (zdjęcia także w S02 i S03) | „L1-06-V01: trzy wersje tej samej sceny — światło z przodu, z boku i od tyłu.” (lekcja) | A | nie | `assets/lessons/l1-06/l1-06-v01-przod.jpg`, `l1-06-v01-bok.jpg`, `l1-06-v01-tyl.jpg` |
| L1-06-V02 | S02, S03, S04 | „L1-06-V02 (pozycja 1 zaznaczona) i zdjęcie „z przodu” z L1-06-V01.” / „L1-06-V02 (pozycja 2 zaznaczona) i zdjęcie „z boku” z L1-06-V01.” / „L1-06-V02 (pozycja 3 zaznaczona)” (lekcja) | C | nie | `assets/lessons/l1-06/l1-06-v02-schemat-1.svg`, `-2.svg`, `-3.svg` |
| L1-06-V03 | S04 | „para L1-06-V03: światło od tyłu przy 0 i przy plus 1.” (lekcja) | A | nie | `assets/lessons/l1-06/l1-06-v03-tyl-zero.jpg`, `l1-06-v03-tyl-plus1.jpg` |
| L1-06-V04 | Na koniec, przed ćwiczeniem | „Przed ćwiczeniem: karta L1-06-V04.” (lekcja) | C | nie | brak (komponent aplikacji) |

### L1-07 — Rozmywam tło

| ID | Miejsce | Opis (słowo w słowo) | Grupa | Osoba | Plik |
|---|---|---|---|---|---|
| L1-07-V01 | S01 | „L1-07-V01: para tej samej sceny — F1.8 (tło rozmyte) i F5.6 (tło wyraźniejsze). Zmienia się tylko przysłona.” (lekcja) | A | nie | `assets/lessons/l1-07/l1-07-v01-f18.jpg`, `l1-07-v01-f56.jpg` |
| L1-07-V02 | S02 (i Pomoc „Liczba przy F nie chce się zmienić”) | „L1-07-V02: pokrętło trybów z wyraźnie zaznaczonym napisem Av.” (lekcja) | B | nie | `assets/lessons/l1-07/l1-07-v02-pokretlo-av.jpg` |
| L1-07-V03 | S04 | „L1-07-V03: dolny pasek ekranu z zaznaczoną liczbą F5.6 i skalą jasności.” (lekcja) | D | nie | `assets/lessons/l1-07/l1-07-v03-liczba-f-canon.png` (lokalnie) |
| L1-07-V04 | Porównaj, przed ćwiczeniem | „Przed ćwiczeniem: karta L1-07-V04.” (lekcja) | C | nie | brak (komponent aplikacji) |

### L1-08 — Chcę mieć więcej rzeczy ostrych

| ID | Miejsce | Opis (słowo w słowo) | Grupa | Osoba | Plik |
|---|---|---|---|---|---|
| L1-08-V01 | S01 | „L1-08-V01: trzy zdjęcia tej samej sceny — F1.8, F4.0 i F8. Zmienia się tylko przysłona.” (lekcja) | A | nie | `assets/lessons/l1-08/l1-08-v01-f18.jpg`, `l1-08-v01-f40.jpg`, `l1-08-v01-f80.jpg` |
| L1-08-V02 | S05, po akapicie o głębi ostrości | „Bezpośrednio po akapicie o głębi ostrości: L1-08-V02 (schemat z góry: zasięg ostrości przy F1.8 i F8).” (lekcja) | C | nie | `assets/lessons/l1-08/l1-08-v02-pas-ostrosci.svg` |
| L1-08-V03 | Porównaj, przed ćwiczeniem | „Przed ćwiczeniem: karta L1-08-V03.” (lekcja) | C | nie | brak (komponent aplikacji) |

### L1-09 — Robię prosty portret

| ID | Miejsce | Opis (słowo w słowo) | Grupa | Osoba | Plik |
|---|---|---|---|---|---|
| L1-09-V01 | S01 | „L1-09-V01: portret przy oknie; pod nim powiększenie bliższego oka (wycinek tego samego zdjęcia).” (lekcja) | A | tak (twarz Ani — D-094) | `assets/lessons/l1-09/l1-09-v01-portret.jpg`, `l1-09-v01-oko.jpg` |
| L1-09-V02 | S04, po akapicie „Dlaczego bliższe?” | „Bezpośrednio po akapicie „Dlaczego bliższe?”: L1-09-V02 (schemat z góry: bliższe i dalsze oko, zasięg ostrości przy F2.8).” (lekcja) | C | nie (schemat głowy z góry, bez twarzy) | `assets/lessons/l1-09/l1-09-v02-blizsze-oko.svg` |
| L1-09-V03 | Porównaj, przed ćwiczeniem | „Przed ćwiczeniem: karta L1-09-V03.” (lekcja) | C | nie | brak (komponent aplikacji) |

### Ponowne użycia (nie liczone drugi raz)

| ID | Gdzie jeszcze użyty (według tekstu lekcji i `lessons.js`) |
|---|---|
| L1-02-V03 (przycisk odtwarzania) | L1-05 S05; L1-06, L1-07, L1-08, L1-09 — „Porównaj”; L1-09 S06 |
| L1-02-V04 (główne pokrętło) | L1-07 S05; L1-08 S04; L1-09 S03 |
| L1-04-V02 (pokrętło z P) | L1-05 Pomoc |
| L1-04-V08 (zielony punkt, Canon) | L1-09 S05 |
| L1-04-V17 (ramka na twarzy, Canon) | L1-09 Pomoc |
| L1-05-V02 (pokrętło przy LOCK) | L1-06 S04 i Pomoc; L1-07 Pomoc; L1-08 Pomoc |
| L1-05-V04 (skala jasności, Canon) | L1-06 S04 |
| L1-06-V02 (schemat, pozycja z boku) | L1-09 S02 |
| L1-07-V03 (liczba przy F, Canon) | L1-08 S04; L1-09 S03 |

### Grupa D — co pokazuje i skąd

Wszystkie poniższe mają w manifeście pochodzenie „CANON — DO PODMIANY” (D-057), czyli do wymiany, gdyby kurs był kiedyś komercyjny. Strony według manifestu (instrukcja PL).

| ID | Co dokładnie pokazuje (manifest) | Strona instrukcji PL |
|---|---|---|
| L1-01-V04 | „góra aparatu ze strzałką na spust” | s. 54 |
| L1-01-V05 | „sam obszar z ramką ostrości na twarzy, biała przed i zielona po” | s. 191 |
| L1-04-V04 | „Ekran szybkich ustawień z zaznaczonym napisem Metoda AF i rzędem ikon u dołu” | s. 65 |
| L1-04-V05 | „Ekran z podpisem „1-punktowy AF”, punktem ostrości na środku i zaznaczoną ikoną z jednym małym kwadratem” | s. 188 |
| L1-04-V07 | „Ekran po naciśnięciu przycisku lupy: punkt ostrości na środku ekranu, u dołu ikony kosza i SET” | s. 193 |
| L1-04-V08 | „Ekran w trybie P z zielonym punktem ostrości na przedmiocie po ustawieniu ostrości” | s. 194 |
| L1-04-V09 | „Ekran z palcem na ikonie migawki dotykowej w lewym dolnym rogu” | s. 163 |
| L1-04-V11 | „Napis ONE SHOT na ekranie szybkich ustawień, ze statycznym oznaczeniem (lewa kolumna, druga ikona od góry)” | s. 65 (ten sam rysunek co V04) |
| L1-04-V15 | „Ekran wyboru metody: podpis „1-punktowy AF”, rząd ikon u dołu, statyczne oznaczenie ikony z jednym małym kwadratem” | s. 188 (ten sam rysunek co V05); w manifeście dodatkowo `TO_VERIFY` (czy menu otwiera ten ekran) |
| L1-04-V17 | „Ekran fotografowania w trybie P z ramką ostrości na twarzy, statyczne oznaczenie ramki ostrości” | s. 191 (krok 1) |
| L1-05-V04 | „Dwa paski skali, znacznik w stronę plusa i minusa” | s. 128 |
| L1-07-V03 | „Dolny pasek ekranu z F5.6 i skalą jasności” | s. 100 (krok 2) |

Do wymiany przy komercjalizacji wszystkie są ekranami lub rysunkiem aparatu, czyli zamiennik musi być prawdziwy (jak grupa B), a nie z AI. Wyjątek do decyzji: tło sceny na ekranach (np. krajobraz, tramwaj, twarz) — w repo nie ma ustalenia, czy taką scenę na zdjęciu ekranu wolno zastąpić obrazem z AI.

### Grupa C — dlaczego

| ID | Powód |
|---|---|
| L1-01-V03 | Pokazuje ułożenie dłoni i ciała (cecha A), ale w kadrze jest aparat (cecha B). W praktyce obraz już powstał w Higgsfield i jest odebrany (D-071); dłoń kobieca (D-079). |
| L1-06-V02, L1-08-V02, L1-09-V02 | Własne schematy SVG z góry. Nie są sceną ani zdjęciem, nie pokazują aparatu i nie pochodzą z instrukcji Canon — nie pasują do A, B ani D. Nie wymagają AI. |
| L1-03-V06, L1-04-V10, L1-05-V05, L1-06-V04, L1-07-V04, L1-08-V03, L1-09-V03 | Karty przed ćwiczeniem: komponent aplikacji bez pliku obrazu. Mają identyfikator materiału, ale nie są obrazkiem. |

### Uwagi do części 1

- L1-03-V05 ma jeden identyfikator i dwie części: zdjęcie obiektywu Ani (B) i własny diagram SVG. Liczone raz, jako B.
- L1-01-V04: karta planowała krótką animację spustu; w lekcji jest rysunek Canon. Animacja wstrzymana decyzją właściciela (STATUS, 10.10.2026).
- Na Macu są dwa pliki Canon, których lekcje nie używają: `assets/lessons/l1-01/l1-01-v03-camera-hold-canon.png` oraz `assets/lessons/l1-04/l1-04-v16-dzialanie-af-menu-canon.png` i `l1-04-v16-one-shot-af-canon.png` (manifest: „zostają lokalnie, nieużywane”). Nie liczone.
- Na liście nie ma `app/dist/camera-top.jpeg` — nie ma identyfikatora materiału i nie jest przypisany do lekcji.

## CZĘŚĆ 2 — lekcje zaplanowane

### Gdzie jest plan

- Plan lekcji jest tylko dla Poziomu 1: `docs/12_PROGRAM_POZIOMU_1.md` (14 lekcji, L1-01–L1-14). Napisane są L1-01–L1-09; zaplanowane, nienapisane: **L1-10–L1-14**.
- Plan jest roboczy. Cytat z `docs/12_PROGRAM_POZIOMU_1.md`: „liczba 14 jest propozycją, nie przyjętą decyzją”.
- Poziomy 2 i 3: `docs/02_MAPA_KURSU.md` opisuje tylko obszary. Cytat: „To mapa obszarów, nie gotowy spis lekcji.” Identyfikatorów, tytułów ani celów lekcji tych poziomów w repo nie ma — **nie wiem**, jakie lekcje będą.
- Program nie ma osobnego pola „czego nie uczyć”. Poniżej cytuję zdania programu, które mówią, czego lekcja nie obejmuje; gdzie takiego zdania nie ma, piszę to wprost.
- Dla całego Poziomu 1 obowiązuje sekcja „Co zostaje poza tym poziomem” (`docs/12_PROGRAM_POZIOMU_1.md`): „Pełna mapa menu, ręczny tryb M jako osobny temat, RAW i obróbka, lampy błyskowe, fotografia nocna, filmowanie, zaawansowana konfiguracja AF i łączenie zdjęć.”

### L1-10 — Zatrzymuję ruch na zdjęciu

Stan: zakres zatwierdzony (D-099, brama 1); tekst lekcji jeszcze nie istnieje. Gotowe źródła: `docs/L1-10_ZRODLA_INSTRUKCJA.md`.

Aktualizacja 17.12.2026: tekst lekcji istnieje (`docs/L1-10_ZATRZYMUJE_RUCH_NA_ZDJECIU.md`, D-102). Od 17.12.2026 V01 to para obrazów z Higgsfield (Nano Banana 3), nie zdjęcie z aparatu Ani (D-102). Materiały: `docs/L1-10_KARTA_WIZUALNO_PRODUKCYJNA.md` i `docs/16_ASSET_MANIFEST.md`. Lekcja odebrana i opublikowana 17.12.2026 (D-104); zapisy niżej są historyczne.

- **Cel** (`docs/12_PROGRAM_POZIOMU_1.md`): „zobaczyć wpływ czasu naświetlania na poruszający się obiekt.”
- **Cel** (`docs/09_DECISIONS.md`, D-099): „Ania widzi, że krótki czas zatrzymuje ruch, a dłuższy zostawia smugę.”
- **Temat** (`docs/12_PROGRAM_POZIOMU_1.md`): „Zakres: Tv, krótszy i dłuższy czas, ruch obiektu a poruszenie aparatu. To lekcja czasu; nie dokładamy jeszcze śledzenia osoby zbliżającej się do aparatu.”
- **Ćwiczenie** (D-099, zmienia program): „cienki strumień wody z kranu zamiast łyżeczki z programu — płynie zawsze tak samo, Ania ma obie ręce na aparacie; ostrość na wylewce kranu (nieruchoma, w tej samej odległości co woda); dwa zdjęcia z tego samego miejsca: 1/60 i 1/500.”
- **Czego NIE uczyć** (D-099): „Pomijamy: śledzenie ostrości (L1-11), ISO jako temat (L1-12), tryb M, zdjęcia seryjne, celowe smugi jako efekt artystyczny, statyw, tryb Sport.”
- **Materiały zapisane w repo** (D-099): „Materiały kierunkowo: V01 — para 1/60 i 1/500 tego samego strumienia (forma do decyzji przy bramie 2); V02 — pokrętło trybów z Tv; V03 — dolny pasek ekranu z czasem; V04 — karta przed ćwiczeniem.”
  - Handoff 14.11.2026 (`docs/14_PRZEKAZANIE_SESJI.md`): „dalsza praca czeka na zdjęcia V01 właściciela przy kranie (wariant A, prawdziwe zdjęcia aparatem Ani)”. Według tego zapisu V01 ma być prawdziwym zdjęciem, nie obrazem z Higgsfield.
  - V02 (pokrętło) i V03 (ekran) — z natury grupa B. V04 — karta UI. Grup dla L1-10 nie przypisuję w części 1, bo lekcja nie jest napisana.

### L1-11 — Fotografuję idącą osobę

Źródło: `docs/12_PROGRAM_POZIOMU_1.md`. Plan obrazków w repo: brak.

- **Cel:** „połączyć krótki czas ze śledzeniem ostrości.”
- **Temat:** „Zakres: Servo AF, podążanie za osobą, ponowne sprawdzenie twarzy w powiększeniu. Krótki czas i śledzenie ostrości rozwiązują różne problemy; żadne z nich osobno nie gwarantuje wyniku.”
- **Ćwiczenie:** „w świetle dziennym sfotografuj osobę idącą spokojnie w Twoim kierunku. Zacznij od Tv i 1/500 s z Auto ISO. Porównaj kilka osobnych zdjęć; obsługa serii może być dodatkiem później.”
- **Czego NIE uczyć:** osobnego zapisu brak. Jedyne zdanie ograniczające: „obsługa serii może być dodatkiem później.”
- **Materiały (stan 26.12.2026):** para z idącą Anią zatwierdzona (D-106); pliki w review/l1-11/.

### L1-12 — Fotografuję w domu, gdy jest ciemniej

Źródło: `docs/12_PROGRAM_POZIOMU_1.md`. Plan obrazków w repo: brak.

- **Cel:** „zauważyć kompromis między czasem, przysłoną i ISO.”
- **Temat:** „Zakres: Auto ISO, możliwa ziarnistość, poruszenie i szukanie światła. Wyższe ISO nie dodaje światła do sceny. Nie tworzymy sztywnej reguły „zawsze najniższe ISO”.”
- **Ćwiczenie:** „sfotografuj nieruchomy przedmiot głębiej w pokoju i bliżej okna. Zapisz lub odczytaj czas oraz ISO dobrane przez aparat, a następnie porównaj czytelność szczegółów. Nie wymagamy, aby każda para pokazała wyraźne ziarno.”
- **Czego NIE uczyć:** „Nie tworzymy sztywnej reguły „zawsze najniższe ISO”.” Innego zapisu brak.
- **Materiały (stan 26.12.2026):** para z kubkiem zatwierdzona przez właściciela 22.11.2026; kopie w review/l1-12/ (generacje 6bb5c15d-c2e1-442e-9244-28a9024561bf i 71318fa0-2b69-46f1-9ec0-e3cc78cc2f59). Do ponownej oceny: drugie zdjęcie pokazuje to samo miejsce przy oknie, tylko ciemniejsze, a nie kubek głęboko w pokoju.

### L1-13 — Rozpoznaję problem i poprawiam jedną rzecz

Źródło: `docs/12_PROGRAM_POZIOMU_1.md`. Plan obrazków w repo: brak.

- **Cel:** „wybrać następny krok na podstawie własnego zdjęcia.”
- **Temat:** „Zakres: za ciemno/za jasno; ostre tło zamiast obiektu; możliwe poruszenie aparatu lub ruch obiektu; tło mniej rozmyte, niż planowano. Oddzielamy obserwację od przypuszczalnej przyczyny.”
- **Ćwiczenie:** „wybierz wcześniejsze zdjęcie, nazwij jeden problem i powtórz ujęcie po jednej celowej zmianie. Korzystaj z odpowiedniej wcześniejszej lekcji.”
- **Czego NIE uczyć:** „Bez automatycznego resetowania aparatu.” (z wiersza „Źródła”). Innego zapisu brak.

Aktualizacja 26.12.2026: wszystkie sześć par gotowych i zatwierdzonych (D-105); pliki w review/l1-13/. Propozycja niżej jest historyczna.

Materiały — PROPOZYCJA z 17.12.2026, czeka na zgodę właściciela. Same przedmioty, bez ludzi. Najpierw dobre zdjęcie, potem z niego wersja z jednym błędem. Model Nano Banana 3, 4K, 2 kredyty za obraz; razem z próbą do L1-11 około 26 kredytów, limit 50.

| Problem | Scena | Wersja z błędem |
|---|---|---|
| za ciemno | filiżanka na stole przy oknie | całe zdjęcie ciemne |
| za jasno | biały talerz z ciastem | biel bez szczegółów |
| ostre nie to, co trzeba | kwiat w wazonie, z tyłu regał | regał ostry, kwiat nieostry |
| drgnął aparat | książka i okulary na stole | rozmazane wszystko |
| poruszył się przedmiot | piłka tocząca się po stole | rozmazana tylko piłka |
| tło za mało rozmyte | świeca, za nią kuchnia | kuchnia prawie ostra |

Zakres L1-11 zatwierdzony 26.12.2026 (D-107). Zakres L1-13 nie jest jeszcze zatwierdzony (brama 1); zdjęcia są zapasem.

### L1-14 — Moja pierwsza mała sesja

Źródło: `docs/12_PROGRAM_POZIOMU_1.md`. Plan obrazków w repo: brak.

- **Cel:** „samodzielnie połączyć poznane umiejętności.”
- **Temat:** osobnego wiersza „Zakres” brak. Ćwiczenie: „przygotuj trzy wybrane zdjęcia: portret spokojnej osoby, przedmiot z rozmytym tłem i osobę w ruchu. Do każdego dopisz jedno zdanie o zamierzonym efekcie i jedną rzecz, którą zrobiłaś świadomie. Możesz wykorzystać zdjęcia z poprzednich ćwiczeń, jeśli nie masz teraz osoby do fotografowania.”
- **Czego NIE uczyć:** osobnego zapisu brak. Zdanie ograniczające (ze „Sprawdzenia”): „Bez ocen liczbowych i obowiązku uzyskania idealnych zdjęć.”

### Czego nie wiem

- Jakie obrazki będą w L1-11–L1-14 — w repo nie ma żadnego planu materiałów dla tych lekcji; powstaje przy zakresie każdej lekcji (brama 1).
- Czy program L1-11–L1-14 zostanie zmieniony — jest roboczy, liczba lekcji nie jest przyjętą decyzją.
- Jakie lekcje będą na Poziomach 2 i 3 — w repo jest tylko mapa obszarów.
