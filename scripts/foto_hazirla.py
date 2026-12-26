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
from PIL import Image, ImageDraw, ImageFilter, ImageFont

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


def hazirla(foto, cikti, plaka=None):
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


def kes(foto, cikti, plaka=None, yazi="", sil=(), cam=(), parla=(), karart=(), parlat=True):
    """Aracı fotoğrafın kendi çözünürlüğünde, keskin kenarla keser: saydam arac.webp. Noktalar fotoğrafın pikselidir.

    Maske maske.png olarak saklanır; plaka, sil ve cam denemeleri ağı yeniden çalıştırmaz.
    """
    cikti = Path(cikti)
    cikti.mkdir(parents=True, exist_ok=True)
    im, mf = Image.open(foto).convert("RGB"), cikti / "maske.png"
    if not mf.exists():
        sig = lambda x: 1 / (1 + np.exp(-x)) if x.min() < -.01 or x.max() > 1.01 else x  # noqa: E731
        kaba = sig(ag_calistir("kesim", im, 1024))
        ys, xs = np.where(kaba > .5)
        if len(xs) < 5000:
            sys.exit("Araç bulunamadı")
        W, H, p = im.width / 1024, im.height / 1024, 14
        k = [max(0, int((xs.min() - p) * W)), max(0, int((ys.min() - p) * H)), min(im.width, int((xs.max() + p) * W)), min(im.height, int((ys.max() + p) * H))]
        par = im.crop(k)
        m = np.asarray(Image.fromarray((sig(ag_calistir("kesim", par, 1024)) * 255).astype(np.uint8)).resize(par.size, Image.BICUBIC), np.float64) / 255
        m = np.clip((keskinlestir(np.asarray(par, np.float64).mean(-1) / 255, m) - .12) / .76, 0, 1)
        tam = Image.new("L", im.size)
        tam.paste(Image.fromarray((np.where(ana_parca(m > .3), m, 0) * 255).astype(np.uint8)), k[:2])
        tam.save(mf)
    mk = Image.open(mf).convert("L").point(lambda v: 255 if v > 127 else 0)
    for c in sil:
        ImageDraw.Draw(mk).polygon(c, fill=0)
    m = np.clip((np.asarray(mk.filter(ImageFilter.GaussianBlur(2.2)), np.float64) / 255 - .5) / .34, 0, 1)   # bir piksel içeriden, basamaksız
    rgb = np.asarray(im, np.float64) / 255
    for c in parla:
        rgb = parlama_sil(rgb, c)
    for c in cam:
        rgb = zar(rgb, c)
    for c in karart:   # vitrin içi, camın arkasındaki kişi: koyu cam
        k = np.asarray(cokgen_maske(rgb, c).filter(ImageFilter.GaussianBlur(1.2)), np.float64)[..., None] / 255
        rgb = rgb * (1 - k) + k * (rgb * .3 + np.array([.03, .05, .1]))
    ic = np.asarray(mk.filter(ImageFilter.MinFilter(7)), np.float64) / 255
    if parlat:
        rgb = isik_ac(rgb, ic > .5)
    a = Image.fromarray((np.dstack([np.clip(kenar_rengi(rgb, ic), 0, 1), m]) * 255).astype(np.uint8), "RGBA")
    if plaka:
        plaka_tak(a, plaka, yazi)
    a = a.crop(a.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox())
    a.save(cikti / "arac.webp", quality=95, method=6)
    return a


def isik_ac(rgb, m, beyaz=.95, orta=.56):
    """Aracı koyu zeminde canlı gösterir: en açık yerleri beyaza çeker, orta tonları açar, siyahları korur. İyi ışıklı fotoğraf neredeyse değişmez"""
    y = lambda q: q @ np.array([.2126, .7152, .0722])  # noqa: E731
    rgb = np.clip(rgb, 0, 1)
    k = np.clip(beyaz / np.percentile(y(rgb)[m], 98.5), 1, 1.7)
    a = rgb * k
    a = np.where(a > .85, .85 + .15 * np.tanh((a - .85) / .15), a)   # açık yerler patlamasın
    boya = np.median(y(a)[m & (y(a) > .18)])   # lastik ve cam sayılmaz
    a = a ** np.clip(np.log(orta) / np.log(boya), .72, 1)
    g = y(a)[..., None]
    s = g + .10 * (g - .5) * 4 * g * (1 - g)   # hafif karşıtlık
    return np.clip(s + (a - g) * (1.12 if k > 1.1 else 1.0), 0, 1)


def cokgen_maske(rgb, cokgen):
    k = Image.new("L", rgb.shape[1::-1])
    ImageDraw.Draw(k).polygon(cokgen, fill=255)
    return k


