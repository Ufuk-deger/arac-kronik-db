# arac-kronik-db

Türkiye'de yaygın olarak kullanılan otomobillerin bilinen kronik sorunlarını
marka, model ve motor bazında listeleyen, her maddesi kaynaklı JSON veritabanı.
Kapsam son 10-15 yılın araçlarıdır: pencere yaklaşık 2008 model yılıdır (üretimi 2008 ve sonrasına uzanan,
Türkiye'de çok bilinen ve satışı olan nesiller); Peugeot, Renault, Ford ve Toyota için pencere 2006'ya kadar uzanır.
Elektrikli araçlar da kapsamdadır. Sorunlar, kaynaklar destekliyorsa üretim yılına göre kırılır
(ör. revizyon öncesi ve sonrası). Motor ve şanzıman sorunlarının yanında, motordan bağımsız
modele (nesle) özgü sorunlar da (cam tavandan su alma, kapı kilidi, boya vb.) "model geneli" kayıtlarda toplanır.

> **Uyarı:** Veriler kullanıcı şikâyetleri, forumlar, servis bültenleri ve geri
> çağırma kampanyaları gibi kamuya açık bilgilerden derlenmiştir ve yalnızca
> bilgi amaçlıdır. Kilometre aralıkları tahminidir; kullanım koşulları, bakım
> geçmişi ve üretim yılına göre büyük ölçüde değişebilir. Satın alma veya
> onarım kararı vermeden önce aracı yetkili bir servise kontrol ettirin.

## Dosyalar

| Dosya | Açıklama |
| --- | --- |
| `data/araclar.json` | Veritabanının kendisi |
| `data/kaynaklar.json` | Kaynak sitelerin kayıt defteri (ad, ülke, tür, güvenilirlik) |
| `data/kapsam.json` | Kapsam planı: markalar, modeller, motor grupları ve kademeleri |
| `schema/araclar.schema.json` | Veri yapısını tanımlayan JSON Schema (draft 2020-12) |
| `scripts/dogrula.py` | Veriyi ve kaynak kurallarını doğrulayan betik (yalnızca Python standart kütüphanesi) |
| `scripts/kaynaklar_md_uret.py` | `KAYNAKLAR.md` dosyasını üretir |
| `scripts/kapsam_md_uret.py` | `KAPSAM.md` dosyasını plan ve veriden üretir |
| `scripts/viewer_uret.py` | Tarayıcıda açılan tek dosyalık görüntüleyiciyi (`viewer/index.html`) üretir |
| `viewer/sablon.html` | Görüntüleyicinin şablonu (arama, marka ve model seçimi, model yılı, kilometre, risk ve elektrikli filtreleri) |
| `tests/test_dogrula.py` | Doğrulayıcının birim testleri (aile kuralları dahil) |
| `tests/test_kapsam.py` | Plan satırlarının kayıtlarla eşleşme kuralları ve `KAPSAM.md` üretimi testleri |
| `tests/test_viewer.py` | Görüntüleyici üretiminin testleri (yer tutucular, gömülü veri, tema ve telefon düzeni) |
| `tests/tarayici/` | Görüntüleyicinin ve sitenin isteğe bağlı tarayıcı testleri (Node.js ve Playwright gerekir) |
| `KAYNAKLAR.md` | Kullanılan forum ve sitelerin listesi, türleri ve güvenilirlik notları |
| `KAPSAM.md` | Hangi marka, model ve motor gruplarının planlandığı, hangilerinin tamamlandığı |
| `DOGRULAMA_RAPORU.md` | Hangi maddelerin doğrulandığı, kaldırıldığı, düzeltildiği ve eklendiği |

## Veri yapısı

```json
{
  "arac_listesi": [
    {
      "marka": "...",
      "model": "...",
      "motor": "...",
      "uretim_yillari": { "baslangic": 2015, "bitis": 2021 },
      "kronik_sorunlar": [
        {
          "sorun_adi": "...",
          "etkilenen_parca": "...",
          "belirtiler": "...",
          "tahmini_km_araligi": "...",
          "risk_seviyesi": "Düşük/Orta/Yüksek",
          "detay": {
            "neden": "...", "teshis": "...", "cozum": "...", "maliyet": "...", "onlem": "..."
          },
          "kaynaklar": ["https://...", "https://..."],
          "donem_kirilimi": [
            { "baslangic": 2015, "bitis": 2018, "durum": "Yaygın", "not": "..." },
            { "baslangic": 2019, "bitis": null, "durum": "Seyrek", "not": "..." }
          ]
        }
      ]
    }
  ]
}
```

| Alan | Açıklama |
| --- | --- |
| `marka` | Üretici adı (ör. `Renault`) |
| `model` | Model adı; kasa kodu ve üretim yılları parantez içinde (ör. `Megane 3 / Fluence (2009-2016)`) |
| `motor` | Motor adı; motor kodu ve gerekiyorsa şanzıman parantez içinde (ör. `1.5 dCi (K9K, EDC)`). Elektrikli araçlarda `Elektrik` ile başlar ve batarya ya da sürüm bilgisi parantez içinde yazılır (ör. `Elektrik (52,4 kWh ve 88,5 kWh)`) |
| `uretim_yillari` | Bu model ve motor kombinasyonunun üretim veya Türkiye satış yılları. `bitis` değeri `null` ise üretim sürüyor |
| `sorun_adi` | Sorunun kısa adı |
| `etkilenen_parca` | Arızanın kaynaklandığı parça veya sistem |
| `belirtiler` | Sürücünün fark edebileceği belirtiler, virgülle ayrılmış |
| `tahmini_km_araligi` | `80.000 - 150.000 km` biçiminde tahmini kilometre aralığı. Motor kayıtlarında zorunludur; yalnızca model geneli kayıtlarda kaynaklarda kilometre yoksa yazılmaz ([Model geneli kayıtlar](#model-geneli-kayıtlar)) |
| `risk_seviyesi` | `Düşük`, `Orta` veya `Yüksek` |
| `kaynaklar` | Sorunu destekleyen sayfaların adresleri (en az iki farklı site) |
| `detay` | İsteğe bağlı. Sorunun nedeni, nasıl anlaşıldığı, yaygın çözümü, bildirilen maliyeti ve önlemi; aşağıya bakın |
| `donem_kirilimi` | İsteğe bağlı. Sorunun üretim yılına göre durumu; aşağıya bakın |

Risk seviyeleri:

- **Düşük:** Konfor veya aşınmaya yönelik, aracı yolda bırakmayan sorunlar (model geneli kayıtlarda kozmetik sorunlar).
- **Orta:** Onarım gerektiren, ihmal edilirse büyüyebilecek sorunlar.
- **Yüksek:** Motor/şanzıman hasarına veya aracın yolda kalmasına yol açabilen,
  onarımı pahalı sorunlar (elektrikli araçlarda batarya, şarj ünitesi ya da 12V akü kaynaklı güç kaybı dahil).

## Ortak motor ve şanzıman aileleri (`aileler`)

Aynı motoru ya da şanzımanı kullanan modeller aynı sorunları paylaşır (ör. 1.5 dCi K9K enjektörü Clio'da da Duster'da da,
DQ200 DSG mekatroniği Polo'da da Octavia'da da). Bu sorunları her modelde baştan yazmak yerine kökte bir `aileler`
listesi tutulur ve kayıtlar aileye bağlanır:

```json
{
  "aileler": [
    {
      "id": "renault-k9k", "ad": "Renault K9K 1.5 dCi (common rail dizel)", "tur": "motor",
      "aciklama": "...",
      "kronik_sorunlar": [ { "id": "enjektor", "sorun_adi": "...", "kaynaklar": ["...", "..."] } ]
    }
  ],
  "arac_listesi": [
    { "marka": "Nissan", "model": "Note (E12, 2013-2017)", "motor": "1.5 dCi 90 (K9K)",
      "aileler": ["renault-k9k"], "kronik_sorunlar": [] },
    { "marka": "Renault", "model": "Clio 4 (2013-2019)", "motor": "1.5 dCi 75/90 (K9K)",
      "aileler": ["renault-k9k"],
      "kronik_sorunlar": [ { "sorun_adi": "Enjektör arızası", "aile_sorunu": "renault-k9k/enjektor", "...": "..." } ] }
  ]
}
```

| Alan | Açıklama |
| --- | --- |
| `aileler[].id` | Küçük harf, rakam ve tirelerden oluşan benzersiz kimlik |
| `aileler[].tur` | `motor`, `sanziman` ya da `sistem` (ör. AdBlue, 48V hafif hibrit, xDrive aktarma) |
| `aileler[].aciklama` | Ailenin hangi modellerde ve hangi yıllarda kullanıldığı (en fazla 500 karakter) |
| `aileler[].kronik_sorunlar[]` | Kayda özgü sorunlarla aynı yapı ve aynı kaynak kuralı (en az iki site); ek olarak aile içinde benzersiz `id` |
| `arac_listesi[].aileler` | Kaydın bağlı olduğu aile kimlikleri |
| `kronik_sorunlar[].aile_sorunu` | `aile_id/sorun_id`. Kaydın kendi sorununun, o aile sorununun bu modelde de bildirildiğini gösterir; görüntüleyicide aile sorunu yerine bu kayıt gösterilir |

Kurallar:

- Bir kaydın en az bir kayda özgü sorunu **ya da** en az bir ailesi olmalıdır. Kayda özgü sorunu olmayıp yalnızca ailesi
  olan kayıt **◐ (yalnızca ortak aile kaynağıyla)** sayılır: o modele özgü bir şikâyet doğrulanmamıştır, gösterilen sorunlar
  aynı motoru ya da şanzımanı kullanan diğer modellerin kaynaklarına dayanır. Görüntüleyicide bu sorunlar kesik
  çerçeveli "Ortak aile" etiketiyle, kayda özgü bildirimi de olanlar "Aile: ... · bu modelde de bildirilmiş" etiketiyle gösterilir.
- Aile bağı otomatik kurulmaz: her bağ modelin, üretim yılının ve motor kodunun eşleştiği bilinen bir kombinasyona
  dayanır; emin olunmayan eşleşme eklenmez. Kanıt yalnızca bir motor sürümü için varsa aile o sürüme göre daraltılır
  (ör. VAG 1.2 TSI ve 1.4 TSI ayrı aileler; 1.6 TDI enjektörü ayrı, EGR / DPF ayrı).
- Hangi modelin hangi motor ya da şanzımanla (hangi yıllarda, Türkiye'de) satıldığı bilgisi kaynaklarla tek tek doğrulanmamıştır; editoryal bilgiye dayanır ve
  yalnızca ◐ kayıtlarında değil tüm aile bağlarında geçerlidir. Hatalı bir eşleşme görürseniz kaydı ya da aile bağını düzeltin; satın almadan önce
  aracın motor kodunu ruhsattan ya da şasi numarasından kontrol edin.
- Her aile en az bir kayıtta kullanılmalıdır; bilinmeyen aileye ya da aile sorununa işaret eden ya da kaydın bağlı olmadığı
  aileden `aile_sorunu` yazan kayıt doğrulayıcı hatasıdır.
- Aile sorunlarının kaynakları da `KAYNAKLAR.md` site ve kullanım sayımlarına dahildir.

## Model geneli kayıtlar

Her sorun motor ya da şanzımandan gelmez: cam tavandan su alma, kapı kilidi arızası, boya atması, multimedya
donması, ön takım sesi gibi sorunlar modelin kendisine (kasaya, nesle) bağlıdır ve motor sürümüne göre değişmez.
Bunlar motor kayıtlarına tek tek yazılmak yerine, aynı modelin **model geneli** kaydında bir kez toplanır:

```json
{ "marka": "Volkswagen", "model": "Golf 7 / 7.5 (2012-2020)", "motor": "Tüm motorlar (model geneli)",
  "uretim_yillari": { "baslangic": 2012, "bitis": 2020 },
  "kronik_sorunlar": [ { "sorun_adi": "Cam tavan çerçevesinde çatlak ve içeri su sızması", "risk_seviyesi": "Orta",
                         "kaynaklar": ["https://...", "https://..."] } ] }
```

- `motor` alanı sabit olarak `Tüm motorlar (model geneli)` yazılır; görüntüleyicide modelin kartında en üstte, koyu kenarlı "Genel sorunlar" bölümü olarak görünür.
  Model geneli kayıt motor/şanzıman ailesine bağlanamaz (`aileler` yazılamaz) ve en az bir sorunu olmalıdır.
- Sorunlar aynı kaynak kuralına uyar: en az iki farklı site ve en az biri deneyim ya da resmî türünde (şikâyet, forum, anket, haber, dava haberi).
- **`tahmini_km_araligi` bu kayıtlarda isteğe bağlıdır.** Sızdırmazlık, boya, iç mekân ve elektronik sorunları yaşa ve kullanıma bağlıdır;
  kaynaklar genellikle kilometre yazmaz. Kilometre yoksa aralık uydurulmaz, alan boş bırakılır ve görüntüleyici çubuk yerine
  "Kaynaklarda kilometre bilgisi yok" yazar. Kaynak kilometre veriyorsa (ör. "ilk 30 bin km'de") yine yazılır. Kilometre filtresi
  kilometresi olmayan sorunları elemez.
- Bir sorun yalnızca belli motor sürümlerinde bildiriliyorsa bu sorun adında söylenir (ör. "1.4 sürümlerde bildirildi").
  Yalnızca bir motora bağlı sorunlar yine motor kaydına ya da ailesine yazılır.
- Risk seviyesi bu kayıtlarda da aynı ölçekle verilir: **Düşük** kozmetik ya da konfor sorunları (boya, döşeme, ses), **Orta** onarım gerektiren
  ya da iç mekâna su sızdıran sorunlar, **Yüksek** güvenliği (fren, direksiyon, hava yastığı, aydınlatma) ya da elektroniği tehlikeye atan sorunlar.
- Model geneli taraması modelden modele yapılır ve `KAPSAM.md` içinde ayrı izlenir: ✓ sorun bulunan, – aranıp iki bağımsız site bulunamayan
  (nedeniyle; ör. yalnızca Şikâyetvar'da geçen sorunlar). Satırı olmayan bir modelde bu sorunlar henüz aranmamıştır; satırı olmaması
  "sorun yok" demek değildir. Bir motor kaydının model adı satırdaki yazımdan farklıysa (ör. "3 Serisi (F30 LCI, 2015-2019)" ve
  "3 Serisi F30" satırı) satırın `eslesme.tarama` listesine eklenir; bu liste yalnızca `KAPSAM.md` içindeki "taranmış modele ait
  motor kaydı" sayımında kullanılır (testler her parçanın gerçek bir motor kaydında bulunduğunu denetler).

## Dönem kırılımı

Aynı motor her üretim yılında aynı sorunu yaşamaz: bir revizyon sorunu azaltabilir,
bir parti sorunu artırabilir. `donem_kirilimi` bu farkı yıl aralıklarıyla gösterir.
Örneğin Astra K 1.4 Turbo'da piston ve segman kırılması 2015-2018 üretiminde
`Yaygın`, 2019 sonrasında (yeniden tasarlanan segmanlar ve yeni motor kodlarıyla)
`Görülebilir` olarak işaretlidir.

| `durum` | Anlamı |
| --- | --- |
| `Yaygın` | Kaynaklar bu dönem için sorunu sık ve tekrar eden biçimde bildiriyor |
| `Görülebilir` | Bildirimler var ama sık değil ya da dönem sınırı net değil |
| `Seyrek` | Kaynaklar sorunun azaldığını ya da düzeltildiğini yazıyor; risk sıfır demek değildir |

Okurken dikkat edilecekler:

- `durum`, kaynaklardaki bildirim yoğunluğuna dayanan editoryal bir sınıflandırmadır; istatistik değildir.
- Listelenmeyen yıllar için kaynaklarda ayrı bir bilgi bulunamamıştır. Bu, "sorun yok" anlamına gelmez.
- Dönemler yıla göre sıralı ve birbiriyle çakışmayan olmalı, aracın `uretim_yillari` aralığı içinde kalmalıdır.
- Revizyon yıllarını kaynaklar farklı verebilir (ör. 7 mm zincirden 8 mm zincire geçiş). Bu durumda `not` alanında belirtilir; şasi numarasıyla kontrol edin.

## Motor versiyonları

Aynı motor adı altında birden fazla versiyon olabilir: farklı motor kodu, güç, şanzıman, kasa/nesil ya da
makyaj. Veritabanı bunları şu kurala göre ele alır:

- **Kaynaklar versiyonları ayırt ediyorsa ayrı kayıt açılır.** Sorun listesi, kilometre aralığı ya da risk
  versiyona göre değişiyorsa tek kayıtta birleştirmek yanıltır. Örnekler: Mercedes M271 Kompressor (W203 / W204,
  2002-2010) ile M271 EVO CGI turbo (W204, 2009-2014); BMW N47 zincir sorunu için 320d (N47D20), 116d (N47D16) ve
  520d (N47D20); Nissan Qashqai J11'de 1.5 dCi / 1.6 dCi (K9K / R9M) turbo hortumu, 1.6 dCi Xtronic CVT ve
  1.2 DIG-T Xtronic CVT; aynı 1ND-TV motorlu Toyota Corolla E150 ile Auris.
- **Versiyon kayıt içinde yıla göre değişiyorsa `donem_kirilimi` kullanılır** (yukarıya bakın).
- **Kaynaklar ayırt etmiyorsa kayıt bölünmez.** Örneğin N47'de 177 ve 184 bg sürümleri arasındaki fark yalnızca
  forum yorumlarında geçiyor ve doğrulanmadı; bu yüzden ayrı kayıt yok, fark ilgili `donem_kirilimi` notunda.
- Aynı motoru paylaşan modeller ayrı kayıt olarak durur (ör. 1.6 TDI CAYC: Polo ve Caddy). Bir kaydın verisi başka
  bir modelin kayıtlarından alındıysa bu metinde belirtilir (ör. Opel Grandland X DV5 kilometre aralığı Peugeot / Citroën
  kaydındaki kaynaklardan).
- Motor ve şanzıman kaynaklı sorunlar (ör. 1.5 TSI yağ eksiltmesi, 48V hafif hibrit sistem arızası, K9K enjektörü) ortak
  aileye yazılır ([Ortak motor ve şanzıman aileleri](#ortak-motor-ve-şanzıman-aileleri-aileler)). Modele özgü şikâyeti de
  olan kayıtlar kendi sorununu `aile_sorunu` ile aileye bağlar; modele özgü kaynağı olmayanlar ◐ olarak yalnızca aile
  sorunlarını gösterir ve planda notla belirtilir. Aile sorunu başka bir modelin kaynağına dayandığı için bu kayıtlar
  doğrudan kanıtı sınırlı sayılır.

## Elektrikli araçlar

Elektrikli araçlar (tam elektrikliler; hibritler ve plug-in hibritler bir sonraki bölümde) diğer kayıtlarla aynı
kurallarla eklenir: her sorun için en az iki site, bunlardan en az biri deneyim ya da resmî türünde. Elektrikli
araçlara özgü noktalar:

- `motor` alanı `Elektrik` ile başlar; sorunlar batarya, şarj (dahili şarj cihazı OBC, entegre şarj kontrol ünitesi ICCU), 12V yardımcı akü, elektrik tahrik sistemi ve yazılım gibi parçalara aittir.
- Filtre kutusundaki "Yalnızca elektrikli araçlar" seçeneği ya da arama kutusuna `elektrik` yazmak yalnızca bu kayıtları gösterir.
- Filo genç olduğu için (Türkiye'de çoğu 2022 sonrası) kilometre verisi azdır; şikâyet sahipleri çoğu zaman kilometre yazmaz. Kaynakta kilometre yoksa aralık araçların yaşına göre kaba tahmin edilir ve bu ilgili `detay` metninde söylenir.
- Aynı batarya ve motor değerlerine sahip kardeş modellerde (ör. Opel Astra Electric ve Peugeot e-308: 54 kWh, 115 kW / 156 PS) modele özgü ikinci site bulunamazsa kardeş modelin kaynağı kullanılabilir; bu durum ilgili kaydın `detay` metninde açıkça yazılır ve o kayıt doğrudan kanıtı sınırlı sayılır (Astra Electric gibi).
- Bir model iki batarya / güç sürümüyle satılıyorsa (ör. Peugeot e-208 / e-2008, Opel Mokka, Citroën ë-C4: 50 kWh / 136 PS ve 2024 sonrası 54 kWh / 156 PS) ve kaynaklar sürümleri ayırt etmiyorsa kayıt bölünmez; `motor` alanı iki sürümü söyler, `donem_kirilimi` hangi dönemin hangi sürüme denk geldiğini açıklar.
- Geri çağırma kayıtlarının çoğu ABD (NHTSA) ya da Avrupa (KBA) kaynaklıdır. Türkiye'deki araçların kapsamı doğrulanamıyorsa bu kayıtta belirtilir; doğrulanamayan aileler `KAPSAM.md` içinde nedenleriyle `–` olarak durur.

## Hibrit ve plug-in hibrit araçlar

Tam hibritler, hafif (48V) hibritler ve plug-in hibritler (PHEV) 14. aşamadan itibaren kapsamdadır; kanıt kuralı diğer kayıtlarla aynıdır
(her sorun için en az iki site, biri deneyim ya da resmî türünde). Hibritlere özgü noktalar:

- `motor` alanı içten yanmalı motoru ve hibrit sistemi birlikte yazar; plug-in sürümlerde `PHEV` ibaresi ve varsa batarya kapasitesi geçer.
- İçten yanmalı motorun ve şanzımanın sorunları ilgili ortak aileye yazılır; hibrit sisteme özgü sorunlar (yüksek voltlu batarya, inverter, DC-DC dönüştürücü, şarj girişi ve şarj cihazı, 12V akü, yazılım) kayda ya da hibrit sistem ailesine yazılır.
- Hafif hibrit sistemler (ör. VAG 48V eTSI / e-TEC) daha önceki aşamalardan beri kapsamdadır.
- Türkiye'de plug-in hibrit satışı 2024-2025'te hızla büyüdüğünden Türkçe şikâyet verisi azdır. Volvo T8 ve BMW X5 xDrive45e kayıtları geri çağırma (NHTSA) belgelerine dayanan ortak aile kayıtlarıdır; Türkiye kapsamı doğrulanamadığı kayıtta ve plan notunda yazılıdır. Yeterli kanıt çıkmayan hibrit modeller (Hyundai / Kia hibritleri, BYD Seal U DM-i, MG HS PHEV, Honda HR-V e:HEV, Passat B9 e-Hybrid) [KAPSAM.md](KAPSAM.md) içinde `–` olarak nedenleriyle listelenir.
- Türkiye'de satıldığı kaynakla gösterilemeyen modeller (ör. Kuga PHEV) plana alınmaz.

## Ayrıntılar (`detay`)

Sorun satırı "ne bozulur, hangi belirtiyi verir" sorusunu yanıtlar; `detay` ise sonrasındaki soruları
kaynakların anlattığı kadarıyla yanıtlar. Beş alanı vardır; hepsi isteğe bağlıdır (en az biri dolu
olmalı, her biri en fazla 800 karakter):

| Alan | İçerik |
| --- | --- |
| `neden` | Kaynaklarda öne sürülen neden ya da nedenler |
| `teshis` | Nasıl anlaşılır: ayırt edici belirti, kontrol sırası, karıştırılan benzer arızalar |
| `cozum` | Kullanıcı ve ustaların bildirdiği yaygın çözüm; tartışmalı olanlar belirtilir |
| `maliyet` | Yalnızca kaynakta geçen rakamlar, kaynağı ve dönemi belirtilerek. Rakam bulunamadıysa alan yazılmaz |
| `onlem` | Rehber ve kullanıcıların önerdiği önlemler, kaynakların verdiği kontrol aralıkları |

Okurken dikkat edilecekler:

- Kaynak anlatımlarının özetidir; üreticinin ya da yetkili servisin talimatı değildir.
- `neden` alanı kaynaklarda öne sürülen açıklamaları verir, kesin teknik tespit olmayabilir.
- Maliyetler bildirim tarihine göre eskir; güncel fiyat değil büyüklük sırası olarak okuyun. Tarihi belli olmayan ya da başka motora ait rakamlar alınmaz.
- Bilgi tek bir kaynaktan geliyorsa metinde kaynağın adı geçer (ör. "Carsece rehberi ... tahmin ediyor"); bilgi yalnızca bir parça satıcısı ya da blogdan geliyorsa bu belirtilir.
- Kaynakların ayrıştığı noktalar (ör. kabul edilebilir yağ eksiltme sınırı) tek bir değere indirilmez, değerler kaynaklarıyla birlikte sıralanır.
- Başka bir model, motor ya da pazarın (ör. ABD servis bülteni, geri çağırma ya da fiyatı) bilgisi kullanıldıysa bu metinde söylenir; Türkiye için geçerliliği doğrulanmadıysa o da belirtilir.
- Kaynakta bulunmayan alan yazılmaz: bütün sorunların ayrıntısı vardır ama her sorunda beş alanın hepsi dolu değildir.

## Kaynak kuralı

Bir sorun veritabanına ancak şu koşullarla girer:

1. `kaynaklar` içinde **en az iki farklı sitenin** sayfası bulunur.
2. Kaynaklardan en az biri deneyime ya da resmî belgeye dayanır: forum, şikâyet
   platformu, sahip anketi, dava haberi, haber veya resmî belge. Yalnızca blog,
   parça satıcısı veya derleme sitesiyle desteklenen sorunlar alınmaz.
3. Her sitenin `data/kaynaklar.json` içinde tanımlı olması gerekir.

**İstisna (19. aşama):** `data/kaynaklar.json` içinde `tek_basina_yeterli: true` işaretli bir sitenin
(şu an yalnızca [andcetin.com](https://andcetin.com/), veritabanı sahibinin kararıyla) sayfası kaynaklar arasındaysa
tek kaynak yeter; 1. ve 2. madde aranmaz. Bu sitenin yazısında kilometre aralığı yoksa motor ve aile sorunlarında da
`tahmini_km_araligi` boş bırakılır, aralık uydurulmaz.

Kullanılan sitelerin listesi ve güvenilirlik notları için
[KAYNAKLAR.md](KAYNAKLAR.md), doğrulama sırasında yapılan değişiklikler için
[DOGRULAMA_RAPORU.md](DOGRULAMA_RAPORU.md), kapsam ve ilerleme için [KAPSAM.md](KAPSAM.md)
dosyalarına bakın.

## Görüntüleme

```sh
python3 scripts/viewer_uret.py
```

`viewer/index.html` oluşur (`.gitignore` içindedir); veriler dosyanın içine gömülür, sunucu gerekmez. Sayfada:

- **Arama:** araç adı (Egea, Golf, X5) yalnızca araç kayıtlarının marka, model ve motor alanında aranır; motor kodu, parça ve
  belirti (K9K, DSG, triger) araç kimliğinde ve sorun metinlerinde aranır. Adı yalnızca başka kayıtların metninde geçen araçlar
  ("Tucson" yazınca ortak sorun metninde Tucson'dan söz eden Accent Blue gibi) "Yalnızca metninde geçen kayıtlar" bölümünde
  ayrıca sayılır. "Egea 2018" gibi aramalarda model yılı filtre olarak okunur. "Q3", "X5" gibi kısa model kodları kelime
  başında aranır (ör. "DQ381" içindeki "q3" eşleşmez).
- **Model kartları:** her model tek kartta gösterilir; başlıkta kasa kodu yerine üretim yılları yazar (ör. "Qashqai 2014–2021").
  Kartta önce motordan bağımsız "Genel sorunlar", altında her motor / şanzıman sürümüne özgü sorunlar listelenir. Aynı adın ilk
  parçasını taşıyan kayıtlar ("Clio 4" ve "Clio 4 / Captur", "Octavia" ve "Octavia A7") birlikte ele alınır; model geneli kayıt
  nesil çapasıdır ve motor kaydı yılları en çok örtüşen çapanın kartına girer. Model geneli kaydı olmayan nesillerde yılları
  örtüşen kayıtlar tek kartta birleşir. Kasa kodu aramada kullanılmaya devam eder ("j11", "e90" gibi).
- **Seçim:** marka ve model (marka seçilince model listesi açılır; model seçenekleri "Ad · yıllar" biçimindedir). Marka
  seçeneğinin yanındaki sayı model kartı, model seçeneğinin yanındaki sayı kayıt (bölüm) sayısıdır; diğer filtrelere göre güncellenir.
- **Model yılı ve kilometre:** model yılı girilince yalnızca o yılı kapsayan kayıtlar kalır ve yıl kırılımı olan sorunlarda
  yılınızın dönemi işaretlenir. Kilometre girilince sorunlar "Bu kilometrede" ve "Yaklaşıyor" (aralığın başlangıcına en fazla
  20.000 km kala) olarak işaretlenir ve satırlar buna göre sıralanır; "Yalnızca kilometreme uyanlar" kutusu bunların dışındakileri
  eler (kilometre bilgisi olmayan model geneli sorunlar kalır). "120" gibi bin biriminde yazılan değer 120.000 km okunur.
- **Risk** çipleri, **elektrikli** filtresi ve etkin filtre çipleri (tek tıkla kaldırılır).
- **Satırlar kapalı gelir:** başlık, risk, kilometre çubuğu ve belirti özeti görünür; satıra tıklayınca parça, belirtiler, dönem,
  ayrıntılar (neden, teşhis, çözüm, maliyet, önlem) ve kaynaklar açılır. "Hepsini aç / kapat" görünen satırlara uygulanır.
  Liste yaklaşık 24 bölümlük sayfalarla yüklenir; bir model kartı sayfalar arasında bölünmez ("Daha fazla göster").
- **Telefon:** filtreler "Filtreler" düğmesinin arkasındadır; arama kutusu yapışkan çubukta kalır.

Sayfanın altındaki "Kayıt açılmayan gruplar" bölümü, `data/kapsam.json` içinde kaydı olmayan satırları gösterir:
**Arandı** işaretlilerde kaynak arandı ama iki siteyle desteklenen, o motora özgü bir sorun bulunamadı (nedeni yazılıdır);
**Sırada** işaretliler listeye alındı ama henüz araştırılmadı. Arama kutusu, marka, model yılı ve elektrikli filtresi bu
bölüme de uygulanır (model, risk ve kilometre filtreleri açıkken bölüm gizlenir); sayfanın üstündeki bağlantı bölümü açar.
Bir araç ne kayıtlarda ne de bu bölümde yoksa planda hiç yer almıyordur.

Arayüz testi (isteğe bağlı; Node.js ve Playwright gerekir): `node tests/tarayici/test_viewer.js $PWD/viewer/index.html`
filtreleri gerçek tarayıcıda sürer (arama, yıl, risk, marka ve model, kilometre, düzen, koyu tema);
`tests/tarayici/fuzz_viewer.js` rastgele filtre kombinasyonlarını bağımsız hesaplanan beklentiyle satır satır karşılaştırır.

Sitenin tarayıcı denetimi (isteğe bağlı): telefon (360 px), tablet (768 px) ve masaüstü (1366 px) genişliğinde örnek sayfaları
açar; konsol ve CSP hataları, yatay taşma, 24 px'ten küçük dokunma hedefleri, başlık ve alt metni, arama önerisi, model süzgeci
ve 404 sayfasını denetler. `axe.min.js` (axe-core) yolu verilirse WCAG 2.1 AA denetimi de yapılır.

```bash
python3 scripts/site_uret.py
python3 tests/tarayici/sunucu.py site 8123 &     # _headers içindeki CSP ile sunar, olmayan adreste 404.html döner
node tests/tarayici/test_site.js http://127.0.0.1:8123 [node_modules/axe-core/axe.min.js]
```

## Web sitesi (statik)

`scripts/site_uret.py` herkese açık web sitesini `site/` klasörüne üretir (klasör git'e eklenmez, her yayında yeniden üretilir):

```bash
python3 scripts/site_uret.py                       # site/ klasörünü üretir
python3 -m http.server 8000 --directory site       # yerelde önizleme: http://localhost:8000
python3 scripts/site_uret.py HEDEF --onizleme      # bağlantıları index.html'e giden, dosya olarak gezilebilen önizleme
```

- **Görseller:** marka logoları `data/logolar/logolar.json` (Simple Icons, CC0; 29 marka, olmayanlarda baş harf rozeti).
  Model fotoğrafları `data/gorseller/gorseller.json` ile eklenir (yalnızca açık lisanslı; yazar ve lisans fotoğrafın altında yazar);
  fotoğrafı olmayan modelde kasa tipine göre çizim gösterilir. Ayrıntı: `data/gorseller/BENIOKU.md`.
- **Tasarım:** her sayfada üstte araç arama (yazdıkça öneri; "clio5", "egea 2018" gibi yazımlar da tutar); ana sayfada büyük arama,
  marka seçici ve "çok bakılanlar" (`data/site.json` → `populer`); model sayfasında risk özet çubuğu, motor ve kilometre süzgeci ve
  riske göre sıralı tek sorun listesi (her kartta hangi motorda görüldüğü ve 0-250.000 km'lik kilometre çizgisi). Süzgeç JavaScript
  olmadan gizlenir, tüm sorunlar yine görünür.
- **Sayfalar:** her model ve nesil için ayrı sayfa (`/renault/clio-4-2013-2019/`), marka sayfaları, markalar dizini, model aramalı
  ana sayfa, hakkında / yöntem, gizlilik, `sitemap.xml`, `robots.txt` ve `404.html`. Model sayfalarındaki gruplama görüntüleyicideki
  model kartlarıyla aynıdır (önce genel sorunlar, sonra motora özgü bölümler).
- **Yayınlanan alanlar:** marka, model, üretim yılları, motor, sorun adı, belirtiler, risk ve tahmini kilometre; motor / şanzıman ailesinin adı.
  **Yayınlanmayanlar:** kaynak bağlantıları, kaynak site adları ve uzun açıklamalar (`detay`); bunlar veritabanında dayanak olarak kalır.
  `tests/test_site.py` üretilen sayfalarda hiçbir kaynak alan adının ya da site adının geçmediğini, dış bağlantı olmadığını ve
  ayrıntı metinlerinin siteye girmediğini denetler.
- **İndeksleme eşiği:** modele özgü sorunu olmayan (yalnızca ortak motor / şanzıman sorunları gösteren) sayfalar
  `noindex, follow` taşır, site haritasına girmez ve başında "henüz derinlemesine taranmadı" notu çıkar; tek özgü sorunu olanlarda
  "liste eksik olabilir" notu çıkar. Modele özgü sorun eklendikçe sayfa kendiliğinden dizine açılır.
- **Eksik sorun bildirimi:** `data/site.json` içinde `bildirim_formu` (ör. bir Google Forms adresi) verilirse her model sayfasının
  sonunda "Eksik sorunu bildirin" bağlantısı çıkar; yalnızca `eposta` verilirse adres yazılır; ikisi de boşsa çağrı gösterilmez.
- **Ayarlar:** site adı, adresi (canonical, site haritası), slogan ve iletişim e-postası `data/site.json` içindedir; isim ve alan adı
  kesinleşince yalnızca bu dosya değişir.
- **Yayın:** çıktı tamamen statik HTML ve CSS olduğu için Cloudflare Pages, Netlify ya da GitHub Pages ile ücretsiz barındırılabilir.
  Derleme komutu `python3 scripts/site_uret.py`, yayın klasörü `site`. Çerez ve ziyaretçi takibi yoktur. Adım adım kurulum ve
  yayın sonrası kontrol listesi: `YAYIN.md`.
- **Dağıtım dosyaları:** `_headers` (CSP ve güvenlik başlıkları, önbellek), yerel yazı tipleri (`data/fontlar`, OFL; üçüncü taraf
  istek yok), favicon ve paylaşım görseli (`data/logo`). `tests/test_site.py` kırık iç bağlantı, eksik font dosyası ve dış sunucuya
  giden istek olmadığını denetler; `tests/test_yazim.py` sorun adı ve belirtilerin `YAZIM.md` kurallarına uyduğunu denetler.

## Doğrulama

```sh
python3 scripts/dogrula.py
python3 -m unittest discover tests
```

Betik; zorunlu alanları, tanımsız alanları, risk seviyesi değerlerini,
kilometre aralığı biçimini (alt sınırın üst sınırdan küçük olması dahil),
üretim yıllarını ve dönem kırılımı kurallarını (sıralı, çakışmayan, üretim yılları
içinde), `detay` alanlarını (tanımlı beş alan, boş olmayan, en fazla 800 karakter), aynı marka/model/motor üçlüsünün tekrar edilmemesini, aile kurallarını
(benzersiz kimlik, bilinen ve kullanılan aile, geçerli `aile_sorunu` bağı, en az bir sorun ya da aile) ve kaynak kuralını
kontrol eder. Hata bulunursa sıfırdan farklı bir çıkış koduyla sonlanır; başarılı
çalışmada yalnızca iki siteyle desteklenen (sınırlı doğrulamalı) madde sayısını da yazar.

## Katkı

1. `data/araclar.json` içine yeni aracı marka ve model sırasını koruyarak ekleyin.
2. Her sorun için en az iki farklı sitede destekleyici sayfa bulun ve adreslerini
   `kaynaklar` alanına yazın. Yeni bir site kullanıyorsanız `data/kaynaklar.json`
   içine ekleyin.
3. Aynı motoru paylaşan araçlar (ör. 1.5 dCi kullanan Renault ve Dacia
   modelleri) her biri ayrı kayıt olarak eklenir. Kaynakların motor kodu, güç, şanzıman ya da
   nesil bakımından ayırt ettiği versiyonlar da ayrı kayıttır; ayırt edilmeyenler bölünmez
   ([Motor versiyonları](#motor-versiyonları)).
4. `python3 scripts/dogrula.py` komutunun hatasız tamamlandığından emin olun,
   ardından `python3 scripts/kaynaklar_md_uret.py` ve `python3 scripts/kapsam_md_uret.py` ile
   `KAYNAKLAR.md` ve `KAPSAM.md` dosyalarını yenileyin.
5. Kaynak bulunamayan bir model/motor grubu için sorun uydurmayın; `data/kapsam.json`
   içinde ilgili satıra `"sonuc": "yetersiz-kanit"` ve nedenini yazın.
6. `data/kapsam.json` satırlarında birleşik etiket (ör. `1.4 TSI / 1.6 TDI`) kullanıyorsanız her
   alternatif `eslesme` içinde ayrı parça olmalı ve en az bir kayda denk gelmelidir; yalnızca bir
   kısmı kayıtlıysa satırı bölün (testler denetler).
7. Bir motor ya da şanzıman sorunu en az iki modelde bildiriliyorsa onu `aileler` içine alın; aynı motoru kullandığı
   kesin olan modelleri aileye bağlayın (kayıt yoksa `kronik_sorunlar: []` ile yalnızca aileli kayıt açın) ve plan
   satırına modele özgü kaynak aranmadığını ya da bulunmadığını not edin. Motor kodu, model yılı ya da piyasa
   (Türkiye'de satılıp satılmadığı) belirsizse bağ kurmayın.

## Sosyal medya videoları

`scripts/video_uret.py` her sorun için Instagram Reels ve TikTok'a uygun dikey video (1080×1920, 30 kare/sn, H.264) üretir:
arka planda aracın fotoğrafı (yoksa kasa tipi çizimi), üstte marka logosu ve model, sorun adı yazılarak gelir, belirtiler cümle
cümle, sonra kilometre ve motor, kapanışta site adresi. Yanına paylaşım metni (açıklama ve etiketler) `.txt` olarak yazılır.

```bash
python3 scripts/video_uret.py renault/clio-5-2019-gunumuz            # en riskli sorun
python3 scripts/video_uret.py renault/clio-5-2019-gunumuz --sira 3   # riske göre 3. sorun
python3 scripts/video_uret.py renault/clio-5-2019-gunumuz --hepsi    # modelin tüm sorunları
```

`--ses` eklenirse video Google Cloud Text-to-Speech ile Türkçe seslendirilir (sakin erkek sesi, `scripts/seslendirme.py`).
Ses cümle cümle üretilir ve her yazı, ses o cümleye geldiğinde ekrana gelir. API anahtarı koda yazılmaz; ortamın ağ ayarlarında
`texttospeech.googleapis.com` için `X-Goog-Api-Key` başlığıyla saklanır. Üretilen sesler `.seslendirme/` klasöründe önbelleğe alınır.

Çıktı `videolar/` klasörüne yazılır (git'e eklenmez). Müzik videoya gömülmez; telif sorunu olmaması için Instagram ve TikTok'un
uygulama içi müzik kütüphanesinden eklenmelidir. Video şablonu `scripts/video/sablon.html`, kaydedici `scripts/video/kaydet.js`.

### İkilem videoları: iki araç, "1 mi, 2 mi?"

`data/video/ikilem.json` iki aracı ve konuşma metnini tanımlar; km aralığı, risk ve kaynak sayısı `data/araclar.json`'daki kayıttan
okunur, en az 2 bağımsız kaynağı olmayan kayıt reddedilir. Üstte başlık, solda arka planı silinmiş araç fotoğrafı, sağda sayarak gelen
rakam; konuşulan araç parlak, diğeri soluk durur. Bir video birkaç dakikada çizilir (60 kare/sn).

```bash
python3 scripts/foto_hazirla.py corolla.jpg /tmp/corolla --yalniz-kesim --plaka 1717,699,1841,638,1833,717,1716,782 --plaka-yazi caronic
python3 scripts/ikilem.py corolla-egea --kareler 1.8,13.6,25    # deneme kareleri
python3 scripts/ikilem.py corolla-egea                          # video ve paylaşım metni
```

Kesilen araçlar `data/video_foto/ikilem/` altında, yazarı ve lisansıyla durur. Yalnız yayın izni açık fotoğraf kullanılır (ör. Wikimedia
Commons CC BY / CC BY-SA); atıf videonun kapanışına ve paylaşım metnine yazılır.
Cümlelerde `{180|yüz seksen}` altyazı ve okunuşu ayırır, `[1]` aracı öne çıkarır, `[1b]` bilgisini açar.

### Tek araç videoları: gerçek fotoğraf ve temsili uyarı ekranı

`data/video/tek.json` aracı, sorunları ve onaylı konuşma metnini tanımlar; km, risk ve kaynak sayısı araç ya da motor ailesi kaydından
okunur. Araç geniş planda numaralı noktalarla açılır, kamera her sorunda ilgili noktaya yaklaşır, altta sürücünün göreceği uyarı
("Temsili ekran") belirir, kapanışta liste kalır. İkilem videolarıyla ortak çizim `scripts/tema/duz.js` dosyasındadır.

```bash
python3 scripts/foto_hazirla.py golf.jpg /tmp/golf --yalniz-kesim --parlama ... --karart ...   # yansıma yazısı silinir, cam koyulaşır
python3 scripts/tek_arac.py golf-8-1-5-etsi --kareler 0,4.1,9     # deneme kareleri
python3 scripts/tek_arac.py golf-8-1-5-etsi                       # video ve paylaşım metni
```

Sorun listesi ve metin çizimden önce kullanıcıya gösterilir, onaydan sonra çizilir. Fotoğraflar `data/video_foto/tek/` altında, yazarı ve lisansıyla durur.

### Karşılaştırma videoları: iki araç, hareketli grafikler

`data/video/karsilastirma.json` iki aracı, başlıkları ve konuşma metnini tanımlar; her başlığın kendi hareketli grafiği vardır (`scripts/tema/kars.js`):
şerit metre, bagaj, ses dalgası, artı/eksi kartı, menzil çubuğu ve fabrika menzilinden gerçek teste geri çekilen çubuk.
Her rakamın araç başına en az 2 ayrı siteden kaynağı yazılır; öndeki araç, farklar ve yüzdeler rakamdan denetlenir, yanlışsa üretim durur.

```bash
python3 scripts/karsilastirma.py togg-t10x-torres-evx --kareler 1.8,12,49    # deneme kareleri
python3 scripts/karsilastirma.py togg-t10x-torres-evx                        # video ve paylaşım metni
```

- **Sıra (kullanıcı kararı):** "Togg mu, Torres EVX mi?" diye açılır; boyut, yalıtım, malzeme, sonra kâğıt üstündeki menzil, en sonda gerçek test. Tek bir testin koşulu (ör. -13 °C) ana fikir yapılmaz.
- **Sorunlara girilmez (kullanıcı kararı):** iki aracın sorun videolarının kanalda olduğu söylenir.
- **Kullanıcının gönderdiği araç resmi olduğu gibi kullanılır**, yeniden çizilmez ya da boyanmaz.
- **Testi yapan kanalın adı videoda ve metinde geçmez (kullanıcı kararı).** Testi biz yapmışız gibi de gösterilmez: ekranda ve açıklamada "bağımsız test" yazar.
- Sonucu etkileyen koşul ekranda durur (batarya boyutu, ayrı testler, sıcaklık). Ölçüler aynı yöntemle alınmış olmalı: Torres'in 839 litresi tavana kadardır, Togg'un 441 litresiyle 703 litre karşılaştırılır.
- Farkı %3'ün altında kalan ölçümde kazanan ilan edilmez. "Neredeyse eşit" gibi yorum da yapılmaz (kullanıcı kararı); fark olduğu gibi söylenir: "Aradaki fark 1 desibel".
- Uzunluklar ekranda ve metinde santim yazılır ki fark doğrudan çıkarılabilsin (289 cm ile 268 cm: 21 cm).
- Tek başına söylenen "Togg" seste "took" gibi çıkabiliyor; ekli hâli ("Togg'da") temizdir. "Togg'un" ise "tugun" okunuyor, kullanılmaz.

### Kısa videolar: araç + motor başına (Reels / Shorts)

`scripts/kisa_video.py` bir model ve motor için 30-40 saniyelik sesli dikey video üretir: ilk karede model ve motor, araç çizimi
sürerek girer ve "3 KRONİK SORUN" damgası iner; sonra en önemli 3 sorun, motor sorunları önde (hareketli ikon, risk göstergesi, km sayacı, bağımsız
kaynak sayısı), kapanışta "kaydet" çağrılı Caronic kartı. Seslendirmeyle eşzamanlı karaoke altyazı, kaymalı sahne geçişleri,
sakin bir arka plan müziği vardır. Müzik `scripts/video_muzik.py` içinde sentezle üretilir (lisans sorunu yok,
`--muziksiz` ile kapatılır); fotoğraf kullanılmaz, araç sitedeki kasa tipi çiziminden gelir (`scripts/video_ogeler.py`).
Tarayıcı gerektirmez (kareler Pillow ile çizilir, ffmpeg'e akıtılır), seslendirme çevrimdışı ve ücretsizdir (Piper TTS).

**Video kuralları (kullanıcı kararı, her şablonda geçerli):**

- **Hangi model çekilecek:** kullanıcı söyler. Listede sıradaki model kendiliğinden üretilmez.
- **Önce motor:** video motora özel sorunlarla açılır ve sorunların çoğu motordan seçilir (termostat, su pompası, zincir, yağ kaçağı, enjeksiyon...).
  Şanzımandan en çok bir sorun girer; iç trim, ekran, ses gibi konular ancak motor sorunu yetmezse alınır. `secim()` bunu uygular;
  `--sorunlar` ile elle seçerken de geçerlidir. Elektriklide motorun yerini tahrik, batarya ve şarj tutar.
  Kayıtta motor sorunu azsa önce o motorun sorunları araştırılıp en az 2 bağımsız kaynakla veriye eklenir, sonra video çekilir.
- **Ses:** yalnız anlatım ve sakin fon müziği. Geçiş, damla, metal, tıkırtı, çıngırak gibi animasyon sesi yoktur; müzikte zil, alkış ve tiz arpej de yoktur.
- **Araç görseli (kullanıcı kararı):** tek araç videolarında gerçek fotoğrafın arka planı kesilir, araç parlatılır, mavi zemine oturtulur. Örnek Golf 8 videosudur.
  `scripts/foto_hazirla.py foto.jpg KLASOR --yalniz-kesim` ikisini de yapar; ışığı iyi fotoğrafı neredeyse değiştirmez (`--parlatma-yok` kapatır). Bu depo herkese açık:
  açık lisansı olmayan görsel depoya konmaz, `.gitignore`'a yazılır ve tanıma `"foto_git_disi": true` eklenir.
- **Süre:** normalde 30-50 saniye. Aynı ad altında birden çok motor nesli satıldıysa (ör. 520i F10: 2.0 ve 1.6) video uzayabilir; nesiller başta ayrı ayrı tanıtılır.

```bash
pip install piper-tts        # bir kez
python3 scripts/kisa_video.py renault/clio-5-2019-gunumuz --motor "1.0 TCe" --vurgu X-Tronic,CVT
python3 scripts/kisa_video.py renault/clio-5-2019-gunumuz --hepsi          # modelin her motoru
python3 scripts/kisa_video.py --kadro bmw-520i-f10 --tema akis             # birkaç motoru kapsayan ya da kancası elle yazılan video
```

- **Kadro:** birkaç motor nesli tek videoda anlatılacaksa ya da ad, kanca ve sorun sırası elle yazılacaksa kayıt `data/video/kadro.json`'a eklenir. `bilgi` bölümü sorunlardan önce motorları
  tanıtır (iki motor ve altlarında hacim, güç, kod, yıl kartları). `ek` paylaşım metnine not ekler, `paylasim_ad` paylaşım metninde geçen adı belirler. En az 2 bağımsız kaynak şartı burada da geçerlidir.

- Ses modelleri `.ses_modelleri/<ad>/<ad>.onnx` ve `.onnx.json` olarak durur (git dışı, ~60 MB). Varsayılan `tr_TR-fettah-medium` (daha canlı tonlama:
  `--canli 0.8 --ritim 1.1 --hiz 0.9`), diğeri `--ses tr_TR-fahrettin-medium`. İkisinin de veri seti CC0; `tr_TR-dfki-medium` ticari olmayan lisanslı olduğu için kullanılmaz.
  Modeller rhasspy/piper-voices'tan ya da k2-fsa/sherpa-onnx GitHub sürümlerindeki `vits-piper-tr_TR-<ad>-medium.tar.bz2`'den gelir.
- Sorunların ekranda ve seste kısa hali `data/video/kisa_metinler.json`'dan gelir; kayıt yoksa sorun adı ve belirtilerin ilk cümlesi
  kullanılır. Marka ve kısaltmaların okunuşu (TCe, X-Tronic, Renault...) `scripts/yerel_ses.py` içindeki `OKUNUS` listesindedir.
- **Tonlama (kullanıcı kararı: düz okuma olmaz):** tek araç videolarında her cümlenin kilit sözcüğü `[vurgu]` ile işaretlenir ("önce bu [vurgu]beş konuya bakın"). `scripts/vurgu.py` cümleyi birkaç kez
  okutur, dinleme kontrolünden geçenlerin perdesi en hareketli olanını seçer, işaretli sözcüğü yükseltir. Beğenilen okumanın numarası tanımda `okuma` listesine yazılır. Gerekli paket: `pip install praat-parselmouth`.
- **Okunuş kuralları** (Charon sesinde kulakla dinlenip seçildi; `tests/test_kisa_video.py` korur):
  - Yıl sayıları ("2020", "Mart 2026") Charon'da sık sık yutuluyor: anlatıma yazılmaz, ekranda ya da paylaşım metninde durur.
  - "520i" seste "beş yirmi" okunur ve kasa kodu öne gelir: "F10 kasa BMW 520i" (kullanıcı seçti; "F10 520i" art arda gelince birbirine yapışıyor). "ë-C3" seste "ece üç" okunur ("e ceüç" beş denemede de bozuk çıktı).
  - Motor ve şanzıman kısaltması kancada okunmaz: ekranda "1.3 TCe EDC" yazar, ses "1.3 turbo benzinli otomatik" der (`kisa_video.motor_sozlu`).
    Metinde geçmesi gereken kısaltma Türkçe harf adlarıyla ama bitişik okunur: DSG = "desege", EGR = "egere". Boşluklu yazım sesi hece hece okutur.
  - Marka ve model adları `data/video/okunus.json` sözlüğündedir (Duster = "Dastır"). Sözlükte olmayan ad seslendirilmez, üretim durur.
  - KGM = "ka ge me", tane tane (kullanıcı düzeltti; "kegeme" yanlış, bitişik "kageme" 0,3 saniyede geçiyor). Sese "Ka-ge-me" gider ve sözcük `[yavas]` ile biraz uzatılır.
  - Tesla "Model Y" = "Model ye" (Türkçe harf adı kuralı). Ünlüyle başlayan sözcüğün önüne gelmez: "Model Y almayı" dört okumanın üçünde bozuk çıktı, "Model Y Legacy almayı" yazılır. Makyaj öncesi kasaya "eski kasa" değil "Legacy" denir (kullanıcı kararı), "Legasi" okunur.
  - **Tek araç videosunda motor, şanzıman ve kasa kısaltması hiç seslendirilmez** (kullanıcı "TSI, TDI, Mk3 çok kötü" dedi). "tesei", "tese-i" ve fonetik (IPA) yazımla da denendi, hepsi "teseyi" gibi
    anlamsız tek sözcük çıktı; "TSI" ham yazılınca harf harf uzuyor. Kısaltma ekranda yazar, ses düz Türkçe söyler: 1.0 TSI = "bir sıfır motor", 1.6 TDI = "bir altı dizel", DSG = "otomatik, şanzıman", Mk3 = "üçüncü nesil".
    `tek_arac.py` kısaltma görürse durur. "Seat" de dört okumada bozuk çıktı, anlatımda geçmez.
  - Dinleme kontrolünün "temiz" demesi yetmez: duyulan metin harf harf okunur ("benzini de", "arzası", "antifilis" kontrolden geçti). Vurgu eklenince de bozulabilir: son karar bitmiş videonun sesinden verilir.
  - Motor motor anlatılan videoda (ör. Leon Mk3) 1.0 "bir sıfır", 1.2 "bir iki", 1.4 "bir dört", 1.6 "bir altı" okunur; 1.5 "bir buçuk" kalır.
  - Harfli rakamlı model kodu da bitişik tek sözcük yazılır: T10X = "teoniks". Boşluklu "te on iks" yazımını ses "te on i-ke-se" diye okudu (kullanıcı yakaladı).
  - "Şarj" ünlüden önce sese "şarjj" diye gönderilir, yoksa "şarzın" okunuyor. "Şarj başlamıyor" her denemede "şarz" çıktı: anlatıma "araç şarja başlamıyor" yazılır.
  - Rakamlar sese yazıyla gönderilir; 1.5 "bir buçuk" okunur.
  - Kancada iki kod ya da ad yan yana gelip yapışmamalı: "Togg T10X" yerine "Togg'un T10X modelini", "Volkswagen Tiguan" yerine yalnız "Tiguan" (beş okumada da bozuk çıktı).
- **Google kullanım sınırı:** Chirp 3 HD her ay ilk 1 milyon karaktere kadar ücretsizdir. `seslendirme.py` gönderdiği her karakteri `.seslendirme/kullanim.json` içinde
  aya göre sayar (yeniden okutmalar dahil) ve `SINIR` (500.000) aşılacaksa isteği göndermeden durur. Sayaç yalnız bu kopyayı bilir; kesin rakam Google Cloud panelindedir. Bir video yaklaşık 700-1.500 karakterdir.
- **Otomatik ses kontrolü** (`scripts/ses_kontrol.py`): Google sesiyle üretilen her cümle bir konuşma tanıma modeline dinletilir. Yanlış okunan
  ad ya da noktalama olmayan yerde duraklama varsa cümle yeniden okutulur; 5 okumada düzelmezse video üretilmez.
  Tanıyıcı hecelenen kodu düzgün yazabildiği için harf araları da ölçülür (0,18 saniyeden uzunsa hecelenmiş sayılır); "şarj" sözcüğünde tek harf hatası bile kabul edilmez. Model kurulumu dosyanın başında
  yazar (1 GB, git dışı); `--kontrolsuz` kontrolü atlar. Tonlamanın doğallığını ölçmez.
  - BMW tek sözcük okunur: "Bemve".
  - Kasa kodları bitişik tek sözcük okunur: F30 = "efotuz", F10 = "efon".
  - BMW motor kodları bitişik tek sözcük okunur: N13 = "enonüç", N47 = "enkırkyedi".
  - Sıra sözleri "Birincisi, ..." biçimindedir; "Bir:" gibi iki noktalı tek sözcük sesi kesik okutur.
  - Kodları ayrı harflerle ("be em ve", "ef 30") yazmak sesi hece hece okutur; yeni bir kod eklerken önce birkaç yazımı seslendirip dinleyin.
- Videoya yalnız en az 2 bağımsız kaynağı (farklı alan adı) olan sorunlar girer (`--min-kaynak`). `--sorunlar "wastegate|Enjeksiyonu"` ile sorunlar elle seçilir.
- `--vurgu` verilen sözcükleri içeren sorun öne alınır ve ilk sözcük ekranda "dahil" diye yazılır. Ses -14 LUFS'a ayarlanır.
- Çıktı `videolar/kisa/<model yolu>/` altına `.mp4` ve paylaşım metni `.txt` (YouTube başlığı, açıklama, etiketler; Instagram açıklaması). Kullanıcıya video her zaman bu metinle birlikte verilir.
- `--cagri "Kaydet, bu aracı almayı düşünen arkadaşına gönder"` kapanış çağrısını (ses, ekran, paylaşım metni) değiştirir; varsayılan "Kaydet, araba bakarken lazım olur".
- piper-tts yerine `pip install 'sherpa-onnx<2'` de olur (2.x'te espeak ön yüzü yok); o zaman sherpa-onnx sürümündeki tar.bz2 `.ses_modelleri/` altına olduğu gibi açılır.

#### Akış teması (3B, tek çekim)

`--tema akis` aynı veri ve sesle, kesmesiz tek kamera hareketinden oluşan 3B bir video üretir. Araba katmanlarına ayrılmış halde açılır, parçalar sırayla
yerine oturur, süspansiyon esner; sonra gövde saydamlaşır ve kamera sorundan soruna dalar. `--renk mavi` (varsayılan) zemini mavi tutar, risk rengi etikette, km cetvelinde
ve arızalı yerde görünür; `--renk risk` zemini sorunun risk rengine boyar (kırmızı yüksek, sarı orta, yeşil düşük). Arıza, anlatımın belirtiyi söylediği cümlede başlar (dişten parça kopar, pompa damlatır, zincir bollaşır).

- **Arıza gerçek yerinde gösterilir (kullanıcı kuralı):** parça tek başına havada durmaz. Gövde dosyasında `takim` varsa arabanın içine çalışan bir motor (ya da elektrikli aktarma) kurulur;
  kamera motora yaklaşır, önündeki parçalar silinir, arızalı yer kesitle açılır ve arıza orada canlanır. Halka ve çizgi parçanın adını yazar.
  - `motor.js` motor, turbo, şanzıman ve soğutma parçaları (her biri kendi kesit düzlemi olan bir modül) · `ariza.js` motor arıza sahneleri · `elektrik.js` elektrikli araç ve sahneleri · `etki.js` damla, akış, duman, çatlak.
  - `takim`: `yakit` ("dizel"/"benzin"), `zincir`, `egzoz: "on"` (turbo öne bakan motor), `yon: "boyuna"` (arkadan itişli), `elektrikliPompa`, `filtre`; elektriklide `elektrik` ("on"/"arka" motor) ve `soket` (şarj girişinin yeri).
  - Sahne `kisa_metinler.json` kaydındaki `parca` ile seçilir: termostat, pompa, valf, zincir, zinciruzama, yagzincir, yag, kapak, yageksiltme, yatak, enjektor, pul, egr, hortum, turboyag, turbo, dpf, act, kanguru, vites, vitesisi; elektriklide enerji, obc, aku12, aku, sarj, emotor, secici.
  - Yerleşim tipiktir, motorun birebir ölçüsü değildir. Kapanıştaki "temsilî" satırı kalır.
- Dosyalar: `isleme.js` (her kare 2-14, yüksek kalitede 5-22 alt karenin birleşimidir: hareket bulanıklığı, yumuşak gölge), `araba.js` (katmanlar, malzemeler), `parcalar.js` (arızalı parçalar),
  `akis.js` (zaman çizelgesi, kamera, yazı). Montaj zamanları `akis_tema.MONTAJ` içindedir; `akis.js` bu değerleri kullanır.
- Süre: 4 çekirdekte video saniyesi başına yaklaşık 10 saniye (50 saniyelik video 8-9 dakika). `KALITE=yuksek` eski, yaklaşık 3 kat yavaş ayardır; fark gözle zor seçilir.
- Yarıda kesilen çizim aynı komutla kaldığı yerden sürer: kareler `.tema_modelleri/kare/`, kontrolden geçen cümleler `.seslendirme/onayli/` altında bekler. Çizim kodu ya da metin değişirse baştan başlar.
- `ISCI=4` ortam değişkeni aynı anda çalışan sayfa sayısını belirler.
- Kurulum: `cd scripts/tema && npm install` (three.js ve Archivo yazı tipi). Chromium ve Playwright gerekir. Araba modeli ilk çalıştırmada `.tema_modelleri/` altına iner.
- Sorunun parçası başlığından seçilir (`akis_tema.py`: `PARCA_DESEN`, sonra `IKON_PARCA`; `kisa_metinler.json` kaydındaki `parca` alanı ikisinden önce gelir); parçaların 3B hali `scripts/tema/parcalar.js` içindedir.
- Araba temsilîdir, videodaki modelin kendisi değildir. Model "Car Concept" (Eric Chadwick / DGG) CC BY 4.0 lisanslıdır; kapanıştaki atıf satırı bu yüzden kalmalıdır.
- **Araca benzeyen gövde:** `data/video_govde/<marka>/<model>.json` varsa genel araba yerine o aracın ayırt edici hatlarını taşıyan, sade ve tombul bir çizgi film gövdesi kullanılır (Duster, BMW F10, ë-C3, Togg T10X, Qashqai, Focus 3, Corsa D, Tiguan). Beş kapılı araçların ortak yanı `cizimler.js` içindeki `ortak` ile, ölçüleri gövde dosyasındaki `hat` alanıyla çizilir.
  Kullanıcı kararı: gerçekçi ayrıntı aranmaz, bakan hangi araç olduğunu anlasın yeter; ızgara, far, stop ve direk biçimi gibi 3-4 belirgin hat yeterlidir.
  Dosyada metre cinsinden yan profil, üst görünüş, kesit ve dingil ölçüleri durur; `govde_uret.py` bunlardan yüzeyi üretir (birkaç saniye, sonuç `.tema_modelleri/` altında saklanır).
  Cam, far, ızgara, kaplama ve kapı çizgileri `scripts/tema/cizimler.js` içinde yan/ön/arka/üst görünüşe çizilir, `govde.js` bunları gövdeye giydirir. Marka amblemi çizilmez.
  Ayna, kapı kolu, jant kolu, tavan rayı ve iç mekân ölçüleri de bu dosyadan gelir; `"elektrikli": 1` yazılırsa kaput altında motor yerine batarya ve elektrik motoru görünür.
  Koltuk, taban ve motor yine Car Concept'ten geldiği için atıf satırı bu araçlarda da kalır.
- **Fotoğraflı açılış (deneme):** `data/video_foto/<marka>/<model>/` varsa açılışta 3B gövde yerine fotoğraf kullanılır; `foto_hazirla.py` fotoğrafın zeminini siler, derinliğini çıkarır, plakasını örter.
  Yalnız açık lisanslı fotoğraf kullanılır (`data/gorseller/BENIOKU.md`).
- `--veri dosya.json` çizmeden zamanlı veriyi yazar; `node scripts/tema/uret.js dosya.json klasor --kareler 2,8,20` yalnız o saniyelerin karelerini çizer.

#### Gerçek 3B araç modeli (Blender)

Çizgi film gövdesinin yerini alan, gerçek oranlı ve parça parça modeller. Videonun bütün 3B görüntüsü (açılış, arıza sahneleri, kapanış) Blender'da çizilir; `akis.js` yalnız zemini, yazıyı ve işaretleri üstüne koyar. Şu an Citroën ë-C3, ë-C3 Aircross ve Togg T10X var.

- `scripts/arac/ec3.py`: ë-C3'ün ölçüleri (metre), panel hatları, far, ızgara, jant ve malzemeleri.
- `aircross.py`: ë-C3 Aircross'un ölçü dosyası; `ortak.py` bu biçimdeki ölçülerden paneli, camı, kapıyı, tekeri, aynayı ve plakayı kurar. **Yeni araç böyle bir ölçü dosyasıyla yazılır.** `aircrossfilm.py`: `ec3film.py` düzeninin bu gövdeye taşınmışı (`OLCU`).
- `t10x.py`: Togg T10X'in ölçü dosyası; bataryası, arka aks motoru ve alt şasisi de içinde. `t10xfilm.py`: kendi sahne düzeni (gövde kalkar ve batarya görünür, ekranlar kapanıp açılır, araç üstü şarj cihazı, 12 V akü, şarj girişi). Başka sorunları olan araç için bu dosya örnek alınır.
- `ec3ic.py`: iç parçalar (elektrik motoru, evirici, 12 V akü, şarj girişi ve fişi, kabin, vites seçici). Her parça araçtaki kendi yerinde durur.
- `ec3film.py`: sahne düzeni. Kapak, fiş, kamera, ışık gibi her şeyin zamanı seslendirmedeki cümlelerden hesaplanır.
- `yuzey.py` ölçülerden pürüzsüz ana yüzeyi, `kur.py` bu yüzeyden aralıklı ve kenarı yuvarlatılmış panelleri, `detay.py` ve `mek.py` küçük ve mekanik parçaları, `sahne.py` malzemeleri, ışığı ve kamerayı, `film.py` hareketi ve kareleri kurar.
- Kaput, kapılar, camlar, tavan, tamponlar, tekerler ve arızada kıpırdayan her parça ayrı katmandır; `--ac 1` gövdeyi açılmış gösterir.
- Ölçüler fotoğraflardan okunur, fotoğrafın kendisi hiçbir yerde kullanılmaz. Marka amblemi çizilmez.

```bash
python3.13 -m venv ~/blender && ~/blender/bin/pip install bpy==5.2.6 scipy   # yaklaşık 1 GB
cd scripts
~/blender/bin/python -m arac kur ec3 /tmp/ec3.blend                          # 1-2 dk
~/blender/bin/python -m arac bak /tmp/ec3.blend /tmp/on.png --bakis -40,11,9.2,27
python3 kisa_video.py --kadro citroen-e-c3 ... --tema akis --veri /tmp/veri.json   # sesin zamanları
~/blender/bin/python -m arac pisir ec3 /tmp/ec3.blend /tmp/veri.json /tmp/film.blend
F=../.tema_modelleri/film/e-c3-2024-gunumuz; mkdir -p $F; cp /tmp/film.json $F/film.json
for i in 0 1 2 3; do ~/blender/bin/python -m arac cek /tmp/film.blend $F --kareler anahtar --cekirdek 1 --parca $i/4 & done; wait   # yarıda kesilirse kaldığı yerden sürer
~/blender/bin/python arac/ara.py $F                                          # çizilmeyen ara kareler komşularından hesaplanır (opencv-python-headless ister)
```

`anahtar`: yalnız gereken kareler çizilir (hızlı yerde sık, yavaş yerde 6 karede bir); boy ve örnek sayısı da kareye göre seçilir. Ara kareler optik akışla doldurulur.

`film.json` klasördeyse `kisa_video.py --tema akis` o filmi kendiliğinden kullanır. Seslendirme değişmişse ya da kare eksikse durur ve söyler. Zaman ya da kamera değişince klasördeki eski kareler elle silinmelidir.
Kare 720×1280 çizilir ve 1080×1920'ye büyütülür. Uzun çizimden önce küçük boyla (`--boy 360x640 --kareler 0:9999:2`) taslak alınıp hareketler izlenir.

#### Vurucu Reels şablonu

`scripts/vurucu_video.py` aynı veri, seçim ve sesle daha sert kurgulu bir Reels üretir: 0. karede iki satırlık kanca (üst satır beyaz,
alt satır büyük kırmızı), model etiketi, kırmızı ışıkta araç ve ilk sorunun rozeti; ses ve darbe efekti 0. saniyede başlar (ilk sorun
zincirse metalik tıkırtı efekti de). Sorunlar 4-5 sn'lik sert kesmelerle gelir (çarpan dev numara, flaş, sarsıntı, darbe sesi, ikon,
risk ve km rozetleri), sonda "Kaydet, bu aracı almayı düşünen arkadaşına gönder" çağrısı ve Caronic kartı. Sorun ikonu
`kisa_metinler.json` kaydındaki `ikon` alanıyla seçilebilir.

```bash
python3 scripts/vurucu_video.py bmw/3-serisi-2012-2019 --motor N13 \
  --ust "Sanayiye uğramak istemiyorsan" --ana "Bu BMW'yi alma" --kanca-ses "Sanayiye uğramak istemiyorsan, bu BMW'yi alma." \
  --etiket "BMW 3 Serisi F30 · 316i N13" --sorunlar "Triger|Yağ eksiltme|Külbütör|Genleşme|Tahrik" \
  --hashtag "bmw,bmwf30,f30,316i,n13,bmw3serisi" --hiz 0.8 --cikti videolar/reels
# Google sesiyle: --ses tr-TR-Chirp3-HD-Charon --konusma-hizi 1.1
```

