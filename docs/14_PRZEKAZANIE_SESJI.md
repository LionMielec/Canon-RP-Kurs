# HANDOFF — Canon RP kurs — korekty wzorca — 27.09.2026

## HANDOFF 01.10.2026 — materiały L1-01–L1-04, szkic L1-04, aplikacja na gałęzi roboczej

### Co zostało wykonane
- Decyzje D-053–D-062.
- `review/`: lekkie kopie materiałów i zdjęć aparatu Ani (bez GPS i numerów seryjnych); Claude w czacie ocenia materiały bezpośrednio w repozytorium.
- L1-03: rendery finalne V03-pionowo i V04B-1–3 (2400×1600); V01-po v2, V02-A i V02-B v3 (1200×800); V05 część A (zdjęcie obiektywu `40b8cbb9…`) i część B (schemat SVG). Wszystkie przejrzane przez Claude w czacie; odbiór właściciela w aplikacji.
- L1-04: zakres zatwierdzony (brama 1); źródła z instrukcji w `docs/L1-04_ZRODLA_INSTRUKCJA.md`; szkic lekcji i karta wizualno-produkcyjna; rendery „bliżej / dalej”; rysunki z instrukcji Canon (lokalnie, końcówka `-canon`, D-056); zdjęcia aparatu Ani z oznaczeniami.
- L1-01: rysunki Canon V03 (trzymanie z patrzeniem na ekran), V04 (jeden rysunek spustu), V05 (ramka bez oznaczenia trybu P); plansza V06 z czterech renderów (D-058).
- L1-02: V01 — para renderów (ostrość dobra / przesunięta); V02 — render V04A i powiększony napis. Zdjęcia z Wikimedia odrzucone po przeglądzie; pozostają lokalnie, nieużywane.
- Aplikacja: materiały L1-01–L1-03 i pełna L1-04 wstawione na gałęzi `wip/l1-02-l1-03` (lokalny podgląd, bez publikacji). `.gitignore` wyklucza `*-canon.*` i `production/assets/`.
- Oprogramowanie aparatu Ani: wersja 1.6.3 (odczyt 01.10.2026).
- Hosting: główny kandydat — VPS właściciela w Hetzner. Nauczyciel AI: model Claude (D-059).

### Do poprawy po przeglądzie właściciela w lokalnym podglądzie
1. L1-04, krok 5: oznaczenia w złych miejscach; brak oznaczenia przycisku Q/SET.
2. L1-04, drugi kadr kroku 5: podpis „punkt przesunięty w bok” nie zgadza się z rysunkiem (punkt na środku).
3. L1-04, część „Jeśli coś nie działa”: niezrozumiała, brzmi jak instrukcja obsługi — do przepisania według D-062.
4. Odwołania do kroków i części mają być linkami (D-060), także w L1-01–L1-03.
5. Strona główna: karty lekcji naprzemiennie różowa i biała (lekcja 1 różowa, 2 biała, 3 różowa, 4 biała i tak dalej).

### Otwarte
- Poprawki z listy powyżej — pierwszy cel następnej sesji.
- Odbiór wszystkich materiałów L1-01–L1-04 przez właściciela w aplikacji; potem rozdzielenie mikrokorekty L1-02, scalenie gałęzi i decyzja o publikacji.
- Hosting: domena, co już działa na serwerze, wygodne logowanie Ani z ikony na iPhonie; wersja z rysunkami Canon dostępna wyłącznie dla Ani (D-056).
- Po powrocie właściciela do domu (około połowy października): porównanie rysunków Canon z ekranami aparatu Ani i sprawdzenie punktów z `docs/L1-04_ZRODLA_INSTRUKCJA.md`.
- Nowsza polska instrukcja dla oprogramowania 1.4.0 lub nowszego.
- L1-01-V04: animacja spustu później, według D-049.

### Start następnej sesji
Claude w czacie czyta całą dokumentację (D-061), potwierdza stan i cel.

## HANDOFF 02.10.2026 — poprawki L1-04, jedna nazwa dla elementu
Uzupełnione 03.10.2026 wyłącznie na podstawie historii commitów.

### Co zostało wykonane
- Decyzje D-063–D-067.
- L1-04: poprawki tekstu; materiały V11–V18 w karcie wizualno-produkcyjnej i manifeście assetów; opisy V06 i V07.
- Słownik nazw `docs/24_SLOWNIK_NAZW.md` (D-065, D-066) i lista kontrolna lekcji `docs/25_LISTA_KONTROLNA_LEKCJI.md` (D-067); nazwy zastosowane w dokumentach L1-01–L1-04.
- Aplikacja (gałąź `wip/l1-02-l1-03`): poprawki L1-04 po przeglądzie właściciela, odwołania jako linki (D-060), obrazy przy podpunktach (D-064), naprzemienne karty lekcji na stronie głównej; nazwy z D-065 i D-066 w L1-01–L1-04; zrzuty wszystkich ekranów w szerokości 430 px.

## HANDOFF 03.10.2026 — L1-05 wdrożona na gałęzi roboczej

