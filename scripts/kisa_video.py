#!/usr/bin/env python3
"""Reels ve Shorts için araç + motor başına kısa, sesli, dikey video (1080x1920, 30 kare/sn, H.264 + AAC).

Tarayıcı gerektirmez: kareler Pillow ile çizilir, ffmpeg'e akıtılır. Ses yerel Piper TTS (scripts/yerel_ses.py) ya da Google Chirp 3 HD (--ses tr-TR-Chirp3-HD-...) ile üretilir.
Akış: kanca (ilk karede model + motor; araç çizimi sürerek girer, "3 KRONİK SORUN" damgası) -> en önemli 3 sorun
(hareketli ikon, risk göstergesi, km sayacı, bağımsız kaynak sayısı) -> Caronic kapanış kartı ("kaydet" çağrısı).
Seslendirmeyle eşzamanlı karaoke altyazı, yatay kaymalı sahne geçişleri, sentezle üretilmiş lisanssız müzik
(scripts/video_muzik.py; efekt sesi yok). Fotoğraf kullanılmaz; araç, sitedeki kasa tipi çiziminden gelir (scripts/video_ogeler.py).

    python3 scripts/kisa_video.py renault/clio-5-2019-gunumuz --motor "1.0 TCe" --vurgu X-Tronic,CVT
    python3 scripts/kisa_video.py renault/clio-5-2019-gunumuz --hepsi          # modelin her motoru için bir video
    python3 scripts/kisa_video.py renault/clio-5-2019-gunumuz --motor "1.0 TCe" --sessiz   # sesi atla (hızlı önizleme)

Çıktı: videolar/kisa/<marka>/<model>/<motor>.mp4 ve yanında paylaşım metni <motor>.txt (git dışı). --cikti ile klasör seçilir.
Sorunların ekranda ve seste kısa hali data/video/kisa_metinler.json'dan gelir; kayıt yoksa veriden otomatik kısaltılır.
"""
import argparse
import hashlib
import json
import math
import re
import subprocess
import sys
import tempfile
from functools import lru_cache
from pathlib import Path
from urllib.parse import urlparse

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import site_uret as su  # noqa: E402
import video_muzik as vm  # noqa: E402
import video_ogeler as vo  # noqa: E402

KOK = su.KOK
W, H, FPS = 1080, 1920, 30
METIN_DOSYASI = KOK / "data" / "video" / "kisa_metinler.json"
KADRO_DOSYASI = KOK / "data" / "video" / "kadro.json"   # birkaç motoru kapsayan ya da adı, kancası elle yazılan videolar
FONT = KOK / "data" / "fontlar"
CAGRI = "Kaydet, araba bakarken lazım olur"                       # klasik şablonun kapanış çağrısı (varsayılan)
CAGRI_PAYLAS = "Kaydet, bu aracı almayı düşünen arkadaşına gönder"   # paylaşım isteyen çağrı (--cagri ile seçilir)
ETIKET_SINIRI = 5   # açıklamada en fazla bu kadar hashtag (#shorts dahil)
SIRA_SOZU = ["Birincisi", "İkincisi", "Üçüncüsü", "Dördüncüsü", "Beşincisi"]

# renkler (sitenin koyu teması ve video şablonuyla aynı)
ZEMIN, ZEMIN2 = (11, 16, 32), (17, 26, 51)
YAZI, SOLUK, ACIK = (245, 247, 251), (169, 179, 201), (219, 226, 240)
ANA, ANA_ACIK, AMBER = (59, 130, 246), (147, 197, 253), (245, 158, 11)
RISK_RENK = {"Yüksek": (248, 113, 113), "Orta": (251, 191, 36), "Düşük": (52, 211, 153)}
SOL, SAG = 90, 150          # Reels/Shorts arayüzü için sağda geniş pay; üst %12 ve alt %22 boş kalır


# ---------------------------------------------------------------- yazı

class Yazi:
    """Sitenin yazı tipleri latin ve latin-ext alt kümelerine bölünmüş; Türkçe harfler (ğ, ş, İ) ext dosyasında.
    Metin, karakterin düştüğü alt kümeye göre parçalara ayrılıp yan yana çizilir."""
    LATIN = re.compile(r"[\u0000-ÿıŒœʻʼˆ˚˜ -⁯€™−]")

    def __init__(self, aile, boyut, agirlik):
        self.boyut = boyut
        self.f = {}
        for alt in ("latin", "latin-ext"):
            f = ImageFont.truetype(str(FONT / f"{aile}-{alt}.woff2"), boyut)
            f.set_variation_by_axes([agirlik])
            self.f[alt] = f

    def parcalar(self, metin):
        out, cur, alt = [], "", None
        for ch in metin:
            a = "latin" if self.LATIN.match(ch) else "latin-ext"
            if a != alt and cur:
                out.append((alt, cur)); cur = ""
            alt = a; cur += ch
        if cur:
            out.append((alt, cur))
        return out

    def genislik(self, metin):
        return sum(self.f[a].getlength(p) for a, p in self.parcalar(metin))

    def ciz(self, d, x, y, metin, renk, aralik=0, kenar=0, kenar_renk=None):
        """y: taban çizgisi. kenar: yazı çevresine çizgi kalınlığı (altyazı için)."""
        ek = {"stroke_width": kenar, "stroke_fill": kenar_renk} if kenar else {}
        for a, p in self.parcalar(metin):
            if aralik:
                for ch in p:
                    d.text((x, y), ch, font=self.f[a], fill=renk, anchor="ls", **ek)
                    x += self.f[a].getlength(ch) + aralik
            else:
                d.text((x, y), p, font=self.f[a], fill=renk, anchor="ls", **ek)
                x += self.f[a].getlength(p)
        return x

    def sar(self, metin, en):
        satirlar, cur = [], ""
        for k in metin.split():
            aday = (cur + " " + k).strip()
            if cur and self.genislik(aday) > en:
                satirlar.append(cur); cur = k
            else:
                cur = aday
        if cur:
            satirlar.append(cur)
        return satirlar


def katman(en, boy):
    return Image.new("RGBA", (en, boy), (0, 0, 0, 0))


def yazi_katmani(y, metin, renk, en=W - SOL - SAG, satir_ara=1.12, aralik=0):
    satirlar = y.sar(metin, en)
    boy = int(y.boyut * satir_ara * len(satirlar) + y.boyut * 0.35)
    k = katman(en + 40, boy)
    d = ImageDraw.Draw(k)
    for i, s in enumerate(satirlar):
        y.ciz(d, 0, int(y.boyut * (0.95 + i * satir_ara)), s, renk, aralik)
    return k


