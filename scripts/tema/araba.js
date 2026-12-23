// Araba: orijinal modelin parçaları katmanlara ayrılır (kaput, kapı, koltuk, tekerlek...). Her katman kendi başına havalanıp yerine oturabilir.
import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {mergeGeometries, mergeVertices} from 'three/addons/utils/BufferGeometryUtils.js';
import {MeshoptSimplifier} from './node_modules/meshoptimizer/meshopt_simplifier.module.js';
import {motorKur} from './parcalar.js';

export const kesit = new T.Plane(new T.Vector3(0, 0, -1), 99), kesit2 = new T.Plane(new T.Vector3(0, 0, 1), 99);   // kesit: bütün araba · kesit2: arıza sahnesinde katı kalan katman
const S = (o) => new T.MeshStandardMaterial(o);
export const MAT = {
  boya: new T.MeshPhysicalMaterial({color: '#ff4a1c', roughness: .42, metalness: .08, clearcoat: 1, clearcoatRoughness: .04}),
  siyah: S({color: '#141210', roughness: .22}), mat: S({color: '#24201d', roughness: .75}), lastik: S({color: '#1b1917', roughness: .82, envMapIntensity: .7}), jant: S({color: '#e4e0da', roughness: .34, metalness: .45, envMapIntensity: 1.3}),
  cam: S({color: '#0e1013', roughness: .04, metalness: .1, transparent: true, opacity: .8, envMapIntensity: 1.3}), deri: S({color: '#efe4d3', roughness: .6}), celik: S({color: '#c9c7c3', roughness: .3, metalness: .95}),
  far: S({color: '#fff', roughness: .2, emissive: '#fff4dc', emissiveIntensity: 1}), stop: S({color: '#c40d08', roughness: .25, emissive: '#ff1a08', emissiveIntensity: .6}),
};
for (const m of Object.values(MAT)) { m.clippingPlanes = [kesit]; m.side = T.DoubleSide; }
export const SERBEST = Object.fromEntries(Object.entries(MAT).map(([k, m]) => { const c = m.clone(); c.clippingPlanes = [kesit2]; c.clipShadows = true; return [k, c]; }));
export const isin = new T.ShaderMaterial({transparent: true, depthWrite: false, uniforms: {renk: {value: new T.Color('#fff')}, sinir: {value: 99}, guc: {value: 1}, odY: {value: new T.Vector3()}, odK: {value: new T.Vector4(.3, .9, 3, 0)}},
  vertexShader: 'varying vec3 n,v,wq;varying float z;void main(){vec4 w=modelMatrix*vec4(position,1.);z=w.z;wq=w.xyz;vec4 p=viewMatrix*w;n=normalMatrix*normal;v=-p.xyz;gl_Position=projectionMatrix*p;}',
  fragmentShader: 'uniform vec3 renk,odY;uniform vec4 odK;uniform float sinir,guc;varying vec3 n,v,wq;varying float z;void main(){if(z<sinir)discard;float f=pow(1.-abs(dot(normalize(n),normalize(v))),2.6);float k=smoothstep(.2,0.,z-sinir);gl_FragColor=vec4(renk*(1.+k*1.5),clamp(.022+f*.5+k*.75,0.,1.)*guc*mix(1.,smoothstep(odK.x,odK.y,distance(wq,odY))*smoothstep(.62,1.06,v.z/odK.z),odK.w));}'});