### Co zostało wykonane
- Decyzje D-068 (oszczędzanie limitu) i D-069 (rozstrzygnięcia właściciela dla L1-05).
- Cele lekcji L1-01–L1-04 w bezpośredniej formie zwracania się do Ani (dokumenty i aplikacja); w `CLAUDE.md` zapis o zgodzie na commit i push.
- Dokumenty historyczne przeniesione do `docs/archiwum/` (D-068).
- L1-05: zakres (brama 1) i tekst (brama 2) zatwierdzone; źródła z instrukcji w `docs/L1-05_ZRODLA_INSTRUKCJA.md`; tekst lekcji, karta wizualno-produkcyjna, nazwy w słowniku, wpisy w manifeście; podglądy V01 i V02 w `review/`.
- Skrypt sceny `production/l1-03/scene/build_v04a_scene.py`: opcja przesunięcia ekspozycji dla L1-05-V01.
- Aplikacja (gałąź `wip/l1-02-l1-03`): lekcja L1-05; arkusz zrzutów `review/app/l1-05/arkusz.jpg`. W L1-04 i L1-05 rysunek z instrukcji Canon, którego brak w wersji publicznej, zastępuje jawne miejsce „Materiał w przygotowaniu” (D-069).

- Odbiór właściciela w aplikacji (brama 3): L1-01–L1-05 odebrane 03.10.2026 (D-070).

### Stan
- L1-01–L1-05 — odebrane w aplikacji na gałęzi `wip/l1-02-l1-03` (D-070).
- L1-04 i L1-05 — czekają na sprawdzenie na aparacie Ani.

### Otwarte
- Decyzja o scaleniu gałęzi `wip/l1-02-l1-03` do `main` (D-070).
- L1-01: trzy rysunki z instrukcji Canon (V03, V04, V05) nie mają jawnego miejsca w wersji publicznej — ta sama poprawka co w L1-04 (D-069).
- Wspólne sprawdzenie L1-04 i L1-05 na aparacie Ani po powrocie właściciela (połowa października) — listy w `docs/L1-04_ZRODLA_INSTRUKCJA.md` i `docs/L1-05_ZRODLA_INSTRUKCJA.md`; tam też wpływ [Autom. optymalizator jasności] przy −1 (D-069).
- Zdjęcia do zrobienia: L1-04-V07, L1-04-V18, L1-05-V03.
- Hosting i publikacja — wstrzymane (D-047).

### Start następnej sesji
Claude w czacie czyta całą aktywną dokumentację (D-061, D-068). Następny cel: do decyzji właściciela.

## HANDOFF 03.10.2026 (wieczór) — zdjęcie trzymania aparatu z Higgsfield

### Co zostało wykonane
- D-071: wyjątek od D-050 dla materiału L1-01-V03 (ułożenie ciała, nie wygląd aparatu); nowa kategoria pochodzenia GENEROWANE; licencja obrazu z darmowych kredytów do potwierdzenia przed ewentualną komercjalizacją.
- L1-01-V03: obraz z Higgsfield zastępuje rysunek z instrukcji Canon i działa także w wersji publicznej; status APPROVED; zrzut `review/app/l1-01/s03-trzymanie.jpg`.
- Gałąź `main` wciągnięta do `wip/l1-02-l1-03` (commit 961a7f1).

### Stan
- Aktualna dokumentacja jest na gałęzi `wip/l1-02-l1-03`; `main` jest w tyle do czasu scalenia.

### Otwarte
- Decyzja o scaleniu `wip/l1-02-l1-03` do `main` (D-070).
- Propozycja: podpis „Kadr roboczy · do zatwierdzenia” jest wpisany na sztywno pod każdym obrazem w aplikacji (`app/dist/app.js`), także po odbiorze (D-070, D-071); przy tej samej zmianie ujednolicić pole status w `app/dist/lessons.js` z manifestem. Do decyzji właściciela, pełny tryb.
- Propozycja: wykluczyć w `.gitignore` lokalne rendery i podglądy w `production/l1-0*/` oraz pliki `__pycache__` (zgodnie z D-053).
- Grafiki do L1-06 z Higgsfield — po wykupieniu płatnego konta (planowane w tygodniu od 05.10.2026) i po zatwierdzeniu zakresu L1-06 (D-019).
- Bez zmian: sprawdzenie L1-04 i L1-05 na aparacie Ani oraz zdjęcia L1-04-V07, L1-04-V18, L1-05-V03 (połowa października); hosting i publikacja wstrzymane (D-047).

### Start następnej sesji
Claude w czacie czyta całą aktywną dokumentację z gałęzi `wip/l1-02-l1-03` (D-061, D-068). Następny cel: do decyzji właściciela.

## HANDOFF 04.10.2026 — porządki i scalenie do main

### Co zostało wykonane
- Scalenie `wip/l1-02-l1-03` do `main`: commity scalenia 7b9c330 i ecb2b36.
- Aplikacja: usunięty podpis „Kadr roboczy” pod obrazami i pole status w `app/dist/lessons.js`; statusy materiałów prowadzi wyłącznie `docs/16_ASSET_MANIFEST.md` (D-074).
- L1-01: rysunki Canon V04 i V05 tylko lokalnie; w wersji publicznej jawne miejsce „Materiał w przygotowaniu” (jak D-069).
- Test `app/tests/camera-guidance.cjs` dostosowany do statycznych oznaczeń (D-038) i do rysunków tylko lokalnych.
- Numery wersji przy `app.js` i `lessons.js` w `app/dist/index.html` zmienione na `2026-10-04`; w `CLAUDE.md` zasada zmiany numeru wersji po każdej zmianie tych plików.
- Decyzje D-072 (nowa reguła obejmuje wszystkie istniejące lekcje), D-073 (błędy naprawiamy od razu), D-074 (statusy w jednym miejscu i arkusze zrzutów).
- Manifest materiałów: materiały wyświetlane w L1-01–L1-05 ze statusem APPROVED (D-070).

