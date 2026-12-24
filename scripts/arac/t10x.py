"""Togg T10X: uzunluk 4,599 - genişlik 1,886 - yükseklik 1,676 - dingil 2,89 (m). Hatlar karelere bakılarak çizildi; şarj girişi sağ ön çamurlukta, tekerin arkasında."""
import numpy as np

from . import detay as d
from . import ec3ic
from . import mek as m
from . import ortak as o
from .kur import A, O, Y, birlestir, cizgi

G = {
    "aks": {"on": 1.445, "arka": -1.445, "y": .368, "r": .368, "jant": .256, "iz": .812, "yuva": .432, "en": .235},
    "kemer": 1.13, "camalt": 1.15,
    "yan": [[2.10, .245, 1], [2.22, .262], [2.280, .30], [2.302, .38], [2.309, .50], [2.310, .62], [2.306, .74], [2.294, .86], [2.268, .945], [2.215, .998], [2.10, 1.040], [1.9, 1.080], [1.6, 1.122], [1.35, 1.150], [1.16, 1.168, 1],
            [.95, 1.290], [.72, 1.410], [.48, 1.515], [.27, 1.580], [.05, 1.618], [-.25, 1.640], [-.7, 1.644], [-1.2, 1.624], [-1.6, 1.586], [-1.93, 1.535, 1], [-1.97, 1.455], [-2.07, 1.290], [-2.15, 1.150], [-2.20, 1.060],
            [-2.222, .96], [-2.232, .86], [-2.240, .77], [-2.250, .715, 1], [-2.276, .66], [-2.284, .56], [-2.272, .43], [-2.22, .335], [-2.10, .285, 1], [-1.0, .205, 1], [1.0, .205, 1]],
    "duzey": [[[-2.3, .27, .74], [-1.0, .21, .80], [1.0, .21, .80], [2.3, .25, .74]],
              [[-2.3, .38, .865], [-1.0, .36, .895], [1.0, .36, .895], [2.3, .36, .87]],
              [[-2.3, .58, .905], [-1.0, .56, .922], [1.0, .56, .922], [2.3, .56, .905]],
              [[-2.3, .80, .90], [-1.0, .80, .934], [1.0, .78, .932], [2.3, .76, .905]],
              [[-2.3, 1.0, .865], [-1.4, 1.03, .930], [0, 1.0, .926], [1.0, .975, .922], [1.6, .955, .912], [2.3, .92, .88]],
              [[-2.3, 1.14, .76], [-1.6, 1.175, .825], [-1.0, 1.175, .85], [-.2, 1.135, .862], [.9, 1.095, .855], [1.4, 1.055, .84], [2.3, .985, .80]],
              [[-2.1, 1.42, .60], [-1.5, 1.505, .645], [-.6, 1.572, .675], [0, 1.560, .68], [.35, 1.480, .70], [.7, 1.325, .735], [1.1, 1.135, .80]],
              [[-2.1, 1.49, .545], [-1.5, 1.568, .588], [-.6, 1.628, .615], [0, 1.616, .62], [.35, 1.535, .645], [.7, 1.38, .69], [1.1, 1.17, .765]]],
    "onkavis": [[0, 0], [.25, .007], [.45, .027], [.62, .068], [.72, .115], [.80, .185], [.86, .285], [.91, .45], [.98, .8]],
    "camkavis": [[0, 0], [.3, .018], [.5, .055], [.65, .10], [.80, .17]],
    "arkakavis": [[0, 0], [.3, .008], [.5, .028], [.68, .075], [.79, .14], [.86, .24], [.91, .40], [.98, .7]],
    "bombe": [[0, 0], [.3, .008], [.45, .020], [.60, .045], [.74, .082], [.86, .135], [.96, .20]],
    "yuvarlak": {"tavan": .085, "kaput": .065, "on": .060, "arka": .060}, "sisme": [.014, .018],
    "kirim": [{"p": [[2.0, .955], [1.5, .985], [.9, .99], [.2, .995], [-.5, 1.012], [-1.2, 1.05], [-1.9, 1.085]], "a": .012, "b": .05, "c": .13, "s0": .1, "s1": .15},
              {"p": [[.85, .50], [.3, .515], [-.3, .545], [-.95, .62]], "a": .013, "b": .14, "c": .06, "s0": .2, "s1": .2}],
    "kaputhat": [{"p": [[1.2, .52], [1.6, .47], [2.2, .38]], "a": .012, "b": .10}, {"p": [[1.12, .74], [1.6, .72], [2.1, .64]], "a": .012, "b": .08}],
    "kabarti": [{"gor": "O", "p": [[-.3, .985, 1], [.60, .975], [.70, .91], [.66, .78], [.50, .585, 1], [-.3, .575, 1]], "h": .012, "k": .02},
                {"gor": "A", "p": [[-.3, .99, 1], [.55, .985], [.58, .88], [.50, .77, 1], [-.3, .765, 1]], "h": -.012, "k": .02}],
}
SARJ = (.912, .745, .066, .088)
P = {
    "camurlukplastik": .046, "marspiyel": [[1.02, -.2, 1], [1.02, .368, 1], [.7, .372], [-.7, .392], [-1.02, .415, 1], [-1.02, -.2, 1]],
    "onalt": lambda: (O([[-.3, .292, 1], [2, .292, 1], [2, -1, 1], [-.3, -1, 1]]) & cizgi(2, 1.9, -1)) | Y([[1.6, -.2, 1], [1.6, .42, 1], [1.95, .43], [2.06, .40], [2.7, .36, 1], [2.7, -.2, 1]]),
    "arkaalt": lambda: A([[-.4, .52, 1], [.50, .52, 1], [.64, .60], [1.2, .60, 1], [1.2, -1, 1], [-.4, -1, 1]]) & cizgi(2, -1.6),
    "oncam": [[-.4, 1.176, 1], [.3, 1.181], [.60, 1.196], [.735, 1.214, 1], [.70, 1.315], [.625, 1.495], [.592, 1.548, 1], [.3, 1.574], [-.4, 1.580, 1]],
    "arkacam": [[-.4, 1.512, 1], [.50, 1.500, 1], [.555, 1.45], [.635, 1.27], [.655, 1.20], [.63, 1.172, 1], [.3, 1.160], [-.4, 1.156, 1]],
    "dlo": [[.950, 1.112, 1], [.70, 1.305], [.42, 1.452], [.15, 1.538], [-.17, 1.572], [-.7, 1.584], [-1.1, 1.570], [-1.45, 1.532], [-1.65, 1.480], [-1.725, 1.420, 1], [-1.64, 1.30], [-1.53, 1.212, 1], [-1.2, 1.186], [-.5, 1.155], [.3, 1.124]],
    "camon": [[.875, 1.134, 1], [.70, 1.276], [.42, 1.424], [.15, 1.511], [-.095, 1.543, 1], [-.105, 1.3], [-.110, 1.152, 1], [.3, 1.140]],
    "camarka": [[-.235, 1.158, 1], [-.225, 1.3], [-.220, 1.553, 1], [-.7, 1.562], [-1.05, 1.550], [-1.185, 1.541, 1], [-1.190, 1.4], [-1.165, 1.200, 1], [-.7, 1.176]],
    "kelebek": [[-1.285, 1.212, 1], [-1.300, 1.4], [-1.295, 1.529, 1], [-1.45, 1.510], [-1.62, 1.464], [-1.692, 1.416, 1], [-1.61, 1.305], [-1.51, 1.229, 1]],
    "cita": .013, "citamal": "krom",
    "onkapi": [[.79, .2, 1], [.795, .6], [.80, .9], [.85, 1.045], [.968, 1.118, 1], [.70, 1.332], [.42, 1.484], [.15, 1.570], [-.17, 1.604, 1], [-.17, 1.1], [-.165, .6], [-.15, .2, 1]],
    "arkakapi": [[-.17, 1.604, 1], [-.7, 1.616], [-1.10, 1.602], [-1.255, 1.590, 1], [-1.262, 1.4], [-1.245, 1.2], [-1.20, 1.0], [-1.10, .82], [-1.02, .62], [-.985, .36], [-.98, .2, 1], [-.15, .2, 1], [-.165, .6], [-.17, 1.1]],
    "tavan": [[.235, -.4, 1], [.232, .35], [.205, .565, 1], [0, .592], [-.6, .600], [-1.3, .578], [-1.86, .530, 1], [-1.885, .3], [-1.89, -.4, 1]], "tavany": 1.46,
    "tavancam": [[.11, -.4, 1], [.105, .40], [.08, .475, 1], [-1.18, .46, 1], [-1.22, .38], [-1.22, -.4, 1]],
    "kaput": [[1.105, -.4, 1], [1.105, .40], [1.080, .66], [1.055, .790, 1], [1.5, .815], [1.9, .800], [2.08, .735], [2.17, .62], [2.225, .4], [2.243, 0], [2.243, -.4, 1]], "kaputy": .93,
    "ontampon": [[2.7, -.2, 1], [2.7, 1.2, 1], [2.02, 1.2, 1], [1.96, .97], [1.89, .86], [1.84, .72], [1.80, .60, 1], [1.80, -.2, 1]],
    "camurluk": [[.79, .2, 1], [.795, .6], [.80, .9], [.85, 1.045], [.968, 1.118, 1], [1.2, 1.3, 1], [2.7, 1.3, 1], [2.7, .2, 1]],
    "sarj": SARJ,
    "kol": [("on", "onkapi", .045, .965, .115), ("arka", "arkakapi", -.955, .995, .115)], "kolkat": "kapikolu", "kolmal": "kolboya",
    "bagaj": [[-.4, 1.75, 1], [.515, 1.75, 1], [.60, 1.48], [.70, 1.24], [.735, 1.12], [.735, 1.0], [.70, .87], [.63, .775], [.57, .728, 1], [-.4, .728, 1]], "bagajz": -1.72,
    "arkatampon": [[-.4, .728, 1], [.57, .728, 1], [.72, .86, 1], [1.2, .91, 1], [1.2, -1, 1], [-.4, -1, 1]], "tamponz": -1.86, "direkz": -.9,
    "icalt": .72, "icon": 1.10, "icarka": -2.0, "bel": 1.145, "kapiz": (.77, -.17, -1.17), "alty": .385,
    "ayna": ((1.035, 1.190, .655), 8, (.115, .078, .072)), "silecek": {"on": [((.66, 1.212), (.02, 1.232), (.46, 1.180)), ((.02, 1.203), (-.56, 1.228), (-.10, 1.175))], "arka": ((-.02, 1.190), (-.30, 1.197))},
    "ray": dict(z0=.08, z1=-1.62, x=[(-1.7, .515), (-1.0, .560), (0, .562), (.1, .555)], yuk=.034, mal="gumus", en=.013),
    "ruzgarlik": dict(w=.55, y=1.548, z=-1.86, boy=.185, kalin=.022, dus=.020), "anten": (1.603, -1.42),
    "plaka": [("on", "on", .515, 2.322, 1, -2), ("arka", "bagaj", .872, -2.240, -1, 6)],
}


