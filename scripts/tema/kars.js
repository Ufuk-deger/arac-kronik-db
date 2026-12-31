// Karşılaştırma videosunun sayfası: iki araç alt alta, her başlıkta rakam ve çubuk; sonda özet tablo. Ortak çizim duz.js'te, simgeler simge.js'te.
const SATIR = [{x: 46, y: 436, w: 500, yx: 606, ye: 420, c: 812}, {x: 474, y: 902, w: 566, yx: 72, ye: 376, c: 1226}];   // araç, yazı ve çubuk yerleri
const ACILIS = [{x: 14, y: 600, w: 690}, {x: 262, y: 990, w: 796}], SONDA = [{x: 62, y: 404, w: 420}, {x: 566, y: 452, w: 470}], CUBUK = [110, 860];

async function kur(v) { await ortakKur(v, 2); }
const orta = s => s > 0 && s < S.length - 1;

function yer(i, t) {
  const p = [ACILIS[i], ...V.bolumler.map(() => SATIR[i]), SONDA[i]]; let k0 = p[0];
  for (let s = 1; s < S.length; s++) { const u = yum((t - S[s].bas + .42) / .85); if (u > 0) k0 = {x: kar(k0.x, p[s].x, u), y: kar(k0.y, p[s].y, u), w: kar(k0.w, p[s].w, u)}; } return k0;
}
const rozetAni = s => Math.max(an(s, '1b'), an(s, '2b')) + .8;
/** 1 = konuşulan araç, .5 = sırası olmayan */
function odak(i, t) {
  let f = 1; S.forEach((p, s) => { const l = [[an(s, '1') - .1, i ? .5 : 1], [an(s, '2') - .1, i ? 1 : .5], [s < S.length - 1 ? p.ses_son + .02 : 1e9, 1]]; if (s) l.unshift([p.bas - .3, 1]); if (orta(s) && V.bolumler[s - 1].onde === i) l.push([rozetAni(s), 1]); l.sort((a, b) => a[0] - b[0]).forEach(([z, h]) => { if (t > z) f = kar(f, h, yum((t - z) / .3)); }); }); return f;
}

function arac(i, t) {
  const q = yer(i, t), im = foto[i], g = 1 - Math.pow(1 - sik((t + .5) / .85), 4), w = q.w * (1 + .006 * Math.sin(t * .9 + i * 2)), h = w * im.height / im.width, x = q.x + (1 - g) * (i ? 340 : -340), y = q.y, f = odak(i, t), r = V.renk[i];
  c.save(); c.save(); c.globalAlpha = .55 * f; c.translate(x + w / 2, y + h * .95); c.scale(1, .16); let d = c.createRadialGradient(0, 0, 0, 0, 0, w * .62); d.addColorStop(0, r + 'cc'); d.addColorStop(1, r + '00'); c.fillStyle = d; c.fillRect(-w, -w, 2 * w, 2 * w); c.restore();
  c.globalAlpha = kar(.5, 1, f); c.drawImage(golge[i], x - w * .1, y - w * .1, w * 1.2, w * 1.2 * golge[i].height / golge[i].width);
  c.imageSmoothingQuality = 'high'; c.globalAlpha = 1; const n = t < S[1].bas - .3 ? kar(.62, 1, f) : f; c.filter = n > .985 ? 'none' : `saturate(${kar(.5, 1, n)}) brightness(${kar(.16, 1, n)})`; c.drawImage(im, x, y, w, h); c.filter = 'none';
  // sıra araca gelince üstünden ışık geçer
  const a0 = S.map(p => p.isaret[i + 1]).filter(z => z != null && z <= t + .1).at(-1), z = a0 == null ? -1 : (t - a0 + .1) / 1;
  if (z > 0 && z < 1) { const l = tuval(Math.ceil(w), Math.ceil(h), e => { e.drawImage(im, 0, 0, w, h); e.globalCompositeOperation = 'multiply'; const o = kar(-.3, 1.3, yum(z)) * w, n = e.createLinearGradient(o - w * .16, 0, o + w * .16, h * .4); n.addColorStop(0, '#000'); n.addColorStop(.5, 'rgb(150,165,185)'); n.addColorStop(1, '#000'); e.fillStyle = n; e.fillRect(0, 0, w, h); e.globalCompositeOperation = 'destination-in'; e.drawImage(im, 0, 0, w, h); }); c.globalCompositeOperation = 'lighter'; c.globalAlpha = f; c.drawImage(l, x, y); }
  c.restore();
}

