#!/usr/bin/env python3
"""Reels ve Shorts için araç + motor başına kısa, sesli, dikey video (1080x1920, 30 kare/sn, H.264 + AAC).

Tarayıcı gerektirmez: kareler Pillow ile çizilir, ffmpeg'e akıtılır. Ses yerel Piper TTS ile üretilir (scripts/yerel_ses.py).
Akış: kanca (ilk karede model + motor + "bu 3 soruna bak") -> en önemli 3 sorun -> Caronic kapanış kartı.

    python3 scripts/kisa_video.py renault/clio-5-2019-gunumuz --motor "1.0 TCe" --vurgu X-Tronic,CVT
    python3 scripts/kisa_video.py renault/clio-5-2019-gunumuz --hepsi          # modelin her motoru için bir video
    python3 scripts/kisa_video.py renault/clio-5-2019-gunumuz --motor "1.0 TCe" --sessiz   # sesi atla (hızlı önizleme)

Çıktı: videolar/kisa/<marka>/<model>/<motor>.mp4 ve yanında paylaşım metni <motor>.txt (git dışı). --cikti ile klasör seçilir.
Sorunların ekranda ve seste kısa hali data/video/kisa_metinler.json'dan gelir; kayıt yoksa veriden otomatik kısaltılır.
"""
import argparse
import json
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import urlparse

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import site_uret as su  # noqa: E402

KOK = su.KOK
W, H, FPS = 1080, 1920, 30
METIN_DOSYASI = KOK / "data" / "video" / "kisa_metinler.json"
FONT = KOK / "data" / "fontlar"
SIRA_SOZU = ["Birincisi", "İkincisi", "Üçüncüsü", "Dördüncüsü", "Beşincisi"]

# renkler (sitenin koyu teması ve video şablonuyla aynı)
ZEMIN, ZEMIN2 = (11, 16, 32), (17, 26, 51)
YAZI, SOLUK, ACIK = (245, 247, 251), (169, 179, 201), (219, 226, 240)
ANA, ANA_ACIK, AMBER = (59, 130, 246), (147, 197, 253), (245, 158, 11)
RISK_RENK = {"Yüksek": (248, 113, 113), "Orta": (251, 191, 36), "Düşük": (52, 211, 153)}
SOL, SAG = 90, 150          # Reels/Shorts arayüzü için sağda geniş pay; üst %12 ve alt %22 boş kalır


# ---------------------------------------------------------------- yazı

class Yazi:
    """Sitenin yazı tipleri latin ve latin-ext alt kümelerine bölünmüş; Türkçe harfler (ğ, ş, İ) ext dosyasında.
    Metin, karakterin düştüğü alt kümeye göre parçalara ayrılıp yan yana çizilir."""
    LATIN = re.compile(r"[\u0000-ÿıŒœʻʼˆ˚˜ -⁯€™−]")

    def __init__(self, aile, boyut, agirlik):
        self.boyut = boyut
        self.f = {}
        for alt in ("latin", "latin-ext"):
            f = ImageFont.truetype(str(FONT / f"{aile}-{alt}.woff2"), boyut)
            f.set_variation_by_axes([agirlik])
            self.f[alt] = f

    def parcalar(self, metin):
        out, cur, alt = [], "", None
        for ch in metin:
            a = "latin" if self.LATIN.match(ch) else "latin-ext"
            if a != alt and cur:
                out.append((alt, cur)); cur = ""
            alt = a; cur += ch
        if cur:
            out.append((alt, cur))
        return out

    def genislik(self, metin):
        return sum(self.f[a].getlength(p) for a, p in self.parcalar(metin))

    def ciz(self, d, x, y, metin, renk, aralik=0):
        """y: taban çizgisi."""
        for a, p in self.parcalar(metin):
            if aralik:
                for ch in p:
                    d.text((x, y), ch, font=self.f[a], fill=renk, anchor="ls")
                    x += self.f[a].getlength(ch) + aralik
            else:
                d.text((x, y), p, font=self.f[a], fill=renk, anchor="ls")
                x += self.f[a].getlength(p)
        return x

    def sar(self, metin, en):
        satirlar, cur = [], ""
        for k in metin.split():
            aday = (cur + " " + k).strip()
            if cur and self.genislik(aday) > en:
                satirlar.append(cur); cur = k
            else:
                cur = aday
        if cur:
            satirlar.append(cur)
        return satirlar


