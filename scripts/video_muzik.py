"""Kısa videolar için telifsiz fon müziği ve efektler: hepsi bu kodla sentezlenir (örnek, döngü ya da dış dosya yok).

muzik(sure): 104 BPM, Am-F-C-G dizisi üzerinde hafif elektronik altyapı (davul, bas, pad, arpej).
whoosh / pop / tik: geçiş, damga ve sayaç efektleri. karistir(): sesi, müziği (konuşmada kısılarak) ve efektleri birleştirir.
"""
import numpy as np

HZ = 44100
BPM = 104
NOTA = {"A2": 110.0, "F2": 87.31, "C3": 130.81, "G2": 98.0}
AKOR = [("A2", [220.0, 261.63, 329.63]), ("F2", [174.61, 220.0, 261.63]), ("C3", [196.0, 261.63, 329.63]), ("G2", [196.0, 246.94, 293.66])]


def _zarf(n, atak, bitis):
    z = np.ones(n, dtype=np.float32)
    a, b = int(atak * HZ), int(bitis * HZ)
    if a:
        z[:a] = np.linspace(0, 1, a)
    if b:
        z[-b:] *= np.linspace(1, 0, b)
    return z


def _alcak_hizli(x, kesim, gecis=4):
    """Hareketli ortalama (kümülatif toplamla) ile yaklaşık alçak geçiren süzgeç."""
    n = max(1, int(HZ / kesim / 2))
    for _ in range(gecis):
        c = np.cumsum(np.concatenate([np.zeros(n, dtype=np.float64), x.astype(np.float64)]))
        y = (c[n:] - c[:-n]) / n
        x = np.roll(y, -(n // 2)).astype(np.float32)
    return x


def _davul_kick():
    n = int(0.32 * HZ)
    t = np.arange(n) / HZ
    f = 45 + 85 * np.exp(-t * 28)
    faz = 2 * np.pi * np.cumsum(f) / HZ
    return (np.sin(faz) * np.exp(-t * 9)).astype(np.float32)


def _gurultu(n, tohum):
    return np.random.default_rng(tohum).standard_normal(n).astype(np.float32)


def _clap():
    n = int(0.22 * HZ)
    t = np.arange(n) / HZ
    g = _gurultu(n, 3)
    g = g - _alcak_hizli(g, 1200, 2)          # yüksek geçiren
    return (g * np.exp(-t * 22) * 0.6).astype(np.float32)


def _hat(tohum):
    n = int(0.06 * HZ)
    t = np.arange(n) / HZ
    g = _gurultu(n, tohum)
    g = g - _alcak_hizli(g, 6000, 2)
    return (g * np.exp(-t * 70) * 0.35).astype(np.float32)


def _yerlestir(hedef, parca, bas, kazanc=1.0):
    i = int(bas * HZ)
    if i >= len(hedef):
        return
    j = min(len(hedef), i + len(parca))
    hedef[i:j] += parca[: j - i] * kazanc


def muzik(sure):
    n = int((sure + 0.5) * HZ)
    vurus = 60 / BPM
    davul, bas, pad, arp = (np.zeros(n, dtype=np.float32) for _ in range(4))
    kick, clap = _davul_kick(), _clap()
    olcu = 4 * vurus
    i = 0
    while i * olcu < sure + olcu:
        b = i * olcu
        kok, akor = AKOR[i % 4]
        for v in range(4):
            _yerlestir(davul, kick, b + v * vurus, 0.9 if v in (0, 2) else 0.55)
            if v in (1, 3):
                _yerlestir(davul, clap, b + v * vurus, 0.7)
            for y in (0.5, ):
                _yerlestir(davul, _hat(i * 8 + v), b + (v + y) * vurus, 1.0)
        # bas: sekizlik nabız, kök nota
        for s in range(8):
            m = int(vurus / 2 * 0.9 * HZ)
            t = np.arange(m) / HZ
            f = NOTA[kok]
            ton = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 5)
            _yerlestir(bas, ton.astype(np.float32), b + s * vurus / 2, 0.55)
        # pad: yumuşak testere dalgaları, ölçü boyunca
        m = int(olcu * HZ)
        t = np.arange(m) / HZ
        ton = np.zeros(m, dtype=np.float32)
        for f in akor:
            for ayar in (-0.6, 0.6):
                ff = f * (1 + ayar / 1200 * 8)
                ton += (2 * ((t * ff) % 1) - 1).astype(np.float32)
        _yerlestir(pad, ton * _zarf(m, 0.25, 0.3) / 6, b, 0.22)
        # arpej: on altılıklarla akor notaları, bir oktav yukarı, pluck
        for s in range(16):
            f = akor[[0, 1, 2, 1][s % 4]] * 2
            m2 = int(vurus / 4 * HZ)
            t = np.arange(m2) / HZ
            ton = np.sin(2 * np.pi * f * t) * np.exp(-t * 18)
            _yerlestir(arp, ton.astype(np.float32), b + s * vurus / 4, 0.12)
        i += 1
    pad = _alcak_hizli(pad, 1800)
    karisim = davul * 0.55 + bas * 0.7 + pad + arp
    karisim *= _zarf(n, 1.0, 1.5)
    return karisim / (np.max(np.abs(karisim)) + 1e-9)


def whoosh(sure=0.4):
    n = int(sure * HZ)
    t = np.linspace(0, 1, n)
    g = _gurultu(n, 7)
    # zamanla açılıp kapanan süzgeç: önce alçak, sonra yüksek
    dusuk = _alcak_hizli(g, 600, 2)
    yuksek = g - _alcak_hizli(g, 2500, 2)
    karisim = dusuk * (1 - t) + yuksek * t
    zarf = np.sin(np.pi * t) ** 2
    return (karisim * zarf * 0.6).astype(np.float32)


def tikirti(sure=0.9, tohum=3):
    """Soğuk çalıştırmadaki metalik, dizel benzeri zincir tıkırtısı: düzensiz aralıklı, hızla sönen metal tınıları."""
    rng = np.random.default_rng(tohum)
    n = int(sure * HZ)
    out = np.zeros(n, dtype=np.float32)
    t, m = 0.0, int(0.03 * HZ)
    tt = np.arange(m) / HZ
    while t < sure - 0.03:
        ton = sum(np.sin(2 * np.pi * f * rng.uniform(0.95, 1.05) * tt) * g for f, g in ((2900, 1), (4700, 0.7), (7300, 0.45), (1150, 0.5)))
        vur = (ton * np.exp(-tt * rng.uniform(110, 170)) * rng.uniform(0.5, 1.0)).astype(np.float32)
        _yerlestir(out, vur, t)
        t += rng.uniform(0.022, 0.05)
    out *= _zarf(n, 0.02, sure * 0.35)
    return out / (np.max(np.abs(out)) + 1e-9) * 0.7


def darbe():
    """Kesme anı için tok darbe: aşağı kayan alçak ton + kısa gürültü patlaması."""
    n = int(0.45 * HZ)
    t = np.arange(n) / HZ
    f = 45 + 110 * np.exp(-t * 18)
    alcak = np.sin(2 * np.pi * np.cumsum(f) / HZ) * np.exp(-t * 7)
    g = _gurultu(n, 11) * np.exp(-t * 45)
    return ((alcak * 0.9 + _alcak_hizli(g, 3000, 2) * 0.5)).astype(np.float32)


def pop():
    n = int(0.12 * HZ)
    t = np.arange(n) / HZ
    f = 220 + 600 * np.exp(-t * 40)
    return (np.sin(2 * np.pi * np.cumsum(f) / HZ) * np.exp(-t * 30) * 0.8).astype(np.float32)


def metal(i=0):
    """Parçanın yerine oturması: kısa, tok metal tıkırtısı. i sırayla sesi tizleştirir."""
    n = int(0.22 * HZ)
    t = np.arange(n) / HZ
    k = 1 + 0.045 * i
    ton = sum(g * np.sin(2 * np.pi * f * k * t) * np.exp(-t * s) for f, g, s in ((190, 1.0, 38), (610, 0.5, 48), (1430, 0.35, 70), (2650, 0.22, 95), (4300, 0.12, 130)))
    return ((ton + _gurultu(n, 20 + i) * np.exp(-t * 190) * 0.5) * 0.7).astype(np.float32)


def damla(i=0):
    """Suya düşen damla: hızla tizleşen kısa ton."""
    n = int(0.13 * HZ)
    t = np.arange(n) / HZ
    f = (620 + 90 * (i % 4)) * (1 + 7 * t)
    return (np.sin(2 * np.pi * np.cumsum(f) / HZ) * np.exp(-t * 34) * np.minimum(1, t * 400) * 0.55).astype(np.float32)


def tik():
    n = int(0.02 * HZ)
    t = np.arange(n) / HZ
    return (np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 300) * 0.4).astype(np.float32)


