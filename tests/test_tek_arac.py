"""Tek araç videosu: tanımların veritabanına bağlılığı, işaretler, etiket sınırı ve fotoğraf atfı"""
import json
import sys
import unittest
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK / "scripts"))
import ikilem  # noqa: E402
import tek_arac  # noqa: E402
import vurgu  # noqa: E402


class TekArac(unittest.TestCase):
    def test_tanimlar(self):
        belge = (KOK / "data" / "video_foto" / "tek" / "BENIOKU.md").read_text(encoding="utf-8")
        for ad, d in json.loads((KOK / "data" / "video" / "tek.json").read_text(encoding="utf-8")).items():
            if ad.startswith("_"):
                continue
            self.assertEqual(len(d["cumleler"]), len(d["sorunlar"]) + 2, ad)
            self.assertLessEqual(len(d["hashtag"]) + 1, 5, ad)
            self.assertTrue(0 < len(", ".join(d["youtube_etiket"])) <= 500, "YouTube etiket alanı en çok 500 karakter")
            self.assertTrue(d["atif"], "görselin sahibi yazılır")
            if not d.get("foto_git_disi"):   # açık lisansı olmayan görsel depoya konmaz
                self.assertIn("CC", " ".join(d["atif"]), "fotoğraf atfı lisans gereği zorunlu")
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
                im = [m for z in c for m in z[2] if m not in vurgu.ISARETLER]
                self.assertEqual(q["durumlar"][0]["an"], "bas")
                self.assertEqual([e["an"] for e in q["durumlar"][1:]], im, q["baslik"])

    def test_kisaltma_seslendirilmez(self):
        for ad, d in json.loads((KOK / "data" / "video" / "tek.json").read_text(encoding="utf-8")).items():
            if not ad.startswith("_") and not d.get("kisaltma_onayli"):
                self.assertEqual(tek_arac.kisaltmalar(d), [], ad)
        self.assertEqual(tek_arac.kisaltmalar({"cumleler": ["{1.6|Bir altı} {TDI'da|TDI'da,} {Mk3|emkaüç} alacaksanız"]}), ["TDI'da,", "emkaüç"])

    def test_metin(self):
        d = json.loads((KOK / "data" / "video" / "tek.json").read_text(encoding="utf-8"))["golf-8-1-5-etsi"]
        for q in d["sorunlar"]:
            km, q["risk"], q["kaynak"] = tek_arac.kayit(d["marka"], q["kayit"])
            q["km"] = ikilem.kisa_km(km) if km else ""
        m = tek_arac.metin(d)
        self.assertIn("48V hibrit sistemi: 20–80 bin km, yüksek risk, 4 bağımsız kaynak", m)
        self.assertIn("SOS acil çağrı hatası: orta risk, 5 bağımsız kaynak", m)
        self.assertEqual(m.count("CC BY-SA 4.0"), 2)


class KaynakSayisi(unittest.TestCase):
    def test_com_tr(self):
        s = {"sorun_adi": "x", "risk_seviyesi": "Orta", "kaynaklar": ["https://a.com.tr/1", "https://www.b.com.tr/2", "https://b.com.tr/3"]}
        self.assertEqual(ikilem.ozet(s)[2], 2, "com.tr altındaki farklı siteler ayrı sayılır")


class Vurgu(unittest.TestCase):
    def test_kgm(self):
        import ses_kontrol as sk
        import yerel_ses as ys
        self.assertEqual(ys.okunur("KGM Torres"), "Ka-ge-me Tores")
        self.assertEqual(sk.kusurlar("Ka-ge-me Tores", "kgm tores", [], ["Ka-ge-me"], [("kgm", .22)]), [])
        self.assertTrue(sk.kusurlar("Ka-ge-me Tores", "kegeme tores", [], ["Ka-ge-me"]))

    def test_isaretler_zamanlara_karismaz(self):
        s = ikilem.bol("önce [nokta][vurgu]beş konuya")
        self.assertEqual(s[1], ("beş", "beş", ["nokta", "vurgu"]))
        d = json.loads((KOK / "data" / "video" / "tek.json").read_text(encoding="utf-8"))["torres-evx"]
        self.assertEqual(len(d["okuma"]), len(d["cumleler"]))
        for c in d["cumleler"]:
            self.assertTrue(any("vurgu" in q[2] for q in ikilem.bol(c)), c)


if __name__ == "__main__":
    unittest.main()
