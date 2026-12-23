"""ë-C3'ün iç parçaları: ön bölme (elektrik motoru, redüktör, evirici, 12 V akü, soğutma), şarj girişi, kabin. Ölçü metre, araç ekseni."""
import numpy as np

from . import detay as d
from . import mek as m
from .kur import birlestir

MY, MZ, MX = .410, 1.470, .010          # motor ekseni ve sac paketinin ortası
A0, A1 = 30, 150                        # motor gövdesinde açılan dilim (0: yukarı, 90: öne)
AKU = (.285, .775, 1.165)
HV = {}                                 # turuncu kabloların yolu; akım ışığı da buradan geçer


def on_bolme(a):
    L, by = a.ekle, a.yazilar
    b, T = m.blok, lambda ad, kt, mal, g, tek=1: a.ekle(ad, kt, mal, g, tek)

    # ---- gövde iskeleti (boyalı sac)
    T("yangin duvari", "govde", "govdeic", birlestir([b((0, .60, .945), (.70, .40, .008), .004), b((0, .985, .985), (.66, .010, .05), .004), *[b((x, .62, .957), (.012, .26, .008), .005) for x in (-.5, -.3, -.1, .1, .3, .5)]]))
    T("yangin yalitim", "govde", "kece", birlestir([b((x, .72, .966), (.19, .17, .010), .009) for x in (-.22, .22)]))
    L("ust kol", "govde", "govdeic", birlestir([b((.655, .885, 1.36), (.045, .028, .42), .008), b((.615, .905, 1.36), (.020, .006, .42), .003), b((.52, .745, 1.27), (.12, .008, .17), .005)]))
    L("sasi kolu", "govde", "govdeic", birlestir([b((.395, .53, 1.17), (.034, .055, .24), .009), b((.395, .53, 1.405), (.042, .064, .006), .003), *[b((.395, .53, z), (.036, .057, .005), .003) for z in (1.10, 1.26)]]))
    L("sasi kolu on", "onmodul", "govdeic", birlestir([b((.395, .53, 1.57), (.034, .055, .155), .009), b((.395, .53, 1.418), (.042, .064, .006), .003), b((.395, .53, 1.722), (.044, .068, .006), .003)]))
    kul = [(.0, .86), (.026, .86), (.030, .864), (.062, .864), (.078, .852), (.092, .80), (.112, .745), (.112, .735), (0, .735)]
    L("amortisor kulesi", "govde", "govdeic", m.cevirme(kul, eksen="y", yer=(.515, 0, 1.27))[0])
    L("amortisor takoz", "govde", "lastikic", m.cevirme([(0, .858), (.040, .858), (.044, .866), (.036, .876), (.018, .880), (0, .880)], eksen="y", yer=(.515, 0, 1.27))[0])
    L("amortisor somun", "govde", "celik", birlestir([m.civata((.515, .879, 1.27), "+y", .011, .012), *[m.civata((.515 + .053 * np.cos(t), .864, 1.27 + .053 * np.sin(t)), "+y", .0062, .007) for t in np.radians([30, 150, 270])]]))
    T("alt sasi", "govde", "siyahsac", birlestir([*[m.boru([(x * .36, .245, .98), (x * .35, .235, 1.15), (x * .33, .232, 1.45), (x * .30, .250, 1.66)], .026) for x in (-1, 1)], b((0, .235, 1.09), (.34, .024, .045), .012), b((0, .245, 1.64), (.31, .020, .026), .010)]))
    L("civata sira", "govde", "celik", m.civatalar([(.655, .912, z) for z in (1.02, 1.20, 1.38, 1.56, 1.70)], "+y", .0055, .006))

    motor(a)
    evirici(a)
    aku(a)

    # ---- araç üstü şarj cihazı (motor bölmesinin arkasında)
    ox, oy, oz = -.10, .80, 1.10
    T("sarj cihazi", "elektrik", "dokum", birlestir([m.govde(m.yuvarlak(.165, .085, .014), oy - .045, oy + .022, yon="+y", yer=(ox, 0, oz), pah=.004), m.kanatlar((ox, oy + .029, oz), (.145, .009, .068), 22), *[m.civata((ox + x * .152, oy + .022, oz + z * .072), "+y", .0045, .004) for x in (-1, 0, 1) for z in (-1, 1)]]))
    T("sarj cihazi ayak", "elektrik", "siyahsac", birlestir([b((ox + x * .13, oy - .10, oz), (.014, .055, .07), .004) for x in (-1, 1)]))
    T("sarj cihazi hv fis", "elektrik", "turuncu", birlestir([m.konnektor((ox + .10, oy - .012, oz + .085), "+z", .022, .015, .026), m.konnektor((ox - .165, oy - .012, oz + .02), "-x", .022, .015, .026)]))
    T("sarj cihazi fis", "elektrik", "plastik", m.konnektor((ox - .02, oy - .012, oz + .085), "+z", .020, .012, .022))

    # ---- genleşme kabı, hidrolik kabı, sigorta kutusu, kompresör
    kx, ky, kz = -.315, .825, 1.40
    T("genlesme kabi", "elektrik", "kap", birlestir([b((kx, ky, kz), (.075, .062, .085), .022, 5), b((kx, ky + .004, kz), (.0775, .003, .0875), .003), m.cevirme([(0, .055), (.030, .055), (.030, .078), (0, .078)], eksen="y", yer=(kx + .01, ky, kz + .02))[0]]))
    T("sogutma suyu", "elektrik", "antifriz", b((kx, ky - .020, kz), (.070, .037, .080), .018, 4))
    T("genlesme kapagi", "elektrik", "mavikapak", birlestir([m.cevirme([(0, .078), (.034, .078), (.036, .082), (.036, .100), (.033, .104), (0, .104)], eksen="y", yer=(kx + .01, ky, kz + .02))[0], *[b((kx + .01 + .036 * np.cos(t), ky + .091, kz + .02 + .036 * np.sin(t)), (.002, .009, .003), .001, 1, R=d.donme(1, -np.degrees(t))) for t in np.linspace(0, 2 * np.pi, 19)[:-1]]]))
    sx, sy, sz = -.335, .815, 1.18
    T("sigorta kutusu", "elektrik", "plastik", birlestir([b((sx, sy - .02, sz), (.082, .045, .105), .010), b((sx, sy + .030, sz), (.085, .014, .108), .009), *[b((sx, sy + .045, sz + k), (.060, .0025, .004), .002) for k in (-.06, -.045, -.03, .03, .045, .06)], *[b((sx + k * .087, sy + .02, sz + q), (.005, .016, .010), .002) for k in (-1, 1) for q in (-.06, .06)]]))
    T("hidrolik kabi", "elektrik", "kap", birlestir([b((.44, .905, 1.03), (.040, .032, .045), .012, 4), m.cevirme([(0, .03), (.022, .03), (.022, .045), (0, .045)], eksen="y", yer=(.44, .905, 1.03))[0]]))
    T("hidrolik kapagi", "elektrik", "plastik", m.cevirme([(0, .045), (.026, .045), (.027, .062), (.022, .066), (0, .066)], eksen="y", yer=(.44, .905, 1.03))[0])
    T("kompresor", "elektrik", "dokum", birlestir([m.cevirme([(0, -.33), (.045, -.33), (.052, -.322), (.052, -.27), (.056, -.268), (.056, -.258), (.052, -.256), (.052, -.215), (.044, -.205), (0, -.205)], yer=(0, .325, 1.60))[0], m.civatalar([(-.33 - .0, .325 + .038 * np.cos(t), 1.60 + .038 * np.sin(t)) for t in np.linspace(0, 6.28, 6)[:-1]], "-x", .005, .006)]))
    T("kompresor fis", "elektrik", "turuncu", m.konnektor((-.24, .372, 1.60), "+y", .016, .012, .022))

    # ---- hortumlar ve tesisat
    h = lambda ad, yol, r, mal="hortum": T(ad, "elektrik", mal, m.boru(yol, r))  # noqa: E731
    h("hortum 1", [(kx - .02, ky - .05, kz + .07), (kx + .0, .70, 1.53), (-.23, .64, 1.60), (-.20, .592, 1.57), (-.165, .588, 1.535)], .0105)
    h("hortum 2", [(.150, .588, 1.400), (.205, .586, 1.39), (.235, .52, 1.40), (.215, .455, 1.42), (.165, .440, 1.400)], .0105)
    h("hortum 3", [(-.165, .585, 1.40), (-.24, .58, 1.36), (-.30, .66, 1.32), (kx + .03, .745, 1.345)], .0095)
    T("kelepce", "elektrik", "celik", birlestir([m.cevirme([(.0108, -.004), (.0128, -.004), (.0128, .004), (.0108, .004)], yer=p)[0] for p in ((-.180, .589, 1.548), (.170, .588, 1.398), (.180, .4425, 1.404), (-.182, .585, 1.397))]))
    h("tesisat 1", [(-.55, .93, 1.00), (-.30, .955, 1.02), (0, .945, 1.02), (.26, .955, 1.02), (.50, .94, 1.01)], .013, "plastik")
    h("tesisat 2", [(sx + .08, sy - .02, sz - .06), (-.20, .80, 1.24), (-.10, .735, 1.30), (-.05, .665, 1.345), (-.045, .612, 1.350)], .0085, "plastik")
    h("tesisat 3", [(ox - .02, oy - .012, oz + .10), (ox - .03, oy + .01, oz + .15), (-.20, .80, 1.24)], .006, "plastik")
    HV["ana"] = [(.105, .588, 1.345), (.112, .582, 1.300), (.135, .545, 1.235), (.150, .44, 1.17), (.10, .30, 1.10), (.06, .235, .98), (.05, .20, .70)]
    HV["ana2"] = [(.075, .588, 1.345), (.080, .580, 1.300), (.103, .540, 1.232), (.118, .435, 1.165), (.07, .295, 1.095), (.03, .230, .98), (.02, .20, .70)]
    HV["sarj"] = [(ox + .10, oy - .012, oz + .108), (.005, .79, 1.245), (.015, .72, 1.30), (.02, .64, 1.325), (.02, .589, 1.340)]
    HV["komp"] = [(-.145, .588, 1.345), (-.19, .57, 1.31), (-.255, .50, 1.36), (-.27, .45, 1.52), (-.24, .425, 1.595), (-.24, .392, 1.60)]
    HV["soket"] = [(ox - .188, oy - .012, oz + .02), (-.33, .78, 1.10), (-.45, .72, 1.03), (-.50, .5, 1.0), (-.46, .28, .96), (-.40, .21, .70)]
    for k, yol in HV.items():
        g = m.boru(yol, .0095 if k.startswith("ana") else .0070, 20, 16)
        a.ekle("hv " + k, "elektrik", "hvkablo", g, 1)
    T("hv kelepce", "elektrik", "plastik", birlestir([b((.119, .515, 1.205), (.040, .010, .016), .004), b((.10, .365, 1.127), (.042, .010, .016), .004)]))

    # ---- ön modül: panel, darbe kirişi, radyatör, fan
    on = "onmodul"
    T("kilit paneli", on, "plastik", birlestir([b((0, .885, 1.795), (.60, .016, .038), .008), b((0, .868, 1.765), (.58, .026, .008), .005), *[b((x, .72, 1.785), (.022, .16, .020), .008) for x in (-.36, .36)], *[b((x, .903, 1.795), (.004, .003, .030), .002) for x in np.linspace(-.52, .52, 17) if not .16 < x < .44]]))
    T("kaput kilidi", on, "celik", birlestir([b((0, .905, 1.795), (.035, .006, .025), .002), b((-.012, .918, 1.795), (.003, .012, .018), .001), b((.012, .918, 1.795), (.003, .012, .018), .001), m.civata((.026, .910, 1.795), "+y"), m.civata((-.026, .910, 1.795), "+y")]))
    T("kaput takozu", on, "lastikic", birlestir([m.cevirme([(0, .900), (.012, .900), (.012, .918), (.009, .922), (0, .922)], eksen="y", yer=(x, 0, 1.795))[0] for x in (-.48, .48)]))
    kx_ = np.linspace(-.60, .60, 25)
    T("darbe kirisi", on, "alu", d.supur([(x, .50, 1.865 - .13 * (x / .60) ** 2) for x in kx_], m.yuvarlak(.022, .050, .006), kose=30))
    T("darbe kutulari", on, "alu", birlestir([b((x, .52, 1.775), (.036, .045, .048), .006) for x in (-.395, .395)]))
    T("radyator", on, "petekal", b((0, .52, 1.715), (.285, .155, .013), .002))
    T("radyator yan", on, "plastik", birlestir([b((x, .52, 1.715), (.024, .165, .022), .008) for x in (-.305, .305)] + [b((0, y, 1.715), (.29, .008, .017), .004) for y in (.360, .680)]))
    fan = [b((x, y, 1.672), w, .006) for x, y, w in ((0, .672, (.285, .014, .022)), (0, .368, (.285, .014, .022)), (-.272, .52, (.014, .155, .022)), (.272, .52, (.014, .155, .022)))]
    fan += [m.cevirme([(.140, -.02), (.147, -.02), (.147, .02), (.140, .02)], eksen="z", yer=(0, .52, 1.672))[0], m.cevirme([(0, -.016), (.044, -.016), (.044, .016), (0, .016)], eksen="z", yer=(0, .52, 1.668))[0]]
    fan += [b((q * np.cos(t), .52 + q * np.sin(t), 1.655), (.05, .004, .006), .002, R=d.donme(2, np.degrees(t))) for t in np.radians([20, 110, 200, 290]) for q in (.092,)]
    T("fan cercevesi", on, "plastik", birlestir(fan))
    T("fan", on, "plastik", birlestir([b((.090 * np.cos(t), .52 + .090 * np.sin(t), 1.682), (.048, .021, .0018), .0015, R=d.donme(2, np.degrees(t)) @ d.donme(0, 32)) for t in np.linspace(0, 2 * np.pi, 8)[:-1]]))
    T("radyator hortumu", on, "hortum", m.boru([(-.305, .64, 1.70), (-.33, .66, 1.65), (-.33, .70, 1.60), (-.325, .745, 1.52)], .014))
    # şasi numarası etiketi
    T("sasi etiketi", on, "etiket", m.govde(m.yuvarlak(.098, .029, .005), .9005, .9022, yon="+y", yer=(.30, 0, 1.795), pah=.0005))
    by.append(("sasi 1", on, "ŞASİ NUMARASI", .0135, "yazi", (.30, .9024, 1.783), m.YON["+y"] @ np.eye(3)))
    by.append(("sasi 2", on, "• • • • • • • • • • • • • • • • •", .0170, "sasiyazi", (.30, .9024, 1.806), m.YON["+y"] @ np.eye(3)))


