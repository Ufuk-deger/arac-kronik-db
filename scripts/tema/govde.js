// Çizimden gövde: govde_uret.py'nin yüzeyi + yan/ön/arka/üst görünüşe çizilmiş boya haritası. Katman adları araba.js ile aynıdır; animasyonlar değişmeden çalışır.
import * as T from 'three';
import {MeshoptSimplifier} from './node_modules/meshoptimizer/meshopt_simplifier.module.js';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {CIZIM} from './cizimler.js';
import {evKur} from './parcalar.js';

const S = 560, ZB = 4.7, YB = 2.15, XB = 2.4, W = Math.round((ZB + XB) * S), H = Math.round((YB + XB) * S);
// Atlas: sol üst yan, sol alt üstten; sağ üst ön, sağ alt arka. Her görünüşün metre -> piksel dönüşümü:
const GOR = {yan: [0, 0, 2.3, YB], ust: [0, YB, 2.3, XB / 2], on: [ZB, 0, XB / 2, YB], arka: [ZB, YB, XB / 2, YB]};
export const BOLGE = {sasi: 1, etek: 2, kapi: 3, kaput: 4, arka: 5, oncam: 6, tavan: 7, direk: 8};

class Harita {
  constructor() { const k = () => { const c = Object.assign(document.createElement('canvas'), {width: W, height: H}); return c.getContext('2d'); }; this.renk = k(); this.oz = k(); this.cizgi = k(); this.bolge = k(); for (const [d, r] of [[this.cizgi, '#000'], [this.bolge, '#141414'], [this.oz, '#000']]) { d.fillStyle = r; d.fillRect(0, 0, W, H); } }
  /** Noktalar metre: yan (z, y) · ust (z, x) · on/arka (x, y). on/arka/ust simetrik çizilir. */
  yol(d, g, p, ayna) { const [ox, oy, a, b] = GOR[g]; d.beginPath(); p.forEach(([u, v], i) => { const x = (ox + a + u) * S, y = (oy + b - (ayna && g === 'ust' ? -v : v)) * S, X = ayna && g !== 'ust' ? (ox + a - u) * S : x; i ? d.lineTo(X, y) : d.moveTo(X, y); }); }
  her(g, f) { const [ox, oy] = GOR[g]; for (const a of g === 'yan' ? [0] : [0, 1]) for (const d of [this.renk, this.oz, this.cizgi, this.bolge]) { d.save(); d.beginPath(); d.rect(ox * S, oy * S, (g === 'yan' || g === 'ust' ? ZB : XB) * S, (g === 'ust' ? XB : YB) * S); d.clip(); f(d, a); d.restore(); } }
  /** m: {r: renk, p: pürüz, m: metal, v: vernik, far, stop, iz: saydam görünüşteki çizgi kalınlığı} */
  boya(g, p, m) { this.her(g, (d, a) => { if (d === this.bolge) return; this.yol(d, g, p, a); d.closePath(); if (d === this.renk) d.fillStyle = m.r; else if (d === this.oz) d.fillStyle = `rgb(${255 * (m.p ?? .5)},${255 * (m.m ?? 0)},${255 * (m.v ?? 0)})`; else { d.fillStyle = `rgb(0,${255 * (m.far ?? 0)},${255 * (m.stop ?? 0)})`; } d.fill(); if (d === this.cizgi && m.iz !== 0) { d.globalCompositeOperation = 'lighter'; d.lineWidth = (m.iz ?? .012) * S; d.lineJoin = 'round'; d.strokeStyle = 'rgb(255,0,0)'; d.stroke(); } }); }
  hat(g, p, k = .009, r = '#0b0705', iz = 1) { this.her(g, (d, a) => { if (d === this.bolge) return; this.yol(d, g, p, a); d.lineJoin = d.lineCap = 'round'; d.lineWidth = k * S; if (d === this.renk) d.strokeStyle = r; else if (d === this.oz) d.strokeStyle = 'rgb(220,0,0)'; else { d.strokeStyle = `rgb(${200 * iz},0,0)`; d.lineWidth = .012 * S; } d.stroke(); }); }
  parca(g, p, ad) { this.her(g, (d, a) => { if (d !== this.bolge) return; this.yol(d, g, p, a); d.closePath(); d.fillStyle = `rgb(${BOLGE[ad] * 20},0,0)`; d.fill(); }); }
  yazi(g, u, v, b, m, r) { const [ox, oy, a, c] = GOR[g], d = this.renk; d.save(); d.font = `800 ${b * S}px Archivo`; d.fontStretch = 'expanded'; d.textAlign = 'center'; d.fillStyle = r; d.translate((ox + a + u) * S, (oy + c - v) * S); if (g === 'arka') d.scale(1, 1); d.fillText(m, 0, 0); d.restore(); }
  doku() { const t = (d, ham, yakin) => { const x = new T.CanvasTexture(d.canvas); x.colorSpace = ham ? T.NoColorSpace : T.SRGBColorSpace; x.flipY = false; if (yakin) { x.minFilter = x.magFilter = T.NearestFilter; x.generateMipmaps = false; } else x.anisotropy = 1; return x; }; return {hR: {value: t(this.renk)}, hO: {value: t(this.oz, 1)}, hC: {value: t(this.cizgi, 1)}, hB: {value: t(this.bolge, 1, 1)}}; }
}
export const cember = (x, y, r, a0 = 0, a1 = 360, n = 48) => [...Array(n + 1)].map((_, i) => { const a = (a0 + (a1 - a0) * i / n) * Math.PI / 180; return [x + r * Math.cos(a), y + r * Math.sin(a)]; });

