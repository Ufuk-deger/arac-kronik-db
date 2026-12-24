"""Bütün araçların ortak kurucusu: ölçü dosyasındaki (t10x.py, duster.py ...) çizgilerden paneller, camlar, kapılar, teker, ayna, silecek, plaka.

Ölçü dosyası: G (ana yüzey, yuzey.py), P (panel çizgileri), on_yuz(a), arka_yuz(a), ic(a), BOYA, CAM. Görünüşler kur.py'deki gibi: O ön, A arka, Y yan, U üst.
"""
import numpy as np

from . import detay as d
from . import mek as m
from .kur import A, HEP, O, U, Y, Ag, Arac, Bolge, birlestir, cizgi, daire


def a_f(b, pay=0.0):
    """Ag.kes'e verilecek uzaklık: bölgeyi ağın kendi noktalarında hesaplar"""
    return lambda g: b.f(g) + pay


def daire_p(cx, cy, r, n=32, ry=None):
    return [[cx + r * np.cos(t), cy + (ry or r) * np.sin(t)] for t in np.linspace(0, 2 * np.pi, n + 1)[:-1]]


class Kurucu(Arac):
    def lev(self, ad, kt, mal, gor, p, h0, h1, tek=0, **k):
        """Yüzeye oturan kenarı yuvarlatılmış levha"""
        self.ekle(ad, kt, mal, d.sar(self, gor, d.levha(p, h0, h1, **k)), tek)

    def yer_ac(self, ad, kt, b):
        """Yuva açılan bölgeyi panellerden düşer"""
        self.panel(ad + " yer", kt, "plastik", b, 9)

    def oyuk(self, ad, kt, mal, b, derin, dip=None):
        self.yuva(ad, kt, mal, b, derin, dip)
        self.yer_ac(ad, kt, b)

    def izgara(self, ad, kt, mal, gor, seg, en, alt, ust, b, pay=0.0):
        """Bölgeyle kırpılmış çubuklar"""
        self.ekle(ad, kt, mal, d.cubuklar(self, gor, seg, en, alt, ust).kes(a_f(b, pay)).kes(lambda g: -g.P[:, 0]))

    def camla(self, ad, kt, b, mal, cer, yuk=0.0, bos=.0025, serit="piyano"):
        g = self.bolge(b, bos)
        ici = b.pay(cer)
        self.ekle(ad + " serit", kt, serit, g.kes(-ici.f(g)).kay(yuk).etek(.002, .010))
        self.ekle(ad, kt, mal, g.kes(ici.f(g)).kay(yuk))
        self.yer_ac(ad, kt, b)

    def donustur(self, f, sx=1.0, dy=0.0, dz=0.0, at=(), kat=()):
        """f(a) ile eklenen parçaları (ë-C3 ölçüsünde yazılmış iç parçalar) bu araca taşır; at: ad başı, kat: katman adı atılır"""
        n, y = len(self.parca), len(self.yazilar)
        f(self)
        yeni, self.parca[n:] = self.parca[n:], []
        for ad, kt, mal, ag, tek in yeni:
            if ad.startswith(tuple(at)) and at or kt in kat:
                continue
            ag.P = ag.P * [sx, 1, 1] + [0, dy, dz]
            self.parca.append((ad, kt, mal, ag, tek))
        yy, self.yazilar[y:] = self.yazilar[y:], []
        for ad, kt, met, boy, mal, yer, R in yy:
            if ad.startswith(tuple(at)) and at or kt in kat:
                continue
            self.yazilar.append((ad, kt, met, boy, mal, (yer[0] * sx, yer[1] + dy, yer[2] + dz), R))


