"""Citroën ë-C3 (2024): gerçek ölçüler metredir; yandan ve önden karelerden ölçüldü. Uzunluk 4,015 - genişlik 1,755 - yükseklik 1,577 - dingil 2,54."""

G = {
    "aks": {"on": 1.27, "arka": -1.27, "y": .318, "r": .318, "jant": .229, "iz": .745, "yuva": .388, "en": .205},
    "kemer": 1.06, "camalt": .96,
    "yan": [[1.80, .215, 1], [1.93, .23], [1.985, .262], [2.003, .32], [2.004, .42], [2.0, .53], [1.988, .61], [1.957, .69], [1.93, .77], [1.918, .86], [1.898, .915], [1.855, .953], [1.76, .987], [1.6, 1.018], [1.38, 1.05], [1.15, 1.072], [.965, 1.085, 1],
            [.74, 1.216], [.527, 1.342], [.314, 1.452], [.15, 1.513], [-.02, 1.541], [-.25, 1.553], [-.75, 1.553], [-1.1, 1.543], [-1.35, 1.523], [-1.555, 1.49, 1], [-1.59, 1.425], [-1.68, 1.30], [-1.775, 1.178], [-1.845, 1.105], [-1.885, 1.04],
            [-1.9, .95], [-1.922, .86], [-1.952, .76], [-1.962, .70], [-1.955, .625, 1], [-2.0, .602], [-2.012, .54], [-2.01, .42], [-1.985, .33], [-1.9, .272], [-1.75, .25, 1], [-.88, .195, 1], [.88, .195, 1]],
    "duzey": [[[-2.0, .22, .70], [-.9, .18, .77], [.9, .18, .77], [2.0, .21, .70]],
              [[-2.0, .34, .815], [-.9, .32, .845], [.9, .32, .845], [2.0, .33, .82]],
              [[-2.0, .52, .84], [-.9, .5, .858], [.9, .5, .858], [2.0, .5, .845]],
              [[-2.0, .74, .835], [-.9, .74, .866], [.9, .72, .864], [2.0, .7, .845]],
              [[-2.0, .95, .80], [-1.2, .97, .858], [0, .93, .86], [.9, .92, .852], [1.5, .89, .84], [2.0, .84, .82]],
              [[-2.0, 1.12, .71], [-1.5, 1.14, .765], [-1.0, 1.15, .79], [-.25, 1.09, .80], [.85, 1.045, .785], [1.3, 1.0, .775], [2.0, .94, .75]],
              [[-1.8, 1.36, .575], [-1.3, 1.40, .60], [-.4, 1.468, .625], [0, 1.455, .632], [.3, 1.375, .65], [.6, 1.24, .69], [.95, 1.09, .755]],
              [[-1.8, 1.42, .52], [-1.3, 1.47, .545], [-.4, 1.53, .565], [0, 1.515, .572], [.3, 1.43, .60], [.6, 1.29, .645], [.95, 1.12, .72]]],
    "onkavis": [[0, 0], [.25, .008], [.45, .03], [.6, .07], [.7, .125], [.77, .195], [.82, .29], [.86, .43], [.92, .8]],
    "camkavis": [[0, 0], [.3, .018], [.5, .055], [.62, .095], [.75, .16]],
    "arkakavis": [[0, 0], [.3, .008], [.5, .03], [.65, .075], [.75, .14], [.81, .23], [.86, .38], [.92, .7]],
    "bombe": [[0, 0], [.3, .008], [.45, .02], [.58, .042], [.7, .075], [.82, .13], [.92, .2]],
    "yuvarlak": {"tavan": .075, "kaput": .06, "on": .055, "arka": .055},
    "sisme": [.016, .018],
    "kirim": [{"p": [[1.7, .925], [1.3, .945], [.8, .95], [.2, .955], [-.4, .975], [-1.0, 1.01], [-1.5, 1.04]], "a": .011, "b": .045, "c": .11, "s0": .1, "s1": .2},
              {"p": [[.82, .5], [.4, .515], [-.1, .535], [-.5, .565], [-.86, .63]], "a": .014, "b": .13, "c": .05, "s0": .2, "s1": .2}],
    "kaputhat": [{"p": [[.97, .60], [1.35, .585], [1.88, .53]], "a": .016, "b": .09}],
    "kabarti": [{"gor": "O", "p": [[-.3, .795, 1], [.49, .775, 1], [.545, .715], [.455, .600], [.475, .50, 1], [-.3, .50, 1]], "h": -.013, "k": .013},
                {"gor": "O", "p": [[.60, .715, 1], [.95, .735, 1], [.95, .33, 1], [.66, .35, 1], [.60, .52]], "h": .010, "k": .016},
                {"gor": "A", "p": [[-.3, 1.0, 1], [.50, 1.0], [.60, .93], [.52, .80], [.44, .715, 1], [-.3, .715, 1]], "h": -.012, "k": .02}],
}