def on_yuz(a):
    L, lev = a.ekle, a.lev
    # ---- far: ince, yana dönen; üst kenarda ışık çizgisi
    far = O([[.672, .953, 1], [.660, .885, 1], [.74, .872], [.98, .900, 1], [.98, 1.06, 1], [.84, 1.005], [.75, .974]]) & Y([[1.80, 1.025, 1], [1.88, .945], [1.99, .868, 1], [2.7, .82, 1], [2.7, 1.06, 1]])
    a.yuva("far yuva", "on", "farkoyu", far, .060, "farkoyu")
    L("far cam", "on", "farcam", a.bolge(far, .0025).kay(-.0005).etek(.003, .012))
    lev("far led", "on", "led", "O", [[.690, .945], [.76, .966], [.838, .992], [.838, .981], [.762, .955], [.692, .933]], -.020, -.007, pah=.002)
    lev("far led 2", "on", "led", "O", [[.684, .899], [.80, .891], [.80, .885], [.684, .892]], -.024, -.012, pah=.0015)
    lev("far dortlu", "on", "sinyal", "O", [[.690, .931], [.76, .951], [.838, .977], [.838, .969], [.762, .942], [.692, .922]], -.022, -.009, pah=.0015)
    for i in range(3):
        x, y = .700 + i * .047, .908 + i * .0085
        q = [[x, y], [x + .040, y + .006], [x + .040, y + .036], [x, y + .026]]
        lev(f"far modul {i}", "on", "krom", "O", q, -.056, -.034, pah=.004, delik=[[[x + .006, y + .007], [x + .034, y + .012], [x + .034, y + .030], [x + .006, y + .020]]])
        lev(f"far mercek {i}", "on", "mercek", "O", [[x + .005, y + .006], [x + .035, y + .011], [x + .035, y + .031], [x + .005, y + .021]], -.054, -.034, pah=.007, adim=5)
    a.yer_ac("far", "on", far)
    # ---- ızgara: dikey, ortası dolgun parlak çubuklar
    iz = O([[-.3, .938, 1], [.45, .935], [.59, .928], [.640, .895, 1], [.622, .80], [.56, .695], [.468, .628, 1], [-.3, .614, 1]])
    a.yuva("izgara", "on", "siyah", iz, .045)
    alt_y = lambda x: np.interp(x, [0, .44, .54, .60, .632], [.622, .632, .690, .775, .865])  # noqa: E731
    ust_y = lambda x: np.interp(x, [0, .45, .58, .63], [.932, .929, .923, .902])  # noqa: E731
    for i in range(13):
        x = .0245 + i * .0485
        y0, y1 = alt_y(x) + .003, ust_y(x) - .003
        u = np.linspace(0, 1, 13)
        w = np.interp(u, [0, .18, .42, .72, 1], [.0045, .0125, .0170, .0110, .0060])
        p = np.concatenate([np.c_[x + w, y0 + (y1 - y0) * u], np.c_[x - w, y0 + (y1 - y0) * u][::-1]])
        lev(f"izgara cubuk {i}", "on", "krom" if i % 1 == 0 else "gri", "O", p.tolist(), -.040, -.003, pah=.007, adim=4)
        lev(f"izgara oyuk {i}", "on", "piyano", "O", np.concatenate([np.c_[x + w[2:-2] * .42, (y0 + (y1 - y0) * u)[2:-2]], np.c_[x - w[2:-2] * .42, (y0 + (y1 - y0) * u)[2:-2]][::-1]]).tolist(), -.004, -.0022, pah=.0005)
    a.yer_ac("izgara", "on", iz)
    a.panel("izgara cerceve", "on", "krom", (iz.pay(-.014) - iz) & O([[-.3, .915, 1], [.9, .915, 1], [.9, .5, 1], [-.3, .5, 1]]), .0006, .003, .004, derin=.010)
    a.panel("izgara ust", "on", "piyano", (iz.pay(-.030) - iz) & O([[-.3, 1.1, 1], [.655, 1.1, 1], [.655, .90, 1], [-.3, .90, 1]]), .0006, .003, .001)
    # ---- yan hava girişi ve ışık
    kep = O([[.640, .712, 1], [.80, .728], [.888, .712, 1], [.915, .57], [.900, .455, 1], [.80, .432], [.715, .50], [.655, .60]]) & Y([[1.93, .80, 1], [1.95, .60], [1.97, .40, 1], [2.7, .40, 1], [2.7, .80, 1]])
    a.oyuk("kepce", "on", "piyano", kep, .050)
    lev("gunduz farı", "on", "led", "O", [[.790, .714], [.860, .703], [.882, .57], [.874, .468], [.864, .468], [.870, .57], [.849, .692], [.790, .704]], -.046, -.006, pah=.003)
    lev("sis yuva", "on", "plastik", "O", o.daire_p(.765, .585, .042), -.050, -.024, pah=.004, delik=[o.daire_p(.765, .585, .034)])
    lev("sis", "on", "mercek", "O", o.daire_p(.765, .585, .033), -.050, -.028, pah=.010, adim=5)
    a.izgara("kepce cizgi", "on", "plastik", "O", [((.66, y), (.86, y - .004)) for y in (.48, .51, .54, .63, .66)], .004, -.050, -.034, kep)
    # ---- alt hava girişi ve gümüş koruma
    alt = O([[-.3, .545, 1], [.50, .547, 1], [.585, .485], [.640, .402, 1], [.545, .362, 1], [-.3, .350, 1]])
    a.yuva("alt izgara", "on", "siyah", alt, .055)
    a.izgara("alt izgara cubuk", "on", "plastik", "O", [((-.02, y), (.66, y + .002)) for y in (.385, .420, .455, .490, .522)], .0075, -.050, -.012, alt)
    a.yer_ac("alt izgara", "on", alt)
    gumus = O([[-.3, .350, 1], [.545, .362, 1], [.655, .412, 1], [.735, .398, 1], [.665, .318, 1], [.55, .292, 1], [-.3, .282, 1]])
    a.panel("koruma", "on", "gumus", gumus, .0012, .003, .008)
    a.panel("on yanak", "on", "plastik", O([[.655, .41, 1], [.70, .45], [.95, .47, 1], [1.2, .47, 1], [1.2, 0, 1], [.55, 0, 1], [.55, .29, 1], [.665, .318, 1], [.735, .398, 1]]) & cizgi(2, 1.80, -1), .0012, .004, .002)
    o.arma(a, .993, None, (.052, .024))


