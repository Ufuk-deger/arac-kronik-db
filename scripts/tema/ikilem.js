// İkilem videosunun sayfası: iki araç, büyük rakam, kelime kelime altyazı. kur(veri) bir kez, kare(t) her kare için çağrılır (scripts/tema/ikilem_uret.js).
const W = 1080, H = 1920, PI = Math.PI, k = document.getElementById('k'), c = k.getContext('2d');
const R = {vurgu: '#ffc52e', beyaz: '#fff', soluk: '#9fb4ea', risk: {'Düşük': '#5fe3a6', 'Orta': '#ffc52e', 'Yüksek': '#ff6a4d'}};
const sik = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), kar = (a, b, u) => a + (b - a) * u;
const yum = x => { x = sik(x); return x * x * x * (x * (x * 6 - 15) + 10); }, cikis = x => 1 - Math.pow(1 - sik(x), 4), usCikis = x => x >= 1 ? 1 : 1 - Math.pow(2, -10 * sik(x));
const yayli = x => x <= 0 ? 0 : 1 - Math.exp(-7 * x) * Math.cos(13 * x);
const yazi = (b, w = 800, g = 'normal', ara = 0) => { c.font = `${w} ${b}px Archivo`; c.fontStretch = g; c.letterSpacing = ara + 'px'; };
const TR = m => m.toLocaleUpperCase('tr-TR');
let V, S, foto = [], golge = [], zemin, logo, topak = [];

const resim = y => new Promise((o, h) => { const i = new Image(); i.onload = () => o(i); i.onerror = h; i.src = y; });
function tuval(w, h, f) { const x = Object.assign(document.createElement('canvas'), {width: w, height: h}); f(x.getContext('2d')); return x; }

/** Yer gölgesi: siluetin alt dışbükey hattı (tekerlekten tekerleğe) koyu doldurulup yumuşatılır; araç havada durmaz */
function golgeYap(im) {
  const w = 600, h = Math.round(w * im.height / im.width), p = 60, d = tuval(w, h, d => d.drawImage(im, 0, 0, w, h)).getContext('2d').getImageData(0, 0, w, h).data, n = [];
  for (let x = 0; x < w; x += 4) for (let y = h - 1; y >= 0; y--) if (d[(y * w + x) * 4 + 3] > 200) { while (n.length > 1 && (n.at(-1)[0] - n.at(-2)[0]) * (y - n.at(-2)[1]) - (n.at(-1)[1] - n.at(-2)[1]) * (x - n.at(-2)[0]) >= 0) n.pop(); n.push([x, y]); break; }
  return tuval(w + 2 * p, h + 2 * p, g => { g.translate(p, p); for (const [b, dy, a] of [[16, 9, .75], [5, 3, .85]]) { g.filter = `blur(${b}px)`; g.fillStyle = `rgba(1,3,14,${a})`; g.beginPath(); n.forEach(([x, y]) => g.lineTo(x, y + dy)); g.lineTo(w * .9, h * .55); g.lineTo(w * .12, h * .5); g.fill(); } });
}

async function kur(v) {
  V = v; S = v.parcalar; c.textBaseline = 'alphabetic';
  await Promise.all(['700 40px Archivo', '900 40px Archivo'].flatMap(f => [document.fonts.load(f, 'aA1'), document.fonts.load(f, 'ığşİ')]));
  foto = await Promise.all([1, 2].map(i => resim(`/foto/${i}`))); logo = await resim('/logo'); golge = foto.map(golgeYap);
  zemin = tuval(W, H, d => {
    d.fillStyle = '#040b26'; d.fillRect(0, 0, W, H);
    for (const [x, y, r, renk] of [[540, 860, 1050, 'rgba(28,92,245,.50)'], [160, 60, 820, 'rgba(21,131,230,.26)'], [980, 1900, 900, 'rgba(15,63,196,.34)']]) { const g = d.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, renk); g.addColorStop(.55, renk.replace(/[\d.]+\)$/, m => parseFloat(m) * .32 + ')')); g.addColorStop(1, 'rgba(4,11,38,0)'); d.fillStyle = g; d.fillRect(0, 0, W, H); }
    d.fillStyle = 'rgba(255,255,255,.035)'; for (let y = 30; y < H; y += 60) for (let x = 30; x < W; x += 60) { d.beginPath(); d.arc(x, y, 1.6, 0, 2 * PI); d.fill(); }
    const g = d.createRadialGradient(540, 900, 620, 540, 960, 1240); g.addColorStop(0, 'rgba(2,6,22,0)'); g.addColorStop(1, 'rgba(2,6,22,.72)'); d.fillStyle = g; d.fillRect(0, 0, W, H);
    // renk geçişinde basamak oluşmasın
    const p = d.getImageData(0, 0, W, H); let q = 7; for (let i = 0; i < p.data.length; i += 4) { q = (q * 1103515245 + 12345) & 0x7fffffff; const n = (q >> 16) % 5 - 2; p.data[i] += n; p.data[i + 1] += n; p.data[i + 2] += n; } d.putImageData(p, 0, 0);
  });
  // altyazı: en çok 24 harflik, noktalamada biten kümeler
  yazi(60, 800); topak = S.map(p => { const l = []; let a = []; p.kelimeler.forEach((q, i) => { const m = [...a, q].map(x => x[0]).join(' '); if (a.length && (m.length > 24 || /[.?!,]$/.test(a.at(-1)[0]))) { l.push(a); a = []; } a.push(q); }); if (a.length) l.push(a); return l; });
  for (const l of topak) for (let i = l.length - 1; i > 0; i--) if (l[i].length === 1 && l[i - 1].length > 2) l[i].unshift(l[i - 1].pop());
}
const an = (s, ad) => S[s].isaret[ad] ?? 1e9;

