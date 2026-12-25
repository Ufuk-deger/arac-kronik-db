"""Tek araç videosu: tanımların veritabanına bağlılığı, işaretler, etiket sınırı ve fotoğraf atfı"""
import json
import sys
import unittest
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK / "scripts"))
import ikilem  # noqa: E402
import tek_arac  # noqa: E402


class TekArac(unittest.TestCase):
    def test_tanimlar(self):
        belge = (KOK / "data" / "video_foto" / "tek" / "BENIOKU.md").read_text(encoding="utf-8")
        for ad, d in json.loads((KOK / "data" / "video" / "tek.json").read_text(encoding="utf-8")).items():
            if ad.startswith("_"):
                continue
            self.assertEqual(len(d["cumleler"]), len(d["sorunlar"]) + 2, ad)
            self.assertLessEqual(len(d["hashtag"]) + 1, 5, ad)
            self.assertTrue(0 < len(", ".join(d["youtube_etiket"])) <= 500, "YouTube etiket alanı en çok 500 karakter")
            self.assertTrue(d["atif"], "fotoğraf atfı lisans gereği zorunlu")
            self.assertTrue((KOK / "data" / "video_foto" / d["foto"]).exists())
            self.assertIn(f"`{Path(d['foto']).name}`", belge)
            sozler = [ikilem.bol(c) for c in d["cumleler"]]
            self.assertIn("nokta", [m for q in sozler[0] for m in q[2]])
            self.assertNotIn("dur", [q[0].lower().strip(".,!?:;") for c in sozler for q in c])
            for q, c in zip(d["sorunlar"], sozler[1:-1]):
                km, risk, n = tek_arac.kayit(d["marka"], q["kayit"])
                self.assertGreaterEqual(n, 2, q["baslik"])
                self.assertIn(risk, ("Düşük", "Orta", "Yüksek"))
                if km:
                    ikilem.kisa_km(km)
                im = [m for z in c for m in z[2]]
                self.assertEqual(q["durumlar"][0]["an"], "bas")
                self.assertEqual([e["an"] for e in q["durumlar"][1:]], im, q["baslik"])

    def test_metin(self):
        d = json.loads((KOK / "data" / "video" / "tek.json").read_text(encoding="utf-8"))["golf-8-1-5-etsi"]
        for q in d["sorunlar"]:
            km, q["risk"], q["kaynak"] = tek_arac.kayit(d["marka"], q["kayit"])
            q["km"] = ikilem.kisa_km(km) if km else ""
        m = tek_arac.metin(d)
        self.assertIn("48V hibrit sistemi: 20–80 bin km, yüksek risk, 4 bağımsız kaynak", m)
        self.assertIn("SOS acil çağrı hatası: orta risk, 5 bağımsız kaynak", m)
        self.assertEqual(m.count("CC BY-SA 4.0"), 2)


if __name__ == "__main__":
    unittest.main()
