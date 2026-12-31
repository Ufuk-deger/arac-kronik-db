// Karşılaştırma videosunun sayfası: iki araç alt alta, her başlıkta hareketli grafik; sonda sorun videosu kartları ve özet tablo. Ortak çizim duz.js'te.
// Başlık türleri: boyut (şerit metre), valiz (bagaj), ses (dalga), malzeme (artı/eksi), yol (fabrika menzili), gercek (fabrika menzilinden teste geri çekilen çubuk)
const SATIR = [{x: 30, y: 446, w: 566, yx: 634, ye: 392, c: 772}, {x: 484, y: 886, w: 566, yx: 64, ye: 392, c: 1216}];   // araç, yazı ve grafik yerleri
const ACILIS = [{x: 26, y: 572, w: 770}, {x: 262, y: 930, w: 790}], KART = [{x: 73, y: 800, w: 420}, {x: 587, y: 795, w: 420}], SONDA = [{x: 66, y: 420, w: 440}, {x: 574, y: 414, w: 440}];
const CUBUK = [110, 860], TEKER = [[[.460, .775], [.940, .629]], [[.550, .767], [.944, .702]]];   // fotoğraftaki ön ve arka tekerlek göbeği

async function kur(v) { await ortakKur(v, 2); }
const B = s => V.bolumler[s - 1], KS = () => S.length - 2;   // KS: sorun videoları sahnesi
const sac = n => { const x = Math.sin(n * 127.1) * 43758.5453; return x - Math.floor(x); };

function yer(i, t) {
  const p = [ACILIS[i], ...V.bolumler.map(() => SATIR[i]), KART[i], SONDA[i]]; let k0 = p[0];
  for (let s = 1; s < S.length; s++) { const u = yum((t - S[s].bas + .42) / .85); if (u > 0) k0 = {x: kar(k0.x, p[s].x, u), y: kar(k0.y, p[s].y, u), w: kar(k0.w, p[s].w, u)}; } return k0;
}
const rozetAni = s => an(s, 'e') < 1e8 ? an(s, 'e') : Math.max(an(s, '1b'), an(s, '2b')) + .75;
/** 1 = konuşulan araç, .5 = sırası olmayan */
function odak(i, t) {
  let f = 1; S.forEach((p, s) => { const l = [[an(s, '1') - .1, i ? .5 : 1], [an(s, '2') - .1, i ? 1 : .5], [p.ses_son + .02, 1]]; if (s) l.unshift([p.bas - .3, 1]); if (B(s) && (B(s).onde === i || B(s).basabas)) l.push([rozetAni(s), 1]); l.sort((a, b) => a[0] - b[0]).forEach(([z, h]) => { if (t > z) f = kar(f, h, yum((t - z) / .3)); }); }); return f;
}