def arka_yuz(a):
    L, lev = a.ekle, a.lev
    yan = Y([[-1.82, 1.092, 1], [-1.93, 1.035], [-2.0, .925, 1], [-2.7, .90, 1], [-2.7, 1.14, 1]])
    stop = A([[-.3, 1.062, 1], [.45, 1.062], [.62, 1.074], [1.2, 1.125, 1], [1.2, .93, 1], [.80, .945], [.66, .985], [.50, 1.008], [-.3, 1.010, 1]]) & yan
    ic, dis = A([[-1, 2, 1], [.655, 2, 1], [.655, 0, 1], [-1, 0, 1]]), A([[.662, 2, 1], [2, 2, 1], [2, 0, 1], [.662, 0, 1]])
    for ad, kt, b in (("", "bagaj", stop & ic), (" yan", "arka", stop & dis)):
        a.yuva("stop yuva" + ad, kt, "farkoyu", b, .040)
        L("stop cam" + ad, kt, "stopcam", a.bolge(b, .0025).kay(.001).etek(.0035, .012))
    lev("stop serit", "bagaj", "stopled", "A", [[-.02, 1.045], [.45, 1.045], [.645, 1.056], [.645, 1.042], [.45, 1.031], [-.02, 1.031]], -.024, -.008, 0, pah=.002)
    for i, (y, x1) in enumerate(((1.058, .87), (1.018, .87), (.978, .865))):
        lev(f"stop yan {i}", "arka", "stopled", "A", [[.672, y - .004], [x1, y + .012], [x1, y - .001], [.672, y - .017]], -.026, -.009, pah=.002)
    lev("dortlu arka", "dortlu", "sinyal", "A", [[.690, .990], [.848, 1.010], [.848, 1.052], [.690, 1.038]], .0012, .0045, pah=.0015)   # yalnız dörtlüler yanarken görünür
    a.yer_ac("stop", "bagaj", stop)
    ark = A([[-.4, .418, 1], [.50, .418, 1], [.625, .500, 1], [.735, .490, 1], [.665, .345, 1], [.55, .300, 1], [-.4, .285, 1]])
    a.panel("arka koruma", "arka", "gumus", ark, .0012, .003, .007)
    lev("reflektor", "arka", "stopkoyu", "A", [[.64, .618], [.80, .640], [.80, .622], [.64, .600]], -.002, .006, pah=.002)
    o.arma(a, None, 1.118, (.050, .026))


