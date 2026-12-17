# Canon RP kurs — ASSET MANIFEST

Stan na: 2026-10-17

Ten plik jest rejestrem materiałów wizualnych przypisanych do konkretnych lekcji. Nie jest magazynem wszystkich zdjęć projektu. Do manifestu trafiają materiały dopiero wtedy, gdy mają określone zastosowanie dydaktyczne.

## Zasady
- Każdy asset ma identyfikator lekcji i materiału, np. `L1-01-V02`.
- Każdy asset jest przypisany do konkretnego kroku lekcji.
- Źródło z Library jest etapem roboczym; przed implementacją finalny plik trafia do repozytorium pod czytelną nazwą.
- Codex używa docelowego pliku zgodnie z przypisaniem; nie wybiera samodzielnie zamienników.
- Statusy: `SOURCE_SELECTED`, `TO_CAPTURE`, `TO_DESIGN`, `TO_ANIMATE`, `TO_PREPARE`, `APPROVAL_PENDING`, `APPROVED`.
- Każdy asset ma pochodzenie: WŁASNE, RENDER, WOLNA LICENCJA, GENEROWANE (narzędzie, data) (D-071) albo CANON — DO PODMIANY (D-057). Pliki z instrukcji Canon mają w nazwie końcówkę `-canon`.

## L1-01 — Robię swoje pierwsze zdjęcie

| ID | Zastosowanie | Typ | Źródło / brak | Pochodzenie | Docelowa ścieżka | Status |
|---|---|---|---|---|---|---|
| L1-01-V01 | Włącz aparat | zdjęcie/crop | wyłącznie `fbe2fd62-e8ab-465b-b340-b6d0b4458622.jpg` / `libfile_167abe23e1488191ba89b2d851b2155c` | WŁASNE | `assets/lessons/l1-01/l1-01-v01-power-switch.jpg` | `APPROVED (D-070)` |
| L1-01-V02 | Ustaw A+ | zdjęcie/crop | wyłącznie `fbe2fd62-e8ab-465b-b340-b6d0b4458622.jpg` / `libfile_167abe23e1488191ba89b2d851b2155c` | WŁASNE | `assets/lessons/l1-01/l1-01-v02-mode-a-plus.jpg` | `APPROVED (D-070)` |
| L1-01-V03 | Prawidłowe trzymanie | zdjęcie instruktażowe | `Ułożenie_dłoni.jpg` (Higgsfield) | GENEROWANE (Higgsfield, 03.10.2026); licencja do potwierdzenia przed komercjalizacją (D-071) | `assets/lessons/l1-01/l1-01-v03-camera-hold.jpg` | `APPROVED (D-071)` |
| L1-01-V04 | Pół / pełne naciśnięcie spustu | rysunek z instrukcji, animacja później (D-058) | brak finalnego źródła ruchu | CANON — DO PODMIANY (instrukcja PL, s. 54: góra aparatu ze strzałką na spust; plik `l1-01-v04-shutter-canon.png`) | `assets/lessons/l1-01/l1-01-v04-shutter-canon.png` (tylko lokalnie) | `APPROVED (D-070)` |
| L1-01-V05 | Potwierdzenie AF | 2 ekrany / sekwencja | brak ekranu fotografowania z AF | CANON — DO PODMIANY (instrukcja PL, s. 191: sam obszar z ramką ostrości na twarzy, biała przed i zielona po; pliki `l1-01-v05-af-before-canon.png`, `l1-01-v05-af-confirmed-canon.png`) | `assets/lessons/l1-01/l1-01-v05-af-before-canon.png`, `l1-01-v05-af-confirmed-canon.png` (tylko lokalnie) | `APPROVED (D-070)` |
| L1-01-V06 | Łatwy/trudny przedmiot dla AF | plansza | brak scen referencyjnych | RENDER (cztery ujęcia sceny 3D: `l1-01-v06-1-napis`, `-2-gladka-sciana`, `-3-ciemno`, `-4-za-blisko`) | `assets/lessons/l1-01/l1-01-v06-af-easy-hard-1-napis.jpg`, `-2-gladka-sciana.jpg`, `-3-ciemno.jpg`, `-4-za-blisko.jpg` | `APPROVED (D-070)` |

