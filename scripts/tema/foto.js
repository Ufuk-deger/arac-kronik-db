// Gerçek fotoğraf: arka planı silinmiş araç, derinlik haritasıyla kabartılmış bir yüzeye giydirilir. Kesim çokgenleriyle parçalara ayrılıp toplanabilir.
import * as T from 'three';

const vs = `varying vec2 u;varying float z;void main(){u=uv;vec4 w=modelMatrix*vec4(position,1.);z=w.z;gl_Position=projectionMatrix*viewMatrix*w;}`;
// ters(): isleme.js sondaki ton eğrisini geri alır; fotoğrafın renkleri ekranda olduğu gibi çıkar
const fs = `uniform sampler2D resim,maske;uniform float sinir,serit,guc,golge;uniform vec3 cizgi;varying vec2 u;varying float z;
vec3 ters(vec3 c){float n=max(c.r,max(c.g,c.b)),s=.76,D=.24;if(n>s){float p=D*D/max(1.-n,.03)-D+s;c*=p/n;}float m=min(c.r,min(c.g,c.b));return c+(m>=.04?.04:sqrt(m/6.25)-m);}
void main(){vec4 c=texture2D(resim,u);float a=c.a*texture2D(maske,u).r*guc;if(a<.012||z>sinir)discard;vec3 q=pow(c.rgb,vec3(2.2));float l=dot(q,vec3(.3,.6,.1)),b=exp(-pow((u.x+u.y*.35-serit)*7.,2.));q+=b*(.05+.5*l);q*=golge;
float k=smoothstep(.22,0.,sinir-z);gl_FragColor=vec4(ters(q)+cizgi*k*1.6,a);}`;

const yukle = u => new T.TextureLoader().loadAsync(u);
/** Çokgenlerden parça maskeleri: sonraki çokgen öncekinin üstünde sayılır, kalan yer 'sasi' olur. */
function maskeler(kesim, en, boy) {
  const w = 1024, h = Math.round(w * boy / en), yeni = () => { const k = Object.assign(document.createElement('canvas'), {width: w, height: h}); return [k, k.getContext('2d')]; };
  const ciz = (d, p) => { d.beginPath(); p.forEach(([x, y], i) => i ? d.lineTo(x * w, y * h) : d.moveTo(x * w, y * h)); d.closePath(); d.fill(); };
  const hepsi = [{ad: 'sasi', p: [[0, 0], [1, 0], [1, 1], [0, 1]]}, ...kesim];
  return hepsi.map((k, i) => { const [kn, d] = yeni(); d.fillStyle = '#000'; d.fillRect(0, 0, w, h); d.fillStyle = '#fff'; ciz(d, k.p); d.fillStyle = '#000'; hepsi.slice(i + 1).forEach(s => ciz(d, s.p)); const t = new T.CanvasTexture(kn); t.colorSpace = T.NoColorSpace; const xs = k.p.map(p => p[0]), ys = k.p.map(p => p[1]);
    return {...k, t, m: i ? [(Math.min(...xs) + Math.max(...xs)) / 2, (Math.min(...ys) + Math.max(...ys)) / 2] : [.5, .6]}; });
}
// Yerel eksenler: x ekranda sağ, y yukarı, z kameraya doğru
const AYRIL = {sasi: [[0, .55, 0], [0, 0, 0]], etek: [[0, .2, .8], [0, 0, 0]], teker: [[0, -.12, .7], [0, 0, 0]], kapiL: [[0, 1.0, 1.2], [0, .1, -.1]], kapiR: [[0, 1.25, .8], [0, .1, .08]], kaput: [[0, 1.75, .5], [-.3, 0, .06]], arka: [[0, 1.6, -.2], [0, 0, -.08]], direk: [[0, 2.2, 0], [0, 0, 0]], oncam: [[0, 2.35, .3], [-.2, 0, -.05]], tavan: [[0, 3.0, 0], [.1, 0, .04]]};

