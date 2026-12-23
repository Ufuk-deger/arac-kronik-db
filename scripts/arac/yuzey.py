"""Aracın pürüzsüz ana yüzeyi (gerçek ölçü, metre). Paneller bu yüzeyden kesilir (kur.py).

Eksenler: z ileri (0 = iki aksın ortası), y yerden yukarı, x orta çizgiden dışa.
  yan        orta kesitin yan görünüşü, kapalı eğri; üçüncü sayı 1 ise o nokta köşedir
  duzey      aşağıdan yukarı yan yüzey çizgileri; her biri [z, y, x] noktaları (marşpiyel, kapı ortası, omuz, cam altı, cam üstü, tavan kenarı)
  onkavis, camkavis, arkakavis   üstten bakınca burnun, ön camın ve kıçın geriye dönüşü [[x, dz], ...]
  bombe      tavanın ve kaputun kenarlara inişi [[x, dy], ...]
  kirim      yan yüzeydeki keskin hatlar {p: [[z, y], ...], a: yükseklik, b: üstteki en, c: alttaki en}
  kaputhat   kaputun boyuna hatları {p: [[z, x], ...], a, b}
  kabarti    burundaki ve kıçtaki yumuşak kabartma ve çukurlar
  sisme      aks üstündeki çamurluk kabarması [ön, arka]
"""
import numpy as np
from scipy.ndimage import gaussian_filter

ADIM = 0.009