const F = x => x.toFixed(6), KU = 1 / (ZB + XB), KV = 1 / (YB + XB);
// Yüzeyin baktığı yöne göre tek görünüş seçilir; türev o görünüşten hesaplandığı için sınırda bulanık çizgi oluşmaz.
let ES;   // {on, arka: bu z'nin gerisindeki/ilerisindeki yüzey çamurluk içidir, kemer: cam altı yüksekliği}
const VS = 'varying vec3 oP,oN;', sec = () => `uniform sampler2D hR,hO,hC,hB;uniform float bolge;varying vec3 oP,oN;
int yuz(){vec3 n=normalize(oN),m=abs(n);if(m.x>max(m.y,m.z)*.98)return 0;if(m.z>m.y*.95)return n.z>0.?2:3;return 1;}
bool alt(int f){return f==1?oN.y<0.:oP.y<${F(ES.kemer - .15)}&&(f==2?oP.z<${F(ES.on)}:f==3&&oP.z>${F(ES.arka)});}
bool cam(int f){return f==2&&oP.y>${F(ES.kemer)}&&oP.z<1.3;}
vec2 dogru(int f,vec3 p){return f==0?vec2(p.z*${F(KU)},-p.y*${F(KV)}):f==1?vec2(p.z*${F(KU)},-p.x*${F(KV)}):f==2?vec2(p.x*${F(KU)},-p.y*${F(KV)}):vec2(-p.x*${F(KU)},-p.y*${F(KV)});}
vec2 kayma(int f){return f==0?vec2(${F(2.3 * KU)},${F(YB * KV)}):f==1?vec2(${F(2.3 * KU)},${F((YB + XB / 2) * KV)}):f==2?vec2(${F((ZB + XB / 2) * KU)},${F(YB * KV)}):vec2(${F((ZB + XB / 2) * KU)},${F(2 * YB * KV)});}
`, AT = `int hf=yuz();vec3 pdx=dFdx(oP),pdy=dFdy(oP);vec2 hu=dogru(hf,oP)+kayma(hf),hx=dogru(hf,pdx),hy=dogru(hf,pdy);bool ha=alt(hf);if(bolge>.5&&abs((ha?1.:cam(hf)?6.:textureLod(hB,hu,0.).r*12.75)-bolge)>.5)discard;`;

