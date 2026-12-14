"""Yerel (çevrimdışı) Türkçe seslendirme: Piper TTS ile, API anahtarı ve hesap gerektirmez.

Kurulum:  pip install piper-tts
Ses modeli: .ses_modelleri/<ad>/<ad>.onnx ve <ad>.onnx.json (git dışı). Modeller rhasspy/piper-voices'tan gelir;
k2-fsa/sherpa-onnx GitHub sürümlerinde de "vits-piper-tr_TR-<ad>-medium.tar.bz2" olarak bulunur.
Ticari kullanıma uygun Türkçe sesler: tr_TR-fahrettin-medium ve tr_TR-fettah-medium (veri seti CC0).
tr_TR-dfki-medium CC BY-NC-SA lisanslıdır, para kazanılan paylaşımlarda kullanılmamalı.
"""
import io
import re
import wave
from pathlib import Path

import numpy as np

import seslendirme as gses   # okunur() kurallarını paylaşır

KOK = Path(__file__).resolve().parent.parent
MODEL_KLASORU = KOK / ".ses_modelleri"
VARSAYILAN_SES = "tr_TR-fahrettin-medium"

# Yazıldığı gibi okununca yanlış çıkan marka ve kısaltmalar. Motor ve şanzıman kısaltmaları Türkiye'deki gibi
# Türkçe harf adlarıyla okunur (TCe = te ce e, dCi = de ce i, CVT = ce ve te).
OKUNUS = [
    (r"\bX-?Tronic\b", "eks tronik"), (r"\bTCe\b", "te ce e"), (r"\bdCi\b", "de ce i"), (r"\bBlueHDi\b", "blu he de i"),
    (r"\bHDi\b", "he de i"), (r"\bPureTech\b", "pür tek"), (r"\bEcoBoost\b", "eko bust"), (r"\bTSI\b", "te se i"),
    (r"\bTFSI\b", "te fe se i"), (r"\bTDI\b", "te de i"), (r"\bDSG\b", "de se ge"), (r"\bEDC\b", "e de ce"),
    (r"\bCVT\b", "ce ve te"), (r"\bEAT(\d)\b", r"e a te \1"), (r"\bMultijet\b", "multicet"), (r"\bCRDi\b", "ce er de i"),
    (r"\bDIG-T\b", "de i ge te"), (r"\bPS\b", "beygir"), (r"\bhp\b", "beygir"), (r"\bABS\b", "a be se"), (r"\bESP\b", "e se pe"),
    (r"\bDPF\b", "partikül filtresi"), (r"\bEGR\b", "e ge er"), (r"\bAdBlue\b", "ad blu"), (r"\bLPG\b", "el pe ge"),
    (r"\bRenault\b", "Reno"), (r"\bPeugeot\b", "Pejo"), (r"\bCitroën\b|\bCitroen\b", "Sitroen"), (r"\bVolkswagen\b", "Folksvagen"),
    (r"\bHyundai\b", "Hündai"), (r"\bDacia\b", "Daçya"), (r"\bSkoda\b|\bŠkoda\b", "Şkoda"), (r"\bChevrolet\b", "Şevrole"),
    (r"\bMercedes\b", "Mersedes"), (r"\bBMW\b", "be em ve"), (r"\bCaronic\b", "Karonik"), (r"\bClio\b", "Klio"),
    (r"\bwastegate\b", "veyst geyt"), (r"\bturbo\b", "turbo"),
]


def okunur(metin):
    m = metin
    for desen, yerine in OKUNUS:
        m = re.sub(desen, yerine, m, flags=re.IGNORECASE)
    m = re.sub(r"(\d+)'(?=[a-zçğıöşü])", r"\1 ", m)       # Clio 5'te -> Clio 5 te
    m = m.replace("“", "").replace("”", "").replace('"', "")
    return gses.okunur(m)


_sesler = {}


def _ses(ad):
    if ad not in _sesler:
        from piper_tts import PiperVoice  # noqa: E402  (yalnız seslendirmede gerekir)
        d = MODEL_KLASORU / ad
        if not (d / f"{ad}.onnx").exists():
            raise SystemExit(f"Ses modeli yok: {d}/{ad}.onnx (bkz. scripts/yerel_ses.py başı)")
        _sesler[ad] = PiperVoice.load(str(d / f"{ad}.onnx"), config_path=str(d / f"{ad}.onnx.json"))
    return _sesler[ad]


def sentezle(metin, ad=VARSAYILAN_SES, hiz=0.92, canli=None, ritim=None):
    """Metni seslendirir; (örnekler float32 -1..1, örnekleme hızı) döndürür. hiz < 1 daha hızlı konuşur (length_scale).
    canli (noise_scale, model varsayılanı 0.667) ve ritim (noise_w, 0.8) büyüdükçe tonlama daha değişken, daha az düz olur."""
    from piper_tts import SynthesisConfig  # noqa: E402
    v = _ses(ad)
    tampon = io.BytesIO()
    with wave.open(tampon, "wb") as w:
        v.synthesize_wav(okunur(metin), w, syn_config=SynthesisConfig(length_scale=hiz, noise_scale=canli, noise_w_scale=ritim))
    tampon.seek(0)
    with wave.open(tampon) as w:
        hz = w.getframerate()
        veri = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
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
