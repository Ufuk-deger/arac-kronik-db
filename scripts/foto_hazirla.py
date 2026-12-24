#!/usr/bin/env python3
"""İzinli bir araç fotoğrafını 'akış' temasına hazırlar: arka planı siler, derinlik haritası çıkarır, plakayı kapatır.

Kullanım: python3 scripts/foto_hazirla.py foto.jpg cikti_klasoru [--plaka x1,y1,x2,y2,x3,y3,x4,y4] [--yalniz-kesim]
Çıktı: arac.png (saydam zemin), derinlik.png (açık = yakın), arac.json (boyut). --plaka köşeleri arac.png üstünde 0..1 arasıdır.
Modeller ilk çalıştırmada GitHub yayınlarından iner: BiRefNet (MIT), MiDaS 2.1 (MIT).
"""
import argparse
import json
import sys
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

KOK = Path(__file__).resolve().parent.parent
AG = KOK / ".tema_modelleri"
AGLAR = {"kesim": "https://github.com/danielgatis/rembg/releases/download/v0.0.0/BiRefNet-general-bb_swin_v1_tiny-epoch_232.onnx",
         "derinlik": "https://github.com/isl-org/MiDaS/releases/download/v2_1/model-f6b98070.onnx"}
ORT, SAPMA = np.array([.485, .456, .406], np.float32), np.array([.229, .224, .225], np.float32)
EN = 1800


def ag_calistir(ad, resim, boy):
    import onnxruntime as ort
    yol = AG / Path(AGLAR[ad]).name
    if not yol.exists():
        AG.mkdir(exist_ok=True)
        gecici = yol.with_suffix(".indir")
        urllib.request.urlretrieve(AGLAR[ad], gecici)
        gecici.rename(yol)
    s = ort.InferenceSession(str(yol), providers=["CPUExecutionProvider"])
    x = (np.asarray(resim.convert("RGB").resize((boy, boy), Image.LANCZOS), np.float32) / 255 - ORT) / SAPMA
    return np.squeeze(s.run(None, {s.get_inputs()[0].name: x.transpose(2, 0, 1)[None]})[0])


def bulanik(a, r):
    """Kenarı koruyan süzgecin kutu ortalaması."""
    k = np.cumsum(np.cumsum(np.pad(a, ((r + 1, r), (r + 1, r)), mode="edge"), 0), 1)
    n = 2 * r + 1
    return (k[n:, n:] - k[:-n, n:] - k[n:, :-n] + k[:-n, :-n]) / (n * n)


def keskinlestir(kilavuz, m, r=8, e=1e-4):
    """Kaba maskeyi fotoğrafın kendi kenarlarına oturtur (guided filter)."""
    ko, mo = bulanik(kilavuz, r), bulanik(m, r)
    a = (bulanik(kilavuz * m, r) - ko * mo) / (bulanik(kilavuz * kilavuz, r) - ko * ko + e)
    return np.clip(bulanik(a, r) * kilavuz + bulanik(mo - a * ko, r), 0, 1)


def kenar_rengi(rgb, m, tur=6):
    """Kenar piksellerindeki arka plan rengini, içerideki araç rengiyle değiştirir."""
    ic = (m > .97).astype(np.float64)
    top, ag = rgb * ic[..., None], ic.copy()
    for r in [2] * tur:
        b = bulanik(ag, r)
        yeni = np.stack([bulanik(top[..., k], r) for k in range(3)], -1)
        bos = (ag < .5) & (b > .02)
        top[bos] = yeni[bos] / b[bos][:, None]
        ag[bos] = 1
    return np.where((ic[..., None] < .5) & (ag[..., None] > .5), top, rgb)