function govdeMalzeme(dk, id, duzlem) {   // duzlem yoksa kapalı gövde: ne kesilir ne içi görünür, en ucuz hali
  const m = new T.MeshPhysicalMaterial({side: duzlem ? T.DoubleSide : T.FrontSide, shadowSide: T.DoubleSide, clearcoat: 1, clearcoatRoughness: .22, ...(duzlem ? {clippingPlanes: [duzlem], clipShadows: true} : {})}); m.isik = {farG: {value: .5}, stopG: {value: .5}};
  m.onBeforeCompile = s => { Object.assign(s.uniforms, dk, m.isik, {bolge: {value: id}}); s.vertexShader = VS + '\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\noP=position;oN=normal;');
    s.fragmentShader = sec() + 'uniform float farG,stopG;\n' + s.fragmentShader.replace('#include <map_fragment>', `${duzlem ? AT : AT.replace(/if\(bolge.*$/, '')} vec4 hr=textureGrad(hR,hu,hx,hy),ho=textureGrad(hO,hu,hx,hy),hc=textureGrad(hC,hu,hx,hy);if(ha){hr=vec4(.012,.012,.014,1.);ho=vec4(.75,0.,0.,1.);hc=vec4(0.);}bool icyuz=!gl_FrontFacing;if(icyuz){hr=vec4(.07,.075,.095,1.);ho=vec4(.8,0.,0.,1.);hc=vec4(0.);}diffuseColor.rgb=hr.rgb;`)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=ho.r;').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=ho.g;').replace('#include <lights_physical_fragment>', '#include <lights_physical_fragment>\nmaterial.clearcoat*=ho.b;')
      .replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance+=vec3(1.,.96,.88)*hc.g*farG+vec3(1.,.09,.03)*hc.b*stopG;'); };
  m.customProgramCacheKey = () => duzlem ? 'govde' : 'govde-kapali'; return m;
}
const isinMalzeme = (dk, id, isin) => new T.ShaderMaterial({transparent: true, depthWrite: false, uniforms: {...isin.uniforms, ...dk, bolge: {value: id}},
  vertexShader: VS + 'varying vec3 n,v,wq;varying float z;void main(){oP=position;oN=normal;vec4 w=modelMatrix*vec4(position,1.);z=w.z;wq=w.xyz;vec4 p=viewMatrix*w;n=normalMatrix*normal;v=-p.xyz;gl_Position=projectionMatrix*p;}',
  fragmentShader: sec() + `uniform vec3 renk,odY;uniform vec4 odK;uniform float sinir,guc;varying vec3 n,v,wq;varying float z;void main(){if(z<sinir)discard;${AT} vec4 hc=textureGrad(hC,hu,hx,hy);if(ha)hc=vec4(0.);float d=dot(normalize(n),normalize(v)),f=pow(1.-abs(d),2.4),k=smoothstep(.2,0.,z-sinir),c=hc.r*(d>0.?.5:.13)+(hc.g+hc.b)*.3;gl_FragColor=vec4(renk*(1.+k*1.5),clamp(.03+f*.5+c+k*.75,0.,1.)*guc*mix(1.,smoothstep(odK.x,odK.y,distance(wq,odY))*smoothstep(.62,1.06,v.z/odK.z),odK.w));}`, side: T.DoubleSide});

const KABUK = ['sasi', 'etek', 'kapiL', 'kapiR', 'kaput', 'arka', 'oncam', 'tavan', 'direk'];

