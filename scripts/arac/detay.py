"""Küçük parçalar: yüzeye sarılan levha ve çubuklar, döner gövdeler, süpürme, teker, koltuk, direksiyon. Hepsi (x, y, z) araç ekseninde Ag döndürür."""
import numpy as np
from mathutils.geometry import tessellate_polygon

from .kur import Ag, birlestir
from .yuzey import egri, pchip


def normal(P, T, kose=None):
    """Düz noktalara yumuşak normal; kose (derece) verilirse sert kenarlar bölünür"""
    P, T = np.asarray(P, float), np.asarray(T, int)
    n = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]])
    if kose is None:
        N = np.zeros_like(P)
        for k in range(3):
            np.add.at(N, T[:, k], n)
        return Ag(P, N / (np.linalg.norm(N, axis=1, keepdims=True) + 1e-15), T)
    # her üçgen köşesi, aynı noktadaki komşu üçgenlerden yalnız açısı kose'den küçük olanların ortalamasını alır
    b = n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-15)
    kv, kt = T.ravel(), np.repeat(np.arange(len(T)), 3)
    s = np.argsort(kv, kind="stable")
    kv, kt = kv[s], kt[s]
    bas = np.searchsorted(kv, kv, "left")
    ad = np.searchsorted(kv, kv, "right") - bas
    i = np.repeat(np.arange(len(kv)), ad)
    j = np.repeat(bas, ad) + np.arange(len(i)) - np.repeat(np.cumsum(ad) - ad, ad)
    m = (b[kt[i]] * b[kt[j]]).sum(1) > np.cos(np.radians(kose))
    N = np.stack([np.bincount(i[m], n[kt[j[m]], k], len(kv)) for k in range(3)], 1)
    R = np.empty_like(N)
    R[s] = N / (np.linalg.norm(N, axis=1, keepdims=True) + 1e-15)
    return Ag(P[T.ravel()], R, np.arange(T.size).reshape(-1, 3))


def sik(p, d):
    """Çokgenin kenarlarını en çok d uzunlukta böler"""
    r = []
    for a, b in zip(p, np.roll(p, -1, 0)):
        n = max(1, int(np.ceil(np.linalg.norm(b - a) / d)))
        r += [a + (b - a) * i / n for i in range(n)]
    return np.array(r)


def otele(p, d):
    """Çokgeni içe (d > 0) kaydırır; p saat yönünün tersine olmalı"""
    a, b = np.roll(p, 1, 0), np.roll(p, -1, 0)
    e, f = p - a, b - p
    e, f = e / (np.linalg.norm(e, axis=1, keepdims=True) + 1e-12), f / (np.linalg.norm(f, axis=1, keepdims=True) + 1e-12)
    n, m = np.stack([-e[:, 1], e[:, 0]], 1), np.stack([-f[:, 1], f[:, 0]], 1)
    k = n + m
    k /= np.maximum((k * n).sum(1, keepdims=True), .35)
    return p + k * d


def yonlu(p):
    p = np.asarray(p, float)
    return p if np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]) > 0 else p[::-1]


def levha(p, h0, h1, pah=.002, yumusak=0, d=.02, delik=None, adim=3):
    """2B çokgenden kenarı yuvarlatılmış levha: (a, b, h) noktaları. delik: içi boş çerçeve için iç çokgenler"""
    def halka(q, ic):
        q = yonlu(egri(q) if yumusak else np.asarray([k[:2] for k in q], float))
        q = sik(q, d)
        L = [np.c_[q, np.full(len(q), h0)]]
        for j in range(adim + 1):
            a = np.pi / 2 * j / adim
            L.append(np.c_[otele(q, (-1 if ic else 1) * pah * (1 - np.cos(a))), np.full(len(q), h1 - pah + pah * np.sin(a))])
        return L
    dis, ics = halka(p, 0), [halka(q, 1) for q in delik or []]
    P, T, o = [], [], 0
    for L, ters in [(dis, 0)] + [(q, 1) for q in ics]:
        n = len(L[0])
        i = np.arange(n)
        j = (i + 1) % n
        for k in range(len(L) - 1):
            a, b, c, e = o + k * n + i, o + k * n + j, o + (k + 1) * n + i, o + (k + 1) * n + j
            t = np.concatenate([np.stack([a, b, e], 1), np.stack([a, e, c], 1)])
            T.append(t[:, ::-1] if ters else t)
        P += L
        o += n * len(L)
    ust = [dis[-1]] + [q[-1][::-1] for q in ics]
    no, s = [], 0
    for L, ters in [(dis, 0)] + [(q, 1) for q in ics]:
        n = len(L[0])
        x = s + n * (len(L) - 1) + np.arange(n)
        no.append(x[::-1] if ters else x)
        s += n * len(L)
    no = np.concatenate(no)
    T.append(no[np.array(tessellate_polygon([[tuple(v) for v in u] for u in ust]))])
    P, T = np.concatenate(P), np.concatenate(T)
    n = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]])
    tepe = np.abs(P[T][:, :, 2] - h1).max(1) < 1e-9
    T[tepe & (n[:, 2] < 0)] = T[tepe & (n[:, 2] < 0)][:, ::-1]
    return P, T


