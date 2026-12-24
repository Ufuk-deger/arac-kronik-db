"""Blender'daki araç modelinden film karesi üretir: hareket, kamera ve ışık değerleri önce bütün karelere yazılır (pisir), sonra kareler sırayla çizilir (cek).

Aracın sahne düzeni ayrı modüldedir (ör. ec3film.py): kur(veri, bilgi) -> Kurgu. Yazılar burada yoktur; onları tema sayfası üstüne koyar.
"""
import json
import math
from pathlib import Path

import bpy
import mathutils
import numpy as np

from . import sahne as s
from .film_bilgi import ozet

KARE = 30
C = np.eye(4)[[2, 0, 1, 3]]   # araç ekseni (x, y, z) -> Blender (z, x, y)


def yum(x):
    x = np.clip(x, 0, 1)
    return x * x * x * (x * (x * 6 - 15) + 10)


def gec(t, a, b):
    """a'da 0, b'de 1; iki ucu yumuşak"""
    return float(yum((t - a) / (b - a)))


def var(t, a, b, c, d):
    """a-b arasında gelir, c-d arasında gider"""
    return gec(t, a, b) * (1 - gec(t, c, d))


def ot(*v):
    M = np.eye(4)
    M[:3, 3] = v
    return M


def don(eksen, der, pivot=(0, 0, 0)):
    """eksen: 0 x, 1 y, 2 z ya da birim vektör; der derece"""
    e = np.eye(3)[eksen] if isinstance(eksen, int) else np.asarray(eksen, float)
    R = np.array(mathutils.Matrix.Rotation(math.radians(der), 3, mathutils.Vector(e)))
    M = np.eye(4)
    M[:3, :3], p = R, np.asarray(pivot, float)
    M[:3, 3] = p - R @ p
    return M


class Kurgu:
    """poz(kat, yan, t) -> 4x4 (araç ekseni) · gor(kat, yan, t) -> bool · deger(t) -> {ad: sayı} · cekim: kamera listesi · nokta(t) -> {ad: araç ekseninde nokta}"""
    poz = gor = deger = nokta = None
    bilgi = {}   # yazı katmanına: inis (açılışın bitişi), etiket (parça adları), ariza (arıza anları)
    agir = {}   # katman ya da malzeme değeri -> kare başına sayılacak en çok kayma (px): kendi ekseninde dönen, akan ama yeri değişmeyen şeyler
    sicrama = ()   # bir karede birden değişen değerler: iki yanı da çizilir, arası hesaplanmaz
    cekim = isik = ()   # isik: [(ad, yer, hedef, boy, güç(t))], Blender ekseninde
    sarsinti = staticmethod(lambda t: (0, 0, 0))


def kamera(cekim, t):
    """Her çekim kendi içinde yavaşça süzülür; geçişte iki süzülme birbirine karışır. acil: geçişin ortasında kamera ne kadar geri açılır"""
    q = None
    for k in cekim:
        u = float(yum((t - k["t"]) / k["T"])) if k.get("T") else 1.0
        if u <= 0:
            break
        x = t - k["t"] - k.get("T", 0)
        p = np.array([k["az"] + k.get("daz", 0) * x, k["el"] + k.get("del", 0) * x, math.log(k["d"]) + k.get("dd", 0) * x, *k["h"], k.get("kay", 0), math.log(k.get("f", 8))])
        if q is None:
            q = p
            continue
        q = q + (p - q) * u
        w = float(np.clip((t - k["t"]) / k["T"], 0, 1))
        q[2] += k.get("acil", 0) * math.sin(math.pi * w) ** 2
        q[1] += k.get("yay", 0) * math.sin(math.pi * w) ** 2
    q[2], q[7] = math.exp(q[2]), math.exp(q[7])
    return q


