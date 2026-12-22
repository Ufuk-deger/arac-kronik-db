#!/usr/bin/env python3
"""Vurucu Reels şablonu: ilk karede büyük kanca başlığı ve en çarpıcı sorun, hızlı kurgu, sonda paylaşım çağrısı.

kisa_video.py'nin verisini, sorun seçimini (yalnız 2+ bağımsız kaynaklı sorunlar), seslendirmesini ve karaoke altyazısını
kullanır; farkı kurgu ve görüntüdedir:
- 0. karede ekran dolu: üst satır + kırmızı büyük satır (ör. "Sanayiye uğramak istemiyorsan / Bu BMW'yi alma"),
  model/motor etiketi, araç çizimi ve ilk sorunun uyarı rozeti. Ses de 0. saniyede başlar; altında darbe ve
  (zincir sorununda) metalik tıkırtı efekti çalar.
- Sorunlar 4-5 sn'lik sert kesmelerle gelir: dev sıra numarası çarparak iner, beyaz flaş, sarsıntı, darbe sesi,
  hareketli ikon, risk ve km rozetleri.
- Kapanış: "Kaydet, bu aracı almayı düşünen arkadaşına gönder" çağrısı (ses + ekran) ve Caronic kartı.

    python3 scripts/vurucu_video.py bmw/3-serisi-2012-2019 --motor N13 \\
        --ust "Sanayiye uğramak istemiyorsan" --ana "Bu BMW'yi alma" \\
        --kanca-ses "Sanayiye uğramak istemiyorsan, bu BMW'yi alma." \\
        --sorunlar "Triger|Yağ eksiltme|Külbütör|Genleşme|Tahrik" --ses tr_TR-fettah-medium

Çıktı: --cikti klasörüne <ad>.mp4 ve kopyala-yapıştır paylaşım metni <ad>.txt.
"""
import argparse
import json
import math
import re
import subprocess
import sys
import tempfile
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kisa_video as kv  # noqa: E402
import site_uret as su  # noqa: E402
import video_muzik as vm  # noqa: E402
import video_ogeler as vo  # noqa: E402
from kisa_video import (W, H, FPS, SOL, SAG, ZEMIN, YAZI, SOLUK, ACIK, ANA_ACIK, AMBER, RISK_RENK, ORTA_X,  # noqa: E402
                        Y, I, katman, koy, koy_merkez, saydam, kolay, olcekle, ortali_yazi)

CAGRI = kv.CAGRI_PAYLAS
KIRMIZI = (239, 68, 68)
SAYI_SOZU = ["Birincisi", "İkincisi", "Üçüncüsü", "Dördüncüsü", "Beşincisi", "Altıncısı"]   # "Bir:" gibi tek sözcük + iki nokta sesi kesik okutuyordu
DARBE = 0.14          # kesmede ölçek darbesi ve flaş süresi (sn)


# ---------------------------------------------------------------- yardımcılar

def buyuk(metin):
    """Türkçe büyük harf: i -> İ, ı -> I."""
    return metin.replace("i", "İ").replace("ı", "I").upper()


def sigdir(metin, en, boyut, en_az, satir=2, agirlik=800, aile=Y):
    """Metni en fazla `satir` satıra sığdıran en büyük yazı boyutu."""
    b = boyut
    while b > en_az:
        f = aile(b, agirlik)
        if len(f.sar(metin, en)) <= satir and all(f.genislik(k) <= en for k in metin.split()):
            return f
        b -= 4
    return aile(en_az, agirlik)


def kenarli_yazi(f, metin, renk, en, kenar=0, kenar_renk=(5, 8, 18, 255), satir_ara=1.02, ortali=False):
    satirlar = f.sar(metin, en)
    boy = int(f.boyut * satir_ara * len(satirlar) + f.boyut * 0.35 + kenar * 2)
    k = katman(en + 40 + kenar * 2, boy)
    d = ImageDraw.Draw(k)
    for i, s in enumerate(satirlar):
        x = (k.width - f.genislik(s)) / 2 if ortali else kenar
        f.ciz(d, x, int(f.boyut * (0.92 + i * satir_ara)) + kenar, s, renk, kenar=kenar, kenar_renk=kenar_renk)
    return k


def parlak(k, renk, yaricap=26, guc=1.0):
    """Katmanın şeklinde renkli yumuşak ışıma (arkasına konur)."""
    a = k.getchannel("A").filter(ImageFilter.GaussianBlur(yaricap))
    p = Image.new("RGBA", k.size, renk + (0,))
    p.putalpha(a.point(lambda v: min(255, int(v * guc))))
    return p


def rozet(metin, on, arka, f, cizgi=None, ikon=None, pad=30):
    en = int(f.genislik(metin) + 2 * pad + (f.boyut * 1.1 if ikon else 0))
    boy = int(f.boyut * 1.55)
    k = katman(en, boy)
    d = ImageDraw.Draw(k)
    d.rounded_rectangle((0, 0, en - 1, boy - 1), radius=boy // 2, fill=arka,
                        outline=cizgi, width=4 if cizgi else 0)
    x = pad
    if ikon is not None:
        koy(k, ikon.resize((int(f.boyut * 0.95), int(f.boyut * 0.95)), Image.LANCZOS), x - 6, (boy - f.boyut * 0.95) / 2)
        x += f.boyut * 1.1
    f.ciz(d, x, int(boy * 0.5 + f.boyut * 0.36), metin, on)
    return k