function arac(i, t) {
  const q = yer(i, t), im = foto[i], g = 1 - Math.pow(1 - sik((t + .5) / .85), 4), w = q.w * (1 + .006 * Math.sin(t * .9 + i * 2)), h = w * im.height / im.width, x = q.x + (1 - g) * (i ? 340 : -340), y = q.y, f = odak(i, t), r = V.renk[i];
  c.save(); c.save(); c.globalAlpha = .34 * f; c.translate(x + w / 2, y + h * .5); c.scale(1, .62); let d = c.createRadialGradient(0, 0, 0, 0, 0, w * .62); d.addColorStop(0, '#5fa8ffcc'); d.addColorStop(1, '#5fa8ff00'); c.fillStyle = d; c.fillRect(-w, -w, 2 * w, 2 * w); c.restore();
  c.save(); c.globalAlpha = .5 * f; c.translate(x + w / 2, y + h * .95); c.scale(1, .16); d = c.createRadialGradient(0, 0, 0, 0, 0, w * .62); d.addColorStop(0, r + 'cc'); d.addColorStop(1, r + '00'); c.fillStyle = d; c.fillRect(-w, -w, 2 * w, 2 * w); c.restore();
  c.globalAlpha = kar(.5, 1, f); c.drawImage(golge[i], x - w * .1, y - w * .1, w * 1.2, w * 1.2 * golge[i].height / golge[i].width);
  c.imageSmoothingQuality = 'high'; c.globalAlpha = 1; const n = t < S[1].bas - .3 ? kar(.62, 1, f) : f; c.filter = n > .985 ? 'none' : `saturate(${kar(.5, 1, n)}) brightness(${kar(.16, 1, n)})`; c.drawImage(im, x, y, w, h); c.filter = 'none';
  // sıra araca gelince üstünden ışık geçer
  const a0 = S.map(p => p.isaret[i + 1]).filter(z => z != null && z <= t + .1).at(-1), z = a0 == null ? -1 : (t - a0 + .1) / 1;
  if (z > 0 && z < 1) { const l = tuval(Math.ceil(w), Math.ceil(h), e => { e.drawImage(im, 0, 0, w, h); e.globalCompositeOperation = 'multiply'; const o = kar(-.3, 1.3, yum(z)) * w, n = e.createLinearGradient(o - w * .16, 0, o + w * .16, h * .4); n.addColorStop(0, '#000'); n.addColorStop(.5, 'rgb(150,165,185)'); n.addColorStop(1, '#000'); e.fillStyle = n; e.fillRect(0, 0, w, h); e.globalCompositeOperation = 'destination-in'; e.drawImage(im, 0, 0, w, h); }); c.globalCompositeOperation = 'lighter'; c.globalAlpha = f; c.drawImage(l, x, y); }
  c.restore(); return {x, y, w, h};
}

/** 'kar' olan başlıkta yağan kar */
const TANE = [...Array(130)].map((_, i) => { const r = n => sac(i + n * 2.449); return {x: r(1) * W, y: r(2) * H, h: 90 + 190 * r(3), b: 1.6 + 4.2 * r(3) * r(4), f: r(5) * 6.3, a: .3 + .5 * r(6)}; });
function karYagar(t, on) {
  const s = V.bolumler.findIndex(b => b.kar) + 1; if (!s) return; const u = yum((t - S[s].bas) / .8) * (1 - yum((t - S[s + 1].bas + .4) / .5)); if (u <= 0) return; c.save(); c.fillStyle = '#fff';
  TANE.forEach((q, i) => { if ((i % 3 === 0) !== on) return; const y = (q.y + q.h * (t + 3)) % (H + 40) - 20, x = q.x + 26 * Math.sin(t * .8 + q.f) - 14 * t % W; c.globalAlpha = q.a * u * (on ? .9 : .6); c.beginPath(); c.arc((x + W) % W, y, q.b * (on ? 1.25 : .9), 0, 2 * PI); c.fill(); }); c.restore();
}

function pil(x, y, u) {   // boşalan küçük batarya
  c.save(); c.strokeStyle = 'rgba(223,232,255,.85)'; c.lineWidth = 4; c.beginPath(); c.roundRect(x, y, 78, 36, 9); c.stroke(); c.fillStyle = 'rgba(223,232,255,.85)'; c.fillRect(x + 81, y + 11, 6, 14); c.fillStyle = u > .22 ? '#5fe3a6' : '#ff6a4d'; if (u > .02) { c.beginPath(); c.roundRect(x + 6, y + 6, 66 * u, 24, 5); c.fill(); }
  yazi(34, 800); c.fillStyle = '#fff'; c.textAlign = 'left'; c.fillText(`%${Math.round(100 * u)}`, x + 100, y + 31); c.restore();
}
function valiz(x, y, b) { c.beginPath(); c.roundRect(x, y + b * .22, b, b * .72, b * .14); c.fill(); c.lineWidth = b * .1; c.beginPath(); c.roundRect(x + b * .32, y + b * .04, b * .36, b * .3, b * .08); c.stroke(); }
/** Yuvarlak köşeli etiket; g: yaylanarak gelme */
function etiket(m, x, y, g, {boy = 36, zemin = R.vurgu, renk = '#07174d', hiza = 'left', tik = false} = {}) {
  if (g <= 0) return; c.save(); c.globalAlpha *= sik(g * 2); yazi(boy, 900, 'normal', .3); const ek = tik ? 36 : 0, en = c.measureText(m).width + 46 + ek, yk = boy * 1.62, X = hiza === 'left' ? x + en / 2 : x; c.translate(X, y); c.scale(g, g); c.fillStyle = zemin; c.beginPath(); c.roundRect(-en / 2, -yk / 2, en, yk, yk / 2); c.fill(); c.strokeStyle = c.fillStyle = renk;
  if (tik) { c.lineWidth = 6; c.lineCap = c.lineJoin = 'round'; c.beginPath(); c.moveTo(-en / 2 + 24, 1); c.lineTo(-en / 2 + 33, 10); c.lineTo(-en / 2 + 49, -9); c.stroke(); } c.textAlign = 'left'; c.fillText(m, -en / 2 + 23 + ek, boy * .355); c.restore();
}
function isik(x, y, r, a = .9) { c.save(); c.globalCompositeOperation = 'lighter'; const n = c.createRadialGradient(x, y, 0, x, y, r); n.addColorStop(0, `rgba(255,245,215,${a})`); n.addColorStop(1, 'rgba(255,245,215,0)'); c.fillStyle = n; c.fillRect(x - r, y - r, 2 * r, 2 * r); c.restore(); }
function serit(y, h = 28) { c.fillStyle = 'rgba(255,255,255,.12)'; c.beginPath(); c.roundRect(CUBUK[0], y, CUBUK[1], h, 8); c.fill(); }