def pchip(x, y, q):
    """Tekdüze kübik ara değer: noktalardan geçer, taşma yapmaz. Uçlarda sabit kalır."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    if len(x) == 1:
        return np.full(np.shape(q), y[0])
    h, d = np.diff(x), np.diff(y) / np.diff(x)
    m = np.zeros(len(x))
    if len(x) > 2:
        a, b = d[:-1], d[1:]
        w1, w2 = 2 * h[1:] + h[:-1], h[1:] + 2 * h[:-1]
        with np.errstate(divide="ignore", invalid="ignore"):
            m[1:-1] = np.where(a * b > 0, (w1 + w2) / (w1 / a + w2 / b), 0)
    m[0], m[-1] = d[0], d[-1]
    q = np.clip(q, x[0], x[-1])
    i = np.clip(np.searchsorted(x, q, side="right") - 1, 0, len(x) - 2)
    t = (q - x[i]) / h[i]
    return (y[i] * (1 + 2 * t) * (1 - t) ** 2 + h[i] * m[i] * t * (1 - t) ** 2 + y[i + 1] * t * t * (3 - 2 * t) + h[i] * m[i + 1] * t * t * (t - 1))


def egri(p, kapali=True, n=10):
    """Noktalardan geçen merkezcil Catmull-Rom eğrisi; üçüncü sayısı 1 olan nokta köşe kalır."""
    k = [len(q) > 2 and q[2] for q in p]
    p = np.array([q[:2] for q in p], float)
    N, c = len(p), []
    for i in range(N if kapali else N - 1):
        b, d = p[i], p[(i + 1) % N]
        a = 2 * b - d if k[i] or (not kapali and i == 0) else p[i - 1]
        e = 2 * d - b if k[(i + 1) % N] or (not kapali and i == N - 2) else p[(i + 2) % N]
        t1, t2, t3 = (max(np.hypot(*(v - u)), 1e-6) ** .5 for u, v in ((a, b), (b, d), (d, e)))
        m1 = (d - b) / t2 - (d - a) / (t1 + t2) + (b - a) / t1
        m2 = (e - d) / t3 - (e - b) / (t2 + t3) + (d - b) / t2
        t = np.arange(n)[:, None] / n
        c.append((2 * t ** 3 - 3 * t ** 2 + 1) * b + (t ** 3 - 2 * t ** 2 + t) * m1 * t2 + (-2 * t ** 3 + 3 * t ** 2) * d + (t ** 3 - t ** 2) * m2 * t2)
    return np.concatenate(c + ([] if kapali else [p[-1:]]))


def cokgen_uzaklik(p, X, Y):
    """İşaretli uzaklık (içeride eksi)."""
    d, ic = np.full(X.shape, 1e9), np.zeros(X.shape, bool)
    for (ax, ay), (bx, by) in zip(p, np.roll(p, -1, 0)):
        ex, ey, wx, wy = bx - ax, by - ay, X - ax, Y - ay
        t = np.clip((wx * ex + wy * ey) / (ex * ex + ey * ey + 1e-12), 0, 1)
        d = np.minimum(d, (wx - ex * t) ** 2 + (wy - ey * t) ** 2)
        k = (ay > Y) != (by > Y)
        with np.errstate(divide="ignore", invalid="ignore"):
            ic ^= k & (X < ex * wy / (by - ay if by != ay else 1e-12) + ax)
    return np.where(ic, -1, 1) * np.sqrt(d)


def cizgi_uzaklik(p, X, Y):
    """Açık çizgiye uzaklık; işaret çizginin üstünde artı. İkinci sonuç: çizgi boyunca 0-1 konum."""
    d, s, u, L = np.full(X.shape, 1e9), np.ones(X.shape), np.zeros(X.shape), np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    for i, ((ax, ay), (bx, by)) in enumerate(zip(p[:-1], p[1:])):
        ex, ey, wx, wy = bx - ax, by - ay, X - ax, Y - ay
        t = np.clip((wx * ex + wy * ey) / (ex * ex + ey * ey + 1e-12), 0, 1)
        q = np.hypot(wx - ex * t, wy - ey * t)
        m = q < d
        d, u = np.where(m, q, d), np.where(m, (L[i] + t * (L[i + 1] - L[i])) / L[-1], u)
        s = np.where(m, np.sign((ex * wy - ey * wx) * (1 if ex > 0 else -1)), s)
    return d * s, u


def ortme(D, z, y, z0, y0):
    """2B alanı (z, y) noktalarında ikili doğrusal okur."""
    a, b = np.clip((z - z0) / ADIM, 0, D.shape[0] - 1.001), np.clip((y - y0) / ADIM, 0, D.shape[1] - 1.001)
    i, j = a.astype(int), b.astype(int)
    u, v = a - i, b - j
    return (D[i, j] * (1 - u) + D[i + 1, j] * u) * (1 - v) + (D[i, j + 1] * (1 - u) + D[i + 1, j + 1] * u) * v


def smax(a, b, k):
    h = np.clip(.5 - .5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h + k * h * (1 - h)


def basamak(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def sirt(s, b, c):
    """Keskin sırtlı, eteği yumuşak hat kesiti: üstte b, altta c metrede söner."""
    t = np.clip(np.sqrt(s * s + 1.2e-5) / np.where(s > 0, b, c), 0, 1)
    return (1 - t) ** 2 * (1 + .6 * t)


def en_alani(g, zs, ys):
    """Yan yüzeyin yarı genişliği w(z, y)."""
    n = len(g["duzey"])
    Yj, Xj = np.empty((n, len(zs))), np.empty((n, len(zs)))
    for j, l in enumerate(g["duzey"]):
        l = np.array(sorted(l))
        Yj[j], Xj[j] = pchip(l[:, 0], l[:, 1], zs), pchip(l[:, 0], l[:, 2], zs)
    Yj = np.maximum.accumulate(Yj + np.arange(n)[:, None] * 1e-4, 0)
    w = np.stack([pchip(Yj[:, i], Xj[:, i], ys) for i in range(len(zs))])
    # en üst çizginin üstünde yüzey içe devam eder
    w -= np.maximum(ys[None, :] - Yj[-1][:, None], 0) * 1.5
    # yansımalar kırılmasın diye eğrilik yumuşatılır; keskin hatlar bundan sonra eklenir
    w = gaussian_filter(w, (g.get("yumusat", .045) / ADIM, .022 / ADIM), mode="nearest")
    Z, Y = np.meshgrid(zs, ys, indexing="ij")
    for k in g.get("kirim", []):
        s, u = cizgi_uzaklik(egri(k["p"], False, 8), Z, Y)
        w += k["a"] * sirt(s, k.get("b", .08), k.get("c", k.get("b", .08))) * basamak(u, 0, k.get("s0", .12)) * basamak(1 - u, 0, k.get("s1", .12))
    ak = g["aks"]
    for z0, a in zip((ak["on"], ak["arka"]), g.get("sisme", [.02, .02])):
        r = np.hypot(Z - z0, Y - ak["y"])
        w += a * np.exp(-((r - ak["yuva"]) / .13) ** 2) * basamak(Y, ak["y"] - .1, ak["y"] + .12) * basamak(-Y, -g["kemer"], -g["kemer"] + .25)
    kp = g.get("kaplama")   # boyasız plastik: marşpiyel ve çamurluk dudağı hafif dışarıdadır
    if kp:
        d = Y - pchip(*np.array(sorted(kp["p"])).T, zs)[:, None]
        for z0 in (ak["on"], ak["arka"]):
            d = np.minimum(d, np.hypot(Z - z0, Y - ak["y"]) - ak["yuva"] - kp["b"])
        w += kp.get("d", .009) * basamak(-d, -ADIM * .5, ADIM * .8)
    return w


def alan(g):
    e = egri(g["yan"])
    zs = np.arange(e[:, 0].min() - .06, e[:, 0].max() + .06, ADIM)
    ys = np.arange(max(e[:, 1].min() - .05, .02), e[:, 1].max() + .06, ADIM)
    xs = np.arange(-ADIM * 3, max(q[2] for l in g["duzey"] for q in l) + .09, ADIM)
    Z, Y = np.meshgrid(zs, ys, indexing="ij")
    D, w, ak, km = cokgen_uzaklik(e, Z, Y), en_alani(g, zs, ys), g["aks"], g["kemer"]
    def tablo(ad, x):   # orta çizgide türev sıfır kalsın diye ayna noktası eklenir
        t = g[ad]
        return pchip(*np.array([[-t[1][0], t[1][1]], *t], float).T, x)

    yv, zc = g.get("yuvarlak", {}), g["camalt"]
    cam = basamak(Y, km - .06, km + .06)
    kk = yv.get("tavan", .09) * cam + (1 - cam) * (yv.get("kaput", .07) + (yv.get("on", .1) - yv.get("kaput", .07)) * basamak(Z, ak["on"] + .35, ak["on"] + .7) + (yv.get("arka", .1) - yv.get("kaput", .07)) * basamak(-Z, -ak["arka"] + .3, -ak["arka"] + .6))
    on, arka = basamak(Z, zc - .1, ak["on"] + .25), basamak(-Z, -ak["arka"] - .45, -ak["arka"] + .15)
    onc = basamak(Z, -.1, zc - .1)
    f = np.empty((len(zs), len(ys), len(xs)), np.float32)
    kap = [(pchip(*np.array(sorted(k["p"]), float).T, zs), k, min(q[0] for q in k["p"]), max(q[0] for q in k["p"])) for k in g.get("kaputhat", [])]
    for i, x in enumerate(np.abs(xs)):
        kav = tablo("onkavis", x) * on * (1 - cam) + tablo("camkavis", x) * onc * cam - tablo("arkakavis", x) * arka
        bom = tablo("bombe", x) * basamak(Y, km - .42, km - .12)
        for xz, k, z0, z1 in kap:
            bom = bom - (k["a"] * np.clip(1 - np.abs(x - xz) / k["b"], 0, 1) ** 2 * basamak(zs, z0, z0 + .2) * basamak(-zs, -z1, -z1 + .25))[:, None] * (1 - cam)
        d = smax(x - w, ortme(D, Z + kav, Y + bom, zs[0], ys[0]), kk)
        f[..., i] = d
    # öne ve arkaya çizilen kabartmalar: {gor: "O"|"A", p: [[x, y], ...], h: yükseklik (eksi: çukur), k: kenar yumuşaklığı}
    YX, XX = np.meshgrid(ys, np.abs(xs), indexing="ij")
    for q in g.get("kabarti", []):
        m = basamak(-cokgen_uzaklik(egri(q["p"]), XX, YX), -q["k"], q["k"]) * q["h"]
        f -= (basamak(zs, 1.25, 1.6) if q["gor"] == "O" else basamak(-zs, 1.45, 1.7))[:, None, None] * m[None]
    f = gaussian_filter(f, .9, mode="nearest")
    f[..., xs > .42] = np.maximum(f[..., xs > .42], np.maximum(ak["yuva"] - np.hypot(Z - ak["on"], Y - ak["y"]), ak["yuva"] - np.hypot(Z - ak["arka"], Y - ak["y"]))[..., None])
    b = np.sqrt(sum(q ** 2 for q in np.gradient(f, ADIM)))
    return f / np.clip(b, .6, 3), (zs[0], ys[0], xs[0]), w


def yuzey(f, o):
    """Surface nets: işaret değiştiren her hücreye bir köşe, her kesilen kenara bir dörtgen."""
    ic = f < 0
    n = np.array(f.shape) - 1
    kose = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
    al = lambda a, c: a[c[0]:c[0] + n[0], c[1]:c[1] + n[1], c[2]:c[2] + n[2]]  # noqa: E731
    say = sum(al(ic, c).astype(np.int8) for c in kose)
    h = np.argwhere((say > 0) & (say < 8))
    top, adet = np.zeros((len(h), 3)), np.zeros(len(h))
    v = {c: f[h[:, 0] + c[0], h[:, 1] + c[1], h[:, 2] + c[2]] for c in kose}
    for c in kose:
        for e in range(3):
            if c[e]:
                continue
            d = tuple(1 if q == e else c[q] for q in range(3))
            a, b = v[c], v[d]
            m = (a < 0) != (b < 0)
            t = np.where(m, a / np.where(m, a - b, 1), 0)
            p = np.tile(np.array(c, float), (len(h), 1))
            p[:, e] += t
            top += p * m[:, None]
            adet += m
    p = h + top / adet[:, None]
    no = np.full(n, -1, np.int64)
    no[tuple(h.T)] = np.arange(len(h))
    uc = []
    for e in range(3):
        a, b = (e + 1) % 3, (e + 2) % 3
        d = np.diff(ic.astype(np.int8), axis=e)
        k = np.argwhere(d != 0)
        k = k[(k[:, a] > 0) & (k[:, b] > 0) & (k[:, a] < n[a]) & (k[:, b] < n[b])]
        ea, eb = np.eye(3, dtype=int)[a], np.eye(3, dtype=int)[b]
        q = [no[tuple((k - x).T)] for x in (0 * ea, ea, ea + eb, eb)]
        yon = d[tuple(k.T)] > 0
        q0, q1, q2, q3 = q[0], np.where(yon, q[1], q[3]), q[2], np.where(yon, q[3], q[1])
        uc += [np.stack([q0, q1, q2], 1), np.stack([q0, q2, q3], 1)]
    gr = np.gradient(f)
    i0 = np.clip(p.astype(int), 0, np.array(f.shape) - 2)
    t = p - i0
    nrm = np.zeros_like(p)
    for c in kose:
        a = np.prod([t[:, q] if c[q] else 1 - t[:, q] for q in range(3)], 0)
        nrm += a[:, None] * np.stack([q[i0[:, 0] + c[0], i0[:, 1] + c[1], i0[:, 2] + c[2]] for q in gr], 1)
    nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9
    return p * ADIM + np.array(o), nrm, np.concatenate(uc)