### Otwarte
- Bez zmian: sprawdzenie L1-04 i L1-05 na aparacie Ani oraz zdjęcia L1-04-V07, L1-04-V18, L1-05-V03 (połowa października).
- Propozycja: wykluczyć w `.gitignore` lokalne rendery i podglądy w `production/l1-0*/` oraz pliki `__pycache__`.
- Grafiki z Higgsfield — po wykupieniu płatnego konta.
- Hosting i publikacja — wstrzymane (D-047).

### Start następnej sesji
Nowa rozmowa w projekcie claude.ai (D-068). Claude w czacie czyta całą aktywną dokumentację. Następny cel: L1-06, od zakresu (brama 1).

## HANDOFF 05.10.2026 — L1-06: tekst i materiały odebrane

### Co zostało wykonane
- L1-06: zakres i tekst zatwierdzone (D-075); źródła z instrukcji w `docs/L1-06_ZRODLA_INSTRUKCJA.md`; karta wizualno-produkcyjna.
- L1-06: materiały V01, V02, V03 odebrane przez właściciela 05.10.2026 (D-075); statusy w `docs/16_ASSET_MANIFEST.md`.
- Aplikacja: pasek „Wróć” po odsyłaczu (D-076), odebrany przez właściciela 05.10.2026; w `main` po scaleniu.
- Gałąź `wip/l1-02-l1-03` scalona do `main`.

### Następny cel — wdrożenie L1-06 w aplikacji
- Treść lekcji w `app/dist/lessons.js`.
- Karta 06 na stronie głównej: napis kategorii „Patrzę na światło”, około 15 minut, zachowana naprzemienność kolorów kart.
- Kopie V01, V03 oraz schematów V02 (z `production/l1-06/v02/`) do `app/dist/assets/lessons/l1-06/`.
- Komponent V04.
- Materiały z wcześniejszych lekcji: L1-05-V02, L1-05-V04 (lokalnie), L1-02-V03.
- Arkusz zrzutów i odbiór właściciela w aplikacji (brama 3).

### Otwarte
- Sprawdzenie L1-06 na aparacie — lista w `docs/L1-06_ZRODLA_INSTRUKCJA.md`, zwłaszcza ile plusa przy świetle od tyłu.
- Bez zmian: sprawdzenie L1-04 i L1-05 na aparacie Ani oraz zdjęcia L1-04-V07, L1-04-V18, L1-05-V03 (połowa października).
- Propozycja: wykluczyć w `.gitignore` lokalne rendery i podglądy w `production/l1-0*/` oraz pliki `__pycache__`.
- Grafiki z Higgsfield — po wykupieniu płatnego konta.
- Hosting i publikacja — wstrzymane (D-047).

### Start następnej sesji
Nowa rozmowa w projekcie claude.ai (D-068). Claude w czacie czyta całą aktywną dokumentację. Następny cel: wdrożenie L1-06 w aplikacji.

## HANDOFF 06.10.2026 — L1-06 wdrożona i odebrana

### Co zostało wykonane
- L1-06 w aplikacji: tekst lekcji, materiały V01–V04 oraz L1-05-V02, L1-05-V04 (lokalnie) i L1-02-V03; karta 06 na stronie głównej (D-077).
- Rozmieszczenie obrazów, podpisy i rozmiar renderów 1200 × 800 zatwierdzone przez właściciela (D-077).
- Arkusz zrzutów `review/app/l1-06/arkusz.jpg`; testy `camera-guidance.cjs` i `back-bar.cjs` zaliczone.
- Odbiór właściciela w aplikacji 06.10.2026 (brama 3, D-077); gałąź `wip/l1-02-l1-03` scalona do `main`.
- Uwaga techniczna: testy aplikacji wymagają pakietu `playwright-core`; pobierany za zgodą właściciela do katalogu tymczasowego, poza projektem, i uruchamiany na zainstalowanym Google Chrome.

### Otwarte
- Sprawdzenie L1-06 na aparacie — lista w `docs/L1-06_ZRODLA_INSTRUKCJA.md`, zwłaszcza ile plusa przy świetle od tyłu (tekst lekcji podaje 1, pomoc 2).
- Bez zmian: sprawdzenie L1-04 i L1-05 na aparacie Ani oraz zdjęcia L1-04-V07, L1-04-V18, L1-05-V03 (połowa października).
- Propozycja: wykluczyć w `.gitignore` lokalne rendery i podglądy w `production/l1-0*/` oraz pliki `__pycache__`.
- Grafiki z Higgsfield — po wykupieniu płatnego konta.
- Hosting i publikacja — wstrzymane (D-047).