def teker(a):
    def kol(j, y0):
        return [("jantkoyu", o.kollar(10, .066, j - .004, .0135, .0185, y0, (-.055, -.016), yay=15) + o.kollar(10, .10, j - .004, .004, .007, y0, (-.055, -.024), der=18, yay=15)),
                ("jant", o.kollar(10, .070, j - .002, .0050, .0085, y0, (-.018, -.001), der=1.6, yay=15, pah=.0025))]
    o.teker(a, kol)


SX, DY, DZ = 1.07, .055, .175                          # ë-C3 ölçüsündeki ön bölmenin buradaki yeri
AKU = (ec3ic.AKU[0] * SX, ec3ic.AKU[1] + DY, ec3ic.AKU[2] + DZ)
KUTU = (0, .612 + DY, 1.445 + DZ)                      # yüksek gerilim dağıtım kutusunun kapağı
OBC = (-.10 * SX, .80 + DY, 1.10 + DZ)
EKRAN = (0, 1.096, .800)
BAT = (-1.02, .98, .30)                                # batarya: arka, ön, üst


def ic(a):
    a.donustur(ec3ic.on_bolme, SX, DY, DZ, at=("motor", "stator", "sargi", "faz", "rotor", "mil", "rulman", "reduktor", "aks", "hv ana", "kompresor", "hv komp", "hortum 1", "hortum 2", "kelepce ", "hv kelepce"))
    a.parca = [(ad, kt, "obc" if ad == "sarj cihazi" else mal, g, t) for ad, kt, mal, g, t in a.parca]
    T = lambda ad, kt, mal, g: a.ekle(ad, kt, mal, g, 1)  # noqa: E731
    b = m.blok
    ax, ay, az = AKU
    T("doluluk zemin", "aku", "koyudelik", b((ax, ay + .0905, az + .060), (.062, .0022, .0165), .003))
    for i in range(5):
        T(f"doluluk {i}", "aku", f"dolu{i}", b((ax - .046 + i * .023, ay + .0930, az + .060), (.0092, .0016, .0115), .0015))
    platform(a)
    # dağıtım kutusunun altındaki taşıyıcı
    x, y, z = KUTU
    T("kutu tasiyici", "elektrik", "siyahsac", birlestir([b((0, y - .100, z), (.40, .012, .030), .006), b((0, y - .085, z + .075), (.18, .008, .012), .004), b((0, y - .085, z - .075), (.18, .008, .012), .004), *[b((s * .375, y - .115, z), (.030, .030, .045), .008) for s in (-1, 1)], *[b((s * .12, y - .080, z), (.016, .010, .10), .003) for s in (-1, 1)]]))
    T("kutu tasiyici civata", "elektrik", "celik", birlestir([m.civata((s * .375 + q, y - .085, z), "+y", .007, .007) for s in (-1, 1) for q in (-.014, .014)]))
    T("bolme alt kapak", "govde", "plastik", birlestir([b((0, .40, 1.55), (.36, .008, .34), .006), *[b((q, .409, 1.55), (.004, .003, .30), .002) for q in np.linspace(-.30, .30, 9)]]))
    batarya(a)
    n = len(a.parca)
    ec3ic.SARJ, eski = SARJ, ec3ic.SARJ
    ec3ic.sarj(a)
    ec3ic.SARJ = eski
    yer, R = np.array(a.bilgi["sarj"]["P"]), np.array(a.bilgi["sarj"]["R"])
    gx, gy = .026, .018
    for ad, dis, ic_ in (("ac", m.cember(.0372, 56, (gx, gy)), m.cember(.0350, 56, (gx, gy))), ("dc", m.yuvarlak(.0385, .0205, .0204, 12, (gx, gy - .0475)), m.yuvarlak(.0360, .0185, .0184, 12, (gx, gy - .0475)))):
        g = m.govde(dis, -.026, -.0085, yon="+z", delik=[ic_], pah=.0006)
        if ad == "ac":                                 # alt yay DC yuvasının üstüne binmez
            g = g.kes(lambda q: gy - .029 - q.P[:, 1])
        else:
            g = g.kes(lambda q: q.P[:, 1] - (gy - .0305))
        a.ekle(f"sarj {ad} cerceve", "arkacamurluk", f"{ad}isik", d.tasi(g, yer, R), 1)
    a.parca[n:] = [(ad, "camurluk" if kt == "arkacamurluk" else kt, mal, g, "R") for ad, kt, mal, g, _ in a.parca[n:]]
    for k, v in a.bilgi["sarj"].items():               # sağ yana aynalanır
        v = np.array(v)
        if k == "R":
            v = np.diag([-1, 1, 1]) @ v
        else:
            v[0] *= -1
        a.bilgi["sarj"][k] = v.tolist()
    # akım yolu: sağ ön şarj girişi -> şarj cihazı -> dağıtım kutusu -> batarya
    HV["giris"] = [(-.815, .735, .905), (-.70, .72, .93), (-.62, .74, 1.02), (-.50, .84, 1.12), (-.36, .885, 1.20), (OBC[0] - .190 * SX, OBC[1] - .012, OBC[2] + .02)]
    a.parca = [q for q in a.parca if q[0] != "hv soket"]
    HV["ana"] = [(.105, y - .024, z - .10), (.112, y - .030, z - .15), (.13, y - .07, z - .21), (.14, .50, 1.22), (.12, .38, 1.12), (.08, .32, 1.05), (.075, .297, 1.035)]
    HV["ana2"] = [(q[0] - .032, q[1], q[2]) for q in HV["ana"]]
    for k, yol in HV.items():
        a.ekle("hv " + k, "tahrik" if k == "arka" else "elektrik", "hvkablo", m.boru(yol, .0105 if k != "giris" else .0085, 20, 16), 1)
    kabin(a)


