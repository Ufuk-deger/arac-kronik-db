// Tek araç videosunun sayfası: araç geniş planda açılır, kamera her sorunda ilgili noktaya yaklaşır, altta sürücünün göreceği uyarı (temsili ekran). Ortak çizim duz.js'te.
const PENCERE = [412, 996], EKRAN = [110, 992, 860, 280], BUTUN = {w: 1030, x: 540, y: 965}, SONPLAN = {w: 780, x: 540, y: 620};
let sahne;

async function kur(v) { await ortakKur(v, 1); sahne = tuval(W, H, () => {}); }

const oran = () => foto[0].height / foto[0].width;
/** Planın sol üst köşesi ve genişliği. Sorun planında aracın noktası ortaya gelir, tavan başlığın altında kalır */
function plan(s, t) {
  const n = S.length; if (s === 0 || s === n - 1) { const p = s ? SONPLAN : BUTUN, w = p.w * (1 + .012 * Math.sin(t * .8)); return [p.x - w / 2, p.y - w * oran() / 2, w]; }
  const q = V.sorunlar[s - 1], w = BUTUN.w * q.yakin * (1 + .035 * sik((t - S[s].bas) / 6)); const ny = q.nokta[1] * w * oran(); return [540 - q.nokta[0] * w, sik(470 + ny, 600, 738) - ny, w];
}
function kamera(t) {
  let k0 = plan(0, t); for (let s = 1; s < S.length; s++) { const u = yum((t - S[s].bas + .42) / .95); if (u > 0) k0 = plan(s, t).map((b, i) => i < 2 ? kar(k0[i], b, u) : Math.exp(kar(Math.log(k0[2]), Math.log(b), u))); } return k0;
}
const yakinlik = t => yum((t - S[1].bas + .42) / .95) * (1 - yum((t - S.at(-1).bas + .42) / .95));

function arac(t) {
  const [X, Y, w] = kamera(t), h = w * oran(), g = 1 - Math.pow(1 - sik((t + .5) / .9), 4), x = X + (1 - g) * 260, m = yakinlik(t), d = sahne.getContext('2d');
  d.globalCompositeOperation = 'source-over'; d.clearRect(0, 0, W, H);
  d.save(); d.translate(x + w / 2, Y + h * .96); d.scale(1, .15); const q = d.createRadialGradient(0, 0, 0, 0, 0, w * .62); q.addColorStop(0, 'rgba(110,170,255,.75)'); q.addColorStop(1, 'rgba(110,170,255,0)'); d.fillStyle = q; d.fillRect(-w, -w, 2 * w, 2 * w); d.restore();
  d.drawImage(golge[0], x - w * .1, Y - w * .1, w * 1.2, w * 1.2 * golge[0].height / golge[0].width);
  d.imageSmoothingQuality = 'high'; d.drawImage(foto[0], x, Y, w, h);
  // açılışta ve her yeni planda aracın üstünden geçen ışık
  const a0 = S.map(p => p.bas - .1).filter(z => z <= t).at(-1) ?? 0, z = (t - a0) / 1.1;
  if (z > 0 && z < 1) {   // ışık yüzeyin kendi rengiyle çarpılır: boya parlar, siyah lastik ve cam sislenmez
    const l = tuval(Math.ceil(w), Math.ceil(h), e => { e.drawImage(foto[0], 0, 0, w, h); e.globalCompositeOperation = 'multiply'; const o = kar(-.3, 1.3, yum(z)) * w, r = e.createLinearGradient(o - w * .14, 0, o + w * .14, h * .4); r.addColorStop(0, '#000'); r.addColorStop(.5, 'rgb(135,150,170)'); r.addColorStop(1, '#000'); e.fillStyle = r; e.fillRect(0, 0, w, h); e.globalCompositeOperation = 'destination-in'; e.drawImage(foto[0], 0, 0, w, h); });
    d.globalCompositeOperation = 'lighter'; d.drawImage(l, x, Y); d.globalCompositeOperation = 'source-over';
  }
  // yakın planda pencere üstten ve alttan yumuşak kapanır, yazıların altına araç girmez
  if (m > 0) { d.globalCompositeOperation = 'destination-in'; const [u, a] = PENCERE, r = d.createLinearGradient(0, u - 20, 0, a), k0 = 1 - m; r.addColorStop(0, `rgba(0,0,0,${k0})`); r.addColorStop(.16, '#000'); r.addColorStop(.8, '#000'); r.addColorStop(1, `rgba(0,0,0,${k0})`); d.fillStyle = r; d.fillRect(0, 0, W, H); d.globalCompositeOperation = 'source-over'; }
  c.drawImage(sahne, 0, 0); return [x, Y, w, h];
}