def hap(y, metin, on, arka, pad=(28, 14), r=None):
    en = int(y.genislik(metin)) + 2 * pad[0]
    boy = int(y.boyut * 1.2) + 2 * pad[1]
    k = katman(en, boy)
    d = ImageDraw.Draw(k)
    d.rounded_rectangle((0, 0, en - 1, boy - 1), radius=r if r is not None else boy // 2, fill=arka)
    y.ciz(d, pad[0], pad[1] + int(y.boyut * 0.98), metin, on)
    return k


# ---------------------------------------------------------------- zemin

def zemin():
    """Koyu dikey geçiş + iki yumuşak mavi ışık (sitedeki video şablonuyla aynı hava)."""
    y = np.linspace(0, 1, H)[:, None]
    taban = (np.array(ZEMIN2)[None, None, :] * (1 - y[..., None]) + np.array(ZEMIN)[None, None, :] * y[..., None])
    taban = np.repeat(taban, W, axis=1)
    return Image.fromarray(taban.astype(np.uint8), "RGB").convert("RGBA")


def isik(cap, renk, guc):
    k = katman(cap, cap)
    ImageDraw.Draw(k).ellipse((cap * 0.2, cap * 0.2, cap * 0.8, cap * 0.8), fill=renk + (guc,))
    return k.filter(ImageFilter.GaussianBlur(cap * 0.14))


# ---------------------------------------------------------------- zamanlama yardımcıları

def kolay(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def saydam(k, a):
    if a >= 0.999:
        return k
    k = k.copy()
    k.putalpha(k.getchannel("A").point(lambda v: int(v * a)))
    return k


# ---------------------------------------------------------------- veri

def gruplar():
    veri = json.loads(su.VARSAYILAN_DOSYA.read_text(encoding="utf-8"))
    gs = su.grupla(su.kayitlari_kur(veri))
    kullanilan, sonuc = set(), {}
    for g in gs:
        yol = f"{su.kisalt(g['marka'])}/{su.kisalt(g['taban'])}-{g['yb']}-{g['ye'] or 'gunumuz'}"
        aday, n = yol, 2
        while aday in kullanilan:
            aday, n = f"{yol}-{n}", n + 1
        kullanilan.add(aday)
        g["yol"], g["yil"] = aday, su.yil_etiketi(g["yb"], g["ye"])
        g["motorlar"], g["kartlar"] = su.kart_listesi(g)
        sonuc[aday] = g
    return sonuc


def motor_kisa(motor):
    """'1.0 TCe 90/100 (H4Dt)' -> '1.0 TCe'; '1.3 TCe 130 (H5Ht, EDC)' -> '1.3 TCe EDC'."""
    ic = re.findall(r"\(([^)]*)\)", motor)
    m = re.sub(r"\s*\([^)]*\)", "", motor)
    m = re.sub(r"(\s+\d+(?:\s*/\s*\d+)*)+(\s+(PS|HP|hp|kW))?\s*$", "", m).strip()
    sanz = [p.strip() for i in ic for p in i.split(",") if p.strip() in ("EDC", "DSG", "EAT6", "EAT8", "CVT", "X-Tronic", "Xtronic", "DCT", "AT", "Powershift")]
    return (m + (" " + sanz[0] if sanz else "")).strip()


# Seste motor kısaltması okunmaz (takılıyor, dinleyene de bir şey söylemiyor); ekranda tam adı yazar.
DIZEL = r"BlueHDi|e-HDi|HDi|TDCi|CDTI|CRDi|dCi|TDI|CDI|D-4D|Multijet|EcoBlue|i-DTEC|JTDm|BlueTEC|dizel"
TURBO = r"T-GDI|TFSI|eTSI|TSI|TCe|THP|EcoBoost|DIG-T|turbo benzinli|turbo benzin"
BENZIN = r"MPI|FSI|GDI|i-VTEC|VTEC|Ti-VCT|VVT-i|VTi|Dynamic Force|benzinli|benzin"
OTOMATIK = r"EDC|DSG|EAT\d|CVT|X-?Tronic|\d?DCT|Powershift|Otomatik|AT"


def motor_sozlu(mk):
    """'1.3 TCe EDC' -> '1.3 turbo benzinli otomatik'; '1.5 dCi' -> '1.5 dizel'; '1.2 PureTech Hybrid' -> '1.2 PureTech hibrit'."""
    m = re.sub(r"\bII\b", "", mk)
    for desen, yerine in ((DIZEL, "dizel"), (TURBO, "turbo benzinli"), (BENZIN, "benzinli"), (OTOMATIK, "otomatik"), ("Hybrid", "hibrit")):
        m = re.sub(rf"(?<![\w-])(?:{desen})(?![\w-])", yerine, m, flags=re.IGNORECASE) if yerine != "benzinli" or "benzinli" not in m else m
    return re.sub(r"\b(\w+)( \1\b)+", r"\1", " ".join(m.split()))


def kanca_sozu(marka, model, motor, sayi):
    """'1.3 turbo benzinli otomatik Duster alacaksan, önce şu üç soruna bak.' Yalnız sayı olan model markayla söylenir."""
    m, ad = motor_sozlu(motor), f"{marka} {model}" if re.fullmatch(r"[\d ]+", model) else model
    bag = "" if m.split()[-1] in ("dizel", "benzinli", "otomatik", "hibrit") else " motorlu"
    return f"{m}{bag} {ad} alacaksan, önce şu {sayi} soruna bak."


DURAK = {"ve", "ya", "da", "de", "ile", "ya da", "arızası", "sorunu", "sesi", "olması", "yüksek", "düşük"}


def kelimeler(metin):
    return {k for k in re.findall(r"[a-zçğıöşü]+", metin.lower().replace("İ", "i")) if len(k) >= 4 and k not in DURAK}


def kaynak_say(c):
    """Bağımsız kaynak sayısı: farklı alan adları (aynı sitenin iki sayfası tek sayılır)."""
    return len({urlparse(u).netloc.lower().removeprefix("www.") for u in c["s"].get("kaynaklar") or []})


SANZIMAN = r"şanzıman|vites|kavrama|mekatronik|debriyaj|volan|\bdsg\b|\bedc\b|\bcvt\b"
MOTOR = (r"motor|triger|zincir|turbo|termostat|su pompası|devirdaim|soğutma suyu|hararet|enjekt|enjeksiyon|yağ (?:tüket|yak|eksil|kaça|sız|pompa|filtre|soğut|emme|basınc)|"
         r"yağ eks|yakıt pompası|radyatör|külbütör|pcv|egr|dpf|partikül|buji|bobin|segman|piston|supap|karbon|emme manifold|eksantrik|vanos|genleşme|tekle|"
         r"tahrik|çekiş sistemi|batarya|şarj|invert")


def sorun_turu(c):
    """'motor' (elektriklide tahrik, batarya, şarj da), 'sanziman' ya da 'diger'. Ortak sorun ailesinin türü varsa o geçerlidir."""
    tur = (c.get("aile") or {}).get("tur")
    if tur in ("motor", "sanziman"):
        return tur
    ad = c["s"]["sorun_adi"].replace("I", "ı").replace("İ", "i").lower()
    return "sanziman" if re.search(SANZIMAN, ad) else "motor" if re.search(MOTOR, ad) and not re.search(r"(?:cam|silecek|far|koltuk|klima|bagaj\w*|ayna|kilit) motor|cam kriko|cam tavan|kablosuz şarj|motor sesi|göstergesi yok", ad) else "diger"


def secim(g, mi, adet, vurgu, min_kaynak=2, adlar=None):
    """Videoya girecek sorunlar. mi: motorun sırası ya da (birkaç motorlu videoda) sıraların listesi. Yalnız en az min_kaynak bağımsız kaynağı olanlar seçilir; motor sorunları önce gelir.
    adlar verilirse (sorun adından parçalar) seçim o sırayla elle yapılır; kaynak kuralı yine geçerlidir."""
    motor_et = {f"m{i}" for i in ([mi] if isinstance(mi, int) else mi)}
    adaylar = [c for c in g["kartlar"] if ("genel" in c["etiketler"] or motor_et & set(c["etiketler"])) and kaynak_say(c) >= min_kaynak]
    if adlar:
        secilen = []
        for a in adlar:
            c = next((c for c in adaylar if a.lower() in c["s"]["sorun_adi"].lower()), None)
            if c is None:
                raise SystemExit(f"Sorun bulunamadı ya da {min_kaynak} bağımsız kaynağı yok: {a}")
            secilen.append(dict(c, kaynak=kaynak_say(c)))
        return secilen

    def vurgulu(c):
        metin = (c["s"]["sorun_adi"] + " " + c["s"]["belirtiler"]).lower()
        return any(v.lower() in metin for v in vurgu)

    def onem(c):
        return (not vurgulu(c), su.RISK_SIRA[c["s"]["risk_seviyesi"]], -kaynak_say(c), "genel" in c["etiketler"])

    # Kullanıcı kuralı: önce motor. Son bir yer hariç hepsi motor sorunlarından dolar; o yer en önemli kalan sorunundur (motor, şanzıman ya da başka).
    motorlar = sorted((c for c in adaylar if sorun_turu(c) == "motor"), key=onem)
    secilen = []

    def ekle(aday, sinir):
        for c in aday:
            kw = kelimeler(c["s"]["sorun_adi"])
            es = next((x for x in secilen if len(kw & kelimeler(x["s"]["sorun_adi"])) >= 2 or kw == kelimeler(x["s"]["sorun_adi"])), None)
            if es:
                if not su.km_araligi(es["s"].get("tahmini_km_araligi")) and su.km_araligi(c["s"].get("tahmini_km_araligi")):
                    es["km"] = c["s"]["tahmini_km_araligi"]
                es["kaynak"] = max(es.get("kaynak", kaynak_say(es)), kaynak_say(c))
                continue
            if len(secilen) < sinir and not (sorun_turu(c) == "sanziman" and any(sorun_turu(x) == "sanziman" for x in secilen)):
                secilen.append(dict(c, kaynak=kaynak_say(c)))

    ekle(motorlar, max(1, adet - 1))
    ekle(sorted(adaylar, key=onem), adet)
    # gösterim sırası: motor önce, sonra risk ve kaynak sayısı (en çok anlatılan önce)
    secilen.sort(key=lambda c: (sorun_turu(c) != "motor", su.RISK_SIRA[c["s"]["risk_seviyesi"]], -c["kaynak"]))
    return secilen


def kisa_kayit(c, g, metinler):
    """kisa_metinler.json'daki kayıt (modele özel '@marka/model' kaydı önce, en uzun eşleşme kazanır), yoksa None."""
    anahtar = su.kisalt(c["s"]["sorun_adi"])
    ozel = [k for k in metinler if k.startswith(anahtar + "@") and k.split("@", 1)[1] in g["yol"]]
    return metinler[max(ozel, key=len)] if ozel else metinler.get(anahtar)


def ikon_sec(c, g, metinler):
    """Kayıtta 'ikon' varsa o (zincir, damla, uyari, sicaklik ...), yoksa sorun adından tahmin."""
    return (kisa_kayit(c, g, metinler) or {}).get("ikon") or vo.ikon_turu(c["s"])


def kisa_metin(c, g, metinler):
    s = c["s"]
    kayit = kisa_kayit(c, g, metinler)
    if kayit:
        return kayit["baslik"], kayit["satir"], kayit["ses"]
    ilk = re.split(r"(?<=[.!?])\s+", s["belirtiler"].strip())[0].rstrip(".")
    satir = ilk if len(ilk.split()) <= 9 else " ".join(ilk.split(",")[0].split()[:9])
    baslik = re.sub(r"\s*\([^)]*\)", "", s["sorun_adi"]).strip()
    return baslik, satir, f"{baslik[0].lower() + baslik[1:]}. {ilk}."


# ---------------------------------------------------------------- video

def motor_yili(motor, g):
    """Videoda motor kaydının üretim yılları gösterilir (grup yılları başka nesli de kapsayabilir)."""
    u = motor["arac"].get("uretim_yillari") or {}
    return su.yil_etiketi(u["baslangic"], u.get("bitis")) if u.get("baslangic") else g["yil"]


def senaryo(g, motor, sorunlar, metinler, ayar, vurgu, kadro=None):
    """kadro: kadro.json kaydı; adı, motor yazısını, yılı ve kancayı belirler, isterse sorunlardan önce motorları tanıtan bölüm ekler."""
    kadro = kadro or {}
    model = kadro.get("model") or su.ilk_parca(g["taban"])
    mk = kadro.get("motor") or motor_kisa(motor["arac"]["motor"])
    # motor adında zaten geçen şanzıman (ör. '1.3 TCe EDC') ikinci kez yazılmaz
    sanz = vurgu[0] if vurgu and vurgu[0].lower() not in mk.lower().split() else ""
    sayi_sozu = ["", "bir", "iki", "üç", "dört", "beş"][len(sorunlar)]
    parcalar = [{"tur": "kanca", "ses": kadro["kanca"].format(sayi=sayi_sozu) if kadro.get("kanca") else kanca_sozu(g["marka"], model, f"{mk} {sanz}".strip(), sayi_sozu)}]
    if kadro.get("bilgi"):
        parcalar.append({"tur": "bilgi", **kadro["bilgi"]})
    for i, c in enumerate(sorunlar):
        baslik, satir, ses = kisa_metin(c, g, metinler)
        km = su.km_araligi(c.get("km") or c["s"].get("tahmini_km_araligi"))
        parcalar.append({"tur": "sorun", "no": i + 1, "baslik": baslik, "satir": satir, "risk": c["s"]["risk_seviyesi"],
                         "km": km, "ikon": ikon_sec(c, g, metinler), "kaynak": kaynak_say(c), "parca": (kisa_kayit(c, g, metinler) or {}).get("parca"), "ses": f"{SIRA_SOZU[i]}, {ses}"})
    parcalar.append({"tur": "son", "ses": f"{ayar.get('_cagri') or CAGRI}. Bu aracın tüm kronik sorunları "
                                          f"{ayar.get('ad_bulunma') or 'sitemizde'}."})
    return {"yol": g["yol"], "model": model, "marka": g["marka"], "motor": mk, "motor_tam": motor["arac"]["motor"], "sanz": sanz, "yil": kadro.get("yil") or motor_yili(motor, g), "sorun_adi": kadro.get("sorun_adi", "kronik sorun"), "paylasim_ad": kadro.get("paylasim_ad"), "kasa": su.kasa_tipi(g),
            "parcalar": parcalar}


def google_sentezle(metin, ses_adi, konusma_hizi=1.0, deneme=0):
    """Google Cloud TTS (ör. tr-TR-Chirp3-HD-Charon); anahtarı ağ vekili ekler. Yerel sesle aynı biçimde
    (örnekler float32 -1..1, örnekleme hızı) döndürür, baştaki ve sondaki sessizlik kırpılır."""
    import seslendirme as gses
    import yerel_ses as ys
    wav = gses.sentezle(ys.okunur(metin), {"dil": "tr-TR", "ad": ses_adi, "hiz": konusma_hizi}, deneme)
    veri, hz = gses.pcm(wav)
    x = np.frombuffer(veri, dtype=np.int16).astype(np.float32) / 32768
    dolu = np.nonzero(np.abs(x) > 0.01)[0]
    if len(dolu):
        x = x[max(0, dolu[0] - int(0.03 * hz)): dolu[-1] + int(0.08 * hz)]
    return x, hz


KATI_KISALTMALAR = ["PureTech", "DSG", "EDC", "TCe", "TSI", "EGR", "PCV"]   # tek harfi bile yanlış okunmamalı
DENEME = 5   # kusurlu cümle en çok bu kadar kez yeniden okutulur


def kontrollu_sentezle(metin, ses_adi, konusma_hizi=1.0):
    """Google sesini üretir ve dinletir (ses_kontrol); yanlış okunan ya da takılan cümle yeniden okutulur, düzelmezse durulur."""
    import ses_kontrol as sk
    import yerel_ses as ys
    okunus = ys.okunur(metin)
    onayli = KOK / ".seslendirme" / "onayli" / (hashlib.sha1(f"{ses_adi}|{konusma_hizi}|{okunus}".encode()).hexdigest()[:20] + ".npz")
    if onayli.exists():   # kontrolden geçmiş cümle yeniden okutulmaz; zamanlar aynı kaldığı için yarım çizim de sürebilir
        v = np.load(onayli)
        print(f"  ses hazır (önceden onaylı): {metin}")
        return v["x"], int(v["hz"])
    adlar = [ys.okunur(k) for k in [*ys.ADLAR, *KATI_KISALTMALAR] if re.search(rf"\b{re.escape(k)}\b", metin)]
    for d in range(DENEME):
        x, hz = google_sentezle(metin, ses_adi, konusma_hizi, d)
        duyulan, aralar = sk.dinle(x, hz)
        kusur = sk.kusurlar(okunus, duyulan, sk.duraklamalar(x, hz), adlar, aralar)
        if not kusur:
            print(f"  ses tamam ({d + 1}. okuma): {duyulan}")
            onayli.parent.mkdir(parents=True, exist_ok=True)
            np.savez(onayli, x=x, hz=hz)
            return x, hz
        print(f"  ses kusurlu ({d + 1}. okuma): {'; '.join(kusur)} | duyulan: {duyulan}")
    sys.exit(f"Ses {DENEME} okumada düzelmedi, metni ya da okunuşu değiştirin: {metin}")


def seslendir(sen, ses_adi, konusma_hizi=1.0, kontrol=True, **ayar):
    """ses_adi 'tr-TR-' ile başlıyorsa Google Cloud TTS, değilse yerel Piper modeli kullanılır."""
    import yerel_ses as ys
    hz = None
    bilinmeyen = ys.bilinmeyen_adlar(f"{sen['marka']} {sen['model']}")
    if kontrol and bilinmeyen:
        sys.exit(f"Okunuşu doğrulanmamış ad: {', '.join(bilinmeyen)} (data/video/okunus.json)")
    uret = kontrollu_sentezle if kontrol else google_sentezle
    for p in sen["parcalar"]:
        if ses_adi.startswith("tr-TR-"):
            p["dalga"], hz = uret(p["ses"], ses_adi, konusma_hizi)
        else:
            p["dalga"], hz = ys.sentezle(p["ses"], ses_adi, **ayar)
        p["sure"] = len(p["dalga"]) / hz
    return hz


GECIS = 0.3          # sahne geçişi (sn): eski sahne sola, yenisi sağdan, yatay hareket bulanıklığıyla
ALT_Y = 1395         # altyazı satırının dikey ortası (Reels/Shorts alt arayüzünün üstünde)
ORTA_X = (SOL + W - SAG) // 2


@lru_cache(maxsize=None)
def Y(boyut, agirlik=800):
    return Yazi("manrope", boyut, agirlik)


@lru_cache(maxsize=None)
def I(boyut, agirlik=400):
    return Yazi("inter", boyut, agirlik)


def kelime_zamanlari(p):
    """Sözcük başına (sözcük, başlangıç, bitiş). Piper bu modellerde hizalama vermiyor; konuşma süresi, okunuşun harf
    sayısına ve noktalama duraklarına göre paylaştırılır (altyazı için yeterince yakın)."""
    import yerel_ses as ys
    sozler = p["ses"].split()
    pay = [len(re.sub(r"\W", "", ys.okunur(s))) + 1.0 for s in sozler]
    dur = [0.0 if i == len(sozler) - 1 else 7.0 if s[-1] in ".!?" else 3.5 if s[-1] in ",;:" else 0.0 for i, s in enumerate(sozler)]
    birim = p.get("sure", 2.5) / max(1e-6, sum(pay) + sum(dur))
    t, out = p["ses_bas"], []
    for s, a, b in zip(sozler, pay, dur):
        out.append((s, t, t + a * birim))
        t += (a + b) * birim
    return out


def zaman_cizelgesi(sen):
    t = 0.0
    for p in sen["parcalar"]:
        on = 0.1 if p["tur"] == "kanca" else 0.3
        ard = {"kanca": 0.25, "bilgi": 0.3, "sorun": 0.3, "son": 1.4}[p["tur"]]
        p["bas"], p["ses_bas"] = t, t + on
        t = p["ses_bas"] + p.get("sure", 2.5) + ard
        p["son"] = t
        p["kelimeler"] = kelime_zamanlari(p)
    sen["toplam"] = round(t, 2)


# ---------------------------------------------------------------- çizim yardımcıları

def koy(hedef, k, x, y):
    """Kenardan taşan katmanı kırparak bindirir."""
    x, y = int(round(x)), int(round(y))
    sol, ust = max(0, -x), max(0, -y)
    sag, alt = min(k.width, hedef.width - x), min(k.height, hedef.height - y)
    if sag <= sol or alt <= ust:
        return
    if (sol, ust, sag, alt) != (0, 0, k.width, k.height):
        k = k.crop((sol, ust, sag, alt))
    hedef.alpha_composite(k, (x + sol, y + ust))


def olcekle(k, s):
    if abs(s - 1) < 0.01:
        return k
    return k.resize((max(1, int(k.width * s)), max(1, int(k.height * s))), Image.BILINEAR)


def koy_merkez(hedef, k, cx, cy, s=1.0, a=1.0):
    if a <= 0.003 or s <= 0.01:
        return
    k = saydam(olcekle(k, s), a)
    koy(hedef, k, cx - k.width / 2, cy - k.height / 2)


def ortali_yazi(y, metin, renk, en=820, satir_ara=1.15):
    """Satırları ortalanmış çok satırlı yazı katmanı."""
    satirlar = y.sar(metin, en)
    boy = int(y.boyut * satir_ara * len(satirlar) + y.boyut * 0.35)
    k = katman(en + 40, boy)
    d = ImageDraw.Draw(k)
    for i, s in enumerate(satirlar):
        y.ciz(d, (en + 40 - y.genislik(s)) / 2, int(y.boyut * (0.95 + i * satir_ara)), s, renk)
    return k


def puruzsuz(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


# ---------------------------------------------------------------- zemin

class Zemin:
    """Koyu geçiş, sahnenin renginde yumuşak ışık, çapraz akan ince hız çizgileri, kenar karartması."""

    def __init__(self):
        self.taban = zemin()
        self.isiklar = {}
        rng = np.random.default_rng(7)
        c = katman(W, H * 2)
        d = ImageDraw.Draw(c)
        for _ in range(46):
            x, y, u = rng.uniform(-300, W), rng.uniform(0, H * 2), rng.uniform(160, 520)
            d.line((x, y, x + u * 0.42, y - u), fill=(147, 197, 253, int(rng.uniform(10, 26))), width=int(rng.uniform(2, 4)))
        self.cizgiler = c
        yy, xx = np.mgrid[0:H, 0:W]
        r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.46) / (H * 0.6)) ** 2)
        a = np.clip((r - 0.55) / 0.6, 0, 1) ** 1.6 * 170
        v = np.zeros((H, W, 4), np.uint8)
        v[..., 3] = a.astype(np.uint8)
        self.vinyet = Image.fromarray(v, "RGBA")

    def isik(self, renk):
        if renk not in self.isiklar:
            self.isiklar[renk] = (isik(1400, renk, 70), isik(1000, renk, 40))
        return self.isiklar[renk]

    def ciz(self, t, renkler, hiz):
        """renkler: [(renk, ağırlık)] geçişte iki sahnenin rengi karışır."""
        k = self.taban.copy()
        for renk, a in renkler:
            i1, i2 = self.isik(renk)
            koy(k, saydam(i1, a), 230 + 60 * math.sin(t * 0.35), -260 + 90 * math.sin(t * 0.5))
            koy(k, saydam(i2, a), -420 + 50 * math.cos(t * 0.4), 1050 + 70 * math.sin(t * 0.3))
        kay = int((t * 70 + hiz) % H)
        k.alpha_composite(self.cizgiler.crop((0, H - kay, W, 2 * H - kay)))
        k.alpha_composite(self.vinyet)
        return k