HV = {}
AKS = (.05, -2.715)                                    # ë-C3 ölçüsündeki motorun arka aksa taşınması (y, z)


def platform(a):
    """Gövde kalkınca tekerlerin üstünde kalan taşıyıcı: arka aksta motor, ön ve arka alt şasi, salıncaklar, amortisörler. T10X'in tek motorlu sürümü arkadan itişlidir."""
    n = len(a.parca)
    a.donustur(ec3ic.motor, 1.0, *AKS, at=("motor takoz",))
    a.parca[n:] = [(ad, "tahrik", mal, g, t) for ad, _, mal, g, t in a.parca[n:]]
    b, y = m.blok, G["aks"]["y"]
    T = lambda ad, mal, g, t=1: a.ekle(ad, "tahrik", mal, g, t)  # noqa: E731
    HV["arka"] = [(.16, .29, -1.02), (.17, .30, -1.08), (.19, .40, -1.12), (.17, .54, -1.17), (.11, .575, -1.215)]
    for s, z in (("on", G["aks"]["on"]), ("arka", G["aks"]["arka"])):
        i = 1 if z > 0 else -1
        T(f"alt sasi {s}", "siyahsac", birlestir([m.boru([(-.40, .27, z - i * .32), (-.36, .25, z - i * .12), (-.34, .25, z + i * .14), (-.37, .27, z + i * .30)], .026), m.boru([(.40, .27, z - i * .32), (.36, .25, z - i * .12), (.34, .25, z + i * .14), (.37, .27, z + i * .30)], .026), m.boru([(-.37, .265, z + i * .24), (.37, .265, z + i * .24)], .024), m.boru([(-.37, .262, z - i * .20), (.37, .262, z - i * .20)], .026)]))
        a.ekle(f"salincak {s}", "tahrik", "alu", birlestir([m.boru([(.35, .262, z - i * .19), (.50, .258, z - i * .09), (.67, .262, z)], .017), m.boru([(.35, .262, z + i * .15), (.50, .258, z + i * .08), (.67, .262, z)], .017), b((.665, .275, z), (.028, .022, .034), .008)]))
        a.ekle(f"tekerlek tasiyici {s}", "tahrik", "dokum", birlestir([b((.675, y, z), (.022, .095, .045), .012), m.cevirme([(0, .60), (.050, .60), (.058, .61), (.058, .69), (0, .69)], yer=(0, y, z))[0]]))
        a.ekle(f"amortisor {s}", "tahrik", "siyahsac", birlestir([m.boru([(.655, y + .06, z), (.615, y + .30, z)], .021, duz=1), m.cevirme([(0, 0), (.066, 0), (.066, .006), (0, .006)], eksen="y", yer=(.640, y + .165, z))[0], m.cevirme([(0, 0), (.060, 0), (.060, .010), (0, .010)], eksen="y", yer=(.600, y + .385, z))[0]]))
        a.ekle(f"amortisor mil {s}", "tahrik", "krom", m.boru([(.615, y + .30, z), (.600, y + .39, z)], .010, duz=1))
        q = np.linspace(0, 1, 100)
        a.ekle(f"yay {s}", "tahrik", "turuncuyay", m.boru([(.640 - .040 * u + .054 * np.cos(u * 11 * np.pi), y + .172 + .212 * u, z + .054 * np.sin(u * 11 * np.pi)) for u in q], .0062, 8, duz=1))