## L1-02 — Sprawdzam, czy zdjęcie jest ostre

| ID | Zastosowanie | Typ | Źródło / brak | Pochodzenie | Docelowa ścieżka | Status |
|---|---|---|---|---|---|---|
| L1-02-V01 | Wzorzec: ważny szczegół ostry / ostrość przesunięta | zestaw dydaktyczny | render: ujęcia `l1-02-v01-ostrosc-dobra`, `l1-02-v01-ostrosc-przesunieta` (kadr V04A pozycja 1, f/2.8, zmienia się tylko odległość ostrości); zastąpiono rysunki/zdjęcie z Wikimedia po przeglądzie 01.10.2026 | RENDER | `assets/lessons/l1-02/l1-02-v01-focus-reference-dobra.jpg`, `-przesunieta.jpg` | `APPROVED (D-070)` |
| L1-02-V02 | Całe zdjęcie → powiększony szczegół | para edukacyjna | `l1-02-v02-cale-zdjecie.jpg` (render V04A pozycja 1 v3 zmniejszony do 1200×800) i `l1-02-v02-szczegol.jpg` (wycinek napisu z pełnej rozdzielczości); zastąpiono rysunki/zdjęcie z Wikimedia po przeglądzie 01.10.2026 | RENDER | `assets/lessons/l1-02/l1-02-v02-full-vs-detail-cale.jpg`, `-szczegol.jpg` | `APPROVED (D-070)` |
| L1-02-V03 | Przycisk odtwarzania + tylny wybierak | zdjęcie/crop EOS RP Ani z 2 oznaczeniami | `57652b89-ae48-4cd1-b998-e883aee8aa1f.jpg` / `libfile_eb4721328c288191bb5aa19d2aa13f7e` | WŁASNE | `assets/lessons/l1-02/l1-02-v03-playback-button.jpg`, `l1-02-selector.jpg` | `APPROVED (D-070)` |
| L1-02-V04 | Przycisk lupy + główne pokrętło + tylny wybierak | grafika 3-etapowa | tył: `57652b89-ae48-4cd1-b998-e883aee8aa1f.jpg`; góra: `fbe2fd62-e8ab-465b-b340-b6d0b4458622.jpg` | WŁASNE | `assets/lessons/l1-02/l1-02-magnify-button.jpg`, `l1-02-main-dial.jpg`, `l1-02-selector.jpg` | `APPROVED (D-070)` |
| L1-02-V05 | Karta przypominająca wzorzec przy ćwiczeniu | karta UI | wycinki z V01/V02 | do ustalenia | `assets/lessons/l1-02/l1-02-v05-sharpness-reference-card-wyrazny.jpg`, `-mniej-wyrazny.jpg` | `APPROVED (D-070)` |

## L1-03 — Układam zdjęcie bez zmiany ustawień

| ID | Zastosowanie | Typ | Źródło / brak | Pochodzenie | Docelowa ścieżka | Status |
|---|---|---|---|---|---|---|
| L1-03-V01 | Ten sam przedmiot: rozpraszające vs prostsze tło po zmianie pozycji | para zdjęć | render 3D sceny w Blenderze 4.5 LTS (D-051) | RENDER | `assets/lessons/l1-03/l1-03-v01-background-position-przed.jpg`, `-po.jpg` | `APPROVED (D-070)` |
| L1-03-V02 | Kontrola czterech brzegów kadru | para edukacyjna + statyczne markery | render 3D sceny w Blenderze 4.5 LTS (D-051) | RENDER | `assets/lessons/l1-03/l1-03-v02-frame-edges-a.jpg`, `-b.jpg` | `APPROVED (D-070)` |
| L1-03-V03 | Poziomo / pionowo z tego samego miejsca | para zdjęć | render 3D sceny w Blenderze 4.5 LTS (D-051) | RENDER | `assets/lessons/l1-03/l1-03-v03-horizontal-vertical-poziomo.jpg`, `-pionowo.jpg` | `APPROVED (D-070)` |
| L1-03-V04A | Jeden krok w bok zmienia tło | para zdjęć | render 3D sceny w Blenderze 4.5 LTS (D-051) | RENDER | `assets/lessons/l1-03/l1-03-v04a-step-sideways-1.jpg`, `-2.jpg` | `APPROVED (D-070)` |
| L1-03-V04B | Zmiana wysokości aparatu | 3 zdjęcia | render 3D sceny w Blenderze 4.5 LTS (D-051) | RENDER | `assets/lessons/l1-03/l1-03-v04b-camera-height-1.jpg`, `-2.jpg`, `-3.jpg` | `APPROVED (D-070)` |
| L1-03-V05 | RF 50 mm — stała ogniskowa, brak zoomu | zdjęcie obiektywu Ani + diagram | rzeczywiste zdjęcie RF 50 mm Ani + oficjalne dane Canon | WŁASNE (część A: wycinek zdjęcia `40b8cbb9…`; część B: własny schemat SVG) | `assets/lessons/l1-03/l1-03-v05-fixed-50mm-a.jpg`, `-b.svg` | `APPROVED (D-070)` |
| L1-03-V06 | Karta „poziomo/pionowo → brzegi/tło → miejsce → zdjęcie” | komponent UI | bez osobnego assetu | do ustalenia | komponent aplikacji | `APPROVED (D-070)` |