def _yeniden_ornekle(x, hz):
    if hz == HZ:
        return x
    yeni = np.interp(np.arange(int(len(x) * HZ / hz)) * hz / HZ, np.arange(len(x)), x)
    return yeni.astype(np.float32)


def karistir(sure, sesler, efektler, muzik_duzeyi=0.16):
    """sesler: [(başlangıç sn, örnekler, hz)], efektler: [(başlangıç sn, örnekler)] -> 44.1 kHz float32 karışım.
    Müzik, konuşma olduğu yerlerde yumuşakça kısılır (ducking)."""
    n = int((sure + 0.3) * HZ)
    konusma = np.zeros(n, dtype=np.float32)
    for bas, x, hz in sesler:
        _yerlestir(konusma, _yeniden_ornekle(x, hz), bas)
    m = muzik(sure)[:n]
    m = np.pad(m, (0, n - len(m)))
    zarf = _alcak_hizli(np.abs(konusma), 8, 3)
    zarf = np.clip(zarf / (np.max(zarf) + 1e-9) * 6, 0, 1)
    kazanc = muzik_duzeyi * (1 - 0.6 * zarf)
    efekt = np.zeros(n, dtype=np.float32)
    for bas, x in efektler:
        _yerlestir(efekt, x, bas)
    return konusma + m * kazanc + efekt * 0.35
