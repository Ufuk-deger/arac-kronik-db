"""Vurucu Reels şablonu: Türkçe büyük harf, BMW F30 N13 seçimi, ikon ve okunuş kuralları."""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import kisa_video as kv  # noqa: E402
import vurucu_video as vv  # noqa: E402
import yerel_ses as ys  # noqa: E402


def test_turkce_buyuk_harf():
    assert vv.buyuk("Sanayiye uğramak istemiyorsan") == "SANAYİYE UĞRAMAK İSTEMİYORSAN"
    assert vv.buyuk("Bu BMW'yi alma") == "BU BMW'Yİ ALMA"
    assert vv.buyuk("kızak") == "KIZAK"


def test_f30_n13_secimi_ve_ikonlar():
    g = kv.gruplar()["bmw/3-serisi-2012-2019"]
    mi = next(i for i, m in enumerate(g["motorlar"]) if "N13" in m["arac"]["motor"])
    metinler = json.loads(kv.METIN_DOSYASI.read_text(encoding="utf-8"))
    sec = kv.secim(g, mi, 5, [], 2, ["Triger", "Yağ eksiltme", "Külbütör", "Genleşme", "Tahrik"])
    assert len(sec) == 5 and all(c["kaynak"] >= 2 for c in sec)
    assert [kv.ikon_sec(c, g, metinler) for c in sec] == ["zincir", "damla", "damla", "sicaklik", "uyari"]


def test_bmw_kod_okunusu():
    assert ys.okunur("F30 kasa, N13 motor") == "efotuz kasa, enonüç motor"


def test_cagri_sabitleri():
    assert kv.CAGRI_PAYLAS.startswith("Kaydet,") and "arkadaşına gönder" in kv.CAGRI_PAYLAS


def load_tests(loader, tests, pattern):
    """Buradaki testler düz işlev; unittest'in de görmesi için sarılır."""
    return unittest.TestSuite(unittest.FunctionTestCase(f) for ad, f in list(globals().items()) if ad.startswith("test_"))
