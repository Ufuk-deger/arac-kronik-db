"""Blender filminin videoya bağlanması (Blender istemez)."""
import copy
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import akis_tema  # noqa: E402
from arac.film_bilgi import ozet  # noqa: E402

VERI = {"toplam": 0.1, "parcalar": [{"tur": "kanca", "bas": 0, "son": 0.1, "cumle": [0]}]}


class FilmTest(unittest.TestCase):
    def setUp(self):
        self.gec = tempfile.TemporaryDirectory()
        self.addCleanup(self.gec.cleanup)
        self.d = Path(self.gec.name) / "model"
        y = mock.patch.object(akis_tema, "FILM", Path(self.gec.name))
        y.start()
        self.addCleanup(y.stop)

    def yaz(self, veri, kareler):
        self.d.mkdir()
        (self.d / "film.json").write_text(json.dumps({"ozet": ozet(veri), "kare": 3}), encoding="utf-8")
        for i in kareler:
            (self.d / f"{i:05d}.png").touch()

    def test_film_yoksa_eski_cizim(self):
        self.assertIsNone(akis_tema.film_bul(VERI, "marka/model"))

    def test_tamam_film_bulunur(self):
        self.yaz(VERI, range(3))
        self.assertEqual(akis_tema.film_bul(VERI, "marka/model"), str(self.d))

    def test_ses_degisirse_durur(self):
        self.yaz(VERI, range(3))
        v = copy.deepcopy(VERI)
        v["parcalar"][0]["son"] = 0.2
        with self.assertRaises(SystemExit):
            akis_tema.film_bul(v, "marka/model")

    def test_eksik_karede_durur(self):
        self.yaz(VERI, (0, 2))
        with mock.patch.dict(os.environ):
            os.environ.pop("FILM_EKSIK", None)
            with self.assertRaises(SystemExit) as h:
                akis_tema.film_bul(VERI, "marka/model")
        self.assertIn("1 kare eksik", str(h.exception))


if __name__ == "__main__":
    unittest.main()