## L1-04 — Wybieram, co ma być ostre

| ID | Zastosowanie | Typ | Źródło / brak | Pochodzenie | Docelowa ścieżka | Status |
|---|---|---|---|---|---|---|
| L1-04-V01 | Para „ostry bliższy / ostry dalszy”: kubek ok. 0,5 m i książka z napisem „Notatki” ok. 1,0 m; zmienia się tylko odległość ostrości (S01) | para renderów | render: ujęcia `l1-04-blizej`, `l1-04-dalej` | RENDER | `assets/lessons/l1-04/l1-04-v01-blizej.jpg`, `l1-04-v01-dalej.jpg` | `APPROVED (D-070)` |
| L1-04-V02 | Pokrętło trybów ze statycznym oznaczeniem litery P (S03) | zdjęcie/crop | `fbe2fd62-e8ab-465b-b340-b6d0b4458622.jpg` | WŁASNE | `assets/lessons/l1-04/l1-04-v02-pokretlo-p.jpg` | `APPROVED (D-070)` |
| L1-04-V03 | Tylny wybierak ze statycznym oznaczeniem przycisku Q/SET (S04) | zdjęcie/crop | `57652b89-ae48-4cd1-b998-e883aee8aa1f.jpg` | WŁASNE | `assets/lessons/l1-04/l1-04-v03-przycisk-q.jpg` | `APPROVED (D-070)` |
| L1-04-V04 | Ekran szybkich ustawień z zaznaczonym napisem Metoda AF i rzędem ikon u dołu (S04) | rysunek ekranu | instrukcja PL, s. 65 | CANON — DO PODMIANY | `assets/lessons/l1-04/l1-04-v04-ekran-q-canon.png` (tylko lokalnie) | `APPROVED (D-070)` |
| L1-04-V05 | Ekran z podpisem „1-punktowy AF”, punktem ostrości na środku i zaznaczoną ikoną z jednym małym kwadratem (S04) | rysunek ekranu | instrukcja PL, s. 188 | CANON — DO PODMIANY | `assets/lessons/l1-04/l1-04-v05-1-punktowy-af-canon.png` (tylko lokalnie) | `APPROVED (D-070)` |
| L1-04-V06 | Tył aparatu: statyczne oznaczenie przycisku lupy, Q/SET i przycisku kosza (S05) | zdjęcie/crop albo rysunek | `57652b89…` albo instrukcja PL, s. 33 | WŁASNE (oba przyciski są w kadrze zdjęcia `57652b89…`) | `assets/lessons/l1-04/l1-04-v06-przycisk-punktu-af.jpg` | `APPROVED (D-070)` |
| L1-04-V07 | Ekran po naciśnięciu przycisku lupy: punkt ostrości na środku ekranu, u dołu ikony kosza i SET (S05) | rysunek ekranu | instrukcja PL, s. 193 | CANON — DO PODMIANY | `assets/lessons/l1-04/l1-04-v07-przesuwanie-punktu-canon.png` (tylko lokalnie) | `APPROVED (D-070)` |
| L1-04-V08 | Ekran w trybie P z zielonym punktem ostrości na przedmiocie po ustawieniu ostrości (S06) | rysunek ekranu | instrukcja PL, s. 194 | CANON — DO PODMIANY | `assets/lessons/l1-04/l1-04-v08-zielony-punkt-canon.png` (tylko lokalnie) | `APPROVED (D-070)` |
| L1-04-V09 | Ekran z palcem na ikonie migawki dotykowej w lewym dolnym rogu (Pomoc) | rysunek ekranu | instrukcja PL, s. 163 | CANON — DO PODMIANY | `assets/lessons/l1-04/l1-04-v09-migawka-dotykowa-canon.png` (tylko lokalnie) | `APPROVED (D-070)` |
| L1-04-V10 | Karta przed ćwiczeniem: „P → jeden punkt → punkt na przedmiot → spust do połowy → zielony punkt → zdjęcie → powiększ” | komponent UI | bez osobnego pliku | — | komponent aplikacji | `APPROVED (D-070)` |
| L1-04-V11 | Napis ONE SHOT na ekranie szybkich ustawień, ze statycznym oznaczeniem (lewa kolumna, druga ikona od góry) (S04, podpunkt 4) | rysunek ekranu | instrukcja PL, s. 65 — ten sam rysunek co V04 | CANON — DO PODMIANY | `assets/lessons/l1-04/l1-04-v04-ekran-q-canon.png` (plik wspólny z V04, tylko lokalnie) | `APPROVED (D-070)` |
| L1-04-V12 | Wycinek tyłu aparatu Ani: przycisk MENU po lewej stronie wizjera, statyczne oznaczenie (Pomoc, menu 1 i 6) | zdjęcie/crop | `57652b89-ae48-4cd1-b998-e883aee8aa1f.jpg` | WŁASNE | `assets/lessons/l1-04/l1-04-v12-przycisk-menu.jpg` | `APPROVED (D-070)` |
| L1-04-V13 | Ekran menu aparatu Ani w trybie P: czerwona część z ikoną aparatu, strony 1–9, statyczne oznaczenie czerwonej karty (Pomoc, menu 2) | zdjęcie ekranu | `IMG_3915.JPG` (sprawdzenie 11.10.2026, kopia `review/camera-check-2026-10-11/003.jpg`); kadr i prostowanie: `production/l1-04/menu/prepare_menu_photos.swift` | WŁASNE | `assets/lessons/l1-04/l1-04-v13-menu-czerwona-czesc.jpg` | `APPROVED (D-070)` |
| L1-04-V14 | Ekran menu aparatu Ani w trybie P: strona 7 z zaznaczonym napisem Metoda AF, statyczne oznaczenie napisu (Pomoc, menu 3) | zdjęcie ekranu | `IMG_3924.JPG` (sprawdzenie 11.10.2026, kopia `review/camera-check-2026-10-11/012.jpg`); kadr i prostowanie: `production/l1-04/menu/prepare_menu_photos.swift` | WŁASNE | `assets/lessons/l1-04/l1-04-v14-menu-metoda-af.jpg` | `APPROVED (D-070)` |
| L1-04-V15 | Ekran wyboru metody: podpis „1-punktowy AF”, rząd ikon u dołu, statyczne oznaczenie ikony z jednym małym kwadratem. Na s. 189–190 nie ma osobnego rysunku wyboru metody w menu (Pomoc, menu 4) | rysunek ekranu | instrukcja PL, s. 188 — ten sam rysunek co V05 | CANON — DO PODMIANY | `assets/lessons/l1-04/l1-04-v05-1-punktowy-af-canon.png` (plik wspólny z V05, tylko lokalnie) | `APPROVED (D-070)` + `TO_VERIFY` (czy menu otwiera ten ekran) |
| L1-04-V16 | Dwa zdjęcia ekranu aparatu Ani w trybie P: strona 7 z zaznaczonym napisem Działanie AF (oznaczenie napisu) oraz ekran wyboru z podpisem One-Shot AF i zaznaczonym polem ONE SHOT (oznaczenie pola) (Pomoc, menu 5). Zastępują rysunki z instrukcji PL, s. 185 (D-064, D-081); pliki `l1-04-v16-dzialanie-af-menu-canon.png` i `l1-04-v16-one-shot-af-canon.png` zostają lokalnie, nieużywane | 2 zdjęcia ekranu | `IMG_3921.JPG`, `IMG_3926.JPG` (sprawdzenie 11.10.2026, kopie `review/camera-check-2026-10-11/009.jpg`, `013.jpg`); kadr i prostowanie: `production/l1-04/menu/prepare_menu_photos.swift` | WŁASNE | `assets/lessons/l1-04/l1-04-v16-dzialanie-af-menu.jpg`, `l1-04-v16-one-shot-af.jpg` | `APPROVED (D-070)` |
| L1-04-V17 | Ekran fotografowania w trybie P z ramką ostrości na twarzy, statyczne oznaczenie ramki ostrości (Pomoc, „Widzę dużą ramkę ostrości…”) | rysunek ekranu | instrukcja PL, s. 191 (krok 1) | CANON — DO PODMIANY | `assets/lessons/l1-04/l1-04-v17-ramka-na-twarzy-canon.png` (tylko lokalnie) | `APPROVED (D-070)` |
| L1-04-V18 | Ekran z czerwonym punktem ostrości (Pomoc, „Punkt ostrości robi się czerwony”) | — | BRAK — w instrukcji PL nie ma rysunku z pomarańczowym punktem ostrości (sprawdzone s. 70, 163, 185, 191–197, 565: tylko tekst); w pakiecie zdjęć Ani też go nie ma | — | — | brak źródła — zdjęcia nie robimy (D-080); w aplikacji bez obrazu i bez zamiennika |

