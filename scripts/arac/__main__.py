"""Araç modelini Blender'da kurar ve görüntü alır (bpy, numpy, scipy ister; README'de "Gerçek 3B araç modeli").

  python -m arac kur ec3 ec3.blend
  python -m arac bak ec3.blend goruntu.png --bakis -40,11,9.2,27 --boy 1920x1080 --ornek 56 [--ac 1]
  python -m arac pisir ec3 ec3.blend veri.json film.blend     (veri.json: kisa_video.py --veri)
  python -m arac cek film.blend KLASOR [--boy 720x1280] [--ornek 8] [--kareler 0:1598:1]

bakis: yön (0 ön, 90 sol yan, 180 arka), yükseklik açısı, uzaklık (m), görüş açısı ve istenirse hedef nokta z,x,y
"""
import argparse
import importlib
import json

import numpy as np


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    k = p.add_subparsers(dest="is_", required=True)
    a = k.add_parser("kur")
    a.add_argument("arac")
    a.add_argument("cikti")
    b = k.add_parser("bak")
    b.add_argument("dosya")
    b.add_argument("cikti")
    b.add_argument("--bakis", default="-40,11,9.2,27")
    b.add_argument("--boy", default="1280x720")
    b.add_argument("--ornek", type=int, default=24)
    b.add_argument("--ac", type=float, default=0, help="parçaların açılma oranı, 0-1")
    c = k.add_parser("pisir")
    for q in ("arac", "dosya", "veri", "cikti"):
        c.add_argument(q)
    c = k.add_parser("cek")
    c.add_argument("dosya")
    c.add_argument("cikti")
    c.add_argument("--boy", default="720x1280")
    c.add_argument("--ornek", type=int, default=8)
    c.add_argument("--kareler", default="", help="bas:son:adım, 12,40,95 ya da anahtar (yalnız gerekli kareler; kalanını ara.py doldurur)")
    c.add_argument("--cekirdek", type=int, default=0)
    c.add_argument("--parca", default="0/1", help="i/n: işi n süreç bölüşür, bu süreç her n kareden i. olanı çizer (4 çekirdekte 4 süreç, --cekirdek 1)")
    o = p.parse_args()
    import bpy

    from . import sahne as s
    if o.is_ == "pisir":
        from . import film
        bpy.ops.wm.open_mainfile(filepath=o.dosya)
        with open(o.veri, encoding="utf-8") as f:
            veri = json.load(f)
        m = importlib.import_module(f".{o.arac}film", __package__)
        print(f"{o.cikti}: {film.pisir(m.kur(veri, json.loads(bpy.context.scene['bilgi'])), veri, o.cikti)} kare")
        return
    if o.is_ == "cek":
        from . import film
        bpy.ops.wm.open_mainfile(filepath=o.dosya)
        sc = bpy.context.scene
        if o.cekirdek:
            sc.render.threads_mode, sc.render.threads = "FIXED", o.cekirdek
        q = [int(x) for x in o.kareler.split(",")] if "," in o.kareler or o.kareler.isdigit() else range(sc.frame_end + 1)[slice(*(int(x) if x else None for x in o.kareler.split(":")))] if ":" in o.kareler else range(sc.frame_end + 1)
        if o.kareler == "anahtar":
            with open(f"{o.cikti}/film.json", encoding="utf-8") as f:
                j = json.load(f)
            q = list(zip(j["anahtar"], j["ornek"], j["olcek"]))
        i, k = map(int, o.parca.split("/"))
        q = list(q)[i::k]
        film.cek(o.cikti, q, *map(int, o.boy.split("x")), o.ornek)
        return
    if o.is_ == "bak":
        bpy.ops.wm.open_mainfile(filepath=o.dosya)
        f = [float(q) for q in o.bakis.split(",")]
        s.ac(o.ac)
        s.kamera(*f[:4], tuple(f[4:7]) if len(f) > 4 else (0, 0, .72))
        s.ciz(o.cikti, *map(int, o.boy.split("x")), o.ornek)
        return
    m = importlib.import_module(f".{o.arac}", __package__)
    g = m.kur()
    s.temizle()
    s.studyo(alt=((.03, .08, .34), (.07, .15, .46)))   # yerden yansıyan ışık videonun mavi zemininden gelir

    def mal(ad):
        if ad == "hvkablo":
            return s.akim(ad, m.BOYA[ad][0], "#ffe9c8")
        return s.cam(ad, *m.CAM[ad]) if ad in m.CAM else s.malzeme(ad, m.BOYA[ad][0], **m.BOYA[ad][1])
    for ad, kat, ml, ag, tek in g.parca:
        if not len(ag.T):
            continue
        if np.isnan(ag.P).any() or np.isnan(ag.N).any():
            raise SystemExit(f"{ad}: geçersiz nokta")
        s.cift(ad, ag, mal(ml), tek, kat=kat)
    for kat, yer, R in g.plaka:
        y = s.yazi("yazi " + kat, "CARONIC", .088, mal("yazi"), np.array(yer) + np.asarray(R) @ [.016, -.002, .0068], R)
        y["katman"], y["yan"] = kat, 0
    for ad, kat, metin, boy, ml, yer, R in g.yazilar:
        y = s.yazi(ad, metin, boy, mal(ml), yer, R, .0002)
        y["katman"], y["yan"] = kat, 0
    bpy.context.scene["bilgi"] = json.dumps(g.bilgi)
    bpy.ops.wm.save_as_mainfile(filepath=o.cikti)
    print(f"{o.cikti}: {len(g.parca)} parça, {sum(len(q[3].T) for q in g.parca)} üçgen")


main()
