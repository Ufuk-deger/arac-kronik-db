"""Mekanik parçalar: pahlı blok, boru, cıvata, dilimlenmiş döner gövde, dişli, hairpin sargı, körük, kanat. Hepsi (x, y, z) araç ekseninde Ag döndürür."""
import numpy as np
from mathutils.geometry import tessellate_polygon
from scipy.interpolate import CubicSpline

from .detay import donme, levha, normal, tasi
from .kur import Ag, birlestir

PI = np.pi


def cevir(x=0, y=0, z=0):
    """Sırayla x, y, z eksenlerinde dönme (derece)"""
    return donme(2, z) @ donme(1, y) @ donme(0, x)


# yerel (a, b, h) düzlemini araç eksenine koyan dönmeler: h'nin baktığı yön
YON = {"+z": np.eye(3), "-z": donme(1, 180), "+x": np.array([[0, 0, 1], [0, 1, 0], [-1, 0, 0.]]), "-x": np.array([[0, 0, -1], [0, 1, 0], [1, 0, 0.]]), "+y": np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0.]]), "-y": np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0.]])}


def blok(m, b, r=.003, adim=3, R=None):
    """Kenarları r yarıçaplı düz yüzlü kutu: m merkez, b yarı boylar"""
    b = np.asarray(b, float)
    r = min(r, b.min() * .999)
    a = np.sin(np.linspace(-PI / 2, 0, adim + 1))
    ks = [np.concatenate([-(q - r) + r * a, (q - r) - r * a[::-1]]) for q in b]
    L = []
    for e in range(3):
        i, j = (e + 1) % 3, (e + 2) % 3
        for y in (-1, 1):
            U, V = np.meshgrid(ks[i], ks[j], indexing="ij")
            p = np.zeros((U.size, 3))
            p[:, i], p[:, j], p[:, e] = U.ravel(), V.ravel(), y * b[e]
            ic = np.clip(p, -(b - r), b - r)
            n = p - ic
            n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-15
            nu, nv = U.shape
            u, v = np.meshgrid(np.arange(nu - 1), np.arange(nv - 1), indexing="ij")
            k = (u * nv + v).ravel()
            T = np.concatenate([np.stack([k, k + nv, k + nv + 1], 1), np.stack([k, k + nv + 1, k + 1], 1)])
            L.append(Ag(ic + n * r, n, T if y > 0 else T[:, ::-1]))
    return tasi(birlestir(L), m, R)


def koy(PT, yer=(0, 0, 0), yon="+z", kose=35):
    """(a, b, h) ağını yon yönüne bakacak biçimde yerleştirir"""
    R = YON[yon] if isinstance(yon, str) else yon
    return tasi(normal(*PT, kose), yer, R)


def cember(r, n=40, m=(0, 0), a0=0, a1=360):
    t = np.radians(np.linspace(a0, a1, n + 1)[:n if a1 - a0 == 360 else n + 1])
    return np.stack([m[0] + r * np.cos(t), m[1] + r * np.sin(t)], 1)


def yuvarlak(w, h, r, n=6, m=(0, 0)):
    """Köşeleri yuvarlak dikdörtgen (yarı boylar)"""
    L = []
    for i, (x, y) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        L.append(cember(r, n, (m[0] + x * (w - r), m[1] + y * (h - r)), 90 * i, 90 * i + 90))
    return np.concatenate(L)


def zarf(daireler, n=40):
    """Dairelerin dışbükey zarfı: [(x, y, r)]"""
    P = np.concatenate([cember(r, n, (x, y)) for x, y, r in daireler])
    P = P[np.lexsort((P[:, 1], P[:, 0]))]
    hac = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])  # noqa: E731
    H = []
    for s in (P, P[::-1]):
        q = []
        for p in s:
            while len(q) > 1 and hac(q[-2], q[-1], p) <= 1e-12:
                q.pop()
            q.append(p)
        H += q[:-1]
    return np.array(H)