def ucgen(boyut, renk=AMBER):
    S = boyut * 2
    k = katman(S, S)
    d = ImageDraw.Draw(k)
    d.polygon([(S * 0.5, S * 0.06), (S * 0.96, S * 0.9), (S * 0.04, S * 0.9)], fill=renk + (255,))
    d.rounded_rectangle((S * 0.455, S * 0.32, S * 0.545, S * 0.64), radius=S * 0.04, fill=ZEMIN + (255,))
    d.ellipse((S * 0.45, S * 0.7, S * 0.55, S * 0.8), fill=ZEMIN + (255,))
    return k.resize((boyut, boyut), Image.LANCZOS)


def darbe_olcek(lt):
    """Kesmeden sonra sahne 1.10 -> 1.0 çarpar."""
    return 1 + 0.10 * (1 - kolay(lt / DARBE)) if lt < DARBE else 1.0


# ---------------------------------------------------------------- senaryo ve zamanlama

def bulunma_eki(ad):
    """'PureTech 130' -> 'da' (yüz otuz), 'Hybrid 136' -> 'da' (yüz otuz altı): ünlü uyumu ve sertleşmeyle bulunma eki."""
    import yerel_ses as ys
    son = ad.split()[-1]
    if son.isdigit():
        n = int(son)
        son = (ys.BIRLER[n % 10] or ys.ONLAR[(n // 10) % 10] or ("yüz" if n % 100 == 0 and n >= 100 else "sıfır"))
    son = son.lower()
    unlu = [h for h in son if h in "aeıioöuü"]
    kalin = (unlu[-1] if unlu else "e") in "aıou"
    sert = son[-1] in "fstkçşhp"
    return ("t" if sert else "d") + ("a" if kalin else "e")


def senaryo(g, motor, sorunlar, metinler, ayar, a):
    model = su.ilk_parca(g["taban"])
    mk = kv.motor_kisa(motor["arac"]["motor"])
    parcalar = [{"tur": "kanca", "ses": a.kanca_ses}]
    for i, c in enumerate(sorunlar):
        baslik, satir, ses = kv.kisa_metin(c, g, metinler)
        km = su.km_araligi(c.get("km") or c["s"].get("tahmini_km_araligi"))
        parcalar.append({"tur": "sorun", "no": i + 1, "baslik": baslik, "satir": satir, "risk": c["s"]["risk_seviyesi"],
                         "km": km, "ikon": kv.ikon_sec(c, g, metinler), "kaynak": kv.kaynak_say(c),
                         "motor": c.get("motor_etiket", ""),
                         "ses": f"{SAYI_SOZU[i]}, {c['motor_etiket']}'{bulunma_eki(c['motor_etiket'])} {ses}" if c.get("motor_etiket") else f"{SAYI_SOZU[i]}, {ses}"})
    parcalar.append({"tur": "son", "ses": f"{a.cagri}. Tüm liste {ayar.get('ad_bulunma') or 'sitemizde'}."})
    return {"model": model, "marka": g["marka"], "motor": mk, "motor_tam": motor["arac"]["motor"], "sanz": "",
            "yil": kv.motor_yili(motor, g), "kasa": su.kasa_tipi(g), "parcalar": parcalar,
            "arac_ad": f"{g['marka']} {model}",
            "etiket": a.etiket or f"{g['marka']} {model} · {mk}", "ust": a.ust, "ana": a.ana, "cagri": a.cagri,
            "foto": a.foto, "foto_atif": a.foto_atif, "foto_atif_kisa": a.foto_atif_kisa}


def zaman_cizelgesi(sen):
    t = 0.0
    for p in sen["parcalar"]:
        on = {"kanca": 0.05, "sorun": 0.12, "son": 0.15}[p["tur"]]
        ard = {"kanca": 0.2, "sorun": 0.22, "son": 1.8}[p["tur"]]
        p["bas"], p["ses_bas"] = t, t + on
        t = p["ses_bas"] + p.get("sure", 2.5) + ard
        p["son"] = t
        p["kelimeler"] = kv.kelime_zamanlari(p)
    sen["toplam"] = round(t, 2)


class Altyazi(kv.Altyazi):
    """Karaoke altyazı yalnız sorun sahnelerinde (kanca ve kapanışta yazı zaten ekranda)."""

    def __init__(self, sen):
        kopya = dict(sen, parcalar=[p for p in sen["parcalar"] if p["tur"] == "sorun"])
        super().__init__(kopya)


def dekupe_mi(yol):
    """Zemini saydam (dekupe) araç görseli mi?"""
    im = Image.open(yol)
    return im.mode == "RGBA" and im.getchannel("A").getextrema()[0] < 10


class DekupeArac:
    """Zemini kaldırılmış araç: arkada renkli ışık, altta yansıma, yavaş yakınlaşma ve üstünden geçen parlama."""

    def __init__(self, yol, en):
        im = Image.open(yol).convert("RGBA")
        o = en / im.width
        self.arac = im.resize((en, round(im.height * o)), Image.LANCZOS)
        self.en, self.boy = self.arac.width, self.arac.height
        y = self.arac.transpose(Image.FLIP_TOP_BOTTOM)
        m = Image.linear_gradient("L").resize((y.width, y.height)).point(lambda v: max(0, 70 - v * 0.55))
        a = Image.fromarray((np.asarray(y.getchannel("A")).astype(float) * np.asarray(m).astype(float) / 255).astype("uint8"))
        y.putalpha(a)
        self.yansima = y.filter(ImageFilter.GaussianBlur(2))
        # parlama yalnız gövdeye düşsün: yarı saydam gölge maskeden çıkar
        self.alfa = self.arac.getchannel("A").point(lambda v: 255 if v > 220 else 0).filter(ImageFilter.GaussianBlur(2))

    def ciz(self, L, cx, y0, lt, renk):
        s = 1.0 + 0.05 * kolay(lt / 4.0)
        koy_merkez(L, vo.parilti(int(self.en * 1.05), renk, 90), cx, y0 + self.boy * 0.55, s=1 + 0.03 * math.sin(lt * 3), a=0.85)
        koy_merkez(L, vo.parilti(int(self.en * 0.8), ANA_ACIK, 60), cx - self.en * 0.25, y0 + self.boy * 0.4, a=0.35)
        a = olcekle(self.arac, s)
        koy(L, self.yansima if s == 1.0 else olcekle(self.yansima, s), cx - a.width / 2, y0 + self.boy * s - 6)
        # parlama: araç üzerinde soldan sağa geçen ince ışık şeridi
        t = (lt - 0.35) / 0.9
        if 0 <= t <= 1:
            serit = katman(self.en, self.boy)
            x = -200 + t * (self.en + 400)
            ImageDraw.Draw(serit).polygon([(x, 0), (x + 90, 0), (x - 60, self.boy), (x - 150, self.boy)], fill=(255, 255, 255, 110))
            serit = serit.filter(ImageFilter.GaussianBlur(14))
            serit.putalpha(Image.fromarray(np.minimum(np.asarray(serit.getchannel("A")), np.asarray(self.alfa)).astype("uint8")))
            arac = self.arac.copy()
            arac.alpha_composite(serit)
            a = olcekle(arac, s)
        koy(L, a, cx - a.width / 2, y0 - (a.height - self.boy) / 2)


def foto_karti(yol, atif, en=900, boy=500):
    """Araç fotoğrafını ortadan kırpıp yuvarlak köşeli kart yapar; altına küçük lisans atfı yazar."""
    im = Image.open(yol).convert("RGB")
    o = max(en / im.width, boy / im.height)
    im = im.resize((round(im.width * o), round(im.height * o)), Image.LANCZOS)
    x, y = (im.width - en) // 2, (im.height - boy) // 2
    im = im.crop((x, y, x + en, y + boy)).convert("RGBA")
    if atif:
        d = ImageDraw.Draw(im)
        f = I(22, 500)
        d.rectangle((0, boy - 40, en, boy), fill=(0, 0, 0, 150))
        f.ciz(d, 18, boy - 12, atif, (230, 232, 238, 255))
    maske = Image.new("L", (en, boy), 0)
    ImageDraw.Draw(maske).rounded_rectangle((0, 0, en - 1, boy - 1), radius=30, fill=255)
    im.putalpha(maske)
    kart = katman(en + 12, boy + 12)
    ImageDraw.Draw(kart).rounded_rectangle((0, 0, en + 11, boy + 11), radius=34, fill=KIRMIZI + (200,))
    kart.alpha_composite(im, (6, 6))
    return kart


# ---------------------------------------------------------------- sahneler

class KancaSahne:
    """0. karede okunur: etiket, iki satır kanca, araç ve ilk sorunun rozeti. Kırmızı çerçeve yanıp söner."""

    def __init__(self, sen, p, ilk):
        self.p, self.renk = p, KIRMIZI
        en = W - SOL - SAG + 40
        self.etiket = rozet(buyuk(sen["etiket"]), YAZI + (255,), (255, 255, 255, 26), I(36, 700), cizgi=(255, 255, 255, 60))
        fu = sigdir(buyuk(sen["ust"]), en - 60, 104, 60, satir=2)
        self.ust = kenarli_yazi(fu, buyuk(sen["ust"]), YAZI + (255,), en - 60, kenar=6)
        fa = sigdir(buyuk(sen["ana"]), en - 120, 200, 90, satir=2)
        self.ana = kenarli_yazi(fa, buyuk(sen["ana"]), KIRMIZI + (255,), en - 120, kenar=9, kenar_renk=(20, 4, 8, 255))
        self.ana_isik = parlak(self.ana, KIRMIZI, 34, 1.4)
        self.kasa = vo.Kasa(su.KASA_SVG[sen["kasa"]], 860)
        self.foto = self.dekupe = None
        if sen.get("foto"):
            if dekupe_mi(sen["foto"]):
                self.dekupe = DekupeArac(sen["foto"], 940)
            else:
                self.foto = foto_karti(sen["foto"], sen.get("foto_atif_kisa", ""))
        self.golge = katman(1000, 120)
        ImageDraw.Draw(self.golge).ellipse((60, 30, 940, 92), fill=(0, 0, 0, 170))
        self.golge = self.golge.filter(ImageFilter.GaussianBlur(16))
        fr = I(52, 800)
        self.rozet_metin = buyuk(ilk["baslik"])
        self.rozet_f = fr
        self.ikon_tur, self.ikon_renk = ilk["ikon"], RISK_RENK[ilk["risk"]]
        self.y_etiket = 262
        self.y_ust = self.y_etiket + self.etiket.height + 30
        self.y_ana = self.y_ust + self.ust.height - 18
        self.y_kasa = self.y_ana + self.ana.height + 110
        arac_boy = self.dekupe.boy if self.dekupe else self.foto.height if self.foto else self.kasa.boy
        self.y_rozet = self.y_kasa + arac_boy + 50

    def ciz(self, t):
        L = katman(W, H)
        lt = max(0.0, t - self.p["bas"])
        # kırmızı alarm çerçevesi
        yan = 0.55 + 0.45 * (1 if (lt % 0.5) < 0.28 else 0)
        d = ImageDraw.Draw(L)
        for i, a in enumerate((90, 50, 24)):
            d.rectangle((i * 9, i * 9, W - 1 - i * 9, H - 1 - i * 9), outline=KIRMIZI + (int(a * yan),), width=10)
        koy(L, self.etiket, SOL, self.y_etiket)
        s = darbe_olcek(lt * 0.6)
        koy_merkez(L, self.ust, SOL + self.ust.width / 2, self.y_ust + self.ust.height / 2, s=s)
        nab = 1 + 0.02 * math.sin(lt * 9)
        cx, cy = SOL + self.ana.width / 2 + 10, self.y_ana + self.ana.height / 2
        koy_merkez(L, self.ana_isik, cx, cy, s=nab, a=0.55 + 0.35 * yan)
        koy_merkez(L, self.ana, cx, cy, s=nab * (1 + 0.08 * (1 - kolay(lt / 0.22))))
        if self.dekupe:
            self.dekupe.ciz(L, ORTA_X, self.y_kasa, lt, KIRMIZI)
            koy_merkez(L, ucgen(110), ORTA_X + self.dekupe.en / 2 - 40, self.y_kasa - 10, s=1 + 0.12 * math.sin(lt * 10), a=yan)
            ik = vo.ikon(self.ikon_tur, lt, 160, self.ikon_renk)
            r = rozet(self.rozet_metin, YAZI + (255,), (60, 10, 18, 235), self.rozet_f, cizgi=KIRMIZI + (255,), ikon=ik)
            koy_merkez(L, r, ORTA_X, self.y_rozet + r.height / 2, s=1 + 0.05 * math.sin(lt * 8))
            return L
        if self.foto:
            # gerçek fotoğraf: hafif yakınlaşma, kırmızı ışık, köşede yanıp sönen uyarı
            fx, fy = ORTA_X, self.y_kasa + self.foto.height / 2
            koy_merkez(L, vo.parilti(760, KIRMIZI, 70), fx, fy, s=nab, a=0.8)
            koy_merkez(L, self.foto, fx, fy, s=1.0 + 0.03 * kolay(lt / 3.0))
            koy_merkez(L, ucgen(120), fx + self.foto.width / 2 - 70, self.y_kasa + 70, s=1 + 0.12 * math.sin(lt * 10), a=yan)
            ik = vo.ikon(self.ikon_tur, lt, 160, self.ikon_renk)
            r = rozet(self.rozet_metin, YAZI + (255,), (60, 10, 18, 235), self.rozet_f, cizgi=KIRMIZI + (255,), ikon=ik)
            koy_merkez(L, r, ORTA_X, self.y_rozet + r.height / 2, s=1 + 0.05 * math.sin(lt * 8))
            return L
        # araç: kırmızı ışık altında, motor bölümünde yanıp sönen uyarı
        kx = ORTA_X - self.kasa.govde.width / 2 + math.sin(lt * 31) * 3 * (lt < 0.9)
        koy(L, self.golge, kx - 70, self.y_kasa + self.kasa.boy - 55)
        koy_merkez(L, vo.parilti(620, KIRMIZI, 60), kx + self.kasa.govde.width * 0.78, self.y_kasa + self.kasa.boy * 0.5, s=nab)
        koy(L, self.kasa.ciz(0), kx, self.y_kasa)
        koy_merkez(L, ucgen(130), kx + self.kasa.govde.width * 0.8, self.y_kasa + self.kasa.boy * 0.12, s=1 + 0.12 * math.sin(lt * 10), a=yan)
        # ilk sorunun rozeti: hareketli ikonla
        ik = vo.ikon(self.ikon_tur, lt, 160, self.ikon_renk)
        r = rozet(self.rozet_metin, YAZI + (255,), (60, 10, 18, 235), self.rozet_f, cizgi=KIRMIZI + (255,), ikon=ik)
        koy_merkez(L, r, ORTA_X, self.y_rozet + r.height / 2, s=1 + 0.05 * math.sin(lt * 8))
        return L

    def sarsinti(self, t):
        lt = t - self.p["bas"]
        if lt < 0.35:
            g = 1 - lt / 0.35
            return (math.sin(lt * 95) * 18 * g, math.cos(lt * 80) * 12 * g)
        return (0, 0)


class SorunSahne:
    """Dev sıra numarası çarparak iner; ikon, büyük başlık, risk ve km rozetleri."""

    def __init__(self, sen, p, n):
        self.p, self.renk = p, RISK_RENK[p["risk"]]
        self.no = kenarli_yazi(Y(380), str(p["no"]), self.renk + (255,), 380, kenar=8)
        self.no_isik = parlak(self.no, self.renk, 30, 1.2)
        self.toplam = kenarli_yazi(Y(84), f"/{n}", SOLUK + (255,), 220)
        en = W - SOL - SAG + 20
        self.baslik = kenarli_yazi(sigdir(p["baslik"], en, 112, 70, satir=2), p["baslik"], YAZI + (255,), en, kenar=5)
        f = I(44, 800)
        rk = self.renk
        self.risk = rozet(f"{buyuk(p['risk'])} RİSK", ZEMIN + (255,), rk + (255,), f)
        self.km = rozet(f"{p['km'][0] // 1000}-{p['km'][1] // 1000} BİN KM", YAZI + (255,), (255, 255, 255, 24), f,
                        cizgi=(255, 255, 255, 90)) if p["km"] else None
        if p.get("motor"):   # birden çok motorlu videoda sorunun hangi motora ait olduğu öne çıkar
            self.ust = rozet(buyuk(f"{sen['arac_ad']} · {p['motor']}"), ZEMIN + (255,), AMBER + (255,), I(34, 800))
        else:
            self.ust = rozet(buyuk(sen["etiket"]), SOLUK + (255,), (255, 255, 255, 16), I(30, 700))
        self.y_no = 380
        self.y_baslik = 900
        self.y_rozet = self.y_baslik + self.baslik.height + 30

    def ciz(self, t):
        L = katman(W, H)
        lt = max(0.0, t - self.p["bas"])
        koy(L, self.ust, SOL, 292)
        # sıra numarası: 2.4x'ten çarparak iner
        g = kolay(lt / 0.16)
        s = 1 + 1.4 * (1 - g)
        cx, cy = SOL + self.no.width / 2 - 10, self.y_no + self.no.height / 2
        koy_merkez(L, self.no_isik, cx, cy, s=s, a=min(1, lt / 0.1) * 0.8)
        koy_merkez(L, self.no, cx, cy, s=s, a=min(1, lt / 0.06))
        a = kolay((lt - 0.1) / 0.2)
        koy(L, saydam(self.toplam, a), SOL + self.no.width - 40, self.y_no + self.no.height - self.toplam.height - 40)
        # ikon sağda
        gi = vo.zipla((lt - 0.05) / 0.35)
        ix, iy = W - SAG - 200, self.y_no + 250
        koy_merkez(L, vo.parilti(600, self.renk, 85), ix, iy, s=max(0.01, gi))
        koy_merkez(L, vo.ikon(self.p["ikon"], lt, 400, self.renk), ix, iy, s=max(0.01, gi))
        # başlık soldan vurur
        a = kolay((lt - 0.08) / 0.22)
        koy(L, saydam(self.baslik, a), SOL - 10 - 120 * (1 - a), self.y_baslik)
        # rozetler
        a = kolay((lt - 0.3) / 0.25)
        koy(L, saydam(self.risk, a), SOL, self.y_rozet + 30 * (1 - a))
        if self.km:
            a = kolay((lt - 0.42) / 0.25)
            koy(L, saydam(self.km, a), SOL + self.risk.width + 24, self.y_rozet + 30 * (1 - a))
        return L

    def sarsinti(self, t):
        lt = t - self.p["bas"] - 0.14
        if 0 <= lt < 0.22:
            g = 1 - lt / 0.22
            guc = 16 if self.p["risk"] == "Yüksek" else 10
            return (math.sin(lt * 90) * guc * g, math.cos(lt * 75) * guc * 0.6 * g)
        return (0, 0)


class SonSahne:
    """Kaydet + arkadaşına gönder çağrısı (ikonlar nabız gibi atar), altında Caronic kartı, adres ve hesaplar."""

    def __init__(self, sen, p, ayar):
        self.p, self.renk = p, AMBER
        parca = [x.strip() for x in re.split(r",", sen["cagri"], maxsplit=1)]
        ilk, kalan = (parca[0], parca[1]) if len(parca) == 2 else ("", parca[0])
        self.c1 = kenarli_yazi(sigdir(buyuk(ilk), 900, 140, 72, satir=2), buyuk(ilk), AMBER + (255,), 900, kenar=7, ortali=True) if ilk else None
        en = W - 2 * SOL
        self.c2 = kenarli_yazi(sigdir(kalan, en, 70, 50, satir=2), kalan[0].upper() + kalan[1:], YAZI + (255,), en, kenar=5, ortali=True)
        self.yer_imi, self.ucak = vo.yer_imi(130, AMBER), vo.ucak(130, YAZI)
        self.ad = ortali_yazi(Y(96), ayar.get("ad") or "", YAZI, en=900, satir_ara=1.0)
        adres = (ayar.get("adres") or "").replace("https://", "").rstrip("/")
        self.adres = ortali_yazi(Y(64), adres, ANA_ACIK, en=900, satir_ara=1.0) if adres else None
        hesaplar = " · ".join(gorunen for _, gorunen, _ in su.sosyal_baglantilar(ayar))
        self.sosyal = ortali_yazi(I(34, 600), hesaplar, ACIK, en=900, satir_ara=1.0) if hesaplar else None
        self.uyari = ortali_yazi(I(26, 400), "Sürücü deneyimleri ve usta yazılarından derlendi. Ekspertiz yerine geçmez.",
                                 (120, 132, 158), en=820, satir_ara=1.35)

    def ciz(self, t):
        L = katman(W, H)
        lt = max(0.0, t - self.p["bas"])
        g = vo.zipla(lt / 0.35)
        y = 330
        nab = 1 + 0.1 * max(0, math.sin(lt * 6))
        koy_merkez(L, vo.parilti(360, AMBER, 70), W / 2 - 110, y + 70, s=max(0.01, g))
        koy_merkez(L, self.yer_imi, W / 2 - 110, y + 70, s=max(0.01, g) * nab)
        ga = vo.zipla((lt - 0.12) / 0.35)
        uc = 1 + 0.1 * max(0, math.sin(lt * 6 + 1.6))
        koy_merkez(L, self.ucak, W / 2 + 110 + 14 * math.sin(lt * 4), y + 70 - 8 * math.sin(lt * 4), s=max(0.01, ga) * uc)
        y += 170
        if self.c1:
            koy_merkez(L, self.c1, W / 2, y + self.c1.height / 2, s=1 + 0.5 * (1 - kolay(lt / 0.18)), a=min(1, lt / 0.08))
            y += self.c1.height - 10
        a = kolay((lt - 0.2) / 0.3)
        koy(L, saydam(self.c2, a), (W - self.c2.width) / 2, y + 30 * (1 - a))
        y += self.c2.height + 60
        # Caronic kartı
        a = kolay((lt - 0.6) / 0.35)
        aci = 135 + (319 - 135) * kolay((lt - 0.7) / 0.9)
        koy_merkez(L, vo.isaret(190, ibre_aci=aci), W / 2, y + 95, s=max(0.01, vo.zipla((lt - 0.6) / 0.4)))
        y += 210
        koy_merkez(L, self.ad, W / 2, y + self.ad.height / 2, a=a)
        y += self.ad.height + 10
        if self.adres:
            a2 = kolay((lt - 0.8) / 0.35)
            koy_merkez(L, self.adres, W / 2, y + self.adres.height / 2, s=0.9 + 0.1 * vo.zipla((lt - 0.8) / 0.4), a=a2)
            y += self.adres.height + 10
        if self.sosyal:
            koy(L, saydam(self.sosyal, kolay((lt - 0.95) / 0.35)), (W - self.sosyal.width) / 2, y)
            y += self.sosyal.height + 30
        koy(L, saydam(self.uyari, kolay((lt - 1.1) / 0.4)), (W - self.uyari.width) / 2, max(y, 1340))
        return L

    def sarsinti(self, t):
        return (0, 0)


# ---------------------------------------------------------------- kare

@lru_cache(maxsize=4)
def flas(renk):
    return Image.new("RGBA", (W, H), renk + (255,))


def ilerleme(kare, sen, t):
    sorunlar = [p for p in sen["parcalar"] if p["tur"] == "sorun"]
    if not (sorunlar[0]["bas"] <= t < sorunlar[-1]["son"]):
        return
    d = ImageDraw.Draw(kare)
    bosluk, y = 12, 250
    en = (W - SOL - SAG - bosluk * (len(sorunlar) - 1)) / len(sorunlar)
    for i, p in enumerate(sorunlar):
        x = SOL + i * (en + bosluk)
        d.rounded_rectangle((x, y, x + en, y + 10), radius=5, fill=(255, 255, 255, 50))
        dolu = min(1, max(0, (t - p["bas"]) / (p["son"] - p["bas"])))
        if dolu > 0:
            d.rounded_rectangle((x, y, x + max(10, en * dolu), y + 10), radius=5, fill=RISK_RENK[p["risk"]] + (255,))


def kare_ciz(t, sen, sahneler, zem, alt):
    s = next((x for x in sahneler if x.p["bas"] <= t < x.p["son"]), sahneler[-1])
    lt = t - s.p["bas"]
    hiz = 900 * (1 - kolay(lt / 0.3))
    kare = zem.ciz(t, [(s.renk, 1)], hiz)
    dx, dy = s.sarsinti(t)
    L = s.ciz(t)
    sk = darbe_olcek(lt) if s.p["tur"] != "kanca" else 1.0
    if sk > 1.001:
        L = olcekle(L, sk)
        koy(kare, L, (W - L.width) / 2 + dx, (H - L.height) / 2 + dy)
    else:
        koy(kare, L, dx, dy)
    ilerleme(kare, sen, t)
    alt.ciz(kare, t)
    if s.p["tur"] != "kanca" and lt < 0.1:
        kare.alpha_composite(saydam(flas((255, 255, 255)), 0.45 * (1 - lt / 0.1)))
    return kare


def ciz_ve_kaydet(sen, ayar, mp4):
    zem, alt = kv.Zemin(), Altyazi(sen)
    sorunlar = [p for p in sen["parcalar"] if p["tur"] == "sorun"]
    n = len(sorunlar)
    sahneler = []
    for p in sen["parcalar"]:
        sahneler.append(KancaSahne(sen, p, sorunlar[0]) if p["tur"] == "kanca" else SorunSahne(sen, p, n) if p["tur"] == "sorun"
                        else SonSahne(sen, p, ayar))
    kare_say = int(round(sen["toplam"] * FPS))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "medium", "-crf", "19",
                           "-profile:v", "high", "-movflags", "+faststart", str(mp4)], stdin=subprocess.PIPE)
    for i in range(kare_say):
        ff.stdin.write(kare_ciz(i / FPS, sen, sahneler, zem, alt).convert("RGB").tobytes())
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit("ffmpeg başarısız")


def ses_dosyasi(sen, hz, yol, muzik=True):
    import yerel_ses as ys
    sesler = [(p["ses_bas"], p["dalga"], hz) for p in sen["parcalar"] if "dalga" in p]
    efekt = [(0.0, vm.darbe() * 2.2)]
    ilk = next(p for p in sen["parcalar"] if p["tur"] == "sorun")
    if ilk["ikon"] == "zincir":            # kancada zincir tıkırtısı
        efekt.append((0.05, vm.tikirti(1.6) * 1.1))
    for p in sen["parcalar"][1:]:
        efekt.append((max(0, p["bas"] - 0.2), vm.whoosh(0.3) * 1.2))
        efekt.append((p["bas"] + 0.12, vm.darbe() * (1.8 if p.get("risk") == "Yüksek" else 1.3)))
    karisim = vm.karistir(sen["toplam"], sesler, efekt, muzik_duzeyi=0.2 if muzik else 0.0)
    karisim = karisim / max(1.0, float(np.max(np.abs(karisim))) / 0.95)
    ys.yaz(karisim, vm.HZ, yol)


# ---------------------------------------------------------------- paylaşım metni

ETIKET_SINIRI = 5   # açıklamada en fazla bu kadar hashtag (kullanıcı kuralı)


def paylasim_metni(g, sen, sorunlar, metinler, ayar, ekstra_etiket):
    model, motor, marka = sen["model"], sen["motor"], g["marka"]
    arac = sen["etiket"].replace(" · ", " ")          # ör. 'BMW 3 Serisi F30 316i N13'
    etiket = lambda x: "#" + re.sub(r"[^0-9a-zçğıöşü]", "", x.lower().replace("İ", "i"))  # noqa: E731
    maddeler = "\n".join(f"{i + 1}. {kv.kisa_metin(c, g, metinler)[0]}" for i, c in enumerate(sorunlar))
    adres = (ayar.get("adres") or "").replace("https://", "").rstrip("/")
    uyari = "Bilgiler sürücü deneyimleri ve usta yazılarından derlendi. Ekspertiz yerine geçmez."
    hesap = {ad: gorunen for ad, gorunen, _ in su.sosyal_baglantilar(ayar)}
    etiketler = list(dict.fromkeys([etiket(x) for x in ekstra_etiket] + [etiket(marka + model), etiket(marka)]
                                   + ["#kroniksorun", "#ikinciel", "#arabaalırken", "#ekspertiz", "#otomobil", "#araba"]
                                   + (["#" + ayar["ad"].lower()] if ayar.get("ad") else []) + ["#reels"]))
    baslik = f"{sen['ust']}, {sen['ana'][0].lower() + sen['ana'][1:]}"
    # 100 karakter sınırı: uzun başlık kelime ortasında kesilmez, kısa biçime düşülür
    yt_baslik = next(b for b in (f"{baslik} | {arac} kronik sorunları", f"{baslik} | kronik sorunlar", baslik[:91])
                     if len(b) <= 91) + " #shorts"
    return f"""=== Instagram Reels ===
Açıklama:
{baslik} 👇

{arac} ({sen['yil']}) bakıyorsan şu {len(sorunlar)} kronik soruna dikkat:
{maddeler}

📌 {sen['cagri']}.
{f"Tüm sorunlar: {adres} (profildeki bağlantı)" if adres else ""}
{f"YouTube: {hesap['YouTube']}" if "YouTube" in hesap else ""}
{uyari}
{sen.get("foto_atif") or ""}

{" ".join(etiketler[:ETIKET_SINIRI])}

=== YouTube Shorts (istersen) ===
Başlık ({len(yt_baslik)}/100):
{yt_baslik}

Açıklama:
{arac} ({sen['yil']}) bakıyorsan şu {len(sorunlar)} kronik soruna dikkat:
{maddeler}

{sen['cagri']}.
{f"Tüm sorunlar: {adres}" if adres else ""}
{f"Instagram: {hesap['Instagram']}" if "Instagram" in hesap else ""}
{uyari}
{sen.get("foto_atif") or ""}

{" ".join(etiketler[:ETIKET_SINIRI - 1])} #shorts
"""


def coklu_secim(g, mis, etiketler, adlar, min_kaynak):
    """Aynı videoda birden çok motor: her sorun adı parçası, onu (2+ kaynakla) taşıyan ilk motordan seçilir ve
    o motorun etiketiyle işaretlenir (ekranda ve seste '... motorda' diye söylenir)."""
    if not adlar:
        sys.exit("Birden çok motorda sorunları --sorunlar ile sırasıyla seçin.")
    secilen = []
    for ad in adlar:
        for mi, et in zip(mis, etiketler):
            try:
                c = kv.secim(g, mi, 1, [], min_kaynak, [ad])[0]
            except SystemExit:
                continue
            if "genel" in c["etiketler"]:
                et = ""
            secilen.append(dict(c, motor_etiket=et))
            break
        else:
            sys.exit(f"Sorun hiçbir motorda {min_kaynak} bağımsız kaynakla bulunamadı: {ad}")
    return secilen


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("model", help="model sayfasının yolu, ör. bmw/3-serisi-2012-2019")
    ap.add_argument("--motor", required=True, help="motor adından bir parça, ör. N13")
    ap.add_argument("--ust", required=True, help="kancanın üst satırı, ör. 'Sanayiye uğramak istemiyorsan'")
    ap.add_argument("--ana", required=True, help="kancanın kırmızı büyük satırı, ör. 'Bu BMW'yi alma'")
    ap.add_argument("--kanca-ses", required=True, help="0. saniyede okunan kanca cümlesi")
    ap.add_argument("--etiket", default="", help="kancadaki model etiketi (varsayılan: marka model · motor)")
    ap.add_argument("--sorunlar", default="", help="sorun adından parçalar, '|' ile, gösterim sırasıyla; ilki kancada rozet olur")
    ap.add_argument("--adet", type=int, default=5)
    ap.add_argument("--min-kaynak", type=int, default=2)
    ap.add_argument("--cagri", default=CAGRI, help="kapanış çağrısı (ses ve ekran); virgülden önceki kısım büyük yazılır")
    ap.add_argument("--hashtag", default="", help="başa eklenecek virgüllü etiketler, ör. 'bmw,bmwf30,316i,n13'")
    ap.add_argument("--ses", default="tr_TR-fettah-medium", help="Piper modeli ya da Google sesi (tr-TR-Chirp3-HD-Charon)")
    ap.add_argument("--konusma-hizi", type=float, default=1.1, help="Google sesinde konuşma hızı")
    ap.add_argument("--kontrolsuz", action="store_true", help="sesi otomatik dinleme kontrolünden geçirme")
    ap.add_argument("--hiz", type=float, default=0.84, help="Piper konuşma süresi çarpanı; küçük = hızlı")
    ap.add_argument("--foto", default="", help="çizim yerine gösterilecek araç fotoğrafı (yalnız kullanım hakkı olan, ör. CC lisanslı)")
    ap.add_argument("--foto-atif", default="", help="paylaşım metnine eklenecek tam lisans atfı")
    ap.add_argument("--foto-atif-kisa", default="", help="fotoğrafın altına yazılacak kısa atıf")
    ap.add_argument("--muziksiz", action="store_true")
    ap.add_argument("--sessiz", action="store_true", help="seslendirmesiz önizleme")
    ap.add_argument("--ad", default="", help="dosya adı (uzantısız)")
    ap.add_argument("--cikti", required=True)
    a = ap.parse_args()
    ayar = json.loads(su.AYAR_DOSYASI.read_text(encoding="utf-8"))
    metinler = json.loads(kv.METIN_DOSYASI.read_text(encoding="utf-8"))
    gs = kv.gruplar()
    if a.model not in gs:
        sys.exit("Model bulunamadı. Benzerler: " + ", ".join([y for y in gs if a.model.split("/")[-1][:6] in y][:10]))
    g = gs[a.model]
    motor_adlari = [x.strip() for x in a.motor.split("|") if x.strip()]
    mis = []
    for ad in motor_adlari:
        uyan = [i for i, m in enumerate(g["motorlar"]) if ad.lower() in m["arac"]["motor"].lower()]
        if len(uyan) != 1:
            sys.exit(f"Motor seçin (--motor '{ad}'): " + " | ".join(m["arac"]["motor"] for m in g["motorlar"]))
        mis.append(uyan[0])
    adlar = [x.strip() for x in a.sorunlar.split("|") if x.strip()]
    if len(mis) == 1:
        sorunlar = kv.secim(g, mis[0], a.adet, [], a.min_kaynak, adlar)
    else:
        sorunlar = coklu_secim(g, mis, motor_adlari, adlar, a.min_kaynak)
    sen = senaryo(g, g["motorlar"][mis[0]], sorunlar, metinler, ayar, a)
    if not a.sessiz:
        hz = kv.seslendir(sen, a.ses, a.konusma_hizi, not a.kontrolsuz, hiz=a.hiz, canli=0.8, ritim=1.0)
    else:
        hz = None
    zaman_cizelgesi(sen)
    klasor = Path(a.cikti)
    klasor.mkdir(parents=True, exist_ok=True)
    ad = a.ad or su.kisalt(f"{g['marka']} {sen['model']} {sen['motor']}") + "-reels"
    with tempfile.TemporaryDirectory() as gec:
        sessiz_mp4 = Path(gec) / "v.mp4"
        ciz_ve_kaydet(sen, ayar, sessiz_mp4 if hz else klasor / f"{ad}.mp4")
        if hz:
            wav = Path(gec) / "s.wav"
            ses_dosyasi(sen, hz, wav, muzik=not a.muziksiz)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(sessiz_mp4), "-i", str(wav),
                            "-af", "highpass=f=60,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-14:TP=-1.5:LRA=7",
                            "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-shortest", "-movflags", "+faststart",
                            str(klasor / f"{ad}.mp4")], check=True)
    etiketler = [x.strip() for x in a.hashtag.split(",") if x.strip()]
    (klasor / f"{ad}.txt").write_text(paylasim_metni(g, sen, sorunlar, metinler, ayar, etiketler), encoding="utf-8")
    print(klasor / f"{ad}.mp4", f"{sen['toplam']} sn")


if __name__ == "__main__":
    main()