### Start następnej sesji
Nowa rozmowa w projekcie claude.ai (D-068). Claude w czacie czyta całą aktywną dokumentację. Następny cel: do decyzji właściciela; według programu w `docs/12_PROGRAM_POZIOMU_1.md` kolejna jest L1-07 „Rozmywam tło”.

## HANDOFF 09.10.2026 — porządki w Git

### Co zostało wykonane
- `.gitignore` wyklucza lokalne rendery i podglądy (`production/l1-*/renders/`, `production/l1-*/previews/`), pliki `__pycache__` oraz lokalne ustawienia `.agents/` i `.claude/launch.json` (commit 05fdfb2, D-078). Propozycja z 03.10 zamknięta.
- `materials/camera-source-pack-2026-09-24/README_FOR_CODEX.md` dodany do repozytorium.
- Pliki lokalne odłożone przez GitHub Desktop do schowka przy zmianie gałęzi przywrócone do folderu projektu.
- Gałąź `wip/l1-02-l1-03` zaktualizowana do `main`; obie gałęzie zgodne z GitHub.

### Otwarte
- Sprawdzenie L1-06 na aparacie — lista w `docs/L1-06_ZRODLA_INSTRUKCJA.md`, zwłaszcza ile plusa przy świetle od tyłu (tekst lekcji podaje 1, pomoc 2).
- Bez zmian: sprawdzenie L1-04 i L1-05 na aparacie Ani oraz zdjęcia L1-04-V07, L1-04-V18, L1-05-V03 (połowa października).
- Grafiki z Higgsfield — po wykupieniu płatnego konta.
- Hosting i publikacja — wstrzymane (D-047).

### Start następnej sesji
Nowa rozmowa w projekcie claude.ai (D-068). Claude w czacie czyta całą aktywną dokumentację. Następny cel: do decyzji właściciela; według programu w `docs/12_PROGRAM_POZIOMU_1.md` kolejna jest L1-07 „Rozmywam tło”.

## HANDOFF 10.10.2026 — animacja spustu L1-01-V04 wstrzymana
Uzupełnione 11.10.2026 na podstawie zmian w dokumentach z 10.10.2026.

### Co zostało wykonane
- D-079: we wszystkich materiałach kursu dłoń obsługująca aparat jest kobieca, spójna z L1-01-V03.
- L1-01-V04: plan ujęć animacji spustu i próby w Higgsfield (obraz startowy, filmy Kling 3.0, montaż, wariant trzech klatek z dźwiękiem); koszt prób około 57 kredytów. Stan i wnioski w `production/l1-01/v04/PLAN_UJEC_SZKIC.md`.
- Animacja wstrzymana decyzją właściciela; w lekcji zostaje rysunek Canon. Podglądy prób tylko lokalnie w `production/l1-01/previews/v04/` (D-078).

### Otwarte
- Animacja spustu: przy powrocie rozważyć prawdziwe nagranie (kobieca dłoń, statyw; nie Ania, D-044). Do wykorzystania obraz startowy H i prawdziwe dźwięki aparatu Ani.
- Sprawdzenie L1-06 na aparacie — lista w `docs/L1-06_ZRODLA_INSTRUKCJA.md`, zwłaszcza ile plusa przy świetle od tyłu (tekst lekcji podaje 1, pomoc 2).
- Bez zmian: sprawdzenie L1-04 i L1-05 na aparacie Ani oraz zdjęcia L1-04-V07, L1-04-V18, L1-05-V03 (połowa października).
- Hosting i publikacja — wstrzymane (D-047).

### Start następnej sesji
Nowa rozmowa w projekcie claude.ai (D-068). Claude w czacie czyta całą aktywną dokumentację. Następny cel: do decyzji właściciela; według programu w `docs/12_PROGRAM_POZIOMU_1.md` kolejna jest L1-07 „Rozmywam tło”.

## HANDOFF 11.10.2026 — sprawdzenie na aparacie (przerwane)

### Wykonane
- Poprawki dokumentów (23d5122).
- Kopie zdjęć 001–020 w `review/camera-check-2026-10-11/`.
- Etap 1 (menu) i etap 2 (ekran w trybie P) sprawdzania zakończone; wyniki w listach „Do sprawdzenia na aparacie Ani” w `docs/L1-04_ZRODLA_INSTRUKCJA.md`, `docs/L1-05_ZRODLA_INSTRUKCJA.md` i `docs/L1-06_ZRODLA_INSTRUKCJA.md`.
- Decyzja D-080.

### Uwagi
- W aparacie Ani ustawiony kadr 16:9 (Przycinanie/Format obr., 003) — bez zmian.
- Właściciel nie robi już zdjęć ekranu; sprawdzanie idzie pytaniami tak/nie.

### Stan aparatu po przerwie
Pokrętło trybów na A+, LOCK odblokowany, korekta 0, punkt ostrości na środku; bateria rozładowana.

### Start następnej sesji
- Etap 3 (tryb A+), pytanie 17 — na A+ spust do połowy na napisie na kubku: jaki kolor ramki ostrości.
- Dalej w etapie 3: czy po powrocie A+ → P zostają Metoda AF, ONE SHOT i korekta jasności; czy przy oglądaniu zdjęcia w P widać czerwoną ramkę ostrości.
- Na koniec etapu 3 pokrętło z powrotem na P.