def kur(C):
    G, P = C.G, C.P
    a = Kurucu(G)
    ak = G["aks"]
    L = a.ekle
    # ---- çamurluk içleri
    ic = Bolge(lambda g: np.minimum(np.hypot(g.P[:, 2] - ak["on"], g.P[:, 1] - ak["y"]), np.hypot(g.P[:, 2] - ak["arka"], g.P[:, 1] - ak["y"])) - ak["yuva"] - .006)
    ic = ic | Bolge(lambda g: np.where((g.N[:, 0] < -.5) & (g.P[:, 0] > .3), -1.0, 1.0))
    a.panel("davlumbaz", "govde", "plastik", ic, 0, .0005, derin=.001)
    C.on_yuz(a)
    C.arka_yuz(a)

    # ---- boyasız plastikler
    if P.get("camurlukplastik"):
        w = P["camurlukplastik"]
        for ad, z0 in (("on", ak["on"]), ("arka", ak["arka"])):
            b = daire(z0, ak["y"], ak["yuva"] + w)
            for kt, bb in ((("camurluk", b & Y(P["ontampon"])) if 0 else ("govde", b),)):
                a.panel(f"camurluk plastik {ad}", kt, "plastik", bb & cizgi(1, .2, -1), .0012, .0045, .007, derin=.02)
    if P.get("onalt"):
        a.panel("on dudak", "on", "plastik", P["onalt"](), .0012, .004, .003)
    if P.get("arkaalt"):
        a.panel("arka dudak", "arka", "plastik", P["arkaalt"](), .0015, .004, .003)
    if P.get("marspiyel"):
        a.panel("marspiyel", "marspiyel", P.get("marspiyelmal", "plastik"), Y(P["marspiyel"]), .0015, .005, .005)

    # ---- camlar
    oncam = O(P["oncam"], z=P.get("oncamz", .05))
    arkacam = A(P["arkacam"], z=P.get("arkacamz", -.9))
    dlo = Y(P["dlo"]) & Bolge(lambda g: .35 - g.N[:, 0])
    a.camla("on cam", "cam", oncam, "cam", .034)
    a.camla("arka cam", "bagaj", arkacam, "camkoyu", .030)
    camlar = [("on kapi cami", "onkapi", Y(P["camon"]), "cam"), ("arka kapi cami", "arkakapi", Y(P["camarka"]), "camkoyu")]
    if P.get("kelebek"):
        camlar.append(("kelebek cam", P.get("kelebekkat", "arkacamurluk"), Y(P["kelebek"]), "camkoyu"))
    for ad, kt, b, mal in camlar:
        a.camla(ad, kt, b, mal, .009, -.005)
    onk, ark = Y(P["onkapi"]), Y(P["arkakapi"])
    yanlik = Bolge(lambda g: .25 - g.N[:, 0])
    if P.get("cita"):   # cam çevresindeki parlak çıta
        w = P["cita"]
        for ad, kt, b in (("on", "onkapi", onk), ("arka", "arkakapi", ark), ("arka2", "arkacamurluk", HEP)):
            a.panel(f"cita {ad}", kt, P.get("citamal", "krom"), (dlo - dlo.pay(w)) & b & (Bolge(lambda g: g.P[:, 1] - P["citaust"]) if P.get("citaust") else HEP), .0004, .0018, .0025, derin=.006)
    a.panel("on kapi cerceve", "onkapi", "piyano", dlo & onk, .0012, .003)
    a.panel("arka kapi cerceve", "arkakapi", "piyano", dlo & ark, .0012, .003)
    a.panel("kelebek cerceve", "arkacamurluk", "piyano", dlo, .0012, .003)

    # ---- tavan ve boyalı paneller
    tavan = U(P["tavan"], y=P["tavany"])
    if P.get("tavancam"):
        a.panel("tavan cam", "tavan", "tavancam", U(P["tavancam"], y=P["tavany"]), .002, .003, .0)
    a.panel("tavan", "tavan", P.get("tavanmal", "boya"), tavan, .0025, .004)
    a.panel("kaput", "kaput", "boya", U(P["kaput"], y=P["kaputy"]) & cizgi(1, P["kaputy"], -1), .0022, .0035, .001)
    a.panel("on tampon", "on", "boya", Y(P["ontampon"]))
    for ad, kt, z, y, w in P["kol"]:
        kb = [[z - w, y - .004], [z - w * .8, y - .021], [z + w * .8, y - .017], [z + w, y + .004], [z + w * .8, y + .021], [z - w * .8, y + .017]]
        a.oyuk(f"kol yuva {ad}", kt, "boya", Y(kb), .018)
        a.lev(f"kol {ad}", f'{P["kolkat"]} {ad}' if P.get("kolkat") else kt, P.get("kolmal", "boya"), "Y", [[z - w * .95, y - .002], [z - w * .8, y - .0115], [z + w * .8, y - .0095], [z + w * .95, y + .004], [z + w * .82, y + .012], [z - w * .82, y + .011]], .004, .024, pah=.006, yumusak=1, adim=5)
    a.panel("on kapi", "onkapi", "boya", onk & yanlik)
    a.panel("arka kapi", "arkakapi", "boya", ark & yanlik)
    a.panel("camurluk", "camurluk", "boya", Y(P["camurluk"]) & cizgi(1, .2, -1) & yanlik, tek="L" if P.get("sarj") else 0, al=not P.get("sarj"))
    if P.get("sarj"):   # şarj kapağı sağ ön çamurlukta
        z, y, w, h = P["sarj"]
        sk = Y([[*q, 1] for q in m.yuvarlak(w, h, .022, m=(z, y))])
        a.yuva("sarj yuvasi", "camurluk", "plastik", sk, .052, tek="R")
        a.panel("sarj kapagi", "sarjkapak", "boya", sk, .0016, tek="R")
        a.panel("camurluk", "camurluk", "boya", Y(P["camurluk"]) & cizgi(1, .2, -1) & yanlik, tek="R")
    a.panel("bagaj", "bagaj", "boya", A(P["bagaj"], z=P.get("bagajz", -1.5)))
    a.panel("arka tampon", "arka", "boya", A(P["arkatampon"], z=ak["arka"] - .15) & cizgi(2, P.get("tamponz", ak["arka"] - ak["yuva"] + .02)))
    a.panel("arka camurluk", "arkacamurluk", "boya", cizgi(2, P["direkz"]) & cizgi(1, .3, -1))
    a.panel("direk", "govde", "boya", cizgi(1, P["tavany"] - .35, -1) & cizgi(2, 1.6))
    a.panel("alt kapak", "altkapak", "plastik", cizgi(1, P.get("alty", .36)) & cizgi(2, ak["on"] - ak["yuva"]) & cizgi(2, ak["arka"] + ak["yuva"], -1), 0)
    a.panel("kalan", "govde", "plastik", HEP, 0)

    # ---- iç kaplama
    acik = oncam.pay(.026) | arkacam.pay(.022)
    for _, _, b, _ in camlar:
        acik = acik | b.pay(.002)
    if P.get("tavancam"):
        acik = acik | U(P["tavancam"], y=P["tavany"])
    g = a.ag.kes(-acik.f(a.ag))
    g = g.kes(P["icalt"] - g.P[:, 1])
    g = g.kes(np.maximum(g.P[:, 2] - P["icon"], P["icarka"] - g.P[:, 2])).kay(-.028)
    L("ic kaplama", "tavan", "ictavan", g.kes(P["bel"] - .04 - g.P[:, 1]).kes(lambda q: .15 - (q.P[:, 1] - P["tavany"])) if 0 else g.kes(P["tavany"] - .06 - g.P[:, 1]))
    L("ic kaplama direk", "govde", "ictrim", g.kes(P["bel"] - .04 - g.P[:, 1]).kes(lambda q: q.P[:, 1] - P["tavany"] + .06))
    alt = g.kes(g.P[:, 1] - P["bel"] + .045)
    kz = P["kapiz"]
    for ad, z0, z1 in (("onkapi", kz[1] + .012, kz[0]), ("arkakapi", kz[2], kz[1] - .012)):
        L("ic kaplama " + ad, ad, "ictrim", alt.kes(np.maximum(alt.P[:, 2] - z1, z0 - alt.P[:, 2])).etek(.004, .012))
    kb = U(P["kaput"], y=P["kaputy"]) & cizgi(1, P["kaputy"], -1)
    L("kaput ic", "kaput", "govdeic", a.bolge(kb, .004).kay(-.016).ters())
    L("kaput yalitim", "kaput", "kece", a.bolge(kb, .085).kay(-.017).etek(.001, .004).ters())

    C.ic(a)
    ayna(a, *P["ayna"], mal=P.get("aynamal", "boya"))
    silecek(a, P["silecek"])
    if P.get("ray"):
        ray(a, **P["ray"])
    if P.get("ruzgarlik"):
        ruzgarlik(a, **P["ruzgarlik"])
    if P.get("anten"):
        y, z = P["anten"]
        L("anten", "tavan", P.get("antenmal", "piyano"), d.normal(*(lambda q: (q.P * [1, 1, 1] + [0, 0, 0], q.T))(m.boru([(0, y - .01, z + .07), (0, y + .012, z + .03), (0, y + .040, z - .03), (0, y + .058, z - .075)], lambda u: (.020 - .015 * u, .030 - .012 * u, 2.4)))), 1)
    a.plaka = []
    for ad, kt, y, z, yon, egim in P["plaka"]:
        plaka(a, ad, kt, y, z, yon, egim)
    C.teker(a)
    if hasattr(C, "son"):
        C.son(a)
    return a