def parlama_sil(rgb, cokgen, en=17):
    """Çokgenin içindeki ince parlak izleri (kaputa yansıyan yazı, vitrin camının ek yeri) siler, alttaki gölgelenme kalır"""
    k = Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8))
    a = np.asarray(k.filter(ImageFilter.MinFilter(en)).filter(ImageFilter.MaxFilter(en)).filter(ImageFilter.GaussianBlur(5)), np.float64) / 255
    y = np.asarray(cokgen_maske(rgb, cokgen).filter(ImageFilter.GaussianBlur(4)), np.float64)[..., None] / 255
    return rgb * (1 - y) + a * y


def zar(rgb, cokgen):
    """Çokgenin içini çevresindeki renklerin yumuşak geçişiyle doldurur (camdaki kâğıt, etiket)"""
    k = cokgen_maske(rgb, cokgen)
    x0, y0, x1, y1 = k.getbbox()
    d = np.s_[y0 - 4:y1 + 4, x0 - 4:x1 + 4]
    m, p = np.asarray(k)[d] > 0, rgb[d].copy()
    p[m] = p[~m].mean(0)
    for _ in range(4000):
        o = (np.roll(p, 1, 0) + np.roll(p, -1, 0) + np.roll(p, 1, 1) + np.roll(p, -1, 1)) / 4
        p[m] = o[m]
    rgb = rgb.copy()
    y = np.asarray(k.filter(ImageFilter.GaussianBlur(1.5)), np.float64)[d][..., None] / 255
    rgb[d] = np.where(m[..., None], p, rgb[d] * (1 - y) + p * y)
    return rgb


def plaka_tak(a, kose, yazi):
    """Gerçek plakanın yerine (sol üstten saat yönünde dört köşe) çerçeveli, üstünde site adı olan levha koyar"""
    W, H = 1040, 230
    p = Image.new("RGBA", (W, H), "#14161b")
    d = ImageDraw.Draw(p)
    d.rounded_rectangle((16, 16, W - 17, H - 17), 18, fill="#f3f5f8")
    f = ImageFont.truetype(str(KOK / "scripts" / "arac" / "yazi" / "archivo-700.ttf"), 150)
    if yazi:
        d.text((W / 2, H / 2 - 4), yazi, font=f, fill="#0b2f9c", anchor="mm")
    A, B = [], []
    for (x, y), (u, v) in zip(kose, ((0, 0), (W, 0), (W, H), (0, H))):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        B += [u, v]
    k = 3   # kenarlar basamaklanmasın diye büyük çizilip küçültülür
    x0, y0, x1, y1 = min(q[0] for q in kose) - 2, min(q[1] for q in kose) - 2, max(q[0] for q in kose) + 2, max(q[1] for q in kose) + 2
    h = np.append(np.linalg.solve(np.array(A, float), np.array(B, float)), 1).reshape(3, 3) @ np.array([[1 / k, 0, x0], [0, 1 / k, y0], [0, 0, 1]])
    h /= h[2, 2]
    kat = p.transform(((x1 - x0) * k, (y1 - y0) * k), Image.PERSPECTIVE, h.ravel()[:8], Image.BICUBIC).resize((x1 - x0, y1 - y0), Image.LANCZOS)
    al = a.getchannel("A")
    a.alpha_composite(kat, (x0, y0))
    a.putalpha(al)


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
    ap.add_argument("--yalniz-kesim", action="store_true", help="derinlik haritası çıkarma; keskin kenarlı saydam arac.webp yaz (scripts/ikilem.py için). Bu kipte noktalar fotoğrafın pikselidir")
    ap.add_argument("--plaka-yazi", default="", help="--yalniz-kesim: yeni plakanın üstündeki yazı")
    ap.add_argument("--sil", action="append", default=[], help="--yalniz-kesim: saydam yapılacak çokgen, x1,y1,x2,y2,...")
    ap.add_argument("--cam", action="append", default=[], help="--yalniz-kesim: çevresindeki renkle doldurulacak çokgen (camdaki kâğıt)")
    ap.add_argument("--parlama", action="append", default=[], help="--yalniz-kesim: ince parlak yansımaları silinecek çokgen")
    ap.add_argument("--karart", action="append", default=[], help="--yalniz-kesim: koyu cama çevrilecek çokgen (arkasında kişi, vitrin görünen cam)")
    ap.add_argument("--parlatma-yok", action="store_true", help="--yalniz-kesim: ışığı olduğu gibi bırak (normalde araç otomatik parlatılır)")
    a = ap.parse_args()
    n = lambda q: [(int(x), int(y)) for x, y in zip(q.split(",")[::2], q.split(",")[1::2])]  # noqa: E731
    if a.yalniz_kesim:
        s = kes(a.foto, a.cikti, n(a.plaka) if a.plaka else None, a.plaka_yazi, [n(q) for q in a.sil], [n(q) for q in a.cam], [n(q) for q in a.parlama], [n(q) for q in a.karart], not a.parlatma_yok)
    else:
        s = hazirla(a.foto, a.cikti, [float(x) for x in a.plaka.split(",")] if a.plaka else None)
    print("hazır:", a.cikti, s.size)
