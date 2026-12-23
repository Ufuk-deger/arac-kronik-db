"""Ana yüzeyden gerçek paneller keser: her parça ayrı ağdır, kenarı yuvarlatılmıştır ve aralarında boşluk vardır.

Bölge = noktalarda işaretli uzaklık veren işlev. Y(yan), O(ön), A(arka), U(üst) görünüşe çizilen çokgenlerden kurulur; | birleşim, & kesişim, - fark.
"""
import numpy as np

from . import yuzey as yz
from .yuzey import egri


class Bolge:
    def __init__(self, f):
        self.f = f

    def __or__(self, o):
        return Bolge(lambda m: np.minimum(self.f(m), o.f(m)))

    def __and__(self, o):
        return Bolge(lambda m: np.maximum(self.f(m), o.f(m)))

    def __sub__(self, o):
        return Bolge(lambda m: np.maximum(self.f(m), -o.f(m)))

    def __invert__(self):
        return Bolge(lambda m: -self.f(m))

    def pay(self, d):
        """d > 0: bölgeyi daraltır"""
        return Bolge(lambda m: self.f(m) + d)


def _cok(p, a, b, i, j, N):
    """2B çokgene uzaklık; eğik yüzeyde gerçek (yüzey üstü) uzaklığa çevrilir. i, j: iki eksenin 3B sırası"""
    en, ic, gx, gy = np.full(len(a), 1e9), np.zeros(len(a), bool), np.zeros(len(a)), np.zeros(len(a))
    for (x0, y0), (x1, y1) in zip(p, np.roll(p, -1, 0)):
        ex, ey, wx, wy = x1 - x0, y1 - y0, a - x0, b - y0
        t = np.clip((wx * ex + wy * ey) / (ex * ex + ey * ey + 1e-14), 0, 1)
        qx, qy = wx - ex * t, wy - ey * t
        q = qx * qx + qy * qy
        m = q < en
        en, gx, gy = np.where(m, q, en), np.where(m, qx, gx), np.where(m, qy, gy)
        k = (y0 > b) != (y1 > b)
        with np.errstate(divide="ignore", invalid="ignore"):
            ic ^= k & (a < ex * wy / (y1 - y0 if y1 != y0 else 1e-14) + x0)
    d = np.sqrt(en)
    n = (N[:, i] * gx + N[:, j] * gy) / (d + 1e-9)
    return np.where(ic, -1, 1) * d / np.sqrt(np.clip(1 - n * n, .06, 1))


def _hazir(p, yumusak):
    return egri(p) if yumusak else np.array([q[:2] for q in p], float)


def Y(p, yumusak=1):
    c = _hazir(p, yumusak)
    return Bolge(lambda m: _cok(c, m.P[:, 2], m.P[:, 1], 2, 1, m.N))


def O(p, yumusak=1, z=.9):  # noqa: E743
    c = _hazir(p, yumusak)
    return Bolge(lambda m: np.maximum(_cok(c, m.P[:, 0], m.P[:, 1], 0, 1, m.N), z - m.P[:, 2]))


def A(p, yumusak=1, z=-.9):
    c = _hazir(p, yumusak)
    return Bolge(lambda m: np.maximum(_cok(c, m.P[:, 0], m.P[:, 1], 0, 1, m.N), m.P[:, 2] - z))


def U(p, yumusak=1, y=.7):
    c = _hazir(p, yumusak)
    return Bolge(lambda m: np.maximum(_cok(c, m.P[:, 2], m.P[:, 0], 2, 0, m.N), y - m.P[:, 1]))


def cizgi(i, v, yon=1):
    """Yarı uzay: eksen i (x0 y1 z2), yon=1 ise v'den küçükler içeride"""
    return Bolge(lambda m: yon * (m.P[:, i] - v) / np.sqrt(np.clip(1 - m.N[:, i] ** 2, .06, 1)))


HEP = Bolge(lambda m: np.full(len(m.P), -1.0))


def daire(z, y, r):
    return Bolge(lambda m: np.hypot(m.P[:, 2] - z, m.P[:, 1] - y) - r)