class Esle:
    """Ölçü eşlemesi: x çarpanı, öndeki ve arkadaki yükseklikler, z kaymaları. Varsayılan: olduğu gibi"""

    def __init__(self, a, sx=1.0, on=((0, 0), (2, 2)), arka=((0, 0), (2, 2)), zon=0.0, zarka=0.0, petek=True):
        import numpy as np

        from .kur import cizgi
        self.a, self.sx, self.zk, self.petek = a, sx, (zon, zarka), petek
        self.f = {k: (lambda y, t=np.array(t, float).T: float(np.interp(y, *t))) for k, t in (("O", on), ("A", arka))}
        self.ON = cizgi(2, 1.72 + zon, -1)

    def _p(self, gor, p):
        if gor == "Y":
            return [[q[0] + self.zk[q[0] < 0], self.f["O" if q[0] > 0 else "A"](q[1]), *q[2:]] for q in p]
        return [[q[0] * self.sx, self.f[gor](q[1]), *q[2:]] for q in p]

    def O(self, p, *k, **kw):  # noqa: E743
        from .kur import O
        return O(self._p("O", p), *k, **kw)

    def A(self, p, *k, **kw):
        from .kur import A
        return A(self._p("A", p), *k, **kw)

    def Y(self, p, *k, **kw):
        from .kur import Y
        return Y(self._p("Y", p), *k, **kw)

    def lev(self, ad, kt, mal, gor, p, h0, h1, tek=0, delik=None, **k):
        from . import detay as d
        self.a.ekle(ad, kt, mal, d.sar(self.a, gor, d.levha(self._p(gor, p), h0, h1, delik=[self._p(gor, q) for q in delik] if delik else None, **k)), tek)

    def cub(self, gor, seg, *k):
        from . import detay as d
        return d.cubuklar(self.a, gor, [tuple(tuple(q) for q in self._p(gor, u)) for u in seg], *k)