def sar(arac, gor, PT, kose=50):
    """(a, b, h) ağını gövde yüzeyine giydirir"""
    P, T = PT
    Q, N = arac.yer(gor, P[:, :2])
    Q = Q + N * P[:, 2:3]
    # görünüş düzleminin yönü: Y ve A görünüşleri aynalıdır
    if gor in "YA":
        T = T[:, ::-1]
    return normal(Q, T, kose)


def cubuklar(arac, gor, seg, en, alt, ust, d=.014, pah=.3):
    """Izgara çubukları: her seg ((a0,b0),(a1,b1)) yüzeye sarılı yamuk kesitli çubuk olur"""
    L = []
    for p, q in seg:
        p, q = np.array(p, float), np.array(q, float)
        n = max(2, int(np.linalg.norm(q - p) / d) + 1)
        c = p + (q - p) * np.linspace(0, 1, n)[:, None]
        t = (q - p) / np.linalg.norm(q - p)
        s = np.array([-t[1], t[0]])
        K = [(-.5, alt), (-.5, ust - en * pah * .5), (-.5 + pah, ust), (.5 - pah, ust), (.5, ust - en * pah * .5), (.5, alt)]
        P = np.concatenate([np.c_[c + s * k * en, np.full(n, h)] for k, h in K])
        i = np.arange(n - 1)
        T = []
        for k in range(len(K) - 1):
            a, b, u, v = k * n + i, k * n + i + 1, (k + 1) * n + i, (k + 1) * n + i + 1
            T += [np.stack([a, u, b], 1), np.stack([b, u, v], 1)]
        for uc, yon in ((0, 1), (n - 1, 0)):
            h = np.array([k * n + uc for k in range(len(K))])
            f = np.stack([np.full(len(K) - 2, h[0]), h[1:-1], h[2:]], 1)
            T.append(f if yon else f[:, ::-1])
        T = np.concatenate(T)
        L.append((P, T))
    o = np.cumsum([0] + [len(p) for p, _ in L])
    P, T = np.concatenate([p for p, _ in L]), np.concatenate([t + i for (_, t), i in zip(L, o)])
    T = T[:, ::-1]
    return sar(arac, gor, (P, T), 35)


def petek(x0, x1, y0, y1, r, bas=1.0):
    """Altıgen ağın kenarları; bas > 1 enine uzatır"""
    s, W, H = set(), r * 3 ** .5 * bas, r * 1.5
    for j in range(int((y1 - y0) / H) + 3):
        for i in range(int((x1 - x0) / W) + 3):
            cx, cy = x0 + (i + .5 * (j % 2)) * W, y0 + j * H
            k = [(round(cx + W / 2 * a, 5), round(cy + r * b, 5)) for a, b in ((0, 1), (1, .5), (1, -.5), (0, -1), (-1, -.5), (-1, .5))]
            for a, b in zip(k, k[1:] + k[:1]):
                s.add(tuple(sorted((a, b))))
    return sorted(s)


def dondur(p, n=96, kose=35, eksen=0):
    """Profil [(yarıçap, eksendeki yer)] eksen (0: x) çevresinde döner"""
    p = np.array(p, float)
    a = np.arange(n) * 2 * np.pi / n
    P = np.stack([np.repeat(p[:, 1], n), np.outer(p[:, 0], np.cos(a)).ravel(), np.outer(p[:, 0], np.sin(a)).ravel()], 1)
    i, j = np.meshgrid(np.arange(len(p) - 1), np.arange(n), indexing="ij")
    a0, b0 = (i * n + j).ravel(), (i * n + (j + 1) % n).ravel()
    T = np.concatenate([np.stack([a0, b0, b0 + n], 1), np.stack([a0, b0 + n, a0 + n], 1)])
    P = np.roll(P, eksen, 1)
    q = P[T]
    T = T[np.linalg.norm(np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]), axis=1) > 1e-12]
    # profil kırıklarına göre normal
    e = np.diff(p, axis=0)
    e /= np.linalg.norm(e, axis=1, keepdims=True) + 1e-12
    L = []
    for k in range(len(p) - 1):
        t = T[(T.min(1) >= k * n) & (T.max(1) < (k + 2) * n) & ~((T.min(1) >= (k + 1) * n))]
        if not len(t):
            continue
        def ort(m, kk):
            if 0 <= kk < len(e) and e[kk] @ e[m] > np.cos(np.radians(kose)):
                v = e[kk] + e[m]
                return v / np.linalg.norm(v)
            return e[m]
        u, v = ort(k, k - 1), ort(k, k + 1)
        N = np.concatenate([np.stack([np.full(n, -w[0]), w[1] * np.cos(a), w[1] * np.sin(a)], 1) for w in (u, v)])
        L.append(Ag(P[k * n:(k + 2) * n], np.roll(N, eksen, 1), t - k * n))
    r = birlestir(L)
    g = r.P[r.T]
    c = np.cross(g[:, 1] - g[:, 0], g[:, 2] - g[:, 0])
    ters = (c * r.N[r.T[:, 0]]).sum(1) < 0
    r.T[ters] = r.T[ters][:, ::-1]
    return r