### Potem
1. Etap 4 przy oknie, w dziennym świetle (lista w `docs/L1-06_ZRODLA_INSTRUKCJA.md` oraz alarm prześwietlenia).
2. Jedno zadanie poprawek lekcji (D-080, wymiana zdjęć menu L1-04-V13/V14/V16, wyniki etapów 3–4).
3. Hosting (nowa rozmowa).
4. L1-07.

## HANDOFF 17.10.2026 — poprawki D-080 w lekcjach 1 i 4

### Wykonane
- Lekcja 1: nowy cel (D-080).
- Lekcja 4: pół zdania o napisie „Działanie AF” przy ONE SHOT; przesuwanie punktu ostrości zaczyna się od dotknięcia ekranu; „czerwony” zamiast „pomarańczowy”; w pomocy przez menu strona 7 i Działanie AF tuż nad Metodą AF.
- Zdjęcia menu z trybu P: L1-04-V13, V14; V16 — zdjęcia ekranu Ani zamiast rysunków Canon (D-064), widoczne także w wersji publicznej. Skrypt kadrowania: production/l1-04/menu/prepare_menu_photos.swift.
- Decyzja D-081; odbiór właściciela na zrzutach 17.10.2026; scalone do main.
- Właściciel nie miał przy sobie aparatu — etapy 3–4 sprawdzania przesunięte.

### Uwagi
- Mechanik pracuje jako sesja Claude Code „Mechanik - Canon” w aplikacji na Macu, sterowana z telefonu. Polecenia dla Mechanika są w jednym bloku do skopiowania.
- Przy zadaniach z przygotowaniem zdjęć, testami i zrzutami polecenie zawiera limit czasu na każdy krok (pierwsze podejście 17.10 trwało ponad dwie godziny bez informacji o postępie).

### Start następnej sesji
Nowa rozmowa w projekcie claude.ai (D-068). Claude w czacie czyta całą aktywną dokumentację. Następny cel: hosting. Etapy 3–4 sprawdzania — gdy aparat będzie dostępny.

## HANDOFF 17.10.2026 — hosting (D-082)

### Wykonane
- Audyt serwera hermes-vps-1 (Ubuntu 24.04, Helsinki): działa Hermes (hermes-gateway), Tailscale i synchronizacja notatek co 30 minut; brak stron WWW; z internetu otwarty tylko port 22; kopie zapasowe Hetznera włączone (7 dziennych).
- Dostęp administratora z Maca przywrócony (klucz hermes_hetzner odblokowany w pęku kluczy macOS).
- Konto canonkurs, folder /srv/canon-rp-kurs i tailscale serve — skrypt `production/hosting/setup-canonkurs.sh`, uruchomiony przez właściciela.
- Skrypt wysyłki `production/hosting/deploy.sh`; kurs wgrany (75 plików, w tym 13 rysunków Canon).
- Reguła dostępu w Tailscale: autogroup:member — wszystko; autogroup:shared — tylko port 443.
- Test właściciela na iPhonie 15 Pro Max zaliczony.
- Zaproszenie Tailscale dla Ani przygotowane (link jednorazowy u właściciela; niewykorzystany wygasa po 30 dniach).
- Gałąź wip/hosting scalona do main; decyzja D-082.

### Uwagi
- Konsola Hetznera w przeglądarce przekręca znaki pisane z Shiftem; komendy do niej tylko bez takich znaków albo z dopełnianiem klawiszem Tab.
- Po restarcie Maca klucz administratora trzeba odblokować ponownie: `ssh-add --apple-use-keychain ~/.ssh/hermes_hetzner_ed25519`. Wgrywanie kursu (klucz canonkurs) tego nie wymaga.
- Polecenia administratora na serwerze wymagają hasła konta hermesadmin; wpisuje je wyłącznie właściciel.

### Otwarte
- iPhone Ani: Tailscale, przyjęcie zaproszenia, VPN On Demand, ikona; test na iPhonie 17 Pro Max.
- Stara wersja L1-01 i L1-02 na ChatGPT Sites — decyzja o wyłączeniu.
- Serwer: zaległe aktualizacje i wymagany restart — osobno, za zgodą właściciela (działa Hermes).
- Pytanie właściciela, co jeszcze może dać serwer — do omówienia.
- Ewentualne rozszerzenie D-056 na rodzinę.
- Bez zmian: etapy 3–4 sprawdzania na aparacie.

### Start następnej sesji
Nowa rozmowa w projekcie claude.ai (D-068). Claude w czacie czyta całą aktywną dokumentację. Następny cel: L1-07 „Rozmywam tło” od zakresu (brama 1); dostęp Ani po powrocie właściciela.

## HANDOFF 22.10.2026 — L1-07 i odświeżanie kursu na iPhonie

### Wykonane
- Audyt zamknięcia hostingu (commit adec523) — zgodny z poleceniem.
- L1-07 „Rozmywam tło”: zakres (D-083), źródła z instrukcji Canon (docs/L1-07_ZRODLA_INSTRUKCJA.md), tekst i karta (D-084), materiały V01 i V02 odebrane (D-085), wdrożenie w aplikacji, odbiór właściciela w lokalnym podglądzie, scalenie wip/l1-07 do main i wgranie na serwer (D-086).
- Ikona kursu na iPhonie właściciela pokazywała starą wersję strony; po ponownym dodaniu ikony lekcja 7 widoczna. Diagnoza i decyzja D-087 (wariant A).