/** Bir başlıkta bir aracın adı, rakamı ve grafiği */
function satir(b, s, i, t, bit, k0) {
  const q = SATIR[i], bas = S[s].bas, a0 = bas - .02 + i * .08, z = 1 - yum((t - bit + .5) / .26); if (z <= 0 || t < a0) return;
  const a = b.tur === 'boyut' ? bas + .35 + i * .12 : b.tur === 'malzeme' ? an(s, 'i') : an(s, `${i + 1}b`) - .06, f = odak(i, t), r = V.renk[i], u = usCikis((t - a) / 1.15), g = cikis((t - a0) / .45), y = q.y + 72, [x0, en] = CUBUK, Y = q.c, ta = g * z * kar(.35, 1, f);
  c.save(); c.globalAlpha = ta; c.textAlign = 'left'; c.fillStyle = r; c.beginPath(); c.arc(q.yx + 11, y - 12, 11, 0, 2 * PI); c.fill(); yazi(38, 800, 'normal', -.2); c.fillStyle = '#fff'; c.fillText(V.arac[i], q.yx + 36, y);
  /** Büyük rakam, birimi ve altındaki satır */
  const rakam = (m, br, v, alt, va = v) => { if (v <= 0) return; let boy = 150; const olc = () => { yazi(boy, 900, 'expanded', -3); const e = c.measureText(m).width; yazi(boy * .36, 800); return e + c.measureText(' ' + br).width; }; while (olc() > q.ye) boy -= 2; const Yr = y + 30 + boy * .74 + 26 * (1 - v);
    c.globalAlpha = ta * v; yazi(boy, 900, 'expanded', -3); c.fillStyle = '#fff'; c.fillText(m, q.yx - 4, Yr); const e = c.measureText(m).width; yazi(boy * .36, 800); c.fillStyle = R.soluk; c.fillText(' ' + br, q.yx + e, Yr); if (alt) { c.globalAlpha = ta * va; yazi(38, 700, 'normal', -.2); c.fillStyle = '#d6e0ff'; c.fillText(alt, q.yx, Yr + 56); } c.globalAlpha = ta; };

  if (b.tur === 'boyut') {
    const a2 = an(s, '1') + .3, v2 = yum((t - a2) / .55), h = [0, 1].map(j => b.deger[j][i]), w1 = en * h[0] / b.olcek, w2 = en * h[1] / b.olcek, w = kar(w1 * u, w2, v2);
    if (v2 < 1) rakam(say(b.yaz[0][i], u), 'cm', cikis((t - a) / .3) * (1 - sik(v2 * 2)), b.alt[0]); if (v2 > 0) rakam(b.yaz[1][i], 'cm', sik(v2 * 2 - 1), b.alt[1]);
    serit(Y); if (w > 4) { c.save(); c.fillStyle = r; c.beginPath(); c.roundRect(x0, Y, w, 28, [0, 6, 6, 0]); c.fill(); c.clip(); c.fillStyle = 'rgba(4,11,38,.55)'; for (let j = 1; j < b.olcek * 10; j++) c.fillRect(x0 + en * j / (b.olcek * 10) - 1, Y, 2, j % 10 === 0 ? 28 : j % 5 === 0 ? 18 : 10); c.restore(); }   // şerit metre
    if (u > 0 && u < .99) isik(x0 + w, Y + 14, 60);
    [[1, 0, 'u'], [0, 1, 'a']].forEach(([ar, faz, im]) => { if (ar !== i) return; const m = an(s, im), g2 = yayli((t - m) * 1.5) * (faz ? 1 : 1 - sik(v2 * 3)); if (g2 <= 0) return; const kis = en * b.deger[faz][1 - i] / b.olcek, uz = en * b.deger[faz][i] / b.olcek; c.save(); c.globalAlpha = z * sik(g2 * 2); c.fillStyle = R.vurgu; c.fillRect(x0 + kis, Y - 6, uz - kis, 40); isik((x0 * 2 + kis + uz) / 2, Y + 14, 70, .5); etiket(b.fark[faz], q.yx - 2, y - 80, g2, {boy: 40}); c.restore(); });
    if (v2 > 0) { const [p1, p2] = TEKER[i].map(([m, n]) => [k0.x + m * k0.w, k0.y + n * k0.h]); c.save(); c.globalAlpha = ta * v2; c.strokeStyle = R.vurgu; c.lineWidth = 6; c.lineCap = 'round'; [p1, p2].forEach(([m, n], j) => { c.beginPath(); c.ellipse(m, n, (j ? 26 : 34) * kar(1.7, 1, v2), (j ? 40 : 47) * kar(1.7, 1, v2), 0, 0, 2 * PI); c.stroke(); }); c.setLineDash([16, 13]); c.lineDashOffset = -t * 40; c.beginPath(); c.moveTo(...p1); c.lineTo(kar(p1[0], p2[0], v2), kar(p1[1], p2[1], v2)); c.stroke(); c.restore(); }
  } else if (b.tur === 'malzeme') {
    [['i', 0, '#5fe3a6'], ['p', 1, R.vurgu]].forEach(([im, j, renk]) => { const v = cikis((t - an(s, im) - i * .12) / .4); if (v <= 0) return; const Y2 = y + 44 + j * 92, X = q.yx - 4 + 30 * (1 - v); c.globalAlpha = ta * v; c.fillStyle = 'rgba(6,11,28,.72)'; c.strokeStyle = renk; c.lineWidth = 3; c.beginPath(); c.roundRect(X, Y2, q.ye + 8, 78, 20); c.fill(); c.stroke();
      c.lineWidth = 7; c.lineCap = c.lineJoin = 'round'; c.beginPath(); if (j) { c.moveTo(X + 38, Y2 + 22); c.lineTo(X + 38, Y2 + 44); c.stroke(); c.fillStyle = renk; c.beginPath(); c.arc(X + 38, Y2 + 58, 4.5, 0, 2 * PI); c.fill(); } else { const e = sik(v * 1.2); c.moveTo(X + 24, Y2 + 40); c.lineTo(X + 34, Y2 + 50); if (e > .4) c.lineTo(kar(X + 34, X + 54, (e - .4) / .6), kar(Y2 + 50, Y2 + 26, (e - .4) / .6)); c.stroke(); }
      let k1 = 36; yazi(k1, 800, 'normal', -.4); while (c.measureText(b.yaz[i][j]).width > q.ye - 90) yazi(--k1, 800, 'normal', -.4); c.fillStyle = '#fff'; c.fillText(b.yaz[i][j], X + 72, Y2 + 52); });
  } else {
    const oran = b.deger[i] / b.olcek, v = cikis((t - a) / .3);
    if (b.tur === 'valiz') {
      rakam(say(b.yaz[i], u), b.birim, v); const n = Math.round(b.deger[i] / b.valiz), N = Math.round(b.olcek / b.valiz), ad = en / N;
      for (let j = 0; j < N; j++) { const e = j < n ? yayli((t - a - j * .05) * 1.7) : 0; c.save(); c.translate(x0 + ad * (j + .5), Y + 14); c.globalAlpha = ta * .13; c.fillStyle = c.strokeStyle = '#fff'; valiz(-19, -22, 38); if (e > 0) { c.globalAlpha = ta * sik(e * 2); c.scale(e, e); c.fillStyle = c.strokeStyle = r; valiz(-19, -22, 38); } c.restore(); }
    } else if (b.tur === 'ses') {
      rakam(say(b.yaz[i], u), b.birim, v); const N = 54, ad = en / N, acik = kar(.10, oran, sik((t - a) / .7)); c.fillStyle = r;   // kabindeki ses: canlı dalga, boyu ölçülen değerden
      for (let j = 0; j < N; j++) { const e = .32 + .68 * Math.abs(Math.sin(t * (3.1 + 2.3 * sac(j + 9 * i)) + 6.3 * sac(j * 3 + i))) * (.55 + .45 * Math.sin(j * .42 - t * 3.4)), h = Math.max(6, 74 * acik * e); c.globalAlpha = ta * (.45 + .55 * acik); c.beginPath(); c.roundRect(x0 + ad * j + 3, Y + 14 - h / 2, ad - 6, h, 5); c.fill(); }
    } else {
      const ger = b.tur === 'gercek', w0 = ger ? en * b.fabrika[i] / b.olcek : 0, uy = ger ? yum((t - a) / 1.5) : u, w = ger ? kar(w0, en * oran, uy) : en * oran * u;
      if (ger) rakam(String(Math.round(kar(b.fabrika[i], b.deger[i], uy))), b.birim, 1); else rakam(say(b.yaz[i], u), b.birim, v);
      serit(Y); if (ger) { c.save(); c.globalAlpha = ta * .55; c.strokeStyle = r; c.lineWidth = 3; c.setLineDash([10, 8]); c.beginPath(); c.roundRect(x0, Y, w0, 28, [0, 8, 8, 0]); c.stroke(); c.restore(); }
      if (w > 4) { c.fillStyle = r; c.beginPath(); c.roundRect(x0, Y, w, 28, [0, 8, 8, 0]); c.fill(); c.save(); c.strokeStyle = 'rgba(4,11,38,.45)'; c.lineWidth = 3; c.setLineDash([22, 18]); c.lineDashOffset = uy > 0 && uy < 1 ? -t * 90 : 0; c.beginPath(); c.moveTo(x0 + 12, Y + 14); c.lineTo(x0 + Math.max(12, w - 12), Y + 14); c.stroke(); c.restore(); }
      if (uy > 0 && uy < .995) isik(x0 + w, Y + 14, 70);
      if (ger) { c.globalAlpha = ta; pil(q.yx + 3, y + 166, 1 - uy); const g2 = yayli((t - a - 1.25) * 1.5); c.globalAlpha = z * kar(.5, 1, f); etiket(b.fark[i], q.yx + 206, y + 184, g2, {boy: 34, zemin: '#ff6a4d', renk: '#fff'}); }
      if (i) { c.globalAlpha = ta; yazi(25, 700); c.fillStyle = R.soluk; c.textAlign = 'center'; for (let n = 100; n <= b.olcek; n += 100) c.fillText(`${n} km`, x0 + en * n / b.olcek, Y + 60); }
    }
  }
  c.restore();
}
/** İki rakam da söylenince öndeki aracın yanında ya da iki aracın arasında beliren rozet */
function rozet(b, s, t, bit) {
  const a = b.basabas && b.tur === 'malzeme' ? an(s, 'p') + .8 : rozetAni(s), g = yayli((t - a) * 1.5), z = 1 - yum((t - bit + .5) / .26); if (g <= 0 || z <= 0 || (b.onde == null && !b.basabas)) return; c.save(); c.globalAlpha = z;
  if (b.basabas) etiket(b.rozet || 'Başa baş', W / 2, 852, g, {boy: 44, hiza: 'center'}); else { const q = SATIR[b.onde]; etiket('Önde', q.yx - 4, q.y + 72 - 78, g, {boy: 33, tik: true}); } c.restore();
}
function notlar(b, s, t, bit) {
  const z = 1 - yum((t - bit + .5) / .26), l = b.not ?? []; if (z <= 0 || t < S[s].bas) return; c.save(); c.textAlign = 'center'; const y0 = b.tur === 'yol' || b.tur === 'gercek' ? 1340 : 1322;
  l.forEach((m, i) => { yazi(31, 600); c.globalAlpha = z * .95 * cikis((t - S[s].bas - .5 - i * .12) / .4); c.fillStyle = '#c3d0f5'; c.fillText(m, W / 2, y0 + i * 42); }); c.restore();
}