/** Kış testinde yağan kar; açılışta ve 'kar' olan başlıkta */
const TANE = [...Array(130)].map((_, i) => { const r = n => { const x = Math.sin(i * 127.1 + n * 311.7) * 43758.5453; return x - Math.floor(x); }; return {x: r(1) * W, y: r(2) * H, h: 90 + 190 * r(3), b: 1.6 + 4.2 * r(3) * r(4), f: r(5) * 6.3, a: .3 + .5 * r(6)}; });
function karYagar(t, on) {
  const s = V.bolumler.findIndex(b => b.kar) + 2, u = 1 - yum((t - (S[s]?.bas ?? 1e9) + .5) / .6); if (u <= 0) return; c.save(); c.fillStyle = '#fff';
  TANE.forEach((q, i) => { if ((i % 3 === 0) !== on) return; const y = (q.y + q.h * (t + 3)) % (H + 40) - 20, x = q.x + 26 * Math.sin(t * .8 + q.f) - 14 * t % W; c.globalAlpha = q.a * u * (on ? .9 : .6); c.beginPath(); c.arc((x + W) % W, y, q.b * (on ? 1.25 : .9), 0, 2 * PI); c.fill(); }); c.restore();
}

function pil(x, y, u, a) {   // boşalan küçük batarya
  c.save(); c.globalAlpha *= a; c.strokeStyle = 'rgba(223,232,255,.85)'; c.lineWidth = 4; c.beginPath(); c.roundRect(x, y, 78, 36, 9); c.stroke(); c.fillStyle = 'rgba(223,232,255,.85)'; c.fillRect(x + 81, y + 11, 6, 14); c.fillStyle = u > .22 ? '#5fe3a6' : '#ff6a4d'; if (u > .02) { c.beginPath(); c.roundRect(x + 6, y + 6, 66 * u, 24, 5); c.fill(); }
  yazi(34, 800); c.fillStyle = '#fff'; c.textAlign = 'left'; c.fillText(`%${Math.round(100 * u)}`, x + 100, y + 31); c.restore();
}
function valiz(x, y, b) { c.beginPath(); c.roundRect(x, y + b * .22, b, b * .72, b * .14); c.fill(); c.lineWidth = b * .1; c.beginPath(); c.roundRect(x + b * .32, y + b * .04, b * .36, b * .3, b * .08); c.stroke(); }

