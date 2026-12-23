// Caronic 'akış' teması: tek kesintisiz çekim. Her kare yalnız zamanın fonksiyonudur (ciz(t)); veri window.kur(veri) ile gelir.
import * as T from 'three';
import {W, H, INCE, sahne, kam, cek, studyo} from './isleme.js';
import {arabaKur, kesit, kesit2, isin, MAT, SERBEST} from './araba.js';
import {govdeKur} from './govde.js';
import {fotoKur} from './foto.js';
import {PARCALAR, YER, VURGU, KIVILCIM, M} from './parcalar.js';
import {motorTakimi, cevreKur, ODAK} from './motor.js';
import {elektrikTakimi, E_ARIZA} from './elektrik.js';
import {ARIZA} from './ariza.js';
import {gizle} from './etki.js';

const SOL = 76, SAG = W - 76, PI = Math.PI, sin = Math.sin, cos = Math.cos;
// risk: zemin sorunun risk rengidir · mavi: zemin hep mavi, risk rengi yalnız etikette, cetvelde ve arızalı yerde
const PALET = {
  risk: {murekkep: '#1d0f0a', zemin: {acik: '#ebe5da', yüksek: '#ff5b37', orta: '#f6bb22', düşük: '#5fcb93'}, vurgu: {yüksek: '#ffe23d', orta: '#ff3a14', düşük: '#ff3a14'}, golge: ['#2a0f05', .3], tarama: '#ff6a35', arac: '#ff4a1c'},
  mavi: {murekkep: '#ffffff', zemin: {acik: '#1c5cf5', sira: ['#0f3fc4', '#1a6fe8', '#0b2f9c', '#1583e6']}, vurgu: {yüksek: '#ff5a3c', orta: '#ffc52e', düşük: '#5fe3a6'}, golge: ['#020a2e', .42], tarama: '#ffffff', arac: '#f4f6fb', su: '#bfeaff', etiket: 1},
};
let R = PALET.risk, MUREKKEP = R.murekkep;
const sik = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), kar = (a, b, u) => a + (b - a) * u, cikis = x => 1 - Math.pow(1 - sik(x), 4);
const bezye = (x1, y1, x2, y2) => x => { if (x <= 0) return 0; if (x >= 1) return 1; let a = 0, b = 1, t = x; for (let i = 0; i < 22; i++) { t = (a + b) / 2; const q = 3 * (1 - t) * (1 - t) * t * x1 + 3 * (1 - t) * t * t * x2 + t * t * t; q < x ? a = t : b = t; } return 3 * (1 - t) * (1 - t) * t * y1 + 3 * (1 - t) * t * t * y2 + t * t * t; };
const akis = bezye(.62, 0, .12, 1), yum = bezye(.45, 0, .3, 1), kapan = bezye(.7, 0, .84, .3);   // akis: hızlı kalkış, uzun yumuşak duruş · kapan: mıknatıs gibi hızlanarak oturur
const tumsek = (t, a, b) => { const u = sik((t - a) / (b - a)); return Math.pow(sin(PI * u), 2); }, yay = (x, k, w) => x > 0 ? Math.exp(-k * x) * sin(w * x) : 0;

const kanvas = Object.assign(document.createElement('canvas'), {width: W, height: H}), c = kanvas.getContext('2d'); document.body.append(kanvas);
sahne.environment = studyo(); sahne.environmentIntensity = .82;
const isik = new T.DirectionalLight('#fff6ea', 2.3), hedef = isik.target; isik.castShadow = true; isik.shadow.mapSize.set(1024, 1024); isik.shadow.bias = -.0028; isik.shadow.normalBias = .035; isik.shadow.radius = 3; sahne.add(isik, hedef);
const yer = new T.Mesh(new T.PlaneGeometry(80, 80), new T.ShadowMaterial({opacity: .3, color: '#2a0f05'})); yer.rotation.x = -PI / 2; yer.receiveShadow = true; sahne.add(yer);
const lekeTx = (() => { const k = Object.assign(document.createElement('canvas'), {width: 128, height: 128}), d = k.getContext('2d'), g = d.createRadialGradient(64, 64, 6, 64, 64, 64); [[0, .85], [.45, .6], [.75, .2], [1, 0]].forEach(([u, a]) => g.addColorStop(u, `rgba(36,14,6,${a})`)); d.fillStyle = g; d.fillRect(0, 0, 128, 128); const t = new T.CanvasTexture(k); t.colorSpace = T.SRGBColorSpace; return t; })();
const leke = new T.Mesh(new T.PlaneGeometry(2.7, 5.5), new T.MeshBasicMaterial({map: lekeTx, transparent: true, depthWrite: false})); leke.rotation.x = -PI / 2; sahne.add(leke);
const halo = [-1, 1].map(() => { const k = Object.assign(document.createElement('canvas'), {width: 256, height: 256}), d = k.getContext('2d'), g = d.createRadialGradient(128, 128, 0, 128, 128, 128); [[0, 1], [.12, .8], [.35, .22], [1, 0]].forEach(([u, a]) => g.addColorStop(u, `rgba(255,248,232,${a})`)); d.fillStyle = g; d.fillRect(0, 0, 256, 256); const h = new T.Sprite(new T.SpriteMaterial({map: new T.CanvasTexture(k), transparent: true, depthTest: false, depthWrite: false})); h.renderOrder = 9; sahne.add(h); return h; });

let FILM = null;   // kareler Blender'dan geldiyse: {iz: kare başına ekran noktaları, resim: o anki kare}; bu sayfa yalnız zemini ve yazıyı koyar
let F = null;   // gerçek fotoğraf varsa giriş ve kapanışta o görünür
const ICERI = ['taban', 'motor', 'koltuk', 'gosterge'];
let veri, P, A, n, SAY = 0, anahtar = [], parca = [], logo, igneler = [], INIS = 1.6, SN;
const montajSon = ad => veri.montaj.bas + veri.montaj.sira[ad] * veri.montaj.yay + veri.montaj.sure;

// ---------------------------------------------------------------- kamera
/** Anahtar pozlar art arda karışır; her poz kendi içinde yavaşça süzülür, kamera hiç donmaz. */
function kamera(t) {
  let q = null; for (const k of anahtar) { const u = k.s ? k.e((t - k.t + k.s) / k.s) : 1; if (u <= 0) break; const x = t - k.t, p = {az: k.az + (k.daz ?? 0) * x, el: k.el + (k.del ?? 0) * x, d: k.d * (1 + (k.dd ?? 0) * x), h: k.h, oy: k.oy, f: k.f ?? 27}; if (!q) { q = p; continue; }
    const b = Math.pow(sin(PI * sik((t - k.t + k.s) / k.s)), 2); q = {az: kar(q.az, p.az, u), el: kar(q.el, p.el, u) + (k.yay ?? 0) * b, d: kar(q.d, p.d, u) + (k.ac ?? 0) * b, h: q.h.map((v, i) => kar(v, p.h[i], u)), oy: kar(q.oy, p.oy, u), f: kar(q.f, p.f, u) + (k.gen ?? 0) * b}; }
  return q;
}
const kamKonum = q => [q.h[0] + q.d * sin(q.az) * cos(q.el), q.h[1] + q.d * sin(q.el), q.h[2] + q.d * cos(q.az) * cos(q.el)];
function kamKur(t) {
  const q = kamera(t), z = kamera(t + .02), o = kamera(t - .02), don = sik((z.az - o.az) / .04 * -.035, -.09, .09), el = [sin(t * 1.3) + sin(t * 2.9 + 1), sin(t * 1.7 + 2) + sin(t * 3.3)];
  const vur = veri ? .02 * yay(t - INIS, 9, 60) : 0; kam.fov = q.f; const k = kamKonum(q); kam.position.set(k[0] + el[0] * .006, k[1] + el[1] * .005 + vur, k[2]); kam.up.set(sin(don), cos(don), 0); const s = new T.Vector3(cos(q.az), 0, -sin(q.az)).multiplyScalar(sin(don)); kam.up.set(s.x, cos(don), s.z); kam.lookAt(q.h[0], q.h[1] + vur, q.h[2]); kam.aspect = W / H; kam.updateProjectionMatrix(); return q;
}