# ---------------------------------------------------------------- altyazı (karaoke)

class Altyazi:
    """Seslendirmeyle eşzamanlı, birkaç sözcüklük kalın altyazı; o an okunan sözcük amber zeminle vurgulanır."""
    YAZI = 80

    def __init__(self, sen):
        self.parcalar = []
        for p in sen["parcalar"]:
            if p["tur"] == "son" or not p["kelimeler"]:
                continue
            gruplar, cur = [], []
            f = Y(self.YAZI)
            for k in p["kelimeler"]:
                aday = cur + [k]
                if cur and (len(aday) > 3 or f.genislik(" ".join(x[0] for x in aday)) > 800):
                    gruplar.append(cur); cur = [k]
                else:
                    cur = aday
                if k[0][-1] in ".,!?;:":
                    gruplar.append(cur); cur = []
            if cur:
                gruplar.append(cur)
            for i, gr in enumerate(gruplar):
                bas = gr[0][1] - 0.06
                son = gruplar[i + 1][0][1] - 0.06 if i + 1 < len(gruplar) else gr[-1][2] + 0.35
                son = min(son, gr[-1][2] + 0.45, p["son"] - GECIS / 2)
                self.parcalar.append(([re.sub(r"[.,;:]+$", "", x[0]) for x in gr], [x[1] for x in gr], bas, son))
        self.onbellek = {}

    def katman(self, pi, wi):
        if (pi, wi) in self.onbellek:
            return self.onbellek[(pi, wi)]
        sozler = self.parcalar[pi][0]
        f = Y(self.YAZI)
        # vurgulanan sözcüğün zemini iki yana 14 px taşar; boşluk ona göre açılır ki sözcükler yapışmasın
        bosluk, pad = f.genislik(" ") + 30, 16
        en = int(sum(f.genislik(s) for s in sozler) + bosluk * (len(sozler) - 1) + 2 * pad + 20)
        boy = int(self.YAZI * 1.55)
        k = katman(en, boy)
        d = ImageDraw.Draw(k)
        x, taban = pad + 10, int(self.YAZI * 1.08)
        for i, s in enumerate(sozler):
            g = f.genislik(s)
            if i == wi:
                d.rounded_rectangle((x - 14, taban - self.YAZI * 0.86, x + g + 14, taban + self.YAZI * 0.24), radius=18, fill=AMBER + (255,))
                f.ciz(d, x, taban, s, ZEMIN + (255,))
            else:
                f.ciz(d, x, taban, s, YAZI + (255,), kenar=7, kenar_renk=(5, 8, 18, 235))
            x += g + bosluk
        self.onbellek[(pi, wi)] = k
        return k

    def ciz(self, kare, t):
        for pi, (sozler, baslar, bas, son) in enumerate(self.parcalar):
            if bas <= t < son:
                wi = max([i for i, b in enumerate(baslar) if b <= t] or [-1])
                g = (t - bas) / 0.16
                koy_merkez(kare, self.katman(pi, wi), ORTA_X, ALT_Y, s=0.8 + 0.2 * vo.zipla(g), a=min(1, g * 1.6))
                return