/** Yan yana (0) ve alt alta (1) duruş arasında: araçların merkezi ve genişliği */
const YANYANA = [[281, 930, 492], [799, 930, 492]], ALTALTA = [[268, 706, 452], [268, 1056, 452]];
function duzen(t) { const son = S.length - 1; return yum((t - S[1].bas + .42) / .75) * (1 - yum((t - S[son].bas + .32) / .72)); }
function odak(i, t) {   // 1 = konuşulan araç, 0 = soluk; olaylar zaman sırasıyla işlenir
  let f = 1; S.forEach((p, s) => { const orta = s && s < S.length - 1, l = [0, 1].map(q => [an(s, String(q + 1)) - .12, q === i ? 1 : orta && i < q ? .62 : 0, .32]); if (s) l.push([p.bas - .4, orta ? 0 : 1, .45]); l.push([orta || !s ? 1e9 : p.ses_son, 1, .4]); l.sort((a, b) => a[0] - b[0]).forEach(([z, h, sure]) => { if (t > z) f = kar(f, h, yum((t - z) / sure)); }); }); return f;
}
function arac(i, t) {
  const u = duzen(t), g = 1 - Math.pow(1 - sik((t + .42) / .75), 4), f = odak(i, t), a = YANYANA[i], b = ALTALTA[i], im = foto[i];
  const x = kar(a[0], b[0], u) + (1 - g) * (i ? 220 : -220), y = kar(a[1], b[1], u) + 4 * Math.sin(t * 1.3 + i * 2), w = kar(a[2], b[2], u) * kar(.93, 1.035, f), h = w * im.height / im.width, ust = y - h * .56;
  c.save();
  // zemindeki ışık ve gölge
  c.globalAlpha = .85 * f; c.save(); c.translate(x, ust + h * .97); c.scale(1, .16); let q = c.createRadialGradient(0, 0, 0, 0, 0, w * .62); q.addColorStop(0, 'rgba(255,197,46,.55)'); q.addColorStop(1, 'rgba(255,197,46,0)'); c.fillStyle = q; c.fillRect(-w, -w, 2 * w, 2 * w); c.restore();
  c.globalAlpha = kar(.45, .95, f); c.drawImage(golge[i], x - w * .6, ust - w * .1, w * 1.2, w * 1.2 * golge[i].height / golge[i].width);
  c.globalAlpha = kar(.26, 1, f) * sik((t + .3) / .3); c.filter = f > .985 ? 'none' : `saturate(${kar(.25, 1, f)}) brightness(${kar(.8, 1, f)})`; c.drawImage(im, x - w / 2, ust, w, h); c.filter = 'none';
  // öne çıkarken üstünden geçen parıltı
  const an0 = S.flatMap((p, s) => [p.isaret[String(i + 1)]]).filter(z => z != null && z <= t + .1).at(-1), z = an0 == null ? -1 : (t - an0) / .95;
  if (z > 0 && z < 1) { const p = tuval(Math.ceil(w), Math.ceil(h), d => { d.drawImage(im, 0, 0, w, h); d.globalCompositeOperation = 'source-in'; const m = kar(-.35, 1.35, yum(z)) * w, g2 = d.createLinearGradient(m - w * .16, 0, m + w * .16, h * .35); g2.addColorStop(0, 'rgba(255,255,255,0)'); g2.addColorStop(.5, 'rgba(255,255,255,.55)'); g2.addColorStop(1, 'rgba(255,255,255,0)'); d.fillStyle = g2; d.fillRect(0, 0, w, h); }); c.globalCompositeOperation = 'lighter'; c.globalAlpha = .8 * f; c.drawImage(p, x - w / 2, ust); }
  c.restore(); return {x, y, w, h, alt: ust + h, f};
}

