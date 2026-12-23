"""ë-C3 videosunun sahne düzeni: açılışta toplanma, elektrik motoru, şarj girişi, vites seçici, 12 V akü, kapanış."""
import math

import numpy as np

from .ec3ic import AKU as AKU0
from .ec3ic import MY as MY0
from .ec3ic import MZ as MZ0
from .film import Kurgu, don, gec, ot, var

# açılış: katman -> (yön, kalkış dönmesi, oturma sırası). Dikey kadraj için gövde yukarı doğru açılır.
MONTAJ = {
    "teker arka": ((.62, 0, -.10), None, .05), "teker on": ((.62, 0, .10), None, .10), "ic": ((0, .52, 0), None, .20), "ekran": ((0, .52, 0), None, .20),
    "arkacamurluk": ((.50, .34, -.30), None, .32), "sarjkapak": ((.50, .34, -.30), None, .32), "arka": ((0, .06, -.50), None, .36), "camurluk": ((.55, .30, .25), None, .42),
    "arkakapi": ((.74, .42, -.12), None, .48), "onkapi": ((.74, .42, .10), None, .54), "on": ((0, .02, .52), None, .60), "bagaj": ((0, .62, -.62), None, .66),
    "kaput": ((0, .98, .34), (0, -22), .74), "cam": ((0, 1.02, .30), None, .82), "tavan": ((0, 1.50, -.05), None, .92),
}
IC = ("secici", "secici taban", "pdugme", "harfP", "harfR", "harfN", "harfD")
SURE = .82
# aracın ölçüleri; aynı düzeni kullanan başka gövde kendi sözlüğünü verir (aircrossfilm.py)
OLCU = {
    "on": (0, 0), "kabin": (0, 0),                      # ë-C3'e göre ön bölmenin ve kabinin kayması (y, z)
    "mentese": (0, 1.075, .955), "teker": (.318, 1.27), "bariyer": 0.0, "uzak": 1.0,   # teker: yarıçap, dingil yarısı; uzak: geniş planda uzaklık çarpanı
    "far": (.66, .86, 1.86), "tepe": 1.60, "igne": {"emotor": (-.10, 1.02, 1.62), "sarj": (.88, .90, -1.36), "secici": (.30, 1.30, .35), "aku": (.38, 1.06, 1.25)},
}
AD = {"emotor": "Elektrik motoru", "sarj": "Şarj girişi", "secici": "Vites seçici", "aku": "12 volt akü"}