def ekler(a):
    """Yalnız filmde görünen yardımcılar: çarpma bariyeri ve kopan bağlantının kıvılcımı"""
    b = m.blok
    a.ekle("bariyer", "bariyer", "bariyer", birlestir([b((0, .40, 2.60), (.86, .26, .10), .012), *[b((x, .11, 2.66), (.05, .10, .20), .010) for x in (-.6, .6)]]), 1)
    p = []
    for x in np.arange(-1.30, .95, .30):   # eğik uyarı şeritleri: ön yüz ve üst kenar
        q = m.govde([(x, .16), (x + .15, .16), (x + .15 + .44, .64), (x + .44, .64)], 2.7000, 2.7012, yon="+z")
        p.append(q.kes(np.maximum(np.abs(q.P[:, 0]) - .848, np.abs(q.P[:, 1] - .40) - .248)))
    a.ekle("bariyer serit", "bariyer", "sarietiket", birlestir(p + [b((x, .6605, 2.60), (.075, .0008, .088), .0006, 1) for x in np.arange(-.75, .8, .30)]), 1)
    for i in range(12):
        a.ekle(f"kivilcim {i}", f"kiv{i}", "kivilcim", d.kutu((0, 0, 0), (.0011, .0011, .0011), 2, 6), 1)


def motor(a):
    T = lambda ad, kt, mal, g: a.ekle(ad, kt, mal, g, 1)  # noqa: E731
    e = (0, MY, MZ)
    # gövde: dış kabuk içinde su kanalları, iç gömlek
    dis = [(.104, -.100), (.118, -.100), (.118, -.092), (.1165, -.090), (.1165, .128), (.121, .131), (.121, .145), (.104, .145)]
    for h0 in np.arange(.118, -.09, -.026):   # içe bakan kaburgalar arası kanal
        dis += [(.104, h0), (.112, h0), (.112, h0 - .018), (.104, h0 - .018)]
    gom = [(.0975, -.100), (.1038, -.100), (.1038, .145), (.0975, .145)]
    kap = [(.030, .145), (.121, .145), (.121, .152), (.112, .157), (.060, .157), (.050, .170), (.030, .170)]
    for ad, b0, b1, kt in (("motor govde", A1, A0 + 360, "motor"), ("motor kapak", A0, A1, "motorkapak")):
        for i, p in enumerate((dis, gom, kap)):
            g, y = m.cevirme(p, b0, b1, 144, yer=e)
            T(f"{ad} {i}", kt, "dokum", g)
            T(f"{ad} kesik {i}", kt, "kesik", y)
        ac = [q for q in np.arange(0, 360, 12) if b0 + 3 < (q + 360 * (q < b0)) < b1 - 3]
        T(ad + " kaburga", kt, "dokum", birlestir([m.blok(m.kutup((.020, MY, MZ), .1185, q), (.104, .0040, .0016), .0012, 2, R=d.donme(0, q)) for q in ac] +
          [m.blok(m.kutup((.1585, MY, MZ), .086, q), (.0045, .026, .0022), .0015, 2, R=d.donme(0, q)) for q in ac if q % 24 == 0]))
        ci = [q for q in np.arange(18, 378, 36) if b0 + 4 < (q + 360 * (q < b0)) < b1 - 4]
        T(ad + " civata", kt, "celik", birlestir([m.civata(m.kutup((.152, MY, MZ), .1145, q), "+x", .0048, .006) for q in ci]))
        T(ad + " kulak", kt, "dokum", birlestir([m.ayak(e, .128, .152, .118, q, .019, .018, .004) for q in ci]))
    # sac paketi: oluklar 7,5 derecede bir, kesik yüz oluk ortasından geçer
    r0, r1, rs0, rs1 = .0660, .0972, .0705, .0905
    n = 32
    p = []
    k = lambda r, q: (-r * np.sin(np.radians(q)), r * np.cos(np.radians(q)))  # noqa: E731
    p += [k(rs1, A1)]
    ay = lambda w, r: np.degrees(w / r)  # noqa: E731
    p += [k(rs0, A1), ] if 0 else []
    p += [k(rs1, A1 + ay(.0026, rs1)), k(rs0, A1 + ay(.0026, rs0)), k(r0, A1 + ay(.0010, r0))]
    for i in range(1, n):
        q = A1 + i * 7.5
        p += [k(r0, q - ay(.0010, r0)), k(rs0, q - ay(.0026, rs0)), k(rs1, q - ay(.0026, rs1)), k(rs1, q + ay(.0026, rs1)), k(rs0, q + ay(.0026, rs0)), k(r0, q + ay(.0010, r0))]
    q = A1 + n * 7.5
    p += [k(r0, q - ay(.0010, r0)), k(rs0, q - ay(.0026, rs0)), k(rs1, q - ay(.0026, rs1)), k(rs1, q)]
    p += [k(r1, q - i * 2.5) for i in range(n * 3 + 1)]
    T("stator sac", "motor", "sac", m.govde(np.array(p), MX - .065, MX + .065, yer=(0, MY, MZ), d=.05, kose=25))
    cub = []
    for i in range(n + 1):
        for r in (.0730, .0778, .0826, .0874):
            q = A1 + i * 7.5
            cub.append(m.blok(m.kutup((MX, MY, MZ), r, q), (.068, .0020, .0021), .0005, 1, R=d.donme(0, q)))
    T("stator cubuk", "motor", "bakir", birlestir(cub))
    for y, x0 in ((1, MX + .066), (-1, MX - .066)):
        T(f"sargi {y}", "motor", "bakir", m.hairpin(e, x0, y, [.0735, .0930], A1, A1 + 240, 48, 5, .0044, .0036, .030 if y > 0 else .024))
    T("faz cikis", "motor", "bakir", birlestir([m.blok((MX + .10 + i * .012, MY + .093, MZ - .012), (.0018, .042, .006), .0008) for i in range(3)]))
    # rotor
    R = "rotor"
    sek = []
    for i in range(5):
        t = np.arange(0, 360, 1.5)
        rr = .0645 - .0011 * (np.minimum(t % 22.5, 22.5 - t % 22.5) < .8)
        q = np.array([k(r, w + i * 1.4) for r, w in zip(rr, t)])
        sek.append(m.govde(q, MX - .065 + i * .026, MX - .0392 + i * .026, yer=(0, MY, MZ), d=.05, kose=25))
    T("rotor sac", R, "sac", birlestir(sek))
    T("rotor kapak", R, "alu", birlestir([m.cevirme([(.020, MX + .065), (.060, MX + .065), (.060, MX + .070), (.056, MX + .073), (.030, MX + .073), (.027, MX + .078), (.020, MX + .078)], yer=e)[0], m.cevirme([(.020, MX - .073), (.060, MX - .073), (.060, MX - .065), (.020, MX - .065)], yer=e)[0]]))
    T("rotor magnet", R, "miknatis", birlestir([m.blok(m.kutup((MX + .0735, MY, MZ), .0475, 45 * i + s * 11), (.0012, .0030, .0085), .0006, R=d.donme(0, 45 * i + s * 11) @ d.donme(0, s * 28)) for i in range(8) for s in (-1, 1)]))
    T("rotor denge", R, "koyudelik", birlestir([m.cevirme([(0, MX + .0732), (.0032, MX + .0732), (.0032, MX + .0736), (0, MX + .0736)], yer=m.kutup(e, .0345, 45 * i + 22))[0] for i in range(8)]))
    T("mil", R, "celik", birlestir([m.cevirme([(0, -.150), (.0165, -.150), (.0165, -.095), (.0195, -.092), (.0195, .100), (.0155, .103), (.0155, .158), (.0145, .160), (0, .160)], yer=e)[0], *[m.blok(m.kutup((.150, MY, MZ), .0155, q), (.009, .0012, .0012), .0004, 1, R=d.donme(0, q)) for q in range(0, 360, 20)]]))
    T("rulman ic", R, "celik", m.cevirme([(.0155, .138), (.0195, .138), (.0195, .152), (.0155, .152)], yer=e)[0])
    bil = [d.kutu(m.kutup((.145, MY, MZ), .0232, q), (.0036, .0036, .0036), 2, 10) for q in np.arange(0, 360, 36)]
    T("rulman bilye", R, "krom", birlestir(bil))
    g, y = m.cevirme([(.0270, .138), (.0302, .138), (.0302, .152), (.0270, .152)], A1, A0 + 360, yer=e)
    T("rulman dis", "motor", "celik", birlestir([g, y]))

    # redüktör kutusu
    dz, dy = 1.270, .318
    z = m.zarf([(MZ, MY, .124), (1.375, .455, .070), (dz, dy, .108)])
    T("reduktor", "motor", "dokum", birlestir([m.govde(z, .098, .118, yon="-x"), m.govde(m.zarf([(MZ, MY, .117), (1.375, .455, .063), (dz, dy, .101)]), .118, .178, yon="-x", pah=.014), m.govde(m.zarf([(MZ, MY, .126), (1.375, .455, .072), (dz, dy, .110)]), .112, .124, yon="-x", pah=.002),
      *[m.cevirme([(0, -.190), (r * .72, -.190), (r * .8, -.186), (r, -.176), (0, -.176)], yer=(0, y, zz))[0] for y, zz, r in ((MY, MZ, .050), (.44, 1.372, .034), (dy, dz, .056))]]))
    T("reduktor kaburga", "motor", "dokum", birlestir([m.blok(m.kutup((-.180, y, zz), r + .025, q), (.006, .026, .0024), .0018, 2, R=d.donme(0, q)) for y, zz, r, s in ((MY, MZ, .046, 0), (dy, dz, .052, 18)) for q in np.arange(s, 360, 36)]))
    u = np.array([z[int(i)] for i in np.linspace(0, len(z), 17)[:-1]])
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(np.vstack([z, z[:1]]), axis=0), axis=1))])
    zz = np.vstack([z, z[:1]])
    u = np.stack([np.interp(np.linspace(0, s[-1], 17)[:-1], s, zz[:, i]) for i in (0, 1)], 1)
    c = u.mean(0)
    T("reduktor civata", "motor", "celik", birlestir([m.civata((-.124, *(q + (c - q) / np.linalg.norm(c - q) * .0035)[::-1]), "-x", .0045, .006) for q in u]))
    T("reduktor tapa", "motor", "celik", m.civata((-.178, dy - .062, dz + .045), "-x", .009, .006))
    # tahrik milleri ve körükler
    T("aks mili", "aks", "celik", birlestir([m.boru([(-.04, dy, dz), (.60, dy, dz)], .0125, duz=1), m.boru([(-.24, dy, dz), (-.60, dy, dz)], .0125, duz=1), *[m.cevirme([(0, x0), (.040, x0), (.043, x0 + .006), (.043, x0 + .052), (.036, x0 + .062), (0, x0 + .062)], yer=(0, dy, dz))[0] for x0 in (-.098, -.252)]]))
    T("aks korugu", "aks", "lastikic", birlestir([m.koruk((-.036, dy, dz), (.055, dy, dz), .038, .016), m.koruk((-.255, dy, dz), (-.335, dy, dz), .038, .016)]))
    # takozlar
    T("motor takozu", "motor", "siyahsac", birlestir([m.blok((.255, .520, 1.375), (.12, .010, .026), .005), m.blok((.345, .545, 1.375), (.026, .030, .030), .007), m.blok((.150, .505, 1.385), (.012, .030, .022), .004), m.blok((-.29, .475, 1.44), (.085, .012, .035), .006), m.blok((-.345, .490, 1.44), (.028, .038, .040), .008)]))
    T("motor takoz lastik", "motor", "lastikic", birlestir([m.cevirme([(.012, -.034), (.030, -.034), (.030, .034), (.012, .034)], eksen="z", yer=(x, yy, zz))[0] for x, yy, zz in ((.345, .560, 1.375), (-.345, .520, 1.44))]))
    T("motor takoz civata", "motor", "celik", birlestir([m.civata((x, yy, zz + .034), "+z", .010, .010) for x, yy, zz in ((.345, .560, 1.375), (-.345, .520, 1.44))] + [m.civata((.225, .530, 1.375 + q), "+y", .006, .007) for q in (-.014, .014)]))
    # etiket
    q = 178
    T("motor su girisi", "motor", "alu", birlestir([m.boru([(.118, .4400, 1.400), (.170, .4400, 1.400)], .0095, duz=1)]))