// ad: [kalkış yönü, dönüş]. Dikey kadraja uysun diye araba yukarı doğru açılır.
const KATMAN = {
  etek: [[0, .72, 0], [0, 0, 0]], sasi: [[0, .98, 0], [0, 0, 0]], taban: [[0, 1.36, 0], [0, 0, 0]], motor: [[0, 1.55, .45], [0, .5, 0]], koltuk: [[0, 1.95, -.05], [.1, 0, 0]], gosterge: [[0, 2.0, .3], [-.25, 0, 0]],
  kafes: [[0, 2.35, 0], [0, 0, 0]], kapiL: [[.62, 1.75, 0], [0, .25, -.28]], kapiR: [[-.62, 1.75, 0], [0, -.25, .28]], kaput: [[0, 2.2, .5], [-.38, 0, 0]], arka: [[0, 2.1, -.5], [.3, 0, 0]],
  direk: [[0, 2.75, 0], [0, 0, 0]], oncam: [[0, 2.85, .45], [-.3, 0, 0]], tavan: [[0, 3.35, -.05], [.08, 0, 0]],
};
const katmani = z => { const v = z.find(n => /^BodyHood$|^BodyDoor[LR]Color1$|^BodyRearPanelsColor1$/.test(n)); if (v) return {BodyHood: 'kaput', BodyDoorLColor1: 'kapiL', BodyDoorRColor1: 'kapiR', BodyRearPanelsColor1: 'arka'}[v];
  const n = z[0]; if (/RoofPanel/.test(n)) return 'tavan'; if (/Windshield/.test(n)) return 'oncam'; if (/Pillar/.test(n)) return 'direk'; if (/Cage/.test(n)) return 'kafes'; if (/Seats/.test(n)) return 'koltuk'; if (/Steering|Dash/.test(n)) return 'gosterge'; if (/PanelsColor2/.test(n)) return 'etek'; if (/^Interior/.test(n)) return 'taban'; return 'sasi'; };
const malzeme = n => /Headlights/.test(n) ? 'far' : /Taillights$|Turnsignals/.test(n) ? 'stop' : /Gasket/.test(n) ? 'mat' : /^Body(Windshield|Rearwindow|WindowsRearSides|Door[LR]Window|RoofPanel)$/.test(n) ? 'cam' : /^Body(Hood|Door[LR](Color1|MirrorColor1)|RearPanelsColor1|Pillars)$/.test(n) ? 'boya' : /SeatsColor1/.test(n) ? 'deri' : /SeatsColor2/.test(n) ? 'boya' : /Cage|Cylinder|Handle/.test(n) ? 'celik' : /^Body(PanelsColor2|Door[LR](Color2|MirrorColor2)|HoodTopgrill|TaillightsPanels)$/.test(n) ? 'siyah' : 'mat';

const sade = o => { let g = o.geometry.clone(); for (const k of Object.keys(g.attributes)) if (k !== 'position' && k !== 'normal') g.deleteAttribute(k); g.morphAttributes = {}; g = mergeVertices(g, 1e-4);
  const n = g.index.count; if (n > 3000) { const p = new Float32Array(g.attributes.position.array), q = new Float32Array(g.attributes.normal.array), [ix] = MeshoptSimplifier.simplifyWithAttributes(new Uint32Array(g.index.array), p, 3, q, 3, [.6, .6, .6], null, Math.floor(n * .42 / 3) * 3, .012); g.setIndex(new T.BufferAttribute(ix, 1)); }
  return g.toNonIndexed().applyMatrix4(o.matrixWorld); };
/** Alan ağırlıklı ortalama yüzey yönü: disk biçimli parçada aks yönünü verir. Modelde ön tekerler kırık durduğu için dünya eksenine güvenilmez. */
function aks(g) { const p = g.attributes.position, a = new T.Vector3(), b = new T.Vector3(), c = new T.Vector3(), s = new T.Vector3(); for (let i = 0; i < p.count; i += 3) { a.fromBufferAttribute(p, i); b.fromBufferAttribute(p, i + 1).sub(a); c.fromBufferAttribute(p, i + 2).sub(a); b.cross(c); s.addScaledVector(b, Math.sign(b.x) || 1); } return s.normalize(); }