/** Üstteki çizgiler: biten başlık, öndeki aracın renginde kalır */
function ilerleme(t) {
  const n = V.bolumler.length, a = sik((t - S[1].bas + .2) / .3) * (1 - sik((t - S[n + 1].bas + .4) / .3)); if (a <= 0) return; c.save(); const w = (840 - 14 * (n - 1)) / n;
  V.bolumler.forEach((b, i) => { const x = 120 + i * (w + 14), u = sik((t - S[i + 1].bas) / (S[i + 2].bas - S[i + 1].bas)); c.globalAlpha = a; c.fillStyle = 'rgba(255,255,255,.18)'; c.beginPath(); c.roundRect(x, 212, w, 10, 5); c.fill(); if (u > 0) { c.fillStyle = u >= 1 && b.onde != null ? V.renk[b.onde] : '#fff'; c.beginPath(); c.roundRect(x, 212, Math.max(10, w * u), 10, 5); c.fill(); } }); c.restore();
}
/** Açılış: videoda sırayla bakılacak konular */
function konular(t) {
  const z = 1 - yum((t - S[1].bas + .45) / .3); if (z <= 0) return; c.save(); yazi(37, 800, 'normal', -.2); const l = V.konular, en = l.map(m => c.measureText(m).width + 48), top = en.reduce((a, b) => a + b, 14 * (l.length - 1)); let x = W / 2 - top / 2;
  l.forEach((m, i) => { const g = yayli((t - .5 - i * .16) * 1.4), y = 1372; if (g > 0) { c.save(); c.globalAlpha = z * sik(g * 2); c.translate(x + en[i] / 2, y); c.scale(g, g); c.fillStyle = 'rgba(8,24,84,.85)'; c.strokeStyle = 'rgba(150,185,255,.55)'; c.lineWidth = 3; c.beginPath(); c.roundRect(-en[i] / 2, -33, en[i], 66, 33); c.fill(); c.stroke(); yazi(37, 800, 'normal', -.2); c.textAlign = 'center'; c.fillStyle = '#fff'; c.fillText(m, 0, 13); c.restore(); } x += en[i] + 14; }); c.restore();
}
/** Sorun videolarının kanalda olduğunu gösteren iki video kartı (araçların altında çizilir) */
function kartlar(t, on) {
  const s = KS(), z = 1 - yum((t - S[s + 1].bas + .45) / .3); if (z <= 0 || t < S[s].bas - .3) return;
  [48, 562].forEach((x, i) => { const u = cikis((t - S[s].bas + .25 - i * .12) / .5), y = 560 + 60 * (1 - u), w = 470, h = 760; c.save(); c.globalAlpha = u * z;
    if (!on) { c.shadowColor = 'rgba(1,4,18,.65)'; c.shadowBlur = 44; c.shadowOffsetY = 18; const g = c.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#1747c4'); g.addColorStop(1, '#0a1c5c'); c.fillStyle = g; c.beginPath(); c.roundRect(x, y, w, h, 40); c.fill(); c.shadowColor = 'transparent'; c.strokeStyle = 'rgba(170,200,255,.5)'; c.lineWidth = 3; c.stroke();
      c.textAlign = 'center'; yazi(46, 900, 'expanded', -1); c.fillStyle = V.renk[i]; c.fillText(V.arac[i], x + w / 2, y + 96); yazi(42, 800, 'normal', -.2); c.fillStyle = '#fff'; c.fillText(V.video, x + w / 2, y + 154);
    } else { const X = x + w / 2, Y = y + 590, n = 1 + .06 * Math.sin((t - S[s].bas) * 6 + i * 1.4); c.save(); c.translate(X, Y); c.scale(n, n); c.fillStyle = R.vurgu; c.beginPath(); c.arc(0, 0, 58, 0, 2 * PI); c.fill(); c.fillStyle = '#07174d'; c.lineJoin = 'round'; c.beginPath(); c.moveTo(-17, -27); c.lineTo(30, 0); c.lineTo(-17, 27); c.closePath(); c.fill(); c.restore();
      const p = sik((t - S[s].bas) / 4); c.fillStyle = 'rgba(255,255,255,.25)'; c.beginPath(); c.roundRect(x + 44, y + h - 60, w - 88, 10, 5); c.fill(); c.fillStyle = V.renk[i]; c.beginPath(); c.roundRect(x + 44, y + h - 60, 14 + (w - 102) * p, 10, 5); c.fill(); }
    c.restore(); });
}