### Uwagi
- Na Macu Mechanik w osobnym oknie: aplikacja Claude → Code → Cmd + kliknięcie sesji „Mechanik - Canon” (albo prawy przycisk → Open in → New window). W drugim oknie zostaje czat projektu.
- Render L1-07-V01: production/l1-07/build_l1_07_v01.py na scenie z L1-03; niebieska książka przy lewym brzegu zostaje (D-085).

### Otwarte
- Odświeżanie kursu na iPhonie — wariant A (D-087): audyt serwera tylko do odczytu, potem decyzja o programie i instalacja.
- Serwer: zaległe aktualizacje i wymagany restart — możliwe razem z D-087, za zgodą właściciela.
- iPhone Ani: Tailscale, zaproszenie, VPN On Demand, ikona; test na iPhonie 17 Pro Max — po powrocie właściciela, po wdrożeniu D-087.
- L1-07 do sprawdzenia na aparacie: lista w docs/L1-07_ZRODLA_INSTRUKCJA.md (zwłaszcza napis „F1.8”, ustawienia ostrości po przejściu P → Av, pierścień na obiektywie).
- Bez zmian: etapy 3–4 sprawdzania na aparacie (L1-04–L1-06) i poprawka po nich; stara wersja L1-01 i L1-02 na ChatGPT Sites; pytanie, co jeszcze może dać serwer; ewentualne rozszerzenie D-056 na rodzinę.

### Start następnej sesji
Nowa rozmowa w projekcie claude.ai (D-068). Claude w czacie czyta całą aktywną dokumentację. Następny cel: odświeżanie kursu na iPhonie — wariant A (D-087), od audytu serwera. Potem L1-08.

## HANDOFF 30.10.2026 — odświeżanie kursu na iPhonie (D-088)

### Wykonane
- Przegląd serwera tylko do odczytu.
- Decyzja D-088.
- Skrypt i ustawienia nginx (production/hosting/).
- Uruchomienie przez właściciela.
- Sprawdzenie nagłówków i test na iPhonie.
- Scalenie do main.

### Uwagi
- Klucz administratora po restarcie Maca trzeba wczytać osobno w Terminalu i osobno w sesji Mechanika (`ssh-add --apple-use-keychain ~/.ssh/hermes_hetzner_ed25519`). Stałe rozwiązanie (wpis w ustawieniach SSH na Macu) — propozycja do decyzji właściciela.
- needrestart wskazał kilka usług systemowych do odświeżenia (m.in. dbus, polkit, systemd-logind); odświeżą się przy następnym restarcie serwera, bez pilności. Hermes nie był na liście.

### Otwarte
- iPhone Ani: Tailscale, przyjęcie zaproszenia (wygasa około 16.11.2026), VPN On Demand, ikona; test na iPhonie 17 Pro Max.
- Pełne potwierdzenie D-088 przy wgraniu L1-08.
- Bez zmian: L1-07 na aparacie; etapy 3–4 sprawdzania (L1-04–L1-06) i poprawka po nich; stara wersja L1-01 i L1-02 na ChatGPT Sites; co jeszcze może dać serwer; ewentualne rozszerzenie D-056 na rodzinę.

### Start następnej sesji
Nowa rozmowa w projekcie claude.ai (D-068). Claude w czacie czyta całą aktywną dokumentację. Następny cel: do decyzji właściciela (iPhone Ani albo L1-08).

## HANDOFF 30.10.2026 — L1-08 „Chcę mieć więcej rzeczy ostrych”

### Wykonane
- Zakres (D-089), źródła z instrukcji Canon (docs/L1-08_ZRODLA_INSTRUKCJA.md), tekst i karta (D-090), materiały V01 i V02 odebrane, poprawka kroku 1 (D-091), wdrożenie w aplikacji, poprawka nazwy „zasięg ostrości” (D-063), odbiór właściciela w lokalnym podglądzie, scalenie wip/l1-08 do main i wgranie na serwer (D-092).
- Program Poziomu 1: dla L1-08 poprawione źródło (strona 78 opisuje tryb Zdjęcie grupowe).

### Uwagi
- Render L1-08-V01: production/l1-08/build_l1_08_v01.py na scenie L1-03 i regale L1-07; napisy w odległości 0,74 / 0,92 / 1,12 m.
- Arkusze zrzutów w review/ tylko w wersji publicznej (bez rysunków Canon, D-056); wersja z rysunkami lokalnie w production/l1-08/renders/zrzuty-lokalne/.
- Higgsfield w L1-08 nieużywany (D-090).

### Otwarte
- Pełne potwierdzenie D-088: ikona kursu na iPhonie właściciela pokazuje lekcję 8 bez ponownego dodawania — przy najbliższym teście na telefonie.
- iPhone Ani: Tailscale, przyjęcie zaproszenia (wygasa około 16.11.2026), VPN On Demand, ikona; test na iPhonie 17 Pro Max.
- L1-08 do sprawdzenia na aparacie: lista w docs/L1-08_ZRODLA_INSTRUKCJA.md.
- Bez zmian: L1-07 na aparacie; etapy 3–4 sprawdzania (L1-04–L1-06) i poprawka po nich; stara wersja L1-01 i L1-02 na ChatGPT Sites; co jeszcze może dać serwer; ewentualne rozszerzenie D-056 na rodzinę; stałe wczytywanie klucza administratora SSH na Macu.