export async function arabaKur(url) {
  await MeshoptSimplifier.ready; MeshoptSimplifier.useExperimentalFeatures = true; const s = (await new GLTFLoader().loadAsync(url)).scene; s.updateMatrixWorld(true);
  const kok = new T.Group(), govde = new T.Group(), k = {}, tk = {}; kok.add(govde);
  s.traverse(o => { if (!o.isMesh || /Emblem|Plate|Wiper|^Engine/.test(o.name)) return; const z = []; for (let p = o; p; p = p.parent) z.push(p.name); const w = z.find(n => /^Wheel(Front|Rear)[LR]$/.test(n));
    if (w) { (tk[w] ??= []).push([/Rim/.test(o.name) ? 'jant' : /Disc/.test(o.name) ? 'disk' : /Pad/.test(o.name) ? 'kaliper' : 'lastik', sade(o)]); return; } const kt = katmani(z), m = malzeme(o.name); ((k[kt] ??= {})[m] ??= []).push(sade(o)); });
  const katman = {}, solid = (g, m, ata) => { const a = new T.Mesh(g, MAT[m]); a.castShadow = a.receiveShadow = true; a.userData.m = m; ata.add(a); return a; };
  for (const [ad, [yon, don]] of Object.entries(KATMAN)) {
    const pivot = new T.Group(), ic = new T.Group(); pivot.add(ic); govde.add(pivot); const kt = {ad, pivot, yon: new T.Vector3(...yon), don: new T.Euler(...don), kati: [], isin: null, tekrar: ad.charCodeAt(1)}; katman[ad] = kt;
    if (ad === 'motor') { const m = motorKur(); m.g.scale.setScalar(.92); m.g.position.set(0, .33, 1.62); ic.add(m.g); kt.motor = m; kt.merkez = new T.Vector3(0, .33, 1.62); pivot.position.copy(kt.merkez); ic.position.copy(kt.merkez).negate(); m.g.traverse(o => { if (o.isMesh) { o.material = o.material.clone(); o.material.clippingPlanes = [kesit]; } }); continue; }
    const hepsi = []; for (const [m, gs] of Object.entries(k[ad] ?? {})) { const g = mergeGeometries(gs); kt.kati.push(solid(g, m, ic)); if (!['deri', 'celik'].includes(m) && !['taban', 'gosterge', 'koltuk', 'kafes'].includes(ad)) hepsi.push(g); }
    const kutu = new T.Box3(); kt.kati.forEach(a => { a.geometry.computeBoundingBox(); kutu.union(a.geometry.boundingBox); }); kt.kutu = kutu; kt.merkez = kutu.getCenter(new T.Vector3()); pivot.position.copy(kt.merkez); ic.position.copy(kt.merkez).negate(); kt.ic = ic;
    if (hepsi.length) { kt.isin = new T.Mesh(mergeGeometries(hepsi), isin); kt.isin.renderOrder = 5; ic.add(kt.isin); }
  }
  const teker = []; let zemin = 9;
  for (const [ad, l] of Object.entries(tk)) {
    const disk = l.find(x => x[0] === 'disk')[1], q = new T.Quaternion().setFromUnitVectors(aks(disk), new T.Vector3(1, 0, 0)), las = mergeGeometries(l.filter(x => x[0] === 'lastik').map(x => x[1])); las.computeBoundingBox(); const m = las.boundingBox.getCenter(new T.Vector3());
    const dg = new T.Group(), eksen = new T.Group(), don = new T.Group(), sabit = new T.Group(); eksen.add(don, sabit); dg.add(eksen); dg.position.copy(m); kok.add(dg); const w = {ad, dg, eksen, don, m, sol: m.x > 0, on: m.z > 0, bolum: {}};
    for (const [tur, g] of l) { g.translate(-m.x, -m.y, -m.z).applyQuaternion(q); const a = solid(g, {jant: 'jant', disk: 'celik', kaliper: 'boya', lastik: 'lastik'}[tur], tur === 'kaliper' ? sabit : don); (w.bolum[tur] ??= []).push(a); if (tur !== 'kaliper' && tur !== 'disk') { const x = new T.Mesh(g, isin); x.renderOrder = 5; don.add(x); w.bolum[tur].push(x); } if (tur === 'lastik') { g.computeBoundingBox(); w.r = g.boundingBox.max.y; } }
    zemin = Math.min(zemin, m.y - w.r); teker.push(w);
  }
  return {kok, govde, katman, teker, zemin, vurgula(adlar) { for (const kt of Object.values(katman)) for (const a of kt.kati) a.material = (adlar.includes(kt.ad) ? SERBEST : MAT)[a.userData.m]; }, SERBEST};
}