## L1-05 — Robię zdjęcie jaśniejsze lub ciemniejsze

| ID | Zastosowanie | Typ | Źródło / brak | Pochodzenie | Docelowa ścieżka | Status |
|---|---|---|---|---|---|---|
| L1-05-V01 | Trzy rendery jednej sceny: −1, 0, +1 stopnia; aparat, przedmioty i światło stałe (S01) | 3 rendery | render: ujęcie `l1-04-blizej`, kubek 1, kalibracja `shot-1.json`; zmienia się tylko ekspozycja w zarządzaniu kolorem | RENDER | `assets/lessons/l1-05/l1-05-v01-minus1.jpg`, `l1-05-v01-zero.jpg`, `l1-05-v01-plus1.jpg` | `APPROVED (D-070)` |
| L1-05-V02 | Góra aparatu Ani: pokrętło trybów, statyczne oznaczenie pokrętła przy LOCK i napisu LOCK (S02, Pomoc) | zdjęcie/crop | `fbe2fd62-e8ab-465b-b340-b6d0b4458622.jpg` | WŁASNE | `assets/lessons/l1-05/l1-05-v02-pokretlo-przy-lock.jpg` | `APPROVED (D-070)` |
| L1-05-V03 | Ekran aparatu Ani w trybie P, skala jasności, znacznik przy 0 (S03, Pomoc) | — | BRAK — zdjęcie po powrocie właściciela, razem z L1-04 V07 i V18 | — | — | brak źródła; w aplikacji jawne miejsce na brakujący materiał, bez zamiennika |
| L1-05-V04 | Dwa paski skali, znacznik w stronę plusa i minusa (S04) | rysunek ekranu | instrukcja PL, s. 128 | CANON — DO PODMIANY | `assets/lessons/l1-05/l1-05-v04-skala-jasnosci-canon.png` (tylko lokalnie) | `APPROVED (D-070)` |
| L1-05-V05 | Karta przed ćwiczeniem: „0 → minus 1 → plus 1 → porównaj → wróć do 0” | komponent UI | bez osobnego pliku | — | komponent aplikacji | `APPROVED (D-070)` |