def batarya(a):
    """Tabandaki batarya: tava, kapak, modüller, bağlantı çubukları, yönetim kartı"""
    from .kur import Ag
    T = lambda ad, kt, mal, g: a.ekle(ad, kt, mal, Ag(g.P + [0, .035, 0], g.N, g.T), 1)  # noqa: E731   tabandan .035 yukarıda
    b = m.blok
    z0, z1, y1 = BAT
    zo, bz = (z0 + z1) / 2, (z1 - z0) / 2
    T("batarya tava", "batarya", "alu", birlestir([b((0, .192, zo), (.70, .010, bz), .006), *[b((s * .708, .235, zo), (.022, .052, bz), .008) for s in (-1, 1)], *[b((0, .235, z), (.70, .050, .016), .006) for z in (z0, z1)], b((0, .225, zo), (.014, .032, bz - .02), .003), *[b((0, .222, z), (.68, .026, .006), .002) for z in np.linspace(z0, z1, 7)[1:-1]]]))
    T("batarya kulak", "batarya", "siyahsac", birlestir([b((s * .735, .215, z), (.016, .012, .040), .005) for s in (-1, 1) for z in np.linspace(z0 + .12, z1 - .12, 6)]))
    T("batarya civata", "batarya", "celik", m.civatalar([(s * .738, .227, z) for s in (-1, 1) for z in np.linspace(z0 + .12, z1 - .12, 6)], "+y", .008, .008))
    mod, uc, bant, kut = [], [], [], []
    zs = np.linspace(z0, z1, 7)
    for i in range(6):
        zm, dz = (zs[i] + zs[i + 1]) / 2, (zs[1] - zs[0]) / 2 - .014
        for s in (-1, 1):
            for x in (.185, .520):
                c = (s * x, .240, zm)
                mod.append(b(c, (.150, .034, dz), .005))
                mod += [b((c[0], .2755, zm + q), (.146, .0012, .0040), .0008, 1) for q in np.linspace(-dz + .012, dz - .012, 14)]
                uc.append(b((c[0], .240, zm + dz + .003), (.150, .032, .003), .001))
                bant.append(b((c[0] - .10, .2785, zm), (.012, .0016, dz - .008), .0008, 1))
                bant.append(b((c[0] + .10, .2785, zm), (.012, .0016, dz - .008), .0008, 1))
                kut += [b((c[0] - .10, .281, zm + dz - .012), (.014, .003, .010), .001), b((c[0] + .10, .281, zm - dz + .012), (.014, .003, .010), .001)]
    T("batarya modul", "batarya", "modul", birlestir(mod))
    T("batarya modul uc", "batarya", "alu", birlestir(uc))
    T("batarya baglanti", "batarya", "bakir", birlestir(bant))
    T("batarya kutup", "batarya", "turuncu", birlestir(kut))
    T("batarya kart", "batarya", "pcb", b((0, .288, z1 - .075), (.12, .003, .045), .001))
    T("batarya kart cip", "batarya", "cip", birlestir([b((x, .2925, z1 - .075 + q), (.010, .002, .010), .0008) for x, q in ((-.08, .01), (-.04, -.012), (.0, .008), (.045, -.01), (.085, .01))]))
    g = [b((0, y1 + .004, zo), (.725, .006, bz + .010), .004)] + [b((x, y1 + .012, zo), (.030, .005, bz - .06), .004) for x in (-.56, -.36, -.16, .16, .36, .56)]
    T("batarya kapak", "batkapak", "siyahsac", birlestir(g))
    T("batarya kapak civata", "batkapak", "celik", m.civatalar([(s * .706, y1 + .010, z) for s in (-1, 1) for z in np.linspace(z0 + .03, z1 - .03, 14)] + [(x, y1 + .010, z) for z in (z0 + .004, z1 - .004) for x in np.linspace(-.6, .6, 9)], "+y", .0055, .005))
    T("batarya fis", "batarya", "turuncu", m.konnektor((.075, .262, z1 + .016), "+z", .050, .020, .030))


