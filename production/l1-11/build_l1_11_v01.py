#!/usr/bin/env python3
"""Canon RP kurs — L1-11-V01: idąca Ania, ostrość na twarzy / ostrość została z tyłu (D-106).

Wejście: oryginały z Higgsfield (Nano Banana 3, 26.12.2026, 4992 × 3328, PNG),
zapisane w production/l1-11/renders/ (folder poza Git, D-078) jako:
  3df621e2.png — Ania ostra (generacja 3df621e2-3d28-4bfe-b328-fd1571eb82b4)
  63c1982f.png — ta sama scena, tło ostre; tylko do wycięcia sylwetki
                 (generacja 63c1982f-9066-4ee0-9aba-40ea59cb4f03)
  81d46a02.png — ta sama alejka bez Ani, ostra
                 (generacja 81d46a02-c55a-47ed-85bb-0acb0bd086ef)

Wyjście (domyślnie review/l1-11/): 4 × JPEG 1200 × 800, jakość 85, profil sRGB:
pełne kadry i powiększenia twarzy z tego samego miejsca obu obrazów.
Gotowe pliki są już w review/l1-11/; skrypt służy do odtworzenia albo poprawek.
Wynik może się minimalnie różnić od gotowych plików (inny program zmniejszający).

Wymaga: opencv-python, numpy, Pillow.
Uruchomienie z katalogu repozytorium:
  python3 production/l1-11/build_l1_11_v01.py [folder_wejściowy] [folder_wyjściowy]
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageCms

HERE = Path(__file__).resolve().parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "renders"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE.parents[1] / "review" / "l1-11"
W, H = 2400, 1600
NIEOSTROSC_ANI = 17      # średnica krążka nieostrości w pikselach przy szerokości 2400
NIEOSTROSC_DRZEW = 5
TWARZ = (840, 220, 1560, 700)


def load(name):
    im = Image.open(SRC / f"{name}.png").convert("RGB").resize((W, H), Image.LANCZOS)
    return np.asarray(im)[..., ::-1].copy()


def lin(a):
    x = a.astype(np.float32) / 255
    return np.where(x <= .04045, x / 12.92, ((x + .055) / 1.055) ** 2.4).astype(np.float32)


def srgb(l):
    l = np.clip(l, 0, 1)
    o = np.where(l <= .0031308, l * 12.92, 1.055 * np.maximum(l, 1e-9) ** (1 / 2.4) - .055)
    return (o * 255 + .5).astype(np.uint8)


def defocus(z, d):
    n = (int(np.ceil(d)) | 1) + 2
    y, x = np.mgrid[:n, :n] - n // 2
    k = np.clip(d / 2 + .5 - np.hypot(x, y), 0, 1).astype(np.float32)
    return cv2.filter2D(z.astype(np.float32), -1, k / k.sum(), borderType=cv2.BORDER_REPLICATE)


def sylwetka(good, scene, empty):
    """Maska Ani: różnica między sceną z Anią i bez niej, dokładniej przez GrabCut."""
    d = cv2.GaussianBlur(np.abs(scene.astype(np.float32) - empty).max(2), (0, 0), 2)
    box = np.zeros(d.shape, bool)
    box[270:, 860:1560] = True
    gc = np.full(d.shape, cv2.GC_BGD, np.uint8)
    gc[box] = cv2.GC_PR_BGD
    gc[box & (d > 22)] = cv2.GC_PR_FGD
    gc[box & (d > 60)] = cv2.GC_FGD
    cv2.grabCut(good, gc, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
    m = ((gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    _, lab, st, _ = cv2.connectedComponentsWithStats(m)
    m = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(1 - m)
    for i in range(1, n):
        if st[i, 4] < 1500:
            m[lab == i] = 1
    return cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.5)


def wyrownaj_kolor(g, p, a):
    """Kolor i jasność pustej alejki dopasowane do dobrego zdjęcia."""
    w = 1 - cv2.dilate(a, np.ones((41, 41)))

    def low(z):
        s = cv2.resize(z, (600, 400), interpolation=cv2.INTER_AREA)
        return cv2.resize(cv2.GaussianBlur(s, (0, 0), 12), (W, H))

    lw = low(w)
    ww = lw[..., None] + 1e-3
    gain = np.clip((low(g * w[..., None]) / ww + 2e-3) / (low(p * w[..., None]) / ww + 2e-3), .5, 2)
    trust = np.clip(lw * 3, 0, 1)[..., None]
    mid = np.array([np.median(gain[..., k][w > .5]) for k in range(3)], np.float32)
    return p * (gain * trust + mid * (1 - trust)).astype(np.float32)


def save(bgr, nazwa):
    icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
    im = Image.fromarray(bgr[..., ::-1].copy())
    im.resize((1200, 800), Image.LANCZOS).save(OUT / f"{nazwa}.jpg", quality=85, icc_profile=icc)
    im.crop(TWARZ).resize((1200, 800), Image.LANCZOS).save(OUT / f"{nazwa}-twarz.jpg", quality=85, icc_profile=icc)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    good, scene, empty = load("3df621e2"), load("63c1982f"), load("81d46a02")
    a = sylwetka(good, scene, empty)
    g = lin(good)
    bg = wyrownaj_kolor(g, lin(empty), a)
    t = np.clip((760 - np.arange(H)[:, None]) / 60, 0, 1).astype(np.float32) * np.ones((1, W), np.float32)
    t = t[..., None]
    bg = bg * (1 - t) + defocus(bg, NIEOSTROSC_DRZEW) * t
    aa = defocus(a, NIEOSTROSC_ANI)[..., None]
    save(good, "l1-11-idaca-dobre")
    save(srgb(defocus(g * a[..., None], NIEOSTROSC_ANI) + bg * (1 - aa)), "l1-11-idaca-blad")
    print("gotowe: L1-11-V01")
