"""Kısa video (araç + motor): motor adı kısaltma, sorun seçimi, kısa metinler ve okunuş kuralları. Ses ve görüntü üretmez."""
import json
import sys
import tempfile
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

    def test_kadro_kayitlari_eksiksiz(self):
        """Kadrodaki her video: sayfa, motorlar ve sorunlar bulunur, model adlarının okunuşu bilinir, açılış kuralları tutar."""
        kadrolar = json.loads(kv.KADRO_DOSYASI.read_text(encoding="utf-8"))
        ayar = json.loads(kv.su.AYAR_DOSYASI.read_text(encoding="utf-8"))
        for ad, k in kadrolar.items():
            if ad.startswith("_"):
                continue
            with self.subTest(ad):
                g = self.gs[k["yol"]]
                mi = [i for i, m in enumerate(g["motorlar"]) if any(x.lower() in m["arac"]["motor"].lower() for x in k["motorlar"])]
                self.assertEqual(len(mi), len(k["motorlar"]))
                sec = kv.secim(g, mi, 3, [], 2, k["sorunlar"])                 # kaynağı yetmeyen sorunda durur
                self.assertEqual(ys.bilinmeyen_adlar(k["model"]), [])
                sen = kv.senaryo(g, g["motorlar"][mi[0]], sec, self.metinler, ayar, [], k)
                self.assertNotRegex(sen["parcalar"][0]["ses"].lower(), r"\bdur\b")
                self.assertEqual([p["no"] for p in sen["parcalar"] if p["tur"] == "sorun"], list(range(1, len(sec) + 1)))
                metin = kv.paylasim_metni(g, sen, sec, self.metinler, ayar, k["hashtag"], k.get("ek"))
                self.assertTrue(all(s.count("#") <= 5 for s in metin.splitlines()))
                self.assertIn(k.get("ek", ""), metin)

    def test_secim_tekrarsiz_ve_vurgulu(self):
        g = self.gs["renault/clio-5-2019-gunumuz"]
        mi = next(i for i, m in enumerate(g["motorlar"]) if m["arac"]["motor"].startswith("1.0 TCe"))
        sec = kv.secim(g, mi, 3, ["X-Tronic", "CVT"])
        adlar = [c["s"]["sorun_adi"] for c in sec]
        self.assertEqual(len(adlar), 3)
        self.assertTrue(all(kv.kaynak_say(c) >= 2 for c in sec))            # tek kaynaklı sorun videoya girmez
        self.assertEqual(len(kv.secim(g, mi, 3, [], min_kaynak=1)), 3)

    def test_once_motor_sorunlari(self):
        """Kullanıcı kuralı: motor sorunu varsa video onunla açılır, şanzımandan en çok bir sorun girer."""
        for g in self.gs.values():
            for mi in range(len(g["motorlar"])):
                aday = {c["s"]["sorun_adi"] for c in g["kartlar"] if kv.sorun_turu(c) == "motor" and kv.kaynak_say(c) >= 2
                        and ("genel" in c["etiketler"] or f"m{mi}" in c["etiketler"])}
                tur = [kv.sorun_turu(c) for c in kv.secim(g, mi, 3, [])]
                self.assertLessEqual(tur.count("sanziman"), 1)
                self.assertEqual(tur, sorted(tur, key=lambda x: x != "motor"))
                if aday:
                    self.assertEqual(tur[0], "motor", (g["yol"], tur))
        g = self.gs["dacia/duster-2018-2024"]
        mi = next(i for i, m in enumerate(g["motorlar"]) if "1.3 TCe" in m["arac"]["motor"])
        self.assertTrue(any("termostat" in c["s"]["sorun_adi"].lower() for c in kv.secim(g, mi, 3, [])))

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