def kabin(a):
    """T10X'in kendi göğsü: boydan boya ekran, altında havalandırma ve parlak şerit, orta alt ekran, çevirmeli vites"""
    dy, dz = .075, .175
    a.donustur(ec3ic.kabin, 1.06, dy, dz, at=("ekran", "gosterge", "klima", "izgara", "ambiyans", "dortlu", "gogus", "torpido", "konsol", "telefon", "secici", "p dugme", "park", "bardak", "hiz", "hazir", "taban", "ic ayna"))
    for i, (ad, kt, mal, g, t) in enumerate(a.parca):  # alçak direksiyon: sürücü ekranı üstünden görünür
        if ad in DIREKSIYON:
            g.P = g.P + [0, -.130, -.010]
    a.yazilar = [(ad, kt, me, bo, mal, (y[0], y[1] - .130, y[2] - .010) if ad in DIREKSIYON else y, R) for ad, kt, me, bo, mal, y, R in a.yazilar]
    T = lambda ad, mal, g, kt="ic": a.ekle(ad, kt, mal, g, 1)  # noqa: E731
    b = m.blok
    kx = lambda p, x0, x1, pah=.004: m.govde([(-z, y) for z, y in p][::-1], x0, x1, yon="+x", pah=pah)  # noqa: E731
    T("taban", "hali", birlestir([b((0, .345, -.25), (.74, .028, 1.33), .02), b((0, .395, -.40), (.13, .05, 1.05), .03)]))
    W = .745
    T("gogus ust", "ictrim", birlestir([kx([(z1, 1.168), (z1 - .02, 1.1755), (.86, 1.176), (.815, 1.170), (.790, 1.160), (.795, 1.148), (z1, 1.148)], -w, w, .006) for w, z1 in ((q, 1.075 - .175 * (q / W) ** 2.4) for q in np.linspace(.20, W, 48))]))
    T("gogus dikis", "dikis", b((0, 1.1745, .835), (W - .02, .0008, .0008), .0004, 1))
    T("gogus orta", "ictrim", kx([(.90, 1.150), (.832, 1.150), (.818, 1.030), (.780, 1.022), (.752, 1.005), (.750, .985), (.770, .965), (.90, .955)], -W, W, .008))
    T("gogus serit", "gumus", kx([(.790, .966), (.742, .962), (.730, .950), (.732, .932), (.752, .924), (.80, .924)], -W, W, .006))
    T("gogus isik", "ambiyans", b((0, .9225, .744), (W - .03, .0018, .003), .001, 2))
    T("gogus alt", "ictrim", kx([(.94, .924), (.765, .924), (.748, .905), (.752, .85), (.79, .76), (.86, .665), (.94, .665)], -W, W, .008))
    T("torpido", "ictrim", b((-.42, .835, .752), (.24, .055, .008), .006, R=d.donme(0, 5)))
    for x, w in ((-.01, .150), (.64, .085), (-.64, .085)):
        T(f"havalandirma dip {x}", "koyudelik", b((x, .992, .7485), (w, .0185, .002), .001, 1))
        T(f"havalandirma {x}", "krom", d.tasi(m.govde(m.yuvarlak(w + .006, .0235, .010), -.004, .010, yon="-z", delik=[m.yuvarlak(w, .0180, .006)], pah=.0015), (x, .992, .750)))
        T(f"havalandirma kanat {x}", "ictrim", birlestir([b((x, .992 + v, .7445), (w - .002, .0012, .0070), .0008, 2, R=d.donme(0, -12)) for v in (-.0108, -.0036, .0036, .0108)] + [b((x, .992, .742), (.006, .0165, .004), .001)]))
    # boydan boya ekran
    x0, y0, z0 = EKRAN
    R = d.donme(0, 7)
    ek = lambda g: d.tasi(g, EKRAN, R)  # noqa: E731
    T("ekran govde", "piyano", ek(m.govde(m.yuvarlak(.665, .058, .012), -.012, .010, yon="-z", pah=.003)))
    T("ekran cam", "ekran", ek(m.govde(m.yuvarlak(.658, .052, .008), .009, .0102, yon="-z", pah=.0004)))
    pl = lambda x, y, w, h, r=.003, z=.0108: ek(m.govde(m.yuvarlak(w, h, min(r, w * .99, h * .99), 4, (x, y)), z - .0002, z, yon="-z"))  # noqa: E731   x: ekrana bakınca sağ
    yay = lambda cx, cy, r, w, a0, a1, z=.0110: ek(m.govde(np.concatenate([m.cember(r, 40, (cx, cy), a0, a1), m.cember(r - w, 40, (cx, cy), a0, a1)[::-1]]), z - .0002, z, yon="-z"))  # noqa: E731
    sx = -.372                                          # sürücünün önü (ekrana bakınca sol)
    T("ekran zemin", "ui1", birlestir([pl(sx, 0, .270, .049, .006), pl(.02, 0, .108, .049, .006), pl(.395, 0, .252, .049, .006)]))
    T("ekran gosterge halka", "ui3", birlestir([yay(sx, -.002, .043, .0045, 200, 520), yay(sx, -.002, .035, .0010, 0, 360)]))
    T("ekran gosterge guc", "ui6", yay(sx, -.002, .043, .0045, 120, 235, .0112))
    T("ekran arac", "ui4", birlestir([pl(sx - .165, .006, .016, .032, .010), pl(sx - .165, .010, .011, .008, .003, .0113)]))
    T("ekran arac cam", "ui2", birlestir([pl(sx - .165, .017, .011, .005, .002, .0114), pl(sx - .165, -.012, .011, .004, .002, .0114)]))
    T("ekran sarj cubuk", "ui6", birlestir([pl(sx - .165, -.036, .030, .0040, .0035)]))
    T("ekran satir", "ui4", birlestir([pl(sx + .150, .022, .040, .0018, .001), pl(sx + .140, .010, .030, .0014, .001), pl(sx + .135, -.030, .022, .0020, .001), pl(sx + .185, -.030, .022, .0020, .001), pl(.02, .030, .06, .0018, .001), pl(.005, .018, .045, .0014, .001), pl(-.052, -.012, .016, .016, .0155), pl(.045, -.006, .042, .0018, .001), pl(.038, -.018, .035, .0014, .001)]))
    T("ekran kart", "ui3", birlestir([pl(.225, .001, .060, .040, .006), pl(.460, .001, .165, .040, .006)]))
    yl = lambda q, r: ek(m.boru([(-x, y, -.0113) for x, y in q], r, 8, 10))  # noqa: E731
    T("ekran harita", "ui5", birlestir([yl([(.31, -.02), (.38, -.012), (.46, -.026), (.62, -.018)], .0009), yl([(.34, .036), (.37, .0), (.36, -.035)], .0009), yl([(.31, .018), (.45, .024), (.62, .012)], .0009), yl([(.52, .036), (.51, .0), (.53, -.036)], .0009)]))
    T("ekran rota", "ui6", yl([(.35, -.034), (.40, -.010), (.46, -.002), (.51, .010), (.57, .030)], .0016))
    T("ekran muzik", "ui6", birlestir([pl(.225, .012, .045, .022, .004, .0112), pl(.225, -.022, .035, .0016, .001, .0112)]))
    Ry = R @ d.donme(1, 180)
    yz = lambda ad, met, boy, mal, x, y, kt="ic", h=.0114: a.yazilar.append((ad, kt, met, boy, mal, tuple(np.array(EKRAN) + R @ np.array([-x, y, -h])), Ry))  # noqa: E731
    yz("t hiz", "0", .030, "isikyazi", sx, .002)
    yz("t birim", "km/h", .0085, "isikyazi", sx, -.020)
    yz("t dolu", "%62", .0110, "isikyazi", sx - .110, -.036)
    # uyarı penceresi: yalnız arıza anında görünür
    T("uyari zemin", "uiuyarizemin", pl(sx, .000, .118, .040, .008, .0122), "uyari")
    T("uyari serit", "uiuyari", birlestir([pl(sx, .038, .112, .0012, .001, .0126), ek(m.govde([(-.0105, -.004), (.0105, -.004), (0, .0145)], .0124, .0127, yon="-z", yer=(-sx + .092, 0, 0)))]), "uyari")
    yz("t uyari 0", "!", .0125, "uisiyah", sx - .092, .0032, "uyari", .0130)
    yz("t uyari 1", "ENERJİ SİSTEMİ", .0145, "isikyazi", sx + .014, .011, "uyari", .0126)
    yz("t uyari 2", "ARIZASI", .0145, "uiuyari", sx + .014, -.010, "uyari", .0126)
    T("uyari kart", "uiuyari", birlestir([pl(.225, .001, .060, .040, .006, .0121)]), "uyari2")
    yz("t uyari 3", "!", .055, "isikyazi", .225, .001, "uyari2", .0126)
    # alt dokunmatik ekran
    R2 = d.donme(0, -16)
    e2 = lambda g: d.tasi(g, (0, .838, .738), R2)  # noqa: E731
    T("alt ekran", "piyano", e2(m.govde([(-.150, .064), (-.112, -.066), (.112, -.066), (.150, .064)][::1], -.006, .010, yon="-z", pah=.003)))
    p2 = lambda x, y, w, h, r=.003, z=.0108: e2(m.govde(m.yuvarlak(w, h, min(r, w * .99, h * .99), 4, (x, y)), z - .0002, z, yon="-z"))  # noqa: E731
    T("alt ekran zemin", "ui1", p2(0, .004, .118, .050, .004))
    T("alt ekran kart", "ui3", birlestir([p2(-.026, .014, .022, .018, .003, .0110), p2(.026, .014, .022, .018, .003, .0110)]))
    T("alt ekran simge", "ui4", birlestir([p2(x, -.032, .0055, .0055, .003, .0111) for x in np.linspace(-.088, .088, 7)] + [p2(-.026, .014, .008, .008, .004, .0112), p2(.026, .014, .008, .008, .004, .0112)]))
    # orta konsol ve çevirmeli vites
    T("konsol", "ictrim", birlestir([kx([(.80, .690), (.70, .715), (.60, .720), (.45, .705), (.20, .690), (-.12, .680), (-.15, .660), (-.16, .40), (.80, .40)], -.115, .115, .014), b((0, .690, -.05), (.10, .045, .15), .020)]))
    T("konsol serit", "gumus", birlestir([kx([(.70, .722), (.60, .727), (.45, .712), (.20, .697), (.20, .688), (.45, .703), (.60, .718), (.70, .713)], s * .108 - .006, s * .108 + .006, .002) for s in (-1, 1)]))
    T("konsol panel", "piyano", kx([(.68, .7200), (.60, .7245), (.45, .7095), (.24, .6965), (.24, .690), (.68, .710)], -.098, .098, .002))
    T("cevirme", "ictrim", birlestir([m.cevirme([(0, .716), (.0330, .716), (.0330, .740), (.0315, .743), (0, .743)], eksen="y", yer=(.030, 0, .53))[0]]))
    T("cevirme halka", "krom", m.cevirme([(.0330, .718), (.0365, .718), (.0365, .738), (.0345, .743), (.0325, .743)], eksen="y", yer=(.030, 0, .53))[0])
    for h, u in (("P", 90), ("R", 50), ("N", 10), ("D", -30)):
        a.yazilar.append((f"cevirme {h}", "ic", h, .0085, "isikyazi", (.030 - .023 * np.cos(np.radians(u)), .7434, .53 + .023 * np.sin(np.radians(u))), np.array([[-1, 0, 0], [0, 0, 1], [0, 1, 0.]])))
    T("bardaklik", "koyudelik", birlestir([m.cevirme([(0, .702), (.036, .702), (.036, .7035), (0, .7035)], eksen="y", yer=(s * .040, 0, .36))[0] for s in (-1, 1)]))
    T("bardaklik halka", "krom", birlestir([m.cevirme([(.036, .702), (.0395, .702), (.0395, .705), (.0375, .7065), (.036, .705)], eksen="y", yer=(s * .040, 0, .36))[0] for s in (-1, 1)]))
    a.ekle("ic ayna", "cam", "piyano", birlestir([b((0, 1.455, .56), (.120, .034, .012), .011, 4), m.boru([(0, 1.47, .57), (0, 1.500, .565), (0, 1.520, .55)], .010)]), 1)
    a.ekle("ic ayna cam", "cam", "ayna", b((0, 1.455, .5475), (.112, .027, .001), .0008, 1), 1)