class Ag:
    def __init__(self, P, N, T):
        self.P, self.N, self.T = P, N, T

    def kes(self, d):
        """d < 0 olan yanı bırakır; kesik kenarı üçgenlerin üstünden düz geçer. d dizi ya da ağdan uzaklık veren işlevdir."""
        if callable(d):
            d = d(self)
        P, N, T, ic = self.P, self.N, self.T, d < 0
        s = ic[T].sum(1)
        tam = T[s == 3]
        par = []
        K, yeni = [], {}

        def nokta(a, b):
            k = np.sort(np.stack([a, b], 1), 1)
            K.append(k)
            return len(K) - 1
        for adet in (1, 2):
            t = T[s == adet]
            if not len(t):
                continue
            tek = ic[t] if adet == 1 else ~ic[t]
            r = tek.argmax(1)
            t = np.stack([t[np.arange(len(t)), (r + k) % 3] for k in range(3)], 1)
            par.append((adet, t, nokta(t[:, 0], t[:, 1]), nokta(t[:, 0], t[:, 2])))
        if K:
            hep = np.concatenate(K)
            u, ters = np.unique(hep, axis=0, return_inverse=True)
            ters = ters.reshape(-1)
            a, b = u[:, 0], u[:, 1]
            w = (d[a] / (d[a] - d[b]))[:, None]
            YP, YN = P[a] * (1 - w) + P[b] * w, N[a] * (1 - w) + N[b] * w
            YN /= np.linalg.norm(YN, axis=1, keepdims=True)
            o, uc = len(P), []
            sinir = np.cumsum([0] + [len(k) for k in K])
            ind = [ters[sinir[i]:sinir[i + 1]] + o for i in range(len(K))]
            for adet, t, i, j in par:
                p, q = ind[i], ind[j]
                uc += [np.stack([t[:, 0], p, q], 1)] if adet == 1 else [np.stack([p, t[:, 1], t[:, 2]], 1), np.stack([p, t[:, 2], q], 1)]
            P, N, tam = np.concatenate([P, YP]), np.concatenate([N, YN]), np.concatenate([tam, *uc])
        if not len(tam):
            return Ag(P[:0], N[:0], tam)
        g = np.linalg.norm(np.cross(P[tam[:, 1]] - P[tam[:, 0]], P[tam[:, 2]] - P[tam[:, 0]]), axis=1) > 1e-12
        tam = tam[g]
        kul = np.unique(tam)
        no = np.full(len(P), -1)
        no[kul] = np.arange(len(kul))
        return Ag(P[kul], N[kul], no[tam])

    def kay(self, d):
        return Ag(self.P + self.N * d, self.N, self.T)

    def ters(self):
        return Ag(self.P, -self.N, self.T[:, ::-1])

    def kenar(self):
        """Açık kenarlar (orta düzlem hariç) ve köşelerinde dışa bakan yön"""
        T, P, N = self.T, self.P, self.N
        e = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]])
        k = np.sort(e, 1)
        _, i, c = np.unique(k, axis=0, return_index=True, return_counts=True)
        e = e[i[c == 1]]
        e = e[~((P[e[:, 0], 0] < 1e-5) & (P[e[:, 1], 0] < 1e-5))]
        y = np.cross(P[e[:, 1]] - P[e[:, 0]], (N[e[:, 0]] + N[e[:, 1]]) / 2)
        t = np.zeros_like(P)
        np.add.at(t, e[:, 0], y)
        np.add.at(t, e[:, 1], y)
        for _ in range(4):
            u = t / (np.linalg.norm(t, axis=1, keepdims=True) + 1e-12)
            t = u.copy()
            np.add.at(t, e[:, 0], u[e[:, 1]] * .5)
            np.add.at(t, e[:, 1], u[e[:, 0]] * .5)
        t[P[:, 0] < 1e-5, 0] = 0
        t -= N * (t * N).sum(1, keepdims=True)
        return e, t / (np.linalg.norm(t, axis=1, keepdims=True) + 1e-12)

    def etek(self, r=.0022, derin=.014, adim=3):
        """Kenarı r yarıçapıyla içe kıvırır, derin kadar içeri uzatır."""
        e, t = self.kenar()
        if not len(e):
            return self
        kul = np.unique(e)
        no = np.full(len(self.P), -1)
        no[kul] = np.arange(len(kul))
        p, n, t, e = self.P[kul], self.N[kul], t[kul], no[e]
        H, L = [], []
        for j in range(adim + 1):
            a = np.pi / 2 * j / adim
            H.append(p + t * r * np.sin(a) - n * r * (1 - np.cos(a)))
            L.append(n * np.cos(a) + t * np.sin(a))
        if derin > r:
            H.append(p + t * r - n * derin)
            L.append(t)
        m, uc = len(kul), []
        for j in range(len(H) - 1):
            a, b, c, d = e[:, 0] + j * m, e[:, 1] + j * m, e[:, 0] + (j + 1) * m, e[:, 1] + (j + 1) * m
            uc += [np.stack([b, a, c], 1), np.stack([b, c, d], 1)]
        return birlestir([self, Ag(np.concatenate(H), np.concatenate(L), np.concatenate(uc))])

    def duvar(self, d0, d1):
        """Yuvanın iç duvarı: kenardan içeri iner, yüzü boşluğa bakar"""
        e, t = self.kenar()
        kul = np.unique(e)
        no = np.full(len(self.P), -1)
        no[kul] = np.arange(len(kul))
        p, n, t, e = self.P[kul], self.N[kul], t[kul], no[e]
        m = len(kul)
        a, b, c, d = e[:, 0], e[:, 1], e[:, 0] + m, e[:, 1] + m
        return Ag(np.concatenate([p - n * d0, p - n * d1]), np.concatenate([-t, -t]), np.concatenate([np.stack([a, b, c], 1), np.stack([b, d, c], 1)]))


