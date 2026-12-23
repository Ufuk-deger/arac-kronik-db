// Arıza anlatan etkiler: damla, sızıntı, kurum, duman, akış okları, çatlak. Hepsi zamanın fonksiyonudur; hiçbiri önceki kareyi hatırlamaz.
import * as T from 'three';
import {sin, cos, PI, sik, yum, rnd} from './parcalar.js';
import {V} from './motor.js';

const S = o => new T.MeshStandardMaterial(o), B = o => new T.MeshBasicMaterial({toneMapped: false, ...o});
export const SIVI = {
  su: S({color: '#a9e6ff', roughness: .06, transparent: true, opacity: .86, emissive: '#2f9be0', emissiveIntensity: .35}), yag: S({color: '#e79a17', roughness: .07, transparent: true, opacity: .95, emissive: '#8a4a00', emissiveIntensity: .35}), kirli: S({color: '#2b1606', roughness: .1, emissive: '#1a0c02', emissiveIntensity: .3}),
  yakit: S({color: '#ffe27a', roughness: .08, transparent: true, opacity: .9, emissive: '#b98500', emissiveIntensity: .45}), kurum: S({color: '#0a0a0d', roughness: 1}), talas: S({color: '#fff1d0', roughness: .25, metalness: .9, emissive: '#ffb24a', emissiveIntensity: .5}),
};
export const RENK = {hava: '#bfe4ff', sicak: '#ff8a4a', akim: '#ffd23a', yag: '#ffb52e', su: '#8fdcff', yesil: '#7dffb0', kirmizi: '#ff4a30'};
const top = new T.SphereGeometry(1, 12, 9), hap = new T.CapsuleGeometry(1, 3.2, 4, 10), y1 = V(0, 1, 0), M4 = new T.Matrix4(), Q = new T.Quaternion(), P = V(), O = V(), YOK = new T.Matrix4().makeScale(0, 0, 0);
class Etki { constructor(fx, o) { this.o = o; o.visible = false; fx.add(o); (fx.userData.l ??= []).push(o); } }
const kume = (g, mt, n) => { const o = new T.InstancedMesh(g, mt, n); o.frustumCulled = false; return o; };