/** Satır satır yükselerek gelen, solarak giden ortalı başlık */
function baslik(ust, satirlar, y, boy, a, b, t, renkler = []) {
  const z = 1 - yum((t - b + .32) / .3); if (z <= 0 || t < a - .05) return;
  c.save(); c.textAlign = 'center'; const u0 = cikis((t - a) / .55);
  yazi(36, 700, 'normal', 9); c.globalAlpha = u0 * z; c.fillStyle = R.soluk; c.fillText(TR(ust), W / 2 + 4, y - boy * 1.12 + 18 * (1 - u0));
  let b2 = boy; yazi(b2, 900, 'expanded', -1); while (satirlar.some(m => c.measureText(TR(m)).width > 950)) yazi(b2 -= 2, 900, 'expanded', -1);
  satirlar.forEach((m, i) => { const u = cikis((t - a - .07 - i * .09) / .6), Y = y + i * boy * 1.08; c.save(); c.beginPath(); c.rect(0, Y - boy * .98, W, boy * 1.24); c.clip(); c.globalAlpha = z * sik(u * 2); c.fillStyle = renkler[i] ?? R.beyaz; c.fillText(TR(m), W / 2, Y + (1 - u) * boy * .9); c.restore(); });
  c.restore();
}
function damga(m, x, y, a, b, t, boy = 50) {
  if (t < a) return; const x0 = (t - a) / .34, s = x0 < 1 ? kar(1.75, 1, cikis(x0)) : 1 + .018 * Math.sin((t - a) * 5) * Math.exp(-(t - a) * .4), z = 1 - yum((t - b + .3) / .28); c.save(); c.globalAlpha = sik((t - a) / .1) * z; c.translate(x, y); c.rotate(-.045); c.scale(s, s);
  yazi(boy, 900, 'expanded', 3); c.textAlign = 'center'; const g = c.measureText(TR(m)).width + 60; c.lineWidth = 5; c.strokeStyle = R.vurgu; c.fillStyle = 'rgba(255,197,46,.10)'; c.beginPath(); c.roundRect(-g / 2, -boy * .95, g, boy * 1.62, 16); c.fill(); c.stroke(); c.fillStyle = R.vurgu; c.fillText(TR(m), 1.5, boy * .22); c.restore();
}
function altyazi(t) {
  let son = null; for (const [s, l] of topak.entries()) l.forEach((q, i) => { const a = q[0][1] - .08, b = l[i + 1]?.[0][1] - .08 || (S[s + 1]?.bas ?? 1e9) - .05; if (t >= a && t < Math.min(b, S[s].ses_son + .5)) son = [q, a]; }); if (!son) return;
  const [q, a] = son; c.save(); yazi(62, 800, 'normal', -.5); const bos = 16, en = q.reduce((n, x) => n + c.measureText(x[0]).width + bos, -bos), u = cikis((t - a) / .22); let x = Math.max(70, W / 2 - en / 2), y = 1500 + 14 * (1 - u); c.shadowColor = 'rgba(1,4,18,.75)'; c.shadowBlur = 16; c.shadowOffsetY = 3;
  for (const [m, z] of q) { const s = sik((t - z + .05) / .12), ozel = /\d/.test(m) || V.araclar.some(r => m.startsWith(r.ad)); c.globalAlpha = u; c.fillStyle = s <= 0 ? 'rgba(190,205,245,.42)' : ozel ? R.vurgu : R.beyaz; if (s > 0 && s < 1) c.globalAlpha = u * kar(.42, 1, s); c.fillText(m, x, y); x += c.measureText(m).width + bos; }
  c.restore();
}
/** '100–180 bin km' içindeki sayılar sıfırdan sayarak gelir */
const say = (m, u) => m.replace(/\d+/g, n => String(Math.round(n * u)).padStart(n.length > 2 ? 2 : 1, '\u2007'));
function satir(b, s, i, t, bit) {
  const r = b.satirlar[i], a0 = S[s].bas - .12 + i * .08, a = an(s, `${i + 1}b`), z = 1 - yum((t - bit + .56) / .26), f = odak(i, t), y = ALTALTA[i][1], x = 536, en = 1010 - x; if (z <= 0 || t < a0) return;
  c.save(); const g = cikis((t - a0) / .5); c.globalAlpha = g * z * kar(.4, 1, f); yazi(31, 700, 'normal', 3.5); let m = TR(r.etiket); while (c.measureText(m).width > en) { c.letterSpacing = (parseFloat(c.letterSpacing) - .5) + 'px'; } c.fillStyle = R.soluk; c.fillText(m, x + 24 * (1 - g), y - 74);
  if (t > a - .05) { const u = usCikis((t - a) / 1.0), v = cikis((t - a) / .3), pr = R.risk[r.risk]; let q = 92; yazi(q, 900, 'expanded', -2); while (c.measureText(r.buyuk).width > en) yazi(q -= 2, 900, 'expanded', -2); c.globalAlpha = v * z * kar(.75, 1, f); c.fillStyle = b.buyuk === 'risk' ? pr : R.beyaz; c.fillText(say(r.buyuk, u), x, y + 12 + 26 * (1 - v));
    const v2 = cikis((t - a - .38) / .35), v3 = cikis((t - a - .7) / .35); yazi(48, 800, 'normal', -.5); c.globalAlpha = v2 * z * kar(.75, 1, f); c.fillStyle = b.buyuk === 'risk' ? R.beyaz : pr; c.fillText(r.vurgu, x, y + 74 + 18 * (1 - v2)); yazi(32, 600); c.globalAlpha = v3 * z * kar(.6, .9, f); c.fillStyle = R.soluk; c.fillText(`${r.kaynak} bağımsız kaynak`, x, y + 122 + 14 * (1 - v3)); }
  c.restore();
}