def birlestir(l):
    l = [q for q in l if len(q.T)] or l[:1]
    o = np.cumsum([0] + [len(q.P) for q in l])
    return Ag(np.concatenate([q.P for q in l]), np.concatenate([q.N for q in l]), np.concatenate([q.T + i for q, i in zip(l, o)]))


class Arac:
    """Parçaları toplar. ekle(ad, katman, malzeme, ağ): ağ sağ yarıdır (x >= 0), öbür yarı aynalanır."""

    def __init__(self, g):
        self.g, (f, o, w) = g, yz.alan(g)
        self.f, self.o, ak = f, o, g["aks"]
        p, n, u = yz.yuzey(f, o)
        for z0 in (ak["on"], ak["arka"]):   # çamurluk ağzı tam daire
            dz, dy = p[:, 0] - z0, p[:, 1] - ak["y"]
            r = np.hypot(dz, dy)
            m = (np.abs(r - ak["yuva"]) < yz.ADIM * 1.3) & (np.abs(p[:, 2] - yz.ortme(w, p[:, 0], p[:, 1], o[0], o[1])) < yz.ADIM * 1.6)
            p[m, 0], p[m, 1] = z0 + dz[m] / r[m] * ak["yuva"], ak["y"] + dy[m] / r[m] * ak["yuva"]
            p[m, 2] = yz.ortme(w, p[m, 0], p[m, 1], o[0], o[1])
        p, n = p[:, ::-1].copy(), n[:, ::-1].copy()
        t = p[u]
        ters = np.einsum("ij,ij->i", np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), n[u].sum(1)) < 0
        u[ters] = u[ters][:, ::-1]
        self.ag = Ag(p, n, u).kes(-p[:, 0] + 1e-7)
        orta = self.ag.P[:, 0] < 2e-6
        self.ag.P[orta, 0] = self.ag.N[orta, 0] = 0
        self.ag.N /= np.linalg.norm(self.ag.N, axis=1, keepdims=True)
        self.parca, self.alinan, self.yazilar, self.bilgi = [], None, [], {}
        # görünüş haritaları: öne, arkaya, yana bakan yüzeyin konumu (küçük parçaları oturtmak için)
        ic = f < 0
        self.harita = {"O": self._son(f, ic, 0, 1), "A": self._son(f, ic, 0, -1), "Y": self._son(f, ic, 2, 1), "U": self._son(f, ic, 1, 1)}

    def _son(self, f, ic, e, yon):
        n, i = ic.shape[e], ic.any(e)
        k = n - 1 - np.flip(ic, e).argmax(e) if yon > 0 else ic.argmax(e)
        k = np.clip(k, 1, n - 2)
        a, b = np.take_along_axis(f, np.expand_dims(k, e), e).squeeze(e), np.take_along_axis(f, np.expand_dims(k + yon, e), e).squeeze(e)
        return np.where(i, self.o[e] + (k + yon * np.clip(a / np.where(a - b == 0, 1, a - b), 0, 1)) * yz.ADIM, np.nan)

    def yer(self, gor, q):
        """Görünüşteki 2B noktaların yüzeydeki 3B yeri ve normali"""
        q, H, (z0, y0, x0) = np.asarray(q, float), self.harita[gor], self.o
        oku = (lambda a, b: yz.ortme(H, b, np.abs(a), y0, x0)) if gor in "OA" else (lambda a, b: yz.ortme(H, a, b, z0, y0)) if gor == "Y" else (lambda a, b: yz.ortme(H, a, np.abs(b), z0, x0))
        h, a, b = .012, q[:, 0], q[:, 1]
        v, da, db = oku(a, b), (oku(a + h, b) - oku(a - h, b)) / (2 * h), (oku(a, b + h) - oku(a, b - h)) / (2 * h)
        bir = np.ones(len(q))
        P, N = {"O": ([a, b, v], [-da, -db, bir]), "A": ([a, b, v], [da, db, -bir]), "Y": ([v, b, a], [bir, -db, -da]), "U": ([b, v, a], [-db, bir, -da])}[gor]
        N = np.stack(N, 1)
        return np.stack(P, 1), N / np.linalg.norm(N, axis=1, keepdims=True)

    def cubuk(self, gor, p, alt, ust, pah=.0015):
        """Yüzeye oturan küçük dışbükey parça (çıta, petek kolu): p görünüşte çokgen, alt/ust yüzeye göre yükseklik"""
        p = np.asarray(p, float)
        s = np.sign(np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]))
        if s * (1 if gor in "O" else -1) < 0:
            p = p[::-1]
        c = p.mean(0)
        P, N = self.yer(gor, p)
        q = p + (c - p) / (np.linalg.norm(c - p, axis=1, keepdims=True) + 1e-9) * pah * 1.4
        Q, M = self.yer(gor, q)
        n = len(p)
        a, b, d = P + N * alt, P + N * (ust - pah), Q + M * ust
        yan = np.cross(np.roll(P, -1, 0) - P, N)
        yan /= np.linalg.norm(yan, axis=1, keepdims=True) + 1e-12
        L = []
        i = np.arange(n)
        j = (i + 1) % n
        for A0, A1, nn in ((a, b, yan), (b, d, yan * .7 + N * .7)):
            V = np.concatenate([A0[i], A0[j], A1[i], A1[j]])
            L.append(Ag(V, np.concatenate([nn[i]] * 4), np.concatenate([np.stack([i, i + n, i + 2 * n], 1), np.stack([i + n, i + 3 * n, i + 2 * n], 1)])))
        L.append(Ag(d, M, np.stack([np.zeros(n - 2, int), np.arange(1, n - 1), np.arange(2, n)], 1)))
        return birlestir(L)

    def bolge(self, b, pay=.0, ag=None):
        ag = ag or self.ag
        return ag.kes(b.f(ag) + pay)

    def ekle(self, ad, katman, mal, ag, tek=0):
        self.parca.append((ad, katman, mal, ag, tek))

    def panel(self, ad, katman, mal, b, bosluk=.0022, r=.0025, yuk=0, derin=.016, al=True, tek=0):
        """b bölgesinden daha önce alınanlar çıkarılır, boşluk bırakılıp kenarı kıvrılır."""
        d = b.f(self.ag)
        asil = d if self.alinan is None else np.maximum(d, -self.alinan)
        m = self.ag.kes(asil + bosluk + r)
        if len(m.T):
            self.ekle(ad, katman, mal, m.kay(yuk).etek(r, derin + max(yuk, 0)), tek)
        if al:
            self.alinan = d if self.alinan is None else np.minimum(self.alinan, d)
        return m

    def yuva(self, ad, katman, mal, b, derin, dip=None, tek=0):
        m = self.bolge(b)
        self.ekle(ad, katman, mal, m.duvar(.001, derin), tek)
        self.ekle(ad + " dip", katman, dip or mal, m.kay(-derin), tek)