def kutu(m, b, us=4, n=24, egim=0, donus=None):
    """Yumuşak kenarlı kutu (üstel elipsoit): m merkez, b yarı boylar, us büyüdükçe köşelenir"""
    u, v = np.linspace(-np.pi / 2, np.pi / 2, n + 1), np.linspace(-np.pi, np.pi, 2 * n + 1)[:-1]
    s = lambda x: np.sign(np.sin(x)) * np.abs(np.sin(x)) ** (2 / us)  # noqa: E731
    c = lambda x: np.sign(np.cos(x)) * np.abs(np.cos(x)) ** (2 / us)  # noqa: E731
    U, V = np.meshgrid(u, v, indexing="ij")
    P = np.stack([c(U) * c(V) * b[0], s(U) * b[1], c(U) * s(V) * b[2]], -1).reshape(-1, 3)
    if egim:
        P[:, 2] += P[:, 1] * egim
    if donus is not None:
        P = P @ np.asarray(donus).T
    i, j = np.meshgrid(np.arange(n), np.arange(2 * n), indexing="ij")
    a, b2 = (i * 2 * n + j).ravel(), (i * 2 * n + (j + 1) % (2 * n)).ravel()
    T = np.concatenate([np.stack([a, a + 2 * n, b2 + 2 * n], 1), np.stack([a, b2 + 2 * n, b2], 1)])
    P = P + np.array(m)
    q = P[T]
    c1 = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0])
    T = T[np.linalg.norm(c1, axis=1) > 1e-13]
    q = P[T]
    if ((np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]) * (q.mean(1) - np.array(m))).sum() < 0):
        T = T[:, ::-1]
    r = normal(P, T)
    # kutuplarda üst üste noktalar aynı normali almalı
    for k in (slice(0, 2 * n), slice(-2 * n, None)):
        v = r.N[k].sum(0)
        r.N[k] = v / (np.linalg.norm(v) + 1e-12)
    return r


def supur(yol, kesit, yukari=(0, 1, 0), kapak=1, kose=40):
    """Kapalı kesiti (yan, yukarı) yol boyunca süpürür; kesit işlev ise i/n konumuna göre değişir"""
    yol, up = np.array(yol, float), np.array(yukari, float)
    n = len(yol)
    t = np.gradient(yol, axis=0)
    t /= np.linalg.norm(t, axis=1, keepdims=True)
    y = np.cross(t, up)
    y /= np.linalg.norm(y, axis=1, keepdims=True)
    z = np.cross(y, t)
    K = [np.array(kesit(i / (n - 1)) if callable(kesit) else kesit, float) for i in range(n)]
    m = len(K[0])
    P = np.concatenate([yol[i] + y[i] * K[i][:, :1] + z[i] * K[i][:, 1:2] for i in range(n)])
    i, j = np.meshgrid(np.arange(n - 1), np.arange(m), indexing="ij")
    a, b = (i * m + j).ravel(), (i * m + (j + 1) % m).ravel()
    T = [np.stack([a, b, b + m], 1), np.stack([a, b + m, a + m], 1)]
    if kapak:
        f = np.stack([np.zeros(m - 2, int), np.arange(1, m - 1), np.arange(2, m)], 1)
        T += [f[:, ::-1], f + (n - 1) * m]
    T = np.concatenate(T)
    q = P[T]
    hac = (np.cross(q[:, 0], q[:, 1]) * q[:, 2]).sum()
    return normal(P, T if hac > 0 else T[:, ::-1], kose)


def tasi(a, d=(0, 0, 0), R=None):
    P, N = (a.P, a.N) if R is None else (a.P @ np.asarray(R).T, a.N @ np.asarray(R).T)
    return Ag(P + np.array(d, float), N, a.T)


