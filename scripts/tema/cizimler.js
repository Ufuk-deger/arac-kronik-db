// Araçların görünüş çizimleri (metre): sade çizgi film hali. yan: (z ileri, y yukarı) · on/arka: (x, y), x >= 0 çizilir ve aynalanır · ust: (z, x)
import {cember} from './govde.js';

const SIYAH = {r: '#1d1f26', p: .6}, PARLAK = {r: '#12141a', p: .3, v: .6}, CAM = {r: '#1b2740', p: .14, v: .8}, GUMUS = {r: '#d5d9e0', p: .45, m: .1}, BEYAZ = {r: '#f6f8ff', p: .3, v: .5};
const dik = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], yuvar = (x0, y0, x1, y1, r) => [...cember(x1 - r, y1 - r, r, 0, 90, 8), ...cember(x0 + r, y1 - r, r, 90, 180, 8), ...cember(x0 + r, y0 + r, r, 180, 270, 8), ...cember(x1 - r, y0 + r, r, 270, 360, 8)];
/** Köşeleri yuvarlatılmış çokgen */
const yumus = (p, tur = 3) => { for (; tur--;) p = p.flatMap((a, i) => { const b = p[(i + 1) % p.length]; return [[a[0] * .8 + b[0] * .2, a[1] * .8 + b[1] * .2], [a[0] * .2 + b[0] * .8, a[1] * .2 + b[1] * .8]]; }); return p; };