def yuz(a, E):
    """Ön ve arka yüzün parçaları; E görünüş çizgilerini başka ölçüye taşır (aircross.py de kullanır). Dönen: gövde plastiklerinin bölgeleri"""
    import numpy as np

    from . import detay as d
    L, lev, cub, O, A, Y, ON = a.ekle, E.lev, E.cub, E.O, E.A, E.Y, E.ON

    # ---- far
    far = O([[.475, .888], [.475, .765, 1], [.505, .732, 1], [.57, .727], [.80, .750, 1], [.803, .782, 1], [.61, .772], [.582, .795], [.61, .812], [.70, .832], [.80, .860], [.848, .895], [.835, .934, 1], [.76, .922], [.62, .899]]) & Y([[1.548, .99, 1], [1.532, .925], [1.60, .866], [1.672, .820], [1.672, .70, 1], [2.3, .6, 1], [2.3, .99, 1]])
    a.yuva("far yuva", "on", "farkoyu", far, .062, "farkoyu")
    L("far cam", "on", "farcam", a.bolge(far, .0025).kay(-.0005).etek(.003, .012))
    lev("far led dik", "on", "led", "O", [[.497, .876], [.545, .876], [.545, .768], [.508, .745]], -.022, -.007, pah=.003)
    lev("far led ust", "on", "led", "O", [[.605, .8835], [.775, .9155], [.775, .906], [.605, .874]], -.022, -.010, pah=.002)
    lev("far led alt", "on", "led", "O", [[.585, .7565], [.768, .7735], [.768, .7625], [.585, .7445]], -.022, -.008, pah=.002)
    for i in range(3):   # üç mercekli modül
        x, y = .612 + i * .068, .838 + i * .0135
        q = [[x, y - .018], [x + .058, y - .0065], [x + .058, y + .034], [x, y + .0225]]
        lev(f"far modul {i}", "on", "krom", "O", q, -.058, -.034, pah=.004, delik=[[[x + .007, y - .0095], [x + .051, y], [x + .051, y + .0265], [x + .007, y + .0155]]])
        lev(f"far mercek {i}", "on", "mercek", "O", [[x + .006, y - .011], [x + .052, y - .001], [x + .052, y + .0275], [x + .006, y + .0165]], -.056, -.036, pah=.008, adim=5)
    L("far kanat", "on", "gri", cub("O", [((.60 + i * .0115, .824 + i * .0022), (.60 + i * .0115, .869 + i * .0021)) for i in range(18)], .003, -.06, -.046))

    if E.petek:   # üst ızgara bandı (altıgen petek) ve altındaki ince hava kanalı
        iz = O([[-.3, .886, 1], [.468, .888, 1], [.468, .800, 1], [.3, .803], [-.3, .806, 1]])
        a.yuva("izgara", "on", "piyano", iz, .016)
        seg = [((p[0] + (p[1] - .845) * .55, p[1]), (q[0] + (q[1] - .845) * .55, q[1])) for p, q in d.petek(-.05, .50, .795, .895, .0165, 1.5)]
        L("izgara petek", "on", "piyano", cub("O", seg, .0055, -.016, -.003).kes(a_f(iz, .001)).kes(lambda m: -m.P[:, 0]))
        ka = O([[-.3, .681, 1], [.412, .679, 1], [.385, .640], [.36, .621, 1], [-.3, .620, 1]])
        a.yuva("kanal", "on", "plastik", ka, .045)
        L("kanal cita", "on", "piyano", cub("O", [((-.02, .651), (.42, .651))], .006, -.03, -.008).kes(a_f(ka, 0)))
        L("kanal dikme", "on", "plastik", cub("O", [((x, .612), (x, .690)) for x in (.0, .115, .23, .345)], .005, -.04, -.013).kes(a_f(ka, 0)))

    # ---- alt ızgara, sis farı, gümüş koruma, siyah dudak
    alt = O([[-.3, .490, 1], [.495, .487, 1], [.532, .470], [.578, .386, 1], [.462, .380, 1], [.408, .325, 1], [-.3, .322, 1]])
    pet = O([[-.3, .481, 1], [.425, .479, 1], [.435, .44], [.425, .372], [.392, .333, 1], [-.3, .331, 1]])
    a.yuva("alt izgara cerceve", "on", "plastik", alt - pet, .012)
    a.yuva("alt izgara", "on", "siyah", pet, .06)
    seg = []
    for i in range(-14, 44):   # balıksırtı çubuklar
        x = i * .0165
        seg.append(((x, .325), (x + .165, .490)))
    seg = [((max(p[0], 0), p[1] + max(-p[0], 0)), q) for p, q in seg if q[0] > .01]
    L("alt izgara cubuk", "on", "plastik", cub("O", seg, .0065, -.05, -.017).kes(a_f(pet, 0)))
    sx, sy, sr = .492, .437, .027
    cem = lambda r, n=28: [[sx + r * np.cos(t), sy + r * np.sin(t)] for t in np.linspace(0, 2 * np.pi, n + 1)[:-1]]  # noqa: E731
    lev("sis cerceve", "on", "piyano", "O", cem(.034), -.012, .001, pah=.004, delik=[cem(.0265)])
    lev("sis yansitici", "on", "krom", "O", cem(.0265), -.012, -.009)
    lev("sis cam", "on", "farcam", "O", cem(.0265), -.010, .002, pah=.007, adim=5)
    lev("sis cita", "on", "led", "O", [[sx - .005, sy - .02], [sx + .005, sy - .02], [sx + .005, sy + .02], [sx - .005, sy + .02]], -.0095, -.006, pah=.001)
    gumus = O([[-.3, .3215, 1], [.4085, .3245, 1], [.4625, .3795, 1], [.5785, .3855, 1], [.632, .299, 1], [-.3, .299, 1]])
    a.panel("koruma", "on", "gumus", (gumus - alt), .0012, .003, .006)
    a.panel("alt izgara yer", "on", "plastik", alt, 9, al=True)
    a.panel("far yer", "on", "plastik", far, 9)
    if E.petek:
        a.panel("izgara yer", "on", "plastik", iz, 9)
    if E.petek:
        a.panel("kanal yer", "on", "plastik", ka, 9)
    dudak = (O([[-.3, .3, 1], [2, .3, 1], [2, -1, 1], [-.3, -1, 1]]) & ON) | Y([[1.42, -.2, 1], [1.42, .33, 1], [1.62, .333], [1.72, .318], [2.3, .295, 1], [2.3, -.2, 1]])

    # ---- tampon yanındaki kepçeler
    kep = O([[.668, .666], [.785, .652, 1], [.828, .615], [.84, .52], [.828, .455], [.80, .424, 1], [.71, .436], [.675, .52], [.648, .625]]) & Y([[1.745, .8, 1], [1.725, .55], [1.75, .3, 1], [2.3, .3, 1], [2.3, .8, 1]])
    a.yuva("kepce", "on", "plastik", kep, .042)
    a.panel("kepce yer", "on", "plastik", kep, 9)
    lev("kepce cizgi", "on", "sari", "O", [[.695, .546], [.785, .546], [.785, .538], [.695, .538]], -.042, -.020, pah=.0015)

    # ---- arka: stop, siyah bant, koruma, plaka yeri
    stop = A([[.535, 1.096, 1], [.70, 1.106], [1.2, 1.108, 1], [1.2, .935, 1], [.70, .938], [.555, .955, 1]]) & Y([[-1.478, 1.108, 1], [-2.2, 1.118, 1], [-2.2, .92, 1], [-1.70, .925], [-1.63, .945, 1], [-1.505, 1.01, 1]])
    a.yuva("stop yuva", "arka", "farkoyu", stop, .05)
    L("stop cam", "arka", "stopcam", a.bolge(stop, .0025).kay(.001).etek(.0035, .012))
    if E.petek:
        lev("stop led dis", "arka", "stopled", "A", [[.565, 1.078], [.735, 1.084], [.735, .960], [.580, .968]], -.035, -.012, pah=.003, delik=[[[.585, 1.062], [.717, 1.067], [.717, .976], [.598, .983]]])
        lev("stop led ic", "arka", "stopkoyu", "A", [[.600, 1.046], [.705, 1.051], [.705, .991], [.610, .997]], -.048, -.025, pah=.004)
        lev("stop led yan", "arka", "stopled", "Y", [[-1.535, 1.066], [-1.70, 1.072], [-1.70, 1.060], [-1.532, 1.054]], -.03, -.012, pah=.002)
    a.panel("stop yer", "arka", "plastik", stop, 9)
    bant = A([[-.3, 1.092, 1], [.528, 1.092, 1], [.540, 1.018, 1], [-.3, 1.018, 1]])
    a.yuva("arka bant", "bagaj", "piyano", bant, .012)
    seg = [((x, 1.012), (x + .05, 1.10)) for x in np.arange(-.06, .56, .0125)]
    L("arka bant cizgi", "bagaj", "piyano", cub("A", seg, .0045, -.012, -.003).kes(a_f(bant, .001)).kes(lambda m: -m.P[:, 0]))
    a.panel("bant yer", "bagaj", "plastik", bant, 9)
    ark = A([[-.3, .455, 1], [.455, .455, 1], [.632, .345, 1], [.56, .300, 1], [-.3, .330, 1]])
    ark_ic = A([[-.3, .434, 1], [.425, .434, 1], [.385, .362, 1], [-.3, .362, 1]])
    a.yuva("arka koruma ic", "arka", "plastik", ark_ic, .012)
    L("arka koruma cizgi", "arka", "plastik", cub("A", [((x, .355), (x + .045, .44)) for x in np.arange(-.05, .46, .0135)], .005, -.012, -.003).kes(a_f(ark_ic, .001)).kes(lambda m: -m.P[:, 0]))
    a.panel("koruma ic yer", "arka", "plastik", ark_ic, 9)
    a.panel("arka koruma", "arka", "gumus", ark, .0012, .003, .006)
    yan_p = Y([[-1.40, -.2, 1], [-1.40, .565, 1], [-1.55, .568], [-1.665, .560, 1], [-1.775, .624, 1], [-2.3, .628, 1], [-2.3, -.2, 1]])
    orta_p = A([[-.4, .702, 1], [.375, .702, 1], [.415, .60, 1], [.415, .4, 1], [-.4, .4, 1]])

    return dudak, yan_p, orta_p


