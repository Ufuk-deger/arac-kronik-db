// Araçların görünüş çizimleri (metre): sade çizgi film hali. yan: (z ileri, y yukarı) · on/arka: (x, y), x >= 0 çizilir ve aynalanır · ust: (z, x)
import {cember} from './govde.js';

const SIYAH = {r: '#1d1f26', p: .6}, PARLAK = {r: '#12141a', p: .3, v: .6}, CAM = {r: '#1b2740', p: .14, v: .8}, GUMUS = {r: '#d5d9e0', p: .45, m: .1}, BEYAZ = {r: '#f6f8ff', p: .3, v: .5};
const dik = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], yuvar = (x0, y0, x1, y1, r) => [...cember(x1 - r, y1 - r, r, 0, 90, 8), ...cember(x0 + r, y1 - r, r, 90, 180, 8), ...cember(x0 + r, y0 + r, r, 180, 270, 8), ...cember(x1 - r, y0 + r, r, 270, 360, 8)];
/** Köşeleri yuvarlatılmış çokgen */
const yumus = (p, tur = 3) => { for (; tur--;) p = p.flatMap((a, i) => { const b = p[(i + 1) % p.length]; return [[a[0] * .8 + b[0] * .2, a[1] * .8 + b[1] * .2], [a[0] * .2 + b[0] * .8, a[1] * .2 + b[1] * .8]]; }); return p; };

