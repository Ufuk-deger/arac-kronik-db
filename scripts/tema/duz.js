// Düz (2 boyutlu) videoların ortak çizimi: zemin, başlık, damga, altyazı, kapanış. Sayfa kur(veri) ve kareCiz(t) tanımlar (scripts/tema/duz_uret.js).
const W = 1080, H = 1920, PI = Math.PI, k = document.getElementById('k'), c = k.getContext('2d');
const R = {vurgu: '#ffc52e', beyaz: '#fff', soluk: '#9fb4ea', risk: {'Düşük': '#5fe3a6', 'Orta': '#ffc52e', 'Yüksek': '#ff6a4d'}};
const sik = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), kar = (a, b, u) => a + (b - a) * u;
const yum = x => { x = sik(x); return x * x * x * (x * (x * 6 - 15) + 10); }, cikis = x => 1 - Math.pow(1 - sik(x), 4), usCikis = x => x >= 1 ? 1 : 1 - Math.pow(2, -10 * sik(x));
const yayli = x => x <= 0 ? 0 : 1 - Math.exp(-7 * x) * Math.cos(13 * x);
const yazi = (b, w = 800, g = 'normal', ara = 0) => { c.font = `${w} ${b}px Archivo`; c.fontStretch = g; c.letterSpacing = ara + 'px'; };
const TR = m => m.split(' ').map(q => /^(eTSI|EcoTSI|TCe|dCi)$/.test(q) ? q : q.toLocaleUpperCase('tr-TR')).join(' ');   // motor kısaltmaları olduğu gibi kalır
let V, S, foto = [], golge = [], zemin, logo, topak = [];

const resim = y => new Promise((o, h) => { const i = new Image(); i.onload = () => o(i); i.onerror = h; i.src = y; });
function tuval(w, h, f) { const x = Object.assign(document.createElement('canvas'), {width: w, height: h}); f(x.getContext('2d')); return x; }

/** Yer gölgesi: siluetin alt dışbükey hattı (tekerlekten tekerleğe) koyu doldurulup yumuşatılır; araç havada durmaz */
function golgeYap(im) {
  const w = 600, h = Math.round(w * im.height / im.width), p = 60, d = tuval(w, h, d => d.drawImage(im, 0, 0, w, h)).getContext('2d').getImageData(0, 0, w, h).data, n = [];
  for (let x = 0; x < w; x += 4) for (let y = h - 1; y >= 0; y--) if (d[(y * w + x) * 4 + 3] > 200) { while (n.length > 1 && (n.at(-1)[0] - n.at(-2)[0]) * (y - n.at(-2)[1]) - (n.at(-1)[1] - n.at(-2)[1]) * (x - n.at(-2)[0]) >= 0) n.pop(); n.push([x, y]); break; }
  return tuval(w + 2 * p, h + 2 * p, g => { g.translate(p, p); for (const [b, dy, a] of [[16, 9, .75], [5, 3, .85]]) { g.filter = `blur(${b}px)`; g.fillStyle = `rgba(1,3,14,${a})`; g.beginPath(); n.forEach(([x, y]) => g.lineTo(x, y + dy)); g.lineTo(w * .9, h * .55); g.lineTo(w * .12, h * .5); g.fill(); } });
}

/** Yazı tipi, fotoğraflar, gölgeler, zemin ve altyazı kümeleri; her sayfanın kur'u önce bunu çağırır */
async function ortakKur(v, n) {
  V = v; S = v.parcalar; c.textBaseline = 'alphabetic';
  await Promise.all(['700 40px Archivo', '900 40px Archivo'].flatMap(f => [document.fonts.load(f, 'aA1'), document.fonts.load(f, 'ığşİ')]));
  foto = await Promise.all([...Array(n)].map((_, i) => resim(`/foto/${i + 1}`))); logo = await resim('/logo'); golge = foto.map(golgeYap);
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
function arkaPlan(t) { c.globalAlpha = 1; c.save(); const b = 1.04 + .02 * Math.sin(t * .5); c.translate(W / 2, H / 2); c.scale(b, b); c.drawImage(zemin, -W / 2, -H / 2); c.restore(); }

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
  for (const [m, z] of q) { const s = sik((t - z + .05) / .12), ozel = /\d/.test(m) || V.vurgulu.some(r => m.startsWith(r)); c.globalAlpha = u; c.fillStyle = s <= 0 ? 'rgba(190,205,245,.42)' : ozel ? R.vurgu : R.beyaz; if (s > 0 && s < 1) c.globalAlpha = u * kar(.42, 1, s); c.fillText(m, x, y); x += c.measureText(m).width + bos; }
  c.restore();
}
/** '100–180 bin km' içindeki sayılar sıfırdan sayarak gelir */
const say = (m, u) => m.replace(/\d+/g, n => String(Math.round(n * u)).padStart(n.length > 2 ? 2 : 1, '\u2007'));
/** Konuşma bitince logo ve adres; kapanış boyunca uyarı ile fotoğraf atfı */
function kapanis(t) {
  const son = S.at(-1);
  const g = son.ses_son + .45, a = cikis((t - g) / .5); if (a > 0) { c.save(); c.globalAlpha = a; const y = 1440 + 24 * (1 - a); yazi(74, 900, 'expanded', -1); const e = c.measureText(V.site).width, x0 = W / 2 - (e + 122) / 2; c.save(); c.beginPath(); c.roundRect(x0, y - 26, 100, 100, 24); c.clip(); c.drawImage(logo, x0, y - 26, 100, 100); c.restore(); c.fillStyle = '#fff'; c.fillText(V.site, x0 + 122, y + 50); c.textAlign = 'center'; yazi(40, 700); c.fillStyle = R.soluk; c.fillText(V.adres, W / 2, y + 132); c.restore(); }
  c.save(); c.textAlign = 'center'; yazi(24, 500); c.fillStyle = '#fff'; c.globalAlpha = .62 * yum((t - son.bas - .3) / .5); [...V.uyari].forEach((m, i) => c.fillText(m, W / 2, 1640 + i * 32)); c.restore();
}
window.kare = t => { kareCiz(t); return k.toDataURL('image/jpeg', .95).split(',')[1]; };
