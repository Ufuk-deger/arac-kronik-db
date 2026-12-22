"""Kısa videolar için telifsiz fon müziği: bu kodla sentezlenir (örnek, döngü ya da dış dosya yok).

muzik(sure): 104 BPM, Am-F-C-G dizisi üzerinde sakin altyapı: yumuşak vuruş, bas ve pad.
karistir(): sesi ve müziği (konuşmada kısılarak) birleştirir.

Kullanıcı kuralı: videoda animasyon sesi yoktur. Geçiş, damla, metal, tıkırtı gibi efektler ile müzikteki zil, alkış ve
tiz arpej bu yüzden kaldırıldı; geri eklenmez (tests/test_kisa_video.py tiz enerjiyi ölçer).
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


def _yerlestir(hedef, parca, bas, kazanc=1.0):
    i = int(bas * HZ)
    if i >= len(hedef):
        return
    j = min(len(hedef), i + len(parca))
    hedef[i:j] += parca[: j - i] * kazanc


def muzik(sure):
    n = int((sure + 0.5) * HZ)
    vurus = 60 / BPM
    davul, bas, pad = (np.zeros(n, dtype=np.float32) for _ in range(3))
    kick = _davul_kick()
    olcu = 4 * vurus
    i = 0
    while i * olcu < sure + olcu:
        b = i * olcu
        kok, akor = AKOR[i % 4]
        for v in (0, 2):
            _yerlestir(davul, kick, b + v * vurus, 0.8)
        # bas: sekizlik nabız, kök nota
        for s in range(8):
            m = int(vurus / 2 * 0.9 * HZ)
            t = np.arange(m) / HZ
            f = NOTA[kok]
            ton = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 5) * _zarf(m, 0.006, 0.03)
            _yerlestir(bas, ton.astype(np.float32), b + s * vurus / 2, 0.5)
        # pad: yumuşak testere dalgaları, ölçü boyunca
        m = int(olcu * HZ)
        t = np.arange(m) / HZ
        ton = np.zeros(m, dtype=np.float32)
        for f in akor:
            for ayar in (-0.6, 0.6):
                ff = f * (1 + ayar / 1200 * 8)
                ton += (2 * ((t * ff) % 1) - 1).astype(np.float32)
        _yerlestir(pad, ton * _zarf(m, 0.25, 0.3) / 6, b, 0.4)
        i += 1
    karisim = davul * 0.5 + bas * 0.7 + _alcak_hizli(pad, 1100, 6)
    karisim *= _zarf(n, 1.0, 1.5)
    return karisim / (np.max(np.abs(karisim)) + 1e-9)


def _yeniden_ornekle(x, hz):
    if hz == HZ:
        return x
    yeni = np.interp(np.arange(int(len(x) * HZ / hz)) * hz / HZ, np.arange(len(x)), x)
    return yeni.astype(np.float32)


def karistir(sure, sesler, muzik_duzeyi=0.16):
    """sesler: [(başlangıç sn, örnekler, hz)] -> 44.1 kHz float32 karışım. Müzik, konuşma olduğu yerlerde yumuşakça kısılır (ducking)."""
    n = int((sure + 0.3) * HZ)
    konusma = np.zeros(n, dtype=np.float32)
    for bas, x, hz in sesler:
        _yerlestir(konusma, _yeniden_ornekle(x, hz), bas)
    m = muzik(sure)[:n]
    m = np.pad(m, (0, n - len(m)))
    zarf = _alcak_hizli(np.abs(konusma), 8, 3)
    zarf = np.clip(zarf / (np.max(zarf) + 1e-9) * 6, 0, 1)
    return konusma + m * muzik_duzeyi * (1 - 0.6 * zarf)
