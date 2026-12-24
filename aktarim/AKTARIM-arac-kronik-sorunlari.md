# Aktarım: Caronic (araç kronik sorunları)

Hazırlanma: 23 Aralık 2026. Yeni hesaptaki agent bu dosyayı ve `README.md`'yi okuyup işe devam edebilir.
Kullanıcıyla Türkçe, kısa ve açık konuşulur.

## 1. Amaç

Türkiye'de yaygın araçların bilinen kronik sorunlarını kaynaklı bir veritabanında toplamak ve iki yerde yayınlamak:

- **Caronic sitesi:** statik, herkese açık site.
- **Kısa dikey videolar:** Instagram Reels ve YouTube Shorts. Bir video bir araç ve motoru anlatır.

Durum: 811 araç kaydı, 711 kayda özgü sorun, 104 motor/şanzıman ailesi (248 ortak sorun), 251 kaynak sitesi. 131 test geçiyor.

## 2. Repo ve dallar

Repo: `ufuk-deger/arac-kronik-db`

| Dal | Ne |
|---|---|
| `claude/fervent-goldberg-0vaev1` | **Ana çalışma dalı.** Bütün güncel iş burada. |
| `main` | Yalnız ilk commit; çalışma buraya hiç birleştirilmedi. |
| `videolar-ilk-10` | İlk 10 video ve metinleri (eski şablon) |
| `claude/video-408`, `claude/video-2008` | Peugeot 408 (iki video) ve 2008 videoları, eski şablon |
| `claude/caronic-geri-fqe4em`, `claude/ek-kaynak-b8zmq7`, `claude/site-test-0mhqnd` | İçeriği ana çalışma dalında var |
| `ccr-1021da69-kjmo7k`, `ccr-f3fa2c90-lyi6zu` | Ana dala alınmamış birer commit (Monty Hall sayfası; sahibinden'de olup bizde olmayan modeller listesi). İncelenmedi. |

- Kullanıcı açıkça istemeden PR açılmaz, başka dala push edilmez.
- Push öncesi `git pull --no-rebase`: aynı dala başka oturumlar da yazabiliyor.
- Video dosyaları çalışma dalına eklenmez (`videolar/` git dışı).

## 3. Dosyalar

| Yol | İş |
|---|---|
| `data/araclar.json` | Veritabanı |
| `data/kaynaklar.json`, `data/kapsam.json` | Kaynak sitelerin kaydı, kapsam planı |
| `data/site.json` | Site adı, adres, sosyal hesaplar |
| `data/video/kisa_metinler.json` | Sorunların videodaki kısa metinleri; `parca` alanı 3B parçayı seçer |
| `data/video/okunus.json` | Marka/model okunuşları; burada olmayan ad seslendirilmez |
| `data/video/kadro.json` | Birkaç motorlu ya da kancası elle yazılan videolar (F10, ë-C3) |
| `data/video_govde/` | Çizgi film araç gövdeleri: Duster, BMW F10, ë-C3 |
| `scripts/dogrula.py` | Veri doğrulama |
| `scripts/kapsam_md_uret.py`, `kaynaklar_md_uret.py`, `viewer_uret.py` | Veri değişince çalıştırılan üreticiler |
| `scripts/site_uret.py` | Statik siteyi `site/` altına üretir |
| `scripts/kisa_video.py` | Video üretiminin girişi |
| `scripts/akis_tema.py`, `scripts/govde_uret.py`, `scripts/tema/` | Güncel 3B tema (three.js, Chromium) |
| `scripts/ses_kontrol.py` | Seslendirmeyi otomatik dinleyip hatalı okunuşu yakalar |
| `scripts/vurucu_video.py` | Eski "vurucu" şablon; kullanıcı BMW N13 dışındaki videoda bu tarzı istemedi |
| `README.md`, `YAZIM.md`, `YAYIN.md`, `DOGRULAMA_RAPORU.md` | Kurallar, yazım, yayınlama, doğrulama geçmişi |

## 4. Kurulum, çalıştırma, test

```bash
python3 scripts/dogrula.py
python3 -m unittest discover tests
python3 scripts/site_uret.py && python3 -m http.server 8000 --directory site

# Video için bir kez (Node, ffmpeg, Chromium ve Playwright da gerekir)
pip install numpy pillow 'sherpa-onnx>=1.12.17,<2'
cd scripts/tema && npm install
# Ses kontrol modeli (1 GB): kurulum komutu scripts/ses_kontrol.py başında

# Tek motorlu video
ISCI=4 python3 scripts/kisa_video.py dacia/duster-2018-2024 --motor "1.3 TCe" \
  --sorunlar "termostat|Su pompası|faz ayarlayıcı|vites sesi" --ses tr-TR-Chirp3-HD-Charon \
  --cagri "Bu araca sahip olan varsa yorumlara yaz, almayı düşünen arkadaşına gönder" --tema akis --renk mavi --cikti KLASOR
# Kadro videosu: model ve motor yerine --kadro bmw-520i-f10 ya da --kadro citroen-e-c3
```

- `--veri dosya.json` çizmeden zamanlı veriyi yazar; `node scripts/tema/uret.js dosya.json klasor --kareler 2,8,20` yalnız o kareleri çizer. Çizim onayından önce örnek kare için kullanılır.
- Çizim 4 çekirdekte 50 saniyelik videoda 8-9 dakika (tahmin), 80 saniyelik F10'da 12 dakika (ölçüldü). `KALITE=yuksek` yaklaşık 3 kat yavaştır.
- Yarıda kesilen çizim aynı komutla sürer, ancak yalnız aynı makinede: kareler ve onaylı sesler git dışındadır.

## 5. Kararlar ve kullanıcının düzeltmeleri

**Veri**
- Her sorun kaynaklıdır; km aralığı uydurulmaz. Videoya yalnız en az 2 bağımsız kaynağı (farklı alan adı) olan sorun girer.
- Sitede kaynak bağlantıları ve kaynak site adları **gösterilmez**; metinler kendi cümlelerimizdir. AI kokan cümle istenmiyor (`YAZIM.md`).

**Video içeriği**
- **Modeli kullanıcı seçer.** Sıradan model kendiliğinden üretilmez.
- **Önce motor sorunları** (termostat, su pompası, zincir, yağ kaçağı...). Şanzımandan en çok bir sorun; iç trim ancak motor sorunu yetmezse. Elektriklide tahrik, batarya, şarj.
- Birden çok motor nesli varsa video uzayabilir ve motorlar başta tanıtılır.
- Abartılı ya da kesin iddia yok. Kancada ve metinde "dur" yok. **En fazla 5 etiket.** Km aralığı ekranda kalır.
- Kapanış: "Bu araca sahip olan varsa yorumlara yaz, almayı düşünen arkadaşına gönder".

**Görünüm**
- Canlı mavi tema (lacivert değil), parçalarına ayrılmış araçla açılış, kesintisiz kamera.
- Araç sade çizgi film karakteri gibi: gerçekçilik aranmaz, bakan hangi araç olduğunu anlasın yeter. Marka amblemi çizilmez, plakalar kapatılır.
- Kapanıştaki "Car Concept ... CC BY 4.0" satırı lisans gereği kalır. Yalnız açık lisanslı fotoğraf/model kullanılır.

**Ses**
- Google Chirp3 HD **Charon**. Yalnız anlatım ve sakin fon müziği; **animasyon, çıngırak, geçiş sesi yok**.
- Kısaltmalar kancada okunmaz; gerekirse Türkçe harf adıyla bitişik okunur.
- Okunuşlar: BMW "Bemve", F30 "efotuz", F10 "efon", N13 "enonüç", N20 "enyirmi", N47 "enkırkyedi", Duster "Dastır", 520i "beş yirmi", ë-C3 "ece üç" (bunu kullanıcı ayrıca onaylamadı), T10X "teoniks" (boşluklu "te on iks" heceleniyor), "şarj" ünlüden önce "şarjj".
- "F10 520i" art arda söylenmez: "F10 kasa BMW 520i alacaksan..." (kullanıcı seçti).
- Yıl sayıları anlatıma yazılmaz, ses yutuyor; ekranda ya da paylaşım metninde durur.
- Kullanıcı hata aramak için video izlemek istemiyor: son çizimde otomatik ses kontrolü açık kalır (`--kontrolsuz` yalnız deneme için). Agent sesi kulakla dinleyemez, bunu açıkça söyler.

**Çalışma düzeni**
1. Kullanıcı modeli yazar. 2. Motor sorunları araştırılıp veriye eklenir. 3. Çizimden önce sorun listesi, açılış sesi ve örnek kareler gösterilir. 4. Onaydan sonra çizilir, kontrol edilir (süre, ses düzeyi, kareler) ve paylaşım metniyle gönderilir.

## 6. Üretilen videolar

| Video | Nerede |
|---|---|
| **Duster 1.3 TCe EDC** (yeni tema, 54 sn) | Sohbette gönderildi, git'te yok |
| **Citroën ë-C3** (yeni tema, 53 sn) | Sohbette gönderildi, git'te yok |
| **BMW 520i F10** (yeni tema, 79 sn, son sürüm "F10 kasa BMW beş yirmi") | Sohbette gönderildi, git'te yok |
| Clio 5 1.3 TCe, Clio 4 1.5 dCi, Megane 4 1.3 TCe, Duster 1.3 TCe (eski), Egea 1.6 Multijet, i20 1.0 T-GDI, 3008 Hybrid, Corolla 1.5, Golf 7 1.4 TSI, Passat 1.6 TDI | `videolar-ilk-10` |
| Peugeot 408 (PureTech ve Hybrid) | `claude/video-408` |
| Peugeot 2008 1.2 PureTech | `claude/video-2008` |
| BMW F30 316i N13 (vurucu şablon) | Sohbette gönderildi, git'te yok |

**Yeni temadaki üç videoyu ve BMW N13 videosunu eski hesaptan çıkmadan indirin.** Kod ve metinler repoda olduğu için yeniden üretilebilirler ama ses kaydı birebir aynı olmayabilir.

## 7. Açık işler

- Sıradaki modelleri kullanıcı yazacak.
- Eski şablondaki videolar (ilk 10, 408, 2008) yeni temayla yenilenmedi; kullanıcı model adı vermeden yapılmaz.
- Yeni modellerin çoğunda çizgi film gövdesi yok; `data/video_govde/` ve `scripts/tema/cizimler.js` içine eklenmesi gerekir, yoksa genel araba kullanılır.
- F10'a "B48 sonraki kasada (G30) geldi" cümlesi önerildi, kullanıcı yanıtlamadı; eklenmedi. F10 520i motorları N20B20 ve N20B16'dır; bu, web arama özetlerine dayanır, parça kataloğundan doğrulanmadı.
- ë-C3 12V akü geri çağırmasında Türkiye'deki araçların kapsamı doğrulanmadı.
- `YAYIN.md` hâlâ `caronic.com` yazıyor ve TTS anahtarının olmadığını söylüyor; doğru adres `caronic-turkiye.com`. Güncellenmeli.
- `data/site.json` içinde `eposta` ve `bildirim_formu` boş.
- Kullanıcının örnek göstermek istediği video kanalının bağlantısı bu oturuma ulaşmadı.

## 8. Yeni hesapta yeniden kurulacaklar

- **GitHub:** yeni hesapta GitHub bağlantısı ve bu repoya erişim.
- **Google Cloud Text-to-Speech anahtarı:** eski ortamda ağ gizli bilgisi (network secret) olarak duruyor ve isteğe vekil tarafından ekleniyor; repoda yok. Yeni ortamda `texttospeech.googleapis.com` için yeniden eklenmeli. Anahtar sohbete ya da dosyaya yazılmaz.
- **Ağ izinleri:** GitHub (ses kontrol modeli), `raw.githubusercontent.com` (3B araba modeli), npm ve PyPI erişimi gerekir.
- **Git dışında kalanlar:** `.ses_modelleri/`, `.tema_modelleri/`, `.seslendirme/`, `videolar/`. İlk ikisi yeniden indirilir ya da üretilir.
- Wikimedia ve Ekşi Sözlük otomatik erişimi reddetti: zorlanmaz, başka kaynak kullanılır.

## 9. Dış hesaplar

- Site: https://caronic-turkiye.com
- Instagram: `@caronic_turkiye`
- YouTube: `@CaronicTürkiye`
- Barındırma: `YAYIN.md` Cloudflare Pages kurulumunu anlatır. Canlı sitenin hangi daldan yayınlandığı bu oturumda görülmedi, kullanıcıya sorulmalı.