def ayna(a, M, der=8, boy=(.112, .078, .070), ayak=None, mal="boya"):
    """Dış ayna: M gövde merkezi (x, y, z)"""
    R = d.donme(1, der)
    g = d.kutu((0, 0, 0), boy, 2.9, 28)
    g = Ag(g.P * np.c_[np.ones(len(g.P)), 1 - .9 * g.P[:, 0], 1 - 1.6 * g.P[:, 0]], g.N, g.T)
    g = d.normal(g.P, g.T)
    ust, alt = g.kes(-.030 - g.P[:, 1]), g.kes(g.P[:, 1] + .032)
    a.ekle("ayna kapak", "onkapi", mal, d.tasi(ust.etek(.002, .006), M, R))
    a.ekle("ayna alt", "onkapi", "plastik", d.tasi(birlestir([alt.etek(.002, .006), d.kutu((0, -.030, -.004), (boy[0] - .008, .042, boy[2] - .010), 3)]), M, R))
    a.ekle("ayna sinyal", "onkapi", "farcam2", d.tasi(d.kutu((.012, -.030, .0125), (boy[0] - .014, .0075, boy[2] - .009), 3), M, R))
    a.ekle("ayna cam", "onkapi", "ayna", d.tasi(d.kutu((0, .0, -boy[2] + .006), (boy[0] - .018, boy[1] - .017, .008), 4), M, R))
    x0, y0, z0 = ayak or (M[0] - .20, M[1] - .085, M[2] + .02)
    a.ekle("ayna ayak", "onkapi", "plastik", d.supur([(x0, y0, z0), (x0 + .05, y0 + .003, z0), (x0 + .10, y0 + .012, z0 - .005), (x0 + .15, y0 + .034, z0 - .010)], [(-.045, -.012), (.045, -.012), (.05, 0), (.04, .018), (-.04, .018), (-.05, 0)]))