def evirici(a):
    T = lambda ad, kt, mal, g: a.ekle(ad, kt, mal, g, 1)  # noqa: E731
    x, z, y0, y1 = 0, 1.445, .546, .612
    k = m.yuvarlak(.158, .112, .016)
    ic = m.yuvarlak(.150, .104, .010)
    T("evirici", "motor", "dokum", birlestir([m.govde(k, y0, y0 + .010, yon="+y", yer=(x, 0, z), pah=.003), m.govde(k, y0 + .006, y1, yon="+y", yer=(x, 0, z), delik=[ic]), m.govde(m.yuvarlak(.164, .118, .019), y1 - .007, y1, yon="+y", yer=(x, 0, z), delik=[ic], pah=.0015),
      *[m.blok((x + q, (y0 + y1) / 2 - .002, z + .1135), (.0018, .024, .004), .0012, 2) for q in np.linspace(-.13, .03, 13)], *[m.blok((x + .1595, (y0 + y1) / 2 - .002, z + q), (.004, .024, .0018), .0012, 2) for q in np.linspace(-.09, .02, 9)],
      *[m.blok((x + i * .12, y0 - .012, z + j * .05), (.014, .020, .016), .004) for i in (-1, 1) for j in (-1, 1)]]))
    T("evirici kapak", "evkapak", "dokum", birlestir([m.govde(m.yuvarlak(.164, .118, .019), y1 + .0008, y1 + .010, yon="+y", yer=(x, 0, z), pah=.003), m.govde(m.yuvarlak(.128, .082, .014), y1 + .008, y1 + .017, yon="+y", yer=(x, 0, z), pah=.005), *[m.blok((x + q, y1 + .018, z - .02), (.0022, .0035, .050), .0015, 2) for q in np.linspace(-.105, .020, 9)]]))
    ck = [(x + i, y1 + .010, z + j) for i in (-.154, -.077, 0, .077, .154) for j in (-.108, .108)] + [(x + i, y1 + .010, z + j) for i in (-.154, .154) for j in (-.036, .036)]
    T("evirici civata", "evkapak", "celik", m.civatalar(ck, "+y", .0042, .0045))
    # uyarı etiketi
    T("etiket sari", "evkapak", "sarietiket", m.govde([(-.026, -.020), (.026, -.020), (.0, .025)], y1 + .017, y1 + .0174, yon="+y", yer=(x + .078, 0, z + .004)))
    T("etiket beyaz", "evkapak", "etiket", m.blok((x + .078, y1 + .0171, z + .052), (.034, .0004, .015), .0003, 1))
    a.yazilar.append(("volt", "evkapak", "!", .034, "yazi", (x + .078, y1 + .0176, z + .009), m.YON["+y"]))
    a.yazilar.append(("volt 2", "evkapak", "YÜKSEK GERİLİM", .0078, "yazi", (x + .078, y1 + .0177, z + .052), m.YON["+y"]))
    # kart: iç hacmi doldurur, kapak kalkınca görünür
    kr = "kart"
    T("kart", kr, "pcb", m.govde(m.yuvarlak(.146, .100, .006), y1 - .012, y1 - .0100, yon="+y", yer=(x, 0, z)))
    rs = np.random.default_rng(4)
    cip = [m.blok((x + i, y1 - .0082, z + j), (w, .0018, h), .0006, 2) for i, j, w, h in ((-.02, .0, .019, .019), (.055, .045, .012, .008), (.055, .018, .012, .008), (-.075, .055, .010, .014), (-.075, .015, .010, .007), (.10, -.03, .014, .010), (-.02, .055, .015, .005))]
    kuc = []
    dolu = [(-.02, 0, .03, .03), (.055, .03, .02, .03), (-.075, .04, .018, .035), (.10, -.03, .022, .018), (-.02, .055, .022, .012), (-.05, -.068, .11, .03)]
    for i, j in rs.uniform([-.138, -.092], [.138, .092], (240, 2)):
        if all(abs(i - u) > w or abs(j - v) > h for u, v, w, h in dolu):
            kuc.append(((x + i, y1 - .0092, z + j), (.0021, .0009, .0012) if rs.random() < .5 else (.0012, .0009, .0021)))
    T("kart cip", kr, "cip", birlestir(cip + [m.blok(*q, .0003, 1) for q in kuc[::2]]))
    T("kart pim", kr, "krom", birlestir([m.blok((x - .02 + s * .0205, y1 - .0095, z + q), (.0018, .0005, .0004), .0002, 1) for s in (-1, 1) for q in np.linspace(-.017, .017, 18)] + [m.blok((x - .02 + q, y1 - .0095, z + s * .0205), (.0004, .0005, .0018), .0002, 1) for s in (-1, 1) for q in np.linspace(-.017, .017, 18)] + [m.blok(*q, .0003, 1) for q in kuc[1::2]]))
    T("kart kondansator", kr, "alu", birlestir([m.cevirme([(0, 0), (.0105, 0), (.0105, .014), (.0095, .016), (0, .016)], eksen="y", yer=(x - .13 + i * .027, y1 - .010, z - .068))[0] for i in range(6)]))
    T("kart soket", kr, "etiket", birlestir([m.blok((x + .075, y1 - .005, z - .080), (.030, .005, .007), .001), m.blok((x + .125, y1 - .005, z + .06), (.006, .005, .022), .001)]))
    T("kart led", kr, "kartled", birlestir([m.blok((x + .02 + i * .008, y1 - .0088, z + .078), (.0022, .0012, .0014), .0004, 1) for i in range(4)]))
    T("kart yol", kr, "kartyol", birlestir([m.blok((x + .012 + i * .0, y1 - .0097, z - .010 + q), (.026, .0002, .0005), .0001, 1) for i in range(1) for q in np.linspace(-.006, .012, 9)] + [m.blok((x - .050, y1 - .0097, z + q), (.010, .0002, .0005), .0001, 1) for q in np.linspace(-.010, .016, 10)] + [m.blok((x - .02 + q, y1 - .0097, z + .036), (.0005, .0002, .012), .0001, 1) for q in np.linspace(-.013, .013, 11)]))
    # fişler
    T("evirici hv fis", "motor", "turuncu", birlestir([m.konnektor((x + .090, .588, z - .080), "-z", .030, .017, .022), m.konnektor((x + .02, .588, z - .080), "-z", .016, .014, .024), m.konnektor((x - .145, .588, z - .080), "-z", .012, .013, .022)]))
    T("evirici fis", "motor", "plastik", m.konnektor((x - .045, .592, z - .104), "-z", .020, .012, .022))
    T("evirici su", "motor", "alu", birlestir([m.boru([(-.150, .588, 1.535), (-.185, .588, 1.535)], .0088, duz=1), m.boru([(-.150, .585, 1.400), (-.185, .585, 1.400)], .0080, duz=1), m.boru([(.150, .588, 1.400), (.190, .588, 1.400)], .0088, duz=1)]))


