"""Seslendirmeyi videoya girmeden dinleyen otomatik kontrol.

Bir konuşma tanıma modeli (Omnilingual CTC) duyduğunu harfi harfine yazar: 'Dastır' yerine 'Daster' okunduysa çıktıda
da 'daster' görünür. Beklenen okunuşla karşılaştırılır; ayrıca noktalama olmayan yerdeki duraklama (hece hece okuma)
aranır. Tanıyıcı 'i-ke-se' diye hecelenen sözcüğü de 'iks' diye düzgün yazdığı için harflerin arası ayrıca ölçülür.
Kusurlu ses yeniden üretilir, düzelmezse video üretimi durur.

Kurulum (model 1 GB, git dışı):
  pip install 'sherpa-onnx>=1.12.17,<2'
  cd .ses_modelleri && curl -L https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/MODEL.tar.bz2 | tar xj
"""
import re
from functools import lru_cache
from pathlib import Path

import numpy as np

KOK = Path(__file__).resolve().parent.parent
MODEL = "sherpa-onnx-omnilingual-asr-1600-languages-1B-ctc-int8-2025-11-12"
KLASOR = KOK / ".ses_modelleri" / MODEL
ESDEGER = {"egea": ("ege", "egeye", "egeya"),   # tanıyıcının doğru okunuşu yazma biçimi (sondaki -ea'yı -ee duyuyor)
           "ford": ("fort",), "fokus": ("focus",)}   # sondaki d, f'den önce Türkçede t'ye kayar; 'focus' yalnız İngilizce yazım
# 'v' önündeki m ile n aynı duyulur; tanıyıcı sözlükte olmayan 'Bemve'yi böyle yazıyor. 'be em ve' gibi harf harf okuma buna uymaz, yine yakalanır.
IKILI_ESDEGER = {"bemve": r"\b[bd]e[nm] ?ve\b"}
DURAK_SN = 0.22       # noktalama olmayan yerde bundan uzun sessizlik takılma sayılır
HARF_ARASI_SN = 0.18  # sözcük içinde iki harf arası; doğru okunan cümlelerde en çok 0,12, 'i-ke-se' diye hecelenen 'iks'te 0,26 ölçüldü
KATI_KOKLER = ("şarj",)   # bu kökle başlayan sözcükte tek harf bile affedilmez ('şarz' okunuyor)

BIRLER = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
ONLAR = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]