## L1-06 — Szukam lepszego światła

| ID | Zastosowanie | Typ | Źródło / brak | Pochodzenie | Docelowa ścieżka | Status |
|---|---|---|---|---|---|---|
| L1-06-V01 | Ten sam kubek w trzech wersjach: światło z okna z przodu, z boku, od tyłu; aparat i kubek stałe, zmienia się tylko położenie okna; w wersji „od tyłu” okno za kubkiem, w kadrze (S01–S04) | 3 rendery | render: scena Blender z L1-03/L1-04 z dodanym źródłem światła w kształcie okna; najpierw ujęcie próbne „z boku” (D-075) | RENDER | `assets/lessons/l1-06/l1-06-v01-przod.jpg`, `l1-06-v01-bok.jpg`, `l1-06-v01-tyl.jpg` | `APPROVED (D-075)` (odebrane 05.10.2026; podglądy w `review/l1-06/`) |
| L1-06-V02 | Schemat z góry: okno, przedmiot, trzy miejsca Ani (1 z przodu, 2 z boku, 3 od tyłu); w każdym kroku podświetlone inne miejsce (S02–S04) | grafika SVG | własny schemat, jak L1-03-V05 część B | WŁASNE | `assets/lessons/l1-06/l1-06-v02-schemat-1.svg`, `-2.svg`, `-3.svg` | `APPROVED (D-075)` (odebrane 05.10.2026; źródło `production/l1-06/v02/`, kopia do `app/dist/assets/lessons/l1-06/` przy wdrożeniu; arkusz `review/l1-06/v02-schemat-arkusz.png`) |
| L1-06-V03 | Para: światło od tyłu przy 0 i przy plus 1 (S04) | 2 rendery | render: ta sama scena, opcja przesunięcia ekspozycji | RENDER | `assets/lessons/l1-06/l1-06-v03-tyl-zero.jpg`, `l1-06-v03-tyl-plus1.jpg` | `APPROVED (D-075)` (odebrane 05.10.2026; podglądy w `review/l1-06/`) |
| L1-06-V04 | Karta przed ćwiczeniem: „z przodu → z boku → od tyłu → porównaj → znacznik na 0” | komponent UI | bez osobnego pliku | — | komponent aplikacji | `APPROVED (D-077)` |

