// Arızalı parçalar: arabanın içinde duran, zamanla hareket eden basit 3B nesneler. Her üretici {grup, oynat(lt)} döndürür.
import * as T from 'three';

const AK = new T.MeshStandardMaterial({color: '#fff6ee', roughness: .38});
const KOYU = new T.MeshStandardMaterial({color: '#1d120d', roughness: .45});
const m = (geo, mat = AK, x = 0, y = 0, z = 0) => { const o = new T.Mesh(geo, mat); o.position.set(x, y, z); o.castShadow = true; return o; };
const silindir = (r, b, mat, x, y, z, eksen = 'z', n = 40) => { const o = m(new T.CylinderGeometry(r, r, b, n), mat, x, y, z); if (eksen === 'z') o.rotation.x = Math.PI / 2; if (eksen === 'x') o.rotation.z = Math.PI / 2; return o; };
const kutu = (a, b, c, mat, x, y, z, r = .03) => {
  const s = new T.Shape(), w = a / 2 - r, h = b / 2 - r;
  s.moveTo(-w, -h - r); s.lineTo(w, -h - r); s.absarc(w, -h, r, -Math.PI / 2, 0); s.lineTo(w + r, h); s.absarc(w, h, r, 0, Math.PI / 2);
  s.lineTo(-w, h + r); s.absarc(-w, h, r, Math.PI / 2, Math.PI); s.lineTo(-w - r, -h); s.absarc(-w, -h, r, Math.PI, Math.PI * 1.5);
  const g = new T.ExtrudeGeometry(s, {depth: c - 2 * r * .5, bevelSize: r * .5, bevelThickness: r * .5, bevelSegments: 3}); g.translate(0, 0, -c / 2 + r * .5);
  return m(g, mat, x, y, z);
};

function disli(r, dis, kalinlik, mat) {
  const s = new T.Shape(), h = r * .17, a = Math.PI * 2 / dis;
  for (let i = 0; i < dis; i++) for (const [k, rr] of [[-.27, r - h], [-.15, r + h * .35], [.15, r + h * .35], [.27, r - h]]) {
    const t = (i + k) * a, p = [rr * Math.cos(t), rr * Math.sin(t)]; i + k < 0 && k === -.27 ? s.moveTo(...p) : s.lineTo(...p);
  }
  s.closePath();
  for (let i = 0; i < 5; i++) { const t = i * Math.PI * 2 / 5, d = new T.Path(); d.absarc(r * .5 * Math.cos(t), r * .5 * Math.sin(t), r * .15, 0, Math.PI * 2); s.holes.push(d); }
  const g = new T.ExtrudeGeometry(s, {depth: kalinlik, bevelSize: r * .02, bevelThickness: r * .02, bevelSegments: 2, curveSegments: 20}); g.translate(0, 0, -kalinlik / 2);
  const o = new T.Group(); o.add(m(g, mat)); o.add(silindir(r * .2, kalinlik * 2.2, mat === AK ? KOYU : AK, 0, 0, 0)); return o;
}

function motor() {
  const g = new T.Group();
  g.add(kutu(.62, .34, .44, AK, 0, 0, 0)); g.add(kutu(.56, .12, .36, AK, 0, .25, 0)); g.add(kutu(.5, .07, .28, KOYU, 0, .345, 0)); g.add(kutu(.52, .12, .34, KOYU, 0, -.23, 0));
  for (let i = 0; i < 4; i++) { const x = -.195 + i * .13; g.add(silindir(.03, .1, AK, x, .4, 0, 'y', 20)); const b = m(new T.TorusGeometry(.12, .026, 12, 24, Math.PI * .75), AK, x, .1, .2); b.rotation.y = -Math.PI / 2; b.rotation.x = 0; g.add(b); }
  return g;
}

const damlaGeo = (() => { const p = []; for (let i = 0; i <= 24; i++) { const t = i / 24 * Math.PI; p.push(new T.Vector2(.5 * Math.sin(t) * Math.pow(Math.sin(t / 2), 1.6), .72 * Math.cos(t))); } return new T.LatheGeometry(p.reverse(), 24); })();
function damlalar(n, mat, {x = .3, z = .3, ust = .5, alt = -.4, boy = .09, hiz = 1}) {
  const g = new T.Group(); g.userData.damla = 1; const d = [...Array(n)].map((_, i) => { const o = m(damlaGeo, mat); const f = (i * .618) % 1; o.userData = {f, x: ((i * .37) % 1 - .5) * 2 * x, z: ((i * .73) % 1 - .5) * 2 * z, b: boy * (.7 + .5 * ((i * .41) % 1))}; g.add(o); return o; });
  const oynat = t => d.forEach(o => { const u = (t * hiz * .7 + o.userData.f) % 1, b = o.userData.b * Math.min(1, u * 6) * Math.min(1, (1 - u) * 9); o.position.set(o.userData.x, ust + (alt - ust) * u * u, o.userData.z); o.scale.setScalar(Math.max(.001, b)); });
  return {grup: g, oynat};
}

