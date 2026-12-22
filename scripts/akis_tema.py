#!/usr/bin/env python3
"""Kısa videoların 'akış' teması: tek kesintisiz 3B çekim. Kareler scripts/tema/ içindeki sayfada (three.js, Chromium) çizilir.

Kurulum: cd scripts/tema && npm install. Araba modeli ilk çalıştırmada .tema_modelleri/ altına iner.
Model: "Car Concept", Eric Chadwick / Darmstadt Graphics Group, CC BY 4.0. Kapanış ekranındaki atıf satırı lisans gereğidir, kaldırmayın.
"""
import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
TEMA = KOK / "scripts" / "tema"
ARABA = KOK / ".tema_modelleri" / "CarConcept.glb"
ARABA_ADRES = "https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/CarConcept/glTF-Binary/CarConcept.glb"
ATIF = "3B araç temsilîdir. Model: Car Concept, Eric Chadwick / DGG, CC BY 4.0"
FOTO = KOK / "data" / "video_foto"
GOVDE = KOK / "data" / "video_govde"
KARE = 30
# Girişte katmanların yerine oturma sırası (0..1); görüntü (akis.js) ve sesler aynı zamanları kullanır
MONTAJ = {"bas": 0.6, "yay": 0.7, "sure": 0.44,
          "sira": {"teker": 0, "etek": 0.1, "sasi": 0.14, "taban": 0.2, "motor": 0.3, "koltuk": 0.38, "gosterge": 0.44, "kafes": 0.5, "kapiL": 0.58,
                   "kapiR": 0.63, "kaput": 0.72, "arka": 0.78, "direk": 0.86, "oncam": 0.92, "tavan": 1}}

# İlk uyan desen kazanır; desenler sorunun ekrandaki başlığında aranır
PARCA_DESEN = [("su", r"kabin\w* su|su gir"), ("pompa", r"egr soğutucu"), ("vites", r"volan|üçten dörde|vites"), ("ekran", r"trafik işareti|uyarısı"), ("boya", r"boya|vernik"), ("tavan", r"tavan|sunroof"), ("far", r"\bfar(?!k)"), ("kapi", r"kapı|cam kriko"),
               ("yag", r"yağ (tüketimi|eksil|yak|kaça|sız)|yağ eks|külbütör|pcv")]
IKON_PARCA = {"zincir": "zincir", "turbo": "turbo", "vites": "vites", "klima": "klima", "aku": "aku", "sicaklik": "pompa",
              "titresim": "titresim", "ekran": "ekran", "damla": "su", "uyari": "motor", "anahtar": "motor"}


def parca_sec(p):
    baslik = p["baslik"].replace("I", "ı").replace("İ", "i").lower()
    return next((ad for ad, desen in PARCA_DESEN if re.search(desen, baslik)), IKON_PARCA.get(p["ikon"], "motor"))


def cumle_baslari(p):
    """Her cümlenin ilk sözcüğünün zamanı; kamera ve arıza anı bunlara bağlanır."""
    k = p["kelimeler"]
    return [k[0][1]] + [k[i + 1][1] for i in range(len(k) - 1) if k[i][0][-1] in ".?!"]


def oturma(ad):
    return MONTAJ["bas"] + MONTAJ["sira"][ad] * MONTAJ["yay"] + MONTAJ["sure"]


def efektler(sen):
    """Görüntüdeki olayların sesleri: [(saniye, örnekler)]."""
    import video_muzik as vm
    out = [(max(0, oturma(ad) - 0.012), vm.metal(i) * (0.35 + 0.35 * s)) for i, (ad, s) in enumerate(MONTAJ["sira"].items()) if ad not in ("sasi", "kapiR", "kafes")]
    inis = oturma("tavan")
    out += [(0.0, vm.darbe() * 0.8), (0.0, vm.metal(1)), (0.3, vm.whoosh(1.2) * 0.8), (inis, vm.darbe() * 1.3), (inis + 0.2, vm.tik()), (inis + 0.42, vm.tik())]
    P = sen["parcalar"]
    say = P[0]["kelimeler"][-3][1] if len(P[0]["kelimeler"]) > 3 else P[0]["son"] - 1.2
    for i, p in enumerate(P[1:]):
        out.append((max(0, p["bas"] - 0.5), vm.whoosh(0.95)))
        if p["tur"] != "sorun":
            continue
        out.append((say + i * 0.17, vm.pop() * 0.7))
        c = cumle_baslari(p)
        f = (c[1] if len(c) > 1 else p["bas"] + 2.4) + 0.15
        parca = parca_sec(p)
        if parca in ("pompa", "su", "yag"):
            out += [(t, vm.damla(j)) for j, t in enumerate(f + 0.35 + 0.47 * k + 0.13 * (k % 3) for k in range(12)) if t < p["son"] - 0.5]
        elif parca in ("vites", "zincir", "turbo"):
            out += [(f, vm.metal(3)), (f + 0.05, vm.tikirti(1.3, i + 3) * 0.55)] + [(t, vm.tikirti(0.8, i + 9) * 0.35) for t in (f + 2.6, f + 5.0) if t < p["son"] - 1]
        else:
            out.append((f, vm.metal(5) * 0.6))
    son = P[-1]
    return out + [(son["bas"] + 1.0, vm.darbe() * 0.7), (son["bas"] + 1.5, vm.tik()), (son["bas"] + 1.74, vm.tik()), (sen["toplam"] - 1.55, vm.whoosh(1.4) * 1.2)]


