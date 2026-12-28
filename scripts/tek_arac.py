#!/usr/bin/env python3
"""Tek araç videosu: gerçek fotoğraf, numaralı sorun noktaları, temsili uyarı ekranı. Tanım: data/video/tek.json

  python3 scripts/tek_arac.py golf-8-1-5-etsi [--cikti KLASOR]     video ve paylaşım metni
  python3 scripts/tek_arac.py golf-8-1-5-etsi --kareler 1.2,5      yalnız deneme kareleri
Fotoğraf kuralları ikilem videolarıyla aynıdır (scripts/ikilem.py).
"""
import argparse
import json
import re
from pathlib import Path

import ikilem as ik

KOK = ik.KOK
SOZCUK = {"sorun": ("sorun", "sorunu", "soruna", "sorunlardan"), "konu": ("konu", "konuyu", "konuya", "konulardan")}   # listede arıza olmayan madde varsa tanıma "sozcuk": "konu" yazılır
ARA, KAPANIS = .38, 2.6   # sorunlar arasındaki ve konuşma bittikten sonraki süre (sn)


def kayit(marka, k):
    """Araç ya da motor ailesi kaydı: (km aralığı, risk, bağımsız kaynak sayısı)"""
    if "aile" not in k:
        return ik.kayit([marka, k["model"], k["motor"], k["sorun"]])
    for a in json.loads((KOK / "data" / "araclar.json").read_text(encoding="utf-8"))["aileler"]:
        for s in a["kronik_sorunlar"] if a["id"] == k["aile"] else []:
            if s["sorun_adi"] == k["sorun"]:
                return ik.ozet(s)
    raise SystemExit(f"Kayıt bulunamadı: {k}")


def kisaltmalar(d):
    """Seslendirilecek motor, şanzıman ve kasa kısaltmaları. Charon bunları hangi yazımla verilirse verilsin anlamsız tek sözcük gibi okuyor (TSI = "teseyi")."""
    return [q for c in d["cumleler"] for _, q, _ in ik.bol(c) if re.search(r"\b((e|Eco)?TSI|TFSI|TDI|TCe|dCi|CRDi|DSG|EDC|EGR|DPF|Mk\d)\b|tesei|tedei|desege|emka", q)]


def hazirla(ad):
    d = json.loads((KOK / "data" / "video" / "tek.json").read_text(encoding="utf-8"))[ad]
    for q in d["sorunlar"]:
        km, q["risk"], q["kaynak"] = kayit(d["marka"], q["kayit"])
        q["km"] = ik.kisa_km(km) if km else ""
    if (k := kisaltmalar(d)) and not d.get("kisaltma_onayli"):
        raise SystemExit(f"Seslendirmede kısaltma var: {', '.join(k)}. Ekranda kalsın, ses düz Türkçe söylesin (1.6 TDI -> bir altı dizel).")
    return ik.seslendir(d, [ARA] * (len(d["cumleler"]) - 1) + [KAPANIS])


def metin(d):
    adres, hesap = ik.AYAR["adres"].replace("https://", "").rstrip("/"), "@" + ik.AYAR["instagram"].lstrip("@")
    et, n = " ".join("#" + h for h in d["hashtag"]), len(d["sorunlar"])
    yalin, i_hali, e_hali, den = SOZCUK[d.get("sozcuk", "sorun")]
    ek = "".join(f"\n\n{x}" for x in d.get("ek", []))
    liste = "\n".join(f"{i}️⃣ {q['kisa']}: " + ", ".join(x for x in (q["km"], f"{q['risk'].lower()} risk", f"{q['kaynak']} bağımsız kaynak") if x) for i, q in enumerate(d["sorunlar"], 1))
    alt = "Bilgiler sürücü deneyimleri ve usta yazılarından derlenmiştir; her araçta görülmez, ekspertiz yerine geçmez.\n" + " ".join(d["atif"])
    return f"""=== YouTube Shorts ===
Başlık:
{d.get('yt') or f"{d['arac']} almadan önce bilinmesi gereken {n} {yalin}"} #shorts

Açıklama:
{d['arac']} için {'sürücülerin bildirdiği' if yalin == 'sorun' else 'bilinmesi gereken'} {n} {i_hali} derledik.

{liste}{ek}

{d['oneri']}

Tüm kronik sorunlar: {adres}
Instagram: {hesap}
{alt}

{et} #shorts

Etiketler (YouTube "Etiketler" alanı):
{", ".join(d["youtube_etiket"])}

=== Instagram Reels ===
Açıklama:
{d.get('ig') or f"{d['arac']} almadan önce bu {n} {e_hali} bakın 👇"}

{liste}{ek}

{d['oneri']}

Bu aracı kullanıyorsanız deneyiminizi yorumlarda paylaşabilir, almayı düşünen bir arkadaşınıza gönderebilirsiniz.

Tüm kronik sorunlar: {adres} (bağlantı profilimizde)
{alt}

{et}

=== Sabitlenecek yorum ===
{d['arac']} kullanıyorsanız kilometrenizi ve bu {den} hangisini yaşadığınızı yazabilirsiniz. Sorunsuz kullananların deneyimi de bizim için değerli.
"""


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ad")
    ap.add_argument("--cikti", default=str(KOK / "videolar" / "tek"))
    ap.add_argument("--kareler", help="yalnız bu saniyeler çizilir (deneme), ör. 1.2,5")
    a = ap.parse_args()
    d, hz = hazirla(a.ad)
    ik.uret(d, hz, a.ad, "tek", [d["foto"]], [d["arac"].split()[0]], metin(d), Path(a.cikti), a.kareler)