def aku(a):
    """12 V akü: kasa, kapak, kutup başları, kelepçeler; eksi kelepçe ayrı katman (kopan bağlantı)"""
    T = lambda ad, kt, mal, g: a.ekle(ad, kt, mal, g, 1)  # noqa: E731
    x, y, z = AKU
    bx, by, bz = .120, .078, .086
    k = "aku"
    T("aku tepsi", k, "siyahsac", birlestir([m.blok((x, y - by - .010, z), (bx + .012, .006, bz + .012), .004), m.blok((x, y - by + .006, z + bz + .009), (bx + .010, .018, .003), .002), m.blok((x + bx + .009, y - by + .006, z), (.003, .018, bz + .010), .002), m.blok((x - .02, y - by - .055, z - .02), (.05, .045, .05), .006)]))
    kab = [m.blok((x + q, y - .012, z + s * (bz + .0006)), (.0022, .050, .0016), .001, 2) for s in (-1, 1) for q in np.linspace(-.108, .108, 13) if abs(q) > .075 or s < 0]
    kab += [m.blok((x + s * (bx + .0006), y - .012, z + q), (.0016, .050, .0022), .001, 2) for s in (-1, 1) for q in np.linspace(-.072, .072, 8)]
    T("aku kasa", k, "akukasa", birlestir([m.blok((x, y - .008, z), (bx, by - .008, bz), .006), *kab]))
    ky = y + by - .010
    T("aku kapak", k, "akukapak", birlestir([m.blok((x, ky, z), (bx + .003, .012, bz + .003), .005), m.blok((x, ky + .014, z - .012), (bx - .010, .006, .044), .004), m.blok((x, ky + .012, z + .060), (bx - .052, .004, .018), .003)]))
    T("aku tapa", k, "akukasa", birlestir([m.cevirme([(0, .0), (.0105, 0), (.0105, .0025), (.009, .0035), (0, .0035)], eksen="y", yer=(x - .085 + i * .034, ky + .020, z - .012))[0] for i in range(6)] + [m.blok((x - .085 + i * .034, ky + .0240, z - .012), (.007, .0008, .0014), .0005, 1) for i in range(6)]))
    T("aku tutamak", k, "akukasa", m.boru([(x - .085, ky + .006, z + bz + .004), (x - .080, ky + .010, z + bz + .014), (x, ky + .011, z + bz + .017), (x + .080, ky + .010, z + bz + .014), (x + .085, ky + .006, z + bz + .004)], .0045))
    # ön etiket
    T("aku etiket", k, "akuetiket", m.blok((x, y - .012, z + bz + .0012), (.070, .044, .0008), .0006, 1))
    T("aku etiket serit", k, "etiket", m.blok((x, y - .046, z + bz + .0021), (.070, .010, .0003), .0002, 1))
    a.yazilar += [("aku volt", k, "12 V", .050, "beyazyazi", (x, y + .000, z + bz + .0024), np.eye(3)), ("aku alt", k, "AKÜ", .014, "yazi", (x, y - .046, z + bz + .0028), np.eye(3))]
    # kutup başları: artı kabine yakın değil, önde ve dışta
    px, pz, yk = .088, .060, ky + .012
    for s, ad in ((1, "arti"), (-1, "eksi")):
        T(f"kutup {ad}", k, "kursun" if s > 0 else "kursuneksi", m.cevirme([(0, 0), (.013, 0), (.013, .003), (.0092, .003), (.0084, .021), (.0075, .022), (0, .022)], eksen="y", yer=(x + s * px, yk, z + pz))[0])
    a.yazilar += [("arti", k, "+", .030, "kirmizi", (x + px - .030, ky + .0126, z + pz + .004), m.YON["+y"]), ("eksi", k, "–", .030, "yazi", (x - px + .030, ky + .0126, z + pz + .004), m.YON["+y"])]

    def kelepce(cx, kt, uc):
        hal, _ = m.cevirme([(.0090, .004), (.0150, .004), (.0155, .006), (.0155, .015), (.0150, .017), (.0090, .017)], 8, 352, eksen="y", yer=(cx, yk, z + pz))
        g = [hal, m.blok((cx, yk + .0105, z + pz - .021), (.0100, .0060, .008), .0015), m.blok((cx + uc * .024, yk + .0095, z + pz), (.013, .0032, .009), .0015)]
        T(f"kelepce {kt}", kt, "pirinc", birlestir(g))
        T(f"kelepce civata {kt}", kt, "celik", birlestir([m.civata((cx + .0100, yk + .0105, z + pz - .021), "+x", .0048, .006), m.civata((cx - .0100, yk + .0105, z + pz - .021), "-x", .0040, .004), m.civata((cx + uc * .028, yk + .0125, z + pz), "+y", .0050, .005)]))
    kelepce(x + px, "arti", 1)
    kelepce(x - px, "eksi", -1)
    T("arti kapak", "arti", "kirmizi", birlestir([m.blok((x + px + .006, yk + .030, z + pz - .004), (.030, .0040, .024), .003), m.blok((x + px + .006, yk + .020, z + pz - .027), (.030, .012, .002), .0015)]))
    T("arti kablo", "arti", "kirmizi", m.boru([(x + px + .028, yk + .012, z + pz), (x + px + .046, yk + .016, z + pz - .002), (x + px + .052, yk - .010, z + pz - .02), (x + px + .042, yk - .06, z + pz - .05), (x + .10, y - .09, z - .02)], .0068))
    T("eksi kablo", "eksi", "siyahkablo", m.boru([(x - px - .026, yk + .012, z + pz), (x - px - .050, yk + .018, z + pz + .002), (x - px - .068, yk + .002, z + pz + .008), (x - px - .072, yk - .05, z + pz + .006), (x - px - .05, y - .11, z + pz)], .0068))
    T("aku baski", k, "siyahsac", birlestir([m.blok((x, ky + .0235, z - .062), (bx + .010, .0025, .011), .0015), m.blok((x, ky + .0265, z - .062), (bx + .006, .0025, .003), .0015), *[m.blok((x + s * (bx + .010), y - .01, z - .062), (.0025, .090, .003), .001) for s in (-1, 1)]]))
    T("aku baski civata", k, "celik", birlestir([m.civata((x + s * (bx + .004), ky + .026, z - .062), "+y", .0055, .008) for s in (-1, 1)]))