def katman(en, boy):
    return Image.new("RGBA", (en, boy), (0, 0, 0, 0))


def yazi_katmani(y, metin, renk, en=W - SOL - SAG, satir_ara=1.12, aralik=0):
    satirlar = y.sar(metin, en)
    boy = int(y.boyut * satir_ara * len(satirlar) + y.boyut * 0.35)
    k = katman(en + 40, boy)
    d = ImageDraw.Draw(k)
    for i, s in enumerate(satirlar):
        y.ciz(d, 0, int(y.boyut * (0.95 + i * satir_ara)), s, renk, aralik)
    return k


def hap(y, metin, on, arka, pad=(28, 14), r=None):
    en = int(y.genislik(metin)) + 2 * pad[0]
    boy = int(y.boyut * 1.2) + 2 * pad[1]
    k = katman(en, boy)
    d = ImageDraw.Draw(k)
    d.rounded_rectangle((0, 0, en - 1, boy - 1), radius=r if r is not None else boy // 2, fill=arka)
    y.ciz(d, pad[0], pad[1] + int(y.boyut * 0.98), metin, on)
    return k


def nokta_hap(y, metin, renk):
    """Risk rozeti: renkli nokta + yazı, yarı saydam zemin."""
    pad, nokta = 26, int(y.boyut * 0.5)
    en = int(y.genislik(metin)) + 2 * pad + nokta + 16
    boy = int(y.boyut * 1.2) + 26
    k = katman(en, boy)
    d = ImageDraw.Draw(k)
    d.rounded_rectangle((0, 0, en - 1, boy - 1), radius=boy // 2, fill=renk + (42,))
    cy = boy // 2
    d.ellipse((pad, cy - nokta // 2, pad + nokta, cy + nokta // 2), fill=renk)
    y.ciz(d, pad + nokta + 16, 13 + int(y.boyut * 0.98), metin, renk)
    return k


def isaret(boyut, ibre_aci=None):
    """Caronic işareti (data/logo/caronic-isaret.svg) Pillow ile, 4x örnekleyip küçültülür. ibre_aci: derece, saat yönünde 0 = sağ."""
    s = 4 * boyut / 48
    k = katman(4 * boyut, 4 * boyut)
    d = ImageDraw.Draw(k)
    d.rounded_rectangle((0, 0, 4 * boyut - 1, 4 * boyut - 1), radius=int(12 * s), fill=(15, 23, 42))
    d.arc((10 * s, 10 * s, 38 * s, 38 * s), 45, 315, fill=(255, 255, 255), width=int(3.2 * s))
    for a, b in [((13, 31.5), (14.8, 30.5)), ((10.6, 24), (12.6, 24)), ((13, 16.5), (14.8, 17.5)), ((18.5, 11.5), (19.5, 13.3))]:
        d.line((a[0] * s, a[1] * s, b[0] * s, b[1] * s), fill=(148, 163, 184), width=int(1.6 * s))
    aci = math.radians(-41 if ibre_aci is None else ibre_aci)
    u = 9.9
    d.line((24 * s, 24 * s, (24 + u * math.cos(aci)) * s, (24 + u * math.sin(aci)) * s), fill=AMBER, width=int(3 * s))
    d.ellipse(((24 - 2.8) * s, (24 - 2.8) * s, (24 + 2.8) * s, (24 + 2.8) * s), fill=AMBER)
    return k.resize((boyut, boyut), Image.LANCZOS)


# ---------------------------------------------------------------- zemin

def zemin():
    """Koyu dikey geçiş + iki yumuşak mavi ışık (sitedeki video şablonuyla aynı hava)."""
    y = np.linspace(0, 1, H)[:, None]
    taban = (np.array(ZEMIN2)[None, None, :] * (1 - y[..., None]) + np.array(ZEMIN)[None, None, :] * y[..., None])
    taban = np.repeat(taban, W, axis=1)
    return Image.fromarray(taban.astype(np.uint8), "RGB").convert("RGBA")


def isik(cap, renk, guc):
    k = katman(cap, cap)
    ImageDraw.Draw(k).ellipse((cap * 0.2, cap * 0.2, cap * 0.8, cap * 0.8), fill=renk + (guc,))
    return k.filter(ImageFilter.GaussianBlur(cap * 0.14))


# ---------------------------------------------------------------- zamanlama yardımcıları

def kolay(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def saydam(k, a):
    if a >= 0.999:
        return k
    k = k.copy()
    k.putalpha(k.getchannel("A").point(lambda v: int(v * a)))
    return k


class Sahne:
    def __init__(self, bas, son):
        self.bas, self.son, self.ogeler = bas, son, []

    def ekle(self, k, x, y, gecikme=0.0, dx=0, dy=40, sure=0.45, sabit=False):
        self.ogeler.append((k, x, y, gecikme, dx, dy, sure, sabit))

    def ortala(self, ilk, ust, alt, son_y):
        """ilk sıradaki öğeden sonrakileri [ust, alt] aralığında dikeyde ortalar; son_y: bloğun alt kenarı (öğe koordinatında)."""
        bas_y = min(o[2] for o in self.ogeler[ilk:])
        kay = int(ust + (alt - ust - (son_y - bas_y)) / 2 - bas_y)
        self.ogeler[ilk:] = [(k, x, y + kay, *rest) for k, x, y, *rest in self.ogeler[ilk:]]
        return kay

    def ciz(self, kare, t):
        if not (self.bas - 0.01 <= t < self.son):
            return
        cikis = kolay((t - (self.son - 0.28)) / 0.28)
        for k, x, y, gec, dx, dy, sure, sabit in self.ogeler:
            if sabit:
                g = 1.0
            else:
                g = kolay((t - self.bas - gec) / sure)
            a = g * (1 - cikis)
            if a <= 0.003:
                continue
            ox, oy = int(x + (1 - g) * dx), int(y + (1 - g) * dy - cikis * 30)
            kare.alpha_composite(saydam(k, a), (ox, oy)) if 0 <= ox and 0 <= oy and ox + k.width <= W and oy + k.height <= H \
                else kare.paste(saydam(k, a), (ox, oy), saydam(k, a))


# ---------------------------------------------------------------- veri

def gruplar():
    veri = json.loads(su.VARSAYILAN_DOSYA.read_text(encoding="utf-8"))
    gs = su.grupla(su.kayitlari_kur(veri))
    kullanilan, sonuc = set(), {}
    for g in gs:
        yol = f"{su.kisalt(g['marka'])}/{su.kisalt(g['taban'])}-{g['yb']}-{g['ye'] or 'gunumuz'}"
        aday, n = yol, 2
        while aday in kullanilan:
            aday, n = f"{yol}-{n}", n + 1
        kullanilan.add(aday)
        g["yol"], g["yil"] = aday, su.yil_etiketi(g["yb"], g["ye"])
        g["motorlar"], g["kartlar"] = su.kart_listesi(g)
        sonuc[aday] = g
    return sonuc


def motor_kisa(motor):
    """'1.0 TCe 90/100 (H4Dt)' -> '1.0 TCe'; '1.3 TCe 130 (H5Ht, EDC)' -> '1.3 TCe EDC'."""
    ic = re.findall(r"\(([^)]*)\)", motor)
    m = re.sub(r"\s*\([^)]*\)", "", motor)
    m = re.sub(r"(\s+\d+(?:\s*/\s*\d+)*)+(\s+(PS|HP|hp|kW))?\s*$", "", m).strip()
    sanz = [p.strip() for i in ic for p in i.split(",") if p.strip() in ("EDC", "DSG", "EAT6", "EAT8", "CVT", "X-Tronic", "Xtronic", "DCT", "AT", "Powershift")]
    return (m + (" " + sanz[0] if sanz else "")).strip()


DURAK = {"ve", "ya", "da", "de", "ile", "ya da", "arızası", "sorunu", "sesi", "olması", "yüksek", "düşük"}


def kelimeler(metin):
    return {k for k in re.findall(r"[a-zçğıöşü]+", metin.lower().replace("İ", "i")) if len(k) >= 4 and k not in DURAK}


def kaynak_say(c):
    """Bağımsız kaynak sayısı: farklı alan adları (aynı sitenin iki sayfası tek sayılır)."""
    return len({urlparse(u).netloc.lower().removeprefix("www.") for u in c["s"].get("kaynaklar") or []})


def secim(g, mi, adet, vurgu, min_kaynak=2, adlar=None):
    """Videoya girecek sorunlar. Yalnız en az min_kaynak bağımsız kaynağı olanlar seçilir.
    adlar verilirse (sorun adından parçalar) seçim o sırayla elle yapılır; kaynak kuralı yine geçerlidir."""
    adaylar = [c for c in g["kartlar"] if ("genel" in c["etiketler"] or f"m{mi}" in c["etiketler"]) and kaynak_say(c) >= min_kaynak]
    if adlar:
        secilen = []
        for a in adlar:
            c = next((c for c in adaylar if a.lower() in c["s"]["sorun_adi"].lower()), None)
            if c is None:
                raise SystemExit(f"Sorun bulunamadı ya da {min_kaynak} bağımsız kaynağı yok: {a}")
            secilen.append(dict(c, kaynak=kaynak_say(c)))
        return secilen

    def vurgulu(c):
        metin = (c["s"]["sorun_adi"] + " " + c["s"]["belirtiler"]).lower()
        return any(v.lower() in metin for v in vurgu)

    adaylar.sort(key=lambda c: (not vurgulu(c), su.RISK_SIRA[c["s"]["risk_seviyesi"]], -kaynak_say(c), "genel" in c["etiketler"]))
    secilen = []
    for c in adaylar:
        kw = kelimeler(c["s"]["sorun_adi"])
        es = next((x for x in secilen if len(kw & kelimeler(x["s"]["sorun_adi"])) >= 2 or kw == kelimeler(x["s"]["sorun_adi"])), None)
        if es:
            if not su.km_araligi(es["s"].get("tahmini_km_araligi")) and su.km_araligi(c["s"].get("tahmini_km_araligi")):
                es["km"] = c["s"]["tahmini_km_araligi"]
            es["kaynak"] = max(es.get("kaynak", kaynak_say(es)), kaynak_say(c))
            continue
        if len(secilen) < adet:
            secilen.append(dict(c, kaynak=kaynak_say(c)))
    # gösterim sırası: risk, sonra kaynak sayısı (en çok anlatılan önce)
    secilen.sort(key=lambda c: (su.RISK_SIRA[c["s"]["risk_seviyesi"]], -c["kaynak"]))
    return secilen


def kisa_metin(c, g, metinler):
    s = c["s"]
    anahtar = su.kisalt(s["sorun_adi"])
    kayit = next((v for k, v in metinler.items() if k.startswith(anahtar + "@") and k.split("@", 1)[1] in g["yol"]), None) \
        or metinler.get(anahtar)
    if kayit:
        return kayit["baslik"], kayit["satir"], kayit["ses"]
    ilk = re.split(r"(?<=[.!?])\s+", s["belirtiler"].strip())[0].rstrip(".")
    satir = ilk if len(ilk.split()) <= 9 else " ".join(ilk.split(",")[0].split()[:9])
    baslik = re.sub(r"\s*\([^)]*\)", "", s["sorun_adi"]).strip()
    return baslik, satir, f"{baslik[0].lower() + baslik[1:]}. {ilk}."


# ---------------------------------------------------------------- video

def senaryo(g, motor, sorunlar, metinler, ayar, vurgu):
    model = su.ilk_parca(g["taban"])
    mk = motor_kisa(motor["arac"]["motor"])
    sanz = vurgu[0] if vurgu else ""
    sayi_sozu = ["", "bir", "iki", "üç", "dört", "beş"][len(sorunlar)]
    parcalar = [{"tur": "kanca", "ses": f"{model} {mk} alacaksan, önce şu {sayi_sozu} soruna bak."}]
    for i, c in enumerate(sorunlar):
        baslik, satir, ses = kisa_metin(c, g, metinler)
        km = su.km_araligi(c.get("km") or c["s"].get("tahmini_km_araligi"))
        parcalar.append({"tur": "sorun", "no": i + 1, "baslik": baslik, "satir": satir, "risk": c["s"]["risk_seviyesi"],
                         "km": km, "ses": f"{SIRA_SOZU[i]}, {ses}"})
    parcalar.append({"tur": "son", "ses": f"{model} için bilinen tüm kronik sorunlar {ayar.get('ad_bulunma') or 'sitemizde'}."})
    return {"model": model, "marka": g["marka"], "motor": mk, "motor_tam": motor["arac"]["motor"], "sanz": sanz, "yil": g["yil"],
            "parcalar": parcalar}


def seslendir(sen, ses_adi, **ayar):
    import yerel_ses as ys
    hz = None
    for p in sen["parcalar"]:
        p["dalga"], hz = ys.sentezle(p["ses"], ses_adi, **ayar)
        p["sure"] = len(p["dalga"]) / hz
    return hz


def zaman_cizelgesi(sen):
    t = 0.0
    for p in sen["parcalar"]:
        on = 0.12 if p["tur"] == "kanca" else 0.35
        ard = {"kanca": 0.35, "sorun": 0.45, "son": 1.6}[p["tur"]]
        p["bas"], p["ses_bas"] = t, t + on
        t = p["ses_bas"] + p.get("sure", 2.5) + ard
        p["son"] = t
    sen["toplam"] = round(t, 2)


def sahneleri_kur(sen, ayar):
    Y = lambda boyut, agirlik=800: Yazi("manrope", boyut, agirlik)  # noqa: E731
    I = lambda boyut, agirlik=400: Yazi("inter", boyut, agirlik)  # noqa: E731
    sahneler = []
    en = W - SOL - SAG
    for p in sen["parcalar"]:
        s = Sahne(p["bas"], p["son"])
        if p["tur"] == "kanca":
            # ilk karede her şey görünür (kaydırarak geçenler için kanca 0. saniyede okunmalı); sadece hafif kayma var
            s.ekle(yazi_katmani(I(34, 600), "KRONİK SORUNLAR", ANA_ACIK, aralik=5), SOL, 400, sabit=True)
            ust = yazi_katmani(Y(170), sen["model"], YAZI, satir_ara=1.0)
            s.ekle(ust, SOL, 450, sabit=True)
            mot = yazi_katmani(Y(124), sen["motor"], ANA_ACIK, satir_ara=1.0)
            y = 450 + ust.height - 10
            s.ekle(mot, SOL, y, sabit=True)
            y += mot.height + 10
            alt = " · ".join(x for x in [f"{sen['sanz']} dahil" if sen["sanz"] else "", sen["yil"]] if x)
            s.ekle(yazi_katmani(I(44, 500), alt, SOLUK), SOL, y, sabit=True)
            y += 120
            n = len([x for x in sen["parcalar"] if x["tur"] == "sorun"])
            h = hap(Y(62), f"Almadan önce bu {n} soruna bak", ZEMIN, AMBER, pad=(36, 22), r=26)
            s.ekle(h, SOL, y, sabit=True)
            s.ortala(0, 300, 1450, y + h.height)
        elif p["tur"] == "sorun":
            s.ekle(yazi_katmani(I(40, 600), f"{sen['model']} {sen['motor']}", SOLUK), SOL, 300, sabit=True)
            no = katman(150, 150)
            dn = ImageDraw.Draw(no)
            dn.rounded_rectangle((0, 0, 149, 149), radius=40, fill=AMBER)
            yn = Y(104)
            yn.ciz(dn, 75 - yn.genislik(str(p["no"])) / 2, 113, str(p["no"]), ZEMIN)
            s.ekle(no, SOL, 420, dx=-40, dy=0, sure=0.35)
            bas = yazi_katmani(Y(92), p["baslik"], YAZI, en=en, satir_ara=1.08)
            s.ekle(bas, SOL, 610, gecikme=0.08, dx=60, dy=0)
            y = 610 + bas.height + 30
            sat = yazi_katmani(I(54, 400), p["satir"], ACIK, en=en - 40, satir_ara=1.28)
            cubuk = katman(sat.width + 40, sat.height)
            ImageDraw.Draw(cubuk).rounded_rectangle((0, 8, 7, sat.height - 14), radius=3, fill=ANA)
            cubuk.alpha_composite(sat, (36, 0))
            s.ekle(cubuk, SOL, y, gecikme=0.35)
            y += cubuk.height + 50
            x = SOL
            r = nokta_hap(I(40, 600), f"{p['risk']} risk", RISK_RENK[p["risk"]])
            s.ekle(r, x, y, gecikme=0.6, dy=20)
            x += r.width + 18
            if p["km"]:
                km = hap(I(40, 600), f"{p['km'][0]:,} – {p['km'][1]:,} km".replace(",", "."), YAZI, ANA, r=18)
                if x + km.width > W - SAG:
                    x, y = SOL, y + r.height + 18
                s.ekle(km, x, y, gecikme=0.75, dy=20)
            s.ortala(1, 420, 1430, y + r.height)
        else:
            s.isaret_xy = ((W - 220) // 2, 560)
            ad = Y(118)
            k = yazi_katmani(ad, ayar.get("ad") or "", YAZI, en=W, satir_ara=1.0)
            s.ekle(k, int((W - ad.genislik(ayar.get("ad") or "")) / 2), 830, gecikme=0.15)
            cagri = f"{sen['model']} için bilinen tüm kronik sorunlar"
            ic = I(46, 400)
            satirlar = ic.sar(cagri, 820)
            for i, st in enumerate(satirlar):
                s.ekle(yazi_katmani(ic, st, SOLUK, en=W), int((W - ic.genislik(st)) / 2), 1000 + i * 62, gecikme=0.3)
            adres = (ayar.get("adres") or "").replace("https://", "").rstrip("/")
            if adres:
                ya = Y(64)
                s.ekle(yazi_katmani(ya, adres, ANA_ACIK, en=W), int((W - ya.genislik(adres)) / 2), 1020 + len(satirlar) * 62 + 30, gecikme=0.5)
            kucuk = I(26, 400)
            uyari = "Sürücü deneyimleri ve usta yazılarından derlendi. Ekspertiz yerine geçmez."
            for i, st in enumerate(kucuk.sar(uyari, 820)):
                s.ekle(yazi_katmani(kucuk, st, (120, 132, 158), en=W), int((W - kucuk.genislik(st)) / 2), 1290 + i * 36, gecikme=0.7)
        sahneler.append(s)
    return sahneler


def ilerleme(kare, sen, t):
    """Üstte hikâye çubuğu: her sorun için bir parça, o sorunda dolar."""
    sorunlar = [p for p in sen["parcalar"] if p["tur"] == "sorun"]
    if not (sorunlar[0]["bas"] <= t < sorunlar[-1]["son"]):
        return
    d = ImageDraw.Draw(kare)
    bosluk, y = 12, 250
    en = (W - SOL - SAG - bosluk * (len(sorunlar) - 1)) / len(sorunlar)
    for i, p in enumerate(sorunlar):
        x = SOL + i * (en + bosluk)
        d.rounded_rectangle((x, y, x + en, y + 8), radius=4, fill=(255, 255, 255, 50))
        dolu = min(1, max(0, (t - p["bas"]) / (p["son"] - p["bas"])))
        if dolu > 0:
            d.rounded_rectangle((x, y, x + max(8, en * dolu), y + 8), radius=4, fill=AMBER + (255,))


def ciz_ve_kaydet(sen, ayar, sessiz_mp4):
    taban = zemin()
    isik1, isik2 = isik(1400, ANA, 80), isik(1100, ANA, 45)
    sahneler = sahneleri_kur(sen, ayar)
    son_sahne = sahneler[-1]
    kare_say = int(round(sen["toplam"] * FPS))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "medium", "-crf", "19",
                           "-profile:v", "high", "-movflags", "+faststart", str(sessiz_mp4)], stdin=subprocess.PIPE)
    for i in range(kare_say):
        t = i / FPS
        k = t / sen["toplam"]
        kare = taban.copy()
        kare.alpha_composite(isik1, (int(280 - 160 * k), int(-200 + 120 * math.sin(k * 3))))
        kare.alpha_composite(isik2, (int(-500 + 120 * k), int(1100 - 100 * k)))
        for s in sahneler:
            s.ciz(kare, t)
        if son_sahne.bas <= t and hasattr(son_sahne, "isaret_xy"):
            # kapanışta ibre soldan yerine oturur
            g = kolay((t - son_sahne.bas - 0.2) / 0.9)
            m = isaret(220, ibre_aci=135 + (319 - 135) * g)
            kare.alpha_composite(saydam(m, kolay((t - son_sahne.bas) / 0.5)), son_sahne.isaret_xy)
        ilerleme(kare, sen, t)
        ff.stdin.write(kare.convert("RGB").tobytes())
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit("ffmpeg başarısız")


def ses_dosyasi(sen, hz, yol):
    import yerel_ses as ys
    tampon = np.zeros(int((sen["toplam"] + 0.5) * hz), dtype=np.float32)
    for p in sen["parcalar"]:
        i = int(p["ses_bas"] * hz)
        tampon[i:i + len(p["dalga"])] += p["dalga"][: len(tampon) - i]
    ys.yaz(tampon, hz, yol)


def paylasim_metni(g, sen, sorunlar, metinler, ayar):
    model, motor, sanz, marka = sen["model"], sen["motor"], sen["sanz"], g["marka"]
    ad = f"{model} {motor}" + (f" {sanz}" if sanz else "")
    etiket = lambda x: "#" + re.sub(r"[^0-9a-zçğıöşü]", "", x.lower().replace("İ", "i"))  # noqa: E731
    motor_et = re.sub(r"[^a-z]", "", motor.lower().split()[1] if len(motor.split()) > 1 else motor.lower())   # '1.0 TCe' -> 'tce'
    etiketler = list(dict.fromkeys([etiket(marka + model), etiket(model), etiket(marka)] + (["#" + motor_et] if len(motor_et) >= 3 else []) + ([etiket(sanz)] if sanz else [])
                                   + ["#kroniksorun", "#ikinciel", "#arabaalırken", "#ekspertiz", "#otomobil"]
                                   + (["#" + ayar["ad"].lower()] if ayar.get("ad") else [])))
    maddeler = "\n".join(f"{i + 1}. {kisa_metin(c, g, metinler)[0]}" for i, c in enumerate(sorunlar))
    adres = (ayar.get("adres") or "").replace("https://", "").rstrip("/")
    uyari = "Bilgiler sürücü deneyimleri ve usta yazılarından derlendi. Ekspertiz yerine geçmez."
    yt_baslik = f"{marka} {ad} Kronik Sorunları | Almadan Önce İzle #shorts"
    yt_etiket = ", ".join(dict.fromkeys([f"{model} {motor} sorunları", f"{marka} {model} kronik sorunlar", f"{model} {motor}",
                                         f"{model} kronik sorun"] + ([f"{model} {sanz}", f"{model} {motor} {sanz} sorunları"] if sanz else [])
                                        + [f"{marka} {model} alınır mı", "kronik sorunlar", "ikinci el araba", "araba alırken dikkat"]))
    return f"""=== YouTube Shorts ===
Başlık ({len(yt_baslik)}/100):
{yt_baslik}

Açıklama:
{marka} {ad} ({sen['yil']}) bakıyorsan bu {len(sorunlar)} kronik soruna dikkat et:
{maddeler}

{f"{model} için bilinen tüm kronik sorunlar: {adres}" if adres else ""}
{uyari}

{" ".join(etiketler[:5])} #shorts

Etiketler (YouTube "Etiketler" alanı):
{yt_etiket}

=== Instagram Reels ===
Açıklama:
{ad} alacaksan önce bunu izle 👇
{maddeler}

{f"Tüm sorunlar: {adres} (profildeki bağlantı)" if adres else ""}
{uyari}

{" ".join(etiketler)} #reels
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("model", help="model sayfasının yolu, ör. renault/clio-5-2019-gunumuz")
    ap.add_argument("--motor", help="motor adından bir parça, ör. '1.0 TCe'")
    ap.add_argument("--hepsi", action="store_true", help="modelin her motoru için bir video")
    ap.add_argument("--adet", type=int, default=3, help="videodaki sorun sayısı")
    ap.add_argument("--vurgu", default="", help="virgüllü anahtar sözcükler; geçen sorun öne alınır, ilki ekranda 'dahil' diye yazılır (ör. X-Tronic,CVT)")
    ap.add_argument("--min-kaynak", type=int, default=2, help="videoya girecek sorunun en az kaç bağımsız kaynağı olmalı")
    ap.add_argument("--sorunlar", default="", help="sorunları elle seç: sorun adından parçalar, '|' ile ayrılmış, gösterim sırasıyla")
    ap.add_argument("--ses", default="tr_TR-fettah-medium", help="Piper ses modeli adı (.ses_modelleri altında)")
    ap.add_argument("--hiz", type=float, default=0.93, help="konuşma süresi çarpanı; küçük = hızlı")
    ap.add_argument("--canli", type=float, default=0.8, help="tonlama değişkenliği (Piper noise_scale)")
    ap.add_argument("--ritim", type=float, default=1.1, help="hece süresi değişkenliği (Piper noise_w)")
    ap.add_argument("--sessiz", action="store_true", help="seslendirmeden üret (zamanlar tahmini)")
    ap.add_argument("--cikti", help="çıktı klasörü (varsayılan videolar/kisa/<model yolu>)")
    a = ap.parse_args()
    ayar = json.loads(su.AYAR_DOSYASI.read_text(encoding="utf-8"))
    metinler = json.loads(METIN_DOSYASI.read_text(encoding="utf-8"))
    gs = gruplar()
    if a.model not in gs:
        sys.exit("Model bulunamadı. Benzerler: " + ", ".join([y for y in gs if a.model.split("/")[-1][:6] in y][:10]))
    g = gs[a.model]
    if a.hepsi:
        secilenler = list(range(len(g["motorlar"])))
    else:
        uyan = [i for i, m in enumerate(g["motorlar"]) if not a.motor or a.motor.lower() in m["arac"]["motor"].lower()]
        if len(uyan) != 1:
            sys.exit("Motor seçin (--motor): " + " | ".join(m["arac"]["motor"] for m in g["motorlar"]))
        secilenler = uyan
    vurgu = [v.strip() for v in a.vurgu.split(",") if v.strip()]
    klasor = Path(a.cikti) if a.cikti else KOK / "videolar" / "kisa" / g["yol"]
    klasor.mkdir(parents=True, exist_ok=True)
    for mi in secilenler:
        motor = g["motorlar"][mi]
        sorunlar = secim(g, mi, a.adet, vurgu, a.min_kaynak, [x.strip() for x in a.sorunlar.split("|") if x.strip()])
        if not sorunlar:
            print("Sorun yok, atlandı:", motor["arac"]["motor"]); continue
        sen = senaryo(g, motor, sorunlar, metinler, ayar, vurgu)
        ad = su.kisalt(f"{g['marka']} {sen['model']} {sen['motor']} {sen['sanz']}") + "-sorunlari"
        hz = None if a.sessiz else seslendir(sen, a.ses, hiz=a.hiz, canli=a.canli, ritim=a.ritim)
        zaman_cizelgesi(sen)
        with tempfile.TemporaryDirectory() as gec:
            sessiz_mp4 = Path(gec) / "v.mp4"
            ciz_ve_kaydet(sen, ayar, sessiz_mp4 if hz else klasor / f"{ad}.mp4")
            if hz:
                wav = Path(gec) / "s.wav"
                ses_dosyasi(sen, hz, wav)
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(sessiz_mp4), "-i", str(wav),
                                "-af", "highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-14:TP=-1.5:LRA=7",
                                "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-shortest", "-movflags", "+faststart",
                                str(klasor / f"{ad}.mp4")], check=True)
        (klasor / f"{ad}.txt").write_text(paylasim_metni(g, sen, sorunlar, metinler, ayar), encoding="utf-8")
        print(klasor / f"{ad}.mp4", f"{sen['toplam']} sn")


if __name__ == "__main__":
    main()