def govde(p, x0, x1, R=None, yer=(0, 0, 0), pah=0.0, d=.02, delik=None, yon="+x", kose=35):
    """Çokgeni (a, b) h ekseninde x0..x1 arası iki yüzü kapalı kalıp yapar"""
    P, T = levha(p, (x0 + x1) / 2, x1, max(pah, 1e-5), 0, d, delik, 3 if pah else 1)
    Q, S = P * [1, 1, -1] + [0, 0, x0 + x1], T[:, ::-1]
    return koy((np.concatenate([P, Q]), np.concatenate([T, S + len(P)])), yer, yon if R is None else R, kose)


def yumusat(p, n=12):
    """Noktalardan geçen kübik eğri; her aralık n parça"""
    p = np.asarray(p, float)
    if len(p) == 2:
        return p[0] + (p[1] - p[0]) * np.linspace(0, 1, n + 1)[:, None]
    s = np.concatenate([[0], np.cumsum(np.sqrt(np.linalg.norm(np.diff(p, axis=0), axis=1)))])
    return CubicSpline(s, p)(np.interp(np.arange((len(p) - 1) * n + 1) / n, np.arange(len(p)), s))


def cerceve(y):
    """Yol boyunca burulmayan iki dik yön"""
    t = np.gradient(y, axis=0)
    t /= np.linalg.norm(t, axis=1, keepdims=True)
    u = np.cross(t[0], [0, 1, 0] if abs(t[0][1]) < .9 else [1, 0, 0])
    u /= np.linalg.norm(u)
    U = [u]
    for i in range(1, len(y)):
        u = U[-1] - t[i] * (U[-1] @ t[i])
        U.append(u / np.linalg.norm(u))
    U = np.array(U)
    return t, U, np.cross(t, U)


def boru(p, r, n=18, ara=12, duz=0, kapak=1):
    """Yuvarlak kesitli boru ya da kablo; r sayı ya da u'ya (0-1) bağlı işlev. Ag.u: uzunluk boyunca metre."""
    y = np.asarray(p, float) if duz else yumusat(p, ara)
    t, U, V = cerceve(y)
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(y, axis=0), axis=1))])
    if callable(r) and np.ndim(r(0.)) == 1:   # oval kesit: (yan, dik, köşelilik)
        return _oval(y, U, V, np.array([r(k) for k in s / s[-1]]), n * 2)
    q = np.array([r(k) for k in s / s[-1]]) if callable(r) else np.full(len(y), r)
    a = np.arange(n) * 2 * PI / n
    D = U[:, None] * np.cos(a)[None, :, None] + V[:, None] * np.sin(a)[None, :, None]
    P = (y[:, None] + D * q[:, None, None]).reshape(-1, 3)
    e = np.gradient(q, s)[:, None, None]
    N = D - t[:, None] * e
    N = (N / np.linalg.norm(N, axis=2, keepdims=True)).reshape(-1, 3)
    i, j = np.meshgrid(np.arange(len(y) - 1), np.arange(n), indexing="ij")
    k, l = (i * n + j).ravel(), (i * n + (j + 1) % n).ravel()
    T = [np.stack([k, l, l + n], 1), np.stack([k, l + n, k + n], 1)]
    g = Ag(P, N, np.concatenate(T))
    g.u = np.repeat(s, n)
    if kapak:
        f = np.stack([np.zeros(n - 2, int), np.arange(1, n - 1), np.arange(2, n)], 1)
        L = [g, Ag(P[:n], np.repeat(-t[:1], n, 0), f[:, ::-1]), Ag(P[-n:], np.repeat(t[-1:], n, 0), f)]
        u = np.concatenate([g.u, np.zeros(n), np.full(n, s[-1])])
        g = birlestir(L)
        g.u = u
    return g