GEREC = {
    "govdeic": ("#7c0510", dict(puruz=.38, parlak=.3)), "kece": ("#24272c", dict(puruz=.95)), "lastikic": ("#101113", dict(puruz=.62)), "celik": ("#b9bdc2", dict(metal=1, puruz=.24)), "siyahsac": ("#15171a", dict(puruz=.42, metal=.2)),
    "dokum": ("#a9adb2", dict(metal=.92, puruz=.42, doku=(420, .22))), "alu": ("#c9cdd2", dict(metal=1, puruz=.28)), "petekal": ("#5b6068", dict(metal=.9, puruz=.45)), "kesik": ("#1c5cf5", dict(puruz=.35, kaplama=.5)), "sac": ("#7e848b", dict(metal=.95, puruz=.34)),
    "bakir": ("#c8622a", dict(metal=1, puruz=.22, isik=.0001, irenk="#ff2408")), "miknatis": ("#3c4148", dict(metal=1, puruz=.3)), "koyudelik": ("#0b0c0d", dict(puruz=.8)), "turuncu": ("#ff5a00", dict(puruz=.38, parlak=.4)), "hvkablo": ("#ff5a00", dict(puruz=.42, parlak=.4)), "hortum": ("#17181b", dict(puruz=.5)),
    "kap": ("#eef0ee", dict(puruz=.22, saydam=.42)), "antifriz": ("#1f7be0", dict(puruz=.1, saydam=.85)), "mavikapak": ("#1450c8", dict(puruz=.35)), "etiket": ("#f4f5f6", dict(puruz=.4)), "sarietiket": ("#ffc400", dict(puruz=.4)), "beyazyazi": ("#ffffff", dict(puruz=.4)),
    "pcb": ("#0b5a34", dict(puruz=.35, kaplama=.4)), "cip": ("#121316", dict(puruz=.4)), "kartled": ("#38ff8a", dict(isik=1.0, irenk="#38ff8a")), "kartyol": ("#d9b45a", dict(metal=1, puruz=.3, isik=.0001, irenk="#4dffa0")),
    "akukasa": ("#25282d", dict(puruz=.42)), "akukapak": ("#cfd3d8", dict(puruz=.40)), "akuetiket": ("#1c4fd6", dict(puruz=.35)), "kursun": ("#8b9096", dict(metal=.9, puruz=.42)), "pirinc": ("#c9b27a", dict(metal=1, puruz=.32)), "kirmizi": ("#d4141a", dict(puruz=.4)), "siyahkablo": ("#0e0f11", dict(puruz=.45)),
}

SARJ = (-1.355, .888, .098, .078)       # şarj kapağı: z, y, yarı en, yarı boy (sol arka çamurluk)


