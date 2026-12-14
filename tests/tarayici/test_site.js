// Statik sitenin tarayıcı denetimi (isteğe bağlı; Node.js ve Playwright gerekir, axe-core varsa erişilebilirlik de denetlenir).
// Telefon, tablet ve masaüstü genişliklerinde örnek sayfaları açar: konsol / CSP hataları, başarısız istekler, yatay taşma,
// küçük dokunma hedefleri, tek h1, alt metni; arama önerisi, model sayfası süzgeci ve 404 sayfası.
// Kullanım:
//   python3 scripts/site_uret.py
//   python3 tests/tarayici/sunucu.py site 8123 &        # _headers içindeki CSP ile sunar, olmayan adreste 404.html döner
//   node tests/tarayici/test_site.js http://127.0.0.1:8123 [axe.min.js yolu]
const { chromium } = require('playwright');
const fs = require('fs');

const KOK = (process.argv[2] || 'http://127.0.0.1:8123').replace(/\/$/, '');
const AXE = process.argv[3] && fs.existsSync(process.argv[3]) ? fs.readFileSync(process.argv[3], 'utf8') : null;
const GENISLIK = [
  { ad: 'telefon', width: 360, height: 740, mobil: true },
  { ad: 'tablet', width: 768, height: 1024, mobil: true },
  { ad: 'masaüstü', width: 1366, height: 860, mobil: false },
];
const SAYFALAR = ['/', '/markalar/', '/renault/', '/renault/clio-5-2019-gunumuz/', '/mercedes-benz/', '/hakkinda/', '/gizlilik/', '/olmayan/derin/adres/'];
const hatalar = [];
const hata = (s) => { hatalar.push(s); console.log('  BAŞARISIZ:', s); };

