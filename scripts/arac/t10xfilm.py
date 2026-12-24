"""Togg T10X videosunun sahne düzeni: açılışta toplanma; gövde kalkar, batarya görünür, ekranlar kapanıp açılır; araç üstü şarj cihazı; 12 V akü; şarj girişi; kapanış."""
import math

import numpy as np

from .ec3film import MONTAJ, SURE
from .film import Kurgu, don, gec, ot, var
from .t10x import AKU, BAT, OBC

AD = {"enerji": "Yüksek gerilim bataryası", "obc": "Araç üstü şarj cihazı", "aku12": "12 volt akü", "sarj": "Şarj girişi"}
MENTESE = (0, 1.150, 1.105)                            # kaput menteşesi
TR, TZ = .368, 1.445                                   # teker yarıçapı, dingil yarısı
TABAN = ("batarya", "batkapak", "tahrik", "rotor", "teker on", "teker arka", "ucgen", "fis", "bariyer")   # gövde kalkınca yerde kalanlar
KALKIS = 1.50
EKRAN = {"ui1": .9, "ui2": .9, "ui3": .9, "ui4": 1.2, "ui5": 1.0, "ui6": 2.2, "isikyazi": 2.2, "ambiyans": 4.0}
KOL = {"kapikolu on": "onkapi", "kapikolu arka": "arkakapi"}


