# L1-10 — karta wizualno-produkcyjna

Aktualne statusy materiałów: docs/16_ASSET_MANIFEST.md (D-074). Statusy poniżej są historyczne.

Stan: 17.12.2026. Dokument produkcyjny; zgodnie z D-048 jego treść nie jest widoczna w kursie.

Treść lekcji: `docs/L1-10_ZATRZYMUJE_RUCH_NA_ZDJECIU.md` (brama 2, D-102). Zakres: D-099.

Karta na stronie głównej: RADZĘ SOBIE Z RUCHEM · OKOŁO 15 MINUT.

## Kroki lekcji

| ID | Krok | Materiał |
|---|---|---|
| L1-10-S01 | Najpierw zobacz, o co chodzi | L1-10-V01 |
| L1-10-S02 | Przestaw pokrętło na Tv | L1-10-V02 |
| L1-10-S03 | Znajdź czas na dole ekranu | L1-10-V03 |
| L1-10-S04 | Zmień czas głównym pokrętłem | L1-02-V04 (podpunkt 1); L1-07-V03 (zdanie o liczbie przy F) |
| L1-10-S05 | Krótki czas zatrzymuje ruch | L1-10-V05 (akapit o miganiu); L1-10-V04 (na końcu kroku) |
| Ćwiczenie | Ten sam strumień, dwa czasy | L1-04-V08 (zdjęcie 1, podpunkt 3); L1-02-V03 („Porównaj”) |
| Pomoc | Jeśli coś nie działa | L1-10-V05 („Na dole ekranu miga…”); L1-05-V02 („Obracam pokrętło…”); L1-04-V09 („Dotknęłam ekranu…”) |

## Zasady dla materiałów L1-10
- Pochodzenie każdego materiału według D-057: WŁASNE, RENDER, GENEROWANE, WOLNA LICENCJA albo CANON — DO PODMIANY.
- V01 powstaje w Higgsfield na warunkach D-050 (D-102): para pokazuje scenę, nie sprzęt Ani; obraz 1/60 powstał z obrazu 1/500 i zmienia się tylko woda.
- **Para zmienia tylko jedno — czas.** Wycinki dołu strumienia pochodzą z identycznego miejsca obu obrazów.
- Każde płatne generowanie — dopiero po podaniu kosztu i zgodzie właściciela.
- Obraz zatwierdza właściciel przed osadzeniem.
- Rysunki z instrukcji Canon (D-056): jak dotąd tylko lokalnie — plik kończy się na `-canon`, nigdy w publicznym repozytorium ani w `review/`.
- Materiał bez źródła nie ma zamiennika; w aplikacji stoi jawne miejsce na brakujący materiał.

## Materiały

| ID | Krok | Co dokładnie pokazuje | Źródło | Pochodzenie | Plik docelowy | Status |
|---|---|---|---|---|---|---|
| L1-10-V01 | S01 | Ten sam cienki strumień wody z kranu nad zlewem, aparat w tym samym miejscu. 1/60: woda gładką smugą. 1/500: strumień rozpada się na zatrzymane krople. Pod każdym pełnym kadrem wycinek dołu strumienia z tego samego obrazu: 1650 × 1100 px od punktu x 1658, y 1640 oryginału, zmniejszony do 1200 × 800; w wycinku 1/500 widać kilka całych kropel | Higgsfield, model Nano Banana 3, 17.12.2026, 4992 × 3328; 1/60: generacja 0eb1353f-6fa2-4424-b4dd-e6f524145295; 1/500: generacja 27ba77a9-c1d9-451e-a164-b8823c8a9109; skrypt `production/l1-10/prepare_l1_10_v01.sh` (JPEG 85, sRGB) | GENEROWANE (Higgsfield) — licencja do potwierdzenia przed komercjalizacją (jak D-071) | `assets/lessons/l1-10/l1-10-v01-160.jpg`, `l1-10-v01-160-dol.jpg`, `l1-10-v01-1500.jpg`, `l1-10-v01-1500-dol.jpg` | pełne kadry `APPROVED (D-102)`; wycinki `APPROVAL_PENDING` |
| L1-10-V02 | S02 | Pokrętło trybów na górze aparatu Ani; zaznaczony napis Tv (między P i Av). Oznaczenie „halo” rysuje aplikacja: x 49,2 %, y 32,8 %, szerokość 8,5 %, wysokość 11 % | zdjęcie aparatu Ani `fbe2fd62-e8ab-465b-b340-b6d0b4458622.jpg`; ten sam wycinek co L1-07-V02 (620 × 620 px, lewy górny róg x 900, y 700); skrypt `production/l1-10/prepare_l1_10_v02.sh` | WŁASNE | `assets/lessons/l1-10/l1-10-v02-pokretlo-tv.jpg` | `APPROVAL_PENDING` |
| L1-10-V03 | S03 | Dolny pasek ekranu: „1/125”, „F4.0” i skala jasności; oznaczenie „halo” na „1/125” rysuje aplikacja: x 19,2 %, y 51,5 %, szerokość 18 %, wysokość 66 % | instrukcja PL, s. 98, krok 4; skrypt `production/l1-10/prepare_l1_10_canon.sh` (prostokąt 16,9; 326,5; 91 × 9,7 pt; skala 15) | CANON — DO PODMIANY (tylko lokalnie, D-056) | `assets/lessons/l1-10/l1-10-v03-czas-canon.png` | `APPROVAL_PENDING` |
| L1-10-V04 | S05, przed ćwiczeniem | Karta „1/60 → 1/500 → porównaj dół strumienia” | komponent aplikacji, jak L1-07-V04 | — | — | `APPROVAL_PENDING` |
| L1-10-V05 | S05; pomoc | Dolny pasek ekranu: „1/500” i migające „F4.0” (za ciemno); oznaczenie „halo” na liczbie przy F rysuje aplikacja: x 73,7 %, y 50,5 %, szerokość 28 %, wysokość 38 % | instrukcja PL, s. 99; skrypt `production/l1-10/prepare_l1_10_canon.sh` (prostokąt 27,5; 42; 51,5 × 20 pt; skala 15) | CANON — DO PODMIANY (tylko lokalnie, D-056) | `assets/lessons/l1-10/l1-10-v05-miga-f-canon.png` | `APPROVAL_PENDING` |