def sarj(a):
    """Sol arka çamurluktaki şarj girişi, kapağı, fiş ve kilit pimi. Yerel eksen: a sağa (arkaya), b yukarı, h dışa"""
    z, y, w, h = SARJ
    (P,), (N,) = a.yer("Y", np.array([[z, y]]))
    N = N / np.linalg.norm(N)
    B = np.array([0, 1., 0]) - N * N[1]
    B /= np.linalg.norm(B)
    R = np.stack([np.cross(B, N), B, N], 1)
    gx, gy = .026, .018                 # Tip 2 yuvasının merkezi
    T = lambda ad, kt, mal, g: a.ekle(ad, kt, mal, d.tasi(g, P, R), 1)  # noqa: E731
    kat = "arkacamurluk"

    def de(r, k=0):                     # tepesi düz daire (Tip 2 biçimi)
        q = m.cember(r, 56, (gx, gy))
        q[:, 1] = np.minimum(q[:, 1], gy + r * .80)
        return q
    dc = m.yuvarlak(.0315, .0150, .0149, 12, (gx, gy - .0475))
    T("sarj tabla", kat, "plastik", birlestir([m.govde(m.yuvarlak(w - .010, h - .008, .024), -.052, -.034, yon="+z", pah=.003), m.govde(m.zarf([(gx, gy, .0415), (gx - .02, gy - .0475, .020), (gx + .02, gy - .0475, .020)]), -.036, -.022, yon="+z", pah=.0045)]))
    T("sarj agiz", kat, "siyahsac", birlestir([m.govde(de(.0345), -.024, -.010, yon="+z", delik=[de(.0302)], pah=.0015), m.govde(m.yuvarlak(.0355, .0190, .0189, 12, (gx, gy - .0475)), -.024, -.012, yon="+z", delik=[dc], pah=.0015)]))
    T("sarj dip", kat, "koyudelik", birlestir([m.govde(de(.0300), -.0225, -.0215, yon="+z"), m.govde(dc, -.0225, -.0215, yon="+z")]))
    T("sarj gobek", kat, "plastik", m.govde(de(.0248), -.022, -.0130, yon="+z", pah=.0012))
    pim = [(0, 0, .0052), (-.0118, 0, .0048), (.0118, 0, .0048), (-.0068, -.0112, .0048), (.0068, -.0112, .0048), (-.0062, .0108, .0034), (.0062, .0108, .0034)]
    hal = lambda u, v, r0, r1, h0, h1: m.cevirme([(r0, h0), (r1, h0), (r1, h1), (r0, h1)], eksen="z", yer=(gx + u, gy + v, 0))[0]  # noqa: E731
    T("sarj pim yuva", kat, "siyahsac", birlestir([hal(u, v, r * .74, r, -.0135, -.0122) for u, v, r in pim]))
    T("sarj pim delik", kat, "koyudelik", birlestir([hal(u, v, 0, r * .74, -.0135, -.01295) for u, v, r in pim]))
    T("sarj pim", kat, "pirinc", birlestir([hal(u, v, 0, r * .40, -.0135, -.0126) for u, v, r in pim] + [hal(u, -.0475, 0, .0050, -.022, -.0135) for u in (-.0140, .0140)]))
    T("sarj dc yuva", kat, "plastik", birlestir([hal(u, -.0475, .0072, .0088, -.022, -.0125) for u in (-.0140, .0140)]))
    # ışık halkası: iki yay
    yay = lambda b0, b1: np.concatenate([m.cember(.0405, 24, (gx, gy), b0, b1), m.cember(.0375, 24, (gx, gy), b0, b1)[::-1]])  # noqa: E731
    T("sarj isik", kat, "sarjisik", birlestir([m.govde(yay(*q), -.024, -.0205, yon="+z", pah=.0008) for q in ((-38, 52), (128, 218))]))
    # kilit: gövde ve aşağı inen pim
    T("sarj kilit", kat, "siyahsac", birlestir([m.blok((gx, gy + .0450, -.014), (.0125, .0085, .012), .002), m.blok((gx, gy + .0370, -.004), (.0055, .0020, .0055), .0012)]))
    T("kilit pimi", "kilitpim", "kilitpim", m.cevirme([(0, -.0125), (.0026, -.0125), (.0034, -.0115), (.0034, .008), (0, .008)], eksen="y", yer=(gx, gy + .0370, -.004))[0])
    # sol taraf: düğme ve simge etiketi
    T("sarj dugme", kat, "piyano", m.blok((-.060, .034, -.0325), (.018, .0105, .003), .0015))
    T("sarj etiket", kat, "etiket", m.blok((-.055, -.018, -.0335), (.022, .013, .0006), .0004, 1))
    T("sarj etiket simge", kat, "etiketmavi", birlestir([m.blok((-.071 + i * .0105, -.013, -.0327), (.0036, .0044, .0003), .0002, 1) for i in range(4)] + [m.blok((-.071 + i * .0105, -.0245, -.0327), (.0036, .0018, .0003), .0002, 1) for i in range(4)]))
    T("sarj vida", kat, "celik", birlestir([m.civata((u, v, -.0335), "+z", .0034, .002) for u, v in ((-.080, .055), (-.080, -.052), (-.030, .058), (-.030, -.058), (.078, -.058))]))
    # kapağın iç yüzü ve menteşe kolu
    T("sarj kapak ic", "sarjkapak", "plastik", birlestir([d.tasi(m.govde(m.yuvarlak(w - .007, h - .007, .024), .004, .012, yon="-z", pah=.003), (0, 0, .0005)), m.blok((0, 0, -.0125), (w - .03, h - .03, .0015), .001), m.boru([(-w + .030, 0, -.010), (-w + .008, 0, -.020), (-w - .004, 0, -.030)], lambda u: (.0055, .022, 6))]))
    a.bilgi["sarj"] = dict(P=P.tolist(), R=R.tolist(), mentese=(P + R @ [-w - .002, 0, -.026]).tolist(), agiz=(P + R @ [gx, gy, -.012]).tolist(), kilit=(P + R @ [gx, gy + .036, -.004]).tolist())

    # fiş (takılı konumda modellenir)
    F = "fis"
    burun = m.govde(de(.0290), -.0205, .012, yon="+z", delik=[de(.0256)], pah=.001)
    T("fis burun", F, "plastik", birlestir([burun, m.govde(de(.0256), -.006, .012, yon="+z")]))
    T("fis yaka", F, "fisgri", birlestir([m.govde(de(.0345), .009, .015, yon="+z", pah=.002), m.blok((gx, gy + .0290, .004), (.0090, .0028, .008), .001)]))
    yol = [(gx, gy, .012), (gx, gy, .045), (gx, gy - .004, .078), (gx, gy - .022, .112), (gx, gy - .055, .138), (gx, gy - .098, .156), (gx, gy - .142, .168)]

    def kes(u):
        v = np.interp(u, [0, .06, .22, .42, .60, .85, 1], [.0325, .0350, .0350, .0290, .0245, .0235, .0195])
        return v, v * np.interp(u, [0, .3, .5, 1], [1, 1.04, 1.12, 1.02]), 2.5
    T("fis govde", F, "fisgovde", m.boru(yol, kes, 24, 14))
    y = m.yumusat(yol, 14)
    t, U, V = m.cerceve(y)
    hk = []
    for i in range(46, 80, 4):          # tutma yerindeki halkalar
        q = y[i]
        r, v, _ = kes(i / (len(y) - 1) * .98)
        hk.append(m.boru([q + U[i] * (r + .0006) * np.cos(b) + V[i] * (v + .0006) * np.sin(b) for b in np.linspace(0, 2 * np.pi, 33)], .0011, 8, duz=1))
    T("fis halka", F, "plastik", birlestir(hk))
    T("fis dugme", F, "fismavi", m.blok((gx, gy + .0345, .052), (.0085, .0050, .014), .003, R=d.donme(0, 6)))
    T("fis serit", F, "etiket", birlestir([m.blok((gx + s * .0352, gy - .001, .046), (.0009, .0022, .020), .0006, 1) for s in (-1, 1)]))
    son = np.array(yol[-1])
    T("fis kablo boyun", F, "plastik", m.koruk(son + [0, .004, -.001], son + [0, -.046, .010], .0165, .0100, 6))
    dn = R.T @ np.array([0, 1., 0])
    yer = R.T @ (np.array([0, .013, 0]) - P)            # zemin yüksekliği (yerel)
    k0 = son + [0, -.044, .010]
    G = lambda x, yy, zz: R.T @ (np.array([x, yy, zz]) - P)  # noqa: E731
    W = P + R @ k0
    T("fis kablo", F, "siyahkablo", m.boru([k0, k0 + [0, -.05, .010], G(W[0] + .06, .48, W[2] - .01), G(W[0] + .15, .20, W[2] - .05), G(W[0] + .27, .045, W[2] - .12), G(W[0] + .45, .0105, W[2] - .25), G(W[0] + .85, .0105, W[2] - .30), G(W[0] + 1.5, .0105, W[2] + .10), G(W[0] + 3.2, .0105, W[2] + .45)], .0092, 20, 18))
    a.bilgi["fis"] = dict(yon=N.tolist())


