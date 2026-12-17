"""Kısa video (araç + motor): motor adı kısaltma, sorun seçimi, kısa metinler ve okunuş kuralları. Ses ve görüntü üretmez."""
import json
import sys
import unittest
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK / "scripts"))
import kisa_video as kv  # noqa: E402
import yerel_ses as ys  # noqa: E402


class KisaVideo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.gs = kv.gruplar()
        cls.metinler = json.loads(kv.METIN_DOSYASI.read_text(encoding="utf-8"))

    def test_motor_kisa(self):
        self.assertEqual(kv.motor_kisa("1.0 TCe 90/100 (H4Dt)"), "1.0 TCe")
        self.assertEqual(kv.motor_kisa("1.3 TCe 130 (H5Ht, EDC)"), "1.3 TCe EDC")
        self.assertEqual(kv.motor_kisa("2.0 Turbo 200 / 280 (ZF 8HP)"), "2.0 Turbo")

    def test_secim_tekrarsiz_ve_vurgulu(self):
        g = self.gs["renault/clio-5-2019-gunumuz"]
        mi = next(i for i, m in enumerate(g["motorlar"]) if m["arac"]["motor"].startswith("1.0 TCe"))
        sec = kv.secim(g, mi, 3, ["X-Tronic", "CVT"])
        adlar = [c["s"]["sorun_adi"] for c in sec]
        self.assertEqual(len(adlar), 3)
        self.assertTrue(all(kv.kaynak_say(c) >= 2 for c in sec))            # tek kaynaklı sorun videoya girmez
        self.assertEqual(len(kv.secim(g, mi, 3, [], min_kaynak=1)), 3)

    def test_her_motorda_secim_var(self):
        for g in self.gs.values():
            for mi in range(len(g["motorlar"])):
                sec = kv.secim(g, mi, 3, [])
                self.assertLessEqual(len(sec), 3)
                for c in sec:
                    b, s, ses = kv.kisa_metin(c, g, self.metinler)
                    self.assertTrue(b and s and ses)

    def test_kisa_metin_anahtarlari_veride_var(self):
        adlar = {kv.su.kisalt(s["sorun_adi"]) for g in self.gs.values() for c in g["kartlar"] for s in [c["s"]]}
        for k in self.metinler:
            if not k.startswith("_"):
                self.assertIn(k.split("@")[0], adlar, k)

    def test_okunus(self):
        self.assertEqual(ys.okunur("Clio 5 1.0 TCe X-Tronic"), "Klio 5 bir nokta sıfır te ce e eks tronik")
        self.assertIn("Karonikte", ys.okunur("Caronic'te"))


if __name__ == "__main__":
    unittest.main()


class ZenginSablonTest(unittest.TestCase):
    def test_kod_okunuslari(self):
        """Kullanıcının dinleyip seçtiği okunuşlar: kodlar harf harf değil, tek sözcük okunur."""
        self.assertEqual(ys.okunur("BMW F30"), "Bemve efotuz")
        self.assertEqual(ys.okunur("N13 motor"), "enonüç motor")
        self.assertEqual(ys.okunur("1.0 TCe"), "bir nokta sıfır te ce e")

    def test_ikon_turu(self):
        import video_ogeler as vo
        self.assertEqual(vo.ikon_turu({"sorun_adi": "Turbodan cızırtı sesi (wastegate)"}), "turbo")
        self.assertEqual(vo.ikon_turu({"sorun_adi": "X-Tronic şanzıman vuruntusu"}), "vites")
        self.assertEqual(vo.ikon_turu({"sorun_adi": "Klima soğutmuyor"}), "klima")
        self.assertEqual(vo.ikon_turu({"sorun_adi": "Kapı kolu kırılması"}), "anahtar")

    def test_sayac(self):
        import video_ogeler as vo
        self.assertEqual(vo.sayac_metni((20000, 80000), 1), "20.000 – 80.000 km")

    def test_kelime_zamanlari(self):
        p = {"ses": "Birincisi, turbodan cızırtı sesi.", "ses_bas": 1.0, "sure": 2.0}
        z = kv.kelime_zamanlari(p)
        self.assertEqual([s for s, _, _ in z], p["ses"].split())
        self.assertAlmostEqual(z[0][1], 1.0)
        self.assertLessEqual(z[-1][2], 3.0 + 1e-6)
        self.assertTrue(all(a < b for _, a, b in z))

    def test_muzik_lisanssiz_ve_sure(self):
        import video_muzik as vm
        m = vm.muzik(3.0)
        self.assertGreaterEqual(len(m), int(3.0 * vm.HZ))
        self.assertLessEqual(float(abs(m).max()), 1.0 + 1e-6)