export const PARCALAR = {
  vites() {
    const g = new T.Group(), a = disli(.3, 20, .1, AK), b = disli(.18, 12, .1, KOYU), c = disli(.225, 15, .1, AK);
    b.position.set(.455, .12, 0); c.position.set(-.35, .36, 0); g.add(a, b, c); g.rotation.y = .15;
    return {grup: g, oynat: t => { const tak = Math.sin(t * 9) * .05 * (Math.sin(t * 2.1) > .3 ? 1 : 0), w = t * 1.1 + tak; a.rotation.z = w; b.rotation.z = -w * 20 / 12 + .14; c.rotation.z = -w * 20 / 15 + .1; }};
  },
  motor() { const g = motor(); return {grup: g, oynat: t => { g.position.y = Math.sin(t * 5) * .006; }}; },
  titresim() { const g = motor(), s = new T.Group(); s.add(g); return {grup: s, oynat: t => { const k = .5 + .5 * Math.sin(t * 1.9); g.position.set(Math.sin(t * 47) * .018 * k, Math.sin(t * 39) * .014 * k, 0); g.rotation.z = Math.sin(t * 43) * .022 * k; }}; },
  zincir() {
    const g = new T.Group(), a = disli(.2, 22, .08, AK), b = disli(.13, 14, .08, AK), n = 46, L = [];
    a.position.y = .26; b.position.y = -.26; g.add(a, b);
    const r1 = .235, r2 = .165, D = .52, f = Math.asin((r1 - r2) / D), yol = new T.CurvePath();
    const P = (r, c, t) => new T.Vector3(r * Math.cos(t), c + r * Math.sin(t), 0), yay = (r, c, t0, t1) => { const p = []; for (let i = 0; i <= 24; i++) p.push(P(r, c, t0 + (t1 - t0) * i / 24)); return new T.CatmullRomCurve3(p); };
    yol.add(yay(r1, .26, -f, Math.PI + f)); yol.add(new T.LineCurve3(P(r1, .26, Math.PI + f), P(r2, -.26, Math.PI + f))); yol.add(yay(r2, -.26, Math.PI + f, Math.PI * 2 - f)); yol.add(new T.LineCurve3(P(r2, -.26, -f), P(r1, .26, -f)));
    for (let i = 0; i < n; i++) { const k = m(new T.BoxGeometry(.028, .034, .085), KOYU); L.push(k); g.add(k); }
    return {grup: g, oynat: t => { a.rotation.z = t * 1.4; b.rotation.z = t * 1.4 * 22 / 14; L.forEach((k, i) => { const u = (i / n + t * .19) % 1, p = yol.getPointAt(u), q = yol.getTangentAt(u); k.position.copy(p); k.rotation.z = Math.atan2(q.y, q.x) + Math.PI / 2; }); }};
  },
  pompa() {
    const g = new T.Group(), c = new T.Group(); g.add(silindir(.27, .12, AK, 0, 0, 0)); g.add(silindir(.21, .13, KOYU, 0, 0, .01)); g.add(silindir(.085, .34, AK, .24, .2, -.02, 'x'));
    for (let i = 0; i < 6; i++) { const k = kutu(.045, .15, .06, AK, 0, .105, 0, .012), h = new T.Group(); h.rotation.z = i * Math.PI / 3; h.add(k); c.add(h); } c.add(silindir(.05, .12, AK, 0, 0, 0)); c.position.z = .07; g.add(c);
    const d = damlalar(7, AK, {x: .16, z: .02, ust: -.22, alt: -.75, boy: .1}); g.add(d.grup); return {grup: g, oynat: t => { c.rotation.z = -t * 3; d.oynat(t); }};
  },
  su() {
    const g = new T.Group(), y = m(new T.CircleGeometry(.62, 64, 0, Math.PI * 2), new T.MeshStandardMaterial({color: '#fff6ee', roughness: .12, transparent: true, opacity: .82, side: 2})); y.rotation.x = -Math.PI / 2; g.add(y);
    const d = damlalar(16, AK, {x: .42, z: .42, ust: .72, alt: 0, boy: .085, hiz: 1.2}); g.add(d.grup); const p = y.geometry.attributes.position;
    return {grup: g, oynat: t => { for (let i = 0; i < p.count; i++) p.setZ(i, .012 * Math.sin(p.getX(i) * 9 + t * 4) + .012 * Math.cos(p.getY(i) * 7 - t * 3)); y.geometry.computeVertexNormals(); y.position.y = -.08 + .1 * Math.min(1, t / 4); y.scale.setScalar(.45 + .55 * Math.min(1, t / 5)); d.oynat(t); }};
  },
  yag() { const g = motor(), s = new T.Group(); s.add(g); const d = damlalar(6, KOYU, {x: .2, z: .1, ust: -.3, alt: -.72, boy: .13, hiz: .8}); s.add(d.grup); return {grup: s, oynat: d.oynat}; },
  ekran() {
    const g = new T.Group(); g.add(kutu(.62, .4, .04, KOYU, 0, 0, 0, .035)); const s = [0, 1, 2, 3].map(i => m(new T.PlaneGeometry(.5, .05), new T.MeshBasicMaterial({color: '#fff6ee'}), 0, .12 - i * .08, .024)); g.add(...s);
    return {grup: g, oynat: t => { const f = (t * .8) % 1; s.forEach((k, i) => { k.visible = f < .72 || (Math.floor(t * 14) + i) % 3 === 0; k.scale.x = [.9, .6, .75, .4][i]; k.position.x = -.25 * (1 - k.scale.x) + (f > .6 ? .05 * Math.sin(t * 60 + i * 2) : 0); }); }};
  },
  aku() {
    const g = new T.Group(); g.add(kutu(.56, .36, .34, AK, 0, 0, 0)); g.add(kutu(.58, .06, .36, KOYU, 0, .2, 0, .015)); g.add(silindir(.045, .09, AK, -.17, .27, 0, 'y')); g.add(silindir(.045, .09, AK, .17, .27, 0, 'y'));
    const s = new T.Shape([[.04, .13], [-.09, -.02], [-.01, -.02], [-.04, -.13], [.09, .02], [.01, .02]].map(p => new T.Vector2(...p))), y = m(new T.ExtrudeGeometry(s, {depth: .02, bevelEnabled: false}), KOYU, 0, -.02, .175); g.add(y);
    return {grup: g, oynat: t => { y.visible = (t * 1.3) % 1 < .7; }};
  },
  klima() { const g = new T.Group(), c = new T.Group(); g.add(m(new T.TorusGeometry(.3, .045, 20, 60), AK)); for (let i = 0; i < 7; i++) { const h = new T.Group(), k = kutu(.1, .22, .015, AK, 0, .15, 0, .006); k.rotation.y = .6; h.rotation.z = i * Math.PI * 2 / 7; h.add(k); c.add(h); } c.add(silindir(.07, .08, KOYU, 0, 0, 0)); g.add(c); return {grup: g, oynat: t => { c.rotation.z = -t * 2.2 - Math.sin(t * 2) * .6; }}; },
  turbo() {
    const g = new T.Group(), p = []; for (let i = 0; i <= 60; i++) { const t = i / 60 * Math.PI * 1.9, r = .2 + .05 * i / 60; p.push(new T.Vector3(r * Math.cos(t), r * Math.sin(t), 0)); } p.push(new T.Vector3(.27, -.32, 0).add(new T.Vector3(0, .1, 0)), new T.Vector3(.27, -.4, 0));
    g.add(m(new T.TubeGeometry(new T.CatmullRomCurve3(p), 90, .085, 20), AK)); g.add(silindir(.15, .12, KOYU, 0, 0, .02)); const c = new T.Group(); for (let i = 0; i < 9; i++) { const h = new T.Group(), k = kutu(.02, .11, .05, AK, 0, .08, 0, .005); k.rotation.y = .5; h.rotation.z = i * Math.PI * 2 / 9; h.add(k); c.add(h); } c.position.z = .09; g.add(c);
    return {grup: g, oynat: t => { c.rotation.z = -t * 6; }};
  },
};

