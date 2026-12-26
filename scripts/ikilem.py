#!/usr/bin/env python3
"""İkilem videosu: iki aracı karşılaştırır, izleyiciye '1 mi, 2 mi' diye sorar. Tanım: data/video/ikilem.json

  python3 scripts/ikilem.py corolla-egea [--cikti KLASOR]          video ve paylaşım metni
  python3 scripts/ikilem.py corolla-egea --kareler 1.2,5           yalnız deneme kareleri
Fotoğraflar data/video_foto altında, arka planı silinmiş durur (scripts/foto_hazirla.py --yalniz-kesim). Yalnız yayın izni açık olanlar
kullanılır; tanımdaki 'atif' videonun kapanışına ve paylaşım metnine yazılır.
"""
import argparse
import difflib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np  # noqa: E402

import kisa_video as kv  # noqa: E402
import ses_kontrol as sk  # noqa: E402
import vurgu  # noqa: E402
import yerel_ses as ys  # noqa: E402
from dogrula import alan_adi  # noqa: E402

KOK = kv.KOK
SES = "tr-TR-Chirp3-HD-Charon"
AYAR = json.loads(kv.su.AYAR_DOSYASI.read_text(encoding="utf-8"))
ARA = (.28, .45, 1.25, 2.3)   # bölümlerden sonraki boşluk (sn); ikinci aracın bilgisi okunacak kadar kalsın
FPS = 60


def ozet(s):
    n = len({alan_adi(u if isinstance(u, str) else u["url"]) for u in s["kaynaklar"]})
    if n < 2:
        raise SystemExit(f"En az 2 bağımsız kaynak gerekir: {s['sorun_adi']}")
    return s.get("tahmini_km_araligi", ""), s["risk_seviyesi"], n


def kayit(k):
    """data/araclar.json'daki kayıt: (km aralığı ya da '', risk, bağımsız kaynak sayısı). En az 2 ayrı alan adı gerekir"""
    marka, model, motor, sorun = k
    for q in json.loads((KOK / "data" / "araclar.json").read_text(encoding="utf-8"))["arac_listesi"]:
        if (q["marka"], q["model"], q["motor"]) == (marka, model, motor):
            for s in q["kronik_sorunlar"]:
                if s["sorun_adi"] == sorun:
                    return ozet(s)
    raise SystemExit(f"Kayıt bulunamadı: {k}")


def kisa_km(a):
    """'100.000 - 180.000 km' -> '100–180 bin km'"""
    s = [int(x.replace(".", "")) for x in re.findall(r"[\d.]+", a)]
    if len(s) != 2 or any(x % 1000 for x in s):
        raise SystemExit(f"Beklenmeyen km aralığı: {a}")
    return f"{s[0] // 1000}–{s[1] // 1000} bin km"


def bol(cumle):
    """'[1]{180|yüz seksen} bin' -> [('180', 'yüz seksen', ['1']), ('bin', 'bin', [])]"""
    out = []
    for k in re.findall(r"(?:\[\w+\])*(?:\{[^}]*\}\S*|\S+)", cumle):
        im, k = re.findall(r"\[(\w+)\]", k), re.sub(r"\[\w+\]", "", k)
        m = re.match(r"\{([^|]*)\|([^}]*)\}(.*)", k)
        out.append((m[1] + m[3], m[2] + m[3], im) if m else (k, k, im))
    return out


def soz_zamanlari(sozler, x, hz):
    """Her sözcüğün seste gerçekten başladığı an: tanıyıcının harf zamanları beklenen harflerle eşlenir"""
    s = sk._tanici().create_stream()
    s.accept_waveform(hz, x)
    sk._tanici().decode_stream(s)
    duy = [(h, t) for h, t in zip(s.result.tokens, s.result.timestamps) if h.strip()]
    bek = ["".join(sk.sozcukler(ys.okunur(q))) for _, q, _ in sozler]
    es = [(0, 0.0)] + [(a + i, duy[b + i][1]) for a, b, n in difflib.SequenceMatcher(None, "".join(bek), "".join(h.lower() for h, _ in duy), False).get_matching_blocks() for i in range(n)]
    yer, out = 0, []
    for (g, _, _), b in zip(sozler, bek):
        out.append((g, float(np.interp(yer, [e[0] for e in es], [e[1] for e in es]))))
        yer += len(b)
    return out


def hazirla(ad):
    d = json.loads((KOK / "data" / "video" / "ikilem.json").read_text(encoding="utf-8"))[ad]
    for b in d["bolumler"]:
        b["satirlar"] = []
        for i, (a, k) in enumerate(zip(d["araclar"], b["kayit"])):
            km, risk, n = kayit(k)
            km, r = kisa_km(km) if km else "", f"{risk} risk"
            b["satirlar"].append({"etiket": a["etiket"] if b["buyuk"] == "km" else a["ad"], "risk": risk, "kaynak": n, "km": km, "buyuk": km if b["buyuk"] == "km" else r, "vurgu": r if b["buyuk"] == "km" else (b.get("vurgu") or ["", ""])[i] or km})
    return seslendir(d, ARA)


def seslendir(d, ara):
    """Cümleleri okutur, her sözcüğün ve [işaret]in zamanını çıkarır"""
    t, parca = .06, []
    for i, c in enumerate(d["cumleler"]):
        sozler = bol(c)
        okunan = " ".join(q for _, q, _ in sozler)
        if any(m in vurgu.ISARETLER for q in sozler for m in q[2]):
            adlar = [ys.okunur(k) for k in [*ys.ADLAR, *kv.KATI_KISALTMALAR] if re.search(rf"\b{re.escape(k)}\b", okunan)]
            x, hz, no = vurgu.en_canli(okunan, SES, adlar, d["okuma"][i] if "okuma" in d else None)
            x = vurgu.uygula(x, hz, vurgu.sozcuk_araliklari(sozler, soz_zamanlari(sozler, x, hz), x, hz))
            kusur = sk.kusurlar(ys.okunur(okunan), *(lambda q: (q[0], [], adlar, q[1]))(sk.dinle(x, hz)))
            if kusur:
                raise SystemExit(f"Vurgudan sonra ses bozuldu: {'; '.join(kusur)} | {okunan}")
            print(f"  vurgulu ses tamam (okuma {no}, canlılık {vurgu.oynaklik(x, hz):.1f}): {okunan}")
        else:
            x, hz = kv.kontrollu_sentezle(okunan, SES)
        k = [[g, round(t + b, 3)] for g, b in soz_zamanlari(sozler, x, hz)]
        son = t + len(x) / hz
        parca.append({"bas": round(t, 3), "ses_son": round(son, 3), "kelimeler": k, "isaret": {m: k[j][1] for j, q in enumerate(sozler) for m in q[2] if m not in vurgu.ISARETLER}, "dalga": x})
        t = son + ara[i]
    d.update(toplam=round(t, 2), fps=FPS, parcalar=parca)
    return d, hz


def metin(d):
    ayar = AYAR
    adres, hesap = ayar["adres"].replace("https://", "").rstrip("/"), "@" + ayar["instagram"].lstrip("@")
    et, (a, b) = " ".join("#" + h for h in d["hashtag"]), d["araclar"]
    soru = " mı, ".join(d["baslik"]) + " mı?"
    liste = "\n\n".join(f"{q['baslik']}:\n" + "\n".join(f"{i}️⃣ {s['etiket']}: " + ", ".join(x for x in (s["km"], f"{s['risk'].lower()} risk", f"{s['kaynak']} bağımsız kaynak") if x) for i, s in enumerate(q["satirlar"], 1)) for q in d["bolumler"])
    uyari = "Bilgiler sürücü deneyimleri ve usta yazılarından derlenmiştir; her araçta görülmez, ekspertiz yerine geçmez."
    foto = "\n" + " ".join(d["atif"])
    return f"""=== YouTube Shorts ===
Başlık:
{soru} #shorts

Açıklama:
Fiyatları aynı olsa siz hangisini tercih ederdiniz? Yorumlara 1 ya da 2 yazabilirsiniz.

{liste}

Tüm kronik sorunlar: {adres}
Instagram: {hesap}
{uyari}{foto}

{et} #shorts

=== Instagram Reels ===
Açıklama:
{soru}
Fiyatları aynı olsa siz hangisini tercih ederdiniz? Yorumlara 1 ya da 2 yazın 👇

{liste}

Almadan önce iki araçta da yağ seviyesini elle kontrol etmenizi ve test sürüşünde direksiyonu dinlemenizi öneririz.

Tüm kronik sorunlar: {adres} (bağlantı profilimizde)
{uyari}{foto}

{et}

=== Sabitlenecek yorum ===
1️⃣ {a['ad']}  2️⃣ {b['ad']}
Seçiminizi nedeniyle birlikte yazarsanız memnun oluruz. Bu araçlardan birini kullanıyorsanız kilometrenizi ve deneyiminizi de paylaşabilirsiniz.
"""


def uret(d, hz, ad, sayfa, fotolar, vurgulu, yazi, klasor, kareler=None):
    """scripts/tema/<sayfa>.html'i kare kare çizer, sesi ekler; kareler verilirse yalnız o saniyeleri çizer"""
    klasor.mkdir(parents=True, exist_ok=True)
    v = {**d, "parcalar": [{k: x for k, x in p.items() if k != "dalga"} for p in d["parcalar"]], "sayfa": sayfa, "vurgulu": vurgulu, "fotolar": [str(KOK / "data" / "video_foto" / f) for f in fotolar],
         "site": AYAR["ad"], "adres": AYAR["adres"].replace("https://", "").rstrip("/"), "logo": str(KOK / "data" / "logo" / "icon-512.png"),
         "uyari": ["Sürücü deneyimleri ve usta yazılarından derlendi. Ekspertiz yerine geçmez."] + d["atif"]}
    ortam = dict(os.environ)
    ortam.setdefault("NODE_PATH", subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip())
    with tempfile.TemporaryDirectory() as g:
        vf, kare = Path(g) / "veri.json", klasor / "deneme" if kareler else Path(g) / "kare"
        vf.write_text(json.dumps(v, ensure_ascii=False), encoding="utf-8")
        subprocess.run(["node", str(KOK / "scripts" / "tema" / "duz_uret.js"), str(vf), str(kare), *([kareler] if kareler else [])], check=True, env=ortam)
        print([(p["bas"], p["ses_son"], p["isaret"]) for p in v["parcalar"]], d["toplam"])
        if kareler:
            return
        wav, mp4 = Path(g) / "s.wav", klasor / f"{ad}.mp4"
        kv.ses_dosyasi({"toplam": d["toplam"], "parcalar": [{"ses_bas": p["bas"], "dalga": p["dalga"]} for p in d["parcalar"]]}, hz, wav)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{kare}/%05d.jpg", "-i", str(wav), "-vf", "scale=out_color_matrix=bt709:out_range=tv",
                        "-af", "highpass=f=70,acompressor=threshold=-20dB:ratio=2:attack=8:release=120,loudnorm=I=-14:TP=-1.5:LRA=11", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-shortest", "-movflags", "+faststart", str(mp4)], check=True)
    (klasor / f"{ad}.txt").write_text(yazi, encoding="utf-8")
    print(mp4)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ad")
    ap.add_argument("--cikti", default=str(KOK / "videolar" / "ikilem"))
    ap.add_argument("--kareler", help="yalnız bu saniyeler çizilir (deneme), ör. 1.2,5")
    a = ap.parse_args()
    d, hz = hazirla(a.ad)
    uret(d, hz, a.ad, "ikilem", d["foto"], [q["ad"] for q in d["araclar"]], metin(d), Path(a.cikti), a.kareler)