def hazirla(foto, cikti, plaka=None, derinlik=True):
    cikti = Path(cikti)
    cikti.mkdir(parents=True, exist_ok=True)
    im = Image.open(foto).convert("RGB")
    kaba = ag_calistir("kesim", im, 1024)
    kaba = 1 / (1 + np.exp(-kaba)) if kaba.min() < -.01 or kaba.max() > 1.01 else kaba
    ys, xs = np.where(kaba > .5)
    if len(xs) < 5000:
        sys.exit("Araç bulunamadı")
    W, H, p = im.width / 1024, im.height / 1024, 14
    kutu = [max(0, int((xs.min() - p) * W)), max(0, int((ys.min() - p) * H)), min(im.width, int((xs.max() + p) * W)), min(im.height, int((ys.max() + p) * H))]
    # ikinci geçiş: araca kırpılmış karede kenarlar daha ince çıkar
    im = im.crop(kutu)
    im = im.resize((EN, round(EN * im.height / im.width)), Image.LANCZOS)
    ham = ag_calistir("kesim", im, 1024)
    ham = 1 / (1 + np.exp(-ham)) if ham.min() < -.01 or ham.max() > 1.01 else ham
    m = np.asarray(Image.fromarray((ham * 255).astype(np.uint8)).resize(im.size, Image.BICUBIC), np.float64) / 255
    rgb = np.asarray(im, np.float64) / 255
    m = np.clip((keskinlestir(rgb.mean(-1), m) - .12) / .76, 0, 1)
    m = np.where(ana_parca(m > .3), m, 0)
    m = np.clip((np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8)), np.float64) / 255), 0, 1)
    rgb = kenar_rengi(rgb, m)
    a = Image.fromarray((np.dstack([np.clip(rgb, 0, 1), m]) * 255).astype(np.uint8), "RGBA")
    if plaka:
        plaka_kapat(a, plaka)
    a.save(cikti / "arac.png")
    if not derinlik:
        kutu = a.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox()
        a.crop(kutu).save(cikti / "arac.webp", quality=95, method=6)
        return a
    d = ag_calistir("derinlik", im, 384)
    dm = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize((384, 384)), np.float64) / 255
    lo, hi = np.percentile(d[dm > .9], [1, 99])
    d = np.clip((d - lo) / (hi - lo), 0, 1)
    # araç dışına içerideki derinliği yay: kenarda uçurum olmasın
    ic, t = (dm > .9).astype(np.float64), d * (dm > .9)
    for r in (2, 4, 8, 16, 32, 64):
        b = bulanik(ic, r)
        bos = (ic < .5) & (b > .01)
        t[bos] = (bulanik(t, r) / np.maximum(b, 1e-9))[bos]
        ic[bos] = 1
    d = bulanik(t, 3)
    Image.fromarray((np.clip(d, 0, 1) * 255).astype(np.uint8)).resize((512, 512), Image.BICUBIC).save(cikti / "derinlik.png")
    (cikti / "arac.json").write_text(json.dumps({"en": a.width, "boy": a.height}))
    return a


def ana_parca(b):
    """Karenin ortasındaki en büyük bağlı parça (yandaki başka araçlar, direkler atılır)."""
    k = Image.fromarray((b * 255).astype(np.uint8)).resize((256, 256), Image.BILINEAR).point(lambda v: 255 if v > 90 else 0)
    en, sec = 0, None
    d, no = np.array(k), 1
    while (d == 255).any() and no < 60:
        y, x = np.argwhere(d == 255)[0]
        k = Image.fromarray(d).copy()
        ImageDraw.floodfill(k, (int(x), int(y)), no)
        d = np.array(k)
        if (d == no).sum() > en:
            en, sec = (d == no).sum(), no
        no += 1
    m = Image.fromarray(((d == sec) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))
    return np.array(m.resize((b.shape[1], b.shape[0]), Image.BILINEAR)) > 60


def plaka_kapat(a, k):
    """Plakayı düz levhaya çevirir; gerçek kişilerin plakası videoda görünmesin."""
    n = [(k[i] * a.width, k[i + 1] * a.height) for i in range(0, 8, 2)]
    kat = Image.new("L", (a.width * 2, a.height * 2))
    ImageDraw.Draw(kat).polygon([(x * 2, y * 2) for x, y in n], fill=255)
    a.paste((236, 238, 242, 255), (0, 0), kat.resize(a.size, Image.LANCZOS))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("foto")
    ap.add_argument("cikti")
    ap.add_argument("--plaka", help="dört köşe, 0..1")
    ap.add_argument("--yalniz-kesim", action="store_true", help="derinlik haritası çıkarma; araca kırpılmış saydam arac.webp yaz (scripts/ikilem.py için)")
    a = ap.parse_args()
    s = hazirla(a.foto, a.cikti, [float(x) for x in a.plaka.split(",")] if a.plaka else None, not a.yalniz_kesim)
    print("hazır:", a.cikti, s.size)
