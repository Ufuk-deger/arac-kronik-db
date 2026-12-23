"""Blender sahnesi: ağ aktarma, malzemeler, stüdyo ışığı, kamera, çizim. Araç eksenleri (x dış, y yukarı, z ileri) burada (z, x, y) olur."""
import math
from pathlib import Path

import bpy
import numpy as np


def temizle():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def ag(ad, P, T, N=None, mal=None, ust=None):
    """Noktalar aracın ekseninde (x, y, z) verilir."""
    m = bpy.data.meshes.new(ad)
    P, T = np.asarray(P, np.float32)[:, [2, 0, 1]], np.asarray(T, np.int32)
    m.vertices.add(len(P))
    m.vertices.foreach_set("co", P.ravel())
    m.loops.add(T.size)
    m.loops.foreach_set("vertex_index", T.ravel())
    m.polygons.add(len(T))
    m.polygons.foreach_set("loop_start", np.arange(0, T.size, 3, dtype=np.int32))
    m.polygons.foreach_set("use_smooth", np.ones(len(T), bool))
    m.update(calc_edges=True)
    if N is not None:
        m.normals_split_custom_set_from_vertices(np.asarray(N, float)[:, [2, 0, 1]])
    if mal:
        m.materials.append(mal)
    o = bpy.data.objects.new(ad, m)
    bpy.context.scene.collection.objects.link(o)
    if ust:
        o.parent = ust
    return o


def cift(ad, a, mal, tek=0, ust=None, kat="govde"):
    """Sağ yarı ağı ve aynasını kurar. tek: 0 iki yan, 1 olduğu gibi, "L"/"R" yalnız o yan"""
    l = []
    if tek != "R":
        l.append((ag(ad + ".L", a.P, a.T, a.N, mal, ust), 0 if tek == 1 else 1))
    if tek in (0, "R"):
        l.append((ag(ad + ".R", a.P * [-1, 1, 1], a.T[:, ::-1], a.N * [-1, 1, 1], mal, ust), -1))
    for o, y in l:   # açılma animasyonu için
        o["katman"], o["yan"] = kat, y
        if hasattr(a, "u"):   # kablo boyunca uzaklık: akım ışığı bunun üstünde yürür
            o.data.attributes.new("u", "FLOAT", "POINT").data.foreach_set("value", np.asarray(a.u, np.float32))
    return [o for o, _ in l]


def renk(h):
    h = h.lstrip("#")
    v = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return (*[c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in v], 1)


def malzeme(ad, r, metal=0, puruz=.4, kaplama=0, gecis=0, isik=0, kirma=1.45, saydam=1, **k):
    m = bpy.data.materials.get(ad)
    if m:
        return m
    m = bpy.data.materials.new(ad)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = renk(r)
    for a, v in (("Metallic", metal), ("Roughness", puruz), ("Coat Weight", kaplama), ("Coat Roughness", k.get("kpuruz", .03)), ("Transmission Weight", gecis), ("IOR", kirma), ("Emission Strength", isik), ("Alpha", saydam), ("Specular IOR Level", k.get("parlak", .5))):
        b.inputs[a].default_value = v
    if isik:
        b.inputs["Emission Color"].default_value = renk(k.get("irenk", r))
    if "doku" in k:   # ince yüzey pürüzü: (sıklık, güç)
        t = m.node_tree
        n, u, c = (t.nodes.new(q) for q in ("ShaderNodeTexNoise", "ShaderNodeBump", "ShaderNodeTexCoord"))
        n.inputs["Scale"].default_value, u.inputs["Strength"].default_value, u.inputs["Distance"].default_value = k["doku"][0], k["doku"][1], .001
        t.links.new(c.outputs["Object"], n.inputs["Vector"])
        t.links.new(n.outputs[0], u.inputs["Height"])
        t.links.new(u.outputs[0], b.inputs["Normal"])
    return m


def cam(ad, r, koyu):
    """İnce tek kat cam: kırılma yok, açıya göre yansıtır, içeriyi r rengiyle süzer"""
    m = bpy.data.materials.get(ad)
    if m:
        return m
    m = bpy.data.materials.new(ad)
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    o, k, s, g, f = (t.nodes.new(q) for q in ("ShaderNodeOutputMaterial", "ShaderNodeMixShader", "ShaderNodeBsdfTransparent", "ShaderNodeBsdfGlossy", "ShaderNodeFresnel"))
    c = renk(r)
    s.inputs[0].default_value = (*[v * koyu for v in c[:3]], 1)
    g.inputs["Roughness"].default_value = .01
    f.inputs["IOR"].default_value = 1.52
    t.links.new(f.outputs[0], k.inputs[0])
    t.links.new(s.outputs[0], k.inputs[1])
    t.links.new(g.outputs[0], k.inputs[2])
    t.links.new(k.outputs[0], o.inputs[0])
    return m


