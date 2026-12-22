#!/usr/bin/env python3
"""'akış' teması için araç gövdesi üretir: yan profil + üst görünüş + kesit çizimlerinden kapalı, yumuşak bir yüzey.

Kullanım: python3 scripts/govde_uret.py data/video_govde/dacia/duster-2018-2024.json cikti.bin
Çıktı: [köşe sayısı, indis sayısı] uint32, ardından float32 konum, float32 normal, uint32 indis.
Gövde işaretli uzaklık alanı olarak kurulur, yüzey 'surface nets' ile çıkarılır. Cam, far, ızgara, kapı çizgisi burada değil, scripts/tema/govde.js içinde boyanır.
"""
import json
import sys
from pathlib import Path

import numpy as np

ADIM = 0.015


def yumusat(p, tur=2):
    """Chaikin: kapalı çokgenin köşelerini yuvarlatır."""
    p = np.asarray(p, float)
    for _ in range(tur):
        q = np.roll(p, -1, 0)
        p = np.stack([p * .75 + q * .25, p * .25 + q * .75], 1).reshape(-1, 2)
    return p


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


def ara(t, xs):
    t = sorted(map(tuple, t))
    x = np.array([a for a, _ in t])
    y = np.array([b for _, b in t])
    s = np.interp(xs, x, y)
    # hafif yumuşatma: kırık çizgi yerine eğri
    k = np.array([1, 4, 7, 4, 1], float)
    for _ in range(3):
        s = np.convolve(np.pad(s, 2, mode="edge"), k / k.sum(), "valid")
    return s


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


def alan(g):
    zs, ys, xs = np.arange(-2.2, 2.42, ADIM), np.arange(.15, 2.15, ADIM), np.arange(-1.2, 1.2 + ADIM / 2, ADIM)
    Z, Y = np.meshgrid(zs, ys, indexing="ij")
    D = cokgen_uzaklik(yumusat(g["yan"], 3), Z, Y)
    kesit, ust, ak = ara(g["kesit"], ys), ara(g["ust"], zs), g["aks"]
    w = kesit[None, :] - (.9 - ust[:, None]) * (1 - .35 * basamak(ys, g["kemer"], g["kemer"] + .4))[None, :]
    for z0 in (ak["on"], ak["arka"]):   # çamurluk davlumbazı dışa taşar
        r = np.hypot(Z - z0, Y - ak["y"])
        w = w + .05 * np.exp(-((r - ak["yuva"] - .07) / .09) ** 2) * basamak(Y, .25, .5) * basamak(-Y, -1.25, -1.0)
    ax = np.abs(xs)
    f = np.empty((len(zs), len(ys), len(xs)), np.float32)
    burun = basamak(Z, .9, 1.4)
    for i, x in enumerate(ax):
        bombe = .05 * (x / .7) ** 2 * (1 - burun) + burun * (.035 * (x / .8) ** 2 - .02 * basamak(-x, -.56, -.48))   # tavan bombesi, kaputta yükseltilmiş orta
        kavis = .10 * (x / .8) ** 2 * basamak(Z, .2, 1.0) - .07 * (x / .8) ** 2 * basamak(-Z, 1.4, 1.9)
        s = ortme(D, Z + kavis, Y + bombe * basamak(Y, g["kemer"] - .3, g["kemer"] - .05), zs[0], ys[0])
        d = smax(x - w, s, g["yuvarlak"])
        if x > .5:
            for z0 in (ak["on"], ak["arka"]):
                d = np.maximum(d, ak["yuva"] - np.hypot(Z - z0, Y - ak["y"]))
        f[..., i] = d
    b = np.sqrt(sum(q ** 2 for q in np.gradient(f, ADIM)))
    return f / np.clip(b, .6, 3), (zs[0], ys[0], xs[0])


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
    p = p * ADIM + np.array(o)
    uc = np.concatenate(uc)
    # yüz yönü normale uysun
    a, b, c = p[uc[:, 0]], p[uc[:, 1]], p[uc[:, 2]]
    ters = np.einsum("ij,ij->i", np.cross(b - a, c - a), nrm[uc[:, 0]]) < 0
    uc[ters] = uc[ters][:, ::-1]
    return p[:, ::-1], nrm[:, ::-1], uc   # (z, y, x) -> (x, y, z)


def uret(tanim, cikti):
    g = json.loads(Path(tanim).read_text(encoding="utf-8"))
    p, n, u = yuzey(*alan(g))
    # eksen sırası değişince el yönü de değişir
    a, b, c = p[u[:, 0]], p[u[:, 1]], p[u[:, 2]]
    t = np.einsum("ij,ij->i", np.cross(b - a, c - a), n[u[:, 0]]) < 0
    u[t] = u[t][:, ::-1]
    with open(cikti, "wb") as d:
        d.write(np.array([len(p), u.size], np.uint32).tobytes() + p.astype(np.float32).tobytes() + n.astype(np.float32).tobytes() + u.astype(np.uint32).tobytes())
    return p, n, u


if __name__ == "__main__":
    p, _, u = uret(sys.argv[1], sys.argv[2])
    print("köşe", len(p), "üçgen", len(u), "kutu", p.min(0).round(3), p.max(0).round(3))