def kabin(a):
    """Gösterge paneli, direksiyon, orta konsol ve vites seçici, koltuklar"""
    T = lambda ad, mal, g, kt="ic": a.ekle(ad, kt, mal, g, 1)  # noqa: E731
    b = m.blok
    kx = lambda p, x0, x1, pah=.004: m.govde([(-z, y) for z, y in p][::-1], x0, x1, yon="+x", pah=pah)  # noqa: E731
    T("taban", "hali", birlestir([b((0, .285, -.35), (.70, .035, 1.27), .02), b((0, .34, -.45), (.12, .05, 1.0), .03)]))
    # gösterge paneli: üç bant
    T("gogus ust", "ictrim", kx([(.925, 1.058), (.86, 1.056), (.76, 1.040), (.66, 1.012), (.590, .985), (.578, .972), (.585, .958), (.925, .958)], -.705, .705, .006))
    T("gogus oluk", "ictrim", birlestir([kx([(z + .0035, y + .0016), (z - .0035, y + .0005), (z - .0035, y - .004), (z + .0035, y - .004)], -.69, .69, .0006) for z, y in zip(np.linspace(.62, .76, 13), np.interp(np.linspace(.62, .76, 13), [.59, .66, .76], [.985, 1.012, 1.040]) + .0012)]))
    T("gogus orta", "kumas", kx([(.925, .954), (.585, .954), (.566, .948), (.552, .925), (.552, .885), (.566, .868), (.600, .862), (.925, .862)], -.705, .705, .008))
    T("ambiyans", "ambiyans", birlestir([b((s * .43, .9565, .580), (.255, .0022, .003), .001, 2) for s in (-1, 1)]))
    T("gogus alt", "ictrim", kx([(.925, .858), (.615, .858), (.600, .850), (.590, .81), (.610, .72), (.70, .60), (.925, .60)], -.705, .705, .008))
    T("torpido", "ictrim", b((-.42, .765, .594), (.235, .062, .008), .006, R=d.donme(0, 4)))
    # hava ızgaraları
    for x, y, w, h, n in ((-.082, .908, .068, .024, 5), (.082, .908, .068, .024, 5), (.625, .915, .048, .030, 6), (-.625, .915, .048, .030, 6)):
        T(f"izgara {x}", "piyano", m.govde(m.yuvarlak(w, h, .007), .535, .556, yon="+z", yer=(x, y, 0), delik=[m.yuvarlak(w - .005, h - .005, .004)], pah=.0015) if 0 else d.tasi(m.govde(m.yuvarlak(w, h, .007), -.004, .012, yon="-z", delik=[m.yuvarlak(w - .005, h - .005, .004)], pah=.0015), (x, y, .552)))
        T(f"izgara dip {x}", "koyudelik", b((x, y, .553), (w - .004, h - .004, .001), .0005, 1))
        T(f"izgara kanat {x}", "ictrim", birlestir([b((x, y + v, .545), (w - .005, .0010, .0065), .0008, 2, R=d.donme(0, -14)) for v in np.linspace(-h + .010, h - .010, n)] + [b((x + .0, y, .5385), (.007, .0045, .003), .0015)]))
    T("dortlu", "kirmizi", m.govde([(-.0060, -.005), (.0060, -.005), (0, .0055)], .0, .0015, yon="-z", yer=(0, .915, .5505)))
    T("dortlu yuva", "piyano", b((0, .908, .552), (.0105, .024, .002), .0015))
    # orta ekran
    R = d.donme(0, 10)
    ek = lambda g: d.tasi(g, (0, 1.012, .548), R)  # noqa: E731   ekran düzlemi: yüzü -z
    T("ekran govde", "piyano", ek(birlestir([m.govde(m.yuvarlak(.138, .066, .010), -.003, .010, yon="-z", pah=.003), b((0, -.045, .025), (.05, .02, .03), .006)])))
    T("ekran cam", "ekran", ek(m.govde(m.yuvarlak(.132, .060, .007), .009, .0104, yon="-z", pah=.0004)))
    pl = lambda x, y, w, h, r=.003, z=.0108: ek(m.govde(m.yuvarlak(w, h, min(r, w * .99, h * .99), 4, (x, y)), z - .0002, z, yon="-z"))  # noqa: E731   x: ekrana bakınca sağ
    T("ekran zemin", "ui1", pl(.014, 0, .113, .054))
    T("ekran sutun", "ui2", pl(-.116, 0, .011, .054))
    T("ekran kart", "ui3", birlestir([pl(.088, .026, .034, .022, z=.0111), pl(.088, -.026, .034, .022, z=.0111)]))
    T("ekran simge", "ui4", birlestir([pl(-.116, v, .0045, .0045, z=.0112) for v in (.040, .020, 0, -.020, -.040)] + [pl(.078, .033, .018, .0018, .001, .0114), pl(.074, .024, .014, .0014, .001, .0114), pl(.078, -.018, .018, .0018, .001, .0114)]))
    yl = lambda q, r: birlestir([ek(m.boru([(-x, y, -.0109) for x, y in q], r, 8, 10))])  # noqa: E731
    T("ekran harita", "ui5", birlestir([yl([(-.095, -.03), (-.05, -.022), (-.01, -.036), (.045, -.03)], .0009), yl([(-.085, .045), (-.06, .01), (-.055, -.05)], .0009), yl([(-.095, .02), (-.04, .028), (.045, .02)], .0009), yl([(.02, .05), (.012, .0), (.022, -.05)], .0009)]))
    T("ekran rota", "ui6", yl([(-.070, -.048), (-.058, -.012), (-.02, -.002), (.012, .012), (.018, .044)], .0016))
    # klima düğmeleri
    T("klima panel", "piyano", d.tasi(m.govde(m.yuvarlak(.142, .036, .012), -.002, .008, yon="-z", pah=.002), (0, .800, .592), d.donme(0, -4)))
    for i, x in enumerate((-.088, 0, .088)):
        T(f"klima {i}", "ictrim", m.cevirme([(0, 0), (.0225, 0), (.0225, .004), (.0200, .006), (.0195, .024), (.0180, .026), (0, .0255)], eksen="z", yer=(-x, .800, -.585))[0] if 0 else d.tasi(birlestir([m.cevirme([(0, 0), (.0225, 0), (.0225, .004), (.0200, .006), (.0195, .024), (.0180, .026), (0, .0255)], eksen="z")[0], *[b((.0197 * np.cos(t), .0197 * np.sin(t), .015), (.0006, .0009, .008), .0004, 1, R=d.donme(2, np.degrees(t))) for t in np.linspace(0, 2 * np.pi, 41)[:-1]]]), (x, .800, .584), d.donme(1, 180)))
        T(f"klima halka {i}", "krom", d.tasi(m.cevirme([(.0225, .0), (.0245, .0), (.0245, .0035), (.0225, .0045)], eksen="z")[0], (x, .800, .584), d.donme(1, 180)))
        T(f"klima isaret {i}", "etiket", b((x + .004 * (i - 1), .8135, .5575), (.0009, .0045, .0006), .0003, 1))
    # ön cam dibindeki ince gösterge şeridi
    Rg = d.donme(0, 14)
    gs = lambda g: d.tasi(g, (.35, 1.082, .800), Rg)  # noqa: E731
    T("gosterge govde", "piyano", gs(birlestir([m.govde(m.yuvarlak(.255, .030, .012), -.012, .010, yon="-z", pah=.003), b((0, -.028, .015), (.24, .012, .030), .006)])))
    T("gosterge cam", "ekran", gs(m.govde(m.yuvarlak(.250, .0255, .009), .009, .0102, yon="-z", pah=.0003)))
    A1_ = d.donme(1, 180)
    yz_ = lambda ad, met, boy, mal, x, y, kt="ic": a.yazilar.append((ad, kt, met, boy, mal, tuple(np.array([.35, 1.082, .800]) + Rg @ np.array([-x, y, -.0106])), Rg @ A1_))  # noqa: E731
    yz_("hiz", "0", .036, "isikyazi", -.015, 0)
    yz_("hiz birim", "km/h", .012, "isikyazi", .022, -.006)
    for i, h in enumerate("PRND"):
        yz_(f"gosterge {h}", h, .030, "vites" + h, .115 + i * .034, 0, "harf" + h)
    yz_("hazir", "READY", .012, "isikyazi", -.150, 0)
    # direksiyon: alt ve üstü basık simit
    egim = 24
    M, Rd = (.35, .965, .405), d.donme(0, egim)
    t = np.linspace(-np.pi / 2, 1.5 * np.pi, 97)
    us = 2 / 2.7
    rim = np.stack([.186 * np.sign(np.cos(t)) * np.abs(np.cos(t)) ** us, .168 * np.sign(np.sin(t)) * np.abs(np.sin(t)) ** us, 0 * t], 1)
    s_ = lambda g: d.tasi(g, M, Rd)  # noqa: E731   sürücüye bakan yüz -z
    T("simit", "deri", s_(m.boru(rim, .0155, 20, duz=1)))
    T("simit dikis", "dikis", s_(birlestir([b(rim[i] * [.918, .910, 1] + [0, 0, -.004], (.0006, .0022, .0006), .0003, 1, R=d.donme(2, np.degrees(np.arctan2(*(rim[i + 1] - rim[i - 1])[[1, 0]])) + 90 + 20)) for i in range(2, 95)])))
    T("gobek", "ictrim", s_(birlestir([d.tasi(m.govde(m.yuvarlak(.074, .060, .020), -.012, .030, yon="-z", pah=.012), (0, -.004, 0)), b((0, -.004, .045), (.045, .045, .04), .02)])))
    T("gobek halka", "krom", s_(d.tasi(m.govde(m.yuvarlak(.024, .017, .0165, 12), .029, .0315, yon="-z", delik=[m.yuvarlak(.0205, .0135, .0130, 12)], pah=.0008), (0, -.002, 0))))
    T("kol", "ictrim", s_(birlestir([b((s * .120, -.006, .002), (.060, .024, .010), .006) for s in (-1, 1)] + [b((s * .030, -.110, .004), (.011, .055, .008), .005) for s in (-1, 1)])))
    T("kol cerceve", "gumus", s_(birlestir([d.tasi(m.govde(m.yuvarlak(.036, .028, .006), .006, .0125, yon="-z", delik=[m.yuvarlak(.033, .025, .004)], pah=.001), (s * .118, -.006, 0)) for s in (-1, 1)])))
    T("kol tus", "piyano", s_(birlestir([d.tasi(m.govde(m.yuvarlak(.033, .025, .004), .004, .0100, yon="-z", pah=.0015), (s * .118, -.006, 0)) for s in (-1, 1)])))
    T("kol simge", "etiket", s_(birlestir([b((s * .118 + u, -.006 + v, -.0102), (.0032, .0007, .0003), .0002, 1) for s in (-1, 1) for u in (-.018, .018) for v in (-.014, 0, .014)] + [b((s * .118, -.006, -.0112), (.0035, .010, .0022), .001) for s in (-1, 1)])))
    T("kumanda kollari", "ictrim", s_(birlestir([m.boru([(s * .03, .012, .062), (s * .12, .022, .060), (s * .205, .030, .050)], lambda u: (.0075 + .003 * u, .0055 + .002 * u, 3)) for s in (-1, 1)] + [b((0, -.01, .085), (.05, .055, .06), .02)])))
    # orta konsol
    T("konsol", "ictrim", birlestir([kx([(.66, .745), (.575, .735), (.50, .660), (.420, .575), (.36, .552), (-.30, .552), (-.325, .535), (-.33, .34), (.66, .34)], -.098, .098, .010), b((0, .575, -.20), (.082, .042, .120), .016)]))
    T("konsol yan", "piyano", birlestir([kx([(.585, .765), (.50, .690), (.415, .592), (.355, .566), (.352, .556), (.42, .578), (.50, .665), (.575, .735)], s * .094 - .009, s * .094 + .009, .003) for s in (-1, 1)]))
    T("telefon gozu", "lastikic", d.tasi(birlestir([b((0, .002, 0), (.074, .003, .058), .003), *[b((0, .006, v), (.066, .0014, .0020), .0012, 2) for v in np.linspace(-.046, .046, 9)]]), (0, .622, .466), d.donme(0, 47)))
    T("konsol panel", "piyano", birlestir([b((0, .5535, .200), (.082, .0040, .150), .003), ]))
    T("bardak", "koyudelik", birlestir([m.cevirme([(0, .5570), (.0345, .5570), (.0345, .5576), (0, .5576)], eksen="y", yer=(0, 0, z))[0] for z in (.018,)]))
    T("bardak halka", "gumus", birlestir([m.cevirme([(.0345, .557), (.0385, .557), (.0385, .5590), (.0365, .5602), (.0345, .5590)], eksen="y", yer=(0, 0, z))[0] for z in (.018,)]))
    # vites seçici: oluk, kol, R N D harfleri, P düğmesi
    vx, vz, vy = .022, .225, .5575
    T("secici oluk", "koyudelik", d.tasi(m.govde(m.yuvarlak(.0205, .056, .009), 0, .0006, yon="+y"), (vx, vy, vz)))
    T("secici cerceve", "gumus", d.tasi(m.govde(m.yuvarlak(.0240, .0595, .012), 0, .0032, yon="+y", delik=[m.yuvarlak(.0205, .056, .009)], pah=.0010), (vx, vy, vz)))
    kol = [m.govde([(-.0165, .000), (-.0150, .026), (-.0085, .0365), (.0060, .0385), (.0125, .034), (.0150, .024), (.0165, 0)][::-1], -.0165, .0165, yon="+x", pah=.004, yer=(vx, vy + .003, vz))]
    T("secici", "gumus", birlestir(kol), "secici")
    T("secici tirtik", "piyano", birlestir([b((vx, vy + .003 + .0345 + .0032 * (1 - (v / .009) ** 2), vz - .001 - v), (.0125, .0009, .0010), .0006, 1) for v in np.linspace(-.0065, .0085, 6)] + [b((vx, vy + .018, vz - .0168), (.0105, .009, .0012), .001)]), "secici")
    T("secici taban", "lastikic", b((vx, vy + .002, vz), (.0190, .0025, .050), .002), "secici taban")
    yk = lambda ad, met, boy, mal, x, z, kt: a.yazilar.append((ad, kt, met, boy, mal, (x, vy + .0004, z), m.YON["+y"] @ A1_ @ d.donme(0, 0)))  # noqa: E731
    Rk = np.array([[-1, 0, 0], [0, 0, 1], [0, 1, 0.]])     # sürücü arkadan bakar: harf üstü öne, sağı -x
    for h, z in (("R", vz + .036), ("N", vz), ("D", vz - .036)):
        a.yazilar.append((f"konsol {h}", "harf" + h, h, .020, "vites" + h, (vx - .040, vy + .0006, z), Rk))
    T("p dugme", "ictrim", d.tasi(m.govde(m.yuvarlak(.0165, .0130, .005), 0, .0055, yon="+y", pah=.0018), (vx - .003, vy, .138)), "pdugme")
    T("p dugme cerceve", "gumus", d.tasi(m.govde(m.yuvarlak(.0190, .0155, .0065), 0, .0024, yon="+y", delik=[m.yuvarlak(.0168, .0133, .005)], pah=.0008), (vx - .003, vy, .138)))
    a.yazilar.append(("konsol P", "harfP", "P", .017, "vitesP", (vx - .003, vy + .0058, .138), Rk))
    T("park freni", "ictrim", d.tasi(birlestir([m.govde(m.yuvarlak(.0125, .0150, .004), 0, .0060, yon="+y", pah=.0018)]), (-.048, vy, .140)))
    T("park freni simge", "kirmizi", d.tasi(m.govde(m.cember(.0050, 24), 0, .0004, yon="+y", delik=[m.cember(.0038, 24)]), (-.048, vy + .0060, .140)))
    a.bilgi["secici"] = dict(pivot=[vx, vy - .01, vz], odak=[vx, vy + .02, vz], serit=[.35 - .16, 1.082, .79])
    # pedallar
    T("pedal", "lastikic", birlestir([b((.27, .425, .715), (.024, .060, .005), .004, R=d.donme(0, 28)), b((.375, .455, .690), (.040, .026, .006), .005, R=d.donme(0, 30))]))

    def yastik(g, yer, der):
        return d.tasi(birlestir(g), yer, d.donme(0, -der))
    for x in (-.35, .35):
        z0, y0 = .02, .395
        otur = [b((0, .0, -.155 + i * .105), (.158, .062, .056), .026, 5) for i in range(4)]
        T(f"minder {x}", "kumaskoyu", d.tasi(birlestir(otur), (x, y0 + .02, z0), d.donme(0, -6)))
        T(f"minder yan {x}", "kumas", d.tasi(birlestir([b((s * .195, .012, -.005), (.050, .080, .245), .042, 6) for s in (-1, 1)] + [b((0, -.01, .225), (.17, .068, .040), .030, 5)]), (x, y0 + .02, z0), d.donme(0, -6)))
        sy, sz = y0 + .10, z0 - .245
        T(f"sirt {x}", "kumaskoyu", yastik([b((0, .06 + i * .105, .010), (.150, .056, .050), .026, 5) for i in range(3)], (x, sy, sz), 17))
        T(f"sirt ust {x}", "kumas", yastik([b((0, .405, .006), (.172, .088, .050), .034, 6), *[b((s * .185, .215, .018), (.047, .235, .070), .042, 6) for s in (-1, 1)]], (x, sy, sz), 17))
        T(f"sirt serit {x}", "dikis", yastik([b((0, .3115, .0572), (.146, .0016, .0008), .0006, 1)], (x, sy, sz), 17))
        T(f"sirt arka {x}", "ictrim", yastik([b((0, .24, -.045), (.205, .275, .022), .020, 5)], (x, sy, sz), 17))
        T(f"baslik {x}", "kumas", yastik([b((0, .600, .020), (.128, .078, .046), .036, 6)], (x, sy, sz), 17))
        T(f"baslik mil {x}", "krom", yastik([m.boru([(s * .055, .46, .012), (s * .055, .56, .014)], .0055, duz=1) for s in (-1, 1)], (x, sy, sz), 17))
        T(f"kizak {x}", "siyahsac", birlestir([b((x + s * .17, .335, z0), (.016, .020, .24), .004) for s in (-1, 1)]))
    T("arka minder", "kumaskoyu", birlestir([b((x, .52, -.83 + i * .14), (.196, .070, .073), .028, 5) for x in (-.41, 0, .41) for i in (-1, 0, 1)]))
    T("arka sirt", "kumas", d.tasi(birlestir([b((x, .10 + i * .145, .01), (.196, .076, .060), .032, 5) for x in (-.41, 0, .41) for i in range(4)] + [b((0, .30, -.06), (.61, .33, .02), .015)]), (0, .58, -1.10), d.donme(0, -20)))
    T("arka baslik", "kumas", birlestir([b((x, 1.235, -1.325), (.112, .062, .042), .032, 6) for x in (-.40, 0, .40)]))
    T("kemer dugme", "kirmizi", birlestir([b((s * .115, .545, -.16), (.007, .010, .006), .002) for s in (-1, 1)]))
    a.ekle("ic ayna", "cam", "piyano", birlestir([b((0, 1.395, .30), (.118, .034, .012), .011, 4), m.boru([(0, 1.41, .31), (0, 1.445, .33), (0, 1.452, .36)], .010)]), 1)
    a.ekle("ic ayna cam", "cam", "ayna", b((0, 1.395, .2875), (.110, .027, .001), .0008, 1), 1)