# ---------------------------------------------------------------- sahneler

class KancaSahne:
    """0. saniyeden okunur başlık; araç çizimi soldan sürerek girer, 'N KRONİK SORUN' damgası sayının söylendiği an iner."""

    def __init__(self, sen, p):
        self.p, self.renk = p, ANA
        n = len([x for x in sen["parcalar"] if x["tur"] == "sorun"])
        self.etiket = [self._etiket(yanik) for yanik in (True, False)]
        self.model = yazi_katmani(Y(176), sen["model"], YAZI, satir_ara=1.0)
        self.motor = yazi_katmani(Y(132), sen["motor"], AMBER, satir_ara=1.0)
        alt = " · ".join(x for x in [f"{sen['sanz']} dahil" if sen["sanz"] else "", sen["yil"]] if x)
        self.alt = yazi_katmani(I(44, 500), alt, SOLUK)
        self.kasa = vo.Kasa(su.KASA_SVG[sen["kasa"]], 760)
        self.golge = katman(900, 120)
        ImageDraw.Draw(self.golge).ellipse((70, 30, 830, 90), fill=(0, 0, 0, 150))
        self.golge = self.golge.filter(ImageFilter.GaussianBlur(16))
        # dikey yerleşim
        self.y_etiket = 380
        self.y_model = self.y_etiket + 90
        self.y_motor = self.y_model + self.model.height - 14
        self.y_alt = self.y_motor + self.motor.height + 4
        self.y_kasa = max(self.y_alt + 140, 960)
        self.damga = self._damga(f"{n} KRONİK SORUN")
        sayi = ["", "bir", "iki", "üç", "dört", "beş"][n]
        self.damga_t = next((b for s, b, _ in p["kelimeler"] if s.strip(".,").lower() == sayi), p["ses_bas"] + p.get("sure", 2.5) * 0.7)

    def _etiket(self, yanik):
        f = I(34, 600)
        metin = "ALMADAN ÖNCE İZLE"
        en, boy = int(f.genislik(metin) + 5 * len(metin) + 90), 66
        k = katman(en, boy)
        d = ImageDraw.Draw(k)
        d.rounded_rectangle((0, 0, en - 1, boy - 1), radius=33, fill=(255, 255, 255, 22), outline=(255, 255, 255, 50), width=2)
        d.ellipse((26, 22, 48, 44), fill=(239, 68, 68, 255 if yanik else 70))
        f.ciz(d, 64, 46, metin, YAZI, aralik=5)
        return k

    def _damga(self, metin):
        f = Y(84)
        en, boy = int(f.genislik(metin) + 80), 140
        k = katman(en, boy)
        d = ImageDraw.Draw(k)
        kirmizi = (248, 113, 113)
        d.rounded_rectangle((6, 6, en - 7, boy - 7), radius=20, fill=(40, 10, 16, 215), outline=kirmizi + (255,), width=8)
        f.ciz(d, 40, 100, metin, kirmizi + (255,))
        return k.rotate(-7, resample=Image.BICUBIC, expand=True)

    def ciz(self, t):
        L = katman(W, H)
        lt = t - self.p["bas"]
        koy(L, self.etiket[0 if (lt % 0.9) < 0.6 else 1], SOL, self.y_etiket)
        # başlık ilk karede görünür; yalnızca hafif kayma
        koy(L, self.model, SOL - 30 * (1 - kolay(lt / 0.5)), self.y_model)
        koy(L, self.motor, SOL - 50 * (1 - kolay(lt / 0.6)), self.y_motor)
        koy(L, saydam(self.alt, 0.35 + 0.65 * kolay(lt / 0.5)), SOL, self.y_alt)
        # araç soldan sürer, hafif sekerek durur
        g = kolay(lt / 0.75)
        hedef_x = ORTA_X - self.kasa.govde.width / 2
        x = hedef_x - (1 - g) * 1150
        hiz = (1 - g) ** 2
        y = self.y_kasa + (math.sin(lt * 18) * 5 * hiz if g < 1 else math.sin(lt * 3) * 2)
        koy(L, saydam(self.golge, 0.4 + 0.6 * g), x - 70, y + self.kasa.boy - 60)
        if hiz > 0.02:
            d = ImageDraw.Draw(L)
            for i in range(5):
                yy = y + 40 + i * 48
                d.line((x - 40 - 300 * hiz - i * 30, yy, x - 30, yy), fill=(147, 197, 253, int(120 * hiz)), width=4)
        koy(L, self.kasa.ciz((x - hedef_x + 1150) / (self.kasa.tekerler[0][2] or 1)), x, y)
        # damga
        dt = t - self.damga_t
        if dt >= 0:
            s = 1 + 1.3 * (1 - kolay(dt / 0.2))
            koy_merkez(L, self.damga, ORTA_X + 40, self.y_kasa + 40, s=s, a=min(1, dt / 0.08))
        return L

    def sarsinti(self, t):
        dt = t - self.damga_t - 0.18
        if 0 <= dt < 0.3:
            g = 1 - dt / 0.3
            return (math.sin(dt * 90) * 16 * g, math.cos(dt * 70) * 10 * g)
        return (0, 0)