def foto_yukle(yol):
    """data/video_foto/<marka>/<model>/ varsa gerçek fotoğrafı (arac.webp, derinlik.png, ayar.json) gömülü olarak döndürür."""
    d = FOTO / yol
    if not yol or not (d / "ayar.json").exists():
        return None
    gom = lambda f, tur: f"data:image/{tur};base64," + base64.b64encode((d / f).read_bytes()).decode()  # noqa: E731
    return {**json.loads((d / "ayar.json").read_text(encoding="utf-8")), "resim": gom("arac.webp", "webp"), "derinlik": gom("derinlik.png", "png")}


def govde_yukle(yol):
    """data/video_govde/<marka>/<model>.json varsa aracın kendi gövdesini üretir (bir kez; çizim değişirse yeniden)."""
    t = GOVDE / f"{yol}.json"
    if not yol or not t.exists():
        return None, None
    import govde_uret
    ozet = hashlib.sha1(t.read_bytes() + Path(govde_uret.__file__).read_bytes()).hexdigest()[:10]
    hedef = ARABA.parent / f"govde-{t.stem}-{ozet}.bin"
    if not hedef.exists():
        hedef.parent.mkdir(exist_ok=True)
        govde_uret.uret(t, hedef)
    return json.loads(t.read_text(encoding="utf-8")), str(hedef)


def veri_yap(sen, ayar, cagri, renk="mavi"):
    parcalar = []
    for p in sen["parcalar"]:
        q = {k: p[k] for k in ("tur", "bas", "son", "baslik", "risk", "km", "kaynak") if k in p}
        q["kelimeler"] = [[k, round(b, 3), round(s, 3)] for k, b, s in p["kelimeler"]]
        q["cumle"] = [round(x, 3) for x in cumle_baslari(p)]
        if p["tur"] == "sorun":
            q["parca"] = parca_sec(p)
        parcalar.append(q)
    logo = base64.b64encode((KOK / "data" / "logo" / "icon-512.png").read_bytes()).decode()
    foto = foto_yukle(sen.get("yol", ""))
    govde, govde_dosya = govde_yukle(sen.get("yol", ""))
    return {"renk": renk, "foto": foto, "govde": govde, "govde_dosya": govde_dosya, "model": sen["model"], "motor": f"{sen['motor']} {sen['sanz']}".strip(), "yil": sen["yil"], "kasa": sen["kasa"], "toplam": sen["toplam"],
            "parcalar": parcalar, "montaj": MONTAJ, "cagri": cagri, "site": ayar["ad"], "adres": ayar["adres"].replace("https://", "").rstrip("/"),
            "hesaplar": f"@{ayar['instagram'].lstrip('@')}", "atif": foto["atif"] if foto else ATIF, "logo": "data:image/png;base64," + logo, "araba": str(ARABA)}


def hazirla():
    if not (TEMA / "node_modules" / "three").exists():
        sys.exit("Tema bağımlılıkları yok: cd scripts/tema && npm install")
    if not ARABA.exists():
        ARABA.parent.mkdir(exist_ok=True)
        gecici = ARABA.with_suffix(".indir")
        with urllib.request.urlopen(ARABA_ADRES, timeout=120) as r, open(gecici, "wb") as f:
            shutil.copyfileobj(r, f)
        gecici.rename(ARABA)


def ciz(veri, klasor, kareler=None):
    hazirla()
    ortam = dict(os.environ, KARE=str(KARE))
    if not ortam.get("NODE_PATH"):
        ortam["NODE_PATH"] = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    vf = Path(klasor) / "veri.json"
    vf.parent.mkdir(parents=True, exist_ok=True)
    vf.write_text(json.dumps(veri, ensure_ascii=False), encoding="utf-8")
    ek = ["--kareler", ",".join(map(str, kareler))] if kareler else []
    subprocess.run(["node", str(TEMA / "uret.js"), str(vf), str(klasor), *ek], check=True, env=ortam)


def ciz_ve_kaydet(sen, ayar, cagri, mp4, renk="mavi"):
    with tempfile.TemporaryDirectory() as gec:
        ciz(veri_yap(sen, ayar, cagri, renk), gec)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(KARE), "-i", f"{gec}/%05d.jpg", "-c:v", "libx264", "-preset", "medium",
                        "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                        "-vf", "scale=out_color_matrix=bt709:out_range=tv", str(mp4)], check=True)