function tekerKur(tn, MAT, isin) {
  const {r, jant: j} = tn.aks, g = {lastik: [], jant: [], disk: [], kaliper: []}, dondur = (p, n = 72) => new T.LatheGeometry(p.map(q => new T.Vector2(...q)), n).rotateZ(-Math.PI / 2);   // x: dışa
  const e = .15;   // oyuncak teker: geniş, yuvarlak omuzlu lastik; beş kalın kollu jant
  g.lastik.push(dondur([[j - .01, -e + .02], [j + .04, -e], [r - .07, -e], [r - .02, -e + .025], [r, -e + .075], [r, -.02], [r - .02, -.012], [r - .02, .012], [r, .02], [r, e - .075], [r - .02, e - .025], [r - .07, e], [j + .04, e], [j - .01, e - .02]], 64).toNonIndexed());
  g.jant.push(dondur([[j + .012, e - .03], [j + .02, e - .005], [j - .005, e + .004], [j - .035, e - .02], [j - .04, -e + .03], [j, -e + .02]], 64).toNonIndexed());
  const [ks, kw] = tn.jant_kol ?? [5, .036], kol = new T.Shape(); kol.moveTo(-kw * 1.4, .03); kol.lineTo(-kw, j - .02); kol.lineTo(kw, j - .02); kol.lineTo(kw * 1.4, .03); kol.closePath();
  for (let i = 0; i < ks; i++) { const x = new T.ExtrudeGeometry(kol, {depth: .03, bevelEnabled: true, bevelSize: .012, bevelThickness: .014, bevelSegments: 3}); x.rotateZ(i * Math.PI * 2 / ks).rotateY(Math.PI / 2).translate(e - .065, 0, 0); g.jant.push(x.index ? x.toNonIndexed() : x); }
  g.jant.push(dondur([[0, e + .002], [.05, e], [.08, e - .02], [.085, e - .06]]).toNonIndexed()); g.lastik.push(dondur([[0, .034], [j - .03, .03], [j - .03, .02]]).toNonIndexed()); g.disk.push(dondur([[.05, .02], [.2, .02], [.2, -.002], [.05, -.002]]).toNonIndexed()); const kp = new T.BoxGeometry(.05, .13, .08).toNonIndexed(); kp.translate(.012, .15, -.1); g.kaliper.push(kp);
  return Object.fromEntries(Object.entries(g).map(([k, l]) => [k, mergeGeometries(l.map(q => { for (const a of Object.keys(q.attributes)) if (a !== 'position' && a !== 'normal') q.deleteAttribute(a); return q; }))]));
}