// Parçanın arabadaki yeri, büyüklüğü ve kameranın bakışı: az = yatay açı, el = yükseklik, d = uzaklık
export const YER = {
  vites: {k: [0, .52, 1.0], s: .95, ry: .95, az: .95, el: .2, d: 5.9}, motor: {k: [0, .52, 1.75], s: 1.15, az: .55, el: .34, d: 5.8},
  titresim: {k: [0, .52, 1.75], s: 1.15, az: -.6, el: .3, d: 5.8}, zincir: {k: [0, .62, 1.95], s: 1.15, ry: .15, az: .35, el: .16, d: 5.4},
  pompa: {k: [0, .72, 1.9], s: 1.15, ry: -.35, az: -.5, el: .2, d: 5.5, boy: .56, kay: .1}, su: {sabit: 1, kay: -.28, k: [0, .28, -.1], s: 1, az: .95, el: .42, d: 6.8},
  yag: {k: [0, .62, 1.75], s: 1.1, az: .7, el: .14, d: 5.8, boy: .56, kay: .1}, ekran: {k: [0, .85, .95], s: 1.15, ry: Math.PI, az: 2.65, el: .3, d: 5.6},
  aku: {k: [.25, .6, 1.8], s: 1.1, ry: .3, az: .5, el: .3, d: 5.6}, klima: {k: [0, .55, 2.05], s: 1.15, az: -.4, el: .16, d: 5.5}, turbo: {k: [.1, .62, 1.85], s: 1.15, ry: .3, az: .6, el: .22, d: 5.4},
  kapi: {ag: 'kapi', k: [.95, .6, .15], az: 1.25, el: .16, d: 8.4}, boya: {ag: 'boya', k: [.6, .6, .6], az: 1.0, el: .24, d: 9},
  far: {ag: 'far', k: [0, .72, 2.1], az: .25, el: .16, d: 8.2}, tavan: {ag: 'tavan', k: [0, 1.1, -.05], az: .7, el: .62, d: 6.6},
};