def egri(kim, yol, no, v, tur="LINEAR"):
    """Bir özelliğin her karedeki değeri"""
    a = kim.animation_data or kim.animation_data_create()
    if not a.action:
        e = bpy.data.actions.new(kim.name)
        a.action = e
        a.action_slot = e.slots.new(id_type=kim.id_type, name=kim.name[:60])
        e.layers.new("k").strips.new(type="KEYFRAME")
    e = a.action
    fc = e.layers[0].strips[0].channelbag(a.action_slot, ensure=True).fcurves.new(yol, index=no)
    v = np.asarray(v, float)
    al = np.ones(len(v), bool)
    al[1:-1] = (np.abs(v[1:-1] - v[:-2]) > 1e-9) | (np.abs(v[1:-1] - v[2:]) > 1e-9)
    f = np.nonzero(al)[0]
    fc.keyframe_points.add(len(f))
    fc.keyframe_points.foreach_set("co", np.stack([f, v[f]], 1).ravel())
    fc.keyframe_points.foreach_set("interpolation", np.full(len(f), {"CONSTANT": 0, "LINEAR": 1}[tur]))
    fc.update()


def kayma(hareket, yer, Q, tg, kay):
    """Ardışık iki kare arasında ekranda görünen noktaların en büyük kayması (720 genişlikte piksel)"""
    n = len(yer)
    R = np.array([np.array(mathutils.Quaternion(q).to_matrix()) for q in Q])
    son = np.zeros(n - 1)
    for M, g, nok, tavan in hareket:
        w = np.einsum("nij,pj->npi", M[:, :3, :3], nok) + M[:, None, :3, 3] - yer[:, None]
        w = np.einsum("nji,npj->npi", R, w)
        z = np.maximum(-w[..., 2], .05)
        x, y = w[..., 0] / z / (2 * tg) * 1280, (w[..., 1] / z / (2 * tg) - kay[:, None]) * 1280
        ic = (w[..., 2] < -.05) & (np.abs(x) < 380) & (np.abs(y) < 670) & (g[:, None] < .5)
        f = np.where(ic[1:] | ic[:-1], np.hypot(np.diff(x, axis=0), np.diff(y, axis=0)), 0).max(1)
        gorun = (g[1:] != g[:-1]) & (ic[1:] | ic[:-1]).any(1)
        son = np.maximum(son, np.where(gorun, 1e3, f if tavan is None else np.minimum(f, tavan)))
    return son


def anahtar_sec(kay, px=18.0, en_cok=8):
    """Çizilecek kareler: aralarındaki kayma px'i geçmeyecek kadar seyrek. Kalanları ara.py komşularından hesaplar."""
    a = [0]
    while a[-1] < len(kay):
        k, t = a[-1], 0.0
        i = k
        while i < len(kay) and i - k < en_cok and (i == k or t + kay[i] <= px):
            t += kay[i]
            i += 1
            if t > px:
                break
        a.append(i)
    return a


DUGUM = {"isik": "Emission Strength", "irenk": "Emission Color", "renk": "Base Color"}


