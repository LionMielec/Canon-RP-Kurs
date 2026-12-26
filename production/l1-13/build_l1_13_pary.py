#!/usr/bin/env python3
"""Canon RP kurs — L1-13: sześć par „dobre zdjęcie / to samo z jednym błędem” (D-105).

Wejście: oryginały z Higgsfield (Nano Banana 3, 26.12.2026, 4992 × 3328, PNG),
zapisane w production/l1-13/renders/ (folder poza Git, D-078) pod nazwą
<początek numeru generacji>.png, np. b486a40f.png. Pełne numery: tabela PARY.

Wyjście (domyślnie review/l1-13/): 12 × JPEG 1200 × 800, jakość 85, profil sRGB.
Gotowe pliki są już w review/l1-13/; skrypt służy do odtworzenia albo poprawek.
Wynik może się minimalnie różnić od gotowych plików (inny program zmniejszający).

Wymaga: opencv-python, numpy, Pillow.
Uruchomienie z katalogu repozytorium:
  python3 production/l1-13/build_l1_13_pary.py [folder_wejściowy] [folder_wyjściowy]
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageCms

HERE = Path(__file__).resolve().parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "renders"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE.parents[1] / "review" / "l1-13"
W, H = 1200, 800

PARY = {
    "para1-za-ciemno": ("b486a40f-8665-4eac-87ba-49f64ce2bd83", None),
    "para2-za-jasno": ("ba969567-a04c-462c-b7ec-41867adc70a2", None),
    "para3-ostrosc": ("b7b33edf-f12f-404c-8002-4615243844b8", "e8c84736-0f9b-4c0e-b61c-6c2e2b510b56"),
    "para4-aparat-drgnal": ("2216d44f-04b5-427f-b386-135287436cfc", None),
    # drugi obraz: ten sam stół bez piłki
    "para5-ruch-przedmiotu": ("a5318a65-2970-4de2-a3ca-44d3ef9c18e7", "c0c639fc-8ca5-4083-b605-8f51b51a1f94"),
    "para6-tlo": ("53f4c00d-b6e2-4307-b88c-783284d8309f", "2e4f475a-443d-4f1a-a232-e1c31c0e1d3f"),
}


def load(gen):
    """Obraz 1200 × 800, BGR, 8 bitów."""
    im = Image.open(SRC / f"{gen[:8]}.png").convert("RGB").resize((W, H), Image.LANCZOS)
    return np.asarray(im)[..., ::-1].copy()


def lin(a):
    """sRGB → światło liniowe."""
    x = a.astype(np.float32) / 255
    return np.where(x <= .04045, x / 12.92, ((x + .055) / 1.055) ** 2.4).astype(np.float32)


def srgb(l):
    """Światło liniowe → sRGB, 8 bitów."""
    l = np.clip(l, 0, 1)
    o = np.where(l <= .0031308, l * 12.92, 1.055 * np.maximum(l, 1e-9) ** (1 / 2.4) - .055)
    return (o * 255 + .5).astype(np.uint8)


def za_ciemno(good, _):
    return srgb(lin(good) / 4)          # cztery razy mniej światła


def za_jasno(good, _):
    return srgb(lin(good) * 2.5)        # jasne miejsca obcięte do bieli


def ostrosc(_, bad):
    """Kwiat nieostry; wygładzone płatki, które na obrazie zostały za ostre."""
    l = lin(bad)
    m = np.zeros((H, W), np.float32)
    cv2.ellipse(m, (502, 262), (36, 84), 8, 0, 360, 1, -1)
    cv2.circle(m, (457, 332), 20, 1, -1)
    m = cv2.GaussianBlur(m, (0, 0), 9)[..., None]
    return srgb(l * (1 - m) + cv2.GaussianBlur(l, (0, 0), 11) * m)


def aparat_drgnal(good, _):
    """Cały kadr rozmazany wzdłuż krótkiego, lekko zakrzywionego toru (około 18 px)."""
    n = 41
    k = np.zeros((n, n), np.float32)
    for t in np.linspace(-1, 1, 800):
        x, y = n // 2 + 9 * t, n // 2 + 4 * t + 2.0 * (t * t - .33)
        i, j = int(x), int(y)
        a, b = x - i, y - j
        k[j, i] += (1 - a) * (1 - b)
        k[j, i + 1] += a * (1 - b)
        k[j + 1, i] += (1 - a) * b
        k[j + 1, i + 1] += a * b
    return srgb(cv2.filter2D(lin(good), -1, k / k.sum(), borderType=cv2.BORDER_REFLECT))


def ruch_przedmiotu(good, table):
    """Rozmazana tylko piłka i jej cień; smuga 61 px w poziomie."""
    g, p = lin(good), lin(table)
    cx, cy, r, d = 599.5, 404.5, 110.2, 61
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dist = np.hypot(xx - cx, yy - cy)
    a = np.clip(r + .5 - dist, 0, 1)[..., None].astype(np.float32)
    k = np.ones((1, d), np.float32) / d

    def blur(z):
        return cv2.filter2D(z.astype(np.float32), -1, k, borderType=cv2.BORDER_REPLICATE)

    ab, cb = blur(a)[..., None], blur(g * a)
    ratio = np.clip(g / np.maximum(p, 1e-3), 0, 1).mean(2)
    roi = (xx > cx - r - 90) & (xx < cx + 260) & (yy > cy + 20) & (yy < cy + r + 45)
    w = ((dist >= r + 3) & roi).astype(np.float32)
    rb = blur(ratio * w) / np.maximum(blur(w), 1e-3)
    rb[blur(w) < .02] = 1
    rb = cv2.GaussianBlur(rb, (0, 0), 2)
    m = cv2.GaussianBlur(roi.astype(np.float32), (0, 0), 10)
    inside = p * (1 + (rb - 1) * m)[..., None]
    near = ((np.abs(xx - cx) < r + d / 2 + 45) & (np.abs(yy - cy) < r + 30)).astype(np.float32)
    near = cv2.GaussianBlur(near, (0, 0), 10)[..., None]
    return srgb(cb + (g * (1 - near) + inside * near) * (1 - ab))


BLEDY = {
    "para1-za-ciemno": za_ciemno,
    "para2-za-jasno": za_jasno,
    "para3-ostrosc": ostrosc,
    "para4-aparat-drgnal": aparat_drgnal,
    "para5-ruch-przedmiotu": ruch_przedmiotu,
    "para6-tlo": lambda _, bad: bad,
}


def save(bgr, name):
    icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
    Image.fromarray(bgr[..., ::-1].copy()).save(OUT / name, quality=85, icc_profile=icc)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for nazwa, (dobre, drugi) in PARY.items():
        g = load(dobre)
        b = load(drugi) if drugi else None
        save(g, f"l1-13-{nazwa}-dobre.jpg")
        save(BLEDY[nazwa](g, b), f"l1-13-{nazwa}-blad.jpg")
        print("gotowe:", nazwa)
