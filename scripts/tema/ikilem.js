// İkilem videosunun sayfası: iki araç, büyük rakam, kelime kelime altyazı. Ortak çizim duz.js'te.
async function kur(v) {
  await ortakKur(v, 2);
}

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

function satir(b, s, i, t, bit) {
  const r = b.satirlar[i], a0 = S[s].bas - .12 + i * .08, a = an(s, `${i + 1}b`), z = 1 - yum((t - bit + .56) / .26), f = odak(i, t), y = ALTALTA[i][1], x = 536, en = 1010 - x; if (z <= 0 || t < a0) return;
  c.save(); const g = cikis((t - a0) / .5); c.globalAlpha = g * z * kar(.4, 1, f); yazi(31, 700, 'normal', 3.5); let m = TR(r.etiket); while (c.measureText(m).width > en) { c.letterSpacing = (parseFloat(c.letterSpacing) - .5) + 'px'; } c.fillStyle = R.soluk; c.fillText(m, x + 24 * (1 - g), y - 74);
  if (t > a - .05) { const u = usCikis((t - a) / 1.0), v = cikis((t - a) / .3), pr = R.risk[r.risk]; let q = 92; yazi(q, 900, 'expanded', -2); while (c.measureText(r.buyuk).width > en) yazi(q -= 2, 900, 'expanded', -2); c.globalAlpha = v * z * kar(.75, 1, f); c.fillStyle = b.buyuk === 'risk' ? pr : R.beyaz; c.fillText(say(r.buyuk, u), x, y + 12 + 26 * (1 - v));
    const v2 = cikis((t - a - .38) / .35), v3 = cikis((t - a - .7) / .35); yazi(48, 800, 'normal', -.5); c.globalAlpha = v2 * z * kar(.75, 1, f); c.fillStyle = b.buyuk === 'risk' ? R.beyaz : pr; c.fillText(r.vurgu, x, y + 74 + 18 * (1 - v2)); yazi(32, 600); c.globalAlpha = v3 * z * kar(.6, .9, f); c.fillStyle = R.soluk; c.fillText(`${r.kaynak} bağımsız kaynak`, x, y + 122 + 14 * (1 - v3)); }
  c.restore();
}

function kareCiz(t) {
  const n = S.length, son = S[n - 1]; arkaPlan(t);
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
  kapanis(t);
}
window.kareCiz = kareCiz; window.hazir = 1;
