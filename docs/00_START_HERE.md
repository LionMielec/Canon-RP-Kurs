# Zacznij tutaj

**Stan 26.12.2026:** projekt pracuje w nowym układzie (D-047). Paweł podejmuje decyzje końcowe, Claude w czacie (projekt claude.ai) jest architektem i audytorem, Claude Code implementuje. Dokumentacja i kod aplikacji są w jednym repozytorium; kod w `app/dist/`.

## Najpierw przeczytaj
1. [14 — najnowszy handoff](14_PRZEKAZANIE_SESJI.md) — aktualny stan jest na końcu pliku
2. [09 — decyzje](09_DECISIONS.md) — najnowsze wpisy na końcu
3. [10 — zadania](10_TODO.md)
4. [15 — standard produkcji lekcji](15_STANDARD_PRODUKCJI_LEKCJI.md)
5. [16 — manifest assetów](16_ASSET_MANIFEST.md)
6. [12 — program Poziomu 1](12_PROGRAM_POZIOMU_1.md)

Zasady pracy agenta kodującego: `AGENTS.md`, `CLAUDE.md` i skill `.claude/skills/canon-rp-precision/SKILL.md`.

Zasady pracy Claude w czacie: [23 — zasady Claude w czacie](23_ZASADY_CLAUDE_W_CZACIE.md).

Claude w czacie na starcie sesji czyta całą dokumentację (D-061).

Dokumenty historyczne są w `docs/archiwum/` (D-068).

## Stan lekcji
- L1-01–L1-06 — odebrane przez właściciela w aplikacji (L1-01–L1-05: 03.10.2026, D-070; L1-06: 06.10.2026, D-077); w `main`. Stara wersja L1-01 i L1-02 opublikowana na ChatGPT Sites.
- L1-07 — odebrana w aplikacji 22.10.2026 (D-086); w `main` i na serwerze.
- L1-08 — odebrana w aplikacji 30.10.2026 (D-092); w main i na serwerze.
- L1-09 — odebrana w aplikacji 01.11.2026 (D-097); w main i na serwerze.
- L1-04–L1-09 — czekają na sprawdzenie na aparacie Ani.
- Hosting gotowy (D-082), odświeżanie na iPhonie naprawione (D-088); iPhone Ani podłączony 14.11.2026 (D-100); etapy 3–4 sprawdzania na aparacie, gdy aparat będzie dostępny.
- L1-10 — odebrana w aplikacji 17.12.2026 (D-104); w main i na serwerze; czeka na sprawdzenie na aparacie (punkty 6, 11 i 12).
- L1-11 — zakres zatwierdzony 26.12.2026 (D-107), para zdjęć gotowa (D-106); tekst czeka na sprawdzenie na aparacie Ani.
- L1-12–L1-14 — program roboczy, analizowany kolejno; zdjęcia do L1-13 gotowe (D-105).

## Zasady, których nie otwieramy ponownie
- obecna ikona, kolorystyka i kierunek wizualny zostają,
- agent kodujący implementuje zatwierdzoną treść; nie wymyśla własnej,
- brakujących materiałów nie zastępujemy domysłem; generowane sceny tylko na warunkach D-050, nigdy sprzęt Ani ani ekrany menu (wyjątek: trzymanie aparatu w lekcji 1, D-071),
- Ania nie produkuje materiałów, na których dopiero ma się uczyć,
- źródłowe zdjęcia aparatu i menu są lokalnie w `materials/camera-source-pack-2026-09-24/`,
- każda informacja w kursie ma sprawdzone, autentyczne źródło, niewidoczne dla Ani (D-048),
- tekst dla Ani nie brzmi jak instrukcja obsługi (D-062),
- kurs jest dostępny wyłącznie w prywatnej sieci Tailscale (D-082).
