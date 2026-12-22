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
        self.assertEqual(ys.okunur("Clio 5 1.0 TCe X-Tronic"), "Klio beş bir nokta sıfır tecee ekstronik")
        self.assertIn("Karonikte", ys.okunur("Caronic'te"))


if __name__ == "__main__":
    unittest.main()


class AkisTemaTest(unittest.TestCase):
    def test_soruna_uygun_parca(self):
        import akis_tema as at
        for baslik, ikon, parca in [("Yağ tüketimi", "damla", "yag"), ("Kabine su giriyor", "anahtar", "su"), ("Yağ banyolu triger kayışı", "zincir", "zincir"),
                                    ("Vites sesi ve silkeleme", "titresim", "vites"), ("Sıfırda boya farkı", "anahtar", "boya"), ("Kapı kilidi ve sensör arızası", "uyari", "kapi")]:
            self.assertEqual(at.parca_sec({"baslik": baslik, "ikon": ikon}), parca, baslik)

    def test_sesler_goruntuyle_ayni_zamanda(self):
        import akis_tema as at
        k = lambda *c: [(w, b, b + 0.3) for w, b in c]  # noqa: E731
        sen = {"toplam": 20.0, "parcalar": [
            {"tur": "kanca", "bas": 0, "son": 5, "kelimeler": k(("Duster", 0.1), ("alacaksan,", 1), ("üç", 3), ("soruna", 3.4), ("bak.", 3.8))},
            {"tur": "sorun", "bas": 5, "son": 13, "baslik": "Su pompası kaçağı", "ikon": "sicaklik", "kelimeler": k(("Birincisi,", 5.3), ("kaçak.", 6), ("Su", 8), ("azalır.", 9))},
            {"tur": "son", "bas": 13, "son": 20, "kelimeler": k(("Yaz.", 13.3), ("Caronic'te.", 16))}]}
        self.assertEqual(at.cumle_baslari(sen["parcalar"][1]), [5.3, 8])
        e = at.efektler(sen)
        self.assertTrue(all(0 <= t < sen["toplam"] for t, _ in e))
        self.assertTrue(any(abs(t - at.oturma("tavan")) < 1e-6 for t, _ in e))
        self.assertAlmostEqual(at.oturma("tavan"), at.MONTAJ["bas"] + at.MONTAJ["yay"] + at.MONTAJ["sure"])

    def test_katmanlar_iki_tarafta_ayni(self):
        import akis_tema as at
        import re
        js = (at.TEMA / "araba.js").read_text(encoding="utf-8")
        blok = js[js.index("const KATMAN = {"):js.index("const katmani")]
        self.assertEqual(set(re.findall(r"(\w+): \[\[", blok)) | {"teker"}, set(at.MONTAJ["sira"]))

    def test_arac_govdesi_kapali_ve_parcalari_tamam(self):
        """Çizimden üretilen gövde kapalı ve sahneye uygun boyda olmalı; boya haritasının parçaları animasyonun katmanlarıyla aynı adı taşımalı."""
        import json
        import re
        import akis_tema as at
        import govde_uret as gu
        js = (at.TEMA / "govde.js").read_text(encoding="utf-8")
        kabuk = set(re.findall(r"'(\w+)'", re.search(r"const KABUK = \[(.*?)\]", js)[1]))
        self.assertLessEqual(kabuk, set(at.MONTAJ["sira"]))
        cizimler = (at.TEMA / "cizimler.js").read_text(encoding="utf-8")
        eski, gu.ADIM = gu.ADIM, 0.05   # kaba ızgara: ölçü denetimine yeter, hızlıdır
        try:
            for t in at.GOVDE.glob("*/*.json"):
                g = json.loads(t.read_text(encoding="utf-8"))
                self.assertIn(f"  {g['cizim']}(h, t)", cizimler)
                p, n, u = gu.yuzey(*gu.alan(g))
                en, boy, uzun = p.max(0) - p.min(0)
                self.assertTrue(1.6 < en < 2.35 and 1.2 < boy < 1.9 and 3.5 < uzun < 5, (t.name, en, boy, uzun))
                kenar = {}
                for a, b in ((0, 1), (1, 2), (2, 0)):
                    for x, y in u[:, [a, b]]:
                        k = (min(x, y), max(x, y))
                        kenar[k] = kenar.get(k, 0) + 1
                self.assertTrue(all(s % 2 == 0 for s in kenar.values()), t.name)
        finally:
            gu.ADIM = eski

    def test_her_parca_temada_var(self):
        import akis_tema as at
        kaynak = (at.TEMA / "parcalar.js").read_text(encoding="utf-8")
        yer = kaynak[kaynak.index("export const YER"):]
        for ad in {*at.IKON_PARCA.values(), *(a for a, _ in at.PARCA_DESEN)}:
            self.assertIn(f"{ad}: {{", yer, ad)


class ZenginSablonTest(unittest.TestCase):
    def test_kod_okunuslari(self):
        """Kullanıcının dinleyip seçtiği okunuşlar: kodlar harf harf değil, tek sözcük okunur."""
        self.assertEqual(ys.okunur("BMW F30"), "Bemve efotuz")
        self.assertEqual(ys.okunur("N13 motor"), "enonüç motor")
        self.assertEqual(ys.okunur("1.0 TCe"), "bir nokta sıfır tecee")

    def test_model_adi_okunusu(self):
        self.assertEqual(ys.okunur("Dacia Duster'da"), "Daçya Dastırda")
        self.assertEqual(ys.bilinmeyen_adlar("Dacia Duster"), [])
        self.assertEqual(ys.bilinmeyen_adlar("Hyundai Tucson"), ["Tucson"])

    def test_kancada_kisaltma_okunmaz(self):
        self.assertEqual(kv.kanca_sozu("Dacia", "Duster", "1.3 TCe EDC", "üç"), "1.3 turbo benzinli otomatik Duster alacaksan, önce şu üç soruna bak.")
        self.assertEqual(kv.kanca_sozu("Peugeot", "2008", "1.2 PureTech", "dört"), "1.2 PureTech motorlu Peugeot 2008 alacaksan, önce şu dört soruna bak.")
        self.assertEqual(kv.motor_sozlu("1.6 Multijet II"), "1.6 dizel")
        self.assertEqual(kv.motor_sozlu("1.4 TSI"), "1.4 turbo benzinli")
        self.assertEqual(kv.motor_sozlu("1.5 Dynamic Force"), "1.5 benzinli")

    def test_ses_kontrolu_yanlis_okunusu_yakalar(self):
        import ses_kontrol as sk
        okunus, ad = "otomatik Dastır alacaksan, bak", ["Dastır"]
        self.assertEqual(sk.kusurlar(okunus, "otomatik dastır alacaksan bak", [0.3], ad), [])
        self.assertEqual(sk.kusurlar(okunus, "otomatik daster alacaksan bak", [], ad), ["'dastır' yanlış okunmuş"])
        self.assertTrue(sk.kusurlar(okunus, "otomatik dastır alacaksan bak", [0.3, 0.5], ad))
        self.assertEqual(sk.sozcukler("2008, 40 bin"), ["iki", "bin", "sekiz", "kırk", "bin"])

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