### Start następnej sesji
Nowa rozmowa w projekcie claude.ai (D-068). Claude w czacie czyta całą aktywną dokumentację. Następny cel: do decyzji właściciela; według programu w docs/12_PROGRAM_POZIOMU_1.md kolejna jest L1-09 „Robię prosty portret”.

## HANDOFF 01.11.2026 — L1-09 „Robię prosty portret”

### Wykonane
- Zakres (D-093), źródła z instrukcji Canon (docs/L1-09_ZRODLA_INSTRUKCJA.md), tekst i karta (D-094), sprawdzenie ze źródłami i poprawki (D-095), portret V01 z Higgsfield, wycinek oka i schemat V02 odebrane (D-096), wdrożenie w aplikacji, odbiór właściciela w lokalnym podglądzie, scalenie wip/l1-09 do main i wgranie na serwer (D-097).

### Uwagi
- Higgsfield: wytrenowana postać Ani to „Chic Urban Serenity”. Najlepszy wynik: Nano Banana Pro z elementem „Chic Urban Serenity-1” i zdjęciem twarzy Ani jako wzorcem (media 95da5ce1-f3ac-4bc0-81a7-f5046fdaf970), około 2 kredyty za obraz. Soul 2.0 dawał sztuczny wygląd.
- Claude w czacie nie otwiera obrazów z serwera Higgsfield; przegląd przez lekkie kopie w review/ (D-053).
- Portret i wycinek oka: production/l1-09/prepare_l1_09_v01.sh; oryginał lokalnie w production/l1-09/renders/. Schemat V02: proporcje z rachunku w karcie L1-09.
- Właściciel zgodził się na publiczny wizerunek Ani w materiałach kursu (D-094).

### Otwarte
- Audyt tylko do odczytu: porównanie każdej informacji z lekcji 1–8 z zapisanymi źródłami (prośba właściciela z 01.11.2026) — kiedy właściciel zdecyduje.
- Pełne potwierdzenie D-088: ikona kursu na iPhonie pokazuje lekcję 9 bez ponownego dodawania.
- iPhone Ani: Tailscale, przyjęcie zaproszenia (wygasa około 16.11.2026), VPN On Demand, ikona; test na iPhonie 17 Pro Max.
- L1-09 do sprawdzenia na aparacie: lista w docs/L1-09_ZRODLA_INSTRUKCJA.md.
- Bez zmian: L1-07 i L1-08 na aparacie; etapy 3–4 sprawdzania (L1-04–L1-06) i poprawka po nich; stara wersja L1-01 i L1-02 na ChatGPT Sites; co jeszcze może dać serwer; ewentualne rozszerzenie D-056 na rodzinę; stałe wczytywanie klucza administratora SSH na Macu.

### Start następnej sesji
Nowa rozmowa w projekcie claude.ai (D-068). Claude w czacie czyta całą aktywną dokumentację. Następny cel: do decyzji właściciela; według programu L1-10 „Zatrzymuję ruch na zdjęciu”, ewentualnie najpierw audyt źródeł lekcji 1–8.

## HANDOFF 01.11.2026 (uzupełnienie) — nagłówki
- Na prośbę właściciela: czytelniejsze nagłówki w spisie lekcji i na pierwszym ekranie lekcji (D-098); odebrane, scalone, na serwerze.
- Nowa karta w spisie lekcji (od L1-10) ma układ jak karty 01–09 po D-098.
- Start następnej sesji bez zmian: nowa rozmowa (D-068); L1-10 albo audyt źródeł lekcji 1–8 — do decyzji właściciela.

## HANDOFF 14.11.2026 — dostęp Ani (D-100)

### Wykonane
- iPhone Ani podłączony do kursu: Tailscale na jej własnym koncie, zaproszenie przyjęte, ikona kursu na ekranie początkowym, kurs działa (D-100).
- Wygasanie klucza wyłączone na iPhonie Ani i na hermes-vps-1.

### Uwagi
- Panel Tailscale i ekrany powitalne są po angielsku; właściciel nie zna angielskiego — przy pracy w panelu Claude w czacie tłumaczy każdy ekran po polsku i mówi dokładnie, w co stuknąć.
- W panelu właściciela przy hermes-vps-1 widać „Shared out +1” (udostępniony Ani).

### Otwarte
- L1-10: zakres zatwierdzony (D-099); dalsza praca czeka na zdjęcia V01 właściciela przy kranie (wariant A, prawdziwe zdjęcia aparatem Ani), w dzień, przy świetle z okna, z wyłączoną lampą.
- Pełne potwierdzenie D-088 na iPhonie Ani — przy wgraniu L1-10.
- Bez zmian: audyt źródeł lekcji 1–8; L1-07–L1-09 na aparacie; etapy 3–4 sprawdzania (L1-04–L1-06) i poprawka po nich; stara wersja L1-01 i L1-02 na ChatGPT Sites; co jeszcze może dać serwer; ewentualne rozszerzenie D-056 na rodzinę; stałe wczytywanie klucza administratora SSH na Macu.

