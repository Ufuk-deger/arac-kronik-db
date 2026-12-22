// Caronic 'akış' teması: tek kesintisiz çekim. Her kare yalnız zamanın fonksiyonudur (ciz(t)); veri window.kur(veri) ile gelir.
import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {PARCALAR, YER} from './parcalar.js';

const W = 1080, H = 1920, SOL = 76, SAG = W - 76, MUREKKEP = '#1d0f0a';
const BOYA = '#ff5128';
const ZEMIN = {acik: '#e9e4da', yüksek: '#ff5b37', orta: '#f4b821', düşük: '#5cc48d'};
const sinirla = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), kar = (a, b, u) => a + (b - a) * u;
const yumusak = x => { x = sinirla(x); return x * x * x * (x * (6 * x - 15) + 10); };         // ivmesi de sıfırdan başlar: kamera sarsmadan kalkıp durur
const cikis = x => 1 - Math.pow(1 - sinirla(x), 4), geri = x => { x = sinirla(x); return 1 + 2.2 * Math.pow(x - 1, 3) + 1.2 * Math.pow(x - 1, 2); };

const kanvas = Object.assign(document.createElement('canvas'), {width: W, height: H}), c = kanvas.getContext('2d'); document.body.append(kanvas);
const r = new T.WebGLRenderer({antialias: true, alpha: true, preserveDrawingBuffer: true}); r.setSize(W, H, false); r.setClearColor(0, 0);
r.toneMapping = T.NeutralToneMapping; r.shadowMap.enabled = true; r.shadowMap.type = T.VSMShadowMap; r.localClippingEnabled = true;
const sahne = new T.Scene(), kam = new T.PerspectiveCamera(27, W / H, .1, 60);
sahne.environment = new T.PMREMGenerator(r).fromScene(new RoomEnvironment(), .04).texture; sahne.environmentIntensity = .55;
const isik = new T.DirectionalLight('#fff', 2.5); isik.position.set(2.6, 7, 3.4); isik.castShadow = true; isik.shadow.mapSize.set(1024, 1024); isik.shadow.radius = 9; isik.shadow.blurSamples = 12; isik.shadow.bias = -.0004;
Object.assign(isik.shadow.camera, {left: -3.6, right: 3.6, top: 3.6, bottom: -3.6}); sahne.add(isik, isik.target);
const yer = new T.Mesh(new T.PlaneGeometry(60, 60), new T.ShadowMaterial({opacity: .34})); yer.rotation.x = -Math.PI / 2; yer.position.y = -.16; yer.receiveShadow = true; sahne.add(yer);

const araba = new T.Group(), govdeKati = new T.Plane(new T.Vector3(0, 0, -1), 9), M = {
  govde: new T.MeshStandardMaterial({roughness: .5, clippingPlanes: [govdeKati]}), cam: new T.MeshStandardMaterial({roughness: .22, clippingPlanes: [govdeKati]}),
  lastik: new T.MeshStandardMaterial({roughness: .7, clippingPlanes: [govdeKati]}), vurgu: new T.MeshStandardMaterial({color: '#fff6ee', roughness: .4, side: 2}),
  isin: new T.ShaderMaterial({transparent: true, depthWrite: false, uniforms: {renk: {value: new T.Color()}, sinir: {value: 9}, guc: {value: 1}},
    vertexShader: 'varying vec3 n,v;varying float z;void main(){vec4 w=modelMatrix*vec4(position,1.);z=w.z;vec4 p=viewMatrix*w;n=normalize(normalMatrix*normal);v=normalize(-p.xyz);gl_Position=projectionMatrix*p;}',
    fragmentShader: 'uniform vec3 renk;uniform float sinir,guc;varying vec3 n,v;varying float z;void main(){if(z<sinir)discard;float f=pow(1.-abs(dot(normalize(n),normalize(v))),2.4);float k=smoothstep(.16,0.,z-sinir);gl_FragColor=vec4(renk,clamp(.045+f*.62+k*.8,0.,1.)*guc);\n#include <colorspace_fragment>\n}'})};
const teker = [], vurguAg = {};
let veri, parca = [], logo;