## L1-07 — Rozmywam tło

| ID | Zastosowanie | Typ | Źródło / brak | Pochodzenie | Docelowa ścieżka | Status |
|---|---|---|---|---|---|---|
| L1-07-V01 | Para tej samej sceny: kubek z napisem, wyraźne tło 2–3 m za kubkiem, aparat ok. 1 m od kubka, ostrość na napisie, 50 mm i matryca jak w istniejącej scenie; f/1.8 i f/5.6; zmienia się tylko przysłona, jasność obu zdjęć taka sama (S01) | para renderów | render: scena Blender z `production/l1-03/scene/` | RENDER | `assets/lessons/l1-07/l1-07-v01-f18.jpg`, `l1-07-v01-f56.jpg` | `APPROVED (D-085)` |
| L1-07-V02 | Pokrętło trybów ze statycznym oznaczeniem napisu Av (S02, Pomoc) | zdjęcie/crop | `fbe2fd62-e8ab-465b-b340-b6d0b4458622.jpg` (jak L1-04-V02) | WŁASNE | `assets/lessons/l1-07/l1-07-v02-pokretlo-av.jpg` | `APPROVED (D-085)` |
| L1-07-V03 | Dolny pasek ekranu z F5.6 i skalą jasności (S04) | rysunek ekranu | instrukcja PL, s. 100 (krok 2) | CANON — DO PODMIANY | `assets/lessons/l1-07/l1-07-v03-liczba-f-canon.png` (tylko lokalnie) | `APPROVED (D-086)` |
| L1-07-V04 | Karta przed ćwiczeniem: „F1.8 → F5.6 → porównaj tło” | komponent UI | bez osobnego pliku, jak L1-05-V05 | — | komponent aplikacji | `APPROVED (D-086)` |

## L1-08 — Chcę mieć więcej rzeczy ostrych