GEREC.update({
    "kursuneksi": ("#8b9096", dict(metal=.9, puruz=.42, isik=.0001, irenk="#ff2a10")), "bariyer": ("#20242b", dict(puruz=.55)), "sasiyazi": ("#0b0c0e", dict(puruz=.4, isik=.0001, irenk="#ff5a00")), "kivilcim": ("#ffd9a0", dict(isik=14.0, irenk="#ffb060")),
    "sarjisik": ("#ffffff", dict(isik=3.0, irenk="#ffffff")), "kilitpim": ("#d5d9de", dict(metal=1, puruz=.18, isik=.0001, irenk="#ff7a1a")), "etiketmavi": ("#1c4fd6", dict(puruz=.4)),
    "fisgovde": ("#1d2024", dict(puruz=.40)), "fisgri": ("#c9cdd2", dict(puruz=.38)), "fismavi": ("#1c5cf5", dict(puruz=.35, kaplama=.4)),
    "hali": ("#1c1d20", dict(puruz=.95)), "kumaskoyu": ("#3b3f46", dict(puruz=.92, doku=(300, .5))), "deri": ("#1b1c1f", dict(puruz=.48)), "dikis": ("#c7ccd3", dict(puruz=.7)), "ambiyans": ("#1c5cf5", dict(isik=4.0, irenk="#2f7bff")), "isikyazi": ("#e9f2ff", dict(isik=2.2, irenk="#e9f2ff")),
    "ui1": ("#0c1a30", dict(isik=.9, irenk="#0c1a30", puruz=.2)), "ui2": ("#142a4c", dict(isik=.9, irenk="#142a4c")), "ui3": ("#1f3f70", dict(isik=.9, irenk="#1f3f70")), "ui4": ("#dce8ff", dict(isik=1.2, irenk="#dce8ff")), "ui5": ("#3c5f94", dict(isik=1.0, irenk="#3c5f94")), "ui6": ("#38a0ff", dict(isik=2.2, irenk="#38a0ff")),
    **{"vites" + h: ("#e9f2ff", dict(isik=2.0, irenk="#e9f2ff")) for h in "PRND"},
})