async function arabaYukle(kasa) {
  const s = (await new GLTFLoader().loadAsync('/araba.glb')).scene, grup = {govde: [], cam: [], ic: []}; s.updateMatrixWorld(true);
  const sade = o => { const g = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry.clone(); for (const k of Object.keys(g.attributes)) if (k !== 'position' && k !== 'normal') g.deleteAttribute(k); return g.applyMatrix4(o.matrixWorld); };
  const tk = {}; s.traverse(o => { let p = o; while (p && !/^Wheel(Front|Rear)[LR]$/.test(p.name)) p = p.parent; if (p) (tk[p.name] ??= {p, m: []}).m.push(o); });
  const tekerde = new Set(Object.values(tk).flatMap(x => x.m));
  s.traverse(o => {
    if (!o.isMesh || tekerde.has(o) || /Emblem|Plate|Wiper/.test(o.name)) return;
    const n = o.name, g = sade(o);
    if (/^Body(Windshield|Rearwindow|WindowsRearSides|Door[LR]Window)$/.test(n)) grup.cam.push(g); else if (/^Interior|^Engine|^Axles/.test(n)) grup.ic.push(g); else grup.govde.push(g);
    const v = {BodyDoorLColor1: ['kapi', 'boya'], BodyHeadlights: ['far'], BodyRoofPanel: ['tavan']}[n]; if (v) for (const k of v) vurguAg[k] = g.clone();
  });
  const ekle = (g, mat) => { const a = new T.Mesh(g, mat); a.castShadow = a.receiveShadow = mat !== M.isin; araba.add(a); return a; };
  const dis = mergeGeometries(grup.govde), cam = mergeGeometries(grup.cam); ekle(dis, M.govde); ekle(cam, M.cam); araba.userData.ic = ekle(mergeGeometries(grup.ic), M.cam); ekle(mergeGeometries([dis, cam]), M.isin).renderOrder = 5;
  for (const k of Object.keys(vurguAg)) { const a = new T.Mesh(vurguAg[k], M.vurgu); a.visible = false; a.scale.setScalar(1.002); araba.add(a); a.geometry.computeBoundingBox(); vurguAg[k] = a; }
  for (const {p, m} of Object.values(tk)) {
    const merkez = p.getWorldPosition(new T.Vector3()), dg = new T.Group(), ig = new T.Group(); dg.position.copy(merkez); dg.add(ig);
    const L = [], J = []; m.filter(o => o.isMesh).forEach(o => (/Rim|Brake/.test(o.name) ? J : L).push(sade(o).translate(-merkez.x, -merkez.y, -merkez.z)));
    for (const [g, mt] of [[L, M.lastik], [J, M.govde]]) { const b = mergeGeometries(g), a = new T.Mesh(b, mt); a.castShadow = true; ig.add(a); const x = new T.Mesh(b, M.isin); x.renderOrder = 5; ig.add(x); }
    araba.add(dg); teker.push({dg, ig});
  }
  if (kasa === 'suv' || kasa === 'van') { araba.scale.set(1, 1.17, .95); araba.position.y = .06; teker.forEach(({dg}) => { dg.scale.set(1.05, 1.1 / 1.17, 1.1 / .95); }); }
  sahne.add(araba); araba.updateMatrixWorld(true);
}

const hale = [-1, 1].map(x => { const k = Object.assign(document.createElement('canvas'), {width: 256, height: 256}), d = k.getContext('2d'), g = d.createRadialGradient(128, 128, 0, 128, 128, 128); [[0, 1], [.18, .85], [.45, .25], [1, 0]].forEach(([u, a]) => g.addColorStop(u, `rgba(255,250,240,${a})`)); d.fillStyle = g; d.fillRect(0, 0, 256, 256);
  const h = new T.Sprite(new T.SpriteMaterial({map: new T.CanvasTexture(k), transparent: true, depthTest: false, toneMapped: false})); h.scale.setScalar(.85); h.position.set(x * .72, .78, 2.12); h.renderOrder = 9; sahne.add(h); return h; });