/** Bir başlıkta bir aracın adı, rakamı ve çubuğu */
function satir(b, s, i, t, bit) {
  const q = SATIR[i], a0 = S[s].bas - .02 + i * .08, a = an(s, `${i + 1}b`) - .06, z = 1 - yum((t - bit + .5) / .26), f = odak(i, t), r = V.renk[i], u = usCikis((t - a) / 1.15); if (z <= 0 || t < a0) return;
  const g = cikis((t - a0) / .45), y = q.y + (i ? 96 : 130), kon = b.tur === 'konu'; c.save(); c.globalAlpha = g * z * kar(.35, 1, f); c.textAlign = 'left';
  c.fillStyle = r; c.beginPath(); c.arc(q.yx + 11, y - 12, 11, 0, 2 * PI); c.fill(); yazi(38, 800, 'normal', -.2); c.fillStyle = '#fff'; c.fillText(V.arac[i], q.yx + 36, y);
  if (kon) {
    const [ad, alt] = b.yaz[i], X = q.yx - 6, Y = y + 26, gn = q.ye, yk = 232, v = cikis((t - a0 - .1) / .5), D = Math.max(0, t - a0 - .2), n = t >= a ? 1 : 0, renk = n ? RENK.orta : RENK.notr; c.globalAlpha = v * z * kar(.35, 1, f);
    c.fillStyle = '#060b1c'; c.strokeStyle = 'rgba(150,185,255,.45)'; c.lineWidth = 2.5; c.shadowColor = 'rgba(1,4,18,.6)'; c.shadowBlur = 34; c.shadowOffsetY = 12; c.beginPath(); c.roundRect(X, Y, gn, yk, 30); c.fill(); c.shadowColor = 'transparent'; c.stroke();
    c.save(); c.translate(X + gn / 2, Y + 82); c.scale(.8, .8); SIMGE[b.simge[i]](renk, n ? t - a : D, n, D, b); c.restore();
    const e = n ? cikis((t - a) / .3) : 0; c.globalAlpha *= e; c.textAlign = 'center'; let k0 = 42; yazi(k0, 800, 'normal', -.3); while (c.measureText(ad).width > gn - 40) yazi(--k0, 800, 'normal', -.3); c.fillStyle = '#fff'; c.fillText(ad, X + gn / 2, Y + 176); yazi(29, 600); c.fillStyle = R.soluk; c.fillText(alt, X + gn / 2, Y + 212); c.restore(); return;
  }
  const oran = b.deger[i] / b.olcek, ta = c.globalAlpha;
  if (u > 0) {
    const v = cikis((t - a) / .3), dy = 26 * (1 - v); c.globalAlpha = ta * v; let k0 = b.boy ?? 156; const br = b.birim ? ' ' + b.birim : ''; const en = () => { yazi(k0, 900, 'expanded', -3); const e = c.measureText(b.yaz[i]).width; yazi(k0 * .36, 800); return e + c.measureText(br).width; }; while (en() > q.ye) k0 -= 2;
    yazi(k0, 900, 'expanded', -3); c.fillStyle = '#fff'; const m = say(b.yaz[i], u); c.fillText(m, q.yx - 4, y + 34 + k0 * .74 + dy); const e = c.measureText(m).width; yazi(k0 * .36, 800); c.fillStyle = R.soluk; c.fillText(br, q.yx + e, y + 34 + k0 * .74 + dy);
    if (b.alt) { c.globalAlpha = ta * cikis((t - a - .35) / .35); yazi(44, 800, 'normal', -.3); c.fillStyle = '#fff'; c.fillText(b.alt[i], q.yx, y + 34 + k0 * .74 + 62); }
  }
  c.globalAlpha = ta; if (b.tur === 'yol') pil(q.yx + 3, y + (i ? 176 : 180), 1 - sik(u * 1.0), t > a0 + .2 ? 1 : 0);
  const [x0, en] = CUBUK; c.globalAlpha = ta;
  if (b.tur === 'valiz') { const n = Math.round(b.deger[i] / b.valiz), N = Math.round(b.olcek / b.valiz), ad = en / N; for (let j = 0; j < N; j++) { const v = j < n ? yayli((t - a - j * .05) * 1.7) : 0; c.save(); c.translate(x0 + ad * (j + .5), q.c + 14); c.globalAlpha = ta * .13; c.fillStyle = c.strokeStyle = '#fff'; valiz(-17, -19, 34); if (v > 0) { c.globalAlpha = ta * sik(v * 2); c.scale(v, v); c.fillStyle = c.strokeStyle = r; valiz(-17, -19, 34); } c.restore(); } }
  else {
    c.fillStyle = 'rgba(255,255,255,.12)'; c.beginPath(); c.roundRect(x0, q.c, en, 28, 8); c.fill(); const w = en * oran * u;
    if (w > 4) { c.fillStyle = r; c.beginPath(); c.roundRect(x0, q.c, w, 28, [0, 8, 8, 0]); c.fill(); }
    if (b.tur === 'yol') { c.save(); c.strokeStyle = 'rgba(4,11,38,.45)'; c.lineWidth = 3; c.setLineDash([22, 18]); c.beginPath(); c.moveTo(x0 + 12, q.c + 14); c.lineTo(x0 + Math.max(12, w - 12), q.c + 14); c.stroke(); c.setLineDash([]); if (u > 0 && u < .995) { c.globalCompositeOperation = 'lighter'; const n = c.createRadialGradient(x0 + w, q.c + 14, 0, x0 + w, q.c + 14, 70); n.addColorStop(0, 'rgba(255,245,215,.9)'); n.addColorStop(1, 'rgba(255,245,215,0)'); c.fillStyle = n; c.fillRect(x0 + w - 70, q.c - 56, 140, 140); } c.restore();
      if (i) { yazi(25, 700); c.fillStyle = R.soluk; c.textAlign = 'center'; for (let k0 = 100; k0 <= b.olcek; k0 += 100) { c.fillText(`${k0} km`, x0 + en * k0 / b.olcek, q.c + 60); } } }
  }
  c.restore();
}
/** İki rakam da söylenince öndeki aracın yanında beliren rozet */
function rozet(b, s, t, bit) {
  if (b.onde == null) return; const q = SATIR[b.onde], a = rozetAni(s), g = yayli((t - a) * 1.5), z = 1 - yum((t - bit + .5) / .26); if (g <= 0 || z <= 0) return;
  c.save(); c.globalAlpha = z * sik(g * 2); yazi(33, 900, 'normal', .5); const m = 'Önde', en = c.measureText(m).width + 82, x = q.yx - 4, y = q.y + (b.onde ? 96 : 130) - 108; c.translate(x + en / 2, y + 27); c.scale(g, g); c.fillStyle = R.vurgu; c.beginPath(); c.roundRect(-en / 2, -27, en, 54, 27); c.fill(); c.strokeStyle = c.fillStyle = '#07174d'; c.lineWidth = 6; c.lineCap = c.lineJoin = 'round'; c.beginPath(); c.moveTo(-en / 2 + 24, 1); c.lineTo(-en / 2 + 33, 10); c.lineTo(-en / 2 + 49, -9); c.stroke(); c.textAlign = 'left'; c.fillText(m, -en / 2 + 60, 12); c.restore();
}
function notlar(b, s, t, bit) {
  const z = 1 - yum((t - bit + .5) / .26), l = b.not ?? []; if (z <= 0 || t < S[s].bas) return; c.save(); c.textAlign = 'center'; const y0 = b.tur === 'yol' ? 1346 : 1326;
  l.forEach((m, i) => { yazi(31, 600); c.globalAlpha = z * .95 * cikis((t - S[s].bas - .5 - i * .12) / .4); c.fillStyle = '#c3d0f5'; c.fillText(m, W / 2, y0 + i * 42); }); c.restore();
}

