#!/usr/bin/env python3
"""Karşılaştırma videosu: iki araç, test ve üretici rakamları, sonda özet tablo. Tanım: data/video/karsilastirma.json

  python3 scripts/karsilastirma.py togg-t10x-torres-evx [--cikti KLASOR]     video ve paylaşım metni
  python3 scripts/karsilastirma.py togg-t10x-torres-evx --kareler 1.2,5      yalnız deneme kareleri
Her rakamın en az 2 ayrı siteden kaynağı olur; testi yapan kanalın adı videoda ve metinde geçmez, 'bağımsız test' yazılır.
"""
import argparse
import json
from pathlib import Path

import ikilem as ik
import tek_arac

KOK = ik.KOK
ACILIS, ARA, KAPANIS = .4, .85, 3.2   # açılıştan sonraki, başlıklar arasındaki (rozet okunsun) ve konuşma bittikten sonraki süre (sn)


def denetle(b):
    """Kaynağı eksik ya da rakamı tutarsız başlığı durdurur"""
    for u in b["kaynaklar"]:
        if len({ik.alan_adi(x) for x in u}) < 2:
            raise SystemExit(f"Araç başına en az 2 bağımsız kaynak gerekir: {b['baslik']}")
    if "deger" not in b:
        return
    for x, y in b["deger"] if b["tur"] == "boyut" else [b["deger"]]:
        ondeki = b["onde"] if b["tur"] == "boyut" or b.get("basabas") else 0 if x > y else 1
        if b["onde"] != ondeki or max(x, y) > b["olcek"]:
            raise SystemExit(f"Öndeki araç ya da ölçek yanlış: {b['baslik']}")
    if b.get("basabas") and abs(b["deger"][0] - b["deger"][1]) > .03 * max(b["deger"]):
        raise SystemExit(f"Fark başa baş denecek kadar küçük değil: {b['baslik']}")
    if "rozet" in b and b["rozet"] != f"{abs(b['deger'][0] - b['deger'][1])} {b['birim']} fark":
        raise SystemExit(f"Rozetteki fark yanlış: {b['rozet']}")
    for i, f in enumerate(b["fark"] if b["tur"] == "gercek" else []):   # fabrika menzilinden kayıp
        if f != f"%{round(100 * (1 - b['deger'][i] / b['fabrika'][i]))} az":
            raise SystemExit(f"Yüzde yanlış: {f}")


def hazirla(ad):
    d = json.loads((KOK / "data" / "video" / "karsilastirma.json").read_text(encoding="utf-8"))[ad]
    for b in d["bolumler"]:
        denetle(b)
    if k := tek_arac.kisaltmalar(d):
        raise SystemExit(f"Seslendirmede kısaltma var: {', '.join(k)}")
    return ik.seslendir(d, [ACILIS] + [ARA] * (len(d["cumleler"]) - 3) + [.35, KAPANIS])


def metin(d):
    adres, hesap = ik.AYAR["adres"].replace("https://", "").rstrip("/"), "@" + ik.AYAR["instagram"].lstrip("@")
    et = " ".join("#" + h for h in d["hashtag"])
    liste = "\n".join(f"{i}️⃣ {q['liste']}" for i, q in enumerate(d["bolumler"], 1))
    alt = "\n".join(d["aciklama"]) + "\n" + " ".join(d["atif"])
    return f"""=== YouTube Shorts ===
Başlık:
{d['yt']} #shorts

Açıklama:
{d['giris']}

{liste}

{d['videoNot']}
Tüm kronik sorunlar: {adres}
Instagram: {hesap}

{alt}

{et} #shorts

Etiketler (YouTube "Etiketler" alanı):
{", ".join(d["youtube_etiket"])}

=== Instagram Reels ===
Açıklama:
{d['ig']}

{liste}

{d['soru']}

{d['videoNot']}
Tüm kronik sorunlar: {adres} (bağlantı profilimizde)

{alt}

{et}

=== Sabitlenecek yorum ===
{d['yorum']}
"""


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ad")
    ap.add_argument("--cikti", default=str(KOK / "videolar" / "karsilastirma"))
    ap.add_argument("--kareler", help="yalnız bu saniyeler çizilir (deneme), ör. 1.2,5")
    a = ap.parse_args()
    d, hz = hazirla(a.ad)
    ik.uret(d, hz, a.ad, "kars", d["foto"], [x.split()[-2] for x in d["arac"]], metin(d), Path(a.cikti), a.kareler)