def silecek(a, l):
    """l: ön silecekler [(dip, uç, mil)] ve istenirse 'arka': (dip, uç)"""
    for i, (b, s, k0) in enumerate(l["on"]):
        b, s = np.array(b), np.array(s)
        q, nn = a.yer("O", np.stack([b + (s - b) * t for t in np.linspace(0, 1, 14)]))
        q = q + nn * .010
        a.ekle(f"silecek {i}", "cam", "lastik", d.supur(q, [(-.004, -.008), (.004, -.008), (.003, .006), (-.003, .006)]), 1)
        o = a.yer("O", np.array([k0]))[0][0] + [0, .012, .012]
        a.ekle(f"silecek kol {i}", "cam", "plastik", birlestir([d.supur([o, (o + q[7]) / 2 + [0, .022, .012], q[7] + [0, .010, .004]], [(-.008, -.004), (.008, -.004), (.006, .004), (-.006, .004)]), d.kutu(o, (.018, .014, .018), 2.5)]), 1)
    if l.get("arka"):
        b, s = map(np.array, l["arka"])
        q, nn = a.yer("A", np.stack([b + (s - b) * t for t in np.linspace(0, 1, 10)]))
        a.ekle("arka silecek", "bagaj", "plastik", birlestir([d.supur(q + nn * .014, [(-.007, -.010), (.007, -.010), (.004, .006), (-.004, .006)]), d.kutu(q[0] + nn[0] * .016, (.028, .020, .018), 2.6)]), 1)


