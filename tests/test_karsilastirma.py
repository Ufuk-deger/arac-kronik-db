"""Karşılaştırma videosu: kaynak kuralı, öndeki araç, cümle işaretleri, kanal adı ve görsel kaydı"""
import json
import sys
import unittest
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK / "scripts"))
import ikilem as ik  # noqa: E402
import karsilastirma as kr  # noqa: E402

TUM = {k: v for k, v in json.loads((KOK / "data" / "video" / "karsilastirma.json").read_text(encoding="utf-8")).items() if not k.startswith("_")}


class Karsilastirma(unittest.TestCase):
    def test_denetle(self):
        b = {"baslik": "x", "deger": [20, 22], "az_iyi": True, "onde": 0, "olcek": 25, "kaynaklar": ["https://a.com/1", "https://b.com/1"]}
        kr.denetle(b)
        for bozuk in ({"onde": 1}, {"olcek": 21}, {"kaynaklar": ["https://a.com/1", "https://a.com/2"]}, {"az_iyi": False}):
            with self.assertRaises(SystemExit):
                kr.denetle({**b, **bozuk})

    def test_tanimlar(self):
        for ad, d in TUM.items():
            for b in d["bolumler"]:
                kr.denetle(b)
                self.assertEqual(len(b["ozet"]), 2)
                for m in b["ozet"] if "deger" in b else []:   # metindeki satır ekrandaki rakamla aynı
                    self.assertIn(m, b["liste"])
            self.assertEqual(len(d["cumleler"]), len(d["bolumler"]) + 2, ad)
            for c in d["cumleler"][1:-1]:
                self.assertEqual([m for q in ik.bol(c) for m in q[2] if m not in ("vurgu", "yavas")], ["1", "1b", "2", "2b"], c)
            self.assertLessEqual(len(d["hashtag"]) + 1, 5, "YouTube metnindeki #shorts ile birlikte en çok 5")
            self.assertNotIn("dur", [q[0].lower().strip(".,!?") for c in d["cumleler"] for q in ik.bol(c)])
            belge = (KOK / "data" / "video_foto" / "tek" / "BENIOKU.md").read_text(encoding="utf-8")
            for f in d["foto"]:
                self.assertIn(f"`{Path(f).name}`", belge)
            yazi = kr.metin(d)
            for kanal in ("sekizsilindir", "sekiz silindir", "otomobil günlüklerim", "etem sayın"):
                self.assertNotIn(kanal, (yazi + json.dumps({k: v for k, v in d.items() if k != "bolumler"}, ensure_ascii=False)).lower())


if __name__ == "__main__":
    unittest.main()