def kur(veri, bilgi):
    P = veri["parcalar"]
    son = P[-1]
    sira = [q["parca"] for q in P if q["tur"] == "sorun"]
    p1, p2, p3, p4 = (next(q for q in P if q.get("parca") == k) for k in AD)
    TOP = veri["toplam"]

    def soz(p, ek, n=0):                               # sözcüğün başladığı an
        return [k[1] for k in p["kelimeler"] if k[0].lower().startswith(ek)][n]
    a1, a2, a3, a4, son_b = p1["bas"], p2["bas"], p3["bas"], p4["bas"], son["bas"]
    b1, c1 = p1["cumle"][1:3]
    kapan, acil_ = soz(p1, "kapan"), soz(p1, "açıl")
    b2, c2 = p2["cumle"][1:3]
    tak1, kes, hizli = soz(p2, "istasyon"), soz(p2, "kesil") + .12, soz(p2, "hızlı")
    b3, c3 = p3["cumle"][1:3]
    bitis, kilitli, guc = soz(p3, "bitin") + .25, soz(p3, "kilit"), soz(p3, "güç") + .35
    b4, c4 = p4["cumle"][1:3]
    tak2, olmaz, kilit = b4 + .15, soz(p4, "başlamıyor") + .1, soz(p4, "kilit")
    git = TOP - 1.55
    s = bilgi["sarj"]
    N, B, ME, yk = np.array(s["R"])[:, 2], np.array(s["R"])[:, 1], np.array(s["mentese"]), np.array(s["agiz"])
    obc = np.array(OBC) + [0, .02, 0]
    aku = np.array(AKU) + [0, .09, .03]

    kalk = lambda t: var(t, a1 - .45, a1 + .95, b1 - .95, b1 + .25)  # noqa: E731   gövde yukarıda
    kapakac = lambda t: var(t, a1 + .05, a1 + 1.35, b1 - 1.05, b1 + .10)  # noqa: E731   batarya kapağı
    ust = lambda t: var(t, b1 - 1.05, b1 - .05, c1 - .75, c1 + .35)  # noqa: E731   tavan ve camlar açık
    kaput = lambda t: var(t, a2 - .55, a2 + .55, kilitli - 1.15, kilitli - .15)  # noqa: E731
    surus = lambda t: var(t, c3 - .85, c3 - .10, guc, guc + 1.5)  # noqa: E731   aküde güç kesilmesi: tekerler yavaşlar
    tt = np.arange(0, TOP + .1, 1 / 240)
    aci = np.cumsum([surus(t) * 560 for t in tt]) / 240
    yol = lambda t: 5.0 * max(0, t - git) ** 2 + 1.6 * max(0, t - git) ** 3  # noqa: E731

    def patla(kat, t):
        m = MONTAJ.get(KOL.get(kat, kat))
        if not m or t > 2.6:
            return 0.0
        b = .12 + m[2] * .95
        return 1 - gec(t, b, b + SURE)

    def ekran(t):
        """Ekranların parlaklığı: iki kez kapanıp açılır; akü bitince de söner"""
        if b1 - 1 < t < c1 + .6:
            if kapan - .02 <= t < acil_ - .10 or acil_ + .32 <= t < acil_ + .62:
                return 0.0
            return 1.0
        return 0.0 if bitis <= t < a4 else 1.0

    def dortlu(t):
        return 1.0 if c1 - .3 < t < a2 and math.sin((t - c1) * 2 * math.pi * 1.45) > 0 else 0.0

    def cek_fis(t):
        d = .70 * (1 - gec(t, tak1 - 1.35, tak1)) + .80 * gec(t, c2 - .55, c2 + .35) if t < a3 else .70 * (1 - gec(t, tak2 - 1.35, tak2)) + .80 * gec(t, son_b - .75, son_b + .2)
        for i in range(3):
            x = t - kilit - .45 - i * .50
            if 0 < x < .42:
                d += .0045 * math.sin(math.pi * x / .42) ** 2
        return d

    def poz(kat, yan, t):
        M = np.eye(4)
        ana = KOL.get(kat, kat)
        e = patla(kat, t)
        if e > 0:
            m = MONTAJ[ana]
            x, y, z = m[0]
            M = ot(x * yan * e, y * e, z * e)
            if m[1]:
                M = M @ don(m[1][0], m[1][1] * e, MENTESE)
        if kat == "kaput":
            M = M @ don(0, -64 * kaput(t), MENTESE)
        if kat == "batkapak":
            M = ot(0, (KALKIS - .10) * kapakac(t), 0)      # gövdenin altına yapışık kalkar
        if kat not in TABAN:
            u = kalk(t)
            M = ot(0, KALKIS * u, 0) @ don(0, -2.2 * math.sin(math.pi * u), (0, .6, -.5)) @ M
        if kat in ("tavan", "cam"):
            M = ot(0, 2.6 * ust(t), 0) @ M
        if kat == "bagaj":
            M = ot(0, .4 * ust(t), -2.2 * ust(t)) @ M
        if kat == "sarjkapak":
            M = M @ don(B, 128 * (var(t, b2 - .35, b2 + .45, a3 + .3, a3 + 1.0) + var(t, a4 + .35, a4 + 1.15, son_b - .15, son_b + .6)), ME)
        if kat == "fis":
            d = cek_fis(t)
            M = ot(*(N * d - np.array([0, 1, 0]) * .30 * max(0, d - .06) ** 1.3))
        if kat == "kilitpim":
            M = ot(*(B * .0085 * (1 - var(t, tak2 + .10, tak2 + .35, son_b - .95, son_b - .75))))
        if kat == "kapikolu on" and yan < 0:           # kilitli kapının kolu çekilir, açılmaz
            for i in range(3):
                x = t - kilitli - .10 - i * .42
                if 0 < x < .36:
                    M = M @ ot(-.016 * math.sin(math.pi * x / .36) ** 2, 0, 0)
        if kat == "ucgen":
            M = ot(0, .9 * (1 - gec(t, c1 - .15, c1 + .45)), 0)
        if kat in ("teker on", "teker arka"):
            y = yol(t)
            c = (0, TR, TZ if kat == "teker on" else -TZ)
            M = M @ don(0, math.degrees(y / TR) + 60 * e + float(np.interp(t, tt, aci)), c)
        elif kat not in TABAN and c3 - 1 < t < a4 + .2:  # sürüşte hafif salınım, güç kesilince burun öne çöker
            u, x = surus(t), max(0, t - guc)
            M = ot(0, .0035 * u * math.sin(t * 21), 0) @ don(0, .85 * math.exp(-1.6 * x) * math.sin(min(x * 3.2, math.pi)), (0, .35, 0)) @ M
        if t > git and kat != "ucgen":
            M = ot(0, 0, yol(t)) @ M
            if not kat.startswith("teker"):
                M = M @ don(0, -.9 * (1 - math.exp(-6 * (t - git))), (0, .3, -TZ))
        return M

    def gor(kat, yan, t):
        if kat == "bariyer" or kat.startswith("kiv"):
            return False
        if kat == "fis":
            return tak1 - 1.35 < t < c2 + .35 or tak2 - 1.35 < t < son_b + .2
        if kat == "dortlu":
            return dortlu(t) > 0
        if kat == "ucgen":
            return c1 - .15 < t < a2 - .1
        if kat in ("uyari", "uyari2"):
            return b1 + .12 <= t < c1 + .6 and ekran(t) > 0 and (kat == "uyari" or t >= acil_ - .1 or math.sin((t - b1) * 9) > -.2)
        if kat in ("tavan", "cam", "bagaj"):
            return ust(t) < .999
        return True

    kirmizi, yesil, beyaz = np.array([1, .02, .01]), np.array([.03, 1, .25]), np.array([.85, .93, 1])

    def deger(t):
        nab = .5 + .5 * math.sin(t * 7.5)
        flas = lambda a, b: 1.0 if a <= t < b else 0.0  # noqa: E731
        far = max(flas(2.12, 2.22), flas(2.34, 2.46), .55 * math.exp(-1.8 * max(0, t - 2.46)) * (t >= 2.46), flas(son_b + 1.75, son_b + 1.85), flas(son_b + 1.98, son_b + 2.1), var(t, git - .45, git - .3, 99, 100), var(t, c3 - .9, c3 - .6, guc - .02, guc + .03))
        sonuk = guc <= t < a4 + .2                      # farlar söner
        dort = dortlu(t)
        # akım: batarya -> motor (gövde kalkıkken), giriş -> şarj cihazı (ilk fiş)
        akim = max(var(t, a1 + .9, a1 + 1.5, b1 - 1.5, b1 - .9), var(t, tak1 + .15, tak1 + .45, kes - .02, kes + .15))
        sar1, sar2 = var(t, tak1, tak1 + .15, c2 - .5, c2 - .2), var(t, tak2, tak2 + .15, son_b - .8, son_b - .4)
        iyi = var(t, tak1 + .1, tak1 + .3, kes - .05, kes + .05)
        hata = sar1 * gec(t, kes - .03, kes + .1) + sar2 * gec(t, olmaz - .05, olmaz + .1)
        ren = beyaz * (1 - min(1, iyi + hata)) + yesil * iyi + kirmizi * min(1, hata)
        obcs = max(var(t, a2 + .5, a2 + 1.1, b2 - .8, b2 - .3) * (.20 + .30 * nab), var(t, kes, kes + .25, c2 - .6, c2) * (.55 + .45 * nab))
        ac_, dc_ = var(t, c2 + .15, c2 + .45, a3 - .5, a3), var(t, hizli - .15, hizli + .15, a3 - .5, a3)
        dolu = 5 - 4 * float(np.clip((t - b3 - .35) / (bitis - b3 - .55), 0, 1)) if t < a4 else 5
        d = {
            "hvkablo.faz": t * 2.1, "hvkablo.guc": 3.2 * akim, "led.isik": .0001 if sonuk else 5 + 16 * far, "sinyal.isik": .0001 + 1.8 * dort, "kolboya.isik": .0001 + 1.6 * var(t, kilitli - .2, kilitli + .1, c3 - .7, c3 - .2) * nab,
            "sarjisik.irenk": ren, "sarjisik.isik": .5 + 4.5 * iyi * (.6 + .4 * nab) + sar2 * (1 - gec(t, olmaz - .1, olmaz)) * 4.5 * nab + min(1, hata) * 6.0 * (.62 + .38 * math.sin(t * 5) ** 2),
            "obc.isik": .0001 + 1.15 * obcs, "acisik.irenk": kirmizi, "acisik.isik": .0001 + 5 * ac_, "dcisik.irenk": yesil, "dcisik.isik": .0001 + 6 * dc_ * (.6 + .4 * nab),
            "kilitpim.isik": .0001 + 7 * var(t, kilit - .1, kilit + .15, son_b - .9, son_b - .6) * (.55 + .45 * nab),
            "bakir.isik": .0001 + .55 * var(t, a1 + 1.1, a1 + 1.7, b1 - 1.3, b1 - .8) * (.5 + .5 * nab),
        }
        q = ekran(t)
        for k, v in EKRAN.items():
            d[f"{k}.isik"] = .0001 + v * q
        son_yan = t >= bitis - .25 and t < a4
        for i in range(5):
            a = float(np.clip(dolu - i, 0, 1)) if not (son_yan and i == 0) else (1.0 if math.sin((t - bitis) * 2 * math.pi * 2.2) > 0 else 0.0)
            d[f"dolu{i}.isik"] = .02 + 3.2 * (1.0 if a > .5 else 0.0)
            d[f"dolu{i}.irenk"] = kirmizi if dolu < 2.5 else np.array([1, .45, .02]) if dolu < 3.5 else np.array([.03, 1, .2])
        return d

    Z = lambda x, y, z: (z, x, y)  # noqa: E731
    K = Kurgu()
    K.poz, K.gor, K.deger = poz, gor, deger
    K.agir, K.sicrama = {"hvkablo.guc": 4.0}, ("led.isik", "ui1.isik", *[f"dolu{i}.isik" for i in range(5)])
    K.bilgi = {"inis": .12 + .92 * .95 + SURE, "etiket": [AD[k] for k in sira], "ariza": [dict(zip(AD, (kapan, kes, bitis, olmaz)))[k] for k in sira]}
    K.cekim = [
        dict(t=0, az=-50, el=17, d=19.2, h=Z(0, 1.42, .10), kay=.030, daz=2.0, f=16),
        dict(t=.55, T=1.75, az=-38, el=7.5, d=16.2, h=Z(0, .74, .05), kay=.012, daz=2.4, dd=-.012, f=16),
        # gövde kalkar, batarya
        dict(t=a1 - .60, T=1.70, az=-42, el=17, d=17.2, h=Z(0, 1.42, .05), kay=.010, daz=-1.6, dd=-.03, f=14),
        # kabin
        dict(t=b1 - .95, T=1.60, az=-166, el=31, d=2.70, h=Z(.20, 1.02, .72), kay=0, daz=-.8, dd=-.02, acil=.55, f=11),
        dict(t=kapan - .75, T=1.10, az=-172, el=31, d=1.95, h=Z(.27, 1.07, .78), kay=0, daz=-1.0, dd=-.012, f=11),
        # yolda kalma
        dict(t=c1 - .60, T=1.45, az=-155, el=10, d=15.8, h=Z(-.10, .66, -1.0), kay=.012, daz=1.6, dd=-.012, f=16),
        # şarj cihazı
        dict(t=a2 - .75, T=1.75, az=-28, el=36, d=2.75, h=Z(-.10, .84, 1.36), kay=0, daz=-1.2, dd=-.015, acil=.20, f=11),
        dict(t=b2 - .55, T=1.45, az=-71, el=32, d=3.55, h=Z(-.58, .80, 1.08), kay=0, daz=-1.4, dd=-.02, f=12),
        dict(t=c2 - .35, T=1.35, az=-101, el=9, d=1.02, h=Z(yk[0], yk[1] - .020, yk[2]), kay=0, daz=-1.4, dd=-.010, f=10),
        # 12 V akü
        dict(t=a3 - .55, T=1.70, az=-18, el=38, d=1.95, h=Z(.26, .86, 1.36), kay=0, daz=2.2, dd=-.02, acil=.55, f=11),
        dict(t=b3 - .30, T=1.10, az=-8, el=47, d=1.12, h=Z(aku[0], aku[1], aku[2]), kay=0, daz=1.0, dd=-.015, f=10),
        dict(t=kilitli - .95, T=1.15, az=-98, el=7, d=2.35, h=Z(-.90, .955, .10), kay=0, daz=-1.6, dd=-.012, acil=.45, f=11),
        dict(t=c3 - .80, T=1.35, az=-46, el=6, d=17.0, h=Z(0, .74, .05), kay=.012, daz=-1.8, dd=-.010, f=16),
        # şarj girişi
        dict(t=a4 - .55, T=1.75, az=-74, el=13, d=3.2, h=Z(-.80, .74, .98), kay=0, daz=-1.4, dd=-.03, f=11),
        dict(t=b4 - .75, T=1.35, az=-83, el=13, d=1.50, h=Z(yk[0] - .02, yk[1] - .015, yk[2]), kay=0, daz=1.0, dd=-.014, f=10),
        dict(t=c4 - .35, T=1.25, az=-70, el=31, d=.92, h=Z(yk[0], yk[1] + .010, yk[2]), kay=0, daz=1.0, dd=-.010, f=9),
        dict(t=son_b - .35, T=2.10, az=-44, el=9, d=17.0, h=Z(0, .74, 0), kay=.016, daz=1.4, f=16),
        dict(t=son["cumle"][1] - .9, T=2.4, az=-30, el=6, d=16.0, h=Z(0, .74, 0), kay=.016, daz=1.2, f=16),
    ]
    K.isik = [
        ("bolme", (2.75, -.75, 2.05), (1.38, -.10, .80), (1.5, .8), lambda t: 32 * kaput(t)), ("bolme sol", (2.35, 1.0, 1.65), (1.40, .25, .80), (.9, .5), lambda t: 13 * kaput(t)),
        ("kabin", (-.4, -.2, 2.4), (.5, .05, .8), (1.2, 1.2), lambda t: 24 * ust(t)), ("taban", (.6, -1.6, 2.3), (0, 0, .3), (2.4, 1.0), lambda t: 60 * kalk(t)),
    ]
    yer = {"enerji": np.array([-.18, BAT[2] + .05, .10]), "obc": obc, "sarj": yk, "aku12": aku}
    ig = {"enerji": (-.93, .33, -.10), "obc": (-.16, 1.085, 1.55), "aku12": (.34, 1.090, 1.42), "sarj": tuple(np.array(s["P"]))}

    def nokta(t):
        e = max(patla("tavan", t), 0) * 1.5
        z = yol(t)
        d = {"tepe": (0, 1.66 + e, -.2), "far1": (.76, .93, 2.10 + z), "far2": (-.76, .93, 2.10 + z)}
        d.update({f"odak{i + 1}": tuple(yer[k]) for i, k in enumerate(sira)})
        d.update({f"igne{i + 1}": ig[k] for i, k in enumerate(sira)})
        return d
    K.nokta = nokta
    return K