def kur():
    """Bütün parçalar: [(ad, katman, malzeme, Ag, tek)]. Katman, açılma animasyonunda birlikte giden parçalardır."""
    import numpy as np

    from . import detay as d
    from . import ec3ic
    from .ec3ic import SARJ
    from .kur import A, HEP, O, U, Y, Ag, Arac, Bolge, birlestir, cizgi, daire
    from .mek import yuvarlak

    a = Arac(G)
    ak = G["aks"]
    L = a.ekle
    lev = lambda ad, kt, mal, gor, p, h0, h1, tek=0, **k: L(ad, kt, mal, d.sar(a, gor, d.levha(p, h0, h1, **k)), tek)  # noqa: E731
    ayna = lambda p: p + [[-x, y] for x, y in reversed(p)]  # noqa: E731
    ON, ARKA = cizgi(2, 1.2, -1), cizgi(2, -1.2, 1)
    tk_o, tk_a = daire(ak["on"], ak["y"], ak["yuva"] + .088), daire(ak["arka"], ak["y"], ak["yuva"] + .088)

    # ---- çamurluk içleri: teker yuvası duvarı
    ic = Bolge(lambda m: np.minimum(np.hypot(m.P[:, 2] - ak["on"], m.P[:, 1] - ak["y"]), np.hypot(m.P[:, 2] - ak["arka"], m.P[:, 1] - ak["y"])) - ak["yuva"] - .006)
    ic = ic | Bolge(lambda m: np.where((m.N[:, 0] < -.5) & (m.P[:, 0] > .3), -1.0, 1.0))
    a.panel("davlumbaz", "govde", "plastik", ic, 0, .0005, derin=.001)

    dudak, yan_p, orta_p = yuz(a, Esle(a))

    # ---- gövde plastikleri
    a.panel("camurluk plastik on", "govde", "plastik", tk_o & cizgi(1, .2, -1), .0012, .0045, .007, derin=.02)
    a.panel("camurluk plastik arka", "govde", "plastik", tk_a & cizgi(1, .2, -1), .0012, .0045, .007, derin=.02)
    a.panel("on dudak", "on", "plastik", dudak, .0012, .004, .004)
    a.panel("arka tampon", "arka", "plastik", yan_p | orta_p, .0015, .005, .003)
    a.panel("marspiyel", "govde", "plastik", Y([[1.1, -.2, 1], [1.1, .318, 1], [.85, .322], [-.35, .330], [-.86, .392], [-1.1, .40, 1], [-1.1, -.2, 1]]), .0015, .005, .006)

    # ---- camlar ve siyah üst gövde
    cm = O([[-.4, 1.097, 1], [.3, 1.10], [.60, 1.118], [.672, 1.135], [.655, 1.20], [.585, 1.40], [.548, 1.468], [.50, 1.487], [.3, 1.496], [-.4, 1.498, 1]], z=.05)
    kemer = [[.98, 1.062], [.85, 1.052], [.5, 1.066], [.1, 1.083], [-.25, 1.10], [-.70, 1.128], [-.98, 1.162], [-1.09, 1.203], [-1.20, 1.240, 1]]
    ust = Y([*kemer, [-1.228, 1.30], [-1.222, 1.372], [-1.232, 1.392, 1], [-1.35, 1.394], [-1.5, 1.386], [-1.62, 1.40, 1], [-1.75, 1.7, 1], [1.2, 1.7, 1], [1.2, 1.095, 1]]) | (U([[.2, -1, 1], [.2, 2, 1], [-1.6, 2, 1], [-1.6, -1, 1]], 1, 1.4) & cizgi(1, 1.455, -1))
    arc = A([[-.4, 1.435, 1], [.47, 1.425, 1], [.515, 1.38], [.588, 1.20], [.598, 1.150], [.575, 1.128, 1], [.3, 1.122], [-.4, 1.12, 1]])
    c_on = Y([[.552, 1.082, 1], [.2, 1.094], [-.128, 1.110, 1], [-.158, 1.20], [-.238, 1.458, 1], [-.10, 1.456], [.06, 1.422], [.2, 1.373], [.37, 1.284], [.53, 1.172], [.566, 1.128]])
    c_ar = Y([[-.332, 1.122, 1], [-.70, 1.146], [-.975, 1.178, 1], [-.998, 1.30], [-.998, 1.428, 1], [-.88, 1.446], [-.65, 1.462], [-.372, 1.470, 1]])

    def camla(ad, kt, b, mal, cer, yuk=0.0, bos=.0025):
        m = a.bolge(b, bos)
        ici = b.pay(cer)
        L(ad + " serit", kt, "piyano", m.kes(-ici.f(m)).kay(yuk).etek(.002, .010))
        L(ad, kt, mal, m.kes(ici.f(m)).kay(yuk))
        a.panel(ad + " yer", kt, "plastik", b, 9)
    camla("on cam", "cam", cm & ust, "cam", .034)
    camla("arka cam", "bagaj", arc, "camkoyu", .030)
    camla("on kapi cami", "onkapi", c_on, "cam", .010, -.006)
    camla("arka kapi cami", "arkakapi", c_ar, "camkoyu", .010, -.006)
    kelebek = Y([[-1.035, 1.186, 1], [-1.09, 1.21], [-1.195, 1.245, 1], [-1.22, 1.30], [-1.214, 1.37], [-1.20, 1.392, 1], [-1.13, 1.408], [-1.035, 1.424, 1]])
    a.panel("kelebek", "govde", "piyano", kelebek, .0015, .003, .001)
    lev("kelebek cizgi", "govde", "sari", "Y", [[-1.085, 1.291], [-1.205, 1.297], [-1.205, 1.289], [-1.085, 1.283]], .0005, .004, pah=.0012)
    kapi_o_ust = Y([[.80, 1.0, 1], [.80, 1.066, 1], [.70, 1.135], [.5, 1.272], [.3, 1.385], [.1, 1.463], [-.06, 1.493], [-.247, 1.499, 1], [-.245, 1.40], [-.217, 1.10], [-.21, 1.0, 1]])
    kapi_a_ust = Y([[-.21, 1.0, 1], [-.217, 1.10], [-.245, 1.40], [-.247, 1.499, 1], [-.65, 1.495], [-.9, 1.478], [-1.028, 1.46, 1], [-1.028, 1.0, 1]])
    a.panel("on kapi cerceve", "onkapi", "piyano", kapi_o_ust & ust, .0015, .003)
    a.panel("arka kapi cerceve", "arkakapi", "piyano", kapi_a_ust & ust, .0015, .003)
    a.panel("tavan", "tavan", "tavan", ust & cizgi(2, 1.0, 1), .0015, .003)

    # ---- boyalı paneller
    kaput = U([[.905, -.4, 1], [.905, .40], [.93, .60], [.985, .70, 1], [1.25, .742], [1.50, .758], [1.655, .735], [1.755, .655], [1.815, .52], [1.846, .32], [1.856, 0], [1.856, -.4, 1]], y=.85)
    a.panel("kaput", "kaput", "boya", kaput & cizgi(1, .90, -1), .0022, .0035, .001)
    a.panel("on tampon", "on", "boya", Y([[2.4, -.2, 1], [2.4, 1.2, 1], [1.62, 1.2, 1], [1.585, .945], [1.52, .84], [1.45, .76], [1.38, .60, 1], [1.38, -.2, 1]]))
    a.panel("camurluk", "camurluk", "boya", cizgi(2, .884, -1) | Y([[.90, 1.2, 1], [.884, 1.06], [.884, .9], [.876, .6], [.865, .2, 1], [2.4, .2, 1], [2.4, 1.2, 1]]))
    kol = lambda z, y, w=.112, h=.0205: Y([[z - w, y - .004], [z - w * .8, y - h], [z + w * .8, y - h * .8], [z + w, y + .004], [z + w * .8, y + h], [z - w * .8, y + h * .8]])  # noqa: E731
    for ad, kt, z, y in (("on", "onkapi", -.020, .927), ("arka", "arkakapi", -.930, .972)):
        b = kol(z, y)
        a.yuva(f"kol yuva {ad}", kt, "plastik", b, .020)
        a.panel(f"kol yer {ad}", kt, "plastik", b, 9)
        lev(f"kol {ad}", kt, "piyano", "Y", [[z - .105, y - .002], [z - .085, y - .011], [z + .085, y - .009], [z + .105, y + .004], [z + .09, y + .0115], [z - .09, y + .0105]], .004, .020, pah=.006, yumusak=1, adim=5)
    on_k = Y([[.95, 1.2, 1], [.884, 1.06], [.884, .9], [.876, .6], [.865, .2, 1], [-.17, .2, 1], [-.182, .4], [-.2, .9], [-.217, 1.10], [-.23, 1.2, 1]])
    ar_k = Y([[-.23, 1.2, 1], [-.217, 1.10], [-.2, .9], [-.182, .4], [-.17, .2, 1], [-1.05, .2, 1], [-1.12, .75], [-1.139, .90], [-1.138, 1.02], [-1.105, 1.13], [-1.092, 1.3, 1]])
    a.panel("on kapi", "onkapi", "boya", on_k & cizgi(2, .95))
    a.panel("arka kapi", "arkakapi", "boya", ar_k)
    bagaj = A([[-.4, 1.6, 1], [.49, 1.6, 1], [.545, 1.40], [.625, 1.18], [.625, 1.11], [.56, 1.10, 1], [.552, .94], [.535, .86], [.47, .765], [.405, .70, 1], [-.4, .70, 1]], z=-1.5)
    a.panel("bagaj", "bagaj", "boya", bagaj)
    # şarj kapağı yalnız sol arka çamurlukta: sağ çamurluk deliksiz kesilir
    acm = cizgi(2, -1.0) & cizgi(1, .3, -1)
    a.panel("arka camurluk sag", "arkacamurluk", "boya", acm, al=False, tek="R")
    sk = Y([[*q, 1] for q in yuvarlak(*SARJ[2:], .030, m=SARJ[:2])])
    a.yuva("sarj yuvasi", "arkacamurluk", "plastik", sk, .052, tek="L")
    a.panel("sarj kapagi", "sarjkapak", "boya", sk & acm, .0016, tek="L")
    a.panel("arka camurluk", "arkacamurluk", "boya", acm, tek="L")
    a.panel("kalan", "govde", "plastik", HEP, 0)

    # ---- iç kaplama: cam boşlukları dışında gövdenin içe kaydırılmış eşi
    acik = (cm & ust).pay(.026) | arc.pay(.022) | c_on.pay(.002) | c_ar.pay(.002)
    m = a.ag.kes(-acik.f(a.ag))
    m = m.kes(.62 - m.P[:, 1])
    m = m.kes(np.maximum(m.P[:, 2] - .93, -1.72 - m.P[:, 2]))
    m = m.kay(-.028)
    L("ic kaplama", "tavan", "ictavan", m.kes(1.02 - m.P[:, 1]))
    L("direk dis", "tavan", "piyano", m.kay(.005).kes(1.02 - m.P[:, 1]))   # cam direklerinin dıştan görünen siyahı
    alt_k = m.kes(m.P[:, 1] - 1.015)
    for ad, z0, z1 in (("onkapi", -.195, .87), ("arkakapi", -1.08, -.215)):   # kapıların iç kaplaması kapıyla gider
        L("ic kaplama " + ad, ad, "ictrim", alt_k.kes(np.maximum(alt_k.P[:, 2] - z1, z0 - alt_k.P[:, 2])).etek(.004, .012))

    # ---- kaputun iç yüzü
    kb = kaput & cizgi(1, .90, -1)
    L("kaput ic", "kaput", "govdeic", a.bolge(kb, .004).kay(-.016).ters())
    L("kaput yalitim", "kaput", "kece", a.bolge(kb, .085).kay(-.017).etek(.001, .004).kay(0).ters())

    ec3ic.on_bolme(a)
    ec3ic.sarj(a)
    ec3ic.kabin(a)
    ec3ic.ekler(a)

    # ---- dış ayna
    R = d.donme(1, 8)
    g = d.kutu((0, 0, 0), (.112, .078, .070), 2.9, 28)
    g = Ag(g.P * np.c_[1 + .0 * g.P[:, 1], 1 - .9 * g.P[:, 0], 1 - 1.6 * g.P[:, 0]], g.N, g.T)
    g = d.normal(g.P, g.T)
    M = (.950, 1.140, .605)
    ust_k, alt_k = g.kes(-.022 - g.P[:, 1]), g.kes(g.P[:, 1] + .024)
    L("ayna kapak", "onkapi", "piyano", d.tasi(ust_k.etek(.002, .006), M, R))
    L("ayna alt", "onkapi", "plastik", d.tasi(birlestir([alt_k.etek(.002, .006), d.kutu((0, -.022, -.004), (.104, .050, .060), 3)]), M, R))
    L("ayna sinyal", "onkapi", "farcam2", d.tasi(d.kutu((.012, -.030, .0125), (.098, .0085, .062), 3), M, R))
    L("ayna cam", "onkapi", "ayna", d.tasi(d.kutu((0, .0, -.064), (.093, .060, .008), 4), M, R))
    L("ayna ayak", "onkapi", "plastik", birlestir([d.supur([(.75, 1.064, .625), (.80, 1.066, .625), (.85, 1.074, .620), (.90, 1.092, .615)], [(-.045, -.012), (.045, -.012), (.05, 0), (.04, .018), (-.04, .018), (-.05, 0)]), d.kutu((.768, 1.088, .640), (.02, .035, .070), 4)]))

    # ---- tavan rayı
    zs = np.linspace(.075, -1.29, 60)
    q, nq = a.yer("U", np.c_[zs, np.interp(zs, [-1.3, -.9, 0, .1], [.500, .525, .535, .53])])
    u = np.linspace(0, 1, 60)
    yuk = .048 * np.clip(np.minimum(u, 1 - u) / .085, 0, 1) ** .7 * (1 - .28 * np.exp(-((u - .5) / .22) ** 4)) + .001
    L("ray", "tavan", "plastik", d.supur(q - np.array([0, .004, 0]), lambda t: [(-.020, 0), (.020, 0), (.017, np.interp(t, u, yuk)), (.009, np.interp(t, u, yuk) + .005), (-.009, np.interp(t, u, yuk) + .005), (-.017, np.interp(t, u, yuk))]))

    # ---- arka rüzgârlık
    xs = np.linspace(-.565, .565, 41)
    w = np.abs(xs) / .565
    alti, ustu = [], []
    for t in np.linspace(0, 1, 9):
        z = -1.50 - .205 * t * (1 - .20 * w ** 3)
        y = 1.507 - .034 * t - .012 * t ** 2 - .010 * w ** 2 - .020 * w ** 5
        ustu.append(np.c_[xs * (1 - .02 * t), y, z])
        alti.append(np.c_[xs * (1 - .02 * t), y - (.050 * (1 - t) + .020), z + .004 * (t == 1)])
    H = np.array(ustu + alti[::-1])
    h, k = H.shape[:2]
    T = []
    for i in range(h):
        for j in range(k - 1):
            p0, p1, p2, p3 = i * k + j, i * k + j + 1, (i + 1) % h * k + j, (i + 1) % h * k + j + 1
            T += [[p0, p1, p3], [p0, p3, p2]]
    for j in (0, k - 1):
        r = [i * k + j for i in range(h)]
        for i in range(h // 2 - 1 + 1):
            if i + 1 < h - 1 - i:
                t = [[r[i], r[i + 1], r[h - 1 - i]], [r[i + 1], r[h - 2 - i], r[h - 1 - i]]]
                T += t if j == 0 else [q[::-1] for q in t]
    P = H.reshape(-1, 3)
    T = np.array(T)
    q = P[T]
    if (np.cross(q[:, 0], q[:, 1]) * q[:, 2]).sum() < 0:
        T = T[:, ::-1]
    L("ruzgarlik", "bagaj", "tavan", d.normal(P, T, 48), 1)
    L("fren lambasi", "bagaj", "stopkoyu", d.kutu((0, 1.447, -1.692), (.15, .006, .008), 6), 1)

    # ---- silecekler, anten
    def silecek(b, s, u0=.010):
        b, s = np.array(b), np.array(s)
        q, nn = a.yer("O", np.stack([b + (s - b) * t for t in np.linspace(0, 1, 14)]))
        return q + nn * u0
    for i, (b, s, k0) in enumerate((((.60, 1.128), (.02, 1.150), (.42, 1.098)), ((.02, 1.122), (-.50, 1.145), (-.10, 1.093)))):
        q = silecek(b, s)
        L(f"silecek {i}", "cam", "lastik", d.supur(q, [(-.004, -.008), (.004, -.008), (.003, .006), (-.003, .006)]), 1)
        o = a.yer("O", np.array([k0]))[0][0] + [0, .012, .012]
        L(f"silecek kol {i}", "cam", "plastik", birlestir([d.supur([o, (o + q[7]) / 2 + [0, .022, .012], q[7] + [0, .010, .004]], [(-.008, -.004), (.008, -.004), (.006, .004), (-.006, .004)]), d.kutu(o, (.018, .014, .018), 2.5)]), 1)
    q, nn = a.yer("A", np.stack([np.linspace(-.02, -.30, 10), np.linspace(1.150, 1.158, 10)], 1))
    L("arka silecek", "bagaj", "plastik", birlestir([d.supur(q + nn * .014, [(-.007, -.010), (.007, -.010), (.004, .006), (-.004, .006)]), d.kutu(q[0] + nn[0] * .016, (.028, .020, .018), 2.6)]), 1)
    L("anten", "tavan", "plastik", birlestir([d.kutu((0, 1.548, -1.245), (.022, .013, .036), 2.6), d.supur([(0, 1.555, -1.25), (0, 1.66, -1.33), (0, 1.775, -1.415)], [(.0028 * np.cos(t), .0028 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 9)[:-1]])]), 1)

    # ---- arma (marka işareti yok, nötr oval) ve plakalar
    ov = lambda rx, ry, y, n=56: [[rx * np.cos(t), y + ry * np.sin(t)] for t in np.linspace(0, 2 * np.pi, n + 1)[:-1]]  # noqa: E731
    lev("on arma", "on", "krom", "O", ov(.070, .092, .812), -.004, .020, 1, pah=.006, delik=[ov(.059, .080, .812)], adim=5)
    lev("on arma ic", "on", "piyano", "O", ov(.060, .081, .812), -.004, .010, 1, pah=.002)
    lev("arka arma", "bagaj", "krom", "A", ov(.058, .070, 1.050), -.004, .018, 1, pah=.006, delik=[ov(.048, .059, 1.050)], adim=5)
    lev("arka arma ic", "bagaj", "piyano", "A", ov(.049, .060, 1.050), -.004, .009, 1, pah=.002)

    def plaka(ad, kt, y, z, yon, egim):
        R = d.donme(0, egim) if yon > 0 else d.donme(1, 180) @ d.donme(0, egim)
        r = lambda w, h, k=.008: [[w - k, -h], [w, -h + k], [w, h - k], [w - k, h], [-w + k, h], [-w, h - k], [-w, -h + k], [-w + k, -h]]  # noqa: E731
        for ek, mal, p, h0, h1, pah in (("cerceve", "plastik", r(.268, .063), -.012, .004, .003), ("", "plaka", r(.260, .055), 0, .006, .0015), (" serit", "mavi", [[-.2595, -.054], [-.225, -.054], [-.225, .054], [-.2595, .054]], .003, .0066, .0003)):
            P, T = d.levha(p, h0, h1, pah)
            L(f"plaka {ad} {ek}", kt, mal, d.tasi(d.normal(P, T, 40), (0, y, z), R), 1)
        a.plaka = getattr(a, "plaka", []) + [(kt, (0, y, z), R)]
    q = a.yer("O", np.array([[0, .548]]))[0][0]
    plaka("on", "on", .548, q[2] + .014, 1, -3)
    L("plaka alti arka", "arka", "plastik", d.kutu((0, .640, -1.965), (.335, .058, .035), 9), 1)
    plaka("arka", "arka", .632, -2.012, -1, -6)

    # ---- tekerler
    r, j = ak["r"], ak["jant"]
    alti = lambda cx, cy, R0, der: [[cx + R0 * np.cos(np.radians(der + 60 * i)), cy + R0 * np.sin(np.radians(der + 60 * i))] for i in range(6)]  # noqa: E731
    y0 = ak["en"] / 2 - .010
    tek = [("lastik", d.lastik(r, j, ak["en"]))]
    tek.append(("jantkoyu", birlestir([d.dondur([(j + .006, y0 + .004), (j + .004, y0 + .009), (j - .004, y0 + .008), (j - .010, y0 - .004), (j - .016, y0 - .05), (j - .02, -.08)], 128), d.dondur([(j - .02, -.08), (.05, -.085), (0, -.085)], 64)])))
    koyu, acik_, yay = [], [], []
    for i in range(3):
        t = np.radians(23 + 120 * i)
        cx, cy = .575 * j * np.cos(t), .575 * j * np.sin(t)
        der = 23 + 120 * i + 30
        koyu.append(d.levha(alti(cx, cy, .475 * j, der), y0 - .040, y0 - .006, .004, delik=[alti(cx, cy, .335 * j, der)]))
        acik_.append(d.levha(alti(cx, cy, .468 * j, der), y0 - .010, y0 + .001, .0015, delik=[alti(cx, cy, .400 * j, der)]))
        t = np.radians(83 + 120 * i)
        cx, cy = .660 * j * np.cos(t), .660 * j * np.sin(t)
        koyu.append(d.levha(alti(cx, cy, .345 * j, der), y0 - .042, y0 - .012, .004, delik=[alti(cx, cy, .245 * j, der)]))
        # küçük altıgenin yalnız dış üç kenarı parlaktır
        o_, i_ = np.array(alti(cx, cy, .345 * j, der)), np.array(alti(cx, cy, .285 * j, der))
        k_ = np.argsort(-(o_ @ [np.cos(t), np.sin(t)]))[:4]
        ac = np.angle(np.exp(1j * (np.arctan2(*(o_[k_] - [cx, cy]).T[::-1]) - t)))
        k_ = k_[np.argsort(ac)]
        acik_.append(d.levha(np.concatenate([o_[k_], i_[k_][::-1]]), y0 - .012, y0 - .001, .0015))
        for t0 in (53, 113):
            q0 = np.radians(np.linspace(t0 + 120 * i - 13, t0 + 120 * i + 13, 9))
            yay.append(d.levha(np.concatenate([np.c_[np.cos(q0), np.sin(q0)] * .975 * j, np.c_[np.cos(q0), np.sin(q0)][::-1] * .945 * j]), y0 - .02, y0 - .001, .001))
    kol3 = [d.levha([[.0, -.05 * j], [.95 * j, -.10 * j], [.95 * j, .10 * j], [0, .05 * j]], y0 - .045, y0 - .016, .004)]
    for t in range(6):
        c, s = np.cos(np.radians(53 + 60 * t)), np.sin(np.radians(53 + 60 * t))
        P, T = kol3[0]
        koyu.append((np.c_[P[:, 0] * c - P[:, 1] * s, P[:, 0] * s + P[:, 1] * c, P[:, 2]], T))
    tek += [("jantkoyu", birlestir([d.duz(q) for q in koyu])), ("jant", birlestir([d.duz(q) for q in acik_ + yay]))]
    tek.append(("jantkoyu", d.dondur([(0, y0 - .002), (.032, y0 - .003), (.036, y0 - .008), (.060, y0 - .014), (.066, y0 - .03)], 64)))
    tek.append(("krom", birlestir([d.dondur([(.020, y0 - .001), (.023, y0 + .0012), (.027, y0 + .0012), (.030, y0 - .003)], 48)] + [d.tasi(d.dondur([(0, .006), (.008, .006), (.0085, .0), (.0085, -.012)], 12), (y0 - .016, .049 * np.cos(q), .049 * np.sin(q))) for q in np.arange(4) * np.pi / 2 + .4])))
    tek.append(("disk", d.dondur([(.06, .012), (.142, .012), (.145, .009), (.145, -.009), (.142, -.012), (.06, -.012)], 96)))
    tek.append(("plastik", d.kutu((.004, .0, .115), (.032, .075, .034), 4)))
    for ad, z in (("on", ak["on"]), ("arka", ak["arka"])):
        for i, (mal, g) in enumerate(tek):
            L(f"teker {ad} {i}", "teker " + ad, mal, d.tasi(g, (ak["iz"], ak["y"], z), d.donme(0, 0 if ad == "on" else 23)))
    return a


def a_f(b, pay):
    """Ag.kes'e verilecek uzaklık: bölgeyi ağın kendi noktalarında hesaplar"""
    return lambda m: b.f(m) + pay


from .ec3ic import GEREC  # noqa: E402

BOYA = {
    **GEREC,
    "boya": ("#9a0410", dict(metal=.1, puruz=.42, parlak=.12, kaplama=1, kpuruz=.02)), "tavan": ("#0b0c0e", dict(puruz=.3, kaplama=.6, kpuruz=.03)), "piyano": ("#08090a", dict(puruz=.25, kaplama=.6, kpuruz=.03)),
    "plastik": ("#1b1d20", dict(puruz=.55)), "siyah": ("#050506", dict(puruz=.7)), "gumus": ("#b4b8bd", dict(metal=.6, puruz=.34)), "krom": ("#e6e8ea", dict(metal=1, puruz=.09)), "gri": ("#6d7178", dict(metal=.8, puruz=.3)),
    "farkoyu": ("#121417", dict(puruz=.28, metal=.3)), "led": ("#ffffff", dict(isik=5.0, irenk="#eaf3ff")), "mercek": ("#9fb4c8", dict(metal=.55, puruz=.05, kaplama=1)), "sari": ("#d9e400", dict(puruz=.35, isik=.25)),
    "stopled": ("#ff1a1a", dict(isik=2.6, irenk="#ff1408")), "stopkoyu": ("#7a0509", dict(puruz=.18, kaplama=1, isik=.2)), "ayna": ("#dfe6ee", dict(metal=1, puruz=.02)), "farcam2": ("#e9edf1", dict(puruz=.1, metal=.3, kaplama=1)),
    "lastik": ("#141517", dict(puruz=.72)), "jant": ("#d7dade", dict(metal=1, puruz=.2)), "jantkoyu": ("#0d0e10", dict(puruz=.28, kaplama=.6)), "disk": ("#8d9196", dict(metal=1, puruz=.32)),
    "ictrim": ("#3a3e45", dict(puruz=.6)), "ictavan": ("#c3c6ca", dict(puruz=.85)), "kumas": ("#9aa0a8", dict(puruz=.88)), "ekran": ("#0a1420", dict(puruz=.12, kaplama=1)), "plaka": ("#f2f3f4", dict(puruz=.35)), "mavi": ("#123a9c", dict(puruz=.35)), "yazi": ("#0b0c0e", dict(puruz=.4)),
}
CAM = {"cam": ("#f2f8f7", .97), "camkoyu": ("#c4d0d3", .80), "farcam": ("#f6fbff", .97), "stopcam": ("#d9433f", .72)}