export async function fotoKur(f, zemin) {
  const [resim, der] = await Promise.all([yukle(f.resim), yukle(f.derinlik)]); resim.colorSpace = T.NoColorSpace; resim.anisotropy = 8; resim.generateMipmaps = true; resim.minFilter = T.LinearMipmapLinearFilter;
  const dk = Object.assign(document.createElement('canvas'), {width: 512, height: 512}), dc = dk.getContext('2d', {willReadFrequently: true}); dc.drawImage(der.image, 0, 0, 512, 512); const dv = dc.getImageData(0, 0, 512, 512).data, derin = (u, v) => dv[(Math.min(511, Math.round(v * 511)) * 512 + Math.min(511, Math.round(u * 511))) * 4] / 255;
  const G = f.genislik, O = f.boy / f.en, R = f.kabartma ?? 1.9, D = 13.7, hy = .55, yer = f.yer ?? .985;
  const nokta = (u, v) => { const z = (derin(u, v) - .5) * R, k = (D - z) / D; return new T.Vector3((u - .5) * G * k, hy + ((yer - v) * G * O + zemin - hy) * k, z); };
  const nx = 150, ny = Math.round(nx * O), geo = new T.PlaneGeometry(1, 1, nx, ny), p = geo.attributes.position, uv = geo.attributes.uv; for (let i = 0; i < p.count; i++) { const q = nokta(uv.getX(i), 1 - uv.getY(i)); p.setXYZ(i, q.x, q.y, q.z); } p.needsUpdate = true;
  const g = new T.Group(), ic = new T.Group(); g.rotation.y = f.az; g.add(ic); const beyaz = new T.DataTexture(new Uint8Array([255, 255, 255, 255]), 1, 1); beyaz.needsUpdate = true;
  const ortak = {resim: {value: resim}, sinir: {value: 99}, serit: {value: -9}, cizgi: {value: new T.Color('#fff')}}, mal = m => new T.ShaderMaterial({transparent: true, depthWrite: false, side: T.DoubleSide, uniforms: {...ortak, maske: {value: m}, guc: {value: 1}, golge: {value: 1}}, vertexShader: vs, fragmentShader: fs});
  const butun = new T.Mesh(geo, mal(beyaz)); butun.renderOrder = 3; butun.frustumCulled = false; ic.add(butun);
  const parca = maskeler(f.kesim ?? [], f.en, f.boy).map((k, i) => { const pv = new T.Group(), m = new T.Mesh(geo, mal(k.t)), o = nokta(...k.m), [yon, don] = AYRIL[k.ad] ?? AYRIL.sasi; m.position.copy(o).negate(); m.frustumCulled = false; m.renderOrder = 3 + (k.sira ?? i) * .01; pv.add(m); ic.add(pv); const y = new T.Vector3(...yon); y.x += (k.m[0] - .5) * (k.yan ?? .9); return {ad: k.ad, pv, o, yon: y, don: new T.Vector3(...don), ts: i * 1.7}; });
  const dunya = (u, v) => { g.updateMatrixWorld(true); return ic.localToWorld(nokta(u, v)); };
  return {g, ic, parca, ortak, tepe: G * O, dunya, far: (f.far ?? []).map(([u, v]) => nokta(u, v)),
    /** acik(ad): 0 yerinde, 1 havada */
    kur(t, acik) { let en = 0; for (const k of parca) { const e = acik(k.ad) * .9, w = 1 + .2 * Math.sin(t * 1.1 + k.ts); en = Math.max(en, Math.abs(e)); k.pv.position.copy(k.o).addScaledVector(k.yon, e); k.pv.rotation.set(k.don.x * e * w, k.don.y * e * w, k.don.z * e * w); } const kapali = en < .004; butun.visible = kapali; parca.forEach(k => { k.pv.visible = !kapali; }); return en; }};
}