def ucgen(a):
    """Aracın arkasına konan reflektör üçgen"""
    u = lambda r: [(r * np.sin(t), r * np.cos(t)) for t in np.radians((0, 120, 240))]  # noqa: E731
    x, y, z = UCGEN
    T = lambda ad, mal, g: a.ekle(ad, "ucgen", mal, d.tasi(g, (x, y, z)), 1)  # noqa: E731
    T("ucgen dis", "reflektor", m.govde(u(.250), -.006, .006, yon="-z", delik=[u(.170)], pah=.002))
    T("ucgen ic", "reflektorturuncu", m.govde(u(.166), -.003, .003, yon="-z", delik=[u(.105)], pah=.001))
    T("ucgen ayak", "siyahsac", birlestir([m.blok((s * .11, -.135, 0), (.012, .006, .10), .003) for s in (-1, 1)] + [m.blok((0, -.128, 0), (.13, .007, .010), .003)]))


DIREKSIYON = ("simit", "simit dikis", "gobek", "gobek halka", "kol", "kol cerceve", "kol tus", "kol simge", "kumanda kollari")
UCGEN = (-.42, .145, -3.35)


def son(a):
    lev = a.lev
    lev("marspiyel cita", "marspiyel", "krom", "Y", [[.80, .402], [-.92, .430], [-.92, .440], [.80, .412]], .001, .008, pah=.002)
    ec3ic.ekler(a)
    ucgen(a)


from .ec3 import BOYA as _B  # noqa: E402
from .ec3 import CAM as _C  # noqa: E402

BOYA = {
    **_B, "boya": ("#7d0712", dict(metal=.35, puruz=.38, parlak=.2, kaplama=1, kpuruz=.02)), "kolboya": ("#7d0712", dict(metal=.35, puruz=.38, parlak=.2, kaplama=1, kpuruz=.02, isik=.0001, irenk="#ff2a10")), "govdeic": ("#650611", dict(puruz=.38, parlak=.3)),
    "modul": ("#2a3038", dict(puruz=.35, metal=.4)), "uiuyari": ("#ff8a00", dict(isik=3.0, irenk="#ff7a00")), "uiuyarizemin": ("#1a0f06", dict(isik=.5, irenk="#1a0f06")), "uisiyah": ("#0b0c0e", dict(puruz=.5)),
    "sinyal": ("#6b2c0a", dict(puruz=.2, kaplama=1, isik=.0001, irenk="#ff7a00")), "obc": ("#a9adb2", dict(metal=.92, puruz=.42, doku=(420, .22), isik=.0001, irenk="#ff6a10")), "turuncuyay": ("#1c5cf5", dict(puruz=.35, kaplama=.5)),
    **{f"dolu{i}": ("#0f1a14", dict(puruz=.3, isik=3.0, irenk="#25ff6a")) for i in range(5)}, **{f"{k}isik": ("#1b1d20", dict(puruz=.4, isik=.0001, irenk="#ffffff")) for k in ("ac", "dc")},
    "reflektor": ("#e0101a", dict(puruz=.25, kaplama=1, isik=.55, irenk="#ff1018")), "reflektorturuncu": ("#ff6a1a", dict(puruz=.3, isik=.5, irenk="#ff5a10")),
}
CAM = {**_C, "tavancam": ("#8d9499", .42)}


def kur():
    import sys
    return o.kur(sys.modules[__name__])
