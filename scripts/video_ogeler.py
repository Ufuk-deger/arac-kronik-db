"""Kısa videoların hareketli öğeleri (Pillow): kasa çizimi, sorun ikonları, risk göstergesi, kilometre sayacı, Caronic işareti.

Her öğe t (saniye, öğenin kendi başlangıcından) alır ve RGBA katman döndürür. Çizimler 2 kat büyük yapılıp küçültülür.
Fotoğraf kullanılmaz; araç, sitedeki kasa tipi çiziminden (site_uret.KASA_SVG) üretilir.
"""
import math
import re

from PIL import Image, ImageDraw, ImageFilter

AMBER, YAZI, ZEMIN = (245, 158, 11), (245, 247, 251), (11, 16, 32)
MAVI, MAVI_ACIK = (59, 130, 246), (147, 197, 253)
RISK_RENK = {"Yüksek": (248, 113, 113), "Orta": (251, 191, 36), "Düşük": (52, 211, 153)}


def katman(en, boy):
    return Image.new("RGBA", (int(en), int(boy)), (0, 0, 0, 0))


def kolay(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def zipla(x):
    """Hafif taşmalı yerleşme (back-out)."""
    x = min(1.0, max(0.0, x))
    c = 1.7
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


# ---------------------------------------------------------------- kasa çizimi

def _yol(d, olcek, ox=0, oy=0):
    """SVG yolu (M, L, C, Z; mutlak) -> çokgen listesi."""
    parcalar, cur, nokta = [], [], (0, 0)
    for kom, sayilar in re.findall(r"([MLCZ])([^MLCZ]*)", d):
        s = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", sayilar)]
        if kom == "M":
            if cur:
                parcalar.append(cur)
            nokta = (s[0], s[1]); cur = [nokta]
        elif kom == "L":
            for i in range(0, len(s), 2):
                nokta = (s[i], s[i + 1]); cur.append(nokta)
        elif kom == "C":
            for i in range(0, len(s), 6):
                p0, p1, p2, p3 = nokta, (s[i], s[i + 1]), (s[i + 2], s[i + 3]), (s[i + 4], s[i + 5])
                for k in range(1, 13):
                    u = k / 12
                    x = (1 - u) ** 3 * p0[0] + 3 * (1 - u) ** 2 * u * p1[0] + 3 * (1 - u) * u ** 2 * p2[0] + u ** 3 * p3[0]
                    y = (1 - u) ** 3 * p0[1] + 3 * (1 - u) ** 2 * u * p1[1] + 3 * (1 - u) * u ** 2 * p2[1] + u ** 3 * p3[1]
                    cur.append((x, y))
                nokta = p3
        elif kom == "Z" and cur:
            parcalar.append(cur); cur = []
    if cur:
        parcalar.append(cur)
    return [[(ox + x * olcek, oy + y * olcek) for x, y in p] for p in parcalar]


class Kasa:
    """Yandan araç çizimi; gövde bir kez çizilir, tekerlekler her karede döner."""

    def __init__(self, tanim, en):
        govde, cam, t1, t2, r, ty = tanim
        self.olcek = en / 160
        o = self.olcek * 2
        self.boy = int(64 * self.olcek)
        k = katman(en * 2, self.boy * 2)
        d = ImageDraw.Draw(k)
        for p in _yol(govde, o):
            d.polygon(p, fill=(30, 44, 82, 255), outline=(96, 130, 200, 255), width=max(2, int(o * 0.9)))
        for p in _yol(cam, o):
            d.polygon(p, fill=(12, 20, 42, 255))
            d.line(p + [p[0]], fill=(147, 197, 253, 110), width=max(1, int(o * 0.5)))
        # far ve stop
        d.ellipse((o * 141, o * (ty - 12), o * 146, o * (ty - 8)), fill=(253, 230, 138, 255))
        self.govde = k.resize((int(en), self.boy), Image.LANCZOS)
        self.tekerler = [(t1 * self.olcek, ty * self.olcek, r * self.olcek) for t1 in (t1, t2)]

    def ciz(self, aci):
        k = self.govde.copy()
        d = ImageDraw.Draw(k)
        for x, y, r in self.tekerler:
            d.ellipse((x - r, y - r, x + r, y + r), fill=(18, 24, 40, 255), outline=(70, 86, 120, 255), width=max(2, int(r * 0.12)))
            d.ellipse((x - r * 0.55, y - r * 0.55, x + r * 0.55, y + r * 0.55), fill=(60, 74, 108, 255))
            for i in range(5):
                a = aci + i * 2 * math.pi / 5
                d.line((x, y, x + r * 0.5 * math.cos(a), y + r * 0.5 * math.sin(a)), fill=(150, 164, 196, 255), width=max(2, int(r * 0.1)))
            d.ellipse((x - r * 0.12, y - r * 0.12, x + r * 0.12, y + r * 0.12), fill=(200, 210, 230, 255))
        return k


# ---------------------------------------------------------------- ikonlar

IKON_ANAHTAR = [
    ("zincir", r"triger|zincir|kızak|gergi"),
    ("turbo", r"turbo|wastegate"),
    ("vites", r"şanzıman|vites|debriyaj|edc|dsg|cvt|x-?tronic|kavrama|mekatronik|tork konvert"),
    ("klima", r"klima|kompresör"),
    ("aku", r"akü|şarj|alternatör|elektrik|sigorta|marş"),
    ("sicaklik", r"termostat|su pompası|devirdaim|hararet|soğutma|radyatör|antifriz"),
    ("titresim", r"titre|silkele|takoz|vuruntu|tekleme|rölanti"),
    ("ekran", r"ekran|multimedya|navigasyon|yazılım"),
    ("damla", r"su girme|kaçak|sızıntı|sızdır|yağ eks|yağ yak|nem|buğu"),
    ("uyari", r"uyarı|lamba|enjeksiyon|arıza kodu|sensör"),
]


def ikon_turu(s):
    metin = f"{s['sorun_adi']} {s.get('etkilenen_parca', '')}".lower().replace("İ", "i")
    for tur, desen in IKON_ANAHTAR:
        if re.search(desen, metin):
            return tur
    return "anahtar"


def _dondur(nokta, merkez, aci):
    x, y = nokta[0] - merkez[0], nokta[1] - merkez[1]
    c, s = math.cos(aci), math.sin(aci)
    return (merkez[0] + x * c - y * s, merkez[1] + x * s + y * c)


def ikon(tur, t, boyut, renk):
    """Hareketli ikon: renkli halka içinde beyaz çizim. t saniye."""
    S = boyut * 2
    k = katman(S, S)
    d = ImageDraw.Draw(k)
    m = (S / 2, S / 2)
    nab = 1 + 0.04 * math.sin(t * 6)
    r = S * 0.46 * nab
    # parlayan halka
    d.ellipse((m[0] - r, m[1] - r, m[0] + r, m[1] + r), fill=renk + (40,), outline=renk + (255,), width=int(S * 0.025))
    w = int(S * 0.035)
    B = YAZI + (255,)
    u = S * 0.24
    if tur == "turbo":
        d.ellipse((m[0] - u * 1.15, m[1] - u * 1.15, m[0] + u * 1.15, m[1] + u * 1.15), outline=B, width=w)
        aci = t * 9
        for i in range(7):
            a = aci + i * 2 * math.pi / 7
            p = [_dondur((m[0] + u * 0.2, m[1]), m, a), _dondur((m[0] + u * 1.0, m[1] - u * 0.25), m, a),
                 _dondur((m[0] + u * 1.0, m[1] + u * 0.05), m, a), _dondur((m[0] + u * 0.2, m[1] + u * 0.18), m, a)]
            d.polygon(p, fill=B)
        d.ellipse((m[0] - u * 0.25, m[1] - u * 0.25, m[0] + u * 0.25, m[1] + u * 0.25), fill=renk + (255,))
    elif tur == "vites":
        aci = t * 2.2
        dis = 10
        nokta = []
        for i in range(dis * 4):
            a = aci + i * 2 * math.pi / (dis * 4)
            rr = u * (1.15 if (i % 4) in (1, 2) else 0.9)
            nokta.append((m[0] + rr * math.cos(a), m[1] + rr * math.sin(a)))
        d.polygon(nokta, fill=B)
        d.ellipse((m[0] - u * 0.4, m[1] - u * 0.4, m[0] + u * 0.4, m[1] + u * 0.4), fill=renk + (255,))
    elif tur == "klima":
        aci = t * 0.8
        for i in range(6):
            a = aci + i * math.pi / 3
            uc = (m[0] + u * 1.15 * math.cos(a), m[1] + u * 1.15 * math.sin(a))
            d.line((m[0], m[1], *uc), fill=B, width=w)
            for f in (0.55, 0.85):
                o = (m[0] + u * f * math.cos(a), m[1] + u * f * math.sin(a))
                for ek in (0.6, -0.6):
                    d.line((*o, o[0] + u * 0.3 * math.cos(a + ek), o[1] + u * 0.3 * math.sin(a + ek)), fill=B, width=int(w * 0.8))
    elif tur == "aku":
        x0, y0, x1, y1 = m[0] - u * 1.2, m[1] - u * 0.7, m[0] + u * 1.2, m[1] + u * 0.85
        d.rounded_rectangle((x0, y0, x1, y1), radius=u * 0.2, outline=B, width=w)
        for cx in (x0 + u * 0.5, x1 - u * 0.5):
            d.rectangle((cx - u * 0.18, y0 - u * 0.28, cx + u * 0.18, y0), fill=B)
        if math.sin(t * 9) > -0.3:
            d.polygon([(m[0] + u * 0.15, y0 + u * 0.15), (m[0] - u * 0.45, m[1] + u * 0.15), (m[0] - u * 0.02, m[1] + u * 0.15),
                       (m[0] - u * 0.2, y1 - u * 0.15), (m[0] + u * 0.45, m[1] - u * 0.1), (m[0] + u * 0.02, m[1] - u * 0.1)], fill=AMBER + (255,))
    elif tur == "sicaklik":
        x = m[0]
        d.rounded_rectangle((x - u * 0.22, m[1] - u * 1.1, x + u * 0.22, m[1] + u * 0.5), radius=u * 0.22, outline=B, width=w)
        d.ellipse((x - u * 0.42, m[1] + u * 0.3, x + u * 0.42, m[1] + u * 1.14), fill=(248, 113, 113, 255))
        seviye = 0.5 + 0.45 * (0.5 + 0.5 * math.sin(t * 3))
        d.rectangle((x - u * 0.1, m[1] + u * 0.5 - seviye * u * 1.4, x + u * 0.1, m[1] + u * 0.6), fill=(248, 113, 113, 255))
        for i in range(3):
            yy = m[1] - u * 0.8 + i * u * 0.45
            d.line((x + u * 0.45, yy, x + u * 0.8, yy), fill=B, width=int(w * 0.7))
    elif tur == "titresim":
        sx = math.sin(t * 42) * S * 0.018
        x0, y0 = m[0] - u * 0.9 + sx, m[1] - u * 0.45
        d.rounded_rectangle((x0, y0, x0 + u * 1.8, y0 + u * 1.15), radius=u * 0.12, outline=B, width=w)
        d.rectangle((x0 + u * 0.4, y0 - u * 0.35, x0 + u * 1.4, y0), outline=B, width=w)
        d.rectangle((x0 - u * 0.28, y0 + u * 0.3, x0, y0 + u * 0.8), fill=B)
        for yon in (-1, 1):
            for j in range(2):
                rr = u * (1.25 + j * 0.25) + math.sin(t * 10) * S * 0.008
                bb = (m[0] - rr, m[1] - rr, m[0] + rr, m[1] + rr)
                d.arc(bb, 150 if yon < 0 else -30, 210 if yon < 0 else 30, fill=B, width=int(w * 0.7))
    elif tur == "ekran":
        x0, y0, x1, y1 = m[0] - u * 1.2, m[1] - u * 0.8, m[0] + u * 1.2, m[1] + u * 0.7
        d.rounded_rectangle((x0, y0, x1, y1), radius=u * 0.15, outline=B, width=w)
        d.line((m[0] - u * 0.4, y1 + u * 0.35, m[0] + u * 0.4, y1 + u * 0.35), fill=B, width=w)
        for i in range(4):
            if math.sin(t * 13 + i * 1.7) > 0.2:
                yy = y0 + u * 0.25 + i * u * 0.3
                kay = math.sin(t * 7 + i) * u * 0.25
                d.rectangle((x0 + u * 0.2 + kay, yy, x1 - u * 0.4 + kay, yy + u * 0.12), fill=MAVI_ACIK + (220,))
    elif tur == "damla":
        dongu = (t * 0.9) % 1
        yy = m[1] - u * 1.0 + dongu * u * 1.4
        a = 1 - max(0, (dongu - 0.75) / 0.25)
        dr = u * 0.42
        d.polygon([(m[0], yy - dr * 1.6), (m[0] - dr * 0.85, yy), (m[0] + dr * 0.85, yy)], fill=MAVI_ACIK + (int(255 * a),))
        d.ellipse((m[0] - dr, yy - dr * 0.6, m[0] + dr, yy + dr * 1.0), fill=MAVI_ACIK + (int(255 * a),))
        if dongu > 0.7:
            g = (dongu - 0.7) / 0.3
            rr = u * (0.4 + g * 0.9)
            d.ellipse((m[0] - rr, m[1] + u * 0.85 - rr * 0.25, m[0] + rr, m[1] + u * 0.85 + rr * 0.25), outline=B[:3] + (int(255 * (1 - g)),), width=int(w * 0.6))
    elif tur == "uyari":
        yan = u * 2.3
        h = yan * math.sqrt(3) / 2
        ust = (m[0], m[1] - h * 0.62)
        p = [ust, (m[0] - yan / 2, m[1] + h * 0.38), (m[0] + yan / 2, m[1] + h * 0.38)]
        acik = 0.55 + 0.45 * (1 if math.sin(t * 7) > -0.2 else 0)
        d.polygon(p, fill=AMBER + (int(255 * acik),))
        d.rounded_rectangle((m[0] - u * 0.11, m[1] - h * 0.32, m[0] + u * 0.11, m[1] + h * 0.08), radius=u * 0.08, fill=ZEMIN + (255,))
        d.ellipse((m[0] - u * 0.13, m[1] + h * 0.16, m[0] + u * 0.13, m[1] + h * 0.16 + u * 0.26), fill=ZEMIN + (255,))
    elif tur == "zincir":
        # iki dişli arasında dönen zincir; baklalar yol boyunca akar, gergi tarafı titrer
        r1, r2 = u * 0.5, u * 0.36
        c1, c2 = (m[0], m[1] + u * 0.55), (m[0], m[1] - u * 0.75)
        for c, r, yon in ((c1, r1, 1), (c2, r2, -1)):
            dis = []
            for i in range(28):
                a = t * 3 * yon * (r1 / r) + i * 2 * math.pi / 28
                rr = r * (1.18 if i % 2 else 0.98)
                dis.append((c[0] + rr * math.cos(a), c[1] + rr * math.sin(a)))
            d.polygon(dis, outline=B, width=max(2, int(w * 0.5)))
            d.ellipse((c[0] - r * 0.25, c[1] - r * 0.25, c[0] + r * 0.25, c[1] + r * 0.25), fill=B)
        pay = u * 0.3
        titre = math.sin(t * 38) * S * 0.01
        sol = [(c2[0] - r2 - pay, c2[1]), (c1[0] - r1 - pay + titre, c1[1])]
        sag = [(c1[0] + r1 + pay, c1[1]), (c2[0] + r2 + pay, c2[1])]
        yol = []
        for (x0, y0), (x1, y1) in (sol, sag):
            for i in range(14):
                f = i / 14
                yol.append((x0 + (x1 - x0) * f + (math.sin(f * math.pi) * titre if x0 < m[0] else 0), y0 + (y1 - y0) * f))
        n = len(yol)
        kay = (t * 9) % 1
        for i in range(n):
            j = (i + kay) % n
            a, b = yol[int(j) % n], yol[(int(j) + 1) % n]
            f = j - int(j)
            x, y = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
            d.rounded_rectangle((x - u * 0.13, y - u * 0.07, x + u * 0.13, y + u * 0.07), radius=u * 0.06,
                                fill=renk + (255,) if i % 2 else B)
    else:   # anahtar
        aci = math.sin(t * 4) * 0.35 - 0.8
        bas = _dondur((m[0] + u * 0.65, m[1]), m, aci)
        kuyruk = _dondur((m[0] - u * 0.95, m[1]), m, aci)
        d.line((*kuyruk, *bas), fill=B, width=int(w * 1.8))
        rr = u * 0.42
        d.ellipse((bas[0] - rr, bas[1] - rr, bas[0] + rr, bas[1] + rr), fill=B)
        ag = _dondur((m[0] + u * 1.0, m[1]), m, aci)
        d.ellipse((ag[0] - rr * 0.5, ag[1] - rr * 0.5, ag[0] + rr * 0.5, ag[1] + rr * 0.5), fill=(0, 0, 0, 0))
        k2 = katman(S, S)
        ImageDraw.Draw(k2).ellipse((ag[0] - rr * 0.55, ag[1] - rr * 0.55, ag[0] + rr * 0.55, ag[1] + rr * 0.55), fill=(255, 255, 255, 255))
        k.paste((0, 0, 0, 0), (0, 0), k2)
    return k.resize((boyut, boyut), Image.LANCZOS)


def parilti(boyut, renk, guc=90):
    k = katman(boyut, boyut)
    ImageDraw.Draw(k).ellipse((boyut * 0.18, boyut * 0.18, boyut * 0.82, boyut * 0.82), fill=renk + (guc,))
    return k.filter(ImageFilter.GaussianBlur(boyut * 0.12))


# ---------------------------------------------------------------- risk göstergesi ve sayaç

RISK_KONUM = {"Düşük": 0.17, "Orta": 0.5, "Yüksek": 0.85}


def risk_gostergesi(risk, g, en):
    """Yarım daire üç renkli ölçek, ibre g (0-1 ilerleme) ile risk konumuna oturur."""
    S = en * 2
    k = katman(S, S * 0.62)
    d = ImageDraw.Draw(k)
    m = (S / 2, S * 0.56)
    r = S * 0.44
    renkler = [RISK_RENK["Düşük"], RISK_RENK["Orta"], RISK_RENK["Yüksek"]]
    for i, rk in enumerate(renkler):
        a0, a1 = 180 + i * 60 + 2, 180 + (i + 1) * 60 - 2
        etkin = (["Düşük", "Orta", "Yüksek"][i] == risk)
        d.arc((m[0] - r, m[1] - r, m[0] + r, m[1] + r), a0, a1, fill=rk + ((255,) if etkin else (90,)), width=int(S * 0.07))
    hedef = RISK_KONUM[risk]
    oran = hedef * zipla(g)
    a = math.pi * (1 + oran)
    d.line((m[0], m[1], m[0] + r * 0.78 * math.cos(a), m[1] + r * 0.78 * math.sin(a)), fill=YAZI + (255,), width=int(S * 0.03))
    d.ellipse((m[0] - S * 0.04, m[1] - S * 0.04, m[0] + S * 0.04, m[1] + S * 0.04), fill=YAZI + (255,))
    return k.resize((en, int(en * 0.62)), Image.LANCZOS)


def sayac_metni(km, g):
    """Kilometre aralığını 0'dan sayarak yazar."""
    a, b = (int(round(x * (0.25 + 0.75 * kolay(g)) / 1000) * 1000) for x in km)
    return f"{a:,} – {b:,} km".replace(",", ".")


# ---------------------------------------------------------------- Caronic işareti

def isaret(boyut, ibre_aci=None):
    s = 4 * boyut / 48
    k = katman(4 * boyut, 4 * boyut)
    d = ImageDraw.Draw(k)
    d.rounded_rectangle((0, 0, 4 * boyut - 1, 4 * boyut - 1), radius=int(12 * s), fill=(15, 23, 42))
    d.arc((10 * s, 10 * s, 38 * s, 38 * s), 45, 315, fill=(255, 255, 255), width=int(3.2 * s))
    for a, b in [((13, 31.5), (14.8, 30.5)), ((10.6, 24), (12.6, 24)), ((13, 16.5), (14.8, 17.5)), ((18.5, 11.5), (19.5, 13.3))]:
        d.line((a[0] * s, a[1] * s, b[0] * s, b[1] * s), fill=(148, 163, 184), width=int(1.6 * s))
    aci = math.radians(-41 if ibre_aci is None else ibre_aci)
    d.line((24 * s, 24 * s, (24 + 9.9 * math.cos(aci)) * s, (24 + 9.9 * math.sin(aci)) * s), fill=AMBER, width=int(3 * s))
    d.ellipse((21.2 * s, 21.2 * s, 26.8 * s, 26.8 * s), fill=AMBER)
    return k.resize((boyut, boyut), Image.LANCZOS)


def ucak(boyut, renk=YAZI):
    """Gönder (kâğıt uçak) işareti."""
    S = boyut * 2
    k = katman(S, S)
    d = ImageDraw.Draw(k)
    d.polygon([(S * 0.08, S * 0.46), (S * 0.92, S * 0.1), (S * 0.62, S * 0.9), (S * 0.47, S * 0.58)], fill=renk + (255,))
    d.line((S * 0.47, S * 0.58, S * 0.92, S * 0.1), fill=(11, 16, 32, 255), width=max(2, int(S * 0.04)))
    return k.resize((boyut, boyut), Image.LANCZOS)


def yer_imi(boyut, renk=YAZI):
    """Kaydet işareti."""
    S = boyut * 2
    k = katman(S, S)
    d = ImageDraw.Draw(k)
    d.polygon([(S * 0.25, S * 0.12), (S * 0.75, S * 0.12), (S * 0.75, S * 0.9), (S * 0.5, S * 0.68), (S * 0.25, S * 0.9)], fill=renk + (255,))
    return k.resize((boyut, boyut), Image.LANCZOS)
