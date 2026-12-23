// node uret.js veri.json cikti_klasoru [--kareler 1.2,5,9] : 30 kare/sn JPEG dizisi. Sayfalar kareleri aralarında bölüşür.
const {chromium} = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const [, , vf, cikti, , tek] = process.argv, veri = JSON.parse(fs.readFileSync(vf)), K = +process.env.KARE || 30, ISCI = +process.env.ISCI || 3;
const tip = {'.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2'};
const srv = http.createServer((q, s) => { const u = decodeURIComponent(q.url.split('?')[0]), f = u === '/araba.glb' ? veri.araba : u === '/govde.bin' ? veri.govde_dosya : u.startsWith('/film/') ? path.join(veri.film, path.basename(u)) : path.join(__dirname, path.normalize(u)); fs.readFile(f, (e, b) => { if (e) { s.writeHead(404); return s.end(); } s.writeHead(200, {'content-type': tip[path.extname(f)] || 'application/octet-stream'}); s.end(b); }); }).listen(0, '127.0.0.1', async () => {
  fs.mkdirSync(cikti, {recursive: true}); const N = tek ? tek.split(',').map(Number) : [...Array(Math.round(veri.toplam * K))].map((_, i) => i / K); let sira = 0, hata = 0;
  await Promise.all([...Array(Math.min(ISCI, N.length))].map(async () => {
    const b = await chromium.launch({args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']}), p = await b.newPage({viewport: {width: 1080, height: 1920}});
    p.on('pageerror', e => { hata = 1; console.error('HATA', e.message); }); p.on('console', m => m.type() === 'error' && console.error(m.text()));
    await p.goto(`http://127.0.0.1:${srv.address().port}/akis.html?kalite=${process.env.KALITE || 'hizli'}`); await p.waitForFunction('window.hazir', null, {timeout: 60000}); await p.evaluate(v => kur(v), veri);
    while (sira < N.length) { const i = sira++, ad = path.join(cikti, String(i).padStart(5, '0') + '.jpg'); if (!tek && fs.existsSync(ad)) continue; /* yarıda kalan çizim sürer */ fs.writeFileSync(ad + '.y', Buffer.from(await p.evaluate(t => kare(t), N[i]), 'base64')); fs.renameSync(ad + '.y', ad); }
    await b.close();
  })); srv.close(); process.exit(hata);
});
