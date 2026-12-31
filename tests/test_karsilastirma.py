"""Karşılaştırma videosu: kaynak kuralı, öndeki araç, cümle işaretleri, kanal adı ve görsel kaydı"""
import json
import re
import sys
import unittest
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK / "scripts"))
import ikilem as ik  # noqa: E402
import karsilastirma as kr  # noqa: E402

TUM = {k: v for k, v in json.loads((KOK / "data" / "video" / "karsilastirma.json").read_text(encoding="utf-8")).items() if not k.startswith("_")}
ISARET = {"boyut": {"1", "2", "u", "a"}, "ses": {"1", "1b", "2", "2b", "e"}, "malzeme": {"i", "p"}}   # sahnenin beklediği işaretler


class Karsilastirma(unittest.TestCase):
    def test_denetle(self):
        k = ["https://a.com/1", "https://b.com/1"]
        b = {"baslik": "x", "tur": "gercek", "fabrika": [523, 462], "deger": [375, 295], "fark": ["%28 az", "%36 az"], "onde": 0, "olcek": 560, "kaynaklar": [k, k]}
        kr.denetle(b)
        for bozuk in ({"onde": 1}, {"olcek": 300}, {"kaynaklar": [k, ["https://a.com/1", "https://a.com/2"]]}, {"fark": ["%28 az", "%30 az"]}, {"basabas": True, "onde": None}):
            with self.assertRaises(SystemExit):
                kr.denetle({**b, **bozuk})

    def test_tanimlar(self):
        for ad, d in TUM.items():
            self.assertEqual(len(d["cumleler"]), len(d["bolumler"]) + 3, ad)   # açılış, sorun videoları, kapanış
            self.assertEqual(len(d["okuma"]), len(d["cumleler"]))
            for b, c in zip(d["bolumler"], d["cumleler"][1:-2]):
                kr.denetle(b)
                im = {m for q in ik.bol(c) for m in q[2] if m not in ("vurgu", "yavas", "g")}
                self.assertEqual(im, ISARET.get(b["tur"], {"1", "1b", "2", "2b"}), c)
                if b["tur"] in ("valiz", "ses", "yol", "gercek"):
                    self.assertEqual([str(x) for x in b["deger"]], b["yaz"])
                    for x in b["yaz"]:   # ekrandaki, seslendirilen, tablodaki ve paylaşım metnindeki rakam aynı
                        self.assertIn(x, " ".join(q[0] for q in ik.bol(c)))
                        self.assertIn(x, b["liste"])
                        self.assertIn(x, json.dumps(b["tablo"][0]))
                if b["tur"] == "boyut":
                    for (x, y), f in zip(b["deger"], b["fark"]):
                        self.assertEqual(f, f"+{round(100 * abs(x - y))} cm")
                    for cift, yazi in zip(b["deger"], b["yaz"]):   # metre -> santim çevrimi
                        self.assertEqual([str(int(1000 * x + 5.001) // 10) for x in cift], yazi)
                        for x in yazi:
                            self.assertIn(f"{x} cm", b["liste"])
                            self.assertIn(f"{x} cm", json.dumps(b["tablo"]))
            self.assertLessEqual(len(d["hashtag"]) + 1, 5, "YouTube metnindeki #shorts ile birlikte en çok 5")
            self.assertNotIn("dur", [q[0].lower().strip(".,!?") for c in d["cumleler"] for q in ik.bol(c)])
            belge = (KOK / "data" / "video_foto" / "tek" / "BENIOKU.md").read_text(encoding="utf-8")
            for f in d["foto"]:
                self.assertIn(f"`{Path(f).name}`", belge)
            yazi = kr.metin(d)
            self.assertIn("sorun videolarını da kanalımızda", yazi)
            for kanal in ("sekizsilindir", "sekiz silindir", "otomobil günlüklerim", "etem sayın", "auto bild", "dominiccars", "carwow"):
                self.assertNotIn(kanal, (yazi + json.dumps({k: v for k, v in d.items() if k != "bolumler"}, ensure_ascii=False)).lower())
            self.assertIsNone(re.search(r"https?://", yazi))


if __name__ == "__main__":
    unittest.main()
