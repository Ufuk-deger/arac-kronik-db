"""Araç modelini Blender'da kurar ve görüntü alır (bpy, numpy, scipy ister; README'de "Gerçek 3B araç modeli").

  python -m arac kur ec3 ec3.blend
  python -m arac bak ec3.blend goruntu.png --bakis -40,11,9.2,27 --boy 1920x1080 --ornek 56 [--ac 1]

bakis: yön (0 ön, 90 sol yan, 180 arka), yükseklik açısı, uzaklık (m), görüş açısı ve istenirse hedef nokta z,x,y
"""
import argparse
import importlib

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
    o = p.parse_args()
    import bpy

    from . import sahne as s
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
    s.studyo()

    def mal(ad):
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
    bpy.ops.wm.save_as_mainfile(filepath=o.cikti)
    print(f"{o.cikti}: {len(g.parca)} parça, {sum(len(q[3].T) for q in g.parca)} üçgen")


main()