export const CIZIM = {
  duster(h, t) {
    const {on, arka, y: ay, yuva} = t.aks, C = .014;
    // ---- parçalar
    h.parca('yan', dik(-2.3, 0, -.9, 1.86), 'arka'); h.parca('yan', [[2.4, 0], [1.8, 0], [1.8, 1.24], [2.4, 1.24]], 'etek'); h.parca('yan', [[2.4, 1.22], [1.8, 1.22], [1.06, 1.3], [1.06, 1.6], [2.4, 1.6]], 'kaput');
    h.parca('yan', [[1.08, 1.36], [.86, 1.36], [.86, 2.2], [-2.3, 2.2], [-2.3, 1.8], [-1.2, 1.78], [-1.1, 1.36]], 'direk'); h.parca('yan', [[1.4, 1.36], [.8, 1.36], [.3, 1.8], [.3, 2.2], [1.4, 2.2]], 'oncam'); h.parca('yan', dik(-2.3, 1.86, .5, 2.2), 'tavan');
    h.parca('yan', [[.72, .4], [.76, .8], [.86, 1.1], [.88, 1.38], [.34, 1.8], [-.95, 1.8], [-1.1, 1.62], [-1.05, 1.3], [-.72, 1.02], [-.58, .8], [-.55, .4]], 'kapi');
    h.parca('on', dik(0, 0, 1.2, 1.22), 'etek'); h.parca('on', dik(0, 1.22, 1.2, 2.2), 'kaput'); h.parca('arka', dik(0, 0, 1.2, 2.2), 'arka'); h.parca('arka', dik(0, 1.86, 1.2, 2.2), 'tavan');
    h.parca('ust', dik(-2.3, 0, .3, 1.2), 'tavan'); h.parca('ust', dik(-2.3, 0, -1.66, 1.2), 'arka'); h.parca('ust', dik(2.07, 0, 2.5, 1.2), 'etek'); h.parca('ust', dik(1.05, 0, 2.07, 1.2), 'kaput'); h.parca('ust', [[1.16, 0], [1.12, .5], [1.04, .9], [1.0, 1.2], [.3, 1.2], [.3, 0]], 'oncam');
    // ---- yan: kaplama, çamurluk, eşik
    h.boya('yan', [[2.4, 0], [2.4, .56], [-2.3, .62], [-2.3, 0]], {...SIYAH, iz: C}); for (const z of [on, arka]) h.boya('yan', cember(z, ay, yuva + .13), {...SIYAH, iz: C}); h.boya('yan', yuvar(-.5, .43, .62, .5, .03), {...GUMUS, iz: 0});
    // kapılar
    h.hat('yan', [[.76, .62], [.78, .82], [.86, 1.1], [.88, 1.36]], C, '#7a2c0c'); h.hat('yan', [[-.16, .6], [-.16, 1.36]], C, '#7a2c0c'); h.hat('yan', [[-1.08, 1.34], [-.9, 1.12], [-.62, .9]], C, '#7a2c0c');
    // camlar: iki büyük cam, arkada kalın direk
    h.boya('yan', yumus([[1.0, 1.36], [.5, 1.81], [-.2, 1.85], [-1.0, 1.82], [-1.3, 1.52], [-1.16, 1.36]]), {...PARLAK, iz: C}); h.boya('yan', yumus([[.84, 1.4], [.42, 1.76], [-.1, 1.79], [-.1, 1.4]], 2), {...CAM, iz: 0}); h.boya('yan', yumus([[-.22, 1.4], [-.22, 1.79], [-.95, 1.765], [-1.17, 1.54], [-1.07, 1.4]], 2), {...CAM, iz: 0});
    // farın ve stopun yana dönen ucu
    h.boya('yan', yuvar(1.86, .86, 2.5, 1.2, .08), {...PARLAK, iz: C}); h.boya('yan', yuvar(-2.5, .92, -1.74, 1.28, .06), {...PARLAK, iz: C}); for (const y of [.95, 1.115]) h.boya('yan', yuvar(-2.5, y, -1.775, y + .135, .03), {r: '#e2231a', p: .3, v: .6, stop: 1, iz: 0});
    // ---- ön
    h.boya('on', [[0, 0], [1.2, 0], [1.2, .56], [0, .56]], {...SIYAH, iz: C}); h.boya('on', yumus([[-.4, .3], [.4, .3], [.5, .48], [-.5, .48]], 2), {...GUMUS, iz: C});
    // yüz: iki farı birleştiren siyah bant; iri yuvarlak farlar, üstlerinde ışıktan kaş; ızgarada iri dişler
    h.boya('on', yuvar(-1.2, .84, 1.2, 1.2, .1), {...PARLAK, iz: C}); for (const y of [.9, 1.04]) for (const x of [.17, .32]) h.boya('on', yuvar(x, y, x + .12, y + .1, .025), {...GUMUS, iz: C}); h.boya('on', yuvar(-.13, .93, .13, 1.11, .06), {...GUMUS, iz: C});
    h.boya('on', cember(.7, 1.0, .135), {...BEYAZ, far: .75, iz: C}); h.boya('on', cember(.7, 1.0, .068), {r: '#cfe0ff', p: .2, v: .6, far: 1, iz: 0}); h.boya('on', yuvar(.5, 1.145, 1.2, 1.19, .02), {...BEYAZ, far: 1, iz: 0}); h.boya('on', cember(.72, .42, .055), {...BEYAZ, far: .6, iz: C});
    h.boya('on', yuvar(-.34, .6, .34, .76, .03), {r: '#0d1020', p: .5, iz: C}); h.boya('on', yuvar(-.325, .615, .325, .745, .02), {...BEYAZ, v: 0, iz: 0}); h.yazi('on', 0, .642, .105, 'CARONIC', '#10131c');
    // ---- arka
    h.boya('arka', [[0, 0], [1.2, 0], [1.2, .62], [0, .62]], {...SIYAH, iz: C}); h.boya('arka', yumus([[-.4, .34], [.4, .34], [.48, .5], [-.48, .5]], 2), {...GUMUS, iz: C}); h.boya('arka', yumus([[-.76, 1.4], [.76, 1.4], [.64, 1.8], [-.64, 1.8]]), {...PARLAK, iz: C}); h.boya('arka', yumus([[-.69, 1.44], [.69, 1.44], [.58, 1.76], [-.58, 1.76]]), {...CAM, iz: 0});
    h.boya('arka', yuvar(.56, .92, 1.3, 1.28, .06), {...PARLAK, iz: C}); for (const [x0, x1] of [[.59, .73], [.755, 1.3]]) for (const y of [.95, 1.115]) h.boya('arka', yuvar(x0, y, x1, y + .135, .03), {r: '#e2231a', p: .3, v: .6, stop: 1, iz: 0});
    h.boya('arka', yuvar(-.325, .7, .325, .83, .02), {...BEYAZ, v: 0, iz: C}); h.yazi('arka', 0, .727, .105, 'CARONIC', '#10131c'); h.yazi('arka', 0, 1.06, .15, 'DUSTER', '#ffffff');
    // ---- üst: ön cam, kaput çizgisi
    h.boya('ust', [[1.14, -1], [1.1, -.5], [1.13, 0], [1.1, .5], [1.0, .86], [.4, .72], [.36, 0]], {...PARLAK, iz: C}); h.boya('ust', yumus([[1.05, 0], [1.02, .5], [.95, .74], [.46, .62], [.43, 0], [.46, -.62], [.95, -.74], [1.02, -.5]], 2), {...CAM, iz: 0}); h.hat('ust', [[2.05, .5], [1.6, .56], [1.2, .6]], C, '#c24a14', .6);
  },
};
