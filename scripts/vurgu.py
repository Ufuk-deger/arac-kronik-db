"""Anlatıma canlılık: aynı cümlenin birkaç okumasından perdesi en hareketli olanı seçer, işaretli sözcükleri vurgular ya da yavaşlatır.

Cümlede [vurgu]sözcük: perde yükselir, ses güçlenir, sözcük hafif uzar, ardından ses alçalır. [yavas]sözcük: yalnız uzar (harf harf okunan ad, ör. KGM).
Google'ın Chirp seslerinde vurgu ayarı yok; vurgu sonradan Praat ile (PSOLA) verilir. Kurulum: pip install praat-parselmouth
"""
import hashlib

import numpy as np

import ses_kontrol as sk
import yerel_ses as ys

OKUMALAR = (20, 21, 22, 23)   # seçim için kaç ayrı okuma istenir (ücretsiz sınır: seslendirme.SINIR)
YAVAS = 1.2
ISARETLER = ("vurgu", "yavas")


def oynaklik(x, hz):
    """Perdenin yarım ses cinsinden standart sapması: düz okuma 4-5, canlı okuma 5,5 ve üstü"""
    import parselmouth
    f = parselmouth.Sound(np.asarray(x, float), hz).to_pitch_ac(time_step=.01, pitch_floor=60, pitch_ceiling=320).selected_array["frequency"]
    st = 12 * np.log2(f[f > 0] / np.median(f[f > 0]))
    return float(st[np.abs(st) < 14].std())


def en_canli(metin, ses, adlar, okuma=None):
    """Dinleme kontrolünden geçen okumalar içinde en canlısı: (dalga, hz, okuma numarası)"""
    import kisa_video as kv
    aday = []
    for d in [okuma] if okuma is not None else OKUMALAR:
        x, hz = kv.google_sentezle(metin, ses, 1.0, d)
        duyulan, aralar = sk.dinle(x, hz)
        kusur = sk.kusurlar(ys.okunur(metin), duyulan, [], adlar, aralar)
        print(f"  okuma {d}: canlılık {oynaklik(x, hz):.1f} {'; '.join(kusur) or 'temiz'} | {duyulan}")
        if not kusur:
            aday.append((oynaklik(x, hz), -d, x, hz))
    if not aday:
        raise SystemExit(f"Temiz okuma çıkmadı, metni ya da okunuşu değiştirin: {metin}")
    b = max(aday, key=lambda q: q[:2])
    return b[2], b[3], -b[1]


def uygula(x, hz, araliklar, yukselt=3.2, genis=1.15, guc=2.5, uzat=1.10, yavas=YAVAS):
    """araliklar: [(bas, son, 'vurgu' | 'yavas')] sn"""
    import parselmouth
    from parselmouth.praat import call
    s = parselmouth.Sound(np.asarray(x, np.float64), hz)
    T, m = s.xmax, call(s, "To Manipulation", .01, 65, 300)
    p = call(m, "Extract pitch tier")
    n = call(p, "Get number of points")
    t = np.array([call(p, "Get time from index", i + 1) for i in range(n)])
    f = np.array([call(p, "Get value at index", i + 1) for i in range(n)])
    st = 12 * np.log2(f / np.median(f))
    st, ek = np.where(np.abs(st) < 13, st, 0) * genis, np.zeros(n)
    for a, b, tur in araliklar:
        if tur == "vurgu":
            k = np.abs(t - (a + b) / 2) / max(.12, (b - a) / 2)
            ek = np.maximum(ek, yukselt * np.where(k < 1.35, .5 + .5 * np.cos(np.pi * np.clip(k - .35, 0, 1)), 0))
            ek = np.where((t > b + .05) & (t < b + .8) & (ek < .3), -1.0, ek)   # vurgudan sonra ses alçalır
    call(p, "Remove points between", 0, T)
    for a, y in zip(t, np.median(f) * 2 ** (np.clip(st + ek, -11, 12) / 12)):
        call(p, "Add point", float(a), float(y))
    call([p, m], "Replace pitch tier")
    d = call("Create DurationTier", "d", 0, T)
    call(d, "Add point", 0, 1)
    kat = {"vurgu": uzat, "yavas": yavas}
    for a, b, tur in araliklar:
        for z, v in ((a - .02, 1), (a + .02, kat[tur]), (b - .02, kat[tur]), (b + .02, 1)):
            if 0 < z < T:
                call(d, "Add point", z, v)
    call([d, m], "Replace duration tier")
    o = call(m, "Get resynthesis (overlap-add)").values[0]
    g, kay = np.ones(len(o)), 0
    for a, b, tur in sorted(araliklar):   # uzayan sözcükler sonrakileri kaydırır
        fark = (b - a) * (kat[tur] - 1)
        if tur == "vurgu":
            g[max(0, int((a + kay) * hz)):int((b + kay + fark) * hz)] = 10 ** (guc / 20)
        kay += fark
    w = np.hanning(int(.08 * hz))
    o = o * np.convolve(np.pad(g, len(w), "edge"), w / w.sum(), "same")[len(w):-len(w)]
    return (o / max(1, np.abs(o).max() / .97)).astype(np.float32)


def sozcuk_araliklari(sozler, zaman, x, hz):
    """İşaretli sözcüklerin sesteki başı ve sonu (sözcükten sonraki sessizlik sayılmaz)"""
    son = [t for _, t in zaman[1:]] + [len(x) / hz]
    out = []
    for (_, _, im), (_, t0), t1 in zip(sozler, zaman, son):
        for tur in ISARETLER:
            if tur in im:
                k = np.nonzero(np.convolve(np.abs(x[int(t0 * hz):int(min(t1, t0 + .8) * hz)]), np.ones(480) / 480, "same") > .012)[0]
                out.append((t0, t0 + (k[-1] + 1) / hz if len(k) else t1, tur))
    return out


def vurgulu_sentezle(sozler, ses, adlar, zamanla, okuma=None):
    """Cümleyi okutur, vurguyu verir, yeniden dinletir. PSOLA her çalışmada çok az farklı sonuç verdiği için kontrolden geçen ses saklanır."""
    import kisa_video as kv
    okunan = " ".join(q for _, q, _ in sozler)
    isaret = [(i, m) for i, q in enumerate(sozler) for m in q[2] if m in ISARETLER]
    onayli = kv.KOK / ".seslendirme" / "onayli" / (hashlib.sha1(f"vurgu1|{ses}|{ys.okunur(okunan)}|{isaret}|{okuma}|{YAVAS}".encode()).hexdigest()[:20] + ".npz")
    if onayli.exists():
        v = np.load(onayli)
        print(f"  vurgulu ses hazır (önceden onaylı): {okunan}")
        return v["x"], int(v["hz"])
    x, hz, no = en_canli(okunan, ses, adlar, okuma)
    for _ in range(5):
        y = uygula(x, hz, sozcuk_araliklari(sozler, zamanla(sozler, x, hz), x, hz))
        duyulan, aralar = sk.dinle(y, hz)
        kusur = sk.kusurlar(ys.okunur(okunan), duyulan, [], adlar, aralar)
        if not kusur:
            print(f"  vurgulu ses tamam (okuma {no}, canlılık {oynaklik(y, hz):.1f}): {okunan}\n    duyulan: {duyulan}")
            onayli.parent.mkdir(parents=True, exist_ok=True)
            np.savez(onayli, x=y, hz=hz)
            return y, hz
        print(f"  vurgudan sonra kusur: {'; '.join(kusur)}")
    raise SystemExit(f"Vurgudan sonra ses düzelmedi, vurguyu başka sözcüğe alın: {okunan}")