/** Parçanın kutusu; düşen damlalar sayılmaz. */
function govdeKutusu(g) { const k = new T.Box3(); g.updateMatrixWorld(true); const gez = o => { if (o.userData.damla) return; if (o.isMesh) k.expandByObject(o, true); o.children.forEach(gez); }; g.children.forEach(gez); return k; }
// ---- yazı
const yazi = (b, k = 700, g = 100) => { c.font = `${k} ${b}px Archivo`; c.fontStretch = g >= 120 ? 'expanded' : g <= 80 ? 'condensed' : 'normal'; };
function sar(m, en) { const s = []; let a = ''; for (const k of m.split(' ')) { const d = a ? a + ' ' + k : k; if (c.measureText(d).width > en && a) { s.push(a); a = k; } else a = d; } return [...s, a]; }
function sigdir(m, en, satir, ust, alt, k, g) { for (let b = ust; b >= alt; b -= 3) { yazi(b, k, g); const s = sar(m, en); if (s.length <= satir && s.every(x => c.measureText(x).width <= en)) return {b, s}; } yazi(alt, k, g); return {b: alt, s: sar(m, en)}; }
/** Satırlar kendi çizgilerinin altından yükselir (maske), çıkarken yukarı kayar. */
function satirlar({b, s}, x, y, ara, k, g, t, bas, son, hiza = 'left') {
  s.forEach((m, i) => { const a = cikis((t - bas - i * .07) / .6), z = yumusak((t - son + .32 - i * .03) / .32); if (a <= 0 || z >= 1) return;
    c.save(); c.beginPath(); c.rect(0, y + i * b * ara - b * .98, W, b * 1.24); c.clip(); yazi(b, k, g); c.textAlign = hiza; c.fillText(m, x, y + i * b * ara + (1 - a) * b * 1.15 - z * b * 1.2); c.restore(); });
}
const soluk = (a, f) => { if (a <= .003) return; c.save(); c.globalAlpha *= a; f(); c.restore(); };

function altyazi(p, t) {
  for (const o of p.obek) { const a = sinirla((t - o.bas + .12) / .14) * sinirla((o.son - t) / .1); if (a <= 0) continue;
    soluk(a, () => { yazi(60, 650); let x = SOL, y = 1432; const bos = c.measureText(' ').width;
      for (const [k, b] of o.k) { const g = c.measureText(k).width; if (x + g > SAG - 60 && x > SOL) { x = SOL; y += 74; } const u = cikis((t - b + .05) / .22); c.globalAlpha = a * kar(.4, 1, u); c.fillText(k, x, y); x += g + bos; } }); }
}
function cetvel(p, t, bas, son) {
  const y = 1268, a = yumusak((t - bas - .55) / .5) * (1 - yumusak((t - son + .3) / .3)); if (a <= 0) return;
  soluk(a, () => { c.textAlign = 'left';
    if (p.km) { const en = SAG - SOL, X = k => SOL + en * k / 200000, u = yumusak((t - bas - .75) / 1.1), [k0, k1] = p.km; yazi(50, 800, 125); const f = k => k.toLocaleString('tr-TR'); c.fillText(`${f(k0)}–${f(k1)} km`, SOL, y - 34);
      for (let k = 0; k <= 200000; k += 10000) { const b = k % 50000 ? 14 : 26; c.globalAlpha = a * .45; c.fillRect(X(k) - 1.5, y, 3, b); } c.globalAlpha = a; c.fillRect(X(k0), y - 2, (X(k1) - X(k0)) * u, 30); }
    else { yazi(50, 800, 125); c.fillText(`${p.kaynak} bağımsız kaynak`, SOL, y + 6); } });
}