/** Üstteki çizgiler: biten başlık, öndeki aracın renginde kalır */
function ilerleme(t) {
  const n = V.bolumler.length, a = sik((t - S[1].bas + .2) / .3) * (1 - sik((t - S[n + 1].bas + .4) / .3)); if (a <= 0) return; c.save(); const w = (840 - 14 * (n - 1)) / n;
  V.bolumler.forEach((b, i) => { const x = 120 + i * (w + 14), u = sik((t - S[i + 1].bas) / (S[i + 2].bas - S[i + 1].bas)); c.globalAlpha = a; c.fillStyle = 'rgba(255,255,255,.18)'; c.beginPath(); c.roundRect(x, 212, w, 10, 5); c.fill(); if (u > 0) { c.fillStyle = u >= 1 && b.onde != null ? V.renk[b.onde] : '#fff'; c.beginPath(); c.roundRect(x, 212, Math.max(10, w * u), 10, 5); c.fill(); } }); c.restore();
}

/** Kapanış: ekran görüntüsü alınacak tablo */
function tablo(t) {
  const son = S.at(-1), a = son.bas + .12; if (t < a) return; c.save();
  V.arac.forEach((m, i) => { c.globalAlpha = cikis((t - a) / .4); c.textAlign = 'center'; yazi(40, 900, 'normal', -.3); const x = i ? 800 : 280; c.fillStyle = '#fff'; c.fillText(m, x + 14, 778); const e = c.measureText(m).width; c.fillStyle = V.renk[i]; c.beginPath(); c.arc(x - e / 2 - 8, 764, 11, 0, 2 * PI); c.fill(); });
  V.bolumler.forEach((b, i) => {
    const u = cikis((t - a - .12 - i * .12) / .45); if (u <= 0) return; const y = 806 + i * 106, dx = 50 * (1 - u); c.globalAlpha = u; c.fillStyle = 'rgba(255,255,255,.06)'; c.beginPath(); c.roundRect(90 + dx, y, 900, 94, 22); c.fill();
    c.textAlign = 'center'; yazi(27, 700, 'normal', .3); c.fillStyle = R.soluk; c.fillText(b.kisa, 540 + dx, y + 33);
    b.ozet.forEach((m, j) => { const o = b.onde === j; let k0 = 46; yazi(k0, 900, 'normal', -.4); while (c.measureText(m).width > 370) yazi(--k0, 900, 'normal', -.4); c.fillStyle = o ? R.vurgu : '#fff'; const x = (j ? 784 : 296) + dx; c.fillText(m, x, y + 74); });
    c.fillStyle = 'rgba(159,180,234,.35)'; c.fillRect(539 + dx, y + 50, 2, 28);
  }); c.restore();
}

function kareCiz(t) {
  const n = S.length, son = S[n - 1]; arkaPlan(t); karYagar(t, false);
  baslik(V.ust, V.baslik, 412, 138, -.6, S[1].bas - .1, t, V.renk);
  arac(0, t); arac(1, t);
  V.bolumler.forEach((b, i) => { const s = i + 1, bit = S[s + 1].bas; baslik(`${s} / ${n - 2}${b.ust ? ' · ' + b.ust : ''}`, [b.baslik], 386, 92, S[s].bas - .06, bit - .06, t); [0, 1].forEach(j => satir(b, s, j, t, bit)); rozet(b, s, t, bit); notlar(b, s, t, bit); });
  ilerleme(t); damga(V.damga, 850, 770, .25, S[1].bas, t, 76); karYagar(t, true);
  baslik(V.sonUst, V.son, 330, 104, son.bas - .06, 1e9, t); tablo(t); altyazi(t); kapanis(t);
}
window.kareCiz = kareCiz; window.hazir = 1;