class AkisTemaTest(unittest.TestCase):
    def test_soruna_uygun_parca(self):
        import akis_tema as at
        for baslik, ikon, parca in [("Yağ tüketimi", "damla", "yag"), ("Kabine su giriyor", "anahtar", "su"), ("Yağ banyolu triger kayışı", "zincir", "zincir"),
                                    ("Vites sesi ve silkeleme", "titresim", "vites"), ("Sıfırda boya farkı", "anahtar", "boya"), ("Kapı kilidi ve sensör arızası", "uyari", "kapi")]:
            self.assertEqual(at.parca_sec({"baslik": baslik, "ikon": ikon}), parca, baslik)

    def test_cumle_baslari(self):
        import akis_tema as at
        p = {"kelimeler": [("Birincisi,", 5.3, 5.6), ("kaçak.", 6, 6.3), ("Su", 8, 8.3), ("azalır.", 9, 9.3)]}
        self.assertEqual(at.cumle_baslari(p), [5.3, 8])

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
        self.assertEqual(ys.okunur("Togg'un T10X modelini"), "Togun teoniks modelini")
        self.assertEqual(ys.okunur("şarjın başlamaması, şarj cihazı"), "şarjjın başlamaması, şarj cihazı")

    def test_kodda_ayri_harf_adi_yok(self):
        """'te on iks' gibi boşluklu harf adı sesi hece hece okutur; kodlar bitişik yazılır. Tek başına harf olan ad (Corsa D) bunun dışında."""
        harf = set("a be ce çe de e ef ge he ı i je ke le me ne o ö pe ku re se şe te u ü ve ye ze iks dabılyu ti ti".split())
        for ad, okunus in ys.ADLAR.items():
            if " " in okunus:
                self.assertFalse(harf & set(okunus.lower().split()), f"{ad}: {okunus}")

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
        self.assertEqual(sk.kusurlar("Bemve efon alacaksan", "ben ve efon alacaksan", [], ["Bemve"]), [])
        self.assertTrue(sk.kusurlar("Bemve efon alacaksan", "be em ve efon alacaksan", [], ["Bemve"]))
        self.assertEqual(sk.sozcukler("2008, 40 bin"), ["iki", "bin", "sekiz", "kırk", "bin"])

    def test_ses_kontrolu_turkce_yazim_farklarini_kabul_eder(self):
        import ses_kontrol as sk
        self.assertEqual(sk.kusurlar("Ford Fokus alacaksan", "fort focus alacaksan", [], ["Ford", "Fokus"]), [])
        self.assertEqual(sk.kusurlar("Togun teoniks modelini", "togun teoniks modelini", [], ["teoniks"]), [])
        self.assertTrue(sk.kusurlar("Togun teoniks modelini", "togun ti ten eks modelini", [], ["teoniks"]))

    def test_ses_kontrolu_hecelenen_sozcugu_yakalar(self):
        """Tanıyıcı 'i-ke-se' okunan 'iks'i düzgün yazıyordu; harf araları ölçülünce yakalanıyor."""
        import ses_kontrol as sk
        aralar = sk.harf_aralari(list("on iks mo"), [.62, .68, .76, .90, 1.06, 1.32, 1.50, 1.56, 1.60])
        self.assertEqual(aralar, [("on", .06), ("iks", .26), ("mo", .04)])
        self.assertEqual(sk.kusurlar("on iks mo", "on iks mo", [], [], aralar), ["'iks' hecelenmiş (harf arası 0.26 sn)"])

    def test_ses_kontrolu_sarj_yerine_sarz_kabul_etmez(self):
        import ses_kontrol as sk
        self.assertTrue(sk.kusurlar("Uyarı şarjda çıkıyor", "uyarı şarzda çıkıyor", []))
        self.assertEqual(sk.kusurlar("Uyarı şarjda çıkıyor", "uyarı şarjda çıkıyor", []), [])

    def test_seslendirme_siniri_asilinca_istek_gonderilmez(self):
        import seslendirme as gses
        with tempfile.TemporaryDirectory() as k:
            sayac = Path(k) / "kullanim.json"
            self.assertEqual(gses.kullanim_ekle(100, sayac, "2026-01"), 100)
            self.assertEqual(gses.kullanim_ekle(50, sayac, "2026-01"), 150)
            self.assertEqual(gses.kullanim_ekle(10, sayac, "2026-02"), 10)   # yeni ay sıfırdan başlar
            with self.assertRaises(SystemExit):
                gses.kullanim_ekle(gses.SINIR, sayac, "2026-01")
            self.assertEqual(json.loads(sayac.read_text(encoding="utf-8"))["2026-01"], 150)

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

    def test_animasyon_sesi_yok(self):
        """Kullanıcı kuralı: çıngırak, tıkırtı, damla gibi ses yok. Fonda 2 kHz üstü enerji yok denecek kadar az, efekt işlevi tanımlı değil."""
        import numpy as np
        import video_muzik as vm
        m = vm.karistir(6.0, [], 1.0)
        g = np.abs(np.fft.rfft(m)) ** 2
        f = np.fft.rfftfreq(len(m), 1 / vm.HZ)
        self.assertLess(g[f > 2000].sum() / g.sum(), 1e-4)
        for ad in ("whoosh", "pop", "tik", "metal", "damla", "tikirti", "darbe"):
            self.assertFalse(hasattr(vm, ad), ad)


if __name__ == "__main__":
    unittest.main()