def kur(veri, bilgi, o=OLCU):
    P = veri["parcalar"]
    son = P[-1]
    sira = [q["parca"] for q in P if q["tur"] == "sorun"]
    p1, p2, p3, p4 = (next((q for q in P if q.get("parca") == k), None) for k in AD)   # şarj sahnesi olmayabilir
    TOP = veri["toplam"]
    a1, a3, a4 = p1["bas"], p3["bas"], p4["bas"]
    a2 = p2["bas"] if p2 else a3
    (oy, oz), (ky, kz), MENTESE, (tr, tz) = o["on"], o["kabin"], o["mentese"], o["teker"]
    MY, MZ, AKU = MY0 + oy, MZ0 + oz, np.array(AKU0) + [0, oy, oz]
    KUTUP = AKU + [-.088, .080, .060]
    keser = p1["cumle"][1] + 1.62          # "kesilebiliyor"
    guncel = p1["cumle"][2]                # "Bir kısmı yazılım güncellemesiyle"
    donus = guncel + 1.75
    b1, b2 = p2["cumle"][1:3] if p2 else (1e6, 1e6)
    takma = b1 - .05                       # fiş oturur
    olmaz = b1 + 1.75                      # "şarja başlamıyor"
    kilit = b2 + .85                       # "sokette kilitli kalıyor"
    yanip = p3["cumle"][1] - .05
    carpma = p4["cumle"][1] + .52          # "Önden çarpmada"
    kopma = carpma + .95
    sase = p4["cumle"][2]
    git = TOP - 1.55
    if p2:
        s = bilgi["sarj"]
        N, B, ME, yk = np.array(s["R"])[:, 2], np.array(s["R"])[:, 1], np.array(s["mentese"]), np.array(s["agiz"])
    son_b = son["bas"]
    # sahne aralıkları: ön açık, arka/üst açık
    on1 = lambda t: var(t, a1 - .55, a1 + .75, a2 - .75, a2 + .55)  # noqa: E731   ön modül, sol çamurluk
    kap1 = lambda t: var(t, a1 - .65, a1 + .45, a2 - .70, a2 + .55)  # noqa: E731
    kap4 = lambda t: var(t, a4 - .15, a4 + 1.05, son_b - .25, son_b + .95)  # noqa: E731
    ust = lambda t: var(t, a3 - .75, a3 + .75, a4 + 1.15, a4 + 2.1)  # noqa: E731
    kesikli = lambda t: var(t, p1["cumle"][1] - .55, p1["cumle"][1] + .65, a2 - .95, a2 - .15)  # noqa: E731
    kart = lambda t: var(t, guncel - .25, guncel + .85, a2 - .95, a2 - .15)  # noqa: E731

    def patla(kat, t):
        if kat in IC:
            kat = "ic"
        m = MONTAJ.get(kat)
        if not m or t > 2.6:
            return 0.0
        b = .12 + m[2] * .95
        return 1 - gec(t, b, b + SURE)

    # rotorun açısı: hız eğrisinin toplamı
    tt = np.arange(0, TOP + .1, 1 / 240)
    hiz = np.array([var(t, p1["cumle"][1] - .9, p1["cumle"][1] + .1, keser, keser + 1.25) + var(t, donus, donus + .9, a2 + .3, a2 + .9) for t in tt]) * 330
    aci = np.cumsum(hiz) / 240
    yol = lambda t: 5.0 * max(0, t - git) ** 2 + 1.6 * max(0, t - git) ** 3  # noqa: E731

    def cek_fis(t):
        """Fişin yuvadan uzaklığı (m) ve küçük çekiştirme"""
        d = .62 * (1 - gec(t, takma - 1.45, takma)) + .75 * gec(t, a3 - .75, a3 + .25)
        for i in range(3):
            x = t - kilit - .55 - i * .52
            if 0 < x < .42:
                d += .0042 * math.sin(math.pi * x / .42) ** 2
        return d

    def carp(t):
        x = t - carpma
        if x <= 0:
            return 0.0
        v = min(1, x / .09)
        return (.105 * v - .035 * float(np.clip((x - .09) / .35, 0, 1))) * (1 - gec(t, carpma + 2.2, carpma + 3.0))

    def poz(kat, yan, t):
        M = np.eye(4)
        if kat.startswith("kiv"):
            i = int(kat[3:])
            r = np.random.default_rng(i + 3)
            x = t - kopma - .02 - r.uniform(0, .22)
            v = np.array([r.uniform(-.35, .30), r.uniform(.35, .95), r.uniform(-.10, .45)])
            return ot(*(KUTUP + [0, .012, 0] + v * max(x, 0) - np.array([0, 2.6, 0]) * max(x, 0) ** 2))
        if kat == "bariyer":
            d = 1.5 * (1 - gec(t, carpma - 1.0, carpma + .02)) if t < carpma else 0
            return ot(0, 0, .0 + d - (carp(t) if t < carpma + .6 else .07) + 2.2 * gec(t, carpma + .35, carpma + 1.35) - .47 + o["bariyer"])
        e = patla(kat, t)
        if e > 0:
            m = MONTAJ[kat if kat not in IC else "ic"]
            x, y, z = m[0]
            M = ot(x * yan * e, y * e, z * e)
            if m[1]:
                M = M @ don(m[1][0], m[1][1] * e, MENTESE)
        if kat == "kaput":
            M = M @ don(0, -66 * max(kap1(t), kap4(t)), MENTESE)
        if kat in ("on", "onmodul"):
            u = on1(t)
            M = ot(-2.6 * u, 0, .75 * u - carp(t)) @ M
        if kat == "camurluk" and yan > 0:
            M = ot(1.5 * on1(t), 0, .1 * on1(t)) @ M
        if kat == "motorkapak":
            u = kesikli(t)
            M = ot(-.55 * u, -.10 * u, .50 * gec(u, 0, .55)) @ don(2, 14 * u, (0, MY, MZ))
        if kat == "evkapak":
            u = kart(t)
            M = ot(-.62 * gec(u, .25, 1), .26 * gec(u, 0, .7), -.10 * u)
        if kat == "rotor":
            M = don(0, float(np.interp(t, tt, aci)), (0, MY, MZ))
        if kat in ("tavan", "cam"):
            M = ot(0, 2.6 * ust(t), 0) @ M
        if kat in ("onkapi", "arkakapi") and yan > 0:
            M = ot(2.3 * ust(t), 0, 0) @ M
        if kat == "bagaj":
            M = ot(0, .4 * ust(t), -2.2 * ust(t)) @ M
        if kat == "sarjkapak" and p2:
            M = M @ don(B, -128 * var(t, a2 + .85, a2 + 1.75, a3 - .15, a3 + .6), ME)
        if kat == "fis":
            d = cek_fis(t)
            M = ot(*(N * d - np.array([0, 1, 0]) * .30 * max(0, d - .06) ** 1.3))
        if kat == "kilitpim":
            M = ot(*(B * .0085 * (1 - var(t, takma + .10, takma + .35, a3 - .55, a3 - .35))))
        if kat == "secici":
            b = bilgi["secici"]["pivot"]
            q = sum(-17 * var(t, x, x + .22, x + .42, x + .75) for x in (yanip + .85, p3["cumle"][2] + .95))
            M = don(0, q, b) @ M
        if kat == "eksi":
            u = gec(t, kopma - .02, kopma + .22)
            x = max(0, t - kopma)
            u += .16 * math.exp(-5 * x) * math.sin(15 * x) if x > 0 else 0
            M = ot(-.018 * u, .040 * u, .012 * u) @ don(2, 21 * u, KUTUP + [-.05, 0, 0])
        if kat in ("teker on", "teker arka"):
            y = yol(t)
            c = (0, tr, tz if kat == "teker on" else -tz)
            M = M @ don(0, math.degrees(y / tr) + 60 * e, c)
        if t > git:
            M = ot(0, 0, yol(t)) @ M
            if not kat.startswith("teker"):   # kalkışta kıç hafifçe çöker
                x = t - git
                M = M @ don(0, -.9 * (1 - math.exp(-6 * x)), (0, .3, -tz))
        return M

    def gor(kat, yan, t):
        if kat.startswith("kiv"):
            i = int(kat[3:])
            r = np.random.default_rng(i + 3)
            x = t - kopma - .02 - r.uniform(0, .22)
            return 0 < x < .24 + .02 * (i % 6)
        if kat == "bariyer":
            return carpma - 1.0 < t < carpma + 1.35
        if kat == "fis":
            return takma - 1.45 < t < a3 + .25
        if kat in ("on", "onmodul"):
            return on1(t) < .999
        if kat == "camurluk" and yan > 0:
            return on1(t) < .999
        if kat == "motorkapak":
            return kesikli(t) < .999
        if kat == "evkapak":
            return kart(t) < .999
        if kat in ("tavan", "cam", "bagaj") or (kat in ("onkapi", "arkakapi") and yan > 0):
            return ust(t) < .999
        return True

    kirmizi, yesil, beyaz = np.array([1, .02, .01]), np.array([.03, 1, .25]), np.array([.85, .93, 1])

    def deger(t):
        nab = .5 + .5 * math.sin(t * 7.5)
        enerji = var(t, p1["cumle"][1] - .6, p1["cumle"][1], keser - .02, keser + .22) + var(t, donus - .1, donus + .3, a2, a2 + .5)
        ariza = var(t, keser + .05, keser + .45, guncel + .2, guncel + 1.0)
        yaz = var(t, guncel + .55, guncel + .9, donus + .9, donus + 1.5)
        flas = lambda a, b: 1.0 if a <= t < b else 0.0  # noqa: E731
        far = max(flas(2.12, 2.22), flas(2.34, 2.46), .55 * math.exp(-1.8 * max(0, t - 2.46)) * (t >= 2.46), flas(son_b + 1.75, son_b + 1.85), flas(son_b + 1.98, son_b + 2.1), var(t, git - .45, git - .3, 99, 100))
        sar = gec(t, takma, takma + .15) * (1 - gec(t, a3 - .3, a3))
        deneme = sar * (1 - gec(t, olmaz - .1, olmaz + .1)) * (.35 + .65 * nab)
        hata = sar * gec(t, olmaz - .05, olmaz + .1) * (.62 + .38 * math.sin(t * 5) ** 2)
        yb = yanip <= t < a4 - .3
        sonuk = yb and math.sin((t - yanip) * 2 * math.pi * 2.1) < 0
        kil = var(t, kilit - .1, kilit + .15, a3 - .6, a3 - .3) * (.55 + .45 * nab)
        d = {
            "hvkablo.faz": t * 2.1, "hvkablo.guc": 3.2 * enerji, "bakir.isik": .0001 + .85 * ariza * (.75 + .25 * nab), "led.isik": 5 + 16 * far,
            "sarjisik.irenk": beyaz * (1 - sar) + yesil * sar * (1 - gec(t, olmaz - .05, olmaz + .05)) + kirmizi * sar * gec(t, olmaz - .05, olmaz + .05), "sarjisik.isik": .5 * (1 - sar) + 5.5 * deneme + 6.5 * hata,
            "kilitpim.isik": .0001 + 7 * kil, "kartyol.isik": .0001 + 3.0 * yaz * (.55 + .45 * math.sin(t * 9)), "kartled.isik": .3 + 9 * yaz * (1 if math.sin(t * 24) > 0 else .15),
            "sasiyazi.isik": .0001 + 2.2 * var(t, sase + 1.9, sase + 2.3, son_b - .3, son_b) * (.4 + .6 * nab),
            "kursuneksi.isik": .0001 + 2.6 * var(t, kopma + .02, kopma + .2, sase - .2, sase + .6) * (.7 + .3 * nab),
        }
        for h in "RND":
            d[f"vites{h}.isik"] = .55
        d["vitesP.isik"] = (.03 if sonuk else 6.0) if yb else 1.6
        d["vitesP.irenk"] = kirmizi if yb else beyaz
        return d if p2 else {k: v for k, v in d.items() if not k.startswith(("sarjisik", "kilitpim"))}

    c1, c2 = p1["cumle"][1], p1["cumle"][2]
    g1, g2 = p3["cumle"][1], p3["cumle"][2]
    h1 = p4["cumle"][1]
    Z = lambda x, y, z: (z, x, y)  # noqa: E731
    F = lambda x, y, z: (z + oz, x, y + oy)  # noqa: E731   ön bölmedeki hedef
    I = lambda x, y, z: (z + kz, x, y + ky)  # noqa: E731, E741   kabindeki hedef
    w = o["uzak"]
    K = Kurgu()
    K.poz, K.gor, K.deger = poz, gor, deger
    K.agir, K.sicrama = {"rotor": 4.0, "hvkablo.guc": 4.0}, ("vitesP.isik", "led.isik")
    K.bilgi = {"inis": .12 + .92 * .95 + SURE, "etiket": [AD[k] for k in sira], "ariza": [dict(zip(AD, (keser, olmaz, yanip, kopma)))[k] for k in sira]}
    K.cekim = [
        dict(t=0, az=52, el=17, d=17.6 * w, h=Z(0, 1.42, .10), kay=.030, daz=-2.0, f=16),
        dict(t=.55, T=1.75, az=40, el=7.5, d=14.6 * w, h=Z(0, .72, .05), kay=.012, daz=-2.4, dd=-.012, f=16),
        dict(t=a1 - .75, T=1.75, az=34, el=23, d=3.70, h=F(.02, .60, 1.40), kay=-.006, daz=1.1, dd=-.012, f=11),
        dict(t=c1 - .45, T=1.55, az=43, el=14, d=1.72, h=F(.02, .455, 1.47), kay=-.006, daz=1.3, dd=-.010, f=9),
        dict(t=c2 - .35, T=1.45, az=30, el=37, d=1.78, h=F(0, .53, 1.46), kay=-.004, daz=-1.4, dd=-.012, f=9),
        *([dict(t=a2 - .85, T=2.15, az=122, el=10, d=3.3, h=Z(.60, .74, -1.28), kay=-.004, daz=-1.5, dd=-.03, acil=.85, f=11)] if p2 else []),
        *([dict(t=b1 - .95, T=1.45, az=112, el=12, d=1.55, h=Z(.88, .855, -1.36), kay=-.006, daz=-1.3, dd=-.012, f=9)] if p2 else []),
        *([dict(t=b2 - .30, T=1.35, az=127, el=30, d=.92, h=Z(yk[0], yk[1] + .010, yk[2]), kay=-.006, daz=-1.2, dd=-.010, f=9)] if p2 else []),
        dict(t=a3 - .65, T=2.15, az=161, el=40, d=2.05, h=I(.12, .80, .32), kay=0, daz=.8, dd=-.02, acil=.80, f=11),
        dict(t=g1 - .60, T=1.35, az=166, el=45, d=.98, h=I(.012, .60, .235), kay=-.088, daz=1.0, dd=-.012, f=9),
        dict(t=g1 + 1.75, T=1.45, az=172, el=27, d=1.95, h=I(.27, .94, .60), kay=.034, daz=.8, dd=-.012, f=11),
        dict(t=g2 - .15, T=1.45, az=160, el=41, d=1.02, h=I(.012, .62, .26), kay=-.080, daz=.8, dd=-.010, f=9),
        dict(t=a4 - .60, T=2.35, az=24, el=29, d=2.05, h=F(.22, .78, 1.22), kay=-.004, daz=1.0, dd=-.02, acil=.75, yay=10, f=11),
        dict(t=h1 - .35, T=1.10, az=47, el=24, d=4.3, h=F(0, .66, 1.72), kay=-.004, daz=.6, f=14),
        dict(t=carpma + .22, T=.95, az=14, el=33, d=1.02, h=Z(KUTUP[0] + .035, KUTUP[1] - .015, KUTUP[2]), kay=-.006, daz=-1.6, dd=-.012, f=9),
        dict(t=sase - .25, T=1.50, az=14, el=47, d=.88, h=F(.297, .895, 1.765), kay=.010, daz=1.4, dd=-.012, f=10),
        dict(t=son_b - .35, T=2.20, az=44, el=9, d=16.2 * w, h=Z(0, .72, 0), kay=.016, daz=-1.4, f=16),
        dict(t=son["cumle"][1] - .9, T=2.4, az=30, el=6, d=15.2 * w, h=Z(0, .72, 0), kay=.016, daz=-1.2, f=16),
    ]

    def sarsinti(t):
        x = t - carpma
        if x <= 0 or x > 1:
            return (0, 0, 0)
        w = .030 * math.exp(-7 * x)
        return (w * math.sin(70 * x), .5 * w * math.sin(56 * x + 1), .7 * w * math.sin(63 * x))
    K.sarsinti = sarsinti
    K.isik = [("bolme", (2.55 + oz, .75, 1.95 + oy), (1.30 + oz, .05, .55 + oy), (1.5, .8), lambda t: 34 * max(on1(t), kap4(t))), ("bolme sag", (2.2 + oz, -1.0, 1.5 + oy), (1.40 + oz, .05, .55 + oy), (.9, .5), lambda t: 14 * max(on1(t), kap4(t))), ("kabin", (-.5 + kz, .2, 2.3 + ky), (.35 + kz, .05, .6 + ky), (1.2, 1.2), lambda t: 34 * ust(t))]
    yer = {"emotor": np.array([.02, MY + .02, MZ + .06]), "sarj": yk if p2 else None, "secici": np.array(bilgi["secici"]["odak"]), "aku": KUTUP}
    odak, igne = [yer[k] for k in sira], [o["igne"][k] for k in sira]
    fx, fy, fz = o["far"]

    def nokta(t):
        e = max(patla("tavan", t), 0) * 1.5
        d = {"tepe": (0, o["tepe"] + e, -.2)}
        d.update({f"odak{i + 1}": tuple(v) for i, v in enumerate(odak)})
        d.update({f"igne{i + 1}": v for i, v in enumerate(igne)})
        z = yol(t)
        d["far1"], d["far2"] = (fx, fy, fz + z), (-fx, fy, fz + z)
        return d
    K.nokta = nokta
    return K