| ID | Zastosowanie | Typ | Źródło / brak | Pochodzenie | Docelowa ścieżka | Status |
|---|---|---|---|---|---|---|
| L1-08-V01 | Trzy klatki tej samej sceny z L1-07 (regał w tle, aparat 50 mm, matryca jak w scenie): przedni kubek (wzór 2) ok. 0,8 m od aparatu, środkowy kubek (wzór 1, napis „Amore Mio”, w miejscu kubka z L1-07, ok. 1 m) — ostrość na jego napisie, stojąca książka z napisem „Notatki” ok. 1,2 m; przedmioty przesunięte w bok, wszystkie widoczne, napisy się nie zasłaniają; f/1.8, f/4.0, f/8; zmienia się tylko przysłona, jasność wszystkich taka sama (S01) | 3 rendery | render: scena Blender z L1-07 (`production/l1-07/`, `production/l1-03/scene/`) | RENDER | `assets/lessons/l1-08/l1-08-v01-f18.jpg`, `l1-08-v01-f40.jpg`, `l1-08-v01-f80.jpg` | `APPROVED (D-091)` |
| L1-08-V02 | Schemat z góry: prostokąt „aparat”, trzy przedmioty w szeregu (0,8 / 1,0 / 1,2 m), panele „F1.8” i „F8”; jasne pole pokazuje zasięg ostrości wokół środkowego przedmiotu — przy F1.8 krótki (tylko środkowy), przy F8 długi (wszystkie trzy), za punktem ostrości sięga nieco dalej niż przed nim; kolory ze stylu aplikacji (S05) | schemat SVG | własny schemat | WŁASNE | `assets/lessons/l1-08/l1-08-v02-pas-ostrosci.svg` | `APPROVED (D-091)` |
| L1-08-V03 | Karta przed ćwiczeniem: „F1.8 → F4.0 → F8 → porównaj przód i tył” | komponent UI | bez osobnego pliku, jak L1-07-V04 | — | komponent aplikacji | `APPROVED (D-092)` |

## L1-09 — Robię prosty portret

| ID | Zastosowanie | Typ | Źródło / brak | Pochodzenie | Docelowa ścieżka | Status |
|---|---|---|---|---|---|---|
| L1-09-V01 | Portret kobiety (twarz Ani) przy oknie: światło z boku, druga strona twarzy w delikatnym cieniu, głowa lekko obrócona, bliższe oko ostre, tło miękko rozmyte jak przy F2.8 (S01); cały kadr 1200×896 | obraz generowany | Higgsfield, model Nano Banana Pro; element „Chic Urban Serenity-1” (wytrenowana postać Ani) i zdjęcie twarzy Ani jako wzorzec (media 95da5ce1-f3ac-4bc0-81a7-f5046fdaf970); generacja a62de71e-2c9e-4ece-b480-e0f8ac68cc67, 01.11.2026, 2400×1792; plik ze skryptu `production/l1-09/prepare_l1_09_v01.sh` | GENEROWANE (Higgsfield, 01.11.2026) — wizerunek Ani, zgoda na publiczne użycie (D-094); licencja do potwierdzenia przed komercjalizacją (jak D-071) | `assets/lessons/l1-09/l1-09-v01-portret.jpg` | `APPROVED (D-095)` |
| L1-09-V01 (wycinek oka) | Wycinek bliższego oka z tego samego obrazu, pod portretem (S01): 520×347 z oryginału → 1200×800, powiększenie około 2,3 razy; bez dalszego oka, bok nosa dopuszczony | wycinek | ten sam oryginał co portret; skrypt `production/l1-09/prepare_l1_09_v01.sh` | GENEROWANE (Higgsfield, 01.11.2026) — jak portret | `assets/lessons/l1-09/l1-09-v01-oko.jpg` | `APPROVED (D-096)` |
| L1-09-V02 | Schemat z góry w dwóch panelach, jeden pod drugim: „F1.8” i „F2.8”; aparat, głowa około 1 m od aparatu, lekko obrócona; nos, bliższe oko, dalsze oko, ucho; jasne pole zasięgu ostrości przez bliższe oko; elementy poza polem jaśniejsze, jak L1-08-V02; proporcje z rachunku w karcie L1-09 (S04) | schemat SVG | własny schemat, `production/l1-09/v02/` | WŁASNE | `assets/lessons/l1-09/l1-09-v02-blizsze-oko.svg` | `APPROVED (D-096)` |
| L1-09-V03 | Karta przed ćwiczeniem: „Okno z boku → F2.8 → punkt na bliższym oku → zdjęcie → jedna zmiana → powiększ oko” (koniec S06) | komponent UI | bez osobnego pliku, jak L1-08-V03 | — | komponent aplikacji | `APPROVED (D-097)` |