### Start następnej sesji
Kontynuacja w projekcie claude.ai. Claude w czacie czyta całą aktywną dokumentację. Następny cel: sesja zdjęciowa L1-10 przy kranie (dzień).

## HANDOFF 17.12.2026 — L1-10

### Wykonane
- Tekst i materiały L1-10 „Zatrzymuję ruch na zdjęciu” (D-102), odsyłacze w lekcjach 4, 7, 8 i 9 (D-103), odbiór właściciela w lokalnym podglądzie, scalenie wip/l1-10 do main i wgranie na serwer (D-104).
- Poprawiony test app/tests/back-bar.cjs (tekst odsyłacza po D-103).

### Uwagi
- Nano Banana 3 działa w Higgsfield właściciela, 2 kredyty za obraz 4K. Najlepszy sposób na parę: najpierw jeden obraz, potem z niego wersja ze zmianą jednej rzeczy.
- Claude w czacie może oglądać obrazy z Higgsfield przez wbudowaną przeglądarkę na Macu, gdy aplikacja Claude jest otwarta.
- Podgląd lokalny musi działać także po zakończeniu odpowiedzi Mechanika, żeby właściciel mógł zrobić odbiór.

### Otwarte
- Sześć par zdjęć do L1-13 i próba zdjęcia idącej Ani do L1-11 w Nano Banana 3 — lista scen i limit kosztu czekają na zgodę właściciela. Lista scen: docs/26_SPIS_OBRAZKOW.md, sekcje L1-11 i L1-13.
- Zakres L1-11 (brama 1).
- L1-10 na aparacie: punkty 6, 11 i 12 z listy w docs/L1-10_ZRODLA_INSTRUKCJA.md.
- D-088: właściciel widzi lekcję 10 na swoim iPhonie (17.12.2026); zostaje sprawdzenie na iPhonie Ani.
- Audyt źródeł lekcji 1–8.
- Bez zmian z handoffu 14.11.2026: L1-07–L1-09 na aparacie; etapy 3–4 sprawdzania (L1-04–L1-06) i poprawka po nich; stara wersja L1-01 i L1-02 na ChatGPT Sites; co jeszcze może dać serwer; ewentualne rozszerzenie D-056 na rodzinę; stałe wczytywanie klucza administratora SSH na Macu.

### Start następnej sesji
Nowa rozmowa w projekcie claude.ai (D-068). Claude w czacie czyta całą aktywną dokumentację. Propozycja na start: zgoda na listę scen i zdjęcia do L1-13, zaczynając od pary „za ciemno”; potem zakres L1-11 (brama 1). Decyduje właściciel.

## HANDOFF 26.12.2026 — zdjęcia do L1-11 i L1-13, zakres L1-11

### Wykonane
- L1-13: sześć par zdjęć (D-105). L1-11: para z idącą Anią (D-106) i zakres (D-107).
- Źródła L1-11 przeczytane w instrukcji Canon PL i EN (docs/L1-11_ZRODLA_INSTRUKCJA.md).
- Para do L1-12 skopiowana z Higgsfield do review/l1-12/.
- D-088 potwierdzone na iPhonie Ani.

### Uwagi
- Aplikacja i serwer bez zmian; ostatnia opublikowana lekcja to L1-10.
- Claude w czacie może pobierać i oglądać obrazy z Higgsfield przez narzędzie Higgsfield (sandbox), także bez przeglądarki na Macu.
- Kwiat, piłka i idąca Ania: Higgsfield za pierwszym razem robił za słabą nieostrość. Skuteczne sposoby są w skryptach w production/l1-11/ i production/l1-13/.
- Skrypty sprawdzone tylko częściowo: gotowe zdjęcia powstały tymi samymi obliczeniami, ale uporządkowane wersje skryptów uruchomiono na obrazach zastępczych, nie na pełnych oryginałach. Oryginały 4K są w Higgsfield.
- Instrukcja podaje pomarańczowy kolor przy braku ostrości; na aparacie Ani był czerwony. Dlatego kolory przy SERVO sprawdzamy na aparacie przed napisaniem tekstu.
- Właściciel nie miał aparatu pod ręką 26.12.2026.

### Otwarte
- L1-11: 9 pytań do sprawdzenia na aparacie, potem tekst i karta (brama 2).
- L1-12: ponowna ocena pary z kubkiem. L1-13: zakres (brama 1).
- L1-10 na aparacie: punkty 6, 11 i 12.
- Bez zmian z handoffu 17.12.2026: audyt źródeł lekcji 1–8; L1-07–L1-09 na aparacie; etapy 3–4 sprawdzania (L1-04–L1-06) i poprawka po nich; stara wersja L1-01 i L1-02 na ChatGPT Sites; co jeszcze może dać serwer; ewentualne rozszerzenie D-056 na rodzinę; stałe wczytywanie klucza administratora SSH na Macu.

### Start następnej sesji
Nowa rozmowa w projekcie claude.ai (D-068). Claude w czacie czyta całą aktywną dokumentację. Jeśli aparat jest pod ręką: sprawdzenie L1-11, jedno pytanie naraz, przy okazji punkty z L1-10. Jeśli nie: propozycja — zakres L1-12 i ocena pary z kubkiem. Decyduje właściciel.