Materiały z wcześniejszych lekcji użyte w L1-10 (bez nowych plików, te same oznaczenia):
- S04, podpunkt 1: główne pokrętło — `assets/lessons/l1-02/l1-02-main-dial.jpg` (L1-02-V04).
- S04, zdanie o liczbie przy F: dolny pasek ekranu z liczbą przy F — `assets/lessons/l1-07/l1-07-v03-liczba-f-canon.png` (L1-07-V03; tylko lokalnie, D-056).
- Ćwiczenie, zdjęcie 1, podpunkt 3: zielony punkt ostrości — `assets/lessons/l1-04/l1-04-v08-zielony-punkt-canon.png` (L1-04-V08; tylko lokalnie, D-056).
- Ćwiczenie, „Porównaj”: przycisk odtwarzania — `assets/lessons/l1-02/l1-02-v03-playback-button.jpg` (L1-02-V03).
- Pomoc „Obracam pokrętło…”: pokrętło przy LOCK — `assets/lessons/l1-05/l1-05-v02-pokretlo-przy-lock.jpg` (L1-05-V02).
- Pomoc „Dotknęłam ekranu…”: ikona w lewym dolnym rogu — `assets/lessons/l1-04/l1-04-v09-migawka-dotykowa-canon.png` (L1-04-V09; tylko lokalnie, D-056).

## Tabela źródeł (D-048)

| Twierdzenie w lekcji | Źródło |
|---|---|
| Tv: Ania wybiera czas, aparat dobiera liczbę przy F | instrukcja PL/EN, s. 98 |
| Tv leży między P i Av | instrukcja PL/EN, s. 34; zdjęcie aparatu Ani fbe2fd62… |
| Czas na dolnym pasku, po lewej | instrukcja PL/EN, s. 98, 592 |
| Obrót głównego pokrętła w prawo skraca czas; 1/60 i 1/500 da się ustawić; liczba przy F pojawia się po naciśnięciu spustu do połowy | sprawdzone na aparacie Ani 15.11.2026 |
| Krótki czas zatrzymuje ruch, dłuższy go rozmywa | instrukcja PL/EN, s. 98; Canon Asia SNAPSHOT, „Camera Basics #2: Shutter Speed”, https://snapshot.asia.canon/en/article/camera-basics-2-shutter-speed |
| Około 1/500 do zatrzymania rozbryzgów wody | Canon UK, „5 techniques for water photography”, https://www.canon.co.uk/get-inspired/tips-and-techniques/how-to-photograph-water/ |
| Przy drgnięciu aparatu rozmazane jest całe zdjęcie | Canon Asia SNAPSHOT (jw.) |
| Oparte łokcie, spokojny spust | instrukcja PL/EN, s. 53–54; Canon Europe, „Sharper photos”, https://canon-europe.com/canon-club/sharper-photos |
| Miga najniższa liczba przy F: za ciemno | instrukcja PL/EN, s. 99; sprawdzone na aparacie 15.11.2026 |
| Woda na aparacie: sucha, czysta szmatka | instrukcja PL/EN, s. 28 |
| Robienie zdjęcia dotknięciem ekranu, ikona w lewym dolnym rogu | instrukcja PL, s. 163 (L1-04) |

Szczegóły: `docs/L1-10_ZRODLA_INSTRUKCJA.md`.

## Kontekst dla nauczyciela AI
Cel ćwiczenia: dwa zdjęcia tego samego strumienia wody z jednego miejsca, w Tv, przy 1/60 i 1/500; ostrość na końcu kranu. AI w pierwszej kolejności sprawdza: (1) czy przy 1/500 widać zatrzymane krople, a przy 1/60 gładką smugę, (2) czy koniec kranu jest ostry na obu — jeśli nie, czy to poruszenie aparatu (całe zdjęcie rozmazane), czy ostrość w złym miejscu. AI nie proponuje jeszcze: ISO, Servo AF, zdjęć seryjnych, statywu ani trybu M.

## Do sprawdzenia na aparacie Ani
Lista i wyniki z 15.11.2026 w `docs/L1-10_ZRODLA_INSTRUKCJA.md`.