export async function govdeKur(A, tn, url, {MAT, SERBEST, isin, kesit, kesit2}) {
  const b = await (await fetch(url)).arrayBuffer(), [nk, ni] = new Uint32Array(b, 0, 2), p = new Float32Array(b, 8, nk * 3), q = new Float32Array(b, 8 + nk * 12, nk * 3); let ix = new Uint32Array(b, 8 + nk * 24, ni);
  [ix] = MeshoptSimplifier.simplifyWithAttributes(ix, p, 3, q, 3, [.7, .7, .7], null, 210000, .002);
  ES = {on: tn.aks.on + .12, arka: tn.aks.arka - .12, kemer: tn.kemer}; const h = new Harita(); h.renk.fillStyle = tn.renk; h.renk.fillRect(0, 0, W, H); h.oz.fillStyle = 'rgb(118,0,110)'; h.oz.fillRect(0, 0, W, H); CIZIM[tn.cizim](h, tn); const dk = h.doku(); MAT.jant.color.set('#b4b9c1'); MAT.boya.color.set(tn.renk); SERBEST.boya.color.set(tn.renk);
  // her köşenin bölgesi boya haritasından okunur; üçgen yalnız dokunduğu parçalara girer, kesin sınırı gölgelendirici çizer
  const bd = h.bolge.getImageData(0, 0, W, H).data, bol = new Uint8Array(nk); for (let i = 0; i < nk; i++) { const x = p[i * 3], y = p[i * 3 + 1], z = p[i * 3 + 2], ax = Math.abs(q[i * 3]), ay = Math.abs(q[i * 3 + 1]), az = Math.abs(q[i * 3 + 2]); let u, v; const yz = ax > Math.max(ay, az) * .98 ? 0 : az > ay * .95 ? (q[i * 3 + 2] > 0 ? 2 : 3) : 1; if (yz === 1 ? q[i * 3 + 1] < 0 : y < ES.kemer - .15 && (yz === 2 ? z < ES.on : yz === 3 && z > ES.arka)) { bol[i] = 1; continue; } if (yz === 2 && y > ES.kemer && z < 1.3) { bol[i] = 6; continue; } if (ax > Math.max(ay, az) * .98) { u = z + 2.3; v = YB - y; } else if (az > ay * .95) { u = ZB + XB / 2 + (q[i * 3 + 2] > 0 ? x : -x); v = (q[i * 3 + 2] > 0 ? YB : 2 * YB) - y; } else { u = z + 2.3; v = YB + XB / 2 - x; } bol[i] = Math.round(bd[(Math.min(H - 1, Math.max(0, Math.round(v * S))) * W + Math.min(W - 1, Math.max(0, Math.round(u * S)))) * 4] / 20); }
  const geo = (id, yan = 0) => { const s = []; for (let i = 0; i < ix.length; i += 3) { const a = ix[i], b = ix[i + 1], c = ix[i + 2]; if (id && bol[a] !== id && bol[b] !== id && bol[c] !== id) continue; if (yan && p[a * 3] * yan < 0) continue; s.push(a, b, c); } const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(p, 3)); g.setAttribute('normal', new T.BufferAttribute(q, 3)); g.setIndex(s); return g; };
  A.isikli = []; for (const kt of Object.values(A.katman)) if (KABUK.includes(kt.ad)) { kt.ic.clear(); kt.kati = []; kt.isin = null; } else if (kt.ad === 'kafes') { kt.ic.clear(); kt.kati = []; }
  const kati = (kt, g, m, ata = kt.ic) => { const a = new T.Mesh(g, MAT[m]); a.castShadow = a.receiveShadow = true; a.userData.m = m; ata.add(a); kt.kati.push(a); return a; };
  const MERKEZ = {sasi: [0, .6, 0], etek: [0, .7, 1.95], kapiL: [.95, 1, 0], kapiR: [-.95, 1, 0], kaput: [0, 1.3, 1.5], arka: [0, 1, -1.5], oncam: [0, 1.65, .7], tavan: [0, 1.93, -.5], direk: [0, 1.65, -.2]}; for (const [ad, v] of Object.entries(tn.merkez ?? {})) if (ad === 'kapi') { MERKEZ.kapiL[1] = MERKEZ.kapiR[1] = v; } else MERKEZ[ad] = v;
  for (const ad of KABUK) {
    const kt = A.katman[ad], bl = ad.startsWith('kapi') ? 'kapi' : ad, id = BOLGE[bl], g = geo(id, ad === 'kapiL' ? 1 : ad === 'kapiR' ? -1 : 0), m = 'govde_' + bl; if (!MAT[m]) { MAT[m] = govdeMalzeme(dk, id, kesit); SERBEST[m] = govdeMalzeme(dk, id, kesit2); A.isikli.push(MAT[m].isik, SERBEST[m].isik); }
    kt.merkez.set(...MERKEZ[ad]); kt.ic.position.copy(kt.merkez).negate(); kati(kt, g, m); const x = new T.Mesh(g, isinMalzeme(dk, id, isin)); x.renderOrder = 5; kt.ic.add(x); kt.isin = x; g.computeBoundingBox(); kt.kutu = new T.Box3().setFromObject(new T.Mesh(g));
  }
  const bg = geo(0), tam = govdeMalzeme(dk, 0), kesik = govdeMalzeme(dk, 0, kesit); A.isikli.push(tam.isik, kesik.isik); const butun = new T.Mesh(bg, tam), bx = new T.Mesh(bg, isinMalzeme(dk, 0, isin)); butun.castShadow = butun.receiveShadow = true; bx.renderOrder = 5; A.govde.add(butun, bx);
  /** Katmanlar yerindeyken 11 parça yerine tek gövde çizilir. kati: o an tek başına gösterilen katmanlar */
  A.toplu = (kapali, S) => { butun.visible = kapali && S > -3.1; butun.material = S > 3.2 ? tam : kesik; bx.visible = kapali && S < 3.2; for (const ad of KABUK) { const kt = A.katman[ad]; kt.kati[0].visible = !kapali && S > -3.1; kt.isin.visible = !kapali && S < 3.2; } };
  const ekle = (ad, g, m) => { const kt = A.katman[ad]; kati(kt, g, m); const x = new T.Mesh(g, isin); x.renderOrder = 5; kt.ic.add(x); };
  // aynalar, kapı kolları, tavan rayları
  for (const y of [1, -1]) { const k = y > 0 ? 'kapiL' : 'kapiR', ayna = (w, h2, d, r2, x, yy, z, m, ry = 0) => { const g = new RoundedBoxGeometry(w, h2, d, 4, r2); g.rotateY(ry * y); g.translate(x * y, yy, z); ekle(k, g, m); };
    const [ax, ay, az] = tn.ayna ?? [1.17, 1.46, .8], [kx, ky] = tn.kol_yer ?? [1.055, 1.17], ab = tn.ayna_boy ?? 1; ayna(.27 * ab, .21 * ab, .16 * ab, .075 * ab, ax, ay, az, tn.ayna_renk ?? 'boya', .15); ayna(.16, .07, .09, .03, ax - .15, ay - .1, az + .02, 'siyah'); for (const z of tn.kol) ayna(.05, .055, .24, .024, kx, ky, z, tn.kol_renk ?? 'siyah');
    if (tn.ray) { const L = tn.ray.map(([z, yy, x]) => new T.Vector3(x * y, yy, z)); ekle('tavan', new T.TubeGeometry(new T.CatmullRomCurve3(L, false, 'centripetal'), 40, .032, 12), 'ray'); } }
  MAT.ray ??= null; for (const kt of [A.katman.tavan]) kt.kati.forEach(a => { if (a.userData.m === 'ray') { a.userData.m = 'jant'; a.material = MAT.jant; } }); delete MAT.ray;
  // iç mekân dar gövdeye sığsın
  for (const [ad, s] of Object.entries(tn.ic ?? {koltuk: [.98, 1.12, .8, .22], gosterge: [.86, 1.2, .66, .38], taban: [.94, .85, .86, .24]})) { const kt = A.katman[ad]; kt.pivot.scale.set(s[0], s[1], s[2]); kt.merkez.y *= s[1]; kt.merkez.z *= s[2]; kt.merkez.y += s[3]; if (kt.isin) kt.isin.visible = false; } A.katman.motor.merkez.set(0, .72, 1.45); A.katman.motor.motor.g.scale.setScalar(1);
  if (tn.motor_yer) { const [x, y, z, s] = tn.motor_yer; A.katman.motor.merkez.set(x, y, z); A.katman.motor.motor.g.scale.setScalar(s); }
  if (tn.elektrikli) { const kt = A.katman.motor, e = evKur(), ic = kt.motor.g.parent; e.g.position.copy(kt.motor.g.position); ic.remove(kt.motor.g); ic.add(e.g); e.g.traverse(o => { if (o.isMesh) { o.material = o.material.clone(); o.material.clippingPlanes = [kesit]; } }); kt.motor = e; kt.merkez.set(0, .56, 1.12); }
  // tekerler
  const tg = tekerKur(tn, MAT, isin), {on, arka, y, iz, r} = tn.aks; for (const w of A.teker) { w.don.clear(); w.eksen.children.filter(c => c !== w.don).forEach(c => c.clear()); const sabit = w.eksen.children.find(c => c !== w.don); w.m.set(w.sol ? iz : -iz, y, w.on ? on : arka); w.r = r; w.bolum = {}; w.dg.scale.x = w.sol ? 1 : -1;
    for (const [tur, g] of Object.entries(tg)) { const m = {jant: 'jant', disk: 'celik', kaliper: 'mat', lastik: 'lastik'}[tur], a = new T.Mesh(g, MAT[m]); a.castShadow = a.receiveShadow = true; a.userData.m = m; (tur === 'kaliper' ? sabit : w.don).add(a); w.bolum[tur] = [a]; if (tur === 'lastik' || tur === 'jant') { const x = new T.Mesh(g, isin); x.renderOrder = 5; w.don.add(x); w.bolum[tur].push(x); } } }
  A.zemin = 0; A.cizim = 1; return A;
}