const PLAKA = (h, g, y) => { h.boya(g, yuvar(-.33, y, .33, y + .125, .02), {...BEYAZ, v: 0, iz: .014}); h.yazi(g, 0, y + .026, .103, 'CARONIC', '#10131c'); }, KRM = {r: '#e2231a', p: .3, v: .6, stop: 1, iz: 0}, ISK = {...BEYAZ, far: 1, iz: 0};
/** Beş kapılı araçların ortak yanı: parça sınırları, camlar, kapı çizgileri, alt kaplama. Ölçüler gövde dosyasındaki 'hat' alanından gelir; burun ve arka her araca özeldir. */
function ortak(h, t) {
  const {on, arka, y: ay, yuva} = t.aks, k = t.kemer, tp = t.tepe, o = t.hat, C = .014, b = o.burun, zf = on + .5, us = tp - .11, alt = o.kaplama;
  h.parca('yan', dik(-2.3, 0, -.9, tp - .07), 'arka'); h.parca('yan', dik(zf, 0, 2.4, b), 'etek'); h.parca('yan', [[2.4, b - .02], [zf, b - .02], [1.03, k - .02], [1.03, k + .28], [2.4, k + .28]], 'kaput');
  h.parca('yan', [[1.06, k + .06], [.85, k + .06], [.85, 2.2], [-2.3, 2.2], [-2.3, us], [-1.2, us - .02], [-1.1, k + .06]], 'direk'); h.parca('yan', [[1.4, k + .06], [.8, k + .06], [.3, us], [.3, 2.2], [1.4, 2.2]], 'oncam'); h.parca('yan', dik(-2.3, tp - .06, .5, 2.2), 'tavan');
  h.parca('yan', [[.7, .38], [.74, k * .62], [.85, k * .85], [.87, k + .08], [.34, us], [-.93, us], [-1.08, us - .16], [-1.03, k], [-.72, k * .78], [-.58, k * .62], [-.55, .38]], 'kapi');
  h.parca('on', dik(0, 0, 1.2, b), 'etek'); h.parca('on', dik(0, b, 1.2, 2.2), 'kaput'); h.parca('arka', dik(0, 0, 1.2, 2.2), 'arka'); h.parca('arka', dik(0, tp - .06, 1.2, 2.2), 'tavan');
  h.parca('ust', dik(-2.3, 0, .32, 1.2), 'tavan'); h.parca('ust', dik(-2.3, 0, arka - .42, 1.2), 'arka'); h.parca('ust', dik(on + .72, 0, 2.5, 1.2), 'etek'); h.parca('ust', dik(1.05, 0, on + .72, 1.2), 'kaput'); h.parca('ust', [[1.14, 0], [1.1, .5], [1.03, .9], [1.0, 1.2], [.32, 1.2], [.32, 0]], 'oncam');
  h.boya('yan', [[2.4, 0], [2.4, alt], [-2.3, alt + .03], [-2.3, 0]], {...SIYAH, iz: C}); for (const z of [on, arka]) h.boya('yan', cember(z, ay, yuva + o.yay), {...SIYAH, iz: C});
  h.hat('yan', [[.73, alt], [.76, k * .64], [.85, k * .86], [.87, k + .06]], C, o.hat); h.hat('yan', [[-.16, alt], [-.16, k + .06]], C, o.hat); h.hat('yan', [[-1.06, k + .05], [-.9, k * .86], [-.64, k * .7]], C, o.hat); h.hat('yan', [[zf - .05, k * .8], [.9, k * .79], [-.9, k * .82], [arka - .4, k * .85]], C, o.hat, .5);
  h.boya('yan', yumus(o.cam, 2), {...PARLAK, iz: C}); for (const q of [o.c1, o.c2, o.c3]) if (q) h.boya('yan', yumus(q, 2), {...CAM, iz: 0});
  h.boya('on', dik(0, k + .07, 1.2, 2.2), {...PARLAK, iz: 0}); for (const g of ['on', 'arka']) h.boya(g, [[0, 0], [1.2, 0], [1.2, alt], [0, alt]], {...SIYAH, iz: C});
  const [a0, a1] = o.acam; h.boya('arka', yumus([[-.76, a0], [.76, a0], [.64, a1], [-.64, a1]]), {...PARLAK, iz: C}); h.boya('arka', yumus([[-.69, a0 + .035], [.69, a0 + .035], [.58, a1 - .035], [-.58, a1 - .035]]), {...CAM, iz: 0});
  h.boya('ust', [[1.12, -1], [1.08, -.5], [1.11, 0], [1.08, .5], [1.0, .88], [.4, .72], [.36, 0], [.4, -.72], [1.0, -.88]], {...PARLAK, iz: C}); h.boya('ust', yumus([[1.03, 0], [1.0, .5], [.93, .74], [.46, .62], [.43, 0], [.46, -.62], [.93, -.74], [1.0, -.5]], 2), {...CAM, iz: 0}); h.hat('ust', [[on + .68, .5], [1.55, .56], [1.18, .62]], C, o.hat, .6);
}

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
  /** Uzun kaputlu sedan: ikiz böbrek ızgara, çift halkalı far, arkaya kıvrılan arka cam köşesi, L stop. */
  f10(h, t) {
    const {on, arka, y: ay, yuva} = t.aks, C = .013, KENAR = '#8d97ab', STOP = {r: '#d8201a', p: .3, v: .6, stop: 1};
    h.parca('yan', dik(-2.3, 0, -1.0, 1.17), 'arka'); h.parca('yan', dik(1.88, 0, 2.4, .97), 'etek'); h.parca('yan', [[2.4, .95], [1.88, .95], [.98, 1.06], [.98, 1.32], [2.4, 1.32]], 'kaput');
    h.parca('yan', [[1.0, 1.15], [.8, 1.15], [.8, 2.2], [-2.3, 2.2], [-2.3, 1.36], [-1.5, 1.18], [-1.02, 1.15]], 'direk'); h.parca('yan', [[1.2, 1.17], [.78, 1.17], [.3, 1.5], [.3, 2.2], [1.2, 2.2]], 'oncam'); h.parca('yan', dik(-.72, 1.53, .4, 2.2), 'tavan');
    h.parca('yan', [[.66, .34], [.7, .72], [.78, .98], [.82, 1.16], [.38, 1.5], [-.6, 1.52], [-.98, 1.32], [-1.04, 1.16], [-.98, .96], [-.8, .78], [-.72, .34]], 'kapi');
    h.parca('on', dik(0, 0, 1.2, .97), 'etek'); h.parca('on', dik(0, .97, 1.2, 2.2), 'kaput'); h.parca('arka', dik(0, 0, 1.2, 1.3), 'arka'); h.parca('arka', dik(0, 1.3, 1.2, 2.2), 'direk');
    h.parca('ust', dik(-2.3, 0, -1.26, 1.2), 'arka'); h.parca('ust', dik(-1.26, 0, -.68, 1.2), 'direk'); h.parca('ust', dik(-.68, 0, .34, 1.2), 'tavan'); h.parca('ust', dik(.34, 0, 1.03, 1.2), 'oncam'); h.parca('ust', dik(1.03, 0, 2.13, 1.2), 'kaput'); h.parca('ust', dik(2.13, 0, 2.5, 1.2), 'etek');
    // ---- yan
    h.boya('yan', [[2.4, 0], [2.4, .33], [-2.3, .35], [-2.3, 0]], {...SIYAH, iz: C}); for (const z of [on, arka]) h.boya('yan', cember(z, ay, yuva + .035), {...SIYAH, iz: C}); h.hat('yan', [[1.84, .97], [.9, .955], [-.9, .985], [-1.8, 1.0]], C, KENAR); h.hat('yan', [[.68, .5], [0, .52], [-.68, .56]], C, KENAR, .5);
    h.hat('yan', [[.68, .36], [.72, .74], [.8, 1.0], [.82, 1.15]], C, '#3c4354'); h.hat('yan', [[-.15, .36], [-.15, 1.15]], C, '#3c4354'); h.hat('yan', [[-1.02, 1.16], [-.96, .98], [-.8, .82]], C, '#3c4354'); h.boya('yan', yuvar(.9, .84, 1.06, .885, .02), {...GUMUS, iz: 0});
    h.boya('yan', yumus([[.92, 1.165], [.4, 1.51], [-.05, 1.55], [-.58, 1.52], [-1.0, 1.32], [-1.07, 1.23], [-.93, 1.165]], 2), {...PARLAK, iz: C}); h.boya('yan', yumus([[.84, 1.185], [.38, 1.485], [-.1, 1.52], [-.1, 1.185]], 2), {...CAM, iz: 0}); h.boya('yan', yumus([[-.2, 1.185], [-.2, 1.52], [-.57, 1.495], [-.97, 1.305], [-1.03, 1.24], [-.9, 1.185]], 2), {...CAM, iz: 0});
    h.boya('yan', yumus([[2.6, .73], [2.6, .945], [2.0, .945], [1.78, .915], [1.95, .77]], 2), {...PARLAK, iz: C}); h.boya('yan', yuvar(1.92, .885, 2.5, .915, .012), {...BEYAZ, far: .8, iz: 0}); h.boya('yan', yumus([[-2.5, .84], [-2.5, 1.07], [-1.9, 1.07], [-1.74, 1.02], [-1.84, .88]], 2), {...STOP, iz: C}); h.boya('yan', yuvar(-2.5, .955, -1.84, .985, .012), {r: '#ff8f7a', p: .3, stop: 1, iz: 0});
    // ---- ön: böbrekler, halkalı farlar, geniş alt hava girişi
    h.boya('on', dik(0, 1.2, 1.2, 2.2), {...PARLAK, iz: 0}); h.boya('on', yumus([[-.62, .3], [.62, .3], [.54, .46], [-.54, .46]], 2), {...SIYAH, iz: C}); h.boya('on', yumus([[.68, .33], [.93, .36], [.96, .53], [.72, .48]], 2), {...SIYAH, iz: C}); h.boya('on', cember(.82, .43, .045), {...BEYAZ, far: .5, iz: 0});
    const bob = k => yumus([[.03, .61], [.03, .915], [.2, .935], [.38, .9], [.35, .68], [.2, .6]].map(([x, y]) => [.2 + (x - .2) * k, .77 + (y - .77) * k]), 2); h.boya('on', bob(1.06), {...GUMUS, iz: C}); h.boya('on', bob(.84), {r: '#0c0e14', p: .5, iz: 0}); for (let i = 0; i < 5; i++) h.boya('on', dik(.085 + i * .052, .66 + (i > 2 ? .012 : 0), .102 + i * .052, .885), {...GUMUS, iz: 0});
    h.boya('on', yuvar(.46, .925, 1.2, .95, .01), {...BEYAZ, far: .8, iz: 0}); h.boya('on', yumus([[.44, .78], [.45, .91], [.7, .945], [1.25, .945], [1.25, .76], [.76, .72]], 2), {...PARLAK, iz: C}); for (const x of [.555, .725]) { h.boya('on', cember(x, .834, .076), {...BEYAZ, far: 1, iz: 0}); h.boya('on', cember(x, .834, .052), {r: '#141824', p: .2, v: .6, iz: 0}); h.boya('on', cember(x, .834, .031), {r: '#e6eeff', p: .2, far: .6, iz: 0}); }
    h.boya('on', yuvar(-.33, .475, .33, .59, .02), {...BEYAZ, v: 0, iz: C}); h.yazi('on', 0, .497, .1, 'CARONIC', '#10131c');
    // ---- arka: L stoplar, bagaj çizgisi, çift egzoz
    h.boya('arka', [[0, 0], [1.2, 0], [1.2, .42], [0, .42]], {...SIYAH, iz: C}); h.boya('arka', yuvar(.42, .335, .66, .41, .035), {...GUMUS, iz: C}); h.boya('arka', yuvar(.45, .35, .63, .395, .02), {r: '#0c0e14', p: .5, iz: 0});
    h.boya('arka', yumus([[.44, .93], [.46, 1.05], [.75, 1.075], [1.3, 1.075], [1.3, .82], [.8, .82], [.74, .93]].map(([x, y]) => [.9 + (x - .9) * 1.07, .95 + (y - .95) * 1.2]), 2), {...PARLAK, iz: C}); h.boya('arka', yumus([[.44, .93], [.46, 1.05], [.75, 1.075], [1.3, 1.075], [1.3, .82], [.8, .82], [.74, .93]], 2), {...STOP, iz: 0}); h.boya('arka', yuvar(.5, .965, 1.3, .995, .012), {r: '#ff8f7a', p: .3, stop: 1, iz: 0}); h.boya('arka', yuvar(.82, .87, 1.3, .895, .012), {r: '#ff8f7a', p: .3, stop: 1, iz: 0});
    h.hat('arka', [[.72, .92], [.7, .62], [0, .6]], C, '#3c4354'); h.boya('arka', yuvar(-.33, .7, .33, .82, .02), {...BEYAZ, v: 0, iz: C}); h.yazi('arka', 0, .724, .1, 'CARONIC', '#10131c'); h.yazi('arka', 0, .9, .12, '520i', '#4b5468');
    // ---- üst: ön ve arka cam, kaput kırımları, bagaj çizgisi
    h.boya('ust', [[1.0, -.86], [1.05, -.45], [1.07, 0], [1.05, .45], [1.0, .86], [.4, .7], [.33, .4], [.31, 0], [.33, -.4], [.4, -.7]], {...PARLAK, iz: C}); h.boya('ust', yumus([[1.0, 0], [.98, .45], [.93, .76], [.45, .62], [.38, 0], [.45, -.62], [.93, -.76], [.98, -.45]], 2), {...CAM, iz: 0});
    h.boya('ust', [[-.7, -.66], [-.66, 0], [-.7, .66], [-1.24, .8], [-1.3, .4], [-1.32, 0], [-1.3, -.4], [-1.24, -.8]], {...PARLAK, iz: C}); h.boya('ust', yumus([[-.73, 0], [-.76, .56], [-1.2, .7], [-1.26, 0], [-1.2, -.7], [-.76, -.56]], 2), {...CAM, iz: 0});
    h.hat('ust', [[2.1, .3], [1.6, .38], [1.08, .5]], C, KENAR, .7); h.hat('ust', [[2.05, .6], [1.5, .7], [1.05, .78]], C, KENAR, .7); h.hat('ust', [[-1.38, 0], [-1.38, .68], [-1.6, .76], [-2.1, .74]], C, '#3c4354', .8);
  },
  /** Kısa, dik burunlu hatchback: iki renkli tavan, üç parçalı far ve stop imzası, koyu alt kaplama, renkli klipsler. */
  ec3(h, t) {
    const {on, arka, y: ay, yuva} = t.aks, C = .014, HAT = '#6e0f0f', TAVAN = {r: '#f4f6fb', p: .4, v: .5}, STOP = {r: '#ff3b2e', p: .3, v: .6, stop: 1, iz: 0}, ISIK = {...BEYAZ, far: 1, iz: 0};
    h.parca('yan', dik(-2.3, 0, -.86, 1.72), 'arka'); h.parca('yan', dik(1.72, 0, 2.4, 1.12), 'etek'); h.parca('yan', [[2.4, 1.1], [1.72, 1.1], [1.02, 1.18], [1.02, 1.46], [2.4, 1.46]], 'kaput');
    h.parca('yan', [[1.06, 1.27], [.84, 1.27], [.84, 2.2], [-2.3, 2.2], [-2.3, 1.68], [-1.2, 1.66], [-1.08, 1.27]], 'direk'); h.parca('yan', [[1.4, 1.27], [.8, 1.27], [.32, 1.68], [.32, 2.2], [1.4, 2.2]], 'oncam'); h.parca('yan', dik(-2.3, 1.73, .5, 2.2), 'tavan');
    h.parca('yan', [[.62, .4], [.66, .78], [.8, 1.05], [.84, 1.29], [.36, 1.69], [-.9, 1.69], [-1.06, 1.54], [-1.02, 1.24], [-.72, .96], [-.58, .78], [-.55, .4]], 'kapi');
    h.parca('on', dik(0, 0, 1.2, 1.12), 'etek'); h.parca('on', dik(0, 1.12, 1.2, 2.2), 'kaput'); h.parca('arka', dik(0, 0, 1.2, 2.2), 'arka'); h.parca('arka', dik(0, 1.73, 1.2, 2.2), 'tavan');
    h.parca('ust', dik(-2.3, 0, .34, 1.2), 'tavan'); h.parca('ust', dik(-2.3, 0, -1.56, 1.2), 'arka'); h.parca('ust', dik(1.92, 0, 2.5, 1.2), 'etek'); h.parca('ust', dik(1.08, 0, 1.92, 1.2), 'kaput'); h.parca('ust', dik(.34, 0, 1.1, 1.2), 'oncam');
    // ---- yan
    h.boya('yan', dik(-2.3, 1.735, .6, 2.2), {...TAVAN, iz: C}); h.boya('yan', [[2.4, 0], [2.4, .54], [-2.3, .56], [-2.3, 0]], {...SIYAH, iz: C}); for (const z of [on, arka]) h.boya('yan', cember(z, ay, yuva + .1), {...SIYAH, iz: C}); h.boya('yan', yuvar(-.42, .4, -.16, .5, .03), {...TAVAN, iz: 0});
    h.hat('yan', [[.66, .56], [.7, .8], [.82, 1.06], [.84, 1.27]], C, HAT); h.hat('yan', [[-.14, .56], [-.14, 1.27]], C, HAT); h.hat('yan', [[-1.02, 1.26], [-.9, 1.06], [-.64, .84]], C, HAT); h.hat('yan', [[1.7, 1.02], [.9, 1.0]], C, HAT, .6);
    h.boya('yan', yumus([[.96, 1.29], [.5, 1.68], [-.2, 1.715], [-1.36, 1.7], [-1.56, 1.62], [-1.5, 1.29]], 2), {...PARLAK, iz: C}); h.boya('yan', yumus([[.8, 1.325], [.42, 1.65], [-.08, 1.68], [-.08, 1.325]], 2), {...CAM, iz: 0}); h.boya('yan', yumus([[-.2, 1.325], [-.2, 1.68], [-1.02, 1.665], [-1.1, 1.325]], 2), {...CAM, iz: 0}); h.boya('yan', yuvar(-1.44, 1.42, -1.2, 1.5, .02), {...TAVAN, iz: 0});
    h.boya('yan', yuvar(1.76, .82, 2.5, 1.14, .04), {...PARLAK, iz: C}); for (const y of [.86, 1.05]) h.boya('yan', yuvar(1.8, y, 2.5, y + .055, .015), ISIK); h.boya('yan', yuvar(-2.5, .96, -1.6, 1.28, .04), {...PARLAK, iz: C}); for (const y of [1.0, 1.185]) h.boya('yan', yuvar(-2.5, y, -1.64, y + .055, .015), STOP);
    // ---- ön: kapalı burun bandı, bir dikey iki yatay ışık
    h.boya('on', [[0, 0], [1.2, 0], [1.2, .54], [0, .54]], {...SIYAH, iz: C}); h.boya('on', dik(0, 1.29, 1.2, 2.2), {...PARLAK, iz: 0}); h.boya('on', yumus([[-.52, .36], [.52, .36], [.46, .5], [-.46, .5]], 2), {r: '#0c0e14', p: .6, iz: C}); h.boya('on', yuvar(.68, .38, .8, .54, .03), {...TAVAN, iz: 0});
    h.boya('on', yuvar(-1.2, .82, 1.2, 1.14, .05), {...PARLAK, iz: C}); h.boya('on', yuvar(-.36, .9, .36, 1.06, .05), {r: '#2a2e3a', p: .35, v: .6, iz: C}); h.boya('on', yuvar(.5, .85, .56, 1.11, .02), ISIK); for (const y of [.855, 1.05]) h.boya('on', yuvar(.6, y, 1.3, y + .055, .015), ISIK); h.boya('on', yuvar(.64, .935, .92, 1.025, .025), {r: '#cfe0ff', p: .2, v: .6, far: .5, iz: 0});
    h.boya('on', yuvar(-.33, .62, .33, .76, .02), {...BEYAZ, v: 0, iz: C}); h.yazi('on', 0, .652, .105, 'CARONIC', '#10131c');
    // ---- arka
    h.boya('arka', [[0, 0], [1.2, 0], [1.2, .6], [0, .6]], {...SIYAH, iz: C}); h.boya('arka', yuvar(.68, .42, .8, .58, .03), {...TAVAN, iz: 0}); h.boya('arka', yumus([[-.76, 1.34], [.76, 1.34], [.66, 1.69], [-.66, 1.69]]), {...PARLAK, iz: C}); h.boya('arka', yumus([[-.69, 1.38], [.69, 1.38], [.6, 1.65], [-.6, 1.65]]), {...CAM, iz: 0});
    h.boya('arka', yuvar(.54, .96, 1.3, 1.28, .04), {...PARLAK, iz: C}); h.boya('arka', yuvar(.58, 1.0, .64, 1.24, .02), STOP); for (const y of [1.0, 1.185]) h.boya('arka', yuvar(.68, y, 1.3, y + .055, .015), STOP); h.boya('arka', yuvar(-.33, .7, .33, .83, .02), {...BEYAZ, v: 0, iz: C}); h.yazi('arka', 0, .727, .105, 'CARONIC', '#10131c'); h.yazi('arka', 0, 1.06, .15, 'ë-C3', '#ffffff');
    // ---- üst
    h.boya('ust', dik(-1.62, -1.2, .4, 1.2), {...TAVAN, iz: C}); h.boya('ust', [[1.14, -1], [1.1, -.5], [1.13, 0], [1.1, .5], [1.02, .9], [.42, .74], [.38, 0], [.42, -.74], [1.02, -.9]], {...PARLAK, iz: C}); h.boya('ust', yumus([[1.05, 0], [1.02, .5], [.95, .76], [.48, .64], [.45, 0], [.48, -.64], [.95, -.76], [1.02, -.5]], 2), {...CAM, iz: 0}); h.hat('ust', [[1.9, .52], [1.5, .56], [1.2, .6]], C, HAT, .6);
  },
  /** Elektrikli SUV: boydan boya ince ışık çizgisi, lale desenli kapalı ızgara, arkada tek parça stop. */
  t10x(h, t) {
    ortak(h, t); const C = .014; h.boya('yan', yuvar(1.72, .93, 2.5, 1.1, .04), {...PARLAK, iz: C}); h.boya('yan', yuvar(1.74, 1.065, 2.5, 1.095, .012), ISK); h.boya('yan', yuvar(-2.5, 1.0, -1.66, 1.13, .04), {...PARLAK, iz: C}); h.boya('yan', yuvar(-2.5, 1.045, -1.7, 1.085, .014), KRM);
    h.boya('on', yumus([[-.52, .6], [.52, .6], [.6, .82], [.5, 1.03], [-.5, 1.03], [-.6, .82]], 2), {...PARLAK, iz: C}); for (let j = 0; j < 4; j++) for (let i = 0; i < 6; i++) { const x = .045 + i * .088 + (j % 2 ? .044 : 0), y = .67 + j * .09; if (x > .5) continue; h.boya('on', [[x, y - .032], [x + .016, y], [x, y + .036], [x - .016, y]], {...GUMUS, iz: 0}); }
    h.boya('on', yuvar(.56, .9, 1.3, 1.06, .04), {...PARLAK, iz: C}); for (const x of [.64, .79, .94]) h.boya('on', yuvar(x, .935, x + .11, 1.02, .02), {...BEYAZ, far: .8, iz: 0}); h.boya('on', yuvar(-1.3, 1.075, 1.3, 1.105, .012), ISK); h.boya('on', yuvar(.74, .52, .8, .76, .02), {...BEYAZ, far: .5, iz: 0}); PLAKA(h, 'on', .37);
    h.boya('arka', yuvar(-1.3, 1.0, 1.3, 1.14, .04), {...PARLAK, iz: C}); h.boya('arka', yuvar(-1.3, 1.05, 1.3, 1.09, .014), KRM); for (const x of [.68, .8]) h.boya('arka', yuvar(x, 1.02, x + .08, 1.12, .015), KRM); PLAKA(h, 'arka', .62); h.yazi('arka', 0, .86, .14, 'T10X', '#ffffff');
  },
  /** V biçimli krom ızgara, bumerang far ve stop */
  qashqai(h, t) {
    ortak(h, t); const C = .014; h.boya('yan', yumus([[2.5, .86], [2.5, 1.06], [1.8, 1.09], [1.56, 1.1], [1.78, .92]], 2), {...PARLAK, iz: C}); h.boya('yan', [[2.5, 1.015], [1.72, 1.06], [1.72, 1.085], [2.5, 1.045]], ISK); h.boya('yan', yumus([[-2.5, .96], [-2.5, 1.2], [-1.66, 1.18], [-1.42, 1.14], [-1.64, 1.0]], 2), {...KRM, iz: C});
    h.boya('on', yumus([[-.44, 1.0], [.44, 1.0], [.26, .6], [-.26, .6]], 2), {...SIYAH, iz: C}); for (const y of [.7, .78, .86]) h.boya('on', dik(0, y, .3, y + .016), {r: '#3a3f4c', p: .5, iz: 0}); h.boya('on', [[.47, 1.02], [.33, 1.02], [.15, .66], [0, .66], [0, .575], [.25, .575]], {...GUMUS, iz: C}); h.boya('on', [[-.47, 1.02], [-.33, 1.02], [-.15, .66], [0, .66], [0, .575], [-.25, .575]], {...GUMUS, iz: C}); h.boya('on', cember(0, .87, .075), {...GUMUS, iz: C});
    h.boya('on', yumus([[.5, .84], [.5, .97], [.8, 1.04], [1.3, 1.07], [1.3, .9], [.8, .82]], 2), {...PARLAK, iz: C}); h.boya('on', [[.53, .87], [.56, .955], [.8, 1.015], [1.3, 1.045], [1.3, 1.015], [.82, .985], [.62, .935], [.6, .87]], ISK); h.boya('on', cember(.8, .905, .052), {...BEYAZ, far: .9, iz: 0}); h.boya('on', cember(.95, .925, .04), {...BEYAZ, far: .7, iz: 0}); h.boya('on', cember(.8, .56, .05), {...BEYAZ, far: .5, iz: C}); PLAKA(h, 'on', .4);
    h.boya('arka', yumus([[.5, 1.0], [.48, 1.12], [.8, 1.2], [1.3, 1.2], [1.3, .96], [.86, .96]], 2), {...KRM, iz: C}); h.boya('arka', [[.54, 1.05], [.8, 1.1], [1.3, 1.11], [1.3, 1.08], [.82, 1.065], [.6, 1.03]], {r: '#ffd6cf', p: .3, stop: .6, iz: 0}); PLAKA(h, 'arka', .74); h.yazi('arka', 0, 1.02, .1, 'QASHQAI', '#4b5468');
  },
  /** Altıgen krom ızgara, ince farlar, yana uzanan sivri stop */
  focus(h, t) {
    ortak(h, t); const C = .013; h.boya('yan', yumus([[2.5, .78], [2.5, .95], [1.8, .97], [1.45, .99], [1.7, .85]], 2), {...PARLAK, iz: C}); h.boya('yan', yuvar(1.72, .8, 2.5, .825, .01), ISK); h.boya('yan', yumus([[-2.5, .8], [-2.5, 1.14], [-1.62, 1.12], [-1.2, 1.06], [-1.5, .88]], 2), {...KRM, iz: C});
    const alt = k => yumus([[-.47, .97], [.47, .97], [.53, .84], [.36, .5], [-.36, .5], [-.53, .84]].map(([x, y]) => [x * k, .74 + (y - .74) * k]), 1); h.boya('on', alt(1.07), {...GUMUS, iz: C}); h.boya('on', alt(.95), {r: '#0c0e14', p: .5, iz: 0}); for (let i = 0; i < 5; i++) { const y = .56 + i * .078, w = .33 + i * .036; h.boya('on', yuvar(-w, y, w, y + .026, .01), {...GUMUS, iz: 0}); }
    h.boya('on', yumus([[.54, .8], [.55, .9], [.85, .96], [1.3, .98], [1.3, .82], [.8, .76]], 2), {...PARLAK, iz: C}); h.boya('on', cember(.72, .855, .048), {...BEYAZ, far: 1, iz: 0}); h.boya('on', cember(.86, .875, .042), {...BEYAZ, far: .8, iz: 0}); h.boya('on', [[.58, .8], [.8, .775], [1.3, .835], [1.3, .855], [.8, .797], [.6, .82]], ISK); h.boya('on', yumus([[.66, .4], [.98, .46], [.96, .6], [.74, .54]], 2), {...SIYAH, iz: C}); h.boya('on', cember(.82, .5, .04), {...BEYAZ, far: .5, iz: 0}); PLAKA(h, 'on', .35);
    h.boya('arka', yumus([[.66, .84], [.58, 1.04], [.9, 1.13], [1.3, 1.16], [1.3, .82], [.9, .8]], 2), {...KRM, iz: C}); h.boya('arka', yumus([[.8, .93], [.76, 1.02], [1.0, 1.06], [1.02, .95]], 2), {r: '#ffe1dc', p: .3, iz: 0}); PLAKA(h, 'arka', .64); h.yazi('arka', 0, .93, .12, 'FOCUS', '#4b5468');
  },
  /** Yuvarlak hatlı küçük hatchback: iri badem farlar, krom çubuklu dar ızgara, köşede dikey stop */
  corsa(h, t) {
    ortak(h, t); const C = .013; h.boya('yan', yumus([[2.4, .74], [2.4, 1.0], [1.62, 1.03], [1.3, 1.05], [1.5, .86]], 2), {...PARLAK, iz: C}); h.boya('yan', cember(1.66, .92, .06), {...BEYAZ, far: .7, iz: 0}); h.boya('yan', yumus([[-2.4, .9], [-2.4, 1.36], [-1.4, 1.34], [-1.3, 1.18], [-1.46, .94]], 2), {...KRM, iz: C});
    h.boya('on', yumus([[-.4, .77], [.4, .77], [.36, .91], [-.36, .91]], 2), {...SIYAH, iz: C}); h.boya('on', yuvar(-.42, .825, .42, .865, .018), {...GUMUS, iz: C}); h.boya('on', yumus([[-.56, .36], [.56, .36], [.46, .6], [-.46, .6]], 2), {...SIYAH, iz: C}); for (const y of [.44, .52]) h.boya('on', dik(0, y, .47, y + .014), {r: '#3a3f4c', p: .5, iz: 0});
    h.boya('on', yumus([[.46, .7], [.48, .86], [.72, 1.0], [1.3, 1.05], [1.3, .78], [.76, .66]], 2), {...PARLAK, iz: C}); h.boya('on', cember(.66, .82, .085), {...BEYAZ, far: 1, iz: 0}); h.boya('on', cember(.66, .82, .045), {r: '#cfe0ff', p: .2, v: .6, far: .6, iz: 0}); h.boya('on', cember(.86, .87, .065), {...BEYAZ, far: .8, iz: 0}); h.boya('on', cember(.79, .46, .062), {...SIYAH, iz: C}); h.boya('on', cember(.79, .46, .045), {...BEYAZ, far: .5, iz: 0}); PLAKA(h, 'on', .63 - .0);
    h.boya('arka', yumus([[.78, .92], [.72, 1.12], [.8, 1.36], [1.3, 1.36], [1.3, .9]], 2), {...KRM, iz: C}); h.boya('arka', cember(.92, 1.06, .06), {r: '#ffe1dc', p: .3, iz: 0}); PLAKA(h, 'arka', .72); h.yazi('arka', 0, .98, .12, 'CORSA', '#4a3a08');
  },
  /** Köşeli SUV: farlarla birleşen yatay krom ızgara, dikdörtgen stop */
  tiguan(h, t) {
    ortak(h, t); const C = .014; h.boya('yan', yuvar(1.78, .89, 2.5, 1.09, .03), {...PARLAK, iz: C}); h.boya('yan', yuvar(1.82, .91, 2.5, .94, .012), ISK); h.boya('yan', yuvar(-2.5, .98, -1.64, 1.2, .03), {...KRM, iz: C}); h.boya('yan', yuvar(-2.5, 1.07, -1.68, 1.1, .01), {r: '#ffb0a4', p: .3, stop: 1, iz: 0}); h.boya('yan', yuvar(-.52, .5, .66, .53, .012), {...GUMUS, iz: 0});
    h.boya('on', yuvar(-1.3, .885, 1.3, 1.095, .03), {...PARLAK, iz: C}); for (const y of [.915, .985, 1.055]) h.boya('on', yuvar(-.54, y, .54, y + .024, .008), {...GUMUS, iz: 0}); h.boya('on', cember(0, .99, .085), {...GUMUS, iz: C}); h.boya('on', cember(0, .99, .066), {...PARLAK, iz: 0}); h.boya('on', yuvar(.6, .905, 1.3, .932, .01), ISK); for (const x of [.63, .81]) h.boya('on', yuvar(x, .955, x + .14, 1.065, .02), {...BEYAZ, far: .9, iz: 0}); h.boya('on', yuvar(.6, .905, .626, 1.07, .01), ISK);
    h.boya('on', yumus([[-.62, .5], [.62, .5], [.5, .74], [-.5, .74]], 2), {...SIYAH, iz: C}); h.boya('on', yuvar(-.6, .52, .6, .545, .01), {...GUMUS, iz: 0}); h.boya('on', yumus([[.72, .52], [1.0, .56], [.98, .74], [.78, .72]], 2), {...SIYAH, iz: C}); h.boya('on', cember(.87, .64, .042), {...BEYAZ, far: .5, iz: 0}); PLAKA(h, 'on', .58);
    h.boya('arka', yuvar(.54, .97, 1.3, 1.2, .03), {...KRM, iz: C}); h.boya('arka', [[.58, 1.0], [.58, 1.17], [.61, 1.17], [.61, 1.03], [1.3, 1.03], [1.3, 1.0]], {r: '#ffb0a4', p: .3, stop: 1, iz: 0}); h.boya('arka', yuvar(-.62, .5, .62, .53, .012), {...GUMUS, iz: 0}); PLAKA(h, 'arka', .72); h.yazi('arka', 0, 1.02, .11, 'TIGUAN', '#ffffff');
  },
};