// ---------------------------------------------------------------- motor takımı: arızalar arabadaki gerçek yerinde canlanır
let TK = null;   // {mt: motor ya da elektrikli takım, cv: çevresi, sal: sarsıntı grubu, ev}
/** data/video'daki parça adı → sahne ve seçenekleri */
const SAHNE = {zincir: ['zincir', {kirik: 1}], zinciruzama: ['zincir', {uzama: 1}], pul: ['enjektorpul'], hortum: ['basinchortum'], vitesisi: ['vites', {isi: 1}], sarj: ['soket'], aku: ['aku12', {kopma: 1}], emotor: ['emotor', {duzelir: 1}]};
function takimKur(g) {
  const k = g.takim; if (k.soket) { A.kok.updateMatrixWorld(true); const [x, y, z, yn] = k.soket, r = new T.Raycaster(new T.Vector3(3 * yn, y, z), new T.Vector3(-yn, 0, 0)), v = r.intersectObjects(Object.values(A.katman).flatMap(q => q.kati ?? []), false)[0]; if (v) k.soket[0] = v.point.x + .012 * yn; } const a = {on: g.aks.on, arka: g.aks.arka, y: g.aks.y, iz: g.aks.iz, burun: k.burun}, kt = A.katman.motor, sal = new T.Group(), ev = k.elektrik, mt = ev ? elektrikTakimi({...a, tahrik: ev, soket: k.soket, gogus: k.gogus}) : motorTakimi(k), y = ev ? [0, 0, 0] : k.yer ?? [-.13, a.y, a.on + .13];
  kt.ic = kt.pivot.children[0]; kt.ic.clear(); kt.kati = []; kt.isin = null; kt.motor = {don() {}}; kt.merkez.set(...y); kt.ic.position.copy(kt.merkez).negate(); kt.pivot.position.copy(kt.merkez); kt.pivot.rotation.set(0, 0, 0); sal.position.set(...y); sal.add(mt.kok); kt.ic.add(sal); TK = {mt, sal, ev, y}; A.kok.updateMatrixWorld(true);
  if (!ev) { const u = mt.dunya(...mt.egzozUc), b = k.yon === 'boyuna'; TK.cv = cevreKur({...a, egz: [u.x, u.y - A.yuk, u.z], ...(b ? {tahrik: a.arka, dif: [0, a.y, a.arka], kardan: [y[2] - .9, a.arka]} : {dif: mt.dunya(.38, -.07, k.egzoz === 'on' ? .13 : -.13).toArray()})}); A.katman.sasi.ic.add(TK.cv.kok); }
}
/** Sahnenin kamera ve odak noktalarını araba eksenine çevirir. */
function sahneKur(p) {
  const [ad, ek] = SAHNE[p.parca] ?? (p.parca === 'pompa' && TK.mt.a?.elektrikliPompa ? ['devirdaim'] : [p.parca]), S = (TK.ev ? E_ARIZA : ARIZA)[ad]; if (!S) return null; const y = S.yer ? S.yer(TK.mt) : S, a = TK.mt.a ?? {}, az = q => TK.ev ? q : a.yon === 'boyuna' ? q + PI / 2 : a.egzoz === 'on' ? PI - q : q, d = h => TK.mt.dunya(...h).toArray(), fx = new T.Group(); TK.mt.kok.add(fx);
  return {ad: S.ad, r: y.r, sol: y.sol ?? 1, odak: d(y.odak), kam: y.kam.map(q => ({...q, az: az(q.az), h: d(q.h ?? y.odak)})), fx, ek: {...ek, ...p.ek}, oyna: S.kur(fx, TK.mt)};
}
function takimDurum(t, son) {
  const {mt, cv, sal, y} = TK, ph = t * 5; sal.position.set(...y); sal.rotation.set(0, 0, 0); if (!TK.ev) sal.position.y += .0006 * sin(t * 61); mt.sifirla(ph); cv?.sifirla(); if (!TK.ev) { mt.don(ph, {t}); cv.fan.rotation.z = -t * 4; }
  const on = yum((t - P[1].bas - .1) / .9) * (1 - yum((t - son.bas + .5) / .8)); let et = null; parca.forEach((k, j) => { if (!k?.s) return; gizle(k.s.fx); if (t > P[j].bas - .02 && t <= P[j].son) et = [k, P[j]]; });
  const aku = et?.[0].ad === 'aku'; (cv ?? mt).sil(cv ? ['radyator', 'fan', 'intercooler', 'aku', 'suspOn'] : ['radyator', mt.tz > 0 ? 'suspOn' : 'suspArka'], [0, -1, 0], on); isin.uniforms.odK.value.w = 0; ODAK.guc.value = 0; TK.etkin = et; if (!et) return;
  const [k, p] = et, S = k.s, kp = yum((t - p.son + .55) / .53), x = t - p.bas, f0 = t - k.ariza, g0 = t - p.c2 - .1, f = f0 > 0 ? f0 * (1 - kp) : f0, g = g0 > 0 ? g0 * (1 - kp) : g0, u = yum((x - .08) / 1.2) * (1 - kp), renk = k.renk ??= new T.Color(p.risk === 'Düşük' ? R.vurgu.orta : p.vurgu); if (TK.ev && !aku && k.ad !== 'aku12') mt.sil(['aku12', 'kutup', 'artiKablo', 'eksiKablo'], [0, -1, 0], u);
  S.oyna({t: x, u, f, g, v: (b = 0, w = .35) => yum((f - b) / w), v2: (b = 0, w = .35) => yum((g - b) / w), ph, renk, mt, ...S.ek, don: o => mt.don(ph, {t, ...o}), salla: (a, q) => { sal.position.x += a * sin(q * 47); sal.position.y += a * .8 * sin(q * 53 + 1); }, yat: (a, b) => { sal.rotation.x += a; sal.position.z += b; }});
  ODAK.yer.value.set(...S.odak); ODAK.r0.value = S.r * 1.05; ODAK.r1.value = S.r * 2.7; ODAK.guc.value = .92 * u; isin.uniforms.odY.value.set(...S.odak); isin.uniforms.odK.value.set(S.r * 1.2, S.r * 3.4, 1, S.sol * yum(x / .8) * (1 - kp));
}

// ---------------------------------------------------------------- sahne durumu
function katmanAcik(ad, t) {   // 1 = havada, 0 = yerinde
  const M = veri.montaj, b = M.bas + M.sira[ad] * M.yay, a = 1 - kapan((t - b) / M.sure), x = t - b - M.sure; let e = a * kar(.5, 1.08, cikis((t + .03) / .75)) + (x > 0 ? .016 * Math.exp(-13 * x) * Math.abs(sin(26 * x)) : 0);
  if ((F && t > INIS + .5) || (TK && t < SN - .6)) return e; const g = M.sira[ad] * .16; for (let i = 1; i < n; i++) { const p = P[i], s = p.tur === 'son' ? .34 : i === 1 ? .3 : .13, t0 = p.bas - .5 + g, w = p.tur === 'son' ? 1.25 : 1.15; e += s * tumsek(t, t0, t0 + w); } return e;
}
function durum(t) {
  const M = veri.montaj, son = P[n - 1], kal = veri.toplam - 1.5, x = Math.max(0, t - kal), z = 5.2 * x * x + (x > 0 ? 1.4 * x * x * x : 0); A.kok.position.z = z;
  // gövde süspansiyon üstünde: her oturan katman bir vuruş, kalkışta kıç çöker
  let cok = 0, yat = 0; for (const [ad, s] of Object.entries(M.sira)) { const v = t - (M.bas + s * M.yay + M.sure), a = ad === 'tavan' ? .055 : ad === 'teker' ? 0 : .012; cok -= a * yay(v, 5.2, 15); if (ad === 'kaput') yat += .012 * yay(v, 5, 13); if (ad === 'arka') yat -= .012 * yay(v, 5, 13); }
  cok -= .03 * yay(t - son.bas - 1.0, 5, 14); if (x > 0) yat -= .034 * (1 - Math.exp(-x * 9)) * Math.exp(-x * .5); A.govde.position.y = cok + A.yuk; A.govde.rotation.x = yat; yer.position.y = A.zemin; leke.position.set(0, A.zemin + .004, z);
  for (const [ad, k] of Object.entries(A.katman)) { const e = katmanAcik(ad, t) * .86, w = 1 + .25 * sin(t * 1.1 + k.tekrar); k.pivot.position.copy(k.merkez).addScaledVector(k.yon, e); k.pivot.rotation.set(k.don.x * e * w, k.don.y * e * w, k.don.z * e * w); }
  for (const w of A.teker) { const e = katmanAcik('teker', t), y = w.sol ? 1 : -1; w.dg.position.set(w.m.x + y * .34 * e, w.m.y + .06 * e, w.m.z + (w.on ? .12 : -.12) * e); const ay = {lastik: .42, jant: .2, disk: .02, kaliper: -.08}; for (const [b, l] of Object.entries(w.bolum)) l.forEach(a => { a.position.x = y * ay[b] * e; }); w.don.rotation.x = z / w.r + e * 1.2; w.eksen.rotation.y = w.on ? .3 * yum((t - INIS + .1) / .9) * (1 - yum((t - P[1].bas) / .8)) - .34 * yum((t - son.bas - .9) / 1) * (1 - yum((t - kal + .2) / .9)) : 0; }
  A.katman.motor.motor.don(t * 3); if (TK) takimDurum(t, son);
  // tarama: gövde önden arkaya saydamlaşır, sonda geri dolar
  const on = F ? .5 : 0, S = t < son.bas - .3 ? kar(3.3, -3.2, (F ? x => 1 - Math.pow(1 - sik(x), 2) : yum)((t - P[1].bas + .28 + on) / (F ? .8 : 1.05))) : kar(-3.2, 3.3, yum((t - son.bas + .1) / 1.1)), ghost = S < -3.1; kesit.constant = (S > 3.2 ? 99 : S) + z; isin.uniforms.sinir.value = S > 3.2 ? 999 : S + z; isin.uniforms.renk.value.set('#fff').lerp(new T.Color(R.tarama), Math.max(1 - yum((t - P[1].bas + .3) / .5), yum((t - son.bas + .4) / .35))); const dolu = sik((S + 3.2) / 6.5);
  leke.material.opacity = .78 * dolu * (1 - .8 * katmanAcik('sasi', t)); leke.visible = dolu > .01;
  let acik = 0; if (F) { F.g.visible = S > -3.15; F.ortak.sinir.value = S > 3.2 ? 99 : S + z; F.ortak.cizgi.value.set(R.tarama); F.g.position.set(0, A.govde.position.y - A.yuk, z); F.ic.rotation.x = yat * .6; F.ic.rotation.z = -yat * Math.sign(F.az) * .8;
    F.ortak.serit.value = Math.max(kar(-.4, 1.9, sik((t - INIS - .5) / 1.5)) * (t < P[1].bas ? 1 : 0), kar(-.4, 1.9, sik((t - son.bas - 2.2) / 1.6)) * (t > son.bas ? 1 : 0)) || -9; const en = F.kur(t, ad => katmanAcik(ad, t)); acik = en > .03 && S > 3.2 ? 1 : 0; kesit.constant = acik ? 99 : -99; }
  // far: iniş anında iki kez yanar, sonda selam verir
  const f = (a, b) => t > a && t < b ? 1 : 0, yan = Math.max(f(INIS + .2, INIS + .3), f(INIS + .42, INIS + .56), Math.exp(-Math.max(0, t - INIS - .56) * 2.2) * f(INIS + .56, P[1].bas), f(son.bas + 1.5, son.bas + 1.6), f(son.bas + 1.74, kal - .3) * Math.exp(-(t - son.bas - 1.74) * 1.6), f(kal - .35, 99)); let farGuc = yan;
  let etkin = [], sonra = null; for (const k of parca) if (k?.catlak) k.catlak.visible = false; parca.forEach((k, j) => { if (!k) return; const p = P[j], a = akis((t - p.bas + .18) / .8), z2 = 1 - yum((t - p.son + .2) / .5), g = a * z2, gor = g > .012 && t > p.bas - .2; const fz = t - k.ariza; if (k.dis) { k.dis.visible = gor; if (gor) { const vr = new T.Color(p.vurgu), vk = yum(fz / .35); KIVILCIM.color.copy(vr); VURGU.color.set('#cfd0d0').lerp(vr, vk); VURGU.metalness = .9 * (1 - vk); VURGU.emissive.copy(vr); VURGU.emissiveIntensity = vk * (.45 + .3 * sin(fz * 7)); k.dis.scale.setScalar(k.s * kar(.3, 1, a) * z2); k.dis.rotation.set(0, k.ry + (1 - a) * -1.5, (1 - a) * .3); k.dis.position.set(k.k[0], k.k[1] + (1 - a) * .1, k.k[2]); k.o.oynat(t - p.bas, fz); } }
    if (gor && k.y.katman) { etkin = k.y.katman; const ac1 = yum((t - p.bas + .3) / .95) * (1 - yum((t - p.son + .35) / .7)); kesit2.constant = kar(-2.9, 2.9, ac1); const kt = A.katman[k.y.ag]; if (k.y.ag === 'kapiL' && k.ad === 'kapi') { const ac = .62 * yum((t - p.bas - .5) / 1) + (fz > 0 ? .1 * Math.abs(sin(fz * 5)) * Math.exp(-(fz % 1.6) * 1.5) : 0); kt.pivot.rotation.y += ac * z2 * .8; kt.pivot.position.x += .34 * ac * z2; kt.pivot.position.z -= .1 * ac * z2; }
      if (k.ad === 'boya') { const s = .5 + .5 * sin((t - p.bas) * .9); k.renk ??= A.SERBEST.boya.clone(); k.renk.color.set('#ff4a1c').lerp(new T.Color('#ffb08a'), yum(fz / .8) * (.6 + .25 * s)); sonra = () => kt.kati.forEach(a => { if (a.userData.m === 'boya') a.material = k.renk; }); kt.pivot.position.x += .16 * yum((t - p.bas - .4) / .9) * z2; }
      if (k.ad === 'tavan') { kt.pivot.position.y += .3 * yum((t - p.bas - .3) / 1) * z2; kt.pivot.rotation.z += fz > 0 ? .02 * sin(fz * 30) * Math.exp(-fz * 2) : 0; k.catlak.visible = true; k.catlak.children.forEach(m => { m.visible = fz > m.userData.sira; }); VURGU.color.set('#fff'); VURGU.emissive.set('#fff'); VURGU.emissiveIntensity = .8; }
      if (k.ad === 'far') farGuc = Math.max(farGuc, fz < 0 ? a : (Math.sin(fz * 23) * sin(fz * 5.1) > .35 ? .08 : .5 + .2 * sin(fz * 3))) * z2; } });
  A.SERBEST.mat.color.set(etkin.includes('taban') ? '#b9ad9d' : '#4a443f'); A.vurgula(etkin); sonra?.(); if (A.toplu) { let ac = 0; for (const [ad, k] of Object.entries(A.katman)) if (ad !== 'motor') ac = Math.max(ac, Math.abs(katmanAcik(ad, t))); A.toplu(ac < .003 && !etkin.some(ad => !ICERI.includes(ad)), S); if (etkin.some(ad => !ICERI.includes(ad))) for (const ad of etkin) A.katman[ad].kati.forEach(a => { a.visible = true; }); } if (F) { for (const kt of Object.values(A.katman)) { const gor = etkin.includes(kt.ad) || (acik && ICERI.includes(kt.ad)); kt.kati.forEach(a => { a.visible = gor; }); if (kt.motor) kt.pivot.visible = gor; } for (const w of A.teker) for (const l of Object.values(w.bolum)) l.forEach(a => { if (a.material !== isin) a.visible = false; }); } if (A.isikli) for (const i of A.isikli) { i.farG.value = .35 + 5 * farGuc; i.stopG.value = .5 + 1.6 * sik((t - INIS) * 4) * Math.exp(-Math.max(0, t - INIS) * 1.2); } MAT.far.emissiveIntensity = A.SERBEST.far.emissiveIntensity = .5 + 9 * farGuc; const kp = A.katman.kaput; halo.forEach((h, i) => { h.visible = farGuc > .02 && (S > 2.4 || etkin.includes('kaput')); h.position.set(...(veri.govde ? [(i ? 1 : -1) * veri.govde.far[0], veri.govde.far[1], veri.govde.far[2]] : [(i ? 1 : -1) * .7, .66, 2.24])).add(new T.Vector3(0, A.govde.position.y, z)).addScaledVector(kp.yon, 0); if (F?.far[i] && S > 2.4) { F.g.updateMatrixWorld(true); h.position.copy(F.ic.localToWorld(F.far[i].clone())); } h.scale.setScalar(.5 + 1.1 * farGuc); h.material.opacity = farGuc; });
  // ışık arabaya, saydamken parçaya odaklanır (gölge haritası oraya sıkışır)
  const q = kamKur(t), dar = ghost, m = dar ? q.h : [0, .9, z]; if (TK) { const gz = yum((-S - .5) / 2.6), a = q.az + .62; isin.uniforms.odK.value.z = q.d; isik.position.set(m[0] + kar(2.4, 3.4 * sin(a), gz), m[1] + 7, m[2] + kar(3.2, 3.4 * cos(a), gz)); } hedef.position.set(...m); if (!TK) isik.position.set(m[0] + 2.4, m[1] + 7, m[2] + 3.2); const g = dar ? (TK ? sik(q.d * .42, .62, 4.4) : 1.7) : 4.4; if (TK) { isik.shadow.normalBias = g * .0085; isik.shadow.bias = -.00035 * g; } const sc = isik.shadow.camera; if (sc.right !== g) { Object.assign(sc, {left: -g, right: g, top: g, bottom: -g}); sc.updateProjectionMatrix(); }
  sahne.environmentRotation.y = q.az * .55 + 1.15 * yum((t - INIS) / 2.6) + .1 * t; const macro = ghost ? 1 : 0; if (TK) return {oy: q.oy, odakUzak: q.d, aciklik: sik(q.d * .0042, .003, .022), kapanma: sik(q.d * .02, .028, .16)}; return {oy: q.oy, odakUzak: q.d, aciklik: kar(.02, .026, macro)};
}
/** İğneler üst üste binmesin: soldan sağa en az 130 px aralık. */
function igneYer(g) { const l = igneler.map(k => ({k, p: iz(k.v)})).sort((a, b) => a.p[0] - b.p[0]); for (let r = 0; r < 6; r++) for (let i = 1; i < l.length; i++) { const f = 130 - (l[i].p[0] - l[i - 1].p[0]); if (f > 0) { l[i].p[0] += f / 2; l[i - 1].p[0] -= f / 2; } } const tas = Math.max(0, l.at(-1).p[0] - (W - 90)) - Math.max(0, 90 - l[0].p[0]); for (const o of l) o.p[0] -= tas; return l.find(x => x.k === g).p; }
const iz = (v, q) => { if (typeof v === 'string') return FILM.iz[FILM.i][v]; const p = v.clone().project(kam); return [(p.x * .5 + .5) * W, (-p.y * .5 + .5) * H]; };
function ekran(t, v) { const o = durum(t); kam.setViewOffset(W, H, 0, o.oy, W, H); kam.updateMatrixWorld(); return iz(v); }
/** Perde süresinde ekranda en çok kayan nokta kaç piksel gidiyor: alt kare sayısı buna göre seçilir. */
function ornek(t, perde) {
  const nok = () => { const l = []; A.kok.updateMatrixWorld(true); for (const k of Object.values(A.katman)) l.push(k.pivot.getWorldPosition(new T.Vector3())); for (const w of A.teker) l.push(w.dg.getWorldPosition(new T.Vector3())); if (F && F.g.visible) for (const k of F.parca) l.push(k.pv.getWorldPosition(new T.Vector3())); parca.forEach((k, j) => { if (k?.s && TK.etkin?.[0] === k) for (const o of [[0, 0, 0], [.12, 0, 0], [0, .12, 0], [0, 0, .12]]) l.push(new T.Vector3(...k.s.odak.map((v, i) => v + o[i]))); if (k?.dis?.visible) l.push(new T.Vector3(...k.k), new T.Vector3(k.k[0], k.k[1] + .4, k.k[2])); }); return l; };
  const al = u => { const o = durum(u); kam.setViewOffset(W, H, 0, o.oy, W, H); kam.updateMatrixWorld(); return nok().map(v => iz(v)); }, a = al(t - perde / 2), b = al(t + perde / 2); let m = 0; a.forEach((p, i) => { const q = b[i]; if (q && p[0] > -300 && p[0] < W + 300 && p[1] > -300 && p[1] < H + 300) m = Math.max(m, Math.hypot(p[0] - q[0], p[1] - q[1])); }); return Math.round(INCE ? sik(5 + m / 6, 5, 22) : sik(2 + m / 14, 2, 14));
}

// ---------------------------------------------------------------- yazı
const yazi = (b, k = 700, g = 100) => { c.font = `${k} ${b}px Archivo`; c.fontStretch = g >= 120 ? 'expanded' : g <= 80 ? 'condensed' : 'normal'; };
function sar(m, en) { const s = []; let a = ''; for (const k of m.split(' ')) { const d = a ? a + ' ' + k : k; if (c.measureText(d).width > en && a) { s.push(a); a = k; } else a = d; } return [...s, a]; }
function sigdir(m, en, satir, ust, alt, k, g) { for (let b = ust; b >= alt; b -= 3) { yazi(b, k, g); const s = sar(m, en); if (s.length <= satir && s.every(x => c.measureText(x).width <= en)) return {b, s}; } yazi(alt, k, g); return {b: alt, s: sar(m, en)}; }
/** Yazı bir parçanın üstüne gelirse okunsun: zemin renginde ince kontur. */
const kontur = (h, x, y, b) => { c.save(); c.lineJoin = 'round'; c.lineWidth = b * .11 + 3; c.strokeStyle = konturRenk; c.strokeText(h, x, y); c.restore(); }; let konturRenk = R.zemin.acik;
const soluk = (a, f) => { if (a <= .003) return; c.save(); c.globalAlpha *= Math.min(1, a); f(); c.restore(); };
/** Harfler satır çizgisinin altından tek tek, hafif dönerek yükselir; çıkışta hızla yukarı süpürülür. */
function harfler({b, s}, x, y, ara, k, g, t, bas, son, hiza = 'left') {
  let no = 0; s.forEach((m, i) => { yazi(b, k, g); const en = c.measureText(m).width, x0 = hiza === 'right' ? x - en : x, Y = y + i * b * ara; if (t < bas || t > son) { no += m.length; return; } c.save(); c.beginPath(); c.rect(0, Y - b * .94, W, b * 1.2); c.clip(); c.textAlign = 'left';
    const bn = no; for (const cizgi of [1, 0]) { no = bn; [...m].forEach((h, j) => { const u = (t - bas - no * .017) / .62, a = akis(u), z = kapan((t - son + .3 - no * .004) / .28); no++; if (a <= 0 || z >= 1) return; c.save(); c.translate(x0 + c.measureText(m.slice(0, j + 1)).width - c.measureText(h).width, Y + (1 - a) * b * 1.2 - z * b * 1.25); c.rotate((1 - a) * .14); cizgi ? kontur(h, 0, 0, b) : c.fillText(h, 0, 0); c.restore(); }); } c.restore(); });
}
function altyazi(p, t) {
  for (const o of p.obek) { const a = sik((t - o.bas + .06) / .08) * sik((o.son - .07 - t) / .07); if (a <= 0) continue; yazi(60, 680); const bos = c.measureText(' ').width; for (const cizgi of [1, 0]) { let x = SOL, y = 1452;
    for (const [k, b] of o.k) { const g = c.measureText(k).width; if (x + g > SAG - 40 && x > SOL) { x = SOL; y += 74; } const u = cikis((t - b + .07) / .3); if (cizgi) soluk(a, () => kontur(k, x, y - 9 * sin(PI * u), 60)); else soluk(a * kar(.42, 1, u), () => c.fillText(k, x, y - 9 * sin(PI * u))); x += g + bos; } } }
}
function cetvel(p, t, bas, son) {
  const y = 1300, z = 1 - yum((t - son + .3) / .3); if (t < bas + .5 || z <= 0) return; c.textAlign = 'left';
  soluk(z, () => { if (!p.km) { harfler({b: 50, s: [`${p.kaynak} bağımsız kaynak`]}, SOL, y + 6, 1, 800, 125, t, bas + .6, 1e9); return; }
    const en = SAG - SOL, X = k => SOL + en * k / 200000, u = akis((t - bas - .95) / 1.1), [k0, k1] = p.km, f = k => k.toLocaleString('tr-TR'); harfler({b: 50, s: [`${f(k0)}–${f(k1)} km`]}, SOL, y - 34, 1, 800, 125, t, bas + .7, 1e9);
    for (let k = 0; k <= 200000; k += 10000) { const b = (k % 50000 ? 14 : 28) * akis((t - bas - .6 - k / 200000 * .5) / .4); soluk(.5, () => c.fillRect(X(k) - 1.5, y, 3, b)); } if (u > 0) { if (R.etiket) c.fillStyle = p.vurgu; c.beginPath(); c.roundRect(X(k0), y - 2, (X(k1) - X(k0)) * u, 30, 4); c.fill(); } });
}

/** Motor seçenekleri: yan yana iki kart, adı söylendiği anda gelir. */
function kartlar(p, t, son) {
  const g = (SAG - SOL - 28) / 2, h = 236, y = 1118, z = 1 - yum((t - son + .3) / .3); p.kartlar.forEach((k, i) => { const u = t - [p.c1, p.c2][i] + .1, a = akis(u / .6) * z; if (a <= .01) return; const zip = u > 0 ? 1 + .05 * Math.exp(-6 * u) * sin(14 * u) : 1; c.save(); c.translate(SOL + i * (g + 28) + g / 2, y + h / 2 + 90 * (1 - akis(u / .6))); c.scale(a * zip, a * zip); c.fillStyle = '#fff'; c.beginPath(); c.roundRect(-g / 2, -h / 2, g, h, 30); c.fill(); c.fillStyle = '#0b2f9c'; c.textAlign = 'left';
    yazi(104, 850, 125); c.fillText(k.hacim, -g / 2 + 30, -h / 2 + 108); const en = c.measureText(k.hacim).width; yazi(46, 800, 100); c.fillText(k.guc, -g / 2 + 30 + en + 22, -h / 2 + 106); yazi(40, 700, 100); c.fillText(k.kod, -g / 2 + 32, -h / 2 + 164); yazi(34, 500, 100); c.fillText(k.yil, -g / 2 + 32, -h / 2 + 208); c.restore(); });
}

/** Parçanın arabadaki yeri: halka, ince çizgi ve adı. Kamera yaklaşınca çekilir; arıza anında halka bir kez vurur. */
function etiketCiz(k, p, t) {
  const [x, y] = iz(k.nokta ?? new T.Vector3(...k.s.odak)), a = akis((t - p.bas - .75) / .7), z = 1 - yum((t - p.c1 - .15) / .4), v = sik((t - k.ariza) / .8);
  if (a * z > .01) { const yn = x > W / 2 ? -1 : 1, r = 46 * a, L = 150 * a, ax = x + yn * r * .72, ay = y - r * .72, bx = ax + yn * L * .5, by = Math.max(600, ay - L); yazi(40, 750, 100); const en = c.measureText(k.s.ad).width, dx = sik(yn > 0 ? bx : bx - en, SOL, SAG - en); soluk(z, () => { c.lineWidth = 5; c.strokeStyle = '#fff'; c.beginPath(); c.arc(x, y, r, 0, 2 * PI); c.stroke(); c.lineWidth = 4; c.beginPath(); c.moveTo(ax, ay); c.lineTo(bx, by); c.lineTo(yn > 0 ? Math.max(bx, dx + en * a) : Math.min(bx, dx + en * (1 - a)), by); c.stroke(); soluk(yum((t - p.bas - 1.05) / .35), () => { kontur(k.s.ad, dx, by - 16, 40); c.fillText(k.s.ad, dx, by - 16); }); }); }
  if (v > 0 && v < 1) soluk((1 - v) * .9, () => { c.lineWidth = 8 * (1 - v) + 1; c.strokeStyle = p.vurgu; c.beginPath(); c.arc(x, y, 60 + 260 * cikis(v), 0, 2 * PI); c.stroke(); });
}

// ---------------------------------------------------------------- kurulum
/** Bölümün rengi ve altyazı öbekleri */
function metinKur(p) {
  p.zemin = p.tur === 'bilgi' && R.zemin.sira ? R.zemin.sira.at(-1) : p.tur !== 'sorun' ? R.zemin.acik : R.zemin.sira ? R.zemin.sira[(p.no - 1) % R.zemin.sira.length] : R.zemin[p.risk.toLowerCase()] ?? R.zemin.orta; p.vurgu = R.vurgu[p.risk?.toLowerCase()] ?? R.vurgu.orta; p.obek = []; p.cumle ??= [p.bas];
  let o = null; for (const [k, b, s] of p.kelimeler) { if (!o || o.kapat || o.n + k.length > 30) p.obek.push(o = {k: [], n: 0, bas: b}); o.k.push([k, b]); o.n += k.length + 1; o.son = s; o.kapat = /[.!?,:]$/.test(k) && o.n > 9; } p.obek.forEach((o, j) => { o.son = p.obek[j + 1]?.bas ?? p.son; });
}
/** Blender filmi: arıza anları, işaretlerin yeri ve açılışın bitişi film dosyasından gelir. */
async function filmKur(v) {
  FILM = {...await (await fetch('/film/film.json')).json(), i: 0}; INIS = FILM.inis; logo = new Image(); logo.src = v.logo; await logo.decode();
  P.forEach((p, i) => { if (p.tur !== 'sorun') return; p.c1 = p.cumle[1] ?? p.bas + 2.4; p.c2 = p.cumle[2] ?? p.c1 + (p.son - p.c1) * .52; parca[i] = {s: {ad: FILM.etiket[p.no - 1]}, nokta: `odak${p.no}`, no: p.no, ariza: FILM.ariza[p.no - 1]}; });
  igneler = parca.filter(Boolean).map(k => ({t: igneBas() + (k.no - 1) * .17, v: `igne${k.no}`, i: k.no}));
}
const igneBas = () => P[0].kelimeler.length > 3 ? P[0].kelimeler[P[0].kelimeler.length - 3][1] : P[0].son - 1.2;
window.kur = async v => {
  veri = v; R = PALET[v.renk] ?? PALET.risk; MUREKKEP = R.murekkep; konturRenk = R.zemin.acik; yer.material.color.set(R.golge[0]); yer.material.opacity = R.golge[1]; MAT.boya.color.set(R.arac); P = v.parcalar; n = P.length; SAY = P.filter(p => p.tur === 'sorun').length; SN = P[n - 1].bas; await Promise.all(['800 80px Archivo', '680 60px Archivo', '500 40px Archivo'].map(f => document.fonts.load(f, 'AğışİçöĞŞ'))); if (R.su) for (const m of [M.su, M.damla]) { m.color.set(R.su); m.opacity = Math.max(m.opacity, .82); } P.forEach(metinKur); if (v.film) return filmKur(v); A = await arabaKur('/araba.glb'); A.SERBEST.boya.color.set(R.arac); if (v.govde) await govdeKur(A, v.govde, '/govde.bin', {MAT, SERBEST, isin, kesit, kesit2}); A.yuk = 0; if (v.govde?.takim) takimKur(v.govde); sahne.add(A.kok); for (const m of Object.values(MAT)) m.clipShadows = true;
  A.yuk = 0; if (!v.govde && (v.kasa === 'suv' || v.kasa === 'van')) { A.kok.scale.set(1, 1.1, .96); A.yuk = .09; } A.zemin *= A.kok.scale.y; INIS = montajSon('tavan'); if (v.foto) { F = await fotoKur({...v.foto, az: v.foto.az * PI / 180}, A.zemin); F.az = v.foto.az * PI / 180; F.el = (v.foto.el ?? 4) * PI / 180; A.kok.add(F.g); F.g.scale.set(1 / A.kok.scale.x, 1 / A.kok.scale.y, 1 / A.kok.scale.z); } logo = new Image(); logo.src = v.logo; await logo.decode();
  anahtar = [{t: 0, az: 1.12, el: .3, d: 21.5, h: [0, 1.95, .1], oy: -90, daz: -.12, dd: -.012}, {t: INIS + .75, s: 2, e: akis, az: .7, el: .075, d: 13.7, h: [0, .52, .1], oy: -72, daz: -.1, dd: -.016, gen: 5}, {t: Math.max(INIS + 2.3, P[0].son - 1.05), s: 1.75, e: yum, az: -.52, el: .15, d: 13.3, h: [0, .52, .1], oy: -72, daz: -.12, dd: -.02, ac: -.9, gen: 3}];
  if (A.cizim) { anahtar[1].d = 15; anahtar[2].d = 14.7; for (const k of anahtar.slice(1)) k.h = [0, .68, .1]; }
  if (F) { const a = F.az, y = Math.sign(a) || 1; anahtar = [{t: 0, az: a + .2 * y, el: F.el + .16, d: 21.5, h: [0, 1.95, .1], oy: -90, daz: -.05 * y, dd: -.012}, {t: INIS + .75, s: 2, e: akis, az: a + .13 * y, el: F.el + .01, d: 14.2, h: [0, .62, .1], oy: -72, daz: -.05 * y, dd: -.018, gen: 5}, {t: Math.max(INIS + 2.3, P[0].son - 1.05), s: 1.75, e: yum, az: a - .15 * y, el: F.el + .03, d: 13.5, h: [0, .62, .1], oy: -72, daz: -.03 * y, dd: -.02, ac: -.9, gen: 3}]; }
  P.forEach((p, i) => {
    if (p.tur === 'son' && F) { const a = F.az, y = Math.sign(a) || 1; anahtar.push({t: p.bas + 1.15, s: 1.65, e: akis, az: a + .15 * y, el: F.el + .03, d: 16.8, h: [0, .5, 0], oy: -40, daz: -.03 * y, ac: 2.5, gen: 6}); if (p.cumle[1]) anahtar.push({t: p.cumle[1] + 1.2, s: 1.8, e: yum, az: a - .1 * y, el: F.el, d: 15.9, h: [0, .5, 0], oy: -40, daz: -.02 * y, gen: 2}); return; } if (p.tur === 'son') { const on = TK ? Math.round(((anahtar.at(-1)?.az ?? 1) - 1.02) / (2 * PI)) * 2 * PI : 0; anahtar.push({t: p.bas + 1.15, s: 1.65, e: akis, az: 1.02 + on, el: .1, d: 16.8, h: [0, .5, 0], oy: -40, daz: -.035, ac: 2.5, gen: 6}); if (p.cumle[1]) anahtar.push({t: p.cumle[1] + 1.2, s: 1.8, e: yum, az: .66 + on, el: .07, d: 15.9, h: [0, .5, 0], oy: -40, daz: -.03, gen: 2}); if (A.cizim) for (const k of anahtar) if (k.t > p.bas) { k.d *= 1.2; k.h = [0, .8, 0]; } return; } if (p.tur !== 'sorun' && p.tur !== 'bilgi') return;
    if (TK) { const s = sahneKur(p); if (s) { const c1 = p.cumle[1] ?? p.bas + 2.4, c2 = p.cumle[2] ?? c1 + (p.son - c1) * .52, yn = i % 2 ? 1 : -1, [ka, kb, kc] = s.kam, k = {s, ad: SAHNE[p.parca] ? p.parca : p.parca, k: s.odak, y: {}, no: p.no, ariza: p.tur === 'bilgi' ? 1e9 : c1 + .15}; p.c1 = c1; p.c2 = c2; parca[i] = k; const yakin = (a, b) => { let q = a; const o = anahtar.at(-1)?.az ?? b; while (q - o > PI) q -= 2 * PI; while (o - q > PI) q += 2 * PI; return q; };
      anahtar.push({t: p.bas + 1.0, s: 1.6, e: akis, ...ka, az: yakin(ka.az), oy: 14, daz: .035 * yn, dd: -.012, ac: i === 1 ? 0 : .9, yay: .08, gen: 4}); anahtar.push({t: c1 + .7, s: 1.25, e: akis, ...kb, az: yakin(kb.az), oy: 58, daz: .045 * yn, dd: -.012, gen: 1}); if (p.son - c2 > 1.5) anahtar.push({t: c2 + .95, s: 1.35, e: akis, ...kc, az: yakin(kc.az), oy: 62, daz: -.03 * yn, dd: -.008, gen: 2}); return; } }
    const dar = A.cizim && p.parca === 'su', y = dar ? {...YER.su, k: [0, .38, -.1]} : YER[p.parca] ?? YER.motor, ad = YER[p.parca] ? p.parca : 'motor', k = {y, ad, ry: y.ry ?? 0}; let h;
    if (!y.ag) { let q = PARCALAR[ad](), s = 1; if (dar) q.g.scale.set(1, 1, .72); q.oynat(0, -5); const kutu = govdeKutusu(q.g), b = kutu.getSize(new T.Vector3()), m = q.sabit ? new T.Vector3() : kutu.getCenter(new T.Vector3()); if (!q.sabit) { s = Math.min((q.boy ?? .78) / b.y, (y.en ?? 1.02) / b.x); if (q.kay) q = PARCALAR[ad]({alt: (A.zemin + .012 - y.k[1]) / s + m.y}); } k.o = q; k.s = s; k.k = y.k; k.dis = new T.Group(); const ic = new T.Group(); ic.add(q.g); ic.position.copy(m).negate(); k.dis.add(ic); k.dis.visible = false; sahne.add(k.dis); h = [y.k[0], y.k[1] - (q.kay ?? y.kay ?? 0), y.k[2]]; const od = new T.Vector3(...(q.odak ?? [0, 0, 0])).sub(m).multiplyScalar(s).applyEuler(new T.Euler(0, k.ry, 0)); k.odak = [y.k[0] + od.x, y.k[1] + od.y, y.k[2] + od.z]; }
    else { h = A.katman[y.ag].merkez.toArray(); h[1] = h[1] * A.kok.scale.y; k.k = h; k.odak = h; if (ad === 'tavan') k.catlak = catlakKur(); }
    const c1 = p.cumle[1] ?? p.bas + 2.4, c2 = p.cumle[2] ?? c1 + (p.son - c1) * .52, yn = i % 2 ? 1 : -1; k.ariza = p.tur === 'bilgi' ? 1e9 : c1 + .15; if (k.o?.zaman) k.o.zaman = [c1 - p.bas, c2 - p.bas]; k.no = p.no; p.c1 = c1; p.c2 = c2; parca[i] = k;
    anahtar.push({t: p.bas + .85, s: 1.45, e: akis, az: y.az, el: y.el, d: y.d, h, oy: 70, daz: .05 * yn, dd: -.012, ac: i === 1 ? 0 : 1.7, yay: .1, gen: 7},
      {t: c1 + .75, s: 1.05, e: akis, az: y.az + .42 * yn, el: y.el + .05, d: y.d * (y.yakin ?? .74), h: h.map((v, j) => kar(v, k.odak[j], .75)), oy: 30, daz: .06 * yn, dd: -.018, gen: 2}); if (p.son - c2 > 2) anahtar.push({t: c2 + .95, s: 1.3, e: akis, az: y.az - .3 * yn, el: y.el + .12, d: y.d * .98, h, oy: 60, daz: -.05 * yn, dd: -.01, gen: 3});
  });
  // kanca sonunda sorunların yeri arabanın üstünde işaretlenir
  const say = igneBas(); igneler = parca.map(k => k?.no && {t: say + (k.no - 1) * .17, v: k.s ? new T.Vector3(...k.k) : new T.Vector3(k.k[0] + (k.y.ag ? .2 : .25), Math.max(.55, k.k[1]) * A.kok.scale.y + .12, k.k[2]), i: k.no}).filter(Boolean);
};
/** Cam tavanda köşeden yürüyen çatlak: noktalar camın yüzeyine ışınla oturtulur. */
function catlakKur() {
  const kt = A.katman.tavan, r = new T.Raycaster(), g = new T.Group(), y = (x, z) => { r.set(new T.Vector3(x, 9, z), new T.Vector3(0, -1, 0)); A.kok.updateMatrixWorld(true); const v = r.intersectObjects(kt.kati)[0]; return v ? kt.ic.worldToLocal(v.point.clone()).y + .006 : null; }, b = kt.kutu, X = u => kar(b.min.x, b.max.x, u), Z = u => kar(b.min.z, b.max.z, u);
  const yollar = [[[.93, .9], [.8, .74], [.74, .6], [.58, .52], [.46, .36], [.3, .3], [.16, .14]], [[.74, .6], [.84, .46], [.8, .3], [.88, .16]], [[.58, .52], [.42, .62], [.3, .6], [.12, .72]], [[.8, .74], [.62, .8], [.5, .9]]];
  yollar.forEach((l, i) => { for (let j = 1; j < l.length; j++) { const a = l[j - 1], q = l[j], n = 6, p = []; for (let k = 0; k <= n; k++) { const x = X(kar(a[0], q[0], k / n)), z = Z(kar(a[1], q[1], k / n)), h = y(x, z); if (h !== null) p.push(new T.Vector3(x, h, z)); } if (p.length < 2) continue; const m = new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(p), 8, .0085 - i * .0012, 5), VURGU); m.userData.sira = (i ? .3 + i * .12 : 0) + j * .12; g.add(m); } }); kt.ic.add(g); return g;
}
/** Parçanın kutusu; damla ve kıvılcım sayılmaz. */
function govdeKutusu(g) { const k = new T.Box3(); g.updateMatrixWorld(true); const gez = o => { if (o.userData.sayma) return; if (o.isMesh) k.expandByObject(o, true); o.children.forEach(gez); }; g.children.forEach(gez); return k; }

// ---------------------------------------------------------------- kare
function zeminCiz(t) {   // yeni renk, sıradaki arızanın bulunduğu noktadan daire olarak açılır
  const boya = (r, x, y) => { const g = c.createRadialGradient(x, y, 60, x, y, 1250), a = new T.Color(r); g.addColorStop(0, '#' + a.clone().lerp(new T.Color('#fff'), .1).getHexString()); g.addColorStop(.55, r); g.addColorStop(1, '#' + a.clone().multiplyScalar(.93).getHexString()); return g; }; let i = P.findIndex(p => t < p.son - .3); if (i < 0) i = n - 1; c.fillStyle = boya(P[i].zemin, W / 2, 900); c.fillRect(0, 0, W, H);
  const s = P[i + 1]; const o = P[i]; const u = i ? akis((t - (P[i - 1].son - .3)) / 1.0) : 1; if (i && u < 1) { c.fillStyle = boya(P[i - 1].zemin, W / 2, 900); c.fillRect(0, 0, W, H); const k = parca[i], [x, y] = k ? iz(k.nokta ?? new T.Vector3(...k.k)) : [W / 2, 1000]; c.fillStyle = boya(P[i].zemin, W / 2, 900); c.beginPath(); c.arc(sik(x, 0, W), sik(y, 300, 1500), 2100 * u, 0, 2 * PI); c.fill(); }
}
window.ciz = (t, ince = 1) => {
  let resim = FILM?.resim; if (!FILM) { const perde = .6 / 30, N = ince ? ornek(t, perde) : 3; resim = cek(t, N, perde, isik, durum); const o = durum(t); kam.setViewOffset(W, H, 0, o.oy, W, H); kam.updateMatrixWorld(); window.sonN = N; }
  c.globalAlpha = 1; zeminCiz(t); c.fillStyle = MUREKKEP; c.textBaseline = 'alphabetic'; c.textAlign = 'left'; const k = P[0];
  if (t < k.son + .2) {   // model adı kulenin tepesinde durur, araba toplanınca onunla iner ve sarsılır
    const ad = sigdir(veri.model, SAG - SOL, 1, 400, 72, 850, 125), b = ad.b, [, y0] = FILM ? iz('tepe') : iz(new T.Vector3(0, (F ? F.tepe - .42 : veri.govde ? veri.govde.tepe : 1.12 * A.kok.scale.y) + 2.88 * katmanAcik('tavan', t - .05) * (t < 3 ? 1 : 0), -.3)), y = Math.min(Math.max(y0 - (b < 120 ? 34 : 8), 410 + b * .72), 830); yazi(b, 850, 125); const en = c.measureText(ad.s[0]).width, x0 = (W - en) / 2;
    [...ad.s[0]].forEach((h, j, d) => { const x = t - INIS - j * .028, zip = x > 0 ? 58 * Math.exp(-5.5 * x) * Math.abs(sin(12 * x)) : 0, z = kapan((t - k.son + .62 - j * .035) / .36), w = c.measureText(h).width; if (z >= 1) return; c.save(); c.translate(x0 + c.measureText(ad.s[0].slice(0, j + 1)).width - w / 2, y - zip - z * (y + 80)); c.rotate((j % 2 ? 1 : -1) * .045 * yay(x, 5, 17)); c.fillText(h, -w / 2, 0); c.restore(); });
  }
  c.imageSmoothingQuality = 'high'; c.drawImage(resim, 0, 0, W, H);
  if (TK || FILM) { const a = yum((t - P[1].bas - .2) / .6) * (1 - yum((t - P[n - 1].bas + .3) / .4)), z = P.find(p => t < p.son) ?? P[n - 1]; if (a > 0) for (const [y0, y1] of [[640, 0], [1130, H]]) { const g = c.createLinearGradient(0, y0, 0, kar(y0, y1, y1 ? .42 : .75)), r = new T.Color(z.zemin); for (const [u, k] of [[0, 0], [.45, .32], [1, .8]]) g.addColorStop(u, `rgba(${[r.r, r.g, r.b].map(q => Math.round(255 * (q <= .0031308 ? q * 12.92 : 1.055 * Math.pow(q, 1 / 2.4) - .055))).join()},${k * a})`); c.fillStyle = g; c.fillRect(0, Math.min(y0, y1), W, Math.abs(y1 - y0)); } c.fillStyle = MUREKKEP; }
  parca.forEach((q, j) => { if (q?.s && P[j].tur === 'sorun') etiketCiz(q, P[j], t); });
  P.forEach((p, j) => { if (t < p.bas - .5 || t > p.son + .1) return; const son = p.son; konturRenk = p.zemin;
    if (p.tur === 'kanca') { harfler(sigdir(veri.motor, SAG - SOL, 1, 84, 50, 800, 125), SOL, 292, 1, 800, 125, t, -2, son - .1); harfler({b: 42, s: [veri.yil]}, SOL, 354, 1, 500, 100, t, -2, son - .1); harfler({b: 76, s: [`${SAY} ${veri.sorunAdi ?? 'kronik sorun'}`]}, SOL, 1330, 1, 800, 125, t, INIS + .25, son - .1);
      for (const g of igneler) { const a = akis((t - g.t) / .45), z = 1 - yum((t - son + .5 + (g.i === 1 ? -.35 : 0)) / .3), s = a * z; if (s <= .01) continue; const [x, y] = igneYer(g), h = sik((t - g.t) / .7); soluk((1 - h) * .7, () => { c.lineWidth = 7; c.strokeStyle = '#fff'; c.beginPath(); c.arc(x, y, 40 + 90 * cikis(h), 0, 2 * PI); c.stroke(); }); c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = '#fff'; c.beginPath(); c.arc(0, 0, 47, 0, 2 * PI); c.fill(); c.fillStyle = R.etiket ? R.zemin.acik : MUREKKEP; yazi(54, 850, 125); c.textAlign = 'center'; c.fillText(g.i, 0, 19); c.restore(); } }
    if (p.tur === 'bilgi') { harfler(sigdir(p.baslik, SAG - SOL, 2, 104, 66, 850, 125), SOL, 330, 1.02, 850, 125, t, p.bas + .2, son); kartlar(p, t, son); }
    if (p.tur === 'sorun') { harfler({b: 42, s: [`${p.no}/${SAY}`]}, SOL, 262, 1, 700, 100, t, p.bas + .12, son); if (!R.etiket) harfler({b: 42, s: [`${p.risk} risk`]}, SAG, 262, 1, 700, 100, t, p.bas + .16, son, 'right'); else { const a = akis((t - p.bas - .1) / .6) * (1 - yum((t - son + .3) / .3)); yazi(40, 750, 100); const m = `${p.risk} risk`, en = c.measureText(m).width + 52; if (a > .01) { c.save(); c.translate(SAG - en / 2, 248); c.scale(a, a); c.fillStyle = p.vurgu; c.beginPath(); c.roundRect(-en / 2, -36, en, 72, 36); c.fill(); c.fillStyle = '#071a52'; c.fillText(m, -en / 2 + 26, 14); c.restore(); } } const k = kar(1, .62, akis((t - p.c1 + .1) / .8)); c.save(); c.translate(SOL, 298); c.scale(k, k); c.translate(-SOL, -298); harfler(sigdir(p.baslik, SAG - SOL, 2, 118, 70, 850, 125), SOL, 398, 1.02, 850, 125, t, p.bas + .2, son); c.restore(); cetvel(p, t, p.bas, son); }
    if (p.tur !== 'son') altyazi(p, t);
    else { const b = p.bas; harfler(sigdir(veri.cagri, SAG - SOL, 5, 84, 56, 850, 125), SOL, 330, 1.06, 850, 125, t, b + .35, 1e9); const a = akis((t - b - 1.6) / .9); soluk(a, () => { const y = 1318 + 50 * (1 - a); c.drawImage(logo, SOL, y - 78, 132, 132); }); harfler({b: 92, s: [veri.site]}, SOL + 162, 1340, 1, 850, 125, t, b + 1.7, 1e9); const m = sigdir(veri.adres, SAG - SOL, 1, 66, 40, 700, 100); harfler(m, SOL, 1460, 1, 700, 100, t, b + 2, 1e9); harfler({b: 40, s: [veri.hesaplar]}, SOL, 1518, 1, 500, 100, t, b + 2.2, 1e9); soluk(.75 * yum((t - b - 2.5) / .7), () => { yazi(28, 450); c.fillText('Sürücü deneyimleri ve usta yazılarından derlendi. Ekspertiz yerine geçmez.', SOL, 1572); if (veri.atif) c.fillText(veri.atif, SOL, 1610); }); }
  });
};
window.kare = async (t, q = .94) => { if (FILM) { FILM.i = Math.min(Math.round(t * 30), FILM.iz.length - 1); FILM.resim = await createImageBitmap(await (await fetch(`/film/${String(FILM.i).padStart(5, '0')}.png`)).blob()); } ciz(t); FILM?.resim.close(); const b = await new Promise(f => kanvas.toBlob(f, 'image/jpeg', q)); return await new Promise(f => { const o = new FileReader(); o.onload = () => f(o.result.split(',')[1]); o.readAsDataURL(b); }); };
window.hazir = 1;