def alan_isik(ad, yer, hedef, boy, guc, yansi=1.0, r=(1, 1, 1)):
    d = bpy.data.lights.new(ad, "AREA")
    d.shape, d.size, d.size_y, d.energy, d.color, d.specular_factor = "RECTANGLE", boy[0], boy[1], guc, r, yansi
    o = bpy.data.objects.new(ad, d)
    bpy.context.scene.collection.objects.link(o)
    o.location = yer
    bak(o, hedef)
    return o


def bak(o, h):
    import mathutils
    o.rotation_euler = (mathutils.Vector(h) - o.location).to_track_quat("-Z", "Y").to_euler()


def studyo(zemin="#f4f5f7", dunya=.9, alt=((.16, .17, .19), (.30, .33, .37))):
    s = bpy.context.scene
    w = bpy.data.worlds.new("dunya")
    s.world = w
    w.use_nodes = True
    t = w.node_tree
    bg = t.nodes["Background"]
    # yansımada görünen gökyüzü: yukarısı aydınlık, ufuk koyu; kamera düz zemin rengini görür
    tc, ay, ra, mx, lp, b2 = (t.nodes.new(q) for q in ("ShaderNodeTexCoord", "ShaderNodeSeparateXYZ", "ShaderNodeValToRGB", "ShaderNodeMixShader", "ShaderNodeLightPath", "ShaderNodeBackground"))
    t.links.new(tc.outputs["Generated"], ay.inputs[0])
    t.links.new(ay.outputs[2], ra.inputs[0])
    e = ra.color_ramp.elements
    e[0].position, e[0].color = .0, (*alt[0], 1)
    e[1].position, e[1].color = .75, (1, 1, 1, 1)
    k = e.new(.12)
    k.color = (*alt[1], 1)
    t.links.new(ra.outputs[0], bg.inputs[0])
    bg.inputs[1].default_value = dunya
    b2.inputs[0].default_value = renk(zemin)
    b2.inputs[1].default_value = 1
    t.links.new(lp.outputs["Is Camera Ray"], mx.inputs[0])
    t.links.new(bg.outputs[0], mx.inputs[1])
    t.links.new(b2.outputs[0], mx.inputs[2])
    t.links.new(mx.outputs[0], t.nodes["World Output"].inputs[0])
    alan_isik("tavan", (0, 0, 5.2), (0, 0, 0), (7.5, 2.6), 330, .5)
    for ad, y in (("sol", 1), ("sag", -1)):   # geniş yan ışık boyada yansımaz (yoksa kapılar süt gibi olur); parlama ince şeritten gelir
        alan_isik(ad, (1.0, 5.5 * y, 4.2), (0, 0, .5), (6.5, 2.0), 230).visible_glossy = False
        alan_isik(ad + " serit", (.5, 6.5 * y, 2.9), (0, 0, .7), (7.5, .28), 28, .9)
    alan_isik("on", (7.5, 0, 2.8), (0, 0, .7), (4.4, 1.2), 170, .6)
    alan_isik("arka", (-7, 0, 3.0), (0, 0, .8), (4.4, 1.2), 190, .6)
    alan_isik("ic", (.1, 0, 1.36), (.1, 0, 0), (1.1, .7), 5, 0)
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0))
    z = bpy.context.object
    z.name = "zemin"
    z.is_shadow_catcher = True
    return z


def kamera(az, el, uzak, fov=22, hedef=(0, 0, .72)):
    """az: 0 tam ön, 90 aracın sol yanı, 180 arka (derece)"""
    s = bpy.context.scene
    c = bpy.data.objects.get("kamera") or bpy.data.objects.new("kamera", bpy.data.cameras.new("kamera"))
    if c.name not in s.collection.objects:
        s.collection.objects.link(c)
    a, e = math.radians(az), math.radians(el)
    c.location = (hedef[0] + uzak * math.cos(e) * math.cos(a), hedef[1] + uzak * math.cos(e) * math.sin(a), hedef[2] + uzak * math.sin(e))
    c.data.angle = math.radians(fov)
    bak(c, hedef)
    s.camera = c
    return c