// ---- kurulum
window.kur = async v => {
  veri = v; await Promise.all(['800 80px Archivo', '650 60px Archivo', '500 40px Archivo'].map(f => document.fonts.load(f, 'AğışİçöĞŞ'))); await arabaYukle(v.kasa);
  logo = new Image(); logo.src = v.logo; await logo.decode();
  v.parcalar.forEach((p, i) => {
    p.zemin = new T.Color(ZEMIN[p.tur === 'sorun' ? p.risk.toLowerCase() : 'acik']); p.govde = p.tur === 'sorun' ? p.zemin.clone().lerp(new T.Color('#fff'), .13) : new T.Color(BOYA); p.obek = [];
    let o = null; for (const [k, b, s] of p.kelimeler) { if (!o || o.kapat || o.n + k.length > 30) p.obek.push(o = {k: [], n: 0, bas: b}); o.k.push([k, b]); o.n += k.length + 1; o.son = s; o.kapat = /[.!?,:]$/.test(k) && o.n > 9; } p.obek.forEach((o, j) => { o.son = p.obek[j + 1]?.bas ?? p.son; });
    const y = p.tur === 'sorun' ? YER[p.parca] ?? YER.motor : null;
    if (y) { const n = y.ag ? null : (PARCALAR[p.parca] ?? PARCALAR.motor)(); let h = y.k;
      if (n) { n.oynat(0); const g = new T.Group(); g.add(n.grup); if (!y.sabit) { const k = govdeKutusu(n.grup), o = k.getSize(new T.Vector3()), m = k.getCenter(new T.Vector3()); y.s = Math.min((y.boy ?? .74) / o.y, .98 / Math.max(o.x, o.z)); n.grup.position.sub(m); } g.position.set(...y.k); g.rotation.y = y.ry ?? 0; sahne.add(g); n.dis = g; h = [y.k[0], y.k[1] - (y.kay ?? 0), y.k[2]]; }
      else h = y.ag === 'far' ? y.k : vurguAg[y.ag].geometry.boundingBox.getCenter(new T.Vector3()).applyMatrix4(araba.matrixWorld).toArray();
      parca[i] = {y: {...y}, n}; p.poz = {az: y.az, el: y.el, d: y.d, h, dr: i % 2 ? -.028 : .028, oy: 95}; }
    else p.poz = p.tur === 'kanca' ? {az: .66, el: .12, d: 13.2, h: [0, .5, .1], dr: -.03, oy: -60} : {az: 1.2, el: .12, d: 15.4, h: [0, .45, 0], dr: -.03, oy: -25};
  });
};