## L1-10 — Zatrzymuję ruch na zdjęciu

| ID | Zastosowanie | Typ | Źródło / brak | Pochodzenie | Docelowa ścieżka | Status |
|---|---|---|---|---|---|---|
| L1-10-V01 | Ten sam cienki strumień wody z kranu nad zlewem, aparat w tym samym miejscu: 1/60 — woda gładką smugą, 1/500 — zatrzymane krople (S01); pełne kadry 1200×800 | 2 obrazy generowane | Higgsfield, model Nano Banana 3, 17.12.2026, 4992×3328; 1/60: generacja 0eb1353f-6fa2-4424-b4dd-e6f524145295 (powstała z obrazu 1/500, zmienia się tylko woda); 1/500: generacja 27ba77a9-c1d9-451e-a164-b8823c8a9109; pliki ze skryptu `production/l1-10/prepare_l1_10_v01.sh` | GENEROWANE (Higgsfield, 17.12.2026) — licencja do potwierdzenia przed komercjalizacją (jak D-071) | `assets/lessons/l1-10/l1-10-v01-160.jpg`, `l1-10-v01-1500.jpg` | `APPROVED (D-102)` |
| L1-10-V01 (wycinki dołu strumienia) | Dół strumienia z tych samych obrazów, pod każdym pełnym kadrem (S01): 1650×1100 od punktu x 1658, y 1640 oryginału → 1200×800; identyczne miejsce w obu; przy 1/500 kilka całych kropel | 2 wycinki | te same oryginały; skrypt `production/l1-10/prepare_l1_10_v01.sh` | GENEROWANE (Higgsfield, 17.12.2026) — jak pełne kadry | `assets/lessons/l1-10/l1-10-v01-160-dol.jpg`, `l1-10-v01-1500-dol.jpg` | `APPROVED (D-104)` |
| L1-10-V02 | Pokrętło trybów z zaznaczonym napisem Tv (S02); ten sam wycinek co L1-07-V02; oznaczenie „halo” rysuje aplikacja: x 49,2 %, y 32,8 %, 8,5 × 11 % | zdjęcie z oznaczeniem | zdjęcie aparatu Ani `fbe2fd62-e8ab-465b-b340-b6d0b4458622.jpg`; skrypt `production/l1-10/prepare_l1_10_v02.sh` | WŁASNE | `assets/lessons/l1-10/l1-10-v02-pokretlo-tv.jpg` | `APPROVED (D-104)` |
| L1-10-V03 | Dolny pasek ekranu: „1/125”, „F4.0”, skala jasności; oznaczenie na „1/125” (S03) | rysunek z instrukcji | instrukcja PL, s. 98, krok 4; skrypt `production/l1-10/prepare_l1_10_canon.sh` | CANON — DO PODMIANY (tylko lokalnie, D-056) | `assets/lessons/l1-10/l1-10-v03-czas-canon.png` | `APPROVED (D-104)` |
| L1-10-V04 | Karta przed ćwiczeniem: „1/60 → 1/500 → porównaj dół strumienia” (koniec S05) | komponent UI | bez osobnego pliku, jak L1-07-V04 | — | komponent aplikacji | `APPROVED (D-104)` |
| L1-10-V05 | Dolny pasek ekranu: „1/500” i migające „F4.0” — za ciemno; oznaczenie na liczbie przy F (S05, pomoc) | rysunek z instrukcji | instrukcja PL, s. 99; skrypt `production/l1-10/prepare_l1_10_canon.sh` | CANON — DO PODMIANY (tylko lokalnie, D-056) | `assets/lessons/l1-10/l1-10-v05-miga-f-canon.png` | `APPROVED (D-104)` |

Materiały z wcześniejszych lekcji w L1-10, bez nowych plików: L1-02-V04, L1-07-V03, L1-04-V08, L1-02-V03, L1-05-V02, L1-04-V09 (karta L1-10).

## Następny wpis
Kolejne assety dopisywać przy opracowywaniu następnej lekcji. Nie tworzyć osobnego, równoległego rejestru.