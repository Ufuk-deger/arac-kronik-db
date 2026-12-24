#!/usr/bin/env python3
"""İkilem videosu: iki aracı karşılaştırır, izleyiciye '1 mi, 2 mi' diye sorar. Tanım: data/video/ikilem.json

  python3 scripts/ikilem.py corolla-egea --foto a.webp b.webp [--atif "..."] [--cikti KLASOR]     video ve paylaşım metni
  python3 scripts/ikilem.py corolla-egea --foto a.webp b.webp --kareler 1.2,5                     yalnız deneme kareleri
Fotoğraflar arka planı silinmiş (saydam) olmalı: scripts/foto_hazirla.py. Yalnız yayın izni açık olanlar kullanılır, atıf kapanışta yazılır.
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
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np  # noqa: E402

import kisa_video as kv  # noqa: E402
import yerel_ses as ys  # noqa: E402

KOK = kv.KOK
SES = "tr-TR-Chirp3-HD-Charon"
AYAR = json.loads(kv.su.AYAR_DOSYASI.read_text(encoding="utf-8"))
ARA = (.28, .30, .30, 2.3)   # bölümlerden sonraki boşluk (sn)
FPS = 60


def kayit(k):
    """data/araclar.json'daki kayıt: (km aralığı ya da '', risk, bağımsız kaynak sayısı). En az 2 ayrı alan adı gerekir"""
    marka, model, motor, sorun = k
    for q in json.loads((KOK / "data" / "araclar.json").read_text(encoding="utf-8"))["arac_listesi"]:
        if (q["marka"], q["model"], q["motor"]) == (marka, model, motor):
            for s in q["kronik_sorunlar"]:
                if s["sorun_adi"] == sorun:
                    n = len({".".join(urlparse(u if isinstance(u, str) else u["url"]).netloc.split(".")[-2:]) for u in s["kaynaklar"]})
                    if n < 2:
                        raise SystemExit(f"En az 2 bağımsız kaynak gerekir: {k}")
                    return s.get("tahmini_km_araligi", ""), s["risk_seviyesi"], n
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
    import ses_kontrol as sk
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
    t, parca = .06, []
    for i, c in enumerate(d["cumleler"]):
        sozler = bol(c)
        x, hz = kv.kontrollu_sentezle(" ".join(q for _, q, _ in sozler), SES)
        k = [[g, round(t + b, 3)] for g, b in soz_zamanlari(sozler, x, hz)]
        son = t + len(x) / hz
        parca.append({"bas": round(t, 3), "ses_son": round(son, 3), "kelimeler": k, "isaret": {m: k[j][1] for j, q in enumerate(sozler) for m in q[2]}, "dalga": x})
        t = son + ARA[i]
    d.update(toplam=round(t, 2), fps=FPS, parcalar=parca)
    return d, hz


def metin(d, atif):
    ayar = AYAR
    adres, hesap = ayar["adres"].replace("https://", "").rstrip("/"), "@" + ayar["instagram"].lstrip("@")
    et, (a, b) = " ".join("#" + h for h in d["hashtag"]), d["araclar"]
    soru = " mı, ".join(d["baslik"]) + " mı?"
    liste = "\n\n".join(f"{q['baslik']}:\n" + "\n".join(f"{i}️⃣ {s['etiket']}: " + ", ".join(x for x in (s["km"], f"{s['risk'].lower()} risk", f"{s['kaynak']} bağımsız kaynak") if x) for i, s in enumerate(q["satirlar"], 1)) for q in d["bolumler"])
    uyari = "Bilgiler sürücü deneyimleri ve usta yazılarından derlenmiştir; her araçta görülmez, ekspertiz yerine geçmez."
    foto = f"\n{atif}" if atif else ""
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


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ad")
    ap.add_argument("--foto", nargs=2, required=True)
    ap.add_argument("--atif", default="", help="fotoğraf atfı; '|' satır ayırır")
    ap.add_argument("--cikti", default=str(KOK / "videolar" / "ikilem"))
    ap.add_argument("--kareler", help="yalnız bu saniyeler çizilir (deneme), ör. 1.2,5")
    a = ap.parse_args()
    d, hz = hazirla(a.ad)
    klasor, ayar = Path(a.cikti), AYAR
    klasor.mkdir(parents=True, exist_ok=True)
    v = {**d, "parcalar": [{k: x for k, x in p.items() if k != "dalga"} for p in d["parcalar"]], "site": ayar["ad"], "adres": ayar["adres"].replace("https://", "").rstrip("/"), "logo": str(KOK / "data" / "logo" / "icon-512.png"),
         "uyari": ["Sürücü deneyimleri ve usta yazılarından derlendi. Ekspertiz yerine geçmez."] + [s for s in a.atif.split("|") if s]}
    for q, f in zip(v["araclar"], a.foto):
        q["dosya"] = str(Path(f).resolve())
    ortam = dict(os.environ)
    ortam.setdefault("NODE_PATH", subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip())
    with tempfile.TemporaryDirectory() as g:
        vf, kare = Path(g) / "veri.json", klasor / "deneme" if a.kareler else Path(g) / "kare"
        vf.write_text(json.dumps(v, ensure_ascii=False), encoding="utf-8")
        subprocess.run(["node", str(KOK / "scripts" / "tema" / "ikilem_uret.js"), str(vf), str(kare), *([a.kareler] if a.kareler else [])], check=True, env=ortam)
        print([(p["bas"], p["ses_son"], p["isaret"]) for p in v["parcalar"]], d["toplam"])
        if a.kareler:
            return
        wav, mp4 = Path(g) / "s.wav", klasor / f"{a.ad}.mp4"
        kv.ses_dosyasi({"toplam": d["toplam"], "parcalar": [{"ses_bas": p["bas"], "dalga": p["dalga"]} for p in d["parcalar"]]}, hz, wav)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{kare}/%05d.jpg", "-i", str(wav), "-vf", "scale=out_color_matrix=bt709:out_range=tv",
                        "-af", "highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-14:TP=-1.5:LRA=7", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-shortest", "-movflags", "+faststart", str(mp4)], check=True)
    (klasor / f"{a.ad}.txt").write_text(metin(d, a.atif.replace("|", " ")), encoding="utf-8")
    print(mp4)


if __name__ == "__main__":
    main()