class SorunSahne:
    """Hareketli ikon, büyük başlık, risk göstergesi, kilometre sayacı ve bağımsız kaynak sayısı."""

    def __init__(self, sen, p, n):
        self.p, self.renk = p, RISK_RENK[p["risk"]]
        en = W - SOL - SAG
        self.ust = yazi_katmani(I(38, 600), f"{sen['model']} {sen['motor']}", SOLUK)
        self.hayalet = yazi_katmani(Y(760), str(p["no"]), YAZI, en=900, satir_ara=1.0)
        self.hayalet = saydam(self.hayalet, 0.045)
        self.sira = yazi_katmani(I(40, 700), f"SORUN {p['no']}/{n}", AMBER, aralik=4)
        self.baslik = yazi_katmani(Y(86), p["baslik"], YAZI, en=en, satir_ara=1.06)
        self.risk_yazi = yazi_katmani(I(40, 700), f"{p['risk']} risk", self.renk)
        self.km_etiket = yazi_katmani(I(30, 500), "GÖRÜLDÜĞÜ ARALIK", SOLUK, aralik=2)
        self.risk_etiket = yazi_katmani(I(30, 500), "RİSK SEVİYESİ", SOLUK, aralik=2)
        self.risk_buyuk = yazi_katmani(Y(66), p["risk"], self.renk, satir_ara=1.0)
        self.kaynak = self._kaynak(p["kaynak"])
        self.IKON, self.GOSTERGE = 250, 250
        bloklar = self.IKON + 40 + self.baslik.height + 40 + int(self.GOSTERGE * 0.62) + 60 + 40 + self.kaynak.height
        self.y0 = int(390 + (1300 - 390 - bloklar) / 2)
        self.y_baslik = self.y0 + self.IKON + 40
        self.y_satir = self.y_baslik + self.baslik.height + 40
        self.y_kaynak = self.y_satir + int(self.GOSTERGE * 0.62) + 60 + 40

    def _kaynak(self, sayi):
        f = I(34, 600)
        metin = f"{sayi} bağımsız kaynakta geçiyor"
        en, boy = int(f.genislik(metin) + 100), 64
        k = katman(en, boy)
        d = ImageDraw.Draw(k)
        d.rounded_rectangle((0, 0, en - 1, boy - 1), radius=32, fill=(52, 211, 153, 34))
        d.ellipse((22, 16, 54, 48), fill=(52, 211, 153, 255))
        d.line((30, 32, 36, 39, 47, 25), fill=ZEMIN + (255,), width=5)
        f.ciz(d, 70, 44, metin, (167, 243, 208))
        return k

    def ciz(self, t):
        L = katman(W, H)
        lt = max(0.0, t - self.p["bas"])
        p = self.p
        koy(L, self.hayalet, W - 470 - lt * 14, self.y0 - 140)
        koy(L, self.ust, SOL, 320)
        # ikon zıplayarak gelir, arkasında risk renginde parıltı
        g = vo.zipla(lt / 0.4)
        cx, cy = SOL + self.IKON / 2, self.y0 + self.IKON / 2
        koy_merkez(L, vo.parilti(int(self.IKON * 1.9), self.renk, 80), cx, cy, s=max(0.01, g), a=min(1, lt / 0.3))
        koy_merkez(L, vo.ikon(p["ikon"], lt, self.IKON, self.renk), cx, cy, s=max(0.01, g))
        a = kolay((lt - 0.12) / 0.35)
        koy(L, saydam(self.sira, a), SOL + self.IKON + 40 + 40 * (1 - a), cy - self.sira.height / 2)
        a = kolay((lt - 0.15) / 0.4)
        koy(L, saydam(self.baslik, a), SOL + 90 * (1 - a), self.y_baslik)
        # risk göstergesi + kilometre sayacı
        a = kolay((lt - 0.4) / 0.35)
        oy = 30 * (1 - a)
        gost = vo.risk_gostergesi(p["risk"], (lt - 0.45) / 0.9, self.GOSTERGE)
        koy(L, saydam(gost, a), SOL, self.y_satir + oy)
        rx = SOL + (self.GOSTERGE - I(40, 700).genislik(f"{p['risk']} risk")) / 2
        if p["km"]:
            koy(L, saydam(self.risk_yazi, a), rx, self.y_satir + gost.height + 6 + oy)
        x2 = SOL + self.GOSTERGE + 70
        if p["km"]:
            koy(L, saydam(self.km_etiket, a), x2, self.y_satir + 22 + oy)
            sayac = yazi_katmani(Y(66), vo.sayac_metni(p["km"], (lt - 0.5) / 1.0), YAZI, en=W - x2, satir_ara=1.0)
            koy(L, saydam(sayac, a), x2, self.y_satir + 70 + oy)
        else:
            koy(L, saydam(self.risk_etiket, a), x2, self.y_satir + 22 + oy)
            koy(L, saydam(self.risk_buyuk, a), x2, self.y_satir + 70 + oy)
        a = kolay((lt - 0.8) / 0.35)
        koy(L, saydam(self.kaynak, a), SOL, self.y_kaynak + 20 * (1 - a))
        return L

    def sarsinti(self, t):
        return (0, 0)


