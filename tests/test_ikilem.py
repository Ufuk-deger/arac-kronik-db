"""İkilem videosu: metin işaretleri, km kısaltması ve kayıtların kaynak kuralı"""
import json
import sys
import unittest
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK / "scripts"))
import ikilem  # noqa: E402


class Ikilem(unittest.TestCase):
    def test_bol(self):
        self.assertEqual(ikilem.bol("Egea [2b]{20|yirmi} binden [damga]mı?"), [("Egea", "Egea", []), ("20", "yirmi", ["2b"]), ("binden", "binden", []), ("mı?", "mı?", ["damga"])])
        self.assertEqual(ikilem.bol("{1.4'te|bir nokta dörtte},"), [("1.4'te,", "bir nokta dörtte,", [])])

    def test_kisa_km(self):
        self.assertEqual(ikilem.kisa_km("100.000 - 180.000 km"), "100–180 bin km")
        with self.assertRaises(SystemExit):
            ikilem.kisa_km("12.500 - 20.000 km")

    def test_tanimlar(self):
        tum = json.loads((KOK / "data" / "video" / "ikilem.json").read_text(encoding="utf-8"))
        for ad, d in tum.items():
            if ad.startswith("_"):
                continue
            self.assertEqual(len(d["cumleler"]), len(d["bolumler"]) + 2, ad)
            self.assertLessEqual(len(d["hashtag"]) + 1, 5, ad)
            self.assertTrue(d["atif"], "fotoğraf atfı lisans gereği zorunlu")
            belge = (KOK / "data" / "video_foto" / "ikilem" / "BENIOKU.md").read_text(encoding="utf-8")
            for f in d["foto"]:
                self.assertTrue((KOK / "data" / "video_foto" / f).exists(), f)
                self.assertIn(f"`{Path(f).name}`", belge)
            for b in d["bolumler"]:
                for k in b["kayit"]:
                    km, risk, n = ikilem.kayit(k)
                    self.assertGreaterEqual(n, 2)
                    if b["buyuk"] == "km":
                        ikilem.kisa_km(km)
            for c, b in zip(d["cumleler"][1:-1], d["bolumler"]):
                im = [m for q in ikilem.bol(c) for m in q[2]]
                self.assertEqual(im, ["1", "1b", "2", "2b"], ad)
            self.assertNotIn("dur", [q[0].lower().strip(".,!?") for c in d["cumleler"] for q in ikilem.bol(c)])


if __name__ == "__main__":
    unittest.main()