def ray(a, z0, z1, x, yuk=.040, mal="plastik", en=.018):
    """Tavan rayı: x, z'ye göre [(z, x)]"""
    zs = np.linspace(z0, z1, 60)
    q, _ = a.yer("U", np.c_[zs, np.interp(zs, *np.array(sorted(x)).T)])
    u = np.linspace(0, 1, 60)
    h = yuk * np.clip(np.minimum(u, 1 - u) / .07, 0, 1) ** .7 + .001
    a.ekle("ray", "tavan", mal, d.supur(q - np.array([0, .004, 0]), lambda t: [(-en, 0), (en, 0), (en * .85, np.interp(t, u, h)), (en * .45, np.interp(t, u, h) + .005), (-en * .45, np.interp(t, u, h) + .005), (-en * .85, np.interp(t, u, h))]))


def ruzgarlik(a, w, y, z, boy, kalin=.030, dus=.02, mal="boya", yan=.020, fren=(.15, .006)):
    """Tavanın arka ucundaki kanat: w yarı en, (y, z) tavana bağlandığı yer, boy geriye uzunluk"""
    xs = np.linspace(-w, w, 41)
    v = np.abs(xs) / w
    alt, ust = [], []
    for t in np.linspace(0, 1, 9):
        zz, yy = z - boy * t * (1 - .20 * v ** 3), y - dus * t - .012 * t ** 2 - .010 * v ** 2 - yan * v ** 5
        ust.append(np.c_[xs * (1 - .02 * t), yy, zz])
        alt.append(np.c_[xs * (1 - .02 * t), yy - (kalin * (1 - t) + .018), zz + .004 * (t == 1)])
    H = np.array(ust + alt[::-1])
    h, k = H.shape[:2]
    T = []
    for i in range(h):
        for j in range(k - 1):
            p0, p1, p2, p3 = i * k + j, i * k + j + 1, (i + 1) % h * k + j, (i + 1) % h * k + j + 1
            T += [[p0, p1, p3], [p0, p3, p2]]
    for j in (0, k - 1):
        r = [i * k + j for i in range(h)]
        for i in range(h // 2):
            if i + 1 < h - 1 - i:
                t = [[r[i], r[i + 1], r[h - 1 - i]], [r[i + 1], r[h - 2 - i], r[h - 1 - i]]]
                T += t if j == 0 else [q[::-1] for q in t]
    Q, T = H.reshape(-1, 3), np.array(T)
    q = Q[T] - Q.mean(0)
    if (np.cross(q[:, 0], q[:, 1]) * q[:, 2]).sum() < 0:
        T = T[:, ::-1]
    a.ekle("ruzgarlik", "bagaj", mal, d.normal(Q, T, 48), 1)
    a.ekle("fren lambasi", "bagaj", "stopkoyu", d.kutu((0, y - dus - .012 - .009, z - boy + .008), (fren[0], fren[1], .010), 6), 1)


def plaka(a, ad, kt, y, z, yon, egim):
    R = d.donme(0, egim) if yon > 0 else d.donme(1, 180) @ d.donme(0, egim)
    r = lambda w, h, k=.008: [[w - k, -h], [w, -h + k], [w, h - k], [w - k, h], [-w + k, h], [-w, h - k], [-w, -h + k], [-w + k, -h]]  # noqa: E731
    for ek, mal, p, h0, h1, pah in (("cerceve", "plastik", r(.268, .063), -.012, .004, .003), ("", "plaka", r(.260, .055), 0, .006, .0015), (" serit", "mavi", [[-.2595, -.054], [-.225, -.054], [-.225, .054], [-.2595, .054]], .003, .0066, .0003)):
        Q, T = d.levha(p, h0, h1, pah)
        a.ekle(f"plaka {ad} {ek}", kt, mal, d.tasi(d.normal(Q, T, 40), (0, y, z), R), 1)
    a.plaka.append((kt, (0, y, z), R))


def arma(a, y_on, y_arka, r=(.055, .040), kt_on="on", kt_arka="bagaj"):
    """Marka işareti taşımayan nötr oval"""
    for ad, kt, gor, y in (("on", kt_on, "O", y_on), ("arka", kt_arka, "A", y_arka)):
        if y is None:
            continue
        a.lev(f"{ad} arma", kt, "krom", gor, daire_p(0, y, r[0], 56, r[1]), -.004, .012, 1, pah=.005, delik=[daire_p(0, y, r[0] - .010, 56, r[1] - .010)], adim=5)
        a.lev(f"{ad} arma ic", kt, "piyano", gor, daire_p(0, y, r[0] - .009, 56, r[1] - .009), -.004, .006, 1, pah=.002)


def teker(a, kol, koyu=(), delik=5, gobek="jantkoyu", kenar=.0, der2=23):
    """Lastik, jant ve fren. kol(R, y0): dış yüzü boyunca (malzeme, [(P, T)]) kolları verir; R jant yarıçapı, y0 yüz yeri"""
    ak = a.g["aks"]
    r, j = ak["r"], ak["jant"]
    y0 = ak["en"] / 2 - .010
    tek = [("lastik", d.lastik(r, j, ak["en"]))]
    tek.append((gobek, birlestir([d.dondur([(j - .004, y0 + .002), (j - .010, y0 - .006), (j - .016, y0 - .05), (j - .02, -.08)], 128), d.dondur([(j - .02, -.08), (.05, -.085), (0, -.085)], 64)])))
    tek.append(("jant", d.dondur([(j + .006, y0 + .004), (j + .004, y0 + .009), (j - .003, y0 + .008), (j - .008 - kenar, y0 + .001), (j - .012 - kenar, y0 - .010)], 128)))
    for mal, l in kol(j, y0):
        tek.append((mal, birlestir([d.duz(q) for q in l])))
    tek.append((gobek, d.dondur([(0, y0 - .004), (.030, y0 - .004), (.036, y0 - .009), (.072, y0 - .016), (.078, y0 - .04)], 64)))
    tek.append(("krom", birlestir([d.dondur([(.024, y0 - .003), (.027, y0 - .0005), (.031, y0 - .0005), (.034, y0 - .006)], 48)] + [d.tasi(d.dondur([(0, .006), (.008, .006), (.0085, .0), (.0085, -.012)], 12), (y0 - .018, .056 * np.cos(q), .056 * np.sin(q))) for q in np.arange(delik) * 2 * np.pi / delik + .4])))
    fr = min(.170, j - .055)
    tek.append(("disk", d.dondur([(.06, .012), (fr - .003, .012), (fr, .009), (fr, -.009), (fr - .003, -.012), (.06, -.012)], 96)))
    tek.append(("plastik", d.kutu((.004, .0, fr - .030), (.032, .080, .038), 4)))
    for ad, z in (("on", ak["on"]), ("arka", ak["arka"])):
        for i, (mal, g) in enumerate(tek):
            a.ekle(f"teker {ad} {i}", "teker " + ad, mal, d.tasi(g, (ak["iz"], ak["y"], z), d.donme(0, 0 if ad == "on" else der2)))


def kollar(n, ic, dis, w0, w1, y0, h=(-.045, -.006), der=0, yay=0.0, pah=.004, uclu=None):
    """n eş kol: (iç, dış) yarıçap, iç ve dış yarı en. yay: kolun yana yatması (derece). uclu: her kolda ikiye ayrılma (derece)"""
    l = []
    for i in range(n):
        for s in ((-1, 1) if uclu else (0,)):
            t0 = np.radians(der + 360 / n * i)
            u = np.linspace(0, 1, 7)
            t = t0 + np.radians(yay * u + (s * uclu * u if uclu else 0))
            R = ic + (dis - ic) * u
            c = np.stack([R * np.cos(t), R * np.sin(t)], 1)
            y = np.gradient(c, axis=0)
            y /= np.linalg.norm(y, axis=1, keepdims=True)
            nn = np.stack([-y[:, 1], y[:, 0]], 1) * (w0 + (w1 - w0) * u)[:, None]
            l.append(d.levha(np.concatenate([c - nn, (c + nn)[::-1]]), y0 + h[0], y0 + h[1], pah))
    return l