class SonSahne:
    """Kapanış: Caronic işareti ibresiyle gelir, 'kaydet' çağrısı, adres, Instagram ve YouTube hesapları, uyarı."""

    def __init__(self, sen, p, ayar):
        self.p, self.renk = p, AMBER
        self.ad = ortali_yazi(Y(120), ayar.get("ad") or "", YAZI, en=900, satir_ara=1.0)
        self.kaydet_metin = ayar.get("_cagri") or CAGRI
        self.kaydet = yazi_katmani(I(46, 600), self.kaydet_metin, YAZI, en=W)
        # uzun çağrı (ör. 'Bu araca sahip olan varsa yorumlara yaz, ...') ekrandan taşmasın: satırlara bölünür
        self.kaydet_cok = ortali_yazi(I(46, 600), self.kaydet_metin, YAZI, en=880) \
            if I(46, 600).genislik(self.kaydet_metin) + 76 > 940 else None
        self.dy = self.kaydet_cok.height - 70 if self.kaydet_cok else 0
        self.yer_imi = vo.yer_imi(56, AMBER)
        self.cagri = ortali_yazi(I(42, 400), f"{sen['model']} için bilinen tüm kronik sorunlar", SOLUK, en=820)
        adres = (ayar.get("adres") or "").replace("https://", "").rstrip("/")
        self.adres = ortali_yazi(Y(70), adres, ANA_ACIK, en=900, satir_ara=1.0) if adres else None
        hesaplar = " · ".join(gorunen for _, gorunen, _ in su.sosyal_baglantilar(ayar))
        self.sosyal = ortali_yazi(I(36, 600), hesaplar, ACIK, en=900, satir_ara=1.0) if hesaplar else None
        self.uyari = ortali_yazi(I(26, 400), "Sürücü deneyimleri ve usta yazılarından derlendi. Ekspertiz yerine geçmez.",
                                 (120, 132, 158), en=820, satir_ara=1.35)

    def ciz(self, t):
        L = katman(W, H)
        lt = max(0.0, t - self.p["bas"])
        g = vo.zipla(lt / 0.45)
        koy_merkez(L, vo.parilti(520, AMBER, 70), W / 2, 560, s=max(0.01, g))
        aci = 135 + (319 - 135) * kolay((lt - 0.2) / 0.9)
        koy_merkez(L, vo.isaret(230, ibre_aci=aci), W / 2, 560, s=max(0.01, g))
        a = kolay((lt - 0.15) / 0.4)
        koy_merkez(L, self.ad, W / 2, 790 + 30 * (1 - a), a=a)
        # kaydet çağrısı: yer imi nabız gibi atar
        a = kolay((lt - 0.3) / 0.4)
        if self.kaydet_cok:
            koy(L, saydam(self.kaydet_cok, a), (W - self.kaydet_cok.width) / 2, 880 + 20 * (1 - a))
        else:
            f = I(46, 600)
            metin_en = f.genislik(self.kaydet_metin)
            x0 = (W - (metin_en + 76)) / 2
            nab = 1 + 0.12 * max(0, math.sin((lt - 0.6) * 5))
            koy_merkez(L, self.yer_imi, x0 + 28, 935, s=nab, a=a)
            koy(L, saydam(self.kaydet, a), x0 + 76, 935 - 42 + 20 * (1 - a))
        dy = self.dy
        a = kolay((lt - 0.5) / 0.4)
        koy(L, saydam(self.cagri, a), (W - self.cagri.width) / 2, 1030 + dy + 20 * (1 - a))
        if self.adres:
            a = kolay((lt - 0.7) / 0.4)
            koy_merkez(L, self.adres, W / 2, 1030 + dy + self.cagri.height + 70, s=0.9 + 0.1 * vo.zipla((lt - 0.7) / 0.4), a=a)
        if self.sosyal:
            a = kolay((lt - 0.85) / 0.4)
            y = 1030 + dy + self.cagri.height + 70 + (self.adres.height // 2 + 40 if self.adres else 0)
            koy(L, saydam(self.sosyal, a), (W - self.sosyal.width) / 2, y + 20 * (1 - a))
        a = kolay((lt - 1.0) / 0.5)
        koy(L, saydam(self.uyari, a), (W - self.uyari.width) / 2, 1330 + dy)
        return L

    def sarsinti(self, t):
        return (0, 0)


def ilerleme(kare, sen, t):
    """Üstte hikâye çubuğu: her sorun için bir parça, o sorunda dolar."""
    sorunlar = [p for p in sen["parcalar"] if p["tur"] == "sorun"]
    if not (sorunlar[0]["bas"] <= t < sorunlar[-1]["son"]):
        return
    d = ImageDraw.Draw(kare)
    bosluk, y = 12, 268
    en = (W - SOL - SAG - bosluk * (len(sorunlar) - 1)) / len(sorunlar)
    for i, p in enumerate(sorunlar):
        x = SOL + i * (en + bosluk)
        d.rounded_rectangle((x, y, x + en, y + 8), radius=4, fill=(255, 255, 255, 50))
        dolu = min(1, max(0, (t - p["bas"]) / (p["son"] - p["bas"])))
        if dolu > 0:
            d.rounded_rectangle((x, y, x + max(8, en * dolu), y + 8), radius=4, fill=AMBER + (255,))


def yatay_bulanik(kare, guc):
    if guc < 2:
        return kare
    a = np.asarray(kare.convert("RGB"), dtype=np.float32)
    adim = np.linspace(-guc, guc, 7).astype(int)
    toplam = sum(np.roll(a, int(s), axis=1) for s in adim) / len(adim)
    return Image.fromarray(toplam.astype(np.uint8), "RGB").convert("RGBA")


def sahneleri_kur(sen, ayar):
    n = len([x for x in sen["parcalar"] if x["tur"] == "sorun"])
    out = []
    for p in sen["parcalar"]:
        out.append(KancaSahne(sen, p) if p["tur"] == "kanca" else SorunSahne(sen, p, n) if p["tur"] == "sorun" else SonSahne(sen, p, ayar))
    return out


def kare_ciz(t, sen, sahneler, zem, alt):
    """t anındaki kare (RGBA). Geçişte iki sahne birlikte, yatay kayma ve hareket bulanıklığıyla çizilir."""
    etkin = []
    for i, s in enumerate(sahneler):
        on = GECIS / 2 if i > 0 else 0
        art = GECIS / 2 if i < len(sahneler) - 1 else 0
        if s.p["bas"] - on <= t < s.p["son"] + art:
            etkin.append(s)
    if len(etkin) == 2:
        sinir = etkin[1].p["bas"]
        u = puruzsuz((t - (sinir - GECIS / 2)) / GECIS)
        renkler = [(etkin[0].renk, 1 - u), (etkin[1].renk, u)]
        hiz = math.sin(math.pi * u) * 600
    else:
        u, renkler, hiz = 0, [(etkin[0].renk, 1)], 0
    kare = zem.ciz(t, renkler, hiz)
    if len(etkin) == 2:
        koy(kare, saydam(etkin[0].ciz(t), 1 - u), -u * W * 0.55, 0)
        koy(kare, saydam(etkin[1].ciz(t), u), (1 - u) * W * 0.55, 0)
        kare = yatay_bulanik(kare, math.sin(math.pi * u) * 70)
    else:
        dx, dy = etkin[0].sarsinti(t)
        koy(kare, etkin[0].ciz(t), dx, dy)
    ilerleme(kare, sen, t)
    alt.ciz(kare, t)
    return kare


def ciz_ve_kaydet(sen, ayar, sessiz_mp4):
    zem, alt = Zemin(), Altyazi(sen)
    sahneler = sahneleri_kur(sen, ayar)
    sen["damga_t"] = sahneler[0].damga_t
    kare_say = int(round(sen["toplam"] * FPS))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "medium", "-crf", "19",
                           "-profile:v", "high", "-movflags", "+faststart", str(sessiz_mp4)], stdin=subprocess.PIPE)
    for i in range(kare_say):
        ff.stdin.write(kare_ciz(i / FPS, sen, sahneler, zem, alt).convert("RGB").tobytes())
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit("ffmpeg başarısız")


