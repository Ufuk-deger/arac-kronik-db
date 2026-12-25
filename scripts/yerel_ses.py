"""Yerel (çevrimdışı) Türkçe seslendirme: Piper TTS ile, API anahtarı ve hesap gerektirmez.

Kurulum:  pip install piper-tts
Ses modeli: .ses_modelleri/<ad>/<ad>.onnx ve <ad>.onnx.json (git dışı). piper-tts yerine sherpa-onnx de olur
(pip install 'sherpa-onnx<2'; 2.x sürümünde espeak ön yüzü yok): o zaman sherpa-onnx sürümündeki tar.bz2 .ses_modelleri/ altına olduğu gibi açılır. Modeller rhasspy/piper-voices'tan gelir;
k2-fsa/sherpa-onnx GitHub sürümlerinde de "vits-piper-tr_TR-<ad>-medium.tar.bz2" olarak bulunur.
Ticari kullanıma uygun Türkçe sesler: tr_TR-fahrettin-medium ve tr_TR-fettah-medium (veri seti CC0).
tr_TR-dfki-medium CC BY-NC-SA lisanslıdır, para kazanılan paylaşımlarda kullanılmamalı.
"""
import io
import json
import re
import wave
from pathlib import Path

import numpy as np

from ses_kontrol import sayi_yazi
import seslendirme as gses   # okunur() kurallarını paylaşır

KOK = Path(__file__).resolve().parent.parent
MODEL_KLASORU = KOK / ".ses_modelleri"
VARSAYILAN_SES = "tr_TR-fahrettin-medium"

# Yazıldığı gibi okununca yanlış çıkan marka ve kısaltmalar. Motor ve şanzıman kısaltmaları Türkiye'deki gibi
# Türkçe harf adlarıyla okunur (TCe = te ce e, dCi = de ce i, CVT = ce ve te).
# Kısaltmalar bitişik yazılır: boşluklu yazılınca ('e de ce') ses her harfi ayrı sözcük gibi okuyup arada duruyor.
# Motor ve şanzıman kısaltmaları kancada hiç okunmaz, kisa_video.motor_sozlu bunları 'turbo benzinli', 'otomatik' yapar.
OKUNUS = [
    (r"\bX-?Tronic\b", "ekstronik"), (r"\bTCe\b", "tecee"), (r"\bdCi\b", "decei"), (r"\bBlueHDi\b", "blu hedei"),
    (r"\bHDi\b", "hedei"), (r"\bPureTech\b", "pürtek"), (r"\bHybrid\b", "hibrit"), (r"\bEcoBoost\b", "ekobust"), (r"\bTSI\b", "tesei"), (r"\beTSI\b", "etesei"), (r"\bSOS\b", "esoes"),
    (r"\bTFSI\b", "tefesei"), (r"\bTDI\b", "tedei"), (r"\bDSG\b", "desege"), (r"\bEDC\b", "edece"),
    (r"\bCVT\b", "cevete"), (r"\bEAT(\d)\b", r"eate \1"), (r"\bMultijet\b", "multicet"), (r"\bCRDi\b", "ceerdei"),
    (r"\bPS\b", "beygir"), (r"\bhp\b", "beygir"), (r"\bABS\b", "abese"), (r"\bESP\b", "esepe"),
    (r"\bDPF\b", "partikül filtresi"), (r"\bEGR\b", "egere"), (r"\bAdBlue\b", "adblu"), (r"\bLPG\b", "elpege"),
    (r"\bPCV\b", "peceve"), (r"\bwastegate\b", "veystgeyt"), (r"\bAndroid Auto\b", "Androyd Oto"),
    (r"\bşarj(?=[aeıioöuü])", "şarjj"),   # tek j ile Charon 'şarzın' diyor; ünlüden önce çift j doğru okunuyor
    (r"\bE(\d{2})\b", r"e \1"), (r"\bG(\d{2})\b", r"ge \1"), (r"\bB(\d\d)\b", r"be \1"),   # BMW kasa/motor kodu
]
# Marka ve model adları: tek yer data/video/okunus.json
ADLAR = {k: v for k, v in json.loads((gses.KOK / "data" / "video" / "okunus.json").read_text(encoding="utf-8")).items()
         if not k.startswith("_")}


def bilinmeyen_adlar(ad):
    """Marka/model adında okunuşu sözlükte olmayan sözcükler (sayılar hariç)."""
    return [s for s in re.split(r"[\s/]+", ad) if re.search(r"[^\W\d]", s) and s not in ADLAR]


ONLAR = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]
BIRLER = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]