/** Aracın üstündeki numaralı nokta */
function nokta(x, y, no, gel, halka, t, boy = 34) {
  if (gel <= 0) return; c.save(); c.translate(x, y);
  if (halka > 0) for (const f of [0, .5]) { const z = (t * .75 + f) % 1; c.globalAlpha = halka * (1 - z) * .9; c.strokeStyle = R.vurgu; c.lineWidth = 5 * (1 - z) + 1; c.beginPath(); c.arc(0, 0, boy + 62 * cikis(z), 0, 2 * PI); c.stroke(); }
  c.globalAlpha = sik(gel * 3); c.scale(gel, gel); c.shadowColor = 'rgba(1,4,18,.6)'; c.shadowBlur = 18; c.shadowOffsetY = 5; c.fillStyle = R.vurgu; c.beginPath(); c.arc(0, 0, boy, 0, 2 * PI); c.fill(); c.shadowColor = 'transparent'; c.lineWidth = 5; c.strokeStyle = '#07174d'; c.stroke();
  yazi(boy * 1.25, 900, 'expanded'); c.textAlign = 'center'; c.fillStyle = '#07174d'; c.fillText(String(no), 0, boy * .45); c.restore();
}

/** Açılışta batarya seçenekleri: [batarya] işaretinde damganın yerine gelen iki kart */
function bataryalar(t) {
  if (!V.batarya) return; const a = an(0, 'batarya'), z = 1 - yum((t - S[1].bas + .4) / .28); if (t < a || z <= 0) return;
  V.batarya.forEach(([ust, alt], i) => {
    const u = cikis((t - a - i * .16) / .5), x = 110 + i * 440, y = 1282 + 34 * (1 - u); c.save(); c.globalAlpha = u * z; c.shadowColor = 'rgba(1,4,18,.6)'; c.shadowBlur = 30; c.shadowOffsetY = 10; c.fillStyle = '#0b1a4a'; c.beginPath(); c.roundRect(x, y, 420, 142, 28); c.fill(); c.shadowColor = 'transparent'; c.strokeStyle = 'rgba(150,185,255,.55)'; c.lineWidth = 2.5; c.stroke();
    c.strokeStyle = c.fillStyle = R.vurgu; c.lineWidth = 5; c.beginPath(); c.roundRect(x + 32, y + 40, 40, 72, 8); c.stroke(); c.fillRect(x + 43, y + 29, 18, 8); const dolu = 60 * cikis((t - a - .25 - i * .16) / .9); c.beginPath(); c.roundRect(x + 38, y + 106 - dolu, 28, dolu, 4); c.fill();
    c.textAlign = 'left'; yazi(48, 900, 'expanded', -1); c.fillStyle = '#fff'; c.fillText(ust, x + 98, y + 68); yazi(32, 700); c.fillStyle = R.soluk; c.fillText(alt, x + 98, y + 112); c.restore();
  });
}

function ekran(q, s, t, bit) {
  const a = S[s].bas + .28, z = 1 - yum((t - bit + .5) / .26); if (t < a || z <= 0) return;
  const u = cikis((t - a) / .5), [x, y, w, h] = EKRAN, ac = t - a - .22, isik = ac < 0 ? 0 : ac < .07 ? .7 : ac < .13 ? .15 : 1;
  c.save(); c.globalAlpha = u * z; c.translate(0, 40 * (1 - u));
  c.shadowColor = 'rgba(1,4,18,.7)'; c.shadowBlur = 50; c.shadowOffsetY = 18; c.fillStyle = '#04070f'; c.beginPath(); c.roundRect(x, y, w, h, 40); c.fill(); c.shadowColor = 'transparent';
  let r = c.createLinearGradient(0, y, 0, y + h); r.addColorStop(0, 'rgba(150,185,255,.55)'); r.addColorStop(1, 'rgba(150,185,255,.12)'); c.strokeStyle = r; c.lineWidth = 2.5; c.stroke();
  const D = Math.max(0, t - a - .2), l = q.durumlar.map((e, i) => [e.an === 'bas' ? a : an(s, e.an) - .05, e, i]).filter(e => t >= e[0]), [t0, e, i] = l.at(-1), d = t - t0, renk = RENK[e.renk];
  c.beginPath(); c.roundRect(x + 14, y + 14, w - 28, h - 28, 28); c.clip(); r = c.createLinearGradient(0, y, 0, y + h); r.addColorStop(0, '#0d1838'); r.addColorStop(1, '#060b1c'); c.fillStyle = r; c.fillRect(x, y, w, h);
  c.globalAlpha = u * z * isik; const cx = x + 148, cy = y + h / 2 + 4;
  r = c.createRadialGradient(cx, cy, 0, cx, cy, 330); r.addColorStop(0, renk + '40'); r.addColorStop(1, renk + '00'); c.fillStyle = r; c.fillRect(x, y, w, h);
  c.save(); c.shadowOffsetY = 0; c.translate(cx, cy); SIMGE[q.simge](renk, d, i, D, q); c.restore();
  const v = cikis(d / .3), en = w - 330, X = x + 290 + 22 * (1 - v); c.globalAlpha = u * z * isik * v; c.textAlign = 'left'; let b = 58; yazi(b, 800, 'normal', -.5); while (c.measureText(e.baslik).width > en) yazi(b -= 1, 800, 'normal', -.5);
  c.fillStyle = renk; c.fillText(e.baslik, X, cy + (e.alt ? -4 : 20)); if (e.alt) { b = 38; yazi(b, 600); while (c.measureText(e.alt).width > en) yazi(b -= 1, 600); c.fillStyle = '#c3d0f5'; c.globalAlpha *= .95; c.fillText(e.alt, X, cy + 54); }
  c.globalAlpha = u * z * isik * .55; yazi(20, 600, 'normal', 1); c.textAlign = 'right'; c.fillStyle = R.soluk; c.fillText('Temsili ekran', x + w - 38, y + h - 32);
  // camdaki eğik parlama
  c.globalAlpha = u * z * .5; r = c.createLinearGradient(x, y, x + w * .55, y + h); r.addColorStop(.3, 'rgba(255,255,255,.07)'); r.addColorStop(.301, 'rgba(255,255,255,0)'); c.fillStyle = r; c.fillRect(x, y, w, h); c.restore();
}

/** Risk, km ve kaynak: ekranın altında yan yana üç etiket */
function etiketler(q, s, t, bit) {
  const l = [[`${q.risk} risk`, R.risk[q.risk]], ...(q.km ? [[q.km, '#fff']] : []), [`${q.kaynak} bağımsız kaynak`, R.soluk]], z = 1 - yum((t - bit + .5) / .26); if (z <= 0 || t < S[s].bas) return;
  c.save(); yazi(35, 800); const g = l.map(e => c.measureText(e[0]).width + 52 + (e[1] === R.risk[q.risk] ? 28 : 0)); let x = W / 2 - (g.reduce((a, b) => a + b, 0) + 16 * (l.length - 1)) / 2;
  l.forEach(([m, r], i) => { const u = cikis((t - S[s].bas - .75 - i * .13) / .4); c.globalAlpha = u * z; const y = 1300 + 18 * (1 - u), nk = !i; c.fillStyle = nk ? r + '26' : 'rgba(255,255,255,.07)'; c.strokeStyle = nk ? r : 'rgba(160,185,250,.35)'; c.lineWidth = 2; c.beginPath(); c.roundRect(x, y, g[i], 64, 32); c.fill(); c.stroke(); if (nk) { c.fillStyle = r; c.beginPath(); c.arc(x + 34, y + 32, 9, 0, 2 * PI); c.fill(); } c.fillStyle = r; c.fillText(m, x + 26 + (nk ? 28 : 0), y + 44); x += g[i] + 16; });
  c.restore();
}

/** Üstte kaçıncı sorunda olduğumuzu gösteren çizgiler */
function ilerleme(t) {
  const n = V.sorunlar.length, a = sik((t - S[1].bas + .2) / .3) * (1 - sik((t - S[n + 1].bas + .4) / .3)); if (a <= 0) return;
  c.save(); const w = (840 - 14 * (n - 1)) / n; for (let i = 0; i < n; i++) { const x = 120 + i * (w + 14), u = sik((t - S[i + 1].bas) / (S[i + 2].bas - S[i + 1].bas)); c.globalAlpha = a; c.fillStyle = 'rgba(255,255,255,.18)'; c.beginPath(); c.roundRect(x, 212, w, 9, 5); c.fill(); if (u > 0) { c.fillStyle = R.vurgu; c.beginPath(); c.roundRect(x, 212, Math.max(9, w * u), 9, 5); c.fill(); } } c.restore();
}

/** Kapanış: sorunların ekran görüntüsü alınacak özeti */
function liste(t) {
  const son = S.at(-1), a = son.bas + .1, ADIM = V.sorunlar.length > 5 ? 80 : 92; if (t < a) return; c.save();
  V.sorunlar.forEach((q, i) => { const u = cikis((t - a - i * .11) / .45); if (u <= 0) return; const y = 902 + i * ADIM, x = 110 + 50 * (1 - u), k0 = (ADIM - 14) / 2; c.globalAlpha = u; c.fillStyle = 'rgba(255,255,255,.06)'; c.beginPath(); c.roundRect(x, y, 860, 2 * k0, 22); c.fill(); nokta(x + 46, y + k0, i + 1, 1, 0, t, 24); c.globalAlpha = u; yazi(40, 800, 'normal', -.3); c.textAlign = 'left'; const [m, e] = q.kisa.split(' · '); c.fillStyle = e ? R.vurgu : '#fff'; c.fillText(m, x + 88, y + k0 + 14); if (e) { const g = c.measureText(m).width; yazi(36, 700, 'normal', -.3); c.fillStyle = '#fff'; c.fillText(e, x + 88 + g + 18, y + k0 + 14); } yazi(32, 700); c.textAlign = 'right'; c.fillStyle = R.risk[q.risk]; c.fillText(q.km || `${q.risk} risk`, x + 832, y + k0 + 12); });
  c.restore();
}

function kareCiz(t) {
  const n = S.length, son = S[n - 1]; arkaPlan(t);
  const [x, y, w, h] = arac(t), p = an(0, 'nokta');
  baslik(V.ust, V.baslik, 455, 158, -.6, S[1].bas - .1, t, [R.beyaz, R.vurgu]);
  V.sorunlar.forEach((q, i) => {
    const s = i + 1, bit = S[s + 1].bas, X = x + q.nokta[0] * w, Y = y + q.nokta[1] * h, ilk = yayli((t - p - i * .1) * 1.5) * (1 - sik((t - S[1].bas + .4) / .25)), bu = yayli((t - S[s].bas - .1) * 1.5) * (1 - sik((t - bit + .5) / .25));
    if (ilk > 0) nokta(X, Y, s, ilk, 0, t, 32); if (t > S[s].bas && bu > 0) nokta(X, Y, s, bu, sik((t - S[s].bas - .4) / .3) * sik((bit - .5 - t) / .2), t, 36);
    baslik(`${s} / ${n - 2}${q.ust ? ' · ' + q.ust : ''}`, [q.baslik], 392, 100, S[s].bas - .06, bit - .06, t); ekran(q, s, t, bit); etiketler(q, s, t, bit);
  });
  ilerleme(t); damga(V.damga, W / 2, 1352, p, Math.min(S[1].bas, an(0, 'batarya')), t, 58); bataryalar(t);
  baslik(V.sonUst, V.son, 330, 104, son.bas - .06, 1e9, t); liste(t); altyazi(t); kapanis(t);
}
window.kareCiz = kareCiz; window.hazir = 1;