def akim(ad, r, isik):
    """Kablo: turuncu kılıfın altında, 'u' boyunca yürüyen ışık bantları. 'faz' ve 'guc' düğümleri her karede değişir"""
    m = malzeme(ad, r, puruz=.42, parlak=.4)
    t = m.node_tree
    if t.nodes.get("faz"):
        return m
    b = t.nodes["Principled BSDF"]
    a, k, f, g = (t.nodes.new(q) for q in ("ShaderNodeAttribute", "ShaderNodeMath", "ShaderNodeValue", "ShaderNodeValue"))
    a.attribute_name, f.name, g.name = "u", "faz", "guc"
    g.outputs[0].default_value = 0
    k.operation, k.inputs[1].default_value = "MULTIPLY", 7.0
    son = k
    t.links.new(a.outputs["Fac"], k.inputs[0])
    for islem, v in (("SUBTRACT", f), ("FRACT", None), ("POWER", 5.0), ("MULTIPLY", g)):
        q = t.nodes.new("ShaderNodeMath")
        q.operation = islem
        t.links.new(son.outputs[0], q.inputs[0])
        if isinstance(v, float):
            q.inputs[1].default_value = v
        elif v is not None:
            t.links.new(v.outputs[0], q.inputs[1])
        son = q
    t.links.new(son.outputs[0], b.inputs["Emission Strength"])
    b.inputs["Emission Color"].default_value = renk(isik)
    return m


def ciz(yol, en=1280, boy=720, ornek=48, saydam=False):
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = ornek
    s.cycles.use_denoising = True
    s.cycles.denoiser = "OPENIMAGEDENOISE"
    s.cycles.max_bounces, s.cycles.transparent_max_bounces, s.cycles.caustics_reflective, s.cycles.caustics_refractive = 8, 16, False, False
    s.cycles.sample_clamp_indirect = 6
    s.render.resolution_x, s.render.resolution_y, s.render.film_transparent = en, boy, saydam
    s.view_settings.view_transform = "Khronos PBR Neutral"
    s.view_settings.look = "None"
    s.render.image_settings.file_format = "PNG"
    s.render.filepath = str(yol)
    bpy.ops.render.render(write_still=True)


def yazi(ad, metin, boy, mal, yer, R, kalin=.0008):
    """Yazı eğrisi; R araç eksenindeki dönme (metin düzlemi x-y, yüzü +z)"""
    import mathutils
    c = bpy.data.curves.new(ad, "FONT")
    c.font = bpy.data.fonts.get("archivo-700") or bpy.data.fonts.load(str(Path(__file__).parent / "yazi" / "archivo-700.ttf"))
    c.font.name = "archivo-700"
    c.body, c.size, c.align_x, c.align_y, c.extrude, c.offset = metin, boy, "CENTER", "CENTER", kalin, 0
    c.materials.append(mal)
    o = bpy.data.objects.new(ad, c)
    bpy.context.scene.collection.objects.link(o)
    M = np.eye(4)
    M[:3, :3], M[:3, 3] = np.asarray(R), yer
    C = np.eye(4)[[2, 0, 1, 3]]
    o.matrix_world = mathutils.Matrix((C @ M).tolist())
    return o


# açılma: her katmanın gideceği yön (metre, araç ekseni x dış, y yukarı, z ileri); x yanlara göre aynalanır
ACIL = {"on": (0, 0, .75), "kaput": (0, .62, .25), "camurluk": (.55, .05, .22), "onkapi": (.80, 0, .10), "arkakapi": (.80, 0, -.18), "arkacamurluk": (.45, .05, -.30), "tavan": (0, .85, 0), "cam": (0, .62, .42), "bagaj": (0, .20, -.85), "arka": (0, 0, -.60), "teker on": (.62, 0, .12), "teker arka": (.62, 0, -.12), "ic": (0, .0, 0), "govde": (0, 0, 0)}


def ac(t):
    """Bütün parçaları t (0 kapalı, 1 açık) kadar kendi yönünde uzaklaştırır; nesnede 'katman' ve 'yan' özelliği aranır"""
    for o in bpy.data.objects:
        k = o.get("katman")
        if k is None:
            continue
        if "ilk" not in o:
            o["ilk"] = list(o.location)
        x, y, z = ACIL.get(k, (0, 0, 0))
        i = o["ilk"]
        o.location = (i[0] + z * t, i[1] + x * o["yan"] * t, i[2] + y * t)