def _sasi(m):
    """F30 -> 'efotuz': ayrı yazılınca ses 'e fe otuz' diye harf harf okuyor; bitişik tek sözcük akıcı çıkıyor."""
    n = int(m.group(1))
    return "ef" + ONLAR[n // 10] + BIRLER[n % 10]


def _motor_kodu(m):
    """N13 -> 'enonüç': ayrı yazılınca ses kesik okuyor; bitişik tek sözcük akıcı çıkıyor (kullanıcı dinleyip seçti)."""
    n = int(m.group(1))
    return "en" + ONLAR[n // 10] + BIRLER[n % 10]


def okunur(metin):
    m = re.sub(r"\bF(\d{2})\b", _sasi, metin)
    m = re.sub(r"\bN(\d{2})\b", _motor_kodu, m)
    m = re.sub(r"\b([12])\.5\b(?!\d)", lambda x: ("bir" if x.group(1) == "1" else "iki") + " buçuk", m)   # 1.5 dizel -> bir buçuk dizel
    for ad, okunus in ADLAR.items():
        m = re.sub(rf"\b{re.escape(ad)}\b", okunus, m)
    for desen, yerine in OKUNUS:
        m = re.sub(desen, yerine, m, flags=re.IGNORECASE)
    m = re.sub(r"(\d+)'(?=[a-zçğıöşü])", r"\1 ", m)       # Clio 5'te -> Clio 5 te
    m = m.replace("“", "").replace("”", "").replace('"', "")
    return re.sub(r"\d+", lambda x: sayi_yazi(int(x.group())), gses.okunur(m))   # rakamla yazılan sayıyı ses bazen yutuyor


_sesler = {}


def _piper_var():
    try:
        import piper_tts  # noqa: F401
        return True
    except ImportError:
        return False


def _ses(ad):
    if ad not in _sesler:
        from piper_tts import PiperVoice  # noqa: E402  (yalnız seslendirmede gerekir)
        d = MODEL_KLASORU / ad
        if not (d / f"{ad}.onnx").exists():
            raise SystemExit(f"Ses modeli yok: {d}/{ad}.onnx (bkz. scripts/yerel_ses.py başı)")
        _sesler[ad] = PiperVoice.load(str(d / f"{ad}.onnx"), config_path=str(d / f"{ad}.onnx.json"))
    return _sesler[ad]


def _sherpa(ad, hiz, canli, ritim):
    """piper-tts kurulu değilse aynı Piper modeli sherpa-onnx ile çalıştırılır (pip install 'sherpa-onnx<2'; 2.x sürümünde espeak ön yüzü yok).
    Model klasörü: .ses_modelleri/vits-piper-<ad>/ (sherpa-onnx sürümündeki tar.bz2 olduğu gibi açılır; espeak-ng-data içinde)."""
    import sherpa_onnx  # noqa: E402
    anahtar = (ad, hiz, canli, ritim)
    if anahtar not in _sesler:
        d = MODEL_KLASORU / f"vits-piper-{ad}"
        if not (d / f"{ad}.onnx").exists():
            raise SystemExit(f"Ses modeli yok: {d}/{ad}.onnx (bkz. scripts/yerel_ses.py başı)")
        vits = sherpa_onnx.OfflineTtsVitsModelConfig(model=str(d / f"{ad}.onnx"), tokens=str(d / "tokens.txt"),
                                                     data_dir=str(d / "espeak-ng-data"), length_scale=hiz,
                                                     noise_scale=0.667 if canli is None else canli,
                                                     noise_scale_w=0.8 if ritim is None else ritim)
        ayar = sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(vits=vits, num_threads=4))
        _sesler[anahtar] = sherpa_onnx.OfflineTts(ayar)
    return _sesler[anahtar]


def sentezle(metin, ad=VARSAYILAN_SES, hiz=0.92, canli=None, ritim=None):
    """Metni seslendirir; (örnekler float32 -1..1, örnekleme hızı) döndürür. hiz < 1 daha hızlı konuşur (length_scale).
    canli (noise_scale, model varsayılanı 0.667) ve ritim (noise_w, 0.8) büyüdükçe tonlama daha değişken, daha az düz olur.
    piper-tts yoksa sherpa-onnx kullanılır (aynı model, aynı ses)."""
    if _piper_var():
        from piper_tts import SynthesisConfig  # noqa: E402
        v = _ses(ad)
        tampon = io.BytesIO()
        with wave.open(tampon, "wb") as w:
            v.synthesize_wav(okunur(metin), w, syn_config=SynthesisConfig(length_scale=hiz, noise_scale=canli, noise_w_scale=ritim))
        tampon.seek(0)
        with wave.open(tampon) as w:
            hz = w.getframerate()
            veri = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    else:
        ses = _sherpa(ad, hiz, canli, ritim).generate(okunur(metin), sid=0, speed=1.0)
        veri, hz = np.asarray(ses.samples, dtype=np.float32), ses.sample_rate
    # baştaki ve sondaki sessizliği kırp (sahne zamanlaması sese göre kurulur)
    esik = 0.01
    dolu = np.nonzero(np.abs(veri) > esik)[0]
    if len(dolu):
        veri = veri[max(0, dolu[0] - int(0.03 * hz)): dolu[-1] + int(0.08 * hz)]
    return veri, hz


def yaz(ornekler, hz, yol):
    s = np.clip(ornekler * 32767, -32768, 32767).astype(np.int16)
    with wave.open(str(yol), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(hz)
        w.writeframes(s.tobytes())