def ses_dosyasi(sen, hz, yol, muzik=True):
    """Konuşma + sentezle üretilmiş arka plan müziği (konuşmada kısılır). Efekt sesi yoktur (kullanıcı kuralı)."""
    import yerel_ses as ys
    karisim = vm.karistir(sen["toplam"], [(p["ses_bas"], p["dalga"], hz) for p in sen["parcalar"]], muzik_duzeyi=0.16 if muzik else 0.0)
    karisim = karisim / max(1.0, float(np.max(np.abs(karisim))) / 0.95)
    ys.yaz(karisim, vm.HZ, yol)


def paylasim_metni(g, sen, sorunlar, metinler, ayar, hashtag=None, ek=None):
    """ek: madde listesinin altına yazılan not (ör. geri çağırmanın üretim tarihleri; yıl sayıları seste güvenilir okunmadığı için burada durur)."""
    model, motor, sanz, marka = sen["model"], sen["motor"], sen["sanz"], g["marka"]
    ad = f"{model} {motor}" + (f" {sanz}" if sanz else "")
    tam = sen.get("paylasim_ad") or f"{marka} {ad}"
    etiket = lambda x: "#" + re.sub(r"[^0-9a-zçğıöşü]", "", x.lower().replace("İ", "i"))  # noqa: E731
    motor_et = re.sub(r"[^a-z]", "", motor.lower().split()[1] if len(motor.split()) > 1 else motor.lower())   # '1.0 TCe' -> 'tce'
    etiketler = list(dict.fromkeys([etiket(marka + model), etiket(model), etiket(marka)] + (["#" + motor_et] if len(motor_et) >= 3 else []) + ([etiket(sanz)] if sanz else [])
                                   + ["#kroniksorun", "#ikinciel", "#arabaalırken", "#ekspertiz", "#otomobil"]
                                   + (["#" + ayar["ad"].lower()] if ayar.get("ad") else [])))
    if hashtag:
        etiketler = [etiket(x) for x in hashtag] + [x for x in etiketler if x not in {etiket(y) for y in hashtag}]
    maddeler = "\n".join(f"{i + 1}. {kisa_metin(c, g, metinler)[0]}" for i, c in enumerate(sorunlar))
    if ek:
        maddeler += "\n\n" + ek
    adres = (ayar.get("adres") or "").replace("https://", "").rstrip("/")
    uyari = "Bilgiler sürücü deneyimleri ve usta yazılarından derlendi. Ekspertiz yerine geçmez."
    hesap = {ad: gorunen for ad, gorunen, _ in su.sosyal_baglantilar(ayar)}
    yt_ek = f"Instagram: {hesap['Instagram']}" if "Instagram" in hesap else ""
    ig_ek = f"YouTube: {hesap['YouTube']}" if "YouTube" in hesap else ""
    yt_baslik = f"{tam} Kronik Sorunları | Almadan Önce İzle #shorts"
    yt_etiket = ", ".join(dict.fromkeys(([] if sen.get("paylasim_ad") else [f"{model} {motor} sorunları", f"{model} {motor}"]) + [f"{model} sorunları", f"{marka} {model} kronik sorunlar",
                                         f"{model} kronik sorun"] + ([f"{model} {sanz}", f"{model} {motor} {sanz} sorunları"] if sanz else [])
                                        + [f"{marka} {model} alınır mı", "kronik sorunlar", "ikinci el araba", "araba alırken dikkat"]))
    return f"""=== YouTube Shorts ===
Başlık ({len(yt_baslik)}/100):
{yt_baslik}

Açıklama:
{f"{tam} almayı düşünüyorsan" if sen.get("paylasim_ad") else f"{tam} ({sen['yil']}) bakıyorsan"} bu {len(sorunlar)} kronik soruna dikkat et:
{maddeler}

{f"{model} için bilinen tüm kronik sorunlar: {adres}" if adres else ""}
{yt_ek}
{uyari}

{" ".join(etiketler[:ETIKET_SINIRI - 1])} #shorts

Etiketler (YouTube "Etiketler" alanı):
{yt_etiket}

=== Instagram Reels ===
Açıklama:
{sen.get("paylasim_ad") or ad} alacaksan önce bunu izle 👇
{maddeler}

{f"Tüm sorunlar: {adres} (profildeki bağlantı)" if adres else ""}
{ig_ek}
{uyari}

📌 {ayar.get("_cagri") or CAGRI}

{" ".join(etiketler[:ETIKET_SINIRI])}
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("model", nargs="?", help="model sayfasının yolu, ör. renault/clio-5-2019-gunumuz (--kadro verilirse gerekmez)")
    ap.add_argument("--kadro", help="data/video/kadro.json kaydı: birkaç motoru kapsayan ya da adı elle yazılan video, ör. bmw-520i-f10")
    ap.add_argument("--motor", help="motor adından bir parça, ör. '1.0 TCe'")
    ap.add_argument("--hepsi", action="store_true", help="modelin her motoru için bir video")
    ap.add_argument("--adet", type=int, default=3, help="videodaki sorun sayısı")
    ap.add_argument("--vurgu", default="", help="virgüllü anahtar sözcükler; geçen sorun öne alınır, ilki ekranda 'dahil' diye yazılır (ör. X-Tronic,CVT)")
    ap.add_argument("--min-kaynak", type=int, default=2, help="videoya girecek sorunun en az kaç bağımsız kaynağı olmalı")
    ap.add_argument("--sorunlar", default="", help="sorunları elle seç: sorun adından parçalar, '|' ile ayrılmış, gösterim sırasıyla")
    ap.add_argument("--ses", default="tr_TR-fettah-medium",
                    help="Piper ses modeli adı (.ses_modelleri altında) ya da Google sesi, ör. tr-TR-Chirp3-HD-Charon")
    ap.add_argument("--konusma-hizi", type=float, default=1.0, help="Google sesinde konuşma hızı (1.0 normal)")
    ap.add_argument("--cagri", default=CAGRI, help=f"kapanış çağrısı (ses, ekran, paylaşım metni); ör. '{CAGRI_PAYLAS}'")
    ap.add_argument("--muziksiz", action="store_true", help="arka plan müziği ekleme")
    ap.add_argument("--hiz", type=float, default=0.9, help="konuşma süresi çarpanı; küçük = hızlı")
    ap.add_argument("--canli", type=float, default=0.8, help="tonlama değişkenliği (Piper noise_scale)")
    ap.add_argument("--ritim", type=float, default=1.1, help="hece süresi değişkenliği (Piper noise_w)")
    ap.add_argument("--sessiz", action="store_true", help="seslendirmeden üret (zamanlar tahmini)")
    ap.add_argument("--kontrolsuz", action="store_true", help="sesi otomatik dinleme kontrolünden geçirme")
    ap.add_argument("--tema", choices=["klasik", "akis"], default="klasik", help="akis: tek çekim 3B tema (scripts/tema)")
    ap.add_argument("--renk", choices=["mavi", "risk"], default="mavi", help="akis teması: mavi zemin ya da sorunun risk rengi")
    ap.add_argument("--veri", help="akis teması: çizmeden zamanlı veriyi bu dosyaya yaz (tema üzerinde çalışırken)")
    ap.add_argument("--cikti", help="çıktı klasörü (varsayılan videolar/kisa/<model yolu>)")
    ap.add_argument("--model-ad", default="", help="ortak sayfadaki modellerden birini adlandır, ör. '208 / 2008' sayfası için '2008'")
    a = ap.parse_args()
    ayar = json.loads(su.AYAR_DOSYASI.read_text(encoding="utf-8"))
    ayar["_cagri"] = a.cagri
    metinler = json.loads(METIN_DOSYASI.read_text(encoding="utf-8"))
    kadro = json.loads(KADRO_DOSYASI.read_text(encoding="utf-8"))[a.kadro] if a.kadro else None
    if kadro:
        a.model, a.sorunlar = kadro["yol"], a.sorunlar or "|".join(kadro.get("sorunlar", []))
    gs = gruplar()
    if a.model not in gs:
        sys.exit("Model bulunamadı. Benzerler: " + ", ".join([y for y in gs if a.model.split("/")[-1][:6] in y][:10]))
    g = gs[a.model]
    if a.model_ad:
        if a.model_ad not in g["taban"].split(" / "):
            sys.exit(f"--model-ad sayfanın modellerinden biri olmalı: {g['taban']}")
        g = dict(g, taban=a.model_ad)
    if kadro:
        kapsam = [i for i, m in enumerate(g["motorlar"]) if any(x.lower() in m["arac"]["motor"].lower() for x in kadro["motorlar"])]
        if len(kapsam) != len(kadro["motorlar"]):
            sys.exit("Kadrodaki motorlar sayfada bulunamadı: " + " | ".join(m["arac"]["motor"] for m in g["motorlar"]))
        secilenler = kapsam[:1]
    elif a.hepsi:
        secilenler = list(range(len(g["motorlar"])))
    else:
        uyan = [i for i, m in enumerate(g["motorlar"]) if not a.motor or a.motor.lower() in m["arac"]["motor"].lower()]
        if len(uyan) != 1:
            sys.exit("Motor seçin (--motor): " + " | ".join(m["arac"]["motor"] for m in g["motorlar"]))
        secilenler = uyan
    vurgu = [v.strip() for v in a.vurgu.split(",") if v.strip()]
    klasor = Path(a.cikti) if a.cikti else KOK / "videolar" / "kisa" / g["yol"]
    klasor.mkdir(parents=True, exist_ok=True)
    for mi in secilenler:
        motor = g["motorlar"][mi]
        sorunlar = secim(g, kapsam if kadro else mi, a.adet, vurgu, a.min_kaynak, [x.strip() for x in a.sorunlar.split("|") if x.strip()])
        if not sorunlar:
            print("Sorun yok, atlandı:", motor["arac"]["motor"]); continue
        sen = senaryo(g, motor, sorunlar, metinler, ayar, vurgu, kadro)
        ad = su.kisalt(f"{g['marka']} {sen['model']} {sen['motor']} {sen['sanz']}") + "-sorunlari"
        hz = None if a.sessiz else seslendir(sen, a.ses, a.konusma_hizi, not a.kontrolsuz, hiz=a.hiz, canli=a.canli, ritim=a.ritim)
        zaman_cizelgesi(sen)
        with tempfile.TemporaryDirectory() as gec:
            sessiz_mp4 = Path(gec) / "v.mp4"
            hedef = sessiz_mp4 if hz else klasor / f"{ad}.mp4"
            if a.tema == "akis":
                import akis_tema
                if a.veri:
                    Path(a.veri).write_text(json.dumps(akis_tema.veri_yap(sen, ayar, a.cagri, a.renk), ensure_ascii=False), encoding="utf-8")
                    continue
                akis_tema.ciz_ve_kaydet(sen, ayar, a.cagri, hedef, a.renk)
            else:
                ciz_ve_kaydet(sen, ayar, hedef)
            if hz:
                wav = Path(gec) / "s.wav"
                ses_dosyasi(sen, hz, wav, muzik=not a.muziksiz)
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(sessiz_mp4), "-i", str(wav),
                                "-af", "highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-14:TP=-1.5:LRA=7",
                                "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-shortest", "-movflags", "+faststart",
                                str(klasor / f"{ad}.mp4")], check=True)
        (klasor / f"{ad}.txt").write_text(paylasim_metni(g, sen, sorunlar, metinler, ayar, (kadro or {}).get("hashtag"), (kadro or {}).get("ek")), encoding="utf-8")
        print(klasor / f"{ad}.mp4", f"{sen['toplam']} sn")


if __name__ == "__main__":
    main()