window.ciz = t => {
  const P = veri.parcalar, n = P.length; let i = P.findIndex(p => t < p.son); if (i < 0) i = n - 1;
  // kamera, zemin rengi: komşu iki sahne arasında tek yumuşak geçiş
  const poz = (p, t) => ({...p.poz, az: p.poz.az + p.poz.dr * (t - p.bas), d: p.poz.d * (1 - .012 * (t - p.bas))});
  let q = poz(P[i], t), renk = P[i].zemin.clone(), boya = P[i].govde.clone(); const gec = (a, b, s) => { const u = yumusak((t - s + .45) / 1.35); if (u <= 0 || u >= 1) return; const x = poz(a, t), y = poz(b, t); let da = (y.az - x.az); q = {az: x.az + da * u, el: kar(x.el, y.el, u) + .1 * Math.sin(Math.PI * u), oy: kar(x.oy, y.oy, u), d: kar(x.d, y.d, u) + 1.3 * Math.sin(Math.PI * u), h: x.h.map((k, j) => kar(k, y.h[j], u))}; const v = yumusak((t - s + .35) / .9); renk = a.zemin.clone().lerp(b.zemin, v); boya = a.govde.clone().lerp(b.govde, v); };
  if (i < n - 1) gec(P[i], P[i + 1], P[i].son); if (i > 0) gec(P[i - 1], P[i], P[i].bas);
  // araba: girişte gelip durur, sonda uzaklaşır; tarama düzlemi gövdeyi saydamlaştırır
  const g = cikis((t + .22) / 1.7), sn = P[n - 1].bas, ck = Math.pow(sinirla((t - veri.toplam + 1.7) / 1.9), 2.4), z = -6.5 * (1 - g) + 15 * ck; araba.position.z = z;
  araba.rotation.x = .02 * Math.sin(sinirla((t - .75) / .8) * Math.PI) * (t < 2 ? 1 : 0) - .018 * Math.sin(Math.PI * sinirla((t - veri.toplam + 1.6) / 1)); teker.forEach(w => { w.ig.rotation.x = z / .36; }); isik.position.z = 3.4 + z; isik.target.position.z = z;
  const S = t < sn - .3 ? kar(2.75, -2.4, yumusak((t - P[1].bas + .1) / 1.15)) : kar(-2.4, 2.75, yumusak((t - sn + .3) / .95)), sinir = S + z; govdeKati.constant = sinir; M.isin.uniforms.sinir.value = S > 2.7 ? 99 : sinir;
  M.govde.color.copy(boya); M.lastik.color.copy(boya).multiplyScalar(.13); M.cam.color.copy(boya).multiplyScalar(.1); M.isin.uniforms.renk.value.copy(renk.clone().lerp(new T.Color('#fff'), .72)); yer.material.color = renk.clone().multiplyScalar(.12);
  for (const k in vurguAg) vurguAg[k].visible = false; hale.forEach(h => { h.visible = false; });
  parca.forEach((k, j) => { if (!k) return; const p = P[j], a = geri((t - p.bas - .15) / .75) * (1 - yumusak((t - p.son + .1) / .45)), gor = t > p.bas + .15 && a > .01; if (k.n) { k.n.dis.visible = gor; if (gor) { k.n.dis.scale.setScalar(k.y.s * a); k.n.oynat(t - p.bas); } } else if (gor) { const v = vurguAg[k.y.ag]; v.visible = true; if (k.y.ag === 'far') hale.forEach(h => { h.visible = true; h.material.opacity = a * (Math.sin((t - p.bas) * 23) > .82 ? .25 : .95); }); } });
  kam.position.set(q.h[0] + q.d * Math.sin(q.az) * Math.cos(q.el), q.h[1] + q.d * Math.sin(q.el), q.h[2] + q.d * Math.cos(q.az) * Math.cos(q.el)); kam.lookAt(...q.h); kam.setViewOffset(W, H, 0, q.oy, W, H); r.render(sahne, kam);

  // yazılar: dev ad arabanın arkasında, gerisi önde
  c.globalAlpha = 1; c.fillStyle = '#' + renk.getHexString(); c.fillRect(0, 0, W, H); c.fillStyle = MUREKKEP; c.textBaseline = 'alphabetic';
  const k = P[0]; if (t < k.son + .1) { const ad = sigdir(veri.model, SAG - SOL, 1, 430, 120, 850, 125); yazi(ad.b, 850, 125); const y = 470 + ad.b * .72, z = yumusak((t - k.son + .4) / .45); c.save(); c.beginPath(); c.rect(0, y - ad.b * .86, W, ad.b * 1.12); c.clip(); c.textAlign = 'center'; c.fillText(ad.s[0], W / 2, y - z * ad.b * 1.6); c.restore(); }
  c.drawImage(r.domElement, 0, 0); c.textAlign = 'left';
  P.forEach((p, j) => { if (t < p.bas - .5 || t > p.son + .1) return; const son = p.son;
    if (p.tur === 'kanca') { const ust = 300; satirlar(sigdir(veri.motor, SAG - SOL, 1, 84, 50, 800, 125), SOL, ust, 1, 800, 125, t, -.5, son); satirlar({b: 42, s: [veri.yil]}, SOL, ust + 62, 1, 500, 100, t, -.4, son); satirlar({b: 76, s: [`${n - 2} kronik sorun`]}, SOL, 1330, 1, 800, 125, t, .55, son); }
    if (p.tur === 'sorun') { satirlar({b: 42, s: [`${j}/${n - 2}`]}, SOL, 262, 1, 700, 100, t, p.bas + .1, son); satirlar({b: 42, s: [`${p.risk} risk`]}, SAG, 262, 1, 700, 100, t, p.bas + .15, son, 'right'); satirlar(sigdir(p.baslik, SAG - SOL, 2, 118, 70, 850, 125), SOL, 398, 1.0, 850, 125, t, p.bas + .18, son); cetvel(p, t, p.bas, son); }
    if (p.tur !== 'son') altyazi(p, t);
    else { const b = p.bas; satirlar(sigdir(veri.cagri, SAG - SOL, 5, 84, 56, 850, 125), SOL, 330, 1.06, 850, 125, t, b + .25, 1e9); const a = yumusak((t - b - 1.5) / .8); soluk(a, () => { const y = 1290 + 40 * (1 - a); c.drawImage(logo, SOL, y - 78, 132, 132); yazi(92, 850, 125); c.fillText(veri.site, SOL + 162, y + 22); }); const e = yumusak((t - b - 1.9) / .7); soluk(e, () => { const m = sigdir(veri.adres, SAG - SOL, 1, 66, 40, 700, 100); yazi(m.b, 700); c.fillText(veri.adres, SOL, 1440); yazi(40, 500); c.fillText(veri.hesaplar, SOL, 1500); yazi(28, 450); c.globalAlpha *= .75; c.fillText('Sürücü deneyimleri ve usta yazılarından derlendi. Ekspertiz yerine geçmez.', SOL, 1560); if (veri.atif) c.fillText(veri.atif, SOL, 1598); }); }
  });
};
window.kare = async (t, q = .94) => { ciz(t); const b = await new Promise(f => kanvas.toBlob(f, 'image/jpeg', q)); return await new Promise(f => { const o = new FileReader(); o.onload = () => f(o.result.split(',')[1]); o.readAsDataURL(b); }); };
window.hazir = 1;
