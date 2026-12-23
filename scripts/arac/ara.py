"""Çizilmeyen ara kareler: iki yandaki çizilmiş kareden optik akışla hesaplanır (yalnız kaymanın birkaç piksel olduğu yerlerde kullanılır)."""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

ZEMIN = np.array([245, 92, 28], np.float32)   # videonun mavisi (BGR); akış saydam yerlerde de kararlı olsun diye


def oku(y):
    a = cv2.imread(str(y), cv2.IMREAD_UNCHANGED).astype(np.float32)
    a[..., :3] *= a[..., 3:] / 255
    g = a[..., :3] + ZEMIN * (1 - a[..., 3:] / 255)
    return a, cv2.cvtColor(np.clip(g, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY)


def yaz(y, a):
    al = np.clip(a[..., 3:], 0, 255)
    q = np.concatenate([np.where(al > .5, a[..., :3] * 255 / np.maximum(al, .5), 0), al], 2)
    g = y.with_name("y" + y.name)
    cv2.imwrite(str(g), np.clip(q + .5, 0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 1])
    g.rename(y)


def doldur(klasor):
    """Anahtar kareleri hazır olan her aralığı doldurur; yazdığı kare sayısını döndürür"""
    klasor = Path(klasor)
    a = json.loads((klasor / "film.json").read_text(encoding="utf-8"))["anahtar"]
    ad = lambda i: klasor / f"{i:05d}.png"  # noqa: E731
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    say = 0
    for i, j in zip(a, a[1:]):
        eksik = [f for f in range(i + 1, j) if not ad(f).exists()]
        if not eksik or not (ad(i).exists() and ad(j).exists()):
            continue
        (A, ga), (B, gb) = oku(ad(i)), oku(ad(j))
        F, G = dis.calc(ga, gb, None), dis.calc(gb, ga, None)
        X = np.stack(np.meshgrid(np.arange(ga.shape[1]), np.arange(ga.shape[0])), 2).astype(np.float32)
        for f in eksik:
            t = (f - i) / (j - i)
            u, v = -(1 - t) * t * F + t * t * G, (1 - t) ** 2 * F - t * (1 - t) * G
            p, q = (cv2.remap(r, X + w, None, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) for r, w in ((A, u), (B, v)))
            yaz(ad(f), (1 - t) * p + t * q)
            say += 1
    return say


if __name__ == "__main__":
    print(doldur(sys.argv[1]), "ara kare")