/** Düşen ya da fışkıran damlalar. yer: [x,y,z] ya da i → [x,y,z] · hiz: çıkış hızı · yay: hız dağılımı · g: yer çekimi (ağır çekim) */
export class Damla extends Etki {
  constructor(fx, n, mt, a) { super(fx, kume(top, mt, n)); Object.assign(this, {n, hiz: [0, 0, 0], yay: [.02, .02, .02], g: 1.1, omur: 1.1, boy: .006, yer: [0, 0, 0], ...a}); }
  kur(t, guc = 1) { this.o.visible = t > 0 && guc > 0; if (!this.o.visible) return; const {n, omur: L} = this; for (let i = 0; i < n; i++) { const D = L * (.75 + .5 * rnd(i + 3)), x = t - i / n * L; if (x < 0 || rnd(i * 3 + 1) > guc) { this.o.setMatrixAt(i, YOK); continue; } const tur = Math.floor(x / D), u = x - tur * D, r = k => rnd(i * 5.7 + tur * 3.3 + k) - .5, p = typeof this.yer === 'function' ? this.yer(i, tur) : this.yer, v = this.hiz.map((h, k) => h + 2 * this.yay[k] * r(k + 1)); P.set(p[0] + v[0] * u, p[1] + v[1] * u - .5 * this.g * u * u, p[2] + v[2] * u); O.set(v[0], v[1] - this.g * u, v[2]); const h = O.length(), uz = 1 + Math.min(1.6, h * 1.7), b = this.boy * (.65 + .7 * rnd(i + 11)) * Math.min(1, u / .12) * Math.min(1, (D - u) / .12); Q.setFromUnitVectors(y1, h > 1e-4 ? O.normalize() : y1); this.o.setMatrixAt(i, M4.compose(P, Q, V(b / Math.sqrt(uz), b * uz, b / Math.sqrt(uz)))); } this.o.instanceMatrix.needsUpdate = true; }
}
/** Yüzeyde yürüyen sızıntı: yol boyunca uzayan ıslak iz ve ucunda damla */
export class Serit extends Etki {
  constructor(fx, n, r, mt, {bas = .5} = {}) { const g = new T.Group(); super(fx, g); this.e = new T.CatmullRomCurve3(n.map(p => V(...p)), false, 'centripetal'); this.S = 70; const q = new T.TubeGeometry(this.e, this.S, r, 8), p = q.attributes.position; for (let i = 0; i <= this.S; i++) { const c = this.e.getPointAt(i / this.S), k = .55 + .45 * Math.abs(sin(i * .55) * sin(i * .23 + 1)) + (i < 4 ? .3 : 0); for (let j = 0; j <= 8; j++) { const a = i * 9 + j; p.setXYZ(a, c.x + (p.getX(a) - c.x) * k, c.y + (p.getY(a) - c.y) * k, c.z + (p.getZ(a) - c.z) * k); } } q.computeVertexNormals(); this.t = new T.Mesh(q, mt); this.u = new T.Mesh(top, mt); this.r = r; g.add(this.t, this.u); this.t.castShadow = true; }
  kur(u) { this.o.visible = u > .002; if (!this.o.visible) return; u = Math.min(1, u); this.t.geometry.setDrawRange(0, Math.floor(u * this.S) * 48); this.u.position.copy(this.e.getPointAt(Math.floor(u * this.S) / this.S)); this.u.scale.setScalar(this.r * 1.35); }
}
/** Yüzeyde büyüyen öbekler (kurum, karbon). nokta: i → [x, y, z, yarıçap] */
export class Obek extends Etki {
  constructor(fx, n, mt, nokta) { super(fx, kume(new T.IcosahedronGeometry(1, 1), mt, n)); this.o.castShadow = this.o.receiveShadow = true; this.l = [...Array(n)].map((_, i) => nokta(i)); }
  kur(u) { this.o.visible = u > .002; if (!this.o.visible) return; this.l.forEach(([x, y, z, r], i) => { const k = r * yum((u * 1.35 - .35 * rnd(i + 2)) / 1); Q.setFromEuler(new T.Euler(i, i * 2.3, i * .7)); this.o.setMatrixAt(i, k > 0 ? M4.compose(P.set(x, y, z), Q, V(k, k * (.7 + .5 * rnd(i)), k)) : YOK); }); this.o.instanceMatrix.needsUpdate = true; }
}
let dumanTx; const dumanDoku = () => dumanTx ??= (() => { const k = Object.assign(document.createElement('canvas'), {width: 64, height: 64}), d = k.getContext('2d'), g = d.createRadialGradient(32, 32, 0, 32, 32, 32); [[0, .9], [.4, .5], [.75, .13], [1, 0]].forEach(([u, a]) => g.addColorStop(u, `rgba(255,255,255,${a})`)); d.fillStyle = g; d.fillRect(0, 0, 64, 64); return new T.CanvasTexture(k); })();
/** Duman, buhar ya da kaçan hava */
export class Duman extends Etki {
  constructor(fx, n, renk, a) { const g = new T.Group(); super(fx, g); Object.assign(this, {yer: [0, 0, 0], hiz: [0, .12, 0], yay: [.03, .02, .03], omur: 1.4, boy: [.012, .07], guc: .4, ...a}); this.k = [...Array(n)].map(() => { const s = new T.Sprite(new T.SpriteMaterial({map: dumanDoku(), color: renk, transparent: true, depthWrite: false})); s.renderOrder = 7; g.add(s); return s; }); }
  kur(t, guc = 1) { this.o.visible = t > 0 && guc > .01; if (!this.o.visible) return; const n = this.k.length, L = this.omur; this.k.forEach((s, i) => { const x = t - i / n * L; s.visible = x > 0; if (x <= 0) return; const tur = Math.floor(x / L), u = x / L - tur, r = k => rnd(i * 4.1 + tur * 2.7 + k) - .5, p = typeof this.yer === 'function' ? this.yer(i, tur) : this.yer, z = u * L * (1 - .3 * u); s.position.set(...p.map((q, k) => q + (this.hiz[k] + 2 * this.yay[k] * r(k)) * z)); s.scale.setScalar(this.boy[0] + (this.boy[1] - this.boy[0]) * Math.sqrt(u)); s.material.opacity = this.guc * guc * Math.min(1, u * 7) * Math.pow(1 - u, 1.3); s.material.rotation = i + u; }); }
}
/** Bir hat boyunca akan parlak kapsüller: hava, yağ, su, akım. u1: akışın ulaştığı yer (0-1) */
export class Akis extends Etki {
  constructor(fx, n, renk, yol, {r = .0032, kapali = false} = {}) { super(fx, kume(hap, B({color: renk, transparent: true, opacity: .95, depthTest: true}), n)); this.e = new T.CatmullRomCurve3(yol.map(p => V(...p)), kapali, 'centripetal'); this.n = n; this.r = r; this.o.renderOrder = 4; }
  kur(t, {hiz = .3, u0 = 0, u1 = 1, guc = 1, renk, ustte} = {}) { this.o.visible = guc > .01 && u1 > u0; if (!this.o.visible) return; if (renk) this.o.material.color.set(renk); this.o.material.depthTest = !ustte; for (let i = 0; i < this.n; i++) { const s = ((i / this.n + t * hiz) % 1 + 1) % 1, k = sik((s - u0) / .04) * sik((u1 - s) / .04) * guc; if (k <= 0) { this.o.setMatrixAt(i, YOK); continue; } this.e.getPointAt(s, P); this.e.getTangentAt(s, O); Q.setFromUnitVectors(y1, O); const r = this.r * k; this.o.setMatrixAt(i, M4.compose(P, Q, V(r, r, r))); } this.o.instanceMatrix.needsUpdate = true; }
}
/** Yüzeyde yürüyen çatlak; dallar: nokta dizileri */
export class Catlak extends Etki {
  constructor(fx, dallar, r = .0019) { const g = new T.Group(); super(fx, g); this.m = B({color: '#1c0b03'}); this.d = dallar.map((l, i) => { const e = new T.CatmullRomCurve3(l.map(p => V(...p)), false, 'catmullrom', .1), o = new T.Mesh(new T.TubeGeometry(e, 40, r * (i ? .7 : 1), 6), this.m); g.add(o); return o; }); }
  kur(u, renk) { this.o.visible = u > .003; if (renk) this.m.color.copy(renk).multiplyScalar(1.25); this.d.forEach((o, i) => o.geometry.setDrawRange(0, Math.floor(sik(u * 1.5 - i * .25) * 40) * 36)); }
}
/** Tek parça: göster/gizle, yer, ölçek. Sahneye özgü küçük parçalar (alev, püskürme, sıvı yüzeyi) */
export class Parca extends Etki { constructor(fx, geo, mt, yer = [0, 0, 0]) { super(fx, new T.Mesh(geo, mt)); this.o.position.set(...yer); this.o.material = mt; } kur(ac, f) { this.o.visible = ac; if (ac) f?.(this.o); } }
export const parlak = (renk, a = 1, ek = {}) => B({color: renk, transparent: true, opacity: a, depthWrite: false, blending: T.AdditiveBlending, ...ek});
export const gizle = fx => fx.userData.l?.forEach(o => { o.visible = false; });