def sayi_yazi(n):
    if n == 0:
        return "sıfır"
    if n >= 1000:
        bas = "" if n // 1000 == 1 else sayi_yazi(n // 1000) + " "
        return (bas + "bin " + (sayi_yazi(n % 1000) if n % 1000 else "")).strip()
    y = "" if n < 100 else ("yüz " if n // 100 == 1 else BIRLER[n // 100] + " yüz ")
    return " ".join((y + ONLAR[n % 100 // 10] + " " + BIRLER[n % 10]).split())


def sozcukler(metin):
    """Karşılaştırma için sade sözcükler: küçük harf, sayılar yazıyla, şapkasız, ğ'siz, çift harf tek."""
    m = re.sub(r"\d+", lambda x: f" {sayi_yazi(int(x.group()))} ", metin)
    m = m.replace("I", "ı").replace("İ", "i").lower().translate(str.maketrans("âîû", "aiu", "ğ'’"))
    return [re.sub(r"(.)\1", r"\1", s) for s in re.findall(r"[a-zçıöşü]+", m)]


def sozcuk_hatalari(beklenen, duyulan):
    """Beklenen her sözcük için harf hatası sayısı (sözcük araları önemsiz: 'pür tek' = 'pürtek')."""
    b, d = "".join(beklenen), "".join(duyulan)
    sahip = [i for i, s in enumerate(beklenen) for _ in s]
    M = np.zeros((len(b) + 1, len(d) + 1), int)
    M[:, 0], M[0, :] = range(len(b) + 1), range(len(d) + 1)
    for i in range(1, len(b) + 1):
        for j in range(1, len(d) + 1):
            M[i, j] = min(M[i - 1, j] + 1, M[i, j - 1] + 1, M[i - 1, j - 1] + (b[i - 1] != d[j - 1]))
    hata, i, j = [0] * len(beklenen), len(b), len(d)
    while i or j:
        if i and j and M[i, j] == M[i - 1, j - 1] + (b[i - 1] != d[j - 1]):
            hata[sahip[i - 1]] += int(b[i - 1] != d[j - 1])
            i, j = i - 1, j - 1
        elif i and M[i, j] == M[i - 1, j] + 1:
            hata[sahip[i - 1]] += 1
            i -= 1
        else:
            hata[sahip[max(0, min(i, len(b) - 1))]] += 1
            j -= 1
    return hata


def duraklamalar(x, hz):
    n = int(0.02 * hz)
    sessiz = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)) < 0.012
    out, c = [], 0
    for v in list(sessiz) + [False]:
        if v:
            c += 1
        else:
            if c * 0.02 >= DURAK_SN:
                out.append(round(c * 0.02, 2))
            c = 0
    return out


@lru_cache(maxsize=None)
def _tanici():
    if not (KLASOR / "model.int8.onnx").exists():
        raise SystemExit(f"Ses kontrol modeli yok: {KLASOR} (kurulum: scripts/ses_kontrol.py başı; atlamak için --kontrolsuz)")
    import sherpa_onnx
    return sherpa_onnx.OfflineRecognizer.from_omnilingual_asr_ctc(
        model=str(KLASOR / "model.int8.onnx"), tokens=str(KLASOR / "tokens.txt"), num_threads=4)


def dinle(x, hz):
    """(duyulan metin, [(sözcük, içindeki en uzun harf arası sn)])"""
    s = _tanici().create_stream()
    s.accept_waveform(hz, x)
    _tanici().decode_stream(s)
    return s.result.text, harf_aralari(s.result.tokens, s.result.timestamps)


def harf_aralari(harfler, zamanlar):
    out, soz = [], []
    for h, t in [*zip(harfler, zamanlar), (" ", 0)]:
        if h.strip():
            soz.append((h, t))
        elif soz:
            out.append(("".join(q for q, _ in soz), round(max([b[1] - a[1] for a, b in zip(soz, soz[1:])], default=0), 2)))
            soz = []
    return out


def kusurlar(okunus, duyulan, duraklar, adlar=(), aralar=()):
    """okunus: sese gönderilen metin. adlar: hatasız okunması gereken sözcükler (marka, model, kısaltma). aralar: dinle'nin ölçtüğü harf araları."""
    bek = sozcukler(okunus)
    kati = {s for a in adlar for s in sozcukler(a)} | {s for s in bek if s.startswith(KATI_KOKLER)}
    if "ka ge me" in " ".join(bek):   # tanıyıcı harf harf okunan KGM'yi kısaltma olarak yazıyor
        duyulan = re.sub(r"\bkgm\b", "ka ge me", duyulan)
        aralar = [q for q in aralar if q[0].lower() != "kgm"]   # harflerin arası burada bilerek açık
    for k, desen in IKILI_ESDEGER.items():
        if k in bek:
            duyulan = re.sub(desen, k, duyulan)
    duy = [next((k for k, v in ESDEGER.items() if s in v and k in bek), s) for s in sozcukler(duyulan)]
    out = [f"'{s}' yanlış okunmuş" for s, h in zip(bek, sozcuk_hatalari(bek, duy))
           if h and (s in kati or (h >= 2 and h / len(s) > 0.34))]
    out += [f"'{s}' hecelenmiş (harf arası {a} sn)" for s, a in aralar if a >= HARF_ARASI_SN]
    izin = len(re.findall(r"[,.;:!?](?=\s)", okunus))
    if len(duraklar) > izin:
        out.append(f"{len(duraklar)} duraklama var, noktalama {izin}")
    return out