def donme(eksen, der):
    c, s = np.cos(np.radians(der)), np.sin(np.radians(der))
    return np.array({0: [[1, 0, 0], [0, c, -s], [0, s, c]], 1: [[c, 0, s], [0, 1, 0], [-s, 0, c]], 2: [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[eksen])


def duz(PT, x=0, kose=40):
    """(a, b, h) ağını jant düzlemine koyar: a = z, b = y, h = dışa (x)"""
    P, T = PT
    return normal(np.stack([P[:, 2] + x, P[:, 1], P[:, 0]], 1), T[:, ::-1], kose)


def lastik(r, j, en):
    """Dış yüzü x = en/2'de; sırtı oluklu, yanağı bombeli"""
    e = en / 2
    y = pchip([0, .15, .45, .75, .92, 1], [e * .80, e * .97, e * 1.04, e * .985, e * .87, e * .70], np.linspace(0, 1, 22))
    q = np.stack([np.linspace(j + .003, r, 22), y], 1)
    s = []
    for x in (.42, .14, -.14, -.42):
        s += [(r, e * (x + .045)), (r - .0075, e * (x + .032)), (r - .0075, e * (x - .032)), (r, e * (x - .045))]
    g = [dondur(np.concatenate([q, s, (q * [1, -1])[::-1]]), 128)]
    # sırt dişleri ve yanak yazısı yerine ince kabartma halkalar
    for u in (.30, .66):
        rr = j + (r - j) * u
        x = float(np.interp(rr, q[:, 0], q[:, 1]))
        g.append(dondur([(rr - .004, x - .001), (rr - .0025, x + .0012), (rr + .0025, x + .0012), (rr + .004, x - .001)], 128))
    for i in range(72):
        for x0, x1 in ((.50, .72), (-.72, -.50)):
            a = kutu((0, 0, 0), (abs(x1 - x0) * e / 2, .0022, .0058), 8, 3)
            g.append(tasi(tasi(a, (e * (x0 + x1) / 2, r - .0012, 0)), R=donme(0, i * 5)))
    return birlestir(g)


def koltuk(x, z, y=.36, bej="kumas", yatik=18):
    """Ön koltuk: minder, yan destekler, sırt, başlık. [(malzeme, ağ)]"""
    R = donme(0, -yatik)
    s = lambda m, b, us=4: tasi(kutu(m, b, us), (x, y + .10, z - .22), R)  # noqa: E731
    return [(bej, birlestir([kutu((x, y, z), (.235, .085, .25), 4), *[kutu((x + k * .215, y + .03, z + .01), (.05, .09, .24), 3.2) for k in (-1, 1)]])),
            (bej, birlestir([s((0, .27, 0), (.215, .31, .065)), *[s((k * .2, .24, .03), (.055, .24, .07), 3) for k in (-1, 1)]])),
            (bej, s((0, .685, .015), (.135, .092, .05), 3.2)), ("krom", birlestir([tasi(tasi(dondur([(.006, 0), (.006, .1)], 12, eksen=1), (k * .06, .54, .01)), (x, y + .10, z - .22), R) for k in (-1, 1)]))]


def direksiyon(x, y, z, r=.18, egim=24):
    R, T = donme(0, -egim), []
    a, b = np.linspace(0, 2 * np.pi, 65)[:-1], np.linspace(0, 2 * np.pi, 13)[:-1]
    A, B = np.meshgrid(a, b, indexing="ij")
    P = np.stack([(r + .0165 * np.cos(B)) * np.cos(A), (r * .93 + .0165 * np.cos(B)) * np.sin(A), .0165 * np.sin(B)], -1).reshape(-1, 3)
    i, j = np.meshgrid(np.arange(64), np.arange(12), indexing="ij")
    k = lambda u, v: (u % 64 * 12 + v % 12).ravel()  # noqa: E731
    T = np.concatenate([np.stack([k(i, j), k(i + 1, j), k(i + 1, j + 1)], 1), np.stack([k(i, j), k(i + 1, j + 1), k(i, j + 1)], 1)])
    g = [normal(P, T), kutu((0, -.005, .012), (.085, .062, .03), 4), *[kutu((q * .115, -.012, .008), (.06, .018, .010), 4) for q in (-1, 1)], *[kutu((q * .03, -.115, .008), (.013, .06, .009), 4) for q in (-1, 1)]]
    return [("ictrim", tasi(birlestir(g), (x, y, z), R)), ("ictrim", tasi(kutu((0, 0, .11), (.03, .03, .1), 3), (x, y, z), R))]