(async () => {
  const tarayici = await chromium.launch();
  // En uzun adlı model sayfasını da ekle (taşma için en zor durum).
  const harita = await (await fetch(KOK + '/sitemap.xml')).text();
  const adresler = [...harita.matchAll(/<loc>[^<]*?(\/[a-z0-9-]+\/[a-z0-9-]+\/)<\/loc>/g)].map((m) => m[1]);
  adresler.sort((a, b) => b.length - a.length);
  const sayfalar = [...SAYFALAR, adresler[0]];

  for (const g of GENISLIK) {
    const ctx = await tarayici.newContext({ viewport: { width: g.width, height: g.height }, isMobile: g.mobil, hasTouch: g.mobil });
    for (const yol of sayfalar) {
      const sayfa = await ctx.newPage();
      const konsol = [];
      sayfa.on('console', (m) => { if (m.type() === 'error') konsol.push(m.text()); });
      sayfa.on('pageerror', (e) => konsol.push(String(e)));
      sayfa.on('requestfailed', (r) => konsol.push('istek başarısız: ' + r.url()));
      sayfa.on('response', (r) => { if (r.status() >= 400 && r.url() !== KOK + yol) konsol.push(r.status() + ' ' + r.url()); });
      await sayfa.goto(KOK + yol, { waitUntil: 'networkidle' });
      const yer = `${g.ad} ${yol}`;
      if (konsol.length) hata(`${yer}: konsol / ağ hatası: ${konsol.join(' | ')}`);
      const olcum = await sayfa.evaluate(() => {
        const gorunur = (el) => { const r = el.getBoundingClientRect(); const s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden'; };
        const tasan = [...document.querySelectorAll('body *')].filter((el) => gorunur(el) && el.getBoundingClientRect().right > document.documentElement.clientWidth + 1 && !el.closest('[hidden]'))
          .slice(0, 3).map((el) => el.tagName.toLowerCase() + '.' + el.className);
        const kucuk = [...document.querySelectorAll('a, button, input, select, summary, label[for]')]
          .filter((el) => gorunur(el) && !el.closest('[hidden], .gizli') && !el.closest('.metin, .bildir, li.oneri-yok'))
          .map((el) => ({ el, r: el.getBoundingClientRect() }))
          .filter(({ r }) => r.height < 24 || r.width < 24)
          .slice(0, 5).map(({ el, r }) => `${el.tagName.toLowerCase()}("${(el.textContent || el.getAttribute('aria-label') || '').trim().slice(0, 20)}" ${Math.round(r.width)}x${Math.round(r.height)})`);
        return {
          yatay: document.documentElement.scrollWidth - document.documentElement.clientWidth,
          tasan, kucuk,
          h1: document.querySelectorAll('h1').length,
          altsiz: [...document.querySelectorAll('img')].filter((i) => !i.hasAttribute('alt')).length,
          stil: getComputedStyle(document.body).fontFamily,
        };
      });
      if (olcum.yatay > 0) hata(`${yer}: yatay taşma ${olcum.yatay}px (${olcum.tasan.join(', ')})`);
      if (olcum.kucuk.length) hata(`${yer}: 24px'ten küçük dokunma hedefi: ${olcum.kucuk.join(', ')}`);
      if (olcum.h1 !== 1) hata(`${yer}: ${olcum.h1} adet h1`);
      if (olcum.altsiz) hata(`${yer}: ${olcum.altsiz} görselde alt yok`);
      if (!/Inter|Manrope/.test(olcum.stil)) hata(`${yer}: stil dosyası yüklenmemiş görünüyor (font: ${olcum.stil})`);
      if (AXE && g.ad !== 'tablet') {
        await sayfa.addScriptTag({ content: AXE }).catch(() => sayfa.evaluate(AXE));
        const sonuc = await sayfa.evaluate(async () => (await window.axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa'] })).violations
          .map((v) => `${v.id} (${v.nodes.length}): ${v.nodes.slice(0, 2).map((n) => n.target.join(' ')).join(' ; ')}`));
        for (const s of sonuc) hata(`${yer}: axe ${s}`);
      }
      await sayfa.close();
    }

    // Arama: "clio 5" önerisi çıkar, tıklanınca model sayfası açılır; klavye ile seçilir.
    const sayfa = await ctx.newPage();
    await sayfa.goto(KOK + '/', { waitUntil: 'networkidle' });
    const kutu = sayfa.locator('[data-ara]').first();
    await kutu.fill('clio 5');
    const ilk = sayfa.locator('[data-oneriler] a').first();
    await ilk.waitFor({ state: 'visible', timeout: 3000 }).catch(() => hata(`${g.ad}: "clio 5" için öneri görünmedi`));
    const rol = await kutu.getAttribute('role');
    if (rol !== 'combobox') hata(`${g.ad}: arama kutusunda role=combobox yok`);
    else if ((await kutu.getAttribute('aria-expanded')) !== 'true') hata(`${g.ad}: öneri açıkken aria-expanded=true değil`);
    await kutu.press('ArrowDown');
    if (rol === 'combobox' && !(await kutu.getAttribute('aria-activedescendant'))) hata(`${g.ad}: ok tuşuyla seçilen öneri aria-activedescendant ile bildirilmiyor`);
    await Promise.all([sayfa.waitForNavigation(), ilk.click()]);
    if (!/\/renault\/clio-5/.test(sayfa.url())) hata(`${g.ad}: öneri tıklanınca Clio 5 açılmadı (${sayfa.url()})`);

    // Model sayfası: motor düğmesi ve kilometre süzgeci.
    await sayfa.goto(KOK + '/renault/clio-5-2019-gunumuz/', { waitUntil: 'networkidle' });
    const toplam = await sayfa.locator('[data-kartlar] > li:not([hidden])').count();
    const motorlar = sayfa.locator('[data-motor]');
    if ((await motorlar.count()) > 2) {
      await motorlar.nth(1).click();
      const suzulen = await sayfa.locator('[data-kartlar] > li:not([hidden])').count();
      if (!(suzulen > 0 && suzulen <= toplam)) hata(`${g.ad}: motor süzgeci beklenmedik sonuç (${suzulen}/${toplam})`);
      await motorlar.nth(0).click();
    }
    await sayfa.fill('#km-kutu', '120000');
    const durum = await sayfa.locator('[data-durum]').textContent();
    if (!/120\.000 km/.test(durum)) hata(`${g.ad}: kilometre durumu güncellenmedi ("${durum}")`);
    await sayfa.close();
    await ctx.close();
  }
  await tarayici.close();
  console.log(hatalar.length ? `${hatalar.length} sorun bulundu` : 'Tüm site denetimleri geçti');
  process.exit(hatalar.length ? 1 : 0);
})();
