// node ikilem_uret.js veri.json klasor [1.2,5,9] : veri.fps kare/sn JPEG dizisi; son değer verilirse yalnız o saniyeler
const {chromium} = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const [, , vf, cikti, tek] = process.argv, veri = JSON.parse(fs.readFileSync(vf)), ISCI = +process.env.ISCI || 4;
const tip = {'.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2', '.webp': 'image/webp', '.png': 'image/png'};
const srv = http.createServer((q, s) => { const u = decodeURIComponent(q.url.split('?')[0]), f = u.startsWith('/foto/') ? veri.araclar[+u.slice(6) - 1].dosya : u === '/logo' ? veri.logo : path.join(__dirname, path.normalize(u)); fs.readFile(f, (e, b) => { if (e) { s.writeHead(404); return s.end(); } s.writeHead(200, {'content-type': tip[path.extname(f)] || 'application/octet-stream'}); s.end(b); }); }).listen(0, '127.0.0.1', async () => {
  fs.mkdirSync(cikti, {recursive: true}); const N = tek ? tek.split(',').map(Number) : [...Array(Math.round(veri.toplam * veri.fps))].map((_, i) => i / veri.fps); let sira = 0, hata = 0;
  await Promise.all([...Array(Math.min(ISCI, N.length))].map(async () => {
    const b = await chromium.launch(), p = await b.newPage({viewport: {width: 1080, height: 1920}}); p.on('pageerror', e => { hata = 1; console.error('HATA', e.message); });
    await p.goto(`http://127.0.0.1:${srv.address().port}/ikilem.html`); await p.waitForFunction('window.hazir'); await p.evaluate(v => kur(v), veri);
    while (sira < N.length) { const i = sira++; fs.writeFileSync(path.join(cikti, String(i).padStart(5, '0') + '.jpg'), Buffer.from(await p.evaluate(t => kare(t), N[i]), 'base64')); }
    await b.close();
  })); srv.close(); process.exit(hata);
});