def _oval(y, U, V, K, n):
    a = np.arange(n) * 2 * PI / n
    c, w = np.cos(a), np.sin(a)
    us = 2 / K[:, 2:3]
    P = y[:, None] + U[:, None] * (np.sign(c) * np.abs(c) ** us * K[:, :1])[..., None] + V[:, None] * (np.sign(w) * np.abs(w) ** us * K[:, 1:2])[..., None]
    P = P.reshape(-1, 3)
    i, j = np.meshgrid(np.arange(len(y) - 1), np.arange(n), indexing="ij")
    k, l = (i * n + j).ravel(), (i * n + (j + 1) % n).ravel()
    f = np.stack([np.zeros(n - 2, int), np.arange(1, n - 1), np.arange(2, n)], 1)
    T = np.concatenate([np.stack([k, l, l + n], 1), np.stack([k, l + n, k + n], 1), f[:, ::-1], f + (len(y) - 1) * n])
    return normal(P, T, 50)


def koruk(a, b, r0, r1, bogum=7):
    """İki nokta arasında lastik körük: boğumlu koni"""
    y = np.asarray(a, float) + (np.asarray(b, float) - a) * np.linspace(0, 1, bogum * 12 + 1)[:, None]
    return boru(y, lambda u: (r0 + (r1 - r0) * u) * (1 + .13 * abs(np.sin(u * PI * bogum)) ** .8), 40, duz=1)


def cevirme(p, a0=0, a1=360, n=96, eksen="x", yer=(0, 0, 0), kose=30):
    """Kapalı profili [(r, h)] a0..a1 derece arasında döndürür; tam tur değilse iki kesik yüzü de kapatır. Açı 0: +y, 90: +z. Dönen: (gövde, kesik yüzler)"""
    p = np.asarray(p, float)
    if np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]) < 0:
        p = p[::-1]
    tam = a1 - a0 >= 360
    m = n if tam else max(2, int(np.ceil(n * (a1 - a0) / 360))) + 1
    a = np.radians(np.linspace(a0, a1, m, endpoint=not tam))
    k = len(p)
    P = np.stack([np.tile(p[:, 1], m), np.outer(np.cos(a), p[:, 0]).ravel(), np.outer(np.sin(a), p[:, 0]).ravel()], 1)
    i, j = np.meshgrid(np.arange(m if tam else m - 1), np.arange(k), indexing="ij")
    q = lambda u, v: (u % m * k + v % k).ravel()  # noqa: E731
    T = np.concatenate([np.stack([q(i, j), q(i + 1, j), q(i + 1, j + 1)], 1), np.stack([q(i, j), q(i + 1, j + 1), q(i, j + 1)], 1)])
    c = P[T]
    T = T[np.linalg.norm(np.cross(c[:, 1] - c[:, 0], c[:, 2] - c[:, 0]), axis=1) > 1e-13]
    c = P[T]
    if (np.cross(c[:, 0], c[:, 1]) * c[:, 2]).sum() < 0 and tam:
        T = T[:, ::-1]
    R = {"x": np.eye(3), "y": np.array([[0, 1, 0], [1, 0, 0], [0, 0, -1.]]), "z": np.array([[0, 0, -1], [0, 1, 0], [1, 0, 0.]])}[eksen]
    if tam:
        return tasi(normal(P, T, kose), yer, R), None
    # yön: dış yüzeyin normali eksenden uzağa bakmalı
    dis = np.argmax(np.minimum(p[:, 0], np.roll(p[:, 0], -1)) + 1e-6 * np.abs(p[:, 1] - np.roll(p[:, 1], -1)))
    t = np.array([dis, k + dis, k + (dis + 1) % k])
    nn = np.cross(P[t[1]] - P[t[0]], P[t[2]] - P[t[0]])
    if nn @ (P[t[0]] * [0, 1, 1]) < 0:
        T = T[:, ::-1]
    f = np.array(tessellate_polygon([[(*v, 0) for v in p]]))
    L = []
    for s, y in ((0, -1), (m - 1, 1)):
        Q = P[s * k:s * k + k]
        yn = np.array([0, -np.sin(a[s]), np.cos(a[s])]) * y
        c = np.cross(Q[f[:, 1]] - Q[f[:, 0]], Q[f[:, 2]] - Q[f[:, 0]]) @ yn
        F = f.copy()
        F[c < 0] = F[c < 0][:, ::-1]
        L.append(Ag(Q, np.repeat(yn[None], k, 0), F))
    return tasi(normal(P, T, kose), yer, R), tasi(birlestir(L), yer, R)