def pisir(k, veri, cikti):
    """Açık sahneye bütün hareketi yazar ve kaydeder; yanına yazı katmanı için ekran noktalarını koyar"""
    sc = bpy.context.scene
    n = round(veri["toplam"] * KARE)
    T = np.arange(n) / KARE
    sc.frame_start, sc.frame_end, sc.render.fps = 0, n - 1, KARE
    grup = {}
    for o in bpy.data.objects:
        if o.get("katman") is not None:
            grup.setdefault((o["katman"], o.get("yan", 0)), []).append(o)
    hareket = []
    for (kat, yan), l in grup.items():
        M = np.array([C @ k.poz(kat, yan, t) @ C.T for t in T])
        if np.abs(M - np.eye(4)).max() > 1e-7:
            b = bpy.data.objects.new(f"g {kat} {yan}", None)
            sc.collection.objects.link(b)
            b.rotation_mode = "QUATERNION"
            for o in l:
                o.parent = b
            Q = [mathutils.Matrix(m[:3, :3].tolist()).to_quaternion() for m in M]
            for i in range(1, n):
                if Q[i].dot(Q[i - 1]) < 0:
                    Q[i].negate()
            Q = np.array([list(q) for q in Q])
            for i in range(3):
                egri(b, "location", i, M[:, i, 3])
            if np.abs(Q - Q[:1]).max() > 1e-9:
                for i in range(4):
                    egri(b, "rotation_quaternion", i, Q[:, i])
        g = np.array([0.0 if k.gor(kat, yan, t) else 1.0 for t in T])
        if g.any():
            egri(l[0], "hide_render", 0, g, "CONSTANT")
            a = l[0].animation_data
            for o in l[1:]:
                o.animation_data_create().action = a.action
                o.animation_data.action_slot = a.action_slot
        nok = np.array([o.matrix_basis @ mathutils.Vector(q) for o in l for q in o.bound_box])
        nok = nok[np.linspace(0, len(nok) - 1, min(len(nok), 160)).astype(int)]
        hareket.append((M, g, nok, k.agir.get(kat)))
    D = [k.deger(t) for t in T]
    for ad in D[0]:
        m, ne = ad.rsplit(".", 1)
        t = bpy.data.materials[m].node_tree
        v = np.array([q[ad] for q in D], float)
        if ne in DUGUM:
            u = t.nodes["Principled BSDF"].inputs[DUGUM[ne]]
            y = f'nodes["Principled BSDF"].inputs[{list(t.nodes["Principled BSDF"].inputs).index(u)}].default_value'
            if v.ndim == 1:
                egri(t, y, 0, v)
            else:
                for i in range(3):
                    egri(t, y, i, v[:, i])
        else:
            egri(t, f'nodes["{ne}"].outputs[0].default_value', 0, v)
    for ad, yer, hedef, boy, guc in k.isik:
        o = s.alan_isik(ad, yer, hedef, boy, 1, .5)
        egri(o.data, "energy", 0, [guc(t) for t in T])
        egri(o, "hide_render", 0, [float(guc(t) < .01) for t in T], "CONSTANT")
    # kamera
    kam = s.kamera(0, 0, 5, 28)
    kam.rotation_mode = "QUATERNION"
    kd = kam.data
    kd.clip_start, kd.clip_end, kd.dof.use_dof = .05, 200, True
    K = np.array([kamera(k.cekim, t) for t in T])
    yer, Q, iz = [], [], []
    tg = math.tan(math.radians(14))
    for i, t in enumerate(T):
        az, el, uz = math.radians(K[i, 0]), math.radians(K[i, 1]), K[i, 2]
        h = K[i, 3:6]
        p = h + uz * np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)]) + np.asarray(k.sarsinti(t))
        q = (mathutils.Vector(h) - mathutils.Vector(p)).to_track_quat("-Z", "Y")
        if Q and q.dot(Q[-1]) < 0:
            q.negate()
        yer.append(p)
        Q.append(q)
        R = np.array(q.to_matrix())
        e = {}
        for ad, v in k.nokta(t).items():
            w = R.T @ (np.array([v[2], v[0], v[1]]) - p)
            e[ad] = [round(float((w[0] / -w[2] / (2 * tg)) * 1920 + 540), 1), round(float(960 - (w[1] / -w[2] / (2 * tg) - K[i, 6]) * 1920), 1), int(w[2] < 0)]
        iz.append(e)
    yer, Q = np.array(yer), np.array([list(q) for q in Q])
    for i in range(3):
        egri(kam, "location", i, yer[:, i])
    for i in range(4):
        egri(kam, "rotation_quaternion", i, Q[:, i])
    egri(kd, "shift_y", 0, K[:, 6])
    egri(kd, "dof.focus_distance", 0, K[:, 2])
    egri(kd, "dof.aperture_fstop", 0, K[:, 7])
    kay = kayma(hareket, yer, Q, tg, K[:, 6])
    for ad, px in k.agir.items():
        if ad in D[0]:
            v = np.array([q[ad] for q in D], float)
            kay = np.maximum(kay, np.where(v[:-1] > .05 * v.max(), px, 0))
    for ad in k.sicrama:
        v = np.array([q[ad] for q in D], float).reshape(n, -1)
        kay = np.where(np.abs(np.diff(v, axis=0)).max(1) > .2 * np.ptp(v, axis=0).max(), 1e3, kay)
    anahtar = anahtar_sec(kay)
    hiz = np.r_[kay, 0]   # hızlı akan karede örnek azaltılır (bulanık), uzak planda artırılır (kenarlar ince)
    ornek = [4 if 15 < hiz[f] < 1e3 else 8 if K[f, 2] > 9 else 6 for f in anahtar]
    olcek = [50 if 45 < hiz[f] < 1e3 else 65 if 22 < hiz[f] < 1e3 else 85 if K[f, 2] > 9 else 75 for f in anahtar]   # hareket bulanıklığı zaten 11 pikselden geniş: küçük çizilip büyütülür
    Path(cikti).with_suffix(".json").write_text(json.dumps({"ozet": ozet(veri), "kare": n, "anahtar": anahtar, "ornek": ornek, "olcek": olcek, "iz": iz, **k.bilgi}, ensure_ascii=False), encoding="utf-8")
    bpy.ops.wm.save_as_mainfile(filepath=str(cikti))
    return n