/** Kapanış: ekran görüntüsü alınacak tablo */
function tablo(t) {
  const son = S.at(-1), a = son.bas + .05; if (t < a) return; c.save(); const l = V.bolumler.flatMap(b => b.tablo), ad = Math.min(96, 668 / l.length);
  V.arac.forEach((m, i) => { c.globalAlpha = cikis((t - a) / .4); c.textAlign = 'center'; yazi(38, 900, 'normal', -.3); const x = i ? 790 : 290; c.fillStyle = '#fff'; c.fillText(m, x + 14, 690); const e = c.measureText(m).width; c.fillStyle = V.renk[i]; c.beginPath(); c.arc(x - e / 2 - 8, 677, 11, 0, 2 * PI); c.fill(); });
  l.forEach(([kisa, x1, x2, onde], i) => {
    const u = cikis((t - a - .1 - i * .09) / .42); if (u <= 0) return; const y = 716 + i * ad, dx = 50 * (1 - u); c.globalAlpha = u; c.fillStyle = i % 2 ? 'rgba(255,255,255,.04)' : 'rgba(255,255,255,.09)'; c.beginPath(); c.roundRect(70 + dx, y, 940, ad - 8, 18); c.fill();
    c.textAlign = 'center'; yazi(28, 700, 'normal', 0); c.fillStyle = R.soluk; c.fillText(kisa, 540 + dx, y + ad / 2 + 6);
    [x1, x2].forEach((m, j) => { let k1 = 44; yazi(k1, 900, 'normal', -.4); while (c.measureText(m).width > 270) yazi(--k1, 900, 'normal', -.4); c.fillStyle = onde === j ? R.vurgu : '#fff'; c.fillText(m, (j ? 872 : 208) + dx, y + ad / 2 + 12); });
  }); c.restore();
}

function kareCiz(t) {
  const son = S.at(-1); arkaPlan(t); karYagar(t, false); kartlar(t, false);
  baslik(V.ust, V.baslik, 402, 112, -.6, S[1].bas - .1, t, V.renk);
  const kutu = [arac(0, t), arac(1, t)];
  V.bolumler.forEach((b, i) => { const s = i + 1, bit = S[s + 1].bas; baslik(`${s} / ${V.bolumler.length}${b.ust ? ' · ' + b.ust : ''}`, [b.baslik], 376, 88, S[s].bas - .06, bit - .06, t); [0, 1].forEach(j => satir(b, s, j, t, bit, kutu[j])); rozet(b, s, t, bit); notlar(b, s, t, bit); });
  ilerleme(t); konular(t); kartlar(t, true); karYagar(t, true);
  baslik(V.videoUst, V.videoBaslik, 402, 92, S[KS()].bas - .06, son.bas - .06, t);
  baslik(V.sonUst, V.son, 330, 104, son.bas - .06, 1e9, t); tablo(t); altyazi(t); kapanis(t);
}
window.kareCiz = kareCiz; window.hazir = 1;