def kutup(yer, r, a):
    """Eksen x: (y, z) düzleminde açı a (0: +y, 90: +z)"""
    return np.array([yer[0], yer[1] + r * np.cos(np.radians(a)), yer[2] + r * np.sin(np.radians(a))])


def civata(yer, yon="+y", r=.005, boy=.005):
    """Flanşlı altıgen başlı cıvata"""
    f = koy(levha(cember(r * 1.55, 24), -.002, r * .32, r * .12, d=.01), (0, 0, 0))
    b = koy(levha(cember(r * 1.12, 6), 0, boy, r * .18, d=.05), (0, 0, 0), kose=20)
    return tasi(birlestir([f, b]), yer, YON[yon] if isinstance(yon, str) else yon)


def civatalar(noktalar, yon, r=.005, boy=.005):
    return birlestir([civata(q, yon, r, boy) for q in noktalar])


def disli(yer, r, n, en, helis=12, delik=0, mod=None):
    """Helis dişli, ekseni x. r: dış yarıçap, n: diş sayısı"""
    h = mod or 2.25 * r / (n / 2 + 1)
    a = []
    for i in range(n):
        for k, q in ((-.27, r - h), (-.20, r - h), (-.11, r - h * .22), (-.075, r), (.075, r), (.11, r - h * .22), (.20, r - h), (.27, r - h)):
            a.append((q, (i + k) * 2 * PI / n))
    a = np.array(a)
    kat, m = 7, len(a)
    P = []
    for s in np.linspace(-.5, .5, kat):
        t = a[:, 1] + s * en * np.tan(np.radians(helis)) / r
        P.append(np.stack([np.full(m, s * en), a[:, 0] * np.cos(t), a[:, 0] * np.sin(t)], 1))
    P = np.concatenate(P)
    i, j = np.meshgrid(np.arange(kat - 1), np.arange(m), indexing="ij")
    k, l = (i * m + j).ravel(), (i * m + (j + 1) % m).ravel()
    T = [np.stack([k, l, l + m], 1), np.stack([k, l + m, k + m], 1)]
    for s, y in ((0, 1), (kat - 1, 0)):
        Q = P[s * m:s * m + m]
        f = np.array(tessellate_polygon([[(v[1], v[2], 0) for v in Q]])) + s * m
        c = np.cross(P[f[:, 1]] - P[f[:, 0]], P[f[:, 2]] - P[f[:, 0]])[:, 0]
        ters = (c > 0) if y else (c < 0)
        f[ters] = f[ters][:, ::-1]
        T.append(f)
    T = np.concatenate(T)
    c = P[T]
    if (np.cross(c[:, 0], c[:, 1]) * c[:, 2]).sum() < 0:
        T = T[:, ::-1]
    g = [normal(P, T, 25)]
    for y in (-1, 1):   # göbek ve hafifletme halkası
        g.append(tasi(cevirme([(delik or .2 * r, 0), (.42 * r, 0), (.42 * r, .004), (.38 * r, .006), (delik or .2 * r, .006)])[0], (0, 0, 0)) if y > 0 else tasi(cevirme([(delik or .2 * r, -.006), (.38 * r, -.006), (.42 * r, -.004), (.42 * r, 0), (delik or .2 * r, 0)])[0]))
        g[-1] = tasi(g[-1], (y * en / 2, 0, 0))
        g.append(tasi(cevirme([(.78 * r, 0), (.86 * r, 0), (.86 * r, y * .003), (.78 * r, y * .003)])[0], (y * en / 2, 0, 0)))
    return tasi(birlestir(g), yer)


def ayak(yer, x0, x1, R0, a, w=.02, h=.03, r=.004):
    """Silindirik gövdeden dışa çıkan bağlantı kulağı (eksen x)"""
    p = kutup(yer, R0 + h / 2 - .006, a)
    return blok([(x0 + x1) / 2, p[1], p[2]], [(x1 - x0) / 2, h / 2, w / 2], r, R=donme(0, a))