def temiz_saydamlik(sc):
    """Çizicinin gürültü temizleyicisi saydamlığa dokunmaz; az örnekte camlar ve kenarlar kumlu kalır. Saydamlık burada ayrıca temizlenir."""
    g = bpy.data.node_groups.new("saydamlik", "CompositorNodeTree")
    g.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    n = {a: g.nodes.new(t) for a, t in (("k", "CompositorNodeRLayers"), ("b", "CompositorNodeCombineColor"), ("t", "CompositorNodeDenoise"), ("a", "CompositorNodeSeparateColor"), ("s", "CompositorNodeSetAlpha"), ("o", "NodeGroupOutput"))}
    n["k"].scene = sc
    for i in range(3):
        g.links.new(n["k"].outputs["Alpha"], n["b"].inputs[i])
    n["t"].inputs["HDR"].default_value = False
    n["s"].inputs["Type"].default_value = "Replace Alpha"
    g.links.new(n["b"].outputs[0], n["t"].inputs["Image"])
    g.links.new(n["t"].outputs[0], n["a"].inputs[0])
    g.links.new(n["k"].outputs["Image"], n["s"].inputs["Image"])
    g.links.new(n["a"].outputs[0], n["s"].inputs["Alpha"])
    g.links.new(n["s"].outputs[0], n["o"].inputs[0])
    sc.compositing_node_group, sc.render.use_compositing, sc.render.compositor_device, sc.render.compositor_denoise_device = g, True, "CPU", "CPU"


def buyut(y, en, boy):
    import cv2
    a = cv2.imread(str(y), cv2.IMREAD_UNCHANGED).astype(np.float32)
    a[..., :3] *= a[..., 3:] / 255
    a = np.clip(cv2.resize(a, (en, boy), interpolation=cv2.INTER_CUBIC), 0, 255)
    a[..., :3] *= 255 / np.maximum(a[..., 3:], .5)
    cv2.imwrite(str(y), np.clip(a + .5, 0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 1])


def cek(klasor, kareler, en=720, boy=1280, ornek=12, bulanik=.5):
    """Klasörde olmayan kareleri çizer; yarıda kesilirse kaldığı yerden sürer"""
    klasor = Path(klasor)
    klasor.mkdir(parents=True, exist_ok=True)
    sc = bpy.context.scene
    r, c = sc.render, sc.cycles
    r.engine, r.resolution_x, r.resolution_y, r.film_transparent, r.use_persistent_data = "CYCLES", en, boy, True, True
    c.device, c.samples, c.use_denoising, c.denoiser = "CPU", ornek, True, "OPENIMAGEDENOISE"
    c.denoising_prefilter, c.denoising_quality = "FAST", "BALANCED"   # sürenin yarısından çoğu temizleyicideydi; gözle fark edilmiyor
    c.use_adaptive_sampling, c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces, c.transparent_max_bounces = False, 4, 1, 2, 2, 12
    c.caustics_reflective = c.caustics_refractive = False
    c.sample_clamp_indirect, c.sample_clamp_direct = 4, 12
    r.use_motion_blur, r.motion_blur_shutter = bulanik > 0, bulanik
    sc.view_settings.view_transform = "Khronos PBR Neutral"
    r.image_settings.file_format, r.image_settings.color_mode, r.image_settings.compression = "PNG", "RGBA", 30
    temiz_saydamlik(sc)
    c.use_light_tree = False
    for f in kareler:
        if isinstance(f, tuple):
            f, c.samples, r.resolution_percentage = f
        y = klasor / f"{f:05d}.png"
        if y.exists():
            continue
        g = klasor / f"y{f:05d}.png"
        r.filepath = str(g)
        sc.frame_set(f)
        bpy.ops.render.render(write_still=True)
        if r.resolution_percentage < 100:
            buyut(g, en, boy)
        g.rename(y)