function kareCiz(t) {
  const n = S.length, son = S[n - 1]; c.globalAlpha = 1; c.save(); const b = 1.04 + .02 * Math.sin(t * .5); c.translate(W / 2, H / 2); c.scale(b, b); c.drawImage(zemin, -W / 2, -H / 2); c.restore();
  baslik(V.ust, V.baslik, 520, 92, -.6, S[1].bas - .06, t, [R.beyaz, R.vurgu]);
  V.bolumler.forEach((q, i) => baslik(q.ust, [q.baslik], 440, 100, S[i + 1].bas - .1, S[i + 2].bas - .06, t));
  baslik('Karar sizin', V.son, 520, 96, son.bas - .1, 1e9, t, [R.beyaz, R.vurgu]);
  const A = [arac(0, t), arac(1, t)], u = duzen(t);
  A.forEach((q, i) => { const g = V.araclar[i], z = 1 - sik(u * 3), f = q.f, kapa = t > son.bas - .4; if (z <= 0) return; c.save(); c.textAlign = 'center'; c.globalAlpha = z * kar(.45, 1, f) * sik((t + .3) / .3);
    if (!kapa) { yazi(42, 800); c.fillStyle = f > .7 && t > .3 ? R.vurgu : R.beyaz; c.fillText(g.tam, YANYANA[i][0], 1112); yazi(31, 600); c.fillStyle = R.soluk; c.fillText(g.yil, YANYANA[i][0], 1156); }
    else { const s = yayli((t - son.bas - .1 - i * .12) * 1.6), v = an(n - 1, String(i + 1)), vur = t > v ? 1 + .22 * Math.sin(PI * sik((t - v) / .4)) : 1; if (s > 0) { c.save(); c.translate(YANYANA[i][0], 1160); c.scale(s * vur, s * vur); c.fillStyle = i ? R.vurgu : '#fff'; c.beginPath(); c.arc(0, 0, 66, 0, 2 * PI); c.fill(); yazi(84, 900, 'expanded'); c.fillStyle = '#07174d'; c.fillText(String(i + 1), i ? 0 : -3, 30); c.restore(); c.globalAlpha *= sik(s); yazi(38, 800); c.fillStyle = R.beyaz; c.fillText(g.ad, YANYANA[i][0], 1278); } }
    c.restore(); });
  V.bolumler.forEach((q, i) => [0, 1].forEach(j => satir(q, i + 1, j, t, S[i + 2].bas)));
  damga(V.damga, W / 2, 1290, an(0, 'damga'), S[1].bas, t);
  altyazi(t);
  const g = son.ses_son + .45, a = cikis((t - g) / .5); if (a > 0) { c.save(); c.globalAlpha = a; const y = 1440 + 24 * (1 - a); yazi(74, 900, 'expanded', -1); const e = c.measureText(V.site).width, x0 = W / 2 - (e + 122) / 2; c.save(); c.beginPath(); c.roundRect(x0, y - 26, 100, 100, 24); c.clip(); c.drawImage(logo, x0, y - 26, 100, 100); c.restore(); c.fillStyle = '#fff'; c.fillText(V.site, x0 + 122, y + 50); c.textAlign = 'center'; yazi(40, 700); c.fillStyle = R.soluk; c.fillText(V.adres, W / 2, y + 132); c.restore(); }
  c.save(); c.textAlign = 'center'; yazi(24, 500); c.fillStyle = '#fff'; c.globalAlpha = .62 * yum((t - son.bas - .3) / .5); [...V.uyari].forEach((m, i) => c.fillText(m, W / 2, 1640 + i * 32)); c.restore();
}
window.kare = t => { kareCiz(t); return k.toDataURL('image/jpeg', .95).split(',')[1]; };
window.hazir = 1;
