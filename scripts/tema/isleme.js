// Kare biriktirme: her video karesi, çekim süresine yayılmış N alt kareden oluşur. Hareket bulanıklığı, yumuşak gölge ve kenar yumuşatma buradan gelir.
import * as T from 'three';

// Çizim neredeyse tümüyle piksel boyamaya gider (ekran kartı yok). 'hizli' daha az alt kare ve daha küçük ara görüntü kullanır, kenarları MSAA yumuşatır; 'yuksek' yaklaşık 3 kat yavaştır.
export const INCE = new URLSearchParams(location.search).get('kalite') === 'yuksek';
export const W = 1080, H = 1920, K = INCE ? .75 : .55;
export const r = new T.WebGLRenderer({antialias: false, alpha: true, premultipliedAlpha: true, preserveDrawingBuffer: true});
r.setSize(W, H, false); r.setClearColor(0, 0); r.shadowMap.enabled = true; r.shadowMap.type = INCE ? T.PCFSoftShadowMap : T.PCFShadowMap; r.localClippingEnabled = true;
export const sahne = new T.Scene(), kam = new T.PerspectiveCamera(27, W / H, .2, 70);

const HDR = {type: T.HalfFloatType, minFilter: T.LinearFilter, magFilter: T.LinearFilter};
const alt = new T.WebGLRenderTarget(Math.round(W * K), Math.round(H * K), {...HDR, samples: INCE ? 0 : 4}), top = new T.WebGLRenderTarget(W, H, {...HDR, depthBuffer: false});
const kameraKare = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1), dortgen = new T.PlaneGeometry(2, 2), vs = 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
const ekle = new T.ShaderMaterial({depthTest: false, depthWrite: false, transparent: true, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneFactor, blendSrcAlpha: T.OneFactor, blendDstAlpha: T.OneFactor,
  uniforms: {d: {value: alt.texture}, k: {value: new T.Vector2()}, g: {value: 1}}, vertexShader: vs, fragmentShader: 'uniform sampler2D d;uniform vec2 k;uniform float g;varying vec2 u;void main(){gl_FragColor=min(texture2D(d,u+k),vec4(12.))*g;}'});
// Khronos Neutral ton eğrisi: marka renklerini soldurmadan parlak yansımaları sıkıştırır
const bitir = new T.ShaderMaterial({depthTest: false, depthWrite: false, blending: T.NoBlending, uniforms: {d: {value: top.texture}}, vertexShader: vs, fragmentShader: `uniform sampler2D d;varying vec2 u;
vec3 ton(vec3 c){float s=.8-.04,ds=.15;float x=min(c.r,min(c.g,c.b));float o=x<.08?x-6.25*x*x:.04;c-=o;float p=max(c.r,max(c.g,c.b));if(p<s)return c;float D=1.-s;float n=1.-D*D/(p+D-s);c*=n/p;float g=1.-1./(ds*(p-n)+1.);return mix(c,vec3(n),g);}
void main(){vec4 c=texture2D(d,u);float a=clamp(c.a,0.,1.);if(a<.002){gl_FragColor=vec4(0.);return;}vec3 q=ton(max(c.rgb/a,0.));q=mix(q*12.92,1.055*pow(max(q,vec3(1e-5)),vec3(1./2.4))-.055,step(.0031308,q));gl_FragColor=vec4(q*a,a);}`});
const kare = new T.Mesh(dortgen, ekle), kareS = new T.Scene(); kareS.add(kare);
const dizi = (i, b) => { let f = 1, x = 0; while (i > 0) { f /= b; x += f * (i % b); i = Math.floor(i / b); } return x; };

/** kur(ts): sahneyi ts anına getirir ve {oy, odakUzak, aciklik} döndürür. */
export function cek(t, n, perde, isik, kur) {
  r.setRenderTarget(top); r.clear(); r.autoClear = false;
  for (let i = 0; i < n; i++) {
    const a = dizi(i + 1, 2) - .5, b = dizi(i + 1, 3) - .5, o = kur(t + ((i + .5) / n - .5) * perde), yer = isik.position.clone();
    const ang = i * 2.39996, yr = Math.sqrt((i + .5) / n);
    isik.position.add(new T.Vector3(Math.cos(ang), 0, Math.sin(ang)).multiplyScalar(yr * .55));
    if (o.aciklik) { const hed = kam.position.clone().add(kam.getWorldDirection(new T.Vector3()).multiplyScalar(o.odakUzak)), e = kam.matrixWorld.elements, s = o.aciklik * yr; kam.position.add(new T.Vector3(e[0], e[1], e[2]).multiplyScalar(Math.cos(ang) * s)).add(new T.Vector3(e[4], e[5], e[6]).multiplyScalar(Math.sin(ang) * s)); const u = kam.up.clone(); kam.up.set(e[4], e[5], e[6]); kam.lookAt(hed); kam.up.copy(u); }
    kam.setViewOffset(W, H, a / K, o.oy + b / K, W, H); kam.updateMatrixWorld();
    r.setRenderTarget(alt); r.clear(); r.render(sahne, kam); isik.position.copy(yer);
    ekle.uniforms.k.value.set(-a / K / W, b / K / H); ekle.uniforms.g.value = 1 / n; kare.material = ekle; r.setRenderTarget(top); r.render(kareS, kameraKare);
  }
  kare.material = bitir; r.setRenderTarget(null); r.clear(); r.render(kareS, kameraKare); return r.domElement;
}

/** Stüdyo: tavanda büyük yumuşak ışık, yanlarda şerit ışıklar. Boyadaki uzun yansımaları bunlar verir. */
export function studyo() {
  const s = new T.Scene(); s.background = new T.Color(.42, .4, .38);
  const p = (w, h, g, x, y, z) => { const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({color: new T.Color(g, g, g * .97), side: 2})); m.position.set(x, y, z); m.lookAt(0, 0, 0); s.add(m); };
  p(7, 2.2, 7, 0, 6, 1); p(9, .5, 10, 0, 3.4, -6); p(1.1, 7, 6, -7, 2.2, 1.5); p(1.6, 6, 5, 7, 2.4, 3); p(5, 1.1, 5, 1, 2.6, 8);
  const y = new T.Mesh(new T.PlaneGeometry(40, 40), new T.MeshBasicMaterial({color: new T.Color(.5, .46, .42)})); y.rotation.x = -Math.PI / 2; y.position.y = -2; s.add(y);
  const k = new T.Mesh(new T.PlaneGeometry(40, 3), new T.MeshBasicMaterial({color: new T.Color(.06, .055, .05), side: 2})); for (const [x, z] of [[0, -14], [-14, 0], [14, 0], [0, 14]]) { const q = k.clone(); q.position.set(x, 0, z); q.lookAt(0, 0, 0); s.add(q); }
  return new T.PMREMGenerator(r).fromScene(s, .012).texture;
}