def hairpin(yer, x0, yon, r, aci0, aci1, adim=48, atla=5, en=.0042, kal=.0028, boy=.034, kat=2):
    """Yassı bakır sargının baş tarafı: her çubuk oluktan çıkar, yana yatar, tepede döner ve atla oluk ötedekine iner. r: [iç, dış] katman yarıçapları"""
    L = []
    da = 360 / adim
    for i in range(adim):
        for c in range(kat):
            a0 = i * da
            a1 = a0 + atla * da
            if a0 < aci0 - 1e-6 or a1 > aci1 + 1e-6:
                continue
            r0, r1 = r[0] + c * (r[1] - r[0]) / max(kat, 1), r[0] + (c + .5) * (r[1] - r[0]) / max(kat, 1)
            u = np.array([0, .10, .18, .30, .42, .5, .58, .70, .82, .90, 1])
            hx = np.array([0, .16, .27, .55, .86, 1.0, .86, .55, .27, .16, 0]) * boy * (1 + .10 * c)
            ra = r0 + (r1 - r0) * np.clip((u - .42) / .16, 0, 1)
            aa = a0 + (a1 - a0) * np.clip((u - .12) / .76, 0, 1)
            q = np.array([kutup((x0 + yon * h, yer[1], yer[2]), k, b) for h, k, b in zip(hx, ra, aa)])
            q = yumusat(q, 3)
            t = np.gradient(q, axis=0)
            t /= np.linalg.norm(t, axis=1, keepdims=True)
            d = q - np.array([0, yer[1], yer[2]])
            d[:, 0] = 0
            d /= np.linalg.norm(d, axis=1, keepdims=True)
            d -= t * (d * t).sum(1, keepdims=True)
            d /= np.linalg.norm(d, axis=1, keepdims=True)
            s = np.cross(t, d)
            K = np.array([(-1, -.6), (-.7, -1), (.7, -1), (1, -.6), (1, .6), (.7, 1), (-.7, 1), (-1, .6)]) * [en / 2, kal / 2]
            m = len(K)
            P = (q[:, None] + s[:, None] * K[None, :, :1] + d[:, None] * K[None, :, 1:]).reshape(-1, 3)
            I, J = np.meshgrid(np.arange(len(q) - 1), np.arange(m), indexing="ij")
            k, l = (I * m + J).ravel(), (I * m + (J + 1) % m).ravel()
            T = np.concatenate([np.stack([k, l, l + m], 1), np.stack([k, l + m, k + m], 1)])
            n = np.cross(P[T[0, 1]] - P[T[0, 0]], P[T[0, 2]] - P[T[0, 0]])
            if n @ (P[T[0]].mean(0) - q[0]) < 0:
                T = T[:, ::-1]
            L.append(normal(P, T, 40))
    return birlestir(L)


def kanatlar(m, b, n, eksen=0, kalin=.002, r=.0008):
    """b yarı boylu hacme eksen boyunca n ince kanat dizer"""
    L = []
    for v in np.linspace(-1, 1, n):
        q, h = np.array(m, float), np.array(b, float)
        q[eksen] += v * (b[eksen] - kalin / 2)
        h[eksen] = kalin / 2
        L.append(blok(q, h, r, 1))
    return birlestir(L)


def konnektor(yer, yon="+z", en=.026, boy=.014, uz=.028):
    """Kablo ucundaki çok pimli fişin gövdesi: kilit mandalı ve arka kablo halkası"""
    R = YON[yon] if isinstance(yon, str) else yon
    return tasi(birlestir([blok((0, 0, uz / 2), (en, boy, uz / 2), .0025), blok((0, 0, .004), (en + .003, boy + .003, .004), .0015), blok((0, boy + .002, uz * .55), (en * .32, .0025, uz * .32), .001), *[blok((k * en * .8, 0, uz * .55), (.0015, boy + .0015, uz * .35), .0006, 1) for k in (-1, 1)], tasi(cevirme([(0, 0), (min(en, boy) * .95, 0), (min(en, boy) * .85, .012), (0, .012)], eksen="z")[0], (0, 0, uz - .001))]), yer, R)
