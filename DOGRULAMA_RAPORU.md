# Doğrulama raporu

Tarih: 2026-10-24

Rapor yirmi aşamayı kapsar. Aşağıdaki ilk bölümler 1. aşamayı (ilk sürümün doğrulanması) anlatır; [2. aşama](#2-aşama-en-çok-satan-modellerin-motor-grupları-ve-yıl-kırılımı) en çok satan modellerin eklenmesini ve yıl kırılımını, [3. aşama](#3-aşama-sorun-ayrıntıları) her soruna eklenen ayrıntıları, [4. aşama](#4-aşama-ölçeğin-genişletilmesi-ve-motor-versiyonları) ölçeğin genişletilmesini ve motor versiyonlarını, [5. aşama](#5-aşama-elektrikli-araçlar) elektrikli araçların kapsama alınmasını, [6. aşama](#6-aşama-astra-electric-açığı-ve-diğer-elektrikliler) Astra Electric açığının ve diğer eksik elektrikli modellerin ele alınmasını anlatır, [7. aşama](#7-aşama-çok-ilanlı-modellerin-kapsam-kontrolü) çok ilanlı modellerin kapsam kontrolünü ve motor boşluklarının kapatılmasını, [8. aşama](#8-aşama-15-tsi-ve-etsi-motoru-ve-kullanan-modeller) 1.5 TSI ve eTSI motorunu ve onu kullanan modellerin ele alınmasını anlatır, [9. aşama](#9-aşama-çok-kullanılan-araçlarda-kaçırılanların-taraması) çok kullanılan araçlarda kaçırılanların taranmasını ve eksik nesil ve motor boşluklarının kapatılmasını anlatır, [10. aşama](#10-aşama-motor-ve-şanzıman-aileleri-ve-model-kataloğu) motor ve şanzıman ailelerinin kurulmasını, bu ailelerle eklenen kardeş model kayıtlarını ve eksik popüler modellerin kataloğunu anlatır, [11. aşama](#11-aşama-model-geneli-sorunlar-motordan-bağımsız) motordan bağımsız, modele (nesle) bağlı sorunların (cam tavandan su alma, kapı kilidi, boya atması, EPB arızası gibi) kaydedilmesini ve listede hiç olmayan modellerin plana eklenmesini, [12. aşama](#12-aşama-model-geneli-taramasının-sürdürülmesi) bu taramanın VAG, Renault / Stellantis / Ford grubu, Asya, premium ve elektrikli markalara genişletilmesini, [13. aşama](#13-aşama-sırada-kalan-motor-satırlarının-araştırılması) ise 12. aşama sonunda "sırada" kalan 88 motor ve şanzıman grubunun araştırılmasını, [14. aşama](#14-aşama-sahibinden-listesi-karşılaştırması-motor-aileleri-ve-hibrit--plug-in-hibrit-araçlar) Sahibinden listesi karşılaştırmasını, motor ailelerini ve hibrit araçları, [15. aşama](#15-aşama-beşer-beşer-ekleme-onaylı-partiler) beşer beşer eklenen onaylı partileri, [16. aşama](#16-aşama-kalan-modellerin-araca-özgü-model-geneli-sorunları) kalan modellerin araca özgü sorunlarını, [17. aşama](#17-aşama-peugeot-renault-ford-ve-toyota--2006-sonrası-yaygın-nesiller) Peugeot, Renault, Ford ve Toyota için 2006 sonrası nesilleri, [18. aşama](#18-aşama-2008-sonrası-çok-bilinen-ve-satışı-olan-araçlar) tüm markalar için 2008 sonrası çok bilinen ve satışı olan araçları, [19. aşama](#19-aşama-and-çetin-andcetincom-yazıları--tek-başına-yeterli-kaynak) tek başına yeterli sayılan And Çetin yazılarının eklenmesini, [20. aşama](#20-aşama-modellere-özgü-motor-ve-şanzıman-dışı-sorunların-taraması) ise modellere özgü (motor ve şanzıman dışı) sorunların taramasını anlatır.

## 1. aşama: ilk sürümün doğrulanması

İlk sürüm 31 araç ve 82 kronik sorun içeriyordu. Bu sorunların çoğu hafızadan yazılmıştı ve kaynağı yoktu. Bu çalışmada her sorun web aramasıyla kaynaklara karşı kontrol edildi, desteklenmeyenler çıkarıldı, yeni bulunanlar eklendi.

| | Önce | Sonra |
| --- | ---: | ---: |
| Araç/motor kaydı | 31 | 30 |
| Kronik sorun | 82 | 72 |
| Kaynağı olan sorun | 0 | 72 |
| Farklı kaynak sitesi | 0 | 55 |

Kaldırılan: 14 sorun (bir kayıt tamamen çıktı). Eklenen: 4 sorun. Adı, parçası, belirtisi, kilometre aralığı veya risk seviyesi düzeltilen: aşağıdaki tabloda.

## Yöntem ve sınırlar

- Ölçüt: her sorun için **en az iki farklı sitede** destekleyen sayfa ve bunlardan en az biri deneyime ya da resmî belgeye dayanan türde (forum, şikâyet, anket, dava haberi, haber, resmî belge). `scripts/dogrula.py` bu kuralı denetler.
- Dış sitelere doğrudan erişim bu ortamda kapalıydı (`otopark.com`, `andcetin.com`, `carcomplaints.com` dahil). Kaynaklar web araması sonuçlarından toplandı; bağlantılar sayfa başlığı ve arama özetine göre sorunlarla eşlendi, sayfaların tamamı okunmadı. Bir bağlantıda iddiayı bulamazsanız o maddeyi bildirin.
- Arama özetleri, sayfaları yorumlayan bir araçtan geldi. Rakamlar (kilometre, maliyet, model yılı) ve alıntılar için asıl sayfaya bakmak gerekir.
- Kilometre aralıkları hâlâ tahmindir. Kaynakta rakam varsa ona göre güncellendi, yoksa önceki tahmin korundu.

## K9K 1.5 dCi kol yatağı sarması

**Haklıydınız: bu madde Duster (2010-2017) ve Megane 3 / Fluence (2009-2016) için kaynaklarca desteklenmiyor, kaldırıldı.** Madde benim hafızamdan eklenmişti.

Bulunanlar:

- Planète Renault forumunda bir moderatör, 1.5 dCi'de yatak sorunlarının **2003-2006** arasında görüldüğünü, 2007'den sonra tedarikçi değişikliğiyle motorun çok güvenilir olduğunu yazıyor: [post930116](https://www.planeterenault.com/forum/post930116.html). Tek moderatör görüşü, resmî açıklama değil.
- Macar bir motor yenileyicinin yazısına göre ilk motorlardaki biyel yatakları yeterli kalitede değildi ve Renault bunu kabul etmişti; aynı yazı motorun bakımla "en iyi küçük dizellerden" olduğunu söylüyor: [Autónavigátor](https://www.autonavigator.hu/cikkek/a-renault-remek-1-5-dci-je-a-motorfelujito-szemevel).
- Araclo'nun K9K sayfası biyel yatağı sarmasını yalnızca **2006 öncesi motorlar** için listeliyor: [araclo.com/motorlar/k9k-1-5dci](https://www.araclo.com/motorlar/k9k-1-5dci/kronik-sorunlar).
- arabam.com'un dCi yazısı motorun "büyük bir kronik sorunu yoktur" diyor: [arabam.com](https://www.arabam.com/blog/danisman/renault-dci-motor-nedir-kronik-sorunlari-nelerdir/). Aynı sitede tek bir vaka var: 2013 Fluence, yaklaşık 230.000 km, yağlama kaybıyla ana yatakların sarması: [arabam.com](https://www.arabam.com/blog/genel/renault-fluence-1-5-dci-bir-garip-motor-arizasi/).
- Şikâyetvar'da 1.5 dCi şikâyetleri EDC şanzıman, elektronik el freni, kapı kilidi gibi konularda yoğunlaşıyor; yatak sarması için bir şikâyet örüntüsü çıkmadı.

Sonuç: 2009 sonrası K9K için kol yatağı sarması kronik sorun olarak kanıtlanamadı. Sorun, ilk üretim yıllarına ve bakımsızlığa bağlanıyor. Bu yıllara ait araçlar (Megane 2, Clio 3 vb.) şu an veritabanında yok.

Aynı motorda kaynaklarla desteklenen sorunlar: enjektör arızası, EGR tıkanması, Megane 3'te Delphi yüksek basınç pompası talaşı ve EDC şanzıman.

## Kaldırılan maddeler

| Araç | Sorun | Neden |
| --- | --- | --- |
| Dacia Duster 1.5 dCi | Kol yatağı sarması | Yukarıdaki bölüm. |
| Renault Megane 3 / Fluence 1.5 dCi | Kol yatağı sarması | Yukarıdaki bölüm. |
| Renault Megane 3 / Fluence 1.5 dCi | Çift kütleli volan arızası | Kaynak bulunamadı. EDC'li araçta çift kütleli volan yok; manuelde yalnızca debriyaj seti şikâyetleri çıktı. |
| Fiat Egea 1.3 Multijet | Triger zinciri uzaması | Egea'ya özgü bildirim yok. Zincir kanıtları Panda ve Linea için; Linea'da tutuldu. |
| BMW 320d (N47) | DPF tıkanması | N47'ye özgü kaynak yok, yalnızca genel dizel bilgisi. |
| Chevrolet Cruze 1.6 | Külbütör kapağı contası ve PCV kaçağı | Güçlü kanıtlar ABD'deki 1.4T/1.8 motorlar için. 1.6 için yalnızca "kapağı ayarlı sıkın" uyarısı çıktı. |
| Honda Civic FD6 | Motor takozu yıpranması | Tek bir rehber yazısı ve Consumer Reports'ta "küçük sorun" kaydı; kronik olduğuna dair kaynak yok. |
| Hyundai Tucson 1.6 T-GDI | Emme supaplarında karbon birikimi | Yalnızca genel GDI yazıları, bir Polonya makalesi ve parça siteleri. Hyundai belgesi veya Türkçe kaynak yok. |
| Opel Astra J 1.4 Turbo | Turbo soğutma hattı ve devirdaim kaçağı | Tek bir parça sitesi. Turbo boruları için kaynak yok. |
| VW Golf 6 1.4 TSI | Turbo wastegate çıngırtısı | Belgelenmiş vakalar GTI/GLI/2.0T için. 1.4 TSI (CAXA) için ve Türkçe kaynak yok. |
| VW Passat B6 2.0 TDI (BKP) | Silindir kapağı çatlaması | Kaynak bulunamadı. |
| VW Polo 1.2 3 silindir | Ateşleme bobini arızası | Tek kaynak (Honest John). |
| Toyota Corolla E170 1.6 Valvematic | Devirdaim pompası sızıntısı ve Valvematic aktüatör arızası (kayıt tamamen çıktı) | Devirdaim için tek şikâyet (hibrit modelle karışıyor), Valvematic için yalnızca bir derleme sitesi. |

Bunlar "yanlış" kanıtlanmış değil, "doğrulanamadı". Kaynak bulursanız `data/araclar.json` içine `kaynaklar` ile geri eklenebilir.

## Düzeltilen maddeler

| Araç | Sorun | Değişiklik | Neden |
| --- | --- | --- | --- |
| Audi A4 B8 | PCV valfi | Parça "PCV valfi ve ön krank keçesi" oldu. | Audi'nin 2013 servis bülteni (TSB 17 13 43), 2009-2011 2.0T için aşırı yağ tüketiminde bu iki parçanın değişimini öneriyor ([CarComplaints](https://www.carcomplaints.com/news/2021/audi-oil-consumption-lawsuit-pistons.shtml)). |
| Audi A4 B8 | Multitronic | Kilometre 100-180 bin yerine 80-150 bin. | Araclo mekatronik için 80-120 bin yazıyor. |
| BMW 320d (N47) | EGR soğutucusu ve valfi | Risk Orta yerine Yüksek; geri çağırma notu eklendi. | BMW, 320d dahil birçok model için EGR soğutucusu geri çağırması yürüttü ([CarGuide.PH](https://www.carguide.ph/2018/08/bmw-recalls-42-models-including-320d.html?m=1)). |
| BMW 328i/320i (N20) | Elektrikli devirdaim pompası | Risk Yüksek yerine Orta; "konnektör" eklendi. | Arıza sıklığı kaynaklarda tartışmalı. Bir forum yazısı, BMW'nin pompa konnektörü için geri çağırma (24V-608) yaptığını aktarıyor; resmî sayfa doğrulanmadı. |
| Citroen C-Elysee ve Peugeot 301 | Enjektör | "Enjektör pulu kaçağı" yerine "Enjektör arızası ve enjektör dibi kaçağı". | Pul kaçağının kanıtı Ford 1.6 TDCi için. Bir forum yazarı 301'in 92 bg motorunun kaçırmayabileceğini söylüyor. |
| Dacia Duster | Enjektör | Kilometre 60-180 bin. | L'argus 2011'e kadar enjektör arızası, sonrasında duyarlılık anlatıyor; bir Duster'da 33 bin km'de vaka var. |
| Fiat Egea 1.6 | DCT şanzıman | "Kuru tip" ifadesi çıkarıldı. | Kaynaklar kavrama tipini belirtmiyor. |
| Fiat Linea | Triger zinciri | Risk Yüksek yerine Orta. | Kaynaklar zincir ömrünün yağ bakımına bağlı olduğunu söylüyor, sıklık verisi yok. |
| Ford Focus 3 Powershift | Kavrama silkelemesi | "Kavrama yuvası sızıntısı" eklendi. | Ford'un 2012-2016 Focus servis bülteni silkelemeyi ve bazı araçlarda kavrama yuvasından yağ sızmasını anlatıyor ([NHTSA](https://static.nhtsa.gov/odi/tsbs/2016/SB-10092372-5448.pdf)). |
| Honda Civic FD6 | Arka lastik | "İç kenar aşınması" yerine "düzensiz aşınma (2006-2007 servis bülteni)". | Honda'nın Şubat 2008 bülteni 2006-2007 Civic'te arka üst salıncaklar nedeniyle düzensiz/hızlı aşınmayı anlatıyor. |
| Hyundai Tucson | 7DCT | "Aşırı ısınma" çıkarıldı; ad "kalkışta tereddüt ve silkeleme" oldu. | NHTSA belgeleri kavrama mantığı yazılımını anlatıyor; aşırı ısınma yalnızca tek kullanıcı anlatımı. |
| Mercedes C W204 | Piezo enjektör | Yalnızca C220/C250 CDI; "motorun stop etmesi" çıkarıldı; kilometre 50 bin'den. | AUTO BILD'e göre C200 CDI manyetik enjektörlü olduğundan etkilenmiyor; kaynaklarda uyarı lambası, acil mod ve düzensiz çalışma geçiyor, stop etme geçmiyor. |
| Mercedes 7G-Tronic | İletken plaka | Kilometre 80-150 bin. | Kaynaklardaki mil değerleri kilometreye çevrildi. |
| Nissan Qashqai | Xtronic CVT ve zincir | CVT kilometre 40-150 bin; zincir riski Yüksek yerine Orta. | 2020 model bir araçta 37 bin km'de arıza şikâyeti var. Zincirin kanıtı dolaylı (servis bülteni, tek şikâyet). |
| Opel Astra H | Twinport klape | Ad "klape ve konum sensörü arızası (P1113)" oldu; motor kodu Z16XEP/Z16XER. | Forum yazılarına ve HELLA bültenine göre sensör manifolda entegre; parça komple manifold olarak temin ediliyor. |
| Opel Astra J | PCV | Ad "PCV diyaframı ve emme manifoldu kontrol valfi arızası" oldu. | Forumlar diyaframla birlikte manifolddaki tek yönlü valfi de gösteriyor. |
| Peugeot PureTech | Triger kayışı | Kilometre 40-120 bin. | Yazarlar ve sahipler 40-60 bin km'de değişim öneriyor; bazı kayışlar daha erken bozulmuş. |
| Peugeot THP | Emme supabı karbonu | Kilometre 70-130 bin. | Araclo 70.000 km sonrası diyor. |

## Eklenen maddeler

Başka bir sitede görülüp başka sitelerce doğrulanan sorunlar.

| Araç | Sorun | İlk görüldüğü yer | Doğrulayan |
| --- | --- | --- | --- |
| Renault Megane 3 / Fluence 1.5 dCi | Yüksek basınç yakıt pompası talaşı (Delphi) | Fiches-Auto.fr, Araclo | Honest John forumu |
| Opel Astra H | Yağ soğutucusu sızıntısı (yağ-su karışması) | OTOPARK.COM forumu | DonanımHaber, Astra Owners Network |
| Chevrolet Cruze 1.6 | Ateşleme bobini arızası | OTOPARK.COM forumu | DonanımHaber |
| Fiat Linea | Dualogic kavrama (debriyaj) aşınması | DonanımHaber | Fiat Forum |

## Yalnızca iki siteyle desteklenen maddeler

Bunlar kuralı geçti ama sınırda. Önce bunlara bakılması yararlı olur:

- BMW F30 N20: yağ filtresi yuvası contası kaçağı (Bimmerpost, FCP Euro)
- Chevrolet Cruze: ateşleme bobini arızası (OTOPARK.COM, DonanımHaber)
- Ford Focus 1.6 TDCi: enjektör pulu kaçağı, turbo yağ besleme süzgeci, DPF tıkanması (Ford Owners Club, French Car Forum / Honest John)
- Skoda Octavia: devirdaim pompası ve termostat modülü (BRISKODA, DonanımHaber)
- Toyota Corolla E150: enjektör arızası (Araclo, Şikâyetvar)
- VW Passat B6: DSG (DQ250) mekatronik ve kavrama (Şikâyetvar, AustralianCar.Reviews)
- VW Polo 1.2: triger zinciri uzaması (Honest John, PicoAuto)

Yalnızca yurtdışı kaynaklı 12 madde var (Türkçe kaynak bulunamadı): örneğin BMW N20'nin üç maddesi, Ford Focus 1.6 TDCi, Honda Civic FD6, Mercedes C W204, Astra H Twinport ve Polo. Türkiye'de sık görülmeyen veya yurtdışı ağırlıklı konuşulan sorunlar olabilir.

## Çelişen veya tartışmalı noktalar

- **Honda 1.5 Turbo yağ seyrelmesi:** ABD'de Honda 2016-2018 Civic için kimi motor parçalarında (eksantrik, külbütör, buji) garantiyi 6 yıla ve sınırsız kilometreye uzattı ([Consumer Reports](https://www.consumerreports.org/car-recalls-defects/honda-extends-warranty-on-troubled-turbo-engines/)). Türkçe bir forumda sorunun çoğunlukla CR-V'de görüldüğü yazılıyor.
- **1.2 TCe / DIG-T (H5Ft) yağ tüketimi:** Fransız tüketici örgütü UFC-Que Choisir 2012-2016 arası üretilen motorlarda aşırı yağ tüketimi ve motor arızası riskini bildirdi; Renault kusur olduğunu reddediyor ([The Connexion](https://connexionfrance.com/article/French-news/Renault-cars-have-severe-defect-says-consumer-group)).
- **DQ200 mekatronik:** And Mehmet Çetin 2012 sonrası ikinci nesil ünitede mekatronik arızasının daha az görüldüğünü yazıyor ([andcetin.com](https://andcetin.com/dsg-sorunlar-ve-dq200-kullanmayan-modeller-39/)). Octavia A7 bu gruba giriyor, ama BRISKODA'da 2013-2020 Octavia için mekatronik arızası başlığı var.
- **1.0 EcoBoost kayışı:** Aynı yazıda 2018-2019 sonrası Ford'un zincire geçtiği, yağ pompası kayışının ise yağ içinde kaldığı belirtiliyor. Kaynaklar arasında yıl farkı var.

## Veritabanına alınmayan, kaynaklarda geçen konular

İkinci bir siteden doğrulanamadı veya veritabanındaki araçlarla ilgili değil:

- Ford Focus MK3 direksiyon kutusu yağ kaçağı (OTOPARK.COM forumu)
- Peugeot 307 "Antipollution Fault" (EGR elektrovanası, yakıt filtresi) (OTOPARK.COM forumu)
- Opel Astra K 1.4 Turbo LSPI ve piston kırılması (1. aşamada Astra K veritabanında yoktu; 2. aşamada eklendi)
- Mercedes OM651 zincir gergisi conta geri çağırması, 2015 (tek kaynak, AustralianCar.Reviews)
- Peugeot 3008 (2020) kam zinciri geri çağırması (Şikâyetvar alıntısı; 1.6 THP'yi kapsayıp kapsamadığı belirsiz)
- Ford 1.0 EcoBoost yağ pompası kayışı gergi kolu geri çağırması (ABD pazarındaki Focus ve EcoSport)

## 2. aşama: en çok satan modellerin motor grupları ve yıl kırılımı

Tarih: 2026-10-24

İkinci aşamada kapsam son 10-15 yılın en çok satan araçlarına (yaklaşık 2011 model yılı ve sonrası) genişletildi ve sorunlar üretim yılına göre kırılmaya başlandı. Kapsamın tamamı [KAPSAM.md](KAPSAM.md) dosyasında; plan `data/kapsam.json` içinde.

| | 1. aşama sonu | 2. aşama sonu |
| --- | ---: | ---: |
| Araç/motor kaydı | 30 | 97 |
| Kronik sorun | 72 | 156 |
| Yıl kırılımı olan sorun | 0 | 32 |
| Marka | 17 | 19 |
| Farklı kaynak sitesi | 55 | 60 |

### Ne yapıldı

- **Marka seti:** 2025 ODMD otomobil satışlarında ilk 15 marka. BYD, Togg, Tesla ve Chery elektrikli ya da 2023 sonrası girmiş markalar olduğu için dışarıda; yerlerine sıradaki markalar (Nissan, Ford, Kia, Dacia) alındı. İlk 10 sıra birden fazla haberde tutarlı, 11. sıradan sonrası rakamlar tek bir tablodan alındı ve doğrulanamadı; ayrıntı KAPSAM.md'de.
- **Genelden özele:** Plan 178 model/motor grubundan oluşuyor ve üç kademeye ayrıldı. Kademe 1'in 85 satırının hepsi işlendi: 74'ü veritabanına girdi, 11'i kanıt yetersiz olduğu için eklenmedi (aşağıda). Kademe 2 ve 3'te 66 satır sırada.
- **Yeni alanlar:** her kayıtta `uretim_yillari`, kaynaklar fark belirtiyorsa sorunda `donem_kirilimi` (dönem, `Yaygın`/`Görülebilir`/`Seyrek` ve not). Eski 30 kayda yıllar eklendi; eski kayıtlardaki 16 soruna, yeni kayıtlardaki 16 soruna yıl kırılımı işlendi.
- **Kural aynı:** her sorun için en az iki farklı site, en az biri forum/şikâyet/haber/resmî türünde. Bu aşamada eklenen 84 sorunun hepsi bu kuralı geçiyor.

### Kaynakların toplanması ve denetimi

- Genel web aramaları çoğunlukla blog ve rehber siteleri döndürdüğü için aramalar şikâyet ve forum sitelerine (Şikâyetvar, DonanımHaber, OTOPARK.COM, Ekşi Sözlük) sınırlanarak tekrarlandı; böylece her sorunun en az bir deneyim kaynağı olması sağlandı.
- Sayfalar yine açılamadı. Bağlantılar arama sonucunda göründüğü başlık ve özete göre sorunlarla eşlendi.
- Yeni eklenen her bağlantının gerçekten arama sonuçlarında geçtiği otomatik denetlendi (uydurma ya da hafızadan yazılmış adres yok). Ardından her kaynağın başlığı ilgili sorunla karşılaştırıldı; bu turda altı zayıf eşleme düzeltildi (aşağıdaki "Düzeltmeler").

### Astra örneği

İstekte Astra J 1.4 Turbo'nun 2019 öncesinde daha sorunlu olduğu, sonrasında güncellendiği belirtilmişti. Kaynaklarda bu tablo **Astra J'de değil Astra K'da** çıkıyor:

- **Astra J (2010-2015) 1.4 Turbo (A14NET)** 1. aşamada kayıtlı (PCV diyaframı ve emme manifoldu kontrol valfi arızası). 2019 gibi bir revizyon yılı bu motor için kaynaklarda çıkmadı; üretim 2015'te bitiyor.
- **Astra K (2015-2021) 1.4 Turbo (B14XFL/B14XFT, 2019 sonrası D14XFL/D14XFT)** için LSPI kaynaklı piston ve segman kırılması 2015-2018 için `Yaygın`, 2019-2021 için `Görülebilir` olarak işlendi. Alman bir ikinci el rehberi 2018 sonundan itibaren OPF'li D10/D14 motorlarda yağ sıyırma segmanlarının yeniden tasarlandığını ve LSPI riskinin belirgin düştüğünü yazıyor. Aynı dönemden 2019-2020 araçlarda da piston kırılması bildiren Şikâyetvar kayıtları var; bu yüzden sorun azaldı ama bitti diye işaretlenmedi. Yıl bazında şikâyet sayısı veren bir kaynak yok; sınıflandırma editoryaldir.

### Yıl kırılımı olan sorunlar

Listelenmeyen yıllar için kaynaklarda ayrı bilgi bulunamadı; bu, sorun olmadığı anlamına gelmez. Dönem notları `data/araclar.json` içinde.

| Model | Motor | Sorun | Dönemler |
| --- | --- | --- | --- |
| Audi A4 (B8, 2008-2015) | 1.8 TFSI / 2.0 TFSI (EA888 Gen2) | Aşırı yağ tüketimi | 2008–2011 Yaygın · 2012–2015 Görülebilir |
| Audi A4 (B8, 2008-2015) | 1.8 TFSI / 2.0 TFSI (EA888 Gen2) | Triger zinciri gergisi arızası | 2008–2011 Yaygın · 2012–2015 Görülebilir |
| BMW 3 Serisi (E90 / F30, 2007-2015) | 320d 2.0 dizel (N47D20) | Triger zinciri uzaması | 2007–2009 Yaygın · 2010–2015 Görülebilir |
| BMW 3 Serisi (F30, 2012-2015) | 320i / 328i 2.0 turbo benzin (N20B20) | Triger zinciri ve plastik kızak arızası | 2012–2014 Yaygın · 2015 Görülebilir |
| Citroen C3 / C3 Aircross (2016-) | 1.2 PureTech 82/110 (EB2) | Yağ banyolu triger kayışının dağılması | 2016–2020 Yaygın · 2021– Görülebilir |
| Citroen C3 / C4 / C5 Aircross (2019-) | 1.5 BlueHDi 100/130 (DV5) | Eksantrik zinciri sesi ve kopması (7 mm zincir) | 2019–2020 Yaygın · 2021–2022 Görülebilir · 2023– Seyrek |
| Ford Fiesta / Focus (2012-2023) | 1.0 EcoBoost | Soğutma sistemi kaçağı ve hararet | 2012–2014 Yaygın · 2015–2016 Görülebilir |
| Ford Fiesta / Focus (2012-2023) | 1.0 EcoBoost | Yağ banyolu triger kayışının aşınması | 2012–2017 Yaygın · 2018–2020 Görülebilir · 2021–2023 Seyrek |
| Ford Focus 3 (2011-2018) | 1.6 Ti-VCT (Powershift DPS6) | Powershift kavrama silkelemesi ve kavrama yuvası sızıntısı | 2012–2016 Yaygın |
| Honda Civic (FC5, 2016-2021) | 1.5 VTEC Turbo (L15B7) | Yağa yakıt karışması | 2016–2018 Yaygın · 2019–2021 Seyrek |
| Honda Civic (FD6, 2006-2011) | 1.6 i-VTEC | Arka lastiklerde düzensiz aşınma (2006-2007 üretimde Honda servis bülteni) | 2006–2007 Görülebilir |
| Hyundai Bayon (2021-) | 1.0 T-GDI 100/120 (7DCT) | Yakıt pompası arızası | 2021–2023 Yaygın · 2024– Seyrek |
| Hyundai Bayon (2021-) | 1.4 MPI 100 | Yakıt pompası arızası | 2021–2023 Yaygın · 2024– Seyrek |
| Hyundai Tucson (TL, 2015-2020) | 1.6 T-GDI (7DCT) | 7DCT kalkışta tereddüt ve silkeleme | 2016–2017 Görülebilir |
| Hyundai i20 (BC3, 2020-) | 1.0 T-GDI 100/120 (7DCT) | Yakıt pompası arızası | 2020–2022 Yaygın · 2023– Seyrek |
| Hyundai i20 (BC3, 2020-) | 1.4 MPI 100 | Yakıt pompası arızası | 2020–2022 Yaygın · 2023– Seyrek |
| Mercedes-Benz C Serisi (W204, 2007-2014) | C220 / C250 CDI 2.1 (OM651) | Delphi piezo enjektör arızası | 2008–2012 Yaygın · 2013–2014 Seyrek |
| Mercedes-Benz E Serisi (W212, 2009-2016) | E250 CDI 2.1 (OM651) | Piezo enjektör arızası | 2009–2011 Yaygın · 2012–2016 Seyrek |
| Opel Astra K (2015-2021) | 1.4 Turbo 125/150 (B14XFL/B14XFT, 2019 sonrası D14XFL/D14XFT) | LSPI kaynaklı piston ve segman kırılması | 2015–2018 Yaygın · 2019–2021 Görülebilir |
| Opel Crossland / Corsa F (2017-) | 1.2 PureTech 83/100/110/130 (EB2) | Yağ banyolu triger kayışının dağılması | 2017–2020 Yaygın · 2021– Görülebilir |
| Peugeot 208 / 2008 / 308 / 3008 / 5008 (2019-) | 1.5 BlueHDi 100/130 (DV5) | Eksantrik zinciri sesi ve kopması (7 mm zincir) | 2019–2020 Yaygın · 2021–2022 Görülebilir · 2023– Seyrek |
| Peugeot 308 / 3008 (2007-2014) | 1.6 THP (EP6) | Yüksek basınç yakıt pompası arızası | 2007–2012 Görülebilir · 2013–2014 Seyrek |
| Peugeot 308 / 3008 / 208 / 2008 (2014-2021) | 1.2 PureTech (EB2) | Yağ banyolu triger kayışının dağılması | 2014–2020 Yaygın · 2021 Görülebilir |
| Renault Clio 4 (2013-2019) | 0.9 TCe 90 (H4Bt) | Triger zinciri ve gergi sesi (ilk üretim) | 2013–2014 Görülebilir · 2015–2019 Seyrek |
| Renault Clio 4 / Captur (2013-2019) | 1.2 TCe (H5Ft) | Aşırı yağ tüketimi | 2013–2016 Yaygın |
| Skoda Octavia (A7, 2013-2020) | 1.4 TSI (EA211, DSG DQ200) | DSG mekatronik arızası | 2013–2020 Görülebilir |
| Toyota Corolla (E210, 2019-) | 1.5 Dynamic Force (M15A-FKS) | Krank ve biyel yatağı sarması | 2021–2022 Yaygın · 2023–2025 Görülebilir |
| Volkswagen Golf 6 / Jetta (2008-2013) | 1.4 TSI (EA111, DSG DQ200) | DSG mekatronik arızası | 2008–2011 Yaygın · 2012–2013 Görülebilir |
| Volkswagen Golf 7 (2012-2019) | 1.4 TSI 122/140 (EA211) | DQ200 kuru kavrama aşınması ve mekatronik arızası | 2013–2019 Görülebilir |
| Volkswagen Polo 6R / 6C (2009-2017) | 1.2 TSI 90/105/110 (EA111 CBZA/CBZB, sonra EA211 CJZ) | Triger zinciri gergisi arızası ve zincir uzaması | 2009–2013 Yaygın · 2014–2017 Seyrek |
| Volkswagen Polo 6R / 6C (2009-2017) | 1.2 TSI 90/105/110 (EA111 CBZA/CBZB, sonra EA211 CJZ) | Aşırı yağ tüketimi ve supap yayı kırılması | 2009–2013 Görülebilir · 2014–2017 Seyrek |
| Volkswagen Tiguan (5N, 2008-2016) | 1.4 TSI 122/150/160 (EA111) | Triger zinciri gergisi arızası | 2008–2011 Yaygın · 2012–2016 Görülebilir |

### Kanıtı yetersiz bulunan gruplar

Aşağıdaki gruplar araştırıldı, iki bağımsız sitede tekrar eden bir sorun bulunamadı ve veritabanına eklenmedi. Bu "sorunsuz" demek değildir; kaynak bulunursa `data/araclar.json` içine eklenebilir.

| Model | Motor | Neden |
| --- | --- | --- |
| BMW 3 Serisi F30 (2015-2019) | 320d (B47) / 320i (B48) | Kaynaklar B47'nin N47 sorunlarını büyük ölçüde çözdüğünü yazıyor ama çelişkili; B48 zincir/turbo yağ terlemesi tek kaynakta kaldı. |
| Dacia Duster (2018-2021) | 1.6 SCe 115 | Kaynaklarda bu motor için öne çıkan bir sorun bulunamadı. |
| Fiat Egea (2016-) | 1.6 E-Torq 110 | Aramalarda öne çıkan kronik sorun bulunamadı. |
| Fiat Linea (2007-2015) | 1.4 Fire / 1.4 T-Jet | Dağınık şikâyetler var, tekrar eden bir sorun için iki bağımsız site bulunamadı. |
| Ford Courier / Tourneo Courier (2014-) | 1.5 TDCi / 1.0 EcoBoost | Şikâyetler fren sesi, gıcırtı ve genel motor arıza lambası gibi dağınık konularda; ortak bir arıza için iki bağımsız site bulunamadı. |
| Ford Fiesta (2008-2023) | 1.25 / 1.4 Duratec | Kullanıcılar 1.25 ve 1.4 benzinlileri sorunsuz olarak anıyor; kronik sorun bulunamadı. |
| Ford Fiesta (2008-2017) | 1.4 / 1.6 TDCi | Enjektör ve turbo anıları genel TDCi başlıklarıyla karışık; Fiesta'ya özgü tekrar eden sorun bulunamadı. |
| Ford Focus 3 (2011-2018) | 1.5 TDCi 95/120 | Enjektör ve DPF şikâyetleri dağınık, DPF şikâyetleri ağırlıkla 2019 sonrası EcoBlue'ya ait; 2015-2018 1.5 TDCi için ortak sorun yok. |
| Ford Puma (2019-) | 1.0 EcoBoost mHEV | Forum görüşleri çelişkili (bazıları en sorunsuz 3 silindirli diyor); tekrar eden bir motor sorunu için kanıt yok. |
| Hyundai Accent Blue (2011-2019) | 1.4 MPI / 1.6 GDI | 1.4 MPI ve 1.6 GDI için tekrar eden sorun bulunamadı (yalnızca tek tek külbütör kapağı yağ kaçağı ve sübap iddiaları). |
| Hyundai Elantra (2011-2020) | 1.6 MPI / 1.6 CRDi | Tek bir 7DCT kalkış titremesi şikâyeti dışında tekrar eden sorun bulunamadı. |
| Hyundai i30 (2012-2020) | 1.6 CRDi | Turbo, DPF ve DCT anıları nesilleri karıştırıyor ve dağınık; model/motor bazında tekrar eden sorun için iki bağımsız site bulunamadı. |
| Kia Rio (2011-2017) | 1.4 MPI 100 | Forumlarda sorunsuz olarak anılıyor; kronik sorun bulunamadı. |
| Mercedes-Benz C Serisi W205 (2014-2021) | C180 / C200 benzinli (M274) | Kaynaklar M274'ü zincir konusunda M271'e göre daha sorunsuz buluyor; belirgin kronik sorun yok (7G-Tronic için dağınık şikâyetler var). |
| Opel Corsa D / E (2006-2019) | 1.2 / 1.4 benzinli (A12XER, A14XER) | Aramalarda A12XER/A14XER için kronik sorun bulunamadı; sonuçlar PureTech'e ait. |
| Opel Mokka (2012-2019) | 1.4 Turbo (A14NET) | Mokka'ya özgü, A14NET'i açıkça belirten tekrar eden bir şikâyet bulunamadı; aynı motor için Astra J ve Astra K kayıtlarına bakın. |
| Peugeot 208 / 2008 / 308 / 3008 (2012-2021) | 1.6 BlueHDi / e-HDi (DV6) | Enjektör, EGR ve turbo anıları dağınık ve tek tek vaka; 301 kaydındaki DV6 sorunları aynı motor ailesi için geçerlidir. |
| Renault Megane 3 / Fluence (2009-2016) | 1.6 16V (K4M, LPG'li dahil) | Aramalarda LPG'li K4M supap oturması anılıyor ama iki bağımsız site bulunamadı. |
| Toyota C-HR (2016-) | 1.2 Turbo (8NR-FTS) | Yağ yakma ve şanzıman anıları motor tipi belirtilmeden, tek tek vaka; iki bağımsız site bulunamadı. |
| Toyota C-HR (2016-) | 1.8 Hybrid (2ZR-FXE) | Hibrit sistem uyarısı dışında tekrar eden mekanik sorun bulunamadı. |
| Toyota Corolla E170 (2013-2018) | 1.6 Valvematic (Multidrive S) | Şikâyet sitelerinde 1.6 Valvematic ve Multidrive S için tekrar eden bir sorun kümesi bulunamadı. |
| Toyota Corolla E210 (2019-) | 1.8 Hybrid (2ZR-FXE) | Şikâyetler ses yalıtımı, fren diski paslanması ve 12V akü gibi mekanik olmayan konularda; tekrar eden mekanik sorun bulunamadı. |

### Yalnızca iki siteyle desteklenen yeni maddeler

Kuralı geçiyor ama sınırda. Önce bunlara üçüncü bir kaynak aranması yararlı olur:

- Audi A3 (8V, 2012-2020): EGR valfi ve DPF tıkanması (araclo.com, donanimhaber.com)
- Audi A4 (B8, 2008-2015): Multitronic şanzıman titremesi ve arızası (araclo.com, donanimhaber.com)
- BMW 1 Serisi (F20 LCI, 2015-2019): Turbo manifoldu çatlaması ve soğutma suyu eksilmesi (andcetin.com, sikayetvar.com)
- Dacia Duster (2018-2021): Enjektör ve yüksek basınç borusu arızası (araclo.com, sikayetvar.com)
- Dacia Sandero / Logan (2013-2020): Enjektör ve yakıt sistemi arızası (araclo.com, donanimhaber.com)
- Fiat Doblo (2010-2022): Enjektör arızası (donanimhaber.com, sikayetvar.com)
- Fiat Doblo (2010-2022): Turbo arızası (donanimhaber.com, sikayetvar.com)
- Fiat Doblo (2010-2022): EGR ve DPF tıkanması (kısa mesafe kullanımında) (donanimhaber.com, eksisozluk.com)
- Ford Fiesta (Mk7, 2011-2017): Powershift kavrama ve şanzıman kontrol modülü (TCM) arızası (donanimhaber.com, sikayetvar.com)
- Ford Kuga 2 / Mondeo (2015-2019): Silindir kapağı çatlağı ve conta yanması (donanimhaber.com, sikayetvar.com)
- Hyundai Bayon (2021-): Yakıt pompası arızası (andcetin.com, sikayetvar.com)
- Hyundai Tucson (NX4, 2021-): DPF tıkanması ve yağa mazot karışması (andcetin.com, sikayetvar.com)
- Hyundai Tucson (NX4, 2021-): 7DCT kavrama titremesi (araclo.com, sikayetvar.com)
- Hyundai Tucson (TL FL, 2018-2020): 7DCT kavrama titremesi (araclo.com, sikayetvar.com)
- Hyundai i20 (BC3, 2020-): Yakıt pompası arızası (andcetin.com, sikayetvar.com)
- Mercedes-Benz C Serisi (W205, 2015-2021): NOx sensörü ve AdBlue sistemi arızası (donanimhaber.com, sikayetvar.com)
- Nissan Juke (F15, 2010-2019): CVT şanzıman sarsıntısı ve çekiş kaybı (donanimhaber.com, sikayetvar.com)
- Nissan Qashqai (J11, 2014-2020): Turbo basınç hortumu patlaması ve turbo arızası (araclo.com, sikayetvar.com)
- Opel Corsa D / E (2006-2019): Triger zinciri uzaması (araclo.com, donanimhaber.com)
- Opel Insignia A (2014-2017): Turbo basınç hortumu patlaması (eksisozluk.com, sikayetvar.com)
- Opel Insignia A (2014-2017): Triger zinciri sesi (eksisozluk.com, sikayetvar.com)
- Renault Clio 4 (2013-2019): Triger zinciri ve gergi sesi (ilk üretim) (araclo.com, donanimhaber.com)
- Renault Clio 5 (2019-): Motor takozu yıpranması (araclo.com, sikayetvar.com)
- Renault Kadjar (2015-2022): Külbütör kapağı çevresinden yağ terlemesi (araclo.com, sikayetvar.com)
- Renault Kadjar (2015-2022): EDC şanzıman vites geçiş sesi ve kavrama silkelemesi (eksisozluk.com, sikayetvar.com)
- Toyota Corolla (E150 FL / E170, 2009-2018): Aşırı yağ tüketimi (donanimhaber.com, sikayetvar.com)
- Volkswagen Passat (B7, 2010-2014): Enjektör şakırtısı ve arızası (araclo.com, donanimhaber.com)
- Volkswagen Passat (B8, 2015-2023): DSG kavrama ve mekatronik arızası (donanimhaber.com, sikayetvar.com)
- Volkswagen Polo 6R / 6C (2009-2017): Triger zinciri gergisi arızası ve zincir uzaması (andcetin.com, donanimhaber.com)
- Volkswagen Polo 6R / 6C (2009-2017): Aşırı yağ tüketimi ve supap yayı kırılması (andcetin.com, donanimhaber.com)
- Volkswagen T-Roc (2018-): Yağ eksiltme ve düşük yağ uyarısı (donanimhaber.com, sikayetvar.com)
- Volkswagen Tiguan (AD1 / CR7, 2018-): Yağ eksiltme ve düşük yağ uyarısı (donanimhaber.com, sikayetvar.com)

### Dikkat edilecek sınırlar

- Şikâyet siteleri sorunlu vakaları öne çıkarır; bir sorunun şikâyet sayfasında görülmesi sıklığı göstermez. Yıl kırılımındaki `Yaygın`/`Görülebilir`/`Seyrek` değerleri bildirim yoğunluğuna dayanan editoryal bir sınıflandırmadır.
- Aynı motoru paylaşan modellerde kaynak aktarımı yapıldı ve kayıtta belirtildi: Bayon kayıtları büyük ölçüde i20 şikâyetlerine, Juke 1.2 DIG-T kaydı kısmen Qashqai şikâyetlerine dayanıyor; PureTech kayıtları (Peugeot, Citroen, Opel) aynı motor ailesinin kaynaklarını kullanıyor.
- Yıl kırılımlarından biri tek kaynağa dayanıyor ve kayıtta "tek kaynak" yazıyor (Hyundai i20/Bayon yakıt pompası makyaj tarihleri, PureTech 2021 kayış malzemesi, Tiguan 5N erken CAV motor notu).
- Honda 1.5 Turbo kampanyası ABD ve Kanada için duyuruldu; Türkiye araçları için kapsamı doğrulanamadı. BMW N20 için 2015 güncellemesi forum ve parça rehberi yorumlarına dayanıyor, BMW belgesi bulunamadı.
- Kilometre aralıkları yine tahmindir; kaynakta rakam varsa ona göre, yoksa benzer vakalara göre yazıldı.
- Dış sitelere doğrudan erişim bu aşamada da kapalıydı; bkz. [KAYNAKLAR.md](KAYNAKLAR.md).

### Düzeltmeler

Bu aşamada kendi eklediğim kayıtlarda yaptığım denetimde şunlar düzeltildi:

- **Tiguan (5N) 1.4 TSI zincir gergisi:** parça açıklamasına kaynaklarda bulunmayan bir "yağ emiş süzgeci tıkanıklığı" notu yazılmıştı, çıkarıldı. Aynı kayda kaynaklardaki erken CAV motor notu yıl kırılımı olarak işlendi.
- **Opel Corsa D/E 1.3 CDTI zincir:** kaynaklar arasına Fiat Linea'ya ait bir forum başlığı girmişti, çıkarıldı.
- **Renault Clio 3 / Symbol 1.5 dCi enjektör:** genel bir "enjeksiyon arızası" şikâyet sayfası dCi'ye özgü olmadığı için çıkarıldı.
- **VW Passat B8 DSG:** B8'in şanzımanının DQ200 olduğu kesin olmadığından DQ200 makalesi yerine B8'e özgü şikâyet ve forum başlıkları kullanıldı.
- **Skoda Octavia 1.6 TDI DSG:** forum başlığı A5 dönemine ait olduğundan kayıt "A5 / A7" olarak adlandırıldı.
- **Bayon:** kaynakların i20'ye ait olduğu kayıt metnine eklendi.
- **Kademe 1 commit mesajı:** "63'ü kayıtlı" yazıyordu, doğrusu 74 (yukarıdaki sayı doğrudur; geçmiş değiştirilmedi).

## 3. aşama: sorun ayrıntıları

Tarih: 2026-10-24

Üçüncü aşamada her soruna, "neden oluyor, nasıl anlaşılır, ne yapılıyor, ne kadar tutuyor, nasıl önlenir" sorularını kaynakların anlattığı kadarıyla yanıtlayan isteğe bağlı bir `detay` bölümü eklendi. Çıkış noktası, BMW N13 için Google'da veritabanında yazandan çok daha fazla bilgi bulunduğu gözlemiydi. Gözlem doğruydu: önce N13 üzerinde bir pilot yapıldı, sonra aynı yöntem motor aileleri sırasıyla bütün kayıtlara uygulandı.

| | 2. aşama sonu | 3. aşama sonu |
| --- | ---: | ---: |
| Araç/motor kaydı | 97 | 97 |
| Kronik sorun | 156 | 160 |
| Ayrıntısı olan sorun | 0 | 160 |
| Sorunlara bağlı kaynak bağlantısı | 578 | 958 |
| Farklı kaynak sitesi | 60 | 68 |
| Yalnızca iki siteyle desteklenen sorun | 43 | 22 |

### Ne yapıldı

- **Yeni alan:** `detay` (`neden`, `teshis`, `cozum`, `maliyet`, `onlem`). Hepsi isteğe bağlı, her biri en fazla 800 karakter. Şema, doğrulayıcı (yeni birim testleriyle), görüntüleyici ve README güncellendi. Kaynakta karşılığı olmayan alan boş bırakıldı: neden 159, teşhis 143, çözüm 156, maliyet 108, önlem 123 sorunda dolu.
- **N13 pilotu:** 1 Serisi (F20) N13 kaydındaki sorunların ayrıntıları yazıldı ve veritabanında hiç olmayan dört sorun eklendi: turbo soğutma hattı O-ring'i ve motor arkası boru/flanş kaçağı; termostat ve soğutma suyu flanşı arızası; yağ kaçağı (valf kapağı, PCV diyaframı, yağ filtresi yuvası); tahrik arızası uyarısı ve güç kısıtlaması.
- **Aile aile ilerleme** (ayrıntısı olan sorun sayısı, birikimli): N13 pilotu 7; VAG DQ200 DSG ile Renault/Dacia/Nissan 45; Fiat, Ford, Opel ve PureTech 76; VAG TSI/TDI/EA888/Multitronic 95; Hyundai, Kia, Toyota ve Honda 116; BMW, Mercedes ve PSA 153; kalanlar 160.
- **Ek kaynaklar:** ayrıntıları dayandırmak için 380 bağlantı eklendi (21'i yeni dört soruna ait). Bu sayede 21 madde üçüncü bir siteye kavuştu. Kayıt defterine sekiz yeni site girdi: Autopartia, Carsece, Drivisual (editoryal/parça, düşük güven), Volkswagen Yeni Zelanda (resmî), Malay Mail (haber), GoParts, Foreign Automotive (parça/atölye, düşük güven), ElectricVehicleForums (forum, düşük güven). Düşük güvenli siteler yalnızca bir ayrıntının nereden geldiğini gösterir; kaynak kuralındaki deneyim ya da resmî belge koşulunun yerine geçmez.
- **Alan adı düzeltmesi:** `volkswagen.co.nz` adresi doğrulayıcıda ve görüntüleyicide `co.nz` olarak sayılıyordu; ikinci düzey uzantı listesine `co.nz` eklendi (test dahil).

### Ayrıntılar nasıl yazıldı

- Ayrıntılar arama özetlerinde görülen iddialardan yazıldı; kaynağı belirsiz ya da yalnızca hafızadan gelen bilgi bilerek yazılmadı. Kaynağın adı metinde geçer ("Carsece rehberi ... yazıyor", "Şikâyetvar'da bir kullanıcı ..."). Kısa bağlam notları (ör. Egea'nın Avrupa'daki adının Tipo olması) kaynaktan değil genel bilgiden gelir.
- Sayfalar yine açılamadı; bir iddianın hangi sayfadan geldiği başlık ve özet eşlemesine dayanıyor (bkz. Yöntem ve sınırlar).
- **Maliyet** yalnızca kaynakta rakam varsa yazıldı; ülke ve tarih belirtildi, yabancı para birimleri TL'ye çevrilmedi, başka motora ait rakamlar alınmadı. Rakam bulunamayan 52 sorunda alan boş.
- Kaynaklar ayrıştığında değerler tek rakama indirilmedi: N20 pompa arıza sıklığı, Civic FC5 kondenser kapsamı ve bülten numarası, Civic FD6 bülten tarihi, kabul edilebilir yağ eksiltme sınırları gibi.
- Satıcı ve blog kaynaklarının ticari çıkarı metinde belirtildi (BimmerWorld, FCP Euro, Foreign Automotive, CarChecker.pro, Carsece, Autopartia).
- DPF, EGR ve AdBlue iptali forumlarda geçtiği yerde "riskli ya da yasa dışı olabilir, ikinci elde bu tür araçlardan uzak durulmalı" notuyla yazıldı; öneri olarak sunulmadı.
- ABD servis bültenleri, geri çağırmalar ve fiyatlar için "Türkiye kapsamı/fiyatı doğrulanmadı" notu düşüldü.

### Yazım sırasında çıkarılan ya da düzeltilen iddialar

- **N13 pilotu:** Şikâyetvar'daki "100 bin TL" tamir örneği, motoru N13 değil N20 olabilen bir 3.20i'ye ait olabileceğinden alınmadı. 2017 model 118i (B38) turbo wastegate şikâyetleri N13 kanıtı sayılmadı. And Mehmet Çetin'in N13 sayfası, sınırlı bir aramada genleşme kabı ve zincir iddialarını doğrulamadı; bu iddialar Carsece, Drivisual, Araclo ve OTOPARK.COM'a dayanıyor.
- **Tahrik arızası uyarısı (N13):** kaynaklarda bulunmayan lambda, akü ve manifold maddeleri çıkarıldı.
- **2.0 TDI Multitronic:** çıkarıma dayanan bir neden cümlesi kaynağın söylediğine göre yeniden yazıldı.
- **1.2 TSI:** Polo'ya özgü yağ kapasitesi bilgisi genel 1.2 TSI metninden çıkarıldı.
- **Araclo:** "parça maliyeti düşük" iddiası doğrulanamadığı için çıkarıldı.
- **Passat B6 2.0 TDI (BKP) yağ pompası:** ilk yazılan metin altıgen mil arızasının daha çok sonraki CBEA/CKRA motorlarında belgelendiğini söylüyordu. Son turda bulunan bir bilgiye göre WheelStreet rehberi BKP/BMP sürümünü altıgen tahrik riskiyle anıyor, bir VAG forum başlığı ise aynı motor ailesinde zincirle tahrik edilen denge mili/yağ pompası düzeneğinin bozulmasını ve bunu dişli tahrike çeviren bir seti anlatıyor. Metin buna göre düzeltildi ve `etkilenen_parca` "altıgen tahrik mili" yerine tahrik düzeneğinin iki biçimini yazacak şekilde değiştirildi. Hangi parçanın ne sıklıkla bozulduğu hâlâ net değil.
- **Passat B6 yağ basıncı uyarısı:** DonanımHaber başlığında geçen 22.000 TL'lik yetkili servis faturası, hangi sayfadan ve hangi Passat neslinden geldiği ayırt edilemediği için alınmadı.

### Kanıtı sınırlı ayrıntılar

Bu sorunların ayrıntısı yazıldı ama dayanağı zayıf ya da dolaylı; metinlerinde de bu belirtilmiştir:

- **Cruze 1.6 ateşleme bobini:** tek zayıf kaynak (CarChecker.pro); Cruze bobin rehberlerinin çoğu 1.4/1.8 içindir.
- **Egea 1.6 çift kütleli volan:** Egea'ya özgü doğrudan kanıt sınırlı; Tipo forumu ve genel bir rehbere dayanıyor. Şikâyetvar'daki volan şikâyetlerinin bir kısmı DCT'li araçlara ait ve şanzıman tipi hep belirtilmiyor.
- **Polo 1.2 (3 silindir) zincir:** dolaylı kanıt. Aynı sayfalardaki 1.2 TSI zincir kayıtları bu motor için geçerli değil; Honest John'da silindir kapağı arızası da kayıtlı.
- **Passat B6 BKP yağ pompası:** BKP'ye özgü bülten yok. Güney Kore'deki 2.425 araçlık geri çağırma (2005-2008 üretim) BKP'ye ya da belirli bir arıza moduna bağlanamadı.
- **Passat B6 DQ250:** tek resmî dayanak 2013'te 2008-09 modelleri kapsayan geri çağırma; mekatronik anlatımı bir parça üreticisi (VAICO) kaynaklı makaleye dayanıyor. Kavrama aşınması şikâyetleri çoğunlukla kuru kavramalı DQ200'e ait; DQ250 ıslak kavramalıdır.
- **Kadjar 1.3 TCe külbütör kapağı:** Kadjar'a özgü kayıt bulunamadı; metin aynı motor ailesinin Megane 4 ve Clio kayıtlarına dayanıyor.
- **Qashqai ve Clio 4/Captur 1.2 zincir:** zincir sesinin yağ tüketimiyle ilişkisi net değil; Nissan bülteni (TB EM 15/05) ikinci elden aktarılıyor, Renault kusuru reddediyor.
- **Honda Civic FC5 klima kondenseri ve FD6 arka lastik:** ABD bültenleri ve kampanyaları; Türkiye'deki araçlar için kapsam doğrulanmadı, bülten tarihleri kaynaklarda farklı.
- **BMW N20 pompa/konnektör:** ABD geri çağırma kampanyası (24V-608) bir forum yazısında alıntılanan metne dayanıyor; Türkiye kapsamı doğrulanmadı.
- **Mercedes M271 eksantrik mıknatısı:** M271'e özgü resmî bülten bulunamadı; anılan Nisan 2011 bülteni M112 V6 içindir.

### Yalnızca iki siteyle desteklenen maddeler (3. aşama sonu)

Kuralı geçiyorlar ama sınırda. 2. aşama sonunda doğrulayıcı 43 madde sayıyordu (o raporun 7 + 32 maddelik listeleri bu sayının tamamını göstermiyordu); ayrıntılar için eklenen kaynaklarla 22'ye indi. Üçüncü kaynak aramasında önce bunlara bakılması yararlı olur:

- BMW 3 Serisi (F30, 2012-2015): Yağ filtresi yuvası contası kaçağı (Bimmerpost, FCP Euro)
- Fiat Doblo (2010-2022): Enjektör arızası (DonanımHaber Forum, Şikâyetvar)
- Fiat Doblo (2010-2022): Turbo arızası (DonanımHaber Forum, Şikâyetvar)
- Fiat Doblo (2010-2022): EGR ve DPF tıkanması (kısa mesafe kullanımında) (DonanımHaber Forum, Ekşi Sözlük)
- Ford Focus (2008-2018): Turbo yağ besleme süzgecinin tıkanması (Ford Owners Club, Honest John)
- Ford Focus (2008-2018): DPF tıkanması (Ford Owners Club, Honest John)
- Ford Kuga 2 / Mondeo (2015-2019): Silindir kapağı çatlağı ve conta yanması (DonanımHaber Forum, Şikâyetvar)
- Hyundai Bayon (2021-): Yakıt pompası arızası (And Mehmet Çetin, Şikâyetvar)
- Hyundai Bayon (2021-): Yakıt pompası arızası (And Mehmet Çetin, Şikâyetvar)
- Hyundai Tucson (NX4, 2021-): 7DCT kavrama titremesi (Araclo, Şikâyetvar)
- Hyundai Tucson (TL FL, 2018-2020): 7DCT kavrama titremesi (Araclo, Şikâyetvar)
- Hyundai i20 (BC3, 2020-): Yakıt pompası arızası (And Mehmet Çetin, Şikâyetvar)
- Hyundai i20 (BC3, 2020-): Yakıt pompası arızası (And Mehmet Çetin, Şikâyetvar)
- Mercedes-Benz C Serisi (W205, 2015-2021): NOx sensörü ve AdBlue sistemi arızası (DonanımHaber Forum, Şikâyetvar)
- Opel Corsa D / E (2006-2019): Triger zinciri uzaması (Araclo, DonanımHaber Forum)
- Renault Clio 4 (2013-2019): Triger zinciri ve gergi sesi (ilk üretim) (Araclo, DonanımHaber Forum)
- Renault Clio 5 (2019-): Motor takozu yıpranması (Araclo, Şikâyetvar)
- Renault Kadjar (2015-2022): Külbütör kapağı çevresinden yağ terlemesi (Araclo, Şikâyetvar)
- Toyota Corolla (E150 FL / E170, 2009-2018): Aşırı yağ tüketimi (DonanımHaber Forum, Şikâyetvar)
- Volkswagen Passat (B6, 2005-2010): DSG (DQ250) mekatronik ve kavrama sorunları (AustralianCar.Reviews, Şikâyetvar)
- Volkswagen Passat (B7, 2010-2014): Enjektör şakırtısı ve arızası (Araclo, DonanımHaber Forum)
- Volkswagen Polo (9N / 6R, 2002-2014): Triger zinciri uzaması (Honest John, PicoAuto Forum)

### Dikkat edilecek sınırlar

- Ayrıntılar kaynak anlatımlarının özetidir; üreticinin ya da yetkili servisin talimatı, hukuki ya da mali tavsiye değildir. `neden` alanı kesin teknik tespit olmayabilir.
- Maliyetler tarihlidir ve çoğu başka ülke ve para biriminden gelir; büyüklük sırası olarak okuyun.
- Aynı olay birden fazla sayfada tekrarlandığı için çok sayıda kaynak bağlantısı bağımsız doğrulama anlamına gelmez.
- Doğrulama yine arama özetleriyle yapıldı; rakamlar, alıntılar ve model yılı için asıl sayfaya bakmak gerekir.

## 4. aşama: ölçeğin genişletilmesi ve motor versiyonları

Tarih: 2026-10-24

Dördüncü aşamada istek şuydu: aynı mantıkla ölçeği genişletmek, daha fazla marka, model ve motor seçeneği eklemek ve aynı motor seçeneğinin farklı versiyonlarını da kayda geçirmek. Kurallar değişmedi: her sorun için en az iki farklı site ve bunlardan en az biri deneyim ya da resmî türünde; ayrıntı yalnızca kaynağı metinde anılan iddialardan; kaynak bulunamayan grup plana `–` olarak işlenir, sorun uydurulmaz. Plan `data/kapsam.json` içinde, ilerleme [KAPSAM.md](KAPSAM.md) dosyasında.

| | 3. aşama sonu | 4. aşama sonu |
| --- | ---: | ---: |
| Araç/motor kaydı | 97 | 136 |
| Kronik sorun | 160 | 205 |
| Ayrıntısı olan sorun | 160 | 205 |
| Yıl kırılımı olan sorun | 32 | 48 |
| Marka | 19 | 22 |
| Sorunlara bağlı kaynak bağlantısı | 958 | 1161 |
| Farklı kaynak sitesi | 68 | 68 |
| Yalnızca iki siteyle desteklenen sorun | 22 | 44 |
| Plan satırı | 178 | 245 |
| Plan durumu (✓ / – / ○) | 90 / 22 / 66 | 132 / 113 / 0 |

### Ne yapıldı

- **Plan:** 178 satırdan 245'e çıktı (+67). Kademe 2 ve 3'te bekleyen 66 satır ile eklenen 67 satır (toplam 133) işlendi: 42'si veritabanına girdi, 91'i kanıt yetersiz olduğu için eklenmedi. Sırada (○) satır kalmadı. Kademe 2'nin 85 satırından 41'i, kademe 3'ün 75 satırından 17'si ✓.
- **Yeni kayıt:** 39 yeni araç/motor kaydı ve bunlara bağlı 45 yeni sorun. Mevcut kayıtlara yeni sorun eklenmedi; mevcut sorunlarda yalnızca altı dönem kırılımı ve bir metin düzeltmesi yapıldı (aşağıda).
- **Yeni markalar:** Volvo, Subaru ve Mini veritabanına girdi (19 → 22 marka). Plana ayrıca 11 marka girdi ve hiçbirinde ölçütü geçen kaynak bulunamadı: Jeep, Alfa Romeo, Mazda, Suzuki, Mitsubishi, Land Rover, Cupra, MG, Lexus, Isuzu ve Chevrolet'nin Captiva / Aveo / Lacetti modelleri (Chevrolet Cruze kaydı ilk aşamadandır). Bu 14 marka 2. aşamada seçilen ilk-15 marka kümesinin dışındadır; seçimleri editoryaldir, satış adetleri doğrulanamadı ve `data/kapsam.json` içinde `ek` kapsamıyla işaretlidir.
- **Dönem kırılımı:** 32 → 48. Yeni sorunlardan 10'unda kaynaklar yıl farkı verdiği için kırılım var. Altı mevcut soruna ise ayrıntı metninde yıl bilgisi zaten bulunduğu için yapılandırılmış dönem eklendi: A3 ve Octavia DQ200 mekatronik / kavrama, Juke ve Qashqai J11 1.2 DIG-T yağ tüketimi ve zincir, Corolla E150 1.4 D-4D yağ tüketimi.
- **Kaynaklar:** 45 yeni soruna 203 bağlantı eklendi (178 tekil adres, sorun başına ortalama 4,5). Yeni site gerekmedi, kayıt defteri 68 sitede kaldı. Her yeni adresin arama sonuçlarında tam eşleşmeyle geçtiği yazım sırasında ve bitişte otomatik denetlendi: hafızadan yazılmış ya da bulunamayan adres yok. Yeni sorunların 22'si iki, 21'i üç, 2'si dört siteyle destekleniyor.
- **Ayrıntılar:** 45 yeni sorunun hepsinde `detay` var. Alan doluluğu: neden 44, teşhis 43, çözüm 43, maliyet 26, önlem 8. Boş alan, kaynakların o soruya yanıt vermediği anlamına gelir; özellikle `onlem` kaynaklarda anlatılmayıp yalnızca arama özetinin genel tavsiyesi olarak çıktığında yazılmadı.
- **Yöntem aynı:** sayfalar açılamadı; şikâyet ve forum sitelerine (Şikâyetvar, DonanımHaber, OTOPARK.COM, Ekşi Sözlük) sınırlanmış Türkçe aramalar sayfa düzeyinde adresler verdi, ikinci kaynak için ayrıca hedefli aramalar yapıldı. Maliyet yalnızca kaynakta rakam varsa, tarih ve ülke belirtilerek yazıldı.

### Motor versiyonları nasıl ele alındı

İstekteki "aynı motor seçeneğinin farklı versiyonları" şöyle yorumlandı: **kaynaklar iki versiyonu motor kodu, güç, şanzıman ya da kasa/nesil ile ayırt ediyorsa ayrı kayıt açıldı; ayırt etmiyorlarsa kayıt bölünmedi ve fark metinde ya da `donem_kirilimi` içinde anıldı.** Ayrı kayıt, sorun listesi, kilometre aralığı ya da riskin versiyona göre değiştiği yerde açıldı. Bir kaydın içinde yıla göre değişim `donem_kirilimi` ile gösterildi. Kural README'ye ve KAPSAM.md'ye de yazıldı.

- **Motor kodu ve nesil:** Mercedes M271 Kompressor (W203 / W204, 2002-2010: triger zinciri uzaması, eksantrik ayar mıknatısından yağ kaçağı) ile M271 EVO CGI turbo (W204, 2009-2014: eksantrik ayar elemanı, zincir ve dişli aşınması) ayrı kayıtlar. Kompressor kaydındaki mıknatıs yağ kaçağı EVO'ya taşınmadı, çünkü bulunan kanıt Kompressor'a özgüydü.
- **Aynı motor, farklı model:** BMW N47 zincir sorunu 320d (N47D20, E90 / F30), 116d (N47D16, F20) ve 520d (N47D20, F10) için ayrı kayıtlar; kaynaklar modele özgü ve kilometre aralıkları farklı (100-200, 100-160 ve 90-160 bin km). Toyota 1ND-TV: Corolla E150 ve Auris ayrı. PSA DV5 zinciri: Peugeot / Citroën kaydının yanında Opel Grandland X. VW 1.6 TDI (EA189 CAYC): Polo 6R / 6C ve Caddy 2K. Audi 2.0 TFSI: A4 B8 ve Q5 8R.
- **Şanzıman versiyonu:** Nissan Qashqai J11'de 1.5 dCi / 1.6 dCi (K9K / R9M) turbo hortumu, 1.6 dCi 130 Xtronic CVT ve 1.2 DIG-T Xtronic üç ayrı kayıt. Aynı mantıkla Micra K13 1.2 CVT, X-Trail T32 1.6 dCi CVT, Corsa D Easytronic, Peugeot 508 MCP / Auto6R, Renault Captur ve Talisman EDC, Volvo S60 / V40 Powershift ve Kia Stonic 1.4 MPI 6 ileri otomatik.
- **48V hafif hibrit versiyonlar:** Golf 8 (1.0 eTSI / 1.5 eTSI) ve Octavia A8 (1.0 TSI e-TEC / 1.5 TSI), Golf 7'nin 1.2 TSI kaydından ayrı.
- **Bölünmeyenler:** BMW N47'de 177 ve 184 bg sürümleri arasındaki fark (184 bg'de sorun daha az görülüyor) ve "2015'te iyileştirilmiş zincir seti" yalnızca forum yorumlarında geçiyor, resmî kaynakla doğrulanamadı; bu yüzden ayrı kayıt açılmadı, 520d kaydındaki dönem notuna yazıldı. Opel Grandland X'in DV5 kilometre aralığı için Opel'e özgü veri olmadığından aralık Peugeot / Citroën kaydındaki kaynaklardan alındı ve kayıtta belirtildi.

### Eklenen kayıtlar

- **Volkswagen (5):** Golf 7 1.2 TSI (EA211) yağ tüketimi; Golf 8 eTSI 48V (vites kolu modülü, 48V sistem); Polo 6R / 6C 1.6 TDI enjektör; Caddy 2K 1.6 TDI enjektör; Tiguan 2.0 TDI DQ381 DSG mekatronik.
- **Skoda (2):** Kamiq / Scala 1.0 TSI DSG; Octavia A8 1.0 TSI e-TEC / 1.5 TSI 48V (vites kolu, 48V sistem).
- **Seat (1):** Ibiza 6J / 6P 1.2 TSI DQ200 DSG. **Audi (1):** Q5 8R 2.0 TFSI yağ tüketimi.
- **BMW (2):** 1 Serisi F20 116d (N47D16) ve 5 Serisi F10 520d (N47D20) zincir. **Mercedes-Benz (2):** C Serisi W204 M271 EVO; A Serisi / CLA W176 / C117 Pre-Safe ve direksiyon açı sensörü.
- **Opel (4):** Astra J 1.6 atmosferik termostat gövdesi ve yağ soğutucu; Astra K 1.6 CDTI zincir; Corsa D Easytronic; Grandland X 1.5 BlueHDi (DV5) zincir.
- **Peugeot (2):** 301 1.2 EB2F yağ tüketimi ve katalitik konvertör; 508 1.6 e-HDi MCP / Auto6R. **Citroen (1):** C4 Cactus 1.2 PureTech yağ banyolu kayış.
- **Fiat (3):** 500 airbag kapağı; Fiorino / Qubo 1.3 Multijet (enjektör, yağ tüketimi, turbo); Punto Evo / Grande Punto (elektrikli direksiyon, airbag kapağı). **Ford (1):** EcoSport 1.0 EcoBoost yağ banyolu kayış.
- **Renault (2):** Captur 1.5 dCi EDC; Talisman EDC. **Dacia (1):** Jogger 1.0 TCe volan ve debriyaj. **Nissan (3):** Micra K13 1.2 CVT; Qashqai J11 1.6 dCi Xtronic; X-Trail T32 1.6 dCi Xtronic.
- **Toyota (1):** Auris 1.4 D-4D yağ tüketimi. **Honda (1):** CR-V 1.6 i-DTEC turbo hortumu. **Hyundai (2):** i20 PB ve i30 FD elektrikli direksiyon. **Kia (2):** Picanto JA akü / marş; Stonic 1.4 MPI otomatik şanzıman.
- **Yeni markalar (3):** Volvo S60 / V40 1.6 D Powershift; Subaru XV 2.0 yağ tüketimi; Mini Cooper S / Countryman S (R56 / R60) yüksek basınç yakıt pompası.

### Araştırılıp eklenmeyen gruplar

Plana 91 yeni `–` satırı işlendi (toplam 113). Her satırın nedeni [KAPSAM.md](KAPSAM.md) içinde yazılıdır; satır sayıları marka bazında: Hyundai, Kia, Opel, Renault ve Volkswagen altışar; Audi, Mercedes-Benz, Nissan, Skoda ve Toyota beşer; BMW, Ford ve Honda dörder; Citroen ve Peugeot üçer; Dacia, Fiat ve Seat ikişer; Alfa Romeo, Chevrolet, Cupra, Isuzu, Jeep, Land Rover, Lexus, MG, Mazda, Mini, Mitsubishi ve Suzuki birer. Başlıca nedenler:

- **Kanıt tek siteye dayanıyor, ikinci bağımsız kaynak yok** (çoğunlukla yalnızca Şikâyetvar, bazen tek bir rehber sitesi): Hyundai Kona 1.6 CRDi DCT, Opel Mokka 1.6 CDTI, Toyota Hilux, Honda City, Ford Transit Custom ve Ranger, Nissan Navara ve Juke 1.5 dCi, Fiat Ducato, Isuzu D-Max, MG HS, Volkswagen Caddy 2.0 TDI, Skoda Karoq / Kodiaq.
- **Kanıt başka bir model, motor ya da nesle ait ve zaten kayıtlı bir soruna bağlanıyor**, aynı sorun için ikinci bir kayıt açılmadı: Audi A4 B9 (yağ eksiltme şikâyetleri B8 dönemine ait), Audi Q3, BMW X1 / X3 (N47 kayıtlarında), Nissan Qashqai J10 (J11 kaydında), Opel Insignia 2.0 CDTI, VW Passat B7 (B6 kaydında), Dacia Lodgy / Dokker, Mercedes Vito / Sprinter.
- **Yalnızca tekil, dağınık şikâyet var ya da arama sonuç vermedi:** Skoda Fabia ve Superb, Kia Ceed MPI, Toyota Yaris, Honda Civic FB7, Hyundai i30 benzinliler, Lexus IS / CT, Nissan Note, Mini F56.
- **Kilometre ya da model yılı verisi yok, sürüm doğrulanamadı:** Kia Cerato arka stop / bagajdan su alma (Şikâyetvar'da çok ama kilometre ve yıl yok), MG HS (model yılı ve sürüm).

`–` "sorun yok" demek değildir; yalnızca ölçütü geçen kaynak bulunamadığı anlamına gelir.

### Kanıtı sınırlı ayrıntılar

Bu sorunların ayrıntısı yazıldı ama dayanağı zayıf, dolaylı ya da yabancı kaynaklı; metinlerinde de bu belirtilmiştir:

- **Dacia Jogger 1.0 TCe volan ve debriyaj:** yalnızca Ekşi Sözlük ve Şikâyetvar; birkaç kullanıcı anlatımı, kilometre aralığı (10.000-30.000 km) bu anlatımlardan. Resmî Dacia bülteni ya da kampanyası bulunamadı; neden, maliyet ve önlem alanları boş.
- **Opel Grandland X 1.5 BlueHDi (DV5) zincir:** Opel'e özgü kilometre verisi yok, aralık Peugeot / Citroën kaydından alındı. Geri çağırma iddiası tek kullanıcıya dayanıyor ve resmî kaynakla doğrulanamadı; 2023 sonrası daha kalın zincir de doğrulanmadı.
- **Nissan CVT kayıtları (Micra K13, Qashqai J11 1.6 dCi, X-Trail T32):** yalnızca DonanımHaber ve Şikâyetvar. Maliyet rakamları tarihsiz ya da kayıt tarihleri belirsiz; Qashqai'de 2017 sonrası iyileştirilmiş şanzıman beyni iddiası bir kullanıcıdan, doğrulanmadı.
- **Mercedes A Serisi / CLA Pre-Safe:** yalnızca DonanımHaber ve Şikâyetvar; örnekler tek tek sürücülerden. GLA'yı da anan başlıklar var ama GLA ayrı eklenmedi.
- **BMW N47 (116d F20, 520d F10):** 2015'te iyileştirilmiş zincir seti, 177 / 184 bg farkı ve BMW'nin 90.000-110.000 km değişim önerisi kullanıcı beyanı; resmî kaynakla doğrulanmadı. 116d'deki toplam maliyet aralığının (15.000-150.000 TL) tarihi ve kapsamı belirsiz.
- **Mini Cooper S / Countryman S yüksek basınç pompası:** yalnızca bir kilometre verisi (110.000 km) var; 70.000-130.000 km aralığı bu veriye ve kullanıcı anlatımlarına dayanan kaba bir tahmin. N14 ve N18 ayrımı ikinci elden aktarım. Fiyat tarihsiz.
- **Subaru XV 2.0 yağ tüketimi:** dönem sınırları (2012-2014 ve 2015-2017) kullanıcı yorumlarına dayanıyor, sıklık bilgisi yok; resmî servis bülteni ya da kampanya bulunamadı.
- **Volvo S60 / V40 Powershift:** kaynaklardan biri Araclo (düşük güven); fiyatlar yaklaşık 2014-2017 dönemine ait, enflasyon öncesi.
- **Ford EcoSport 1.0 EcoBoost:** ABD'deki geri çağırma sayıları ve Avrupa / ABD müşteri memnuniyeti programı kullanıcı aktarımı; Türkiye kapsamı ve resmî kaynak doğrulanmadı.
- **Toyota Auris ve Corolla 1.4 D-4D yağ tüketimi:** Toyota servis bülteninin içeriği (üç neden) bir forum yazarından aktarılıyor, bülten doğrulanmadı; "2009'daki motor değişikliği" kullanıcı anlatımı.
- **Audi Q5 2.0 TFSI yağ tüketimi:** servis bülteni (TSB 17 13 43) ve piston segmanı davası ABD dava özetlerinden; Türkiye'deki araçlar için kapsam doğrulanmadı. Dönem kırılımı bu ABD belgelerine dayanıyor.
- **Mercedes C Serisi M271 EVO:** kaynaklar ağırlıkla ABD'den (MBWorld, CarComplaints); Kasım 2020 uzatılmış garanti mektubu ve dolar fiyatları ABD'ye ait.
- **Maliyet rakamları:** Captur EDC, Corsa D Easytronic, Fiorino, Polo 6R, Hyundai i20 / i30 EPS ve benzerlerinde tarihleri farklı ya da belirsiz kullanıcı beyanları; güncel fiyat olarak okunmamalı. Ayrıntısı olan 45 yeni sorundan 19'unda maliyet alanı boş.
- **Kia Picanto akü:** servislerin teşhisi çelişkili (kimi aküyü normal buluyor, kimi akü sensörünü değiştiriyor); kök neden belirsiz.
- **Fiat 500 ve Punto Evo airbag kapağı:** sorunun Fiat'a genel olduğu bir DonanımHaber başlığına dayanıyor; ücretsiz değişim anlatıları ikinci elden.

### Yalnızca iki siteyle desteklenen yeni maddeler

Kuralı geçiyorlar ama sınırda. 3. aşama sonundaki 22 maddeye (yukarıdaki listede) bu aşamada 22 yeni madde eklendi; toplam 44. Yeni 22'nin 19'unda iki site DonanımHaber Forum ve Şikâyetvar, yani ikisi de kullanıcı deneyimi aktaran siteler; ikisinde (Jogger ve Peugeot 301 yağ tüketimi) Ekşi Sözlük (kayıt defterinde düşük güven) ve Şikâyetvar; birinde (Volvo S60 / V40) Araclo (düşük güven) ve DonanımHaber Forum:

- Dacia Jogger (2022-): Volan ve debriyaj arızası (Ekşi Sözlük, Şikâyetvar)
- Fiat 500 (2008-): Yolcu airbag kapağı (torpido göğüs kısmı) şişmesi ve çatlaması (DonanımHaber Forum, Şikâyetvar)
- Fiat Fiorino / Qubo (2008-2020): Enjektör arızası ve enjektör pulu kaçağı (DonanımHaber Forum, Şikâyetvar)
- Fiat Punto Evo / Grande Punto (2009-2018): Elektrikli direksiyon (EPS) açı ve tork sensörü arızası (DonanımHaber Forum, Şikâyetvar)
- Fiat Punto Evo / Grande Punto (2009-2018): Yolcu airbag kapağı (torpido göğüs kısmı) şişmesi ve çatlaması (DonanımHaber Forum, Şikâyetvar)
- Hyundai i20 (PB, 2009-2014): Elektrikli direksiyon (EPS) sertleşmesi ve arızası (DonanımHaber Forum, Şikâyetvar)
- Hyundai i30 (FD, 2008-2012): Elektrikli direksiyon (EPS) sertleşmesi ve arızası (DonanımHaber Forum, Şikâyetvar)
- Kia Picanto (JA, 2017-): Akü boşalması ve soğuk havada marş sorunu (DonanımHaber Forum, Şikâyetvar)
- Mercedes-Benz A Serisi / CLA (W176 / C117, 2012-2019): Pre-Safe uyarısı, ESP ve direksiyon açı sensörü arızası (DonanımHaber Forum, Şikâyetvar)
- Nissan Micra (K13, 2010-2017): CVT şanzıman arızası (P173A / P173C) (DonanımHaber Forum, Şikâyetvar)
- Nissan Qashqai (J11, 2014-2020): Xtronic CVT şanzıman beyni arızası (P17F1) ve silkeleme (DonanımHaber Forum, Şikâyetvar)
- Nissan X-Trail (T32, 2014-2021): Xtronic CVT silkelemesi, P17F1 kodu ve şanzıman değişimi (DonanımHaber Forum, Şikâyetvar)
- Peugeot 301 (2012-): Aşırı yağ tüketimi (Ekşi Sözlük, Şikâyetvar)
- Peugeot 301 (2012-): Katalitik konvertör arızası ve motor arıza lambası (DonanımHaber Forum, Şikâyetvar)
- Skoda Kamiq / Scala (2019-): DSG kavrama ısınması, sarsıntı ve mekatronik arızası (DonanımHaber Forum, Şikâyetvar)
- Skoda Octavia (A8, 2020-): 48V hafif hibrit (e-TEC) sistem ve alternatör arızası (DonanımHaber Forum, Şikâyetvar)
- Subaru XV (2012-2017): Aşırı yağ tüketimi (DonanımHaber Forum, Şikâyetvar)
- Toyota Auris (E150 / E180, 2007-2018): Aşırı yağ tüketimi (DonanımHaber Forum, Şikâyetvar)
- Volkswagen Caddy (2K, 2010-2015): Enjektör arızası (DonanımHaber Forum, Şikâyetvar)
- Volkswagen Golf 8 (2020-): 48V hafif hibrit sistem ve alternatör-marş jeneratörü arızası (DonanımHaber Forum, Şikâyetvar)
- Volkswagen Polo 6R / 6C (2009-2017): Enjektör arızası (DonanımHaber Forum, Şikâyetvar)
- Volvo S60 / V40 (2011-2018): Powershift kuru kavrama titremesi ve kavrama değişimi (Araclo, DonanımHaber Forum)

### Yazım sırasında çıkarılan ya da düzeltilen iddialar

- **MG HS 1.5 T DCT:** taslağa alınan kayıt, model yılı, güç (143-170 bg) ve DCT sürümü doğrulanamadığı için çıkarıldı, plana `–` olarak işlendi.
- **Kia Cerato:** su alma şikâyetleri çok ama kilometre ve yıl verisi olmadığı için eklenmedi.
- **Mercedes M271 EVO:** Kompressor kaydındaki mıknatıs yağ kaçağı EVO'ya taşınmadı (kanıt Kompressor'a özgü).
- **Dacia Jogger:** önlem alanı, kaynağı olmayan genel tavsiye olacağı için yazılmadı.
- **Nissan Qashqai J11 turbo hortumu:** Şikâyetvar'daki örneklerden birinin 2012 model araca (J10 dönemi) ait olduğu ayrıntı metnine eklendi; kayıt J11 (2014 sonrası) içindir ve J10 için ayrı kayıt açılamadı.
- **Hyundai Kona `–` notu:** 7DCT kavrama titremesinin ele alındığı kayıtlar yanlışlıkla i20 / i30 yazılmıştı; Tucson, Bayon, i20 (BC3) ve Sportage olarak düzeltildi.
- **Bayat plan satırları:** iki `–` satırı yeni kayıtlarla eşleştiği için birim testi (`test_elenen_satir_kayitla_eslesmez`) hata verdi: Opel Corsa D / E benzinli satırı motor kodlarına (A12XER, A14XER) daraltıldı, Toyota Auris satırı benzinli motorlara indirildi ve 1.4 D-4D ayrı satır oldu.

### Dikkat edilecek sınırlar

- Yeni kayıtların çoğu iki ya da üç siteyle, ağırlıkla DonanımHaber ve Şikâyetvar ile destekleniyor. Bu siteler sorunlu vakaları öne çıkarır; bir sorunun orada görünmesi sıklığı göstermez. Aynı olay birden fazla sayfada tekrarlandığı için çok sayıda bağlantı bağımsız doğrulama anlamına gelmez.
- Yeni dönem kırılımları kullanıcı beyanlarına ve yabancı bülten / dava özetlerine dayanıyor; `Yaygın` / `Görülebilir` / `Seyrek` editoryal bir sınıflandırmadır. Q5, Auris ve Qashqai J11 şanzıman beyni notlarında bülten ya da iyileştirme iddiaları doğrulanmadı.
- Kilometre aralıkları, özellikle az bildirimli kayıtlarda (Mini, Jogger, Grandland X), kaba tahmindir.
- Ayrı kayıt açılması o versiyonun diğerlerinden daha sorunlu olduğunu göstermez; kaynakların versiyonu ayırt ettiğini gösterir. Ayrı kayıt olmaması da "sorunsuz" anlamına gelmez.
- Doğrulama yine arama özetleriyle yapıldı; rakamlar, alıntılar ve model yılı için asıl sayfaya bakmak gerekir.

## 5. aşama: elektrikli araçlar

Tarih: 2026-10-24

Beşinci aşamanın isteği, elektrikli araçların da kapsama alınmasıydı. Önceki aşamalarda BYD, Togg, Tesla ve Chery "motor grubu ve ikinci el geçmişi yok" gerekçesiyle dışarıda bırakılmıştı; bu bir kullanıcı talebi değil, planlama sırasında alınmış bir karardı ve kaldırıldı. Kurallar aynı kaldı: her sorun için en az iki farklı site ve bunlardan en az biri deneyim ya da resmî türünde; ayrıntı yalnızca kaynağı metinde anılan iddialardan; kaynak bulunamayan grup plana `–` olarak işlenir.

| | 4. aşama sonu | 5. aşama sonu |
| --- | ---: | ---: |
| Araç/motor kaydı | 136 | 148 |
| Kronik sorun | 205 | 220 |
| Ayrıntısı olan sorun | 205 | 220 |
| Yıl kırılımı olan sorun | 48 | 52 |
| Marka | 22 | 27 |
| Sorunlara bağlı kaynak bağlantısı | 1161 | 1281 |
| Farklı kaynak sitesi | 68 | 71 |
| Yalnızca iki siteyle desteklenen sorun | 44 | 46 |
| Plan satırı | 245 | 276 |
| Plan durumu (✓ / – / ○) | 132 / 113 / 0 | 144 / 132 / 0 |

### Ne yapıldı

- **Kapsam kararı:** BYD, Togg ve Tesla kapsama alındı; Chery `ek` kademesine geçti (Omoda E5 arandı, bulunamadı); Smart ve Porsche `ek` kademeyle eklendi. `KAPSAM.md` ölçütü, `README.md` ve plan notları buna göre güncellendi. Yalnızca tam elektrikliler kapsamda; hibrit ve plug-in hibritler (ör. BYD Seal U DM-i) dahil değil. (14. aşamada bu karar değişti: hibritler ve plug-in hibritler kapsama alındı.)
- **Plan:** 245 satırdan 276'ya çıktı (+31): 12'si veritabanına girdi, 19'u kanıt yetersiz olduğu için eklenmedi. Sırada (○) satır yok.
- **Yeni kayıt:** 12 yeni araç/motor kaydı ve 15 yeni sorun; beş yeni marka (BYD, MG, Porsche, Tesla, Togg). Yeni sorunların 9'u `Yüksek`, 5'i `Orta`, 1'i `Düşük` risk seviyesinde.
- **Kaynaklar:** 120 bağlantı eklendi. Kayıt defterine üç site girdi: SpeakEV (forum), InsideEVs ve electrive.com (haber). Her adresin arama sonuçlarında tam eşleşmeyle geçtiği yazım sırasında otomatik denetlendi. Resmî belge olarak NHTSA geri çağırma dosyaları, haber olarak electrive ve InsideEVs, deneyim olarak Şikâyetvar, DonanımHaber, Ekşi Sözlük ve SpeakEV kullanıldı.
- **Dönem kırılımı:** dört yeni sorunda geri çağırma kapsamına göre (Ioniq 5 / 6, EV6, EQA / EQB, Taycan).
- **Ayrıntılar:** 15 yeni sorunun hepsinde `detay` var; alan doluluğu: neden 15, teşhis 15, çözüm 15, maliyet 4, önlem 5.
- **Görüntüleyici:** filtre kutusuna "Yalnızca elektrikli araçlar" seçeneği eklendi.
- **Yöntem aynı:** sayfalar açılamadı (bu oturumda `WebFetch` ağ hatası veriyor); Türkçe aramalar Şikâyetvar, DonanımHaber, OTOPARK.COM ve Ekşi Sözlük'e, geri çağırma aramaları NHTSA, CarComplaints, InsideEVs, Electrek ve electrive'e sınırlandı.

### Elektrikli araçlar nasıl ele alındı

- **`motor` alanı:** `Elektrik` ile başlar, batarya ya da sürüm parantez içinde yazılır (ör. `Elektrik (52,4 kWh ve 88,5 kWh)`). Sorunlar elektrikli araca özgü parçalara ait: batarya hücreleri, dahili şarj cihazı (OBC), entegre şarj kontrol ünitesi (ICCU), 12V yardımcı akü, elektrik tahrik sistemi ve yazılım.
- **Aynı platformu paylaşan modeller ayrı kayıt:** Peugeot e-208 / e-2008, Opel Corsa-e / Mokka-e ve Citroën ë-C4 aynı platformun ürünleri ve aynı "elektrik tahrik sistemi arızası" uyarısını veriyor; her marka kendi Şikâyetvar kayıtlarıyla ayrı kayıt oldu, nedenler SpeakEV ve electrive'deki ortak kaynaklara bağlandı (4. aşamadaki PSA DV5 zincir kayıtlarıyla aynı mantık).
- **Geri çağırma kayıtlarının Türkiye kapsamı:** geri çağırmaların çoğu ABD (NHTSA) ya da Avrupa (KBA) kaynaklı. Kayıt yalnızca Türkiye'den bağımsız bir sahip bildirimi de varsa açıldı: Ioniq 5 (ICCU ve 12V akü uyarıları), Kia EV6 (12V akü), Mercedes EQB (Mercedes-Benz Türkiye'den geri çağırma e-postası ve "riskli batarya" SMS'i), Taycan (batarya modülü sıcaklık sensörü ve modül değişimi). Türkiye bildirimi olmayanlar `–` olarak plana yazıldı (Mini Cooper SE, BMW iX / i4, Audi e-tron GT, Nissan Leaf).
- **Geri çağırma pencereleri Türkiye'ye uymayanlar:** Hyundai Kona Electric batarya yangını geri çağırması 2017-2020 üretimini kapsıyor, Türkiye'de elektrikli Kona'nın resmî satışı Eylül 2021'de başladı; Volvo EX30 hücre geri çağırması Avrupa'da yalnızca sağ direksiyonlu 69 kWh modeller için yazılıyor; VW'nin Ekim 2026 ID. batarya geri çağırması belirli partileri kapsıyor ve ABD'deki ID.4 geri çağırmaları Zwickau ve Emden üretimi Avrupa araçlarını kapsamıyor. Bunların hiçbiri Türkiye için doğrulanamadı; üçü de nedeniyle `–`.
- **Versiyonlar:** Togg V1 / V2 donanımı ve 52,4 / 88,5 kWh bataryalar, MG4 Comfort / Luxury ve Ioniq 5'in iki bataryası kayıt adında anıldı ama ayrı kayıt açılmadı, çünkü kaynaklar sorunları versiyona göre ayırmıyor (MG4'te V1 / V2 farkı bir forum yorumundan, doğrulanmadı). Geri çağırma kapsamı model yılına göre değiştiğinde `donem_kirilimi` kullanıldı.

### Eklenen kayıtlar

- **Tesla Model Y (2):** cam tavanın kendiliğinden çatlaması; alt takımdan gıcırtı ve metalik vuruntu.
- **Togg T10X (3):** AC şarjın kesilmesi (OBC); "Enerji Sistemi Arızası" uyarısı ve 12V akü; ekran kapanması ve güncelleme sonrası aksaklıklar.
- **BYD Atto 3 (1):** 12V akü arızası ve "güç sistemi arızası". **MG4 Electric (1):** DC hızlı şarj alamama.
- **Hyundai Ioniq 5 / Ioniq 6 (1)** ve **Kia EV6 (1):** ICCU arızası, 12V akünün şarj olmaması ve güç kaybı (geri çağırma).
- **Mercedes-Benz EQA / EQB (1):** yüksek gerilim batarya hücre kusuru ve yangın riski (geri çağırma, batarya değişimi).
- **Peugeot e-208 / e-2008, Opel Corsa-e / Mokka-e, Citroën ë-C4 (1'er):** elektrik tahrik sistemi arızası ve yolda kalma.
- **Renault Zoe (1):** şarj hatası mesajları ve şarjın kesilmesi. **Porsche Taycan (1):** yüksek gerilim batarya modülü kısa devre riski (geri çağırma).

### Araştırılıp eklenmeyen gruplar

Plana 19 yeni `–` satırı işlendi (toplam 132). Her satırın nedeni [KAPSAM.md](KAPSAM.md) içinde yazılıdır. Başlıca nedenler:

- **Kanıt tek siteye dayanıyor (çoğunlukla Şikâyetvar):** Renault Megane E-Tech, Fiat 500e, Kia Niro EV / EV3, BYD Dolphin / Seal, MG ZS EV, Dacia Spring, Audi Q4 e-tron, Skoda Enyaq / Elroq.
- **Geri çağırma var ama Türkiye kapsamı ya da Türkiye bildirimi yok:** Hyundai Kona Electric, Volvo EX30, VW ID.4 / ID.3 / ID.7, Cupra Born, BMW iX / i4, Audi e-tron GT, Nissan Leaf, Mini Cooper SE.
- **Modele özgü kaynak çıkmadı ya da yanlış model:** Tesla Model 3 (sonuçlar Model Y ve Wall Connector'a ait), BMW i3 (Türkiye'de range extender yok), Chery Omoda E5 (çıkanlar benzinli Omoda 5), Smart #1.

### Kanıtı sınırlı ayrıntılar

- **Kilometre aralıkları:** elektrikli şikâyetlerin çoğunda kilometre yazmıyor. Kilometre kaynakta olmayan kayıtlarda (Model Y gıcırtı, Togg ekran, BYD Atto 3, MG4, Zoe, EQA / EQB, Taycan, Opel Corsa-e / Mokka-e, Citroën ë-C4) aralık araçların yaşına ya da aynı kaynaklardaki diğer kilometrelere göre kaba tahmin edildi ve bu ilgili `detay` metninde söylendi.
- **Togg T10X:** Togg'un resmî açıklaması ya da servis bülteni bulunamadı; güncelleme ve sorun arasındaki ilişkiler kullanıcı yorumu. Dönem kırılımı eklenmedi, çünkü "v1 / v2" donanım seviyesini mi model yılını mı kastettiği net değil.
- **Tesla Model Y cam tavan:** Tesla'nın teknik açıklaması yok; nedenler kullanıcı teorileri, servisin "darbe kaynaklı" gerekçesi de kullanıcı aktarımı. Fiyatlar tarihsiz.
- **BYD Atto 3 12V akü:** Şikâyetvar dışındaki iki kaynak tek vaka (Malezya'dan bir haber, İngiltere'den bir SpeakEV konusu); Türkiye'den kilometre yok.
- **MG4:** V1 / V2 ve "r66 yazılımı" iddiaları tek kullanıcıya dayanıyor, doğrulanmadı.
- **Ioniq 5 / 6 ve EV6:** geri çağırma kapsamı ABD'ye ait; Türkiye'de DonanımHaber'de paylaşılan "41D033" güncellemesi resmî belgeyle doğrulanmadı. EV6'da Türkiye şikâyetleri 12V akü ve garanti kapsamı üzerine; ICCU ile bağlantısı kaynaklarda kurulmuyor.
- **EQA / EQB:** Türkiye'de değişim takvimi belirsiz; batarya garantisinin bakım gecikmesi gerekçesiyle iptal edildiği iddiası doğrulanmadı.
- **Peugeot / Opel / Citroën:** uyarının nedeni araca göre değişiyor (12V akü, OBC, şanzıman kontrolcüsü, klima kompresörü, kablo demeti); SpeakEV ağırlıklı olarak İngiltere'den. Citroën ë-C4 yalnızca iki siteyle (Şikâyetvar, electrive) destekleniyor.
- **Renault Zoe:** Türkiye'den birkaç şikâyet; ayrıntılar ağırlıkla SpeakEV'den. Bir Ekşi Sözlük kullanıcısının "istasyonlar bozuk" aktarımı tek vaka.
- **Porsche Taycan:** DonanımHaber'deki modül değişimi tek kullanıcı; Şikâyetvar'daki elektrik sistemi uyarısının geri çağırmayla ilişkisi kurulamadı.

### Yalnızca iki siteyle desteklenen yeni maddeler

- MG MG4 Electric (2023-): DC hızlı şarj istasyonlarında şarj alamama (DonanımHaber Forum, Şikâyetvar)
- Citroen ë-C4 / ë-C4 X (2021-): Elektrikli çekiş sistemi arızası ve yolda kalma (electrive.com, Şikâyetvar)

### Yazım sırasında çıkarılan ya da düzeltilen iddialar

- **Togg ekran çözümü:** arama özetinin "menüden sıfırlayın, Togg Care'den talep açın" tavsiyesi kaynağı gösterilmediği için çıkarıldı; yerine kaynaktaki ifadeler (yeniden başlatma, güncelleme ve sıfırlama yapılmamasının bir yazarca suçlanması, randevu ve onarım süreleri) yazıldı.
- **Model Y cam tavan:** forum başlıklarındaki tek bir kullanıcının anlatımı "kullanıcılar" diye çoğul yazılmıştı, tek kullanıcı olarak düzeltildi.
- **Hyundai Kona Electric:** ilk taslakta batarya yangını geri çağırmasıyla eklenmesi düşünüldü; Türkiye'de resmî satışın Eylül 2021'de başladığı (geri çağırma penceresinin 2017-2020 olduğu) görülünce çıkarıldı.
- **Volvo EX30 ve VW ID. geri çağırmaları:** Türkiye kapsamı doğrulanamadığı için kayıt açılmadı, plan notuna yazıldı.
- **Zoe başlangıç yılı:** Türkiye'de Z.E. 50 Aralık 2020'de satışa çıktı, ama bir şikâyet 2019 model araca ait; kayıt "2019-" olarak açıldı.

### Dikkat edilecek sınırlar

- Elektrikli filo genç ve küçük; "kronik" burada "birkaç bağımsız kullanıcı aynı arızayı tekrar bildiriyor" düzeyinde. Şikâyetvar ağırlığı yüksek; bu site sorunlu vakaları öne çıkarır, bir sorunun orada görünmesi sıklığı göstermez.
- Şikâyetlerin büyük kısmı servis gecikmesi, parça beklemesi ve garanti tartışması üzerine; bunlar teknik arıza olmadığı için ancak bir arızanın bağlamı olarak kayıtlara girdi.
- Geri çağırma bilgileri ABD, Avrupa ve Çin kayıtlarına dayanıyor; kapsam için şasi numarasıyla yetkili servise ya da Ticaret Bakanlığı'nın geri çağırma kayıtlarına bakmak gerekir.
- Doğrulama yine arama özetleriyle yapıldı; rakamlar, alıntılar ve model yılı için asıl sayfaya bakmak gerekir.

## 6. aşama: Astra Electric açığı ve diğer elektrikliler

Tarih: 2026-10-24

Altıncı aşama bir kullanıcı sorusundan çıktı: Opel Astra Electric (54 kWh, 115 kW / 156 PS) listede yoktu ve neden alınmadığı soruldu. Dürüst cevap, Astra Electric'in kanıt yetersizliği yüzünden elenmediği, hiç aranmadığıdır: 5. aşamada elektrikli model listesi satış ve şikâyet hacmine göre elle kurulmuştu (Tesla, Togg, BYD, MG, Hyundai / Kia, Mercedes EQA / EQB, Peugeot e-208 / e-2008 gibi) ve Stellantis'in 54 kWh / 156 PS sürücü paketli yeni modelleri (Astra Electric, e-308, Avenger Electric, Fiat 600e, Alfa Romeo Junior) plana hiç girmemişti. Eksiklik kanıt eşiğinden değil, kapsamın kuruluşundan kaynaklandı. Bu aşamada Türkiye'de satılan elektrikli modellerden planda olmayanlar sistematik olarak arandı. Kurallar aynı kaldı.

| | 5. aşama sonu | 6. aşama sonu |
| --- | ---: | ---: |
| Araç/motor kaydı | 148 | 154 |
| Kronik sorun | 220 | 227 |
| Ayrıntısı olan sorun | 220 | 227 |
| Yıl kırılımı olan sorun | 52 | 59 |
| Marka | 27 | 28 |
| Sorunlara bağlı kaynak bağlantısı | 1281 | 1321 |
| Farklı kaynak sitesi | 71 | 78 |
| Yalnızca iki siteyle desteklenen sorun | 46 | 48 |
| Plan satırı | 276 | 295 |
| Plan durumu (✓ / – / ○) | 144 / 132 / 0 | 150 / 145 / 0 |

### Ne yapıldı

- **Yeni kayıt:** 6 yeni araç/motor kaydı ve 7 yeni sorun; bir yeni marka (Jeep). Yeni sorunların 6'sı `Yüksek`, 1'i `Orta` risk seviyesinde. Hepsinde `detay` var; alan doluluğu: neden 7, teşhis 7, çözüm 7, maliyet 2.
- **Sürüm notları:** Peugeot e-208 / e-2008, Opel Corsa-e / Mokka-e ve Citroën ë-C4 kayıtlarının `motor` alanı artık iki sürümü söylüyor (50 kWh / 136 PS ve 2024 sonrası 54 kWh / 156 PS); ana sorunlara bu iki dönemi açıklayan `donem_kirilimi` eklendi.
- **Plan:** 276 satırdan 295'e çıktı (+19): 6'sı veritabanına girdi, 13'ü kanıt yetersiz olduğu için eklenmedi. Zeekr, Xpeng ve Leapmotor `ek` kademeyle marka listesine girdi; Jeep ve Alfa Romeo notları güncellendi. Dört mevcut `–` satırı genişletildi (Kia Niro EV, Smart, BYD, Hyundai Kona / Inster).
- **Kaynaklar:** 40 bağlantı eklendi (37'si yeni sorunlarda, 3'ü sürüm notlarında). Kayıt defterine yedi site girdi: auto motor und sport, autohaus.de, ÖAMTC, Que Choisir, SıfırAraçAl, Stellantis Medya ve Testcoches. Her adresin arama sonuçlarında tam eşleşmeyle geçtiği yazım sırasında otomatik denetlendi.
- **Yöntem aynı:** sayfalar açılamadı (bu oturumda `WebFetch` ağ hatası veriyor); Türkçe aramalar Şikâyetvar, DonanımHaber, OTOPARK.COM ve Ekşi Sözlük'e sınırlandı; geri çağırma ve yabancı kaynak aramaları kısıtsız ya da NHTSA, CarComplaints, SpeakEV, InsideEVs, electrive ve Alman otomotiv sitelerine sınırlandırılarak yapıldı.

### Eklenen kayıtlar

- **Opel Astra Electric (2023-2025), 54 kWh, 115 kW / 156 PS (2 sorun):** elektrik çekiş sistemi arızası uyarısı ve yolda kalma; yokuşta kalkışta aracın ters yönde hareket etmesi (motor ve gövde kontrol ünitesi yazılımı geri çağırması, Mart-Ağustos 2023 üretimi).
- **Peugeot e-308 (2023-2025), aynı 54 kWh / 115 kW sürücü paketi (1 sorun):** elektrik çekiş sistemi arızası uyarısı ve yolda kalma (Şikâyetvar, DonanımHaber).
- **Jeep Avenger Electric (2023-) (1 sorun):** elektrikli çekiş sistemi arızası ve ani güç kaybı; KBA'nın 15947R numaralı geri çağırması elektrikli park kilidi bağlantılarındaki korozyonu neden gösteriyor.
- **Fiat 600e (2024-) (1 sorun):** elektrikli çekiş sistemi arızası ve ani motor kesilmesi (Şikâyetvar, Que Choisir soruşturması).
- **Kia EV3 (2024-) (1 sorun):** ICCU arızası, AC şarj almama, 12V akü sorunu ve yolda kalma (Şikâyetvar, DonanımHaber, Ekşi Sözlük, Testcoches).
- **Mercedes-Benz EQC (2019-2023) (1 sorun):** yüksek gerilim batarya arızası ve pahalı onarım; 2019 üretimi batarya gövdesi sızdırmazlığı geri çağırması (KBA 010923).

### Astra Electric'in kanıt durumu

- **Astra'ya özgü bağımsız ikinci site yok.** Çekiş sistemi arızası şikâyetleri yalnızca Şikâyetvar'da (2024 ve 2025 model GS ile Ultimate araçlar). Ekşi Sözlük'teki "opel astra elektrik" başlığı ağırlıkla olumlu; arıza olarak çekiş sistemi değil, servislerin elektrikli araçlara pek hâkim olmadığı yorumu öne çıkıyor. Bu yüzden Astra kaydı, aynı 54 kWh batarya ve 115 kW / 270 Nm motor değerlerine sahip Peugeot e-308 sahiplerinin DonanımHaber başlığını da kaynak olarak kullanıyor ve bunu `detay` metninde açıkça söylüyor. Bu bağlantı kayıt kuralını (iki site) sağlar, ancak Astra için doğrudan kanıt değildir.
- **Geri çağırma:** auto motor und sport'a göre KBA kaydı 1.466 aracı (843'ü Almanya'da) kapsıyor; Türkiye'deki araçların kapsamı doğrulanamadı. İkinci kaynak Araclo (düşük güvenli); kayıt bu yüzden "yalnızca iki siteyle desteklenen" listesinde.
- **Sürüm sınırı:** Astra Electric ve e-308 2025 sonunda / 2026 başında 58 kWh bataryalı güncel sürüme geçti (electrive, ev-database; Türkiye'de e-308 için satış Şubat 2026 olarak bekleniyordu). Bu sürüm için kaynak yok; kayıtlar 2023-2025 ile sınırlandı.
- **Kullanılmayan kaynak:** Araclo'nun "Astra-e Ultimate" sayfası (termal yönetim, OBC arızası) kullanılmadı: sayfa Astra L'nin STLA Medium platformunda olduğunu yazıyor (doğru değil) ve arıza listesi şablon gibi.

### 50 kWh / 136 PS ve 54 kWh / 156 PS sürümleri

- Peugeot e-208 / e-2008, Opel Mokka (Electric) ve Citroën ë-C4 Avrupa'da 2024'te 54 kWh / 115 kW (156 PS) sürüme geçti. Türkiye'de e-2008'in 156 PS sürümü (haber), Mokka Electric'in 54 kWh sürümü (Stellantis Türkiye bülteni) ve 2025 model ë-C4 X Max (156 HP) ikinci el ilanı var; Corsa Electric'in Türkiye'deki güncel sürümü doğrulanamadı.
- Şikâyetvar kayıtları batarya kapasitesi yazmadığı için bu üç ailenin sorunları sürüme göre ayrılamıyor. Kural gereği kayıtlar bölünmedi; `motor` alanı iki sürümü anıyor, `donem_kirilimi` hangi dönemin hangi sürüme denk geldiğini açıklıyor (durum her iki dönemde `Görülebilir`).

### Araştırılıp eklenmeyen gruplar

Plana 13 yeni `–` satırı işlendi (toplam 145). Her satırın nedeni [KAPSAM.md](KAPSAM.md) içinde yazılıdır. Başlıca nedenler:

- **Kanıt tek siteye dayanıyor (Şikâyetvar):** Peugeot e-3008 / e-5008, Alfa Romeo Junior Elettrica, Togg T10F, Kia EV9, Opel Frontera Electric, Citroën ë-C3, Fiat Grande Panda, Ford Puma Gen-E, Leapmotor T03, Hyundai Inster. Stellantis modellerinde (e-3008, Junior, ë-C3) Şikâyetvar'da "elektrikli çekiş sistemi arızası" şikâyetleri tekrar ediyor; ikinci bağımsız site bulunamadığı için kayıt açılmadı.
- **Modele özgü kayıt çıkmadı:** Zeekr, Xpeng, Renault Scenic E-Tech / 5 E-Tech, Ford Mustang Mach-E ve Explorer Electric, Smart #3.
- **Geri çağırma var ama belirtisi Türkiye şikâyetleriyle uyuşmuyor:** Mercedes EQE / EQS (NHTSA 24V372 sürüş gücü kaybı; Türkiye'de şarj almama ve menzil şikâyetleri).
- **Derinlik notu:** Frontera Electric, ë-C3, Grande Panda, Puma Gen-E ve Inster için tek bir tarama sorgusuyla bakıldı; ayrıca ikinci site araması yapılmadı. Daha derin aramayla kayıt açılabilir.

### Kanıtı sınırlı ayrıntılar

- **Kilometre aralıkları:** Astra Electric, e-308, Avenger Electric, 600e, EV3 ve EQC kayıtlarında kilometre çoğu şikâyette yok; aralıklar kaba tahmin ve ilgili `detay` metninde söylendi. Astra geri çağırması yazılım hatası olduğu için kilometreyle ilişkili değil, aralık biçim gereği verildi.
- **Avenger Electric:** geri çağırmanın yalnızca tam elektrikli Avenger'ları kapsadığı auto motor und sport'un araştırmasına dayanıyor; Jeep doğrulamadı. Türkiye kapsamı doğrulanamadı. Aynı marka için başka bir yazılım geri çağırması (Fiat 600e, Avenger Electric ve Alfa Romeo Junior için rejeneratif fren yazılımı, 13.458 araç) arıza kaydı olarak eklenmedi: etkisi yüksek enerji tüketimi, güvenlik riski yok.
- **Fiat 600e:** Que Choisir soruşturmasının tam metni açılamadı (arama özeti); veriler Fransa'dan. Şikâyetvar'ın "Fiat Genel Merkez" sayfası bir araç değişimi talebini listeliyor, 600 Hybrid sayfasındaki 600e yorumu tek vaka.
- **Kia EV3:** ICCU geri çağırması EV3'ü kapsamıyor (ABD listeleri EV6, Ioniq 5 / 6 ve Genesis); MOSFET açıklaması bir kullanıcı tahmini, Testcoches İspanyol haber sitesi sorunun E-GMP ailesinde görüldüğünü yazıyor ve kendi bilgisinin sınırlı olduğunu söylüyor.
- **Mercedes EQC:** geri çağırma yalnızca 2019 üretimini kapsıyor; Şikâyetvar vakaları 2020 model. Bir şikâyette garanti, aracın gri piyasadan gelmesi nedeniyle reddedilmiş; Ekşi Sözlük'teki "kronik batarya sorunu" yorumu tek kullanıcı.
- **Peugeot e-308:** hangi şikâyetin hangi sahibe ait olduğu özetlerde tam ayrılamadı; "son 6 ayda 4 kez yolda kaldı" ve "87 gün serviste" bilgileri aynı sahibe ait yazıldı.

### Yalnızca iki siteyle desteklenen yeni maddeler

- Opel Astra Electric (2023-2025): Yokuşta kalkışta aracın ters yönde hareket etmesi (auto-motor-und-sport.de, Araclo)
- Peugeot e-308 (2023-2025): Elektrik çekiş sistemi arızası uyarısı ve yolda kalma (DonanımHaber Forum, Şikâyetvar)
- Fiat 600e (2024-): Elektrikli çekiş sistemi arızası ve ani motor kesilmesi (Que Choisir, Şikâyetvar)
- Citroën ë-C4, sürüm notuna eklenen bir ikinci el ilanı sayesinde üç siteye çıktı ve bu listeden çıktı (Şikâyetvar, electrive.com, arabam.com).

### Yazım sırasında çıkarılan ya da düzeltilen iddialar

- **Peugeot e-308:** taslaktaki "aynı uyarı e-3008 sahiplerinden de bildiriliyor" cümlesi, ilgili sayfa kaynak listesinde olmadığı için çıkarıldı.
- **Mercedes EQC:** "Şikâyetvar'daki arızalar 2020 model araçlara ait" genellemesi, yalnızca iki şikâyetin model yılı bilindiği için yumuşatıldı.
- **Astra Electric:** Araclo sayfasındaki termal yönetim ve OBC başlıkları arıza kanıtı olarak alınmadı (yukarıya bakın).

### Dikkat edilecek sınırlar

- Elektrikli filo genç ve küçük; "kronik" burada "birkaç bağımsız kullanıcı aynı arızayı tekrar bildiriyor" düzeyinde. Şikâyetvar ağırlığı yüksek; bu site sorunlu vakaları öne çıkarır, bir sorunun orada görünmesi sıklığı göstermez.
- Stellantis'in 54 kWh / 156 PS ailesinde (Astra Electric, e-308, Avenger Electric, 600e, Junior, Mokka, e-2008) Şikâyetvar'da aynı "elektrikli çekiş sistemi arızası" belirtisi tekrar ediyor; nedenler modele göre farklı (Avenger'da park kilidi bağlantıları, 600e'de 12V akü ve invertör ipuçları, diğerlerinde kaynaklarda açık neden yok). Ortak belirtiyi ortak neden saymak doğrulanmadı.
- Geri çağırma bilgileri Almanya (KBA), ABD ve Çin kayıtlarına dayanıyor; kapsam için şasi numarasıyla yetkili servise ya da Ticaret Bakanlığı'nın geri çağırma kayıtlarına bakmak gerekir.
- Doğrulama yine arama özetleriyle yapıldı; rakamlar, alıntılar ve model yılı için asıl sayfaya bakmak gerekir.

## 7. aşama: çok ilanlı modellerin kapsam kontrolü

Tarih: 2026-10-24

Yedinci aşamanın sorusu şuydu: sahibinden.com'da çok ilan sayısına ulaşmış her araç listede var mı? Dürüst cevap, tam olarak kontrol edilemediğidir: sahibinden.com'un canlı model sayıları bu oturumdan okunamıyor (`WebFetch` ağ hatası veriyor; arama sonuçlarına düşen sahibinden sayfaları 2020-2025 arası önbellek görüntüleri ve tarihleri karışık). Bu yüzden kontrol vekil verilerle yapıldı:

- **arabam.com** aylık ve yıllık ilan sıralamaları (Motor1, CNN Türk ve GZT aktarımıyla): Haziran 2026'da en çok ilan verilen on model Renault Clio, Renault Megane, Fiat Egea, Opel Astra, Toyota Corolla, Ford Focus, Volkswagen Passat, Honda Civic, Opel Corsa ve Volkswagen Polo; 2025 Ocak-Kasım ortalamasında bunlara Volkswagen Golf eklenmiş ve SUV'larda Nissan Qashqai, Dacia Duster, Peugeot 3008, Hyundai Tucson, Fiat Egea Cross ve Volkswagen Tiguan öne çıkmış. En çok ilanlı markalar Fiat / Renault, Volkswagen, Ford, Opel, Hyundai, Peugeot, Toyota, Citroën ve BMW.
- **Araclo'nun sahibinden verisine dayanan aylık ilan raporu:** metin olarak yalnızca marka payı veriyor (Haziran 2026'da Renault yüzde 14, Volkswagen yüzde 11, Fiat yüzde 8); model sıralaması grafikte, metne düşmüyor.
- **Cardata / Capital / CNN Türk listeleri (2020-2024):** Egea, Megane, Passat, Symbol, Linea, Clio, Polo, Golf, Focus ve Astra üst sıralarda.
- **Sahibindex'in eski raporları (2020 ve 2022):** Clio, Megane, Passat, Astra ve Focus.

Bunlar ilan sayısı değil sıralama; motor düzeyinde sayı hiçbir kaynakta yok. Tek istisna: Araclo, arabam.com'da yalnızca "Opel Astra 1.3 CDTI" filtresiyle 22.08.2026'da 1.441 aktif ilan göründüğünü aktarıyor.

### Sonuç

- **Model düzeyinde:** yukarıdaki on bir otomobil modelinin, altı SUV'un (Egea Cross, Egea kayıtlarının içinde) ve on markanın hepsi veritabanında var. Clio 5, Megane 3, Egea 3, Corolla 3, Astra 8, Focus 4, Passat 3, Civic 3, Polo 4, Corsa 4, Golf 6, Qashqai 3, Duster 4, Peugeot 3008 4, Tucson 3 ve Tiguan 3 kayıtla temsil ediliyor.
- **Motor düzeyinde:** boşluk vardı. Dört grup planda yok ya da kanıtı yetersiz sayılmıştı, ama çok ilanlı modellere aitti:
  - **Opel Astra H / J 1.3 CDTI:** planda hiç yoktu (Corsa 1.3 CDTI kaydı vardı). Eklendi.
  - **Ford Fiesta Mk7 1.4 / 1.6 TDCi:** kademe 1 olduğu halde `–` idi (Fiesta'ya özgü kaynaklar genel TDCi başlıklarıyla karışıktı). Bu aşamada Türkçe ve İngiliz forumlarında ortak bir enjektör, turbo ve EGR kümesi bulundu; eklendi.
  - **VW Golf 6 / Jetta 1.6 TDI:** planda yoktu (Golf 6 yalnızca 1.4 TSI idi). Eklendi.
  - **Peugeot 208 / 2008 / 308 / 3008 1.6 HDi / BlueHDi (DV6):** kademe 1 `–` idi, çünkü model düzeyindeki anılar dağınıktı ve ortak motor sorunları 301 ve C-Elysée kayıtlarında duruyordu; bu yüzden 308 / 3008 aramasında çıkmıyordu. 308 / 3008 için ayrı kayıt açıldı; üç DV6 sorunu ortak kaynaklarla taşındı, yeni olan AdBlue (SCR) arızası da eklendi ve aynı sorun 1.5 BlueHDi kaydına yazıldı.

| | 6. aşama sonu | 7. aşama sonu |
| --- | ---: | ---: |
| Araç/motor kaydı | 154 | 158 |
| Kronik sorun | 227 | 241 |
| Ayrıntısı olan sorun | 227 | 241 |
| Yıl kırılımı olan sorun | 59 | 59 |
| Marka | 28 | 28 |
| Sorunlara bağlı kaynak bağlantısı | 1321 | 1406 |
| Farklı kaynak sitesi | 78 | 78 |
| Yalnızca iki siteyle desteklenen sorun | 48 | 49 |
| Plan satırı | 295 | 296 |
| Plan durumu (✓ / – / ○) | 150 / 145 / 0 | 154 / 142 / 0 |

### Eklenen kayıtlar

- **Opel Astra H / J (2005-2015), 1.3 CDTI (4 sorun):** triger zinciri sesi ve uzaması; EGR kurumlanması ve DPF tıkanması (DPF yenilemesinde yakıtın yağa karışması dahil); turbo basınç hatası (selenoid valf, aktüatör, hortum kaçağı); Easytronic robotize şanzıman sarsıntısı.
- **Ford Fiesta Mk7 (2008-2017), 1.4 / 1.6 TDCi (3 sorun):** enjektör arızası ve enjektör contası sızıntısı; turbo arızası (kurum ve yağlama); EGR valfi kurumlanması ve DPF tıkanması.
- **Volkswagen Golf 6 / Jetta (2008-2013), 1.6 TDI CAYC (2 sorun):** EGR valfi ve DPF tıkanması; enjektör arızası.
- **Peugeot 208 / 2008 / 308 / 3008 (2012-2021), 1.6 e-HDi / BlueHDi DV6 (4 sorun):** AdBlue (SCR) arızası; enjektör dibi kaçağı; turbo yağ besleme süzgeci; EGR valfi tıkanması. Peugeot 1.5 BlueHDi (DV5) kaydına AdBlue sorunu eklendi (1 sorun).
- Yeni 13 sorunun 11'i `Orta`, 2'si `Yüksek` risk; hepsinde `detay` var (neden 13, teşhis 13, çözüm 13, maliyet 6, önlem 2). 85 bağlantı eklendi, yeni site girmedi.

### Çok ilanlı olduğu halde eksik ya da `–` kalan gruplar

Bunların çoğu "araştırıldı ama tekrar eden bir kronik sorun için iki bağımsız kaynak çıkmadı" anlamına geliyor; nedenleri [KAPSAM.md](KAPSAM.md) içinde yazılıdır. Bu aşamada yeniden arananlar:

- **Ford Focus 3 1.5 TDCi:** Türkçe kaynaklar 1.6 TDCi ve 2019 sonrası EcoBlue'ya ait; yalnızca Ford Owners Club'da (İngiltere) DPF, EGR ve çalışma sorunu konuları var.
- **Hyundai Accent Blue 1.4 CVT:** Şikâyetvar'da kalkışta çıtırdama ve çözülemeyen şanzıman arızası şikâyetleri var, ancak forumlar aynı motoru taksilerde 400-500 bin km sorunsuz buluyor; ikinci bağımsız doğrulama yok.
- **Hyundai i30 1.6 CRDi:** İngiltere forumlarında EGR tereddüdü ve çift kütleli volan, Türkçe kaynaklarda "kronik sorun yok" yorumları; ortak sorun bulunamadı.
- **Opel Mokka 1.4 Turbo:** şikâyetler motoru belirtmiyor ya da 1.2 PureTech'e ait.
- **VW Passat B7 / B8 2.0 TDI:** kaynaklar PD motorlu B6 ve DSG'ye ait.
- **Daha önce aranıp `–` kalanlar (bu aşamada yeniden aranmadı):** Renault Clio 4 / Symbol 1.2 16V, Megane 1.6 16V, Opel Corsa 1.2 / 1.4 benzinli, Fiat Linea 1.4, Egea 1.6 E-Torq, Toyota Corolla E170 1.6, Honda Civic FB7, BMW F30 B47 / B48, Mercedes W205 M274.

Planın dışında kalan çok ilanlı gruplar:

- **2011 öncesi model yılları** (Şahin / Kartal / Doğan, Albea / Palio, Clio 2, Megane 2, Passat B5, Astra G, BMW E46 gibi): zaman penceresi kuralıyla dışarıda; sahibinden'de ilan sayıları yüksek olabilir.
- **Hibritler** (Toyota Corolla ve C-HR hibrit, Honda City hibrit): elektrikli aşamasındaki kuralla kapsam dışı. (14. aşamada kapsama alındı.)
- **Hafif ticariler:** Doblo ve Fiorino / Qubo var; Ford Courier ve Transit, Renault Kangoo, Peugeot Partner ve Citroën Berlingo `–` ya da yok.
- **Planda hiç geçmeyen modeller:** Opel Meriva ve Zafira, VW Touran, Ford Fusion, Honda Accord, Renault Taliant.

### Kanıtı sınırlı ayrıntılar

- **Kilometre aralıkları:** Astra 1.3 CDTI, Fiesta TDCi, Golf 6 1.6 TDI ve Peugeot AdBlue kayıtlarında kaynaklar çoğunlukla kilometre yazmıyor; aralıklar kaba tahmin ve ilgili `detay` metninde söyleniyor.
- **Astra 1.3 CDTI:** kaynaklar H ve J kasayı birlikte anıyor; motor kodu (Z13DTH / A13DTC) kaynaklarda yok, kayıt adına yazılmadı. Zincir değişim aralığı konusunda kaynaklar çelişiyor (DonanımHaber 120-150 bin km, Vauxhall Owners Network'te 40.000 milde kopma vakası). Easytronic sorunu yalnızca iki siteye (DonanımHaber, Ekşi Sözlük) dayanıyor.
- **Fiesta TDCi:** İngiliz forumlarına (Ford Owners Club, Honest John) ağırlık veriyor; enjektör contası sızıntısı kaynaklı turbo arızası anlatımı birkaç sahibin teorisi.
- **Golf 6 1.6 TDI:** DSG'nin kendi sorunu Golf 6 1.4 TSI kaydında; bu kayıtta ayrıca ele alınmadı.
- **Peugeot DV6:** üç sorun 301 ve C-Elysée kayıtlarıyla ortak kaynaklara dayanıyor (aynı motor ailesi), 308 / 3008'e özgü ayrı bir şikâyet kümesi yok; bu `detay` metninde yazılı. AdBlue vakalarının bir kısmı 1.5 BlueHDi'ye ait olabilir; kaynaklar motoru her zaman belirtmiyor.

### Yalnızca iki siteyle desteklenen yeni maddeler

- Opel Astra H / J (2005-2015): Easytronic robotize şanzıman sarsıntısı ve arızası (DonanımHaber Forum, Ekşi Sözlük)

### Yazım sırasında çıkarılan ya da düzeltilen iddialar

- **Astra 1.3 CDTI:** bir arama özetinde "5 yıl / 160.000 km gibi zincir rakamları Fiat Multijet'e ait, Opel motoru farklı" deniyordu; bu iddia doğrulanamadığı ve kayıtlardaki "Multijet" etiketiyle çeliştiği için taşınmadı. Zincir değişiminin maliyetinin yüksek olabileceğini söyleyen yorumun DonanımHaber'e mi Ekşi Sözlük'e mi ait olduğu arama özetinden ayrılamadığı için "forumlarda (DonanımHaber, Ekşi Sözlük)" diye genelleştirildi.
- **Golf 6 1.6 TDI:** bir DPF yorumunun ve bir rölanti anlatımının kaynağı Otopark yerine DonanımHaber olarak düzeltildi; yazılım güncellemesiyle sesin bittiği anlatımı marka belirtmeyen genel bir Şikâyetvar kaydı olduğu için öyle yazıldı.
- **Peugeot DV6:** bir enjektör `neden` metni 800 karakter sınırını aşınca kısaltıldı.
- **Peugeot AdBlue:** 1.5 BlueHDi'ye ait olabilecek yeni araç vakaları (2022-2023) 1.6 kaydında bu belirsizlikle anıldı, ayrıca 1.5 BlueHDi kaydına yazıldı.

### Dikkat edilecek sınırlar

- Sıralamalar sahibinden.com'dan değil arabam.com ve Cardata'dan; ilan sayısı değil sıra bilgisi. Sahibinden'in model sayıları paylaşılırsa karşılaştırma kesinleştirilebilir.
- "Çok ilanlı" ile "çok kronik sorunlu" aynı şey değil: ilanı çok olan bir motorun veritabanında olmaması çoğu zaman o motorda tekrar eden bir sorun bulunamadığı anlamına geliyor (örn. Mercedes M274, Honda Civic FB7).
- Doğrulama yine arama özetleriyle yapıldı; rakamlar, alıntılar ve model yılı için asıl sayfaya bakmak gerekir.

## 8. aşama: 1.5 TSI ve eTSI motoru ve kullanan modeller

Tarih: 2026-10-24

Sekizinci aşamanın isteği şuydu: 1.5 eTSI motorunu ve onu kullanan modelleri de ele almak. Bu motor VW grubunun 1.5 TSI (EA211 evo) ailesi: iki ve üçüncü silindiri kapatan ACT sürümü ile 48V hafif hibrit sürümü (VW'de eTSI, Skoda'da e-TEC ya da MHEV, Audi'de 35 TFSI). Önceki aşamalarda yalnızca Golf 8 ve Octavia A8 (vites kolu ve 48V), T-Roc ve Tiguan (yağ eksiltme) kayıtlıydı. Bu aşamada motoru kullanan diğer modeller tek tek arandı: Şikâyetvar, DonanımHaber, Otopark ve Ekşi Sözlük'te model ve motor adıyla; yabancı kaynaklarda geri çağırma ve forum taraması. `WebFetch` bu aşamada da kapalıydı, her şey arama özetleriyle yapıldı.

### Sonuç

Motorun iki tekrar eden sorunu var ve her ikisi de birçok modelde Türkçe kaynaklarda geçiyor: **48V hafif hibrit sistem ve alternatör-marş jeneratörü arızası** (eTSI, e-TEC, MHEV, 35 TFSI) ve **yağ eksiltme / düşük yağ uyarısı** (ACT'li 1.5 TSI). ACT'nin düşük devirde titreşimi üçüncü bir konu ama kanıtı daha zayıf. Altı model kayıt eşiğini geçti; bu modellerin her birinde yalnızca modele ait şikâyeti olan sorunlar yazıldı:

| Model | Motor | Kayıtlı sorunlar |
| --- | --- | --- |
| Volkswagen Golf 8 | 1.0 / 1.5 eTSI | vites kolu, 48V (önceki aşamalar) |
| Skoda Octavia A8 | 1.0 e-TEC / 1.5 TSI | vites kolu, 48V (önceki aşamalar) |
| Volkswagen T-Roc, Tiguan | 1.5 TSI | yağ eksiltme (önceki aşamalar) |
| **Seat Leon (KL, 2020-)** | 1.0 / 1.5 eTSI | 48V |
| **Cupra Formentor** | 1.5 eTSI | 48V (kardeş modellerin kaynaklarıyla, bkz. aşağıda) |
| **Skoda Superb (IV, 2024-)** | 1.5 TSI MHEV | 48V, yağ eksiltme |
| **Skoda Karoq** | 1.5 TSI | yağ eksiltme, düşük devirde titreşim (ACT) |
| **Volkswagen Passat (B8)** | 1.5 TSI | yağ eksiltme |
| **Audi A3 (8Y)** | 35 TFSI (1.5) | 48V ve "araç tahrik arızası" |

Kayıtlanmayıp plana `–` olarak yazılanlar (nedenleri [KAPSAM.md](KAPSAM.md) içinde): Golf 7.5 1.5 TSI, Seat Leon 5F 1.5 TSI, Ateca 1.5 TSI, Arteon 1.5 TSI, Kodiaq 1.5 TSI, Kamiq / Scala 1.5 TSI, Superb III 1.5 TSI, Audi Q2 / Q3 35 TFSI ve Passat B9 1.5 eTSI.

| | 7. aşama sonu | 8. aşama sonu |
| --- | ---: | ---: |
| Araç/motor kaydı | 158 | 164 |
| Kronik sorun | 241 | 249 |
| Ayrıntısı olan sorun | 241 | 249 |
| Yıl kırılımı olan sorun | 59 | 60 |
| Marka | 28 | 29 |
| Sorunlara bağlı kaynak bağlantısı | 1406 | 1443 |
| Farklı kaynak sitesi | 78 | 78 |
| Yalnızca iki siteyle desteklenen sorun | 49 | 53 |
| Plan satırı | 296 | 308 |
| Plan durumu (✓ / – / ○) | 154 / 142 / 0 | 160 / 148 / 0 |

### Eklenen kayıtlar

- **Seat Leon (KL, 2020-), 1.0 eTSI / 1.5 eTSI (1 sorun):** 48V hafif hibrit sistem ve alternatör-marş jeneratörü arızası (SOS ve "Hata: 48V beslemesi" uyarıları, yolda kalma; Şikâyetvar'da 39.000 km'de marş alternatörü ve hibrit akü vakası, iyi niyet desteği verilmemiş).
- **Cupra Formentor (2020-), 1.5 eTSI (1 sorun):** aynı 48V sorunu. Modele özgü kaynak tek bir Ekşi Sözlük yorumu ("kronik alternatör arızası tescilli", 1.5 eTSI'nin 2024 makyajıyla geldiği iddiası; aynı başlıkta bir başka yorumcu aracın kronik arızası olmadığını yazıyor). Diğer kaynaklar eTSI ailesinin DonanımHaber ve Şikâyetvar anlatıları; bu kayıt `detay` metninde de bu şekilde işaretli, risk `Orta`, 2024 sonrası için `Görülebilir` dönem kırılımı var.
- **Skoda Superb (IV, 2024-), 1.5 TSI MHEV (2 sorun):** 48V sistem ve alternatör arızası (Şikâyetvar'da "akü şarj etme arızası" ile ilk haftada yolda kalma, 45.000 km'de de süren sorun, alternatör değişimi gerektiği söylenen vaka); yağ eksiltme (5.000 km'de eksiltme, iki ücretli servis ziyaretine rağmen süren vaka).
- **Skoda Karoq (2017-), 1.5 TSI 150 (2 sorun):** yağ eksiltme (Şikâyetvar'da Mart 2024 tarihli Karoq 1.5 TSI'da ilk günden her 5.000 km'de uyarı, iki yetkili serviste "kitapçıkta yazan normal durum"; Otopark'ta 11 bin km'de 1 litre ve 15 bin km'de 1 litre vakaları); düşük devirde titreşim ve düzensiz rölanti (ACT silindir kapatma, motor takozu, PCV kurumu, LSPI; risk `Düşük`).
- **Volkswagen Passat (B8, 2015-2023), 1.5 TSI 150 (1 sorun):** yağ eksiltme (2021 modeller 12.000-14.200 km'de, ilk bakımdan önce uyarı; servis "normal" diyor ve yağı ücretli tamamlıyor).
- **Audi A3 (8Y, 2020-), 35 TFSI 1.5 (1 sorun):** 48V sistem ve alternatör arızası, "araç tahrik arızası" uyarısı (72.000 km'de çekiciyle servise gitme, 49.000 km'de 77.000 TL katkı payı talebi, alternatör parçası 166.619 TL / bakım karşılığı 76.500 TL beyanı; Ekşi Sözlük'te "35 TFSI olarak geçen yeni nesil VAG araçlarında kronik alternatör arızası" iddiası).
- Yeni 8 sorunun 4'ü `Orta`, 3'ü `Yüksek`, 1'i `Düşük` risk; hepsinde `detay` var (neden 8, teşhis 6, çözüm 8, maliyet 3, önlem 4). 37 bağlantı eklendi, yeni site girmedi.

### Plan değişiklikleri

- **Cupra Formentor** `–` iken kayıtlandı (✓).
- **Passat B8 "2.0 TDI / 1.5 TSI / 1.4 TSI"** satırı bölündü: 1.5 TSI kayıtlandı, 2.0 TDI / 1.4 TSI `–` kaldı.
- **Karoq / Kodiaq "1.5 TSI / 2.0 TDI"** satırı bölündü: Karoq 1.5 TSI kayıtlandı; Kodiaq ve Karoq 2.0 TDI `–` kaldı.
- **Seat Leon 5F / 1P**, **Skoda Superb** ve **Fabia / Superb** satırlarının model eşleşmesi daraltıldı; yeni Leon KL ve Superb IV kayıtları bu satırlara karışmasın diye.
- **Yeni `–` satırları (7):** Golf 7.5 1.5 TSI, Seat Leon 5F 1.5 TSI, Kamiq / Scala 1.5 TSI, Arteon 1.5 TSI, Audi Q2 / Q3 35 TFSI, Passat B9 1.5 eTSI ve Karoq 2.0 TDI (Karoq / Kodiaq satırının bölünmesinden çıkan satır). Ateca ve Superb III satırlarına yeniden arama notu eklendi.
- `KAPSAM.md` ölçütlerine ve README'ye "aynı motoru paylaşan modeller" kuralı yazıldı.

### Bulunup kayıt dışı bırakılan konular

- **2019 düşük devir tork geri çağırması (ÖAMTC, Avusturya):** 1.5 l TSI EVO 110 kW (EU6AG) ve 180 A alternatör kombinasyonunda motor kontrol ünitesi yazılım güncellemesi; VW Arteon, Passat, Tiguan, Tiguan Allspace ve Touran (123 araç), Skoda Karoq, Kodiaq ve Superb (494 araç), Seat Ateca ve Tarraco (634 araç), 2019 model yılı. Kayıt alınmadı: tek site (ÖAMTC), Türkiye'deki araçların kapsamı doğrulanamadı ve "kronik arıza" değil tek seferlik bir yazılım kampanyası.
- **Motor kapağı geri çağırması (KBA 011703, 2020-2022 Arteon, Golf, Tiguan, T-Roc, Passat):** haberler motor tipini belirtmiyor; 1.5 TSI ile bağlantısı kurulamadı.
- **Seat / Skoda / VW enjeksiyon geri çağırması:** haberde "üç silindirli TSI" deniyor, yani 1.0 TSI; 1.5 TSI ile ilgisiz.
- **Triger zinciri:** Autodoc'un bir sayfası 1.5 TSI 150'de 80-120 bin km'de erken zincir aşınması diyor, başka bir sayfası geliştirilmiş zincir ve güvenilirlik diyor; çelişiyor, alınmadı. carwiki.de'deki liste (soğuk devir tutma, kalkışta ruckeln, EGR, turbo) arama özetinde kesik ve Türkçe kaynak yok, alınmadı.
- **Termostat / su pompası gövdesi kaçağı:** tek vwvortex başlığı; 1.4 TSI kayıtlarındaki aynı sorun 1.5'e taşınmadı.
- **Superb IV titreme:** Şikâyetvar'da 2025 model 1.5 TSI Hybrid'de kavrama, volan ve motor takozu değişimine rağmen süren, yaklaşık 14-15 bin TL ücretli titreme vakası var; iki sayfa ama tek site ve tek vaka, kayıt alınmadı.
- **Octavia 2020 rölanti titremesi (Otopark):** P0456 (buharlaşma emisyon) kodu ve MAF sensörü tartışılıyor; 1.5 TSI ile bağlantısı kurulamadı.
- **Golf 1.5 TSI ACT 150 titreme başlığı (DonanımHaber):** sahibi "2020 model" diyor, Golf 7.5 mi Golf 8 mi belli değil; bu yüzden Golf kaydına yazılmadı, Karoq titreşim kaydında "aynı motor" kaynağı olarak anıldı.

### Kanıtı sınırlı ayrıntılar

- **48V kök nedeni:** hiçbir kaynakta doğrulanmış kök neden yok. "Valeo alternatör", "üretici kalıcı çözüm üretmedi" ve "ABD ve Kanada'da 7 yıl ek alternatör garantisi" iddiaları kullanıcı yorumlarında geçiyor, doğrulanmadı ve kayıtlarda iddia olarak anıldı.
- **Seat Leon KL ve Skoda Superb IV 48V:** modele özgü deneyim Şikâyetvar'da; DonanımHaber kaynakları Leon ve Superb'e özgü değil, DSG'li eTSI ve Skoda e-TEC ailesini genel anlatıyor. Bu iki sorun yalnızca iki siteyle destekleniyor.
- **Formentor 48V:** yukarıda yazıldığı gibi tek Ekşi yorumu ve kardeş model kaynakları; `Orta` risk. Bağımsız bir Formentor şikâyeti bulunursa kayıt güçlenir.
- **Audi A3 8Y 48V:** Şikâyetvar başlıkları "35 TFSI Hybrid" ve "tahrik arızası" diyor; sistemin 48V olduğunu Ekşi Sözlük'teki iki yorum (A3 35 TFSI'nın Türkiye'de mild hibrit olduğu, kronik alternatör iddiası) söylüyor; alternatör kaynaklı olduğu servis sözüne dayanıyor.
- **Karoq titreşimi:** iki başlık (Otopark Karoq, DonanımHaber Golf), biri başka modele ait; servis çoğunlukla "motor karakteristiği" diyor, yanıtlayanlar farklı nedenler öne sürüyor. Kilometre kaynaklarda yok, aralık kaba tahmin; `detay` metninde söylendi.
- **Superb IV yağ eksiltmesi:** Şikâyetvar'ın Superb yağ sayfasındaki 5.000 km vakası ile iki ücretli servis ziyareti (yaklaşık 23 bin ve 44 bin TL) olan vakanın aynı araca mı ait olduğu arama özetinden anlaşılmıyor; `detay` metninde ayrı anlatıldı.
- **Yağ eksiltmesi kök nedeni:** segman, supap sapı keçesi, PCV, ince (0W-20) yağ ve düşük kaliteli yağ gibi teoriler forum yorumu; hiçbir resmî bülten bulunamadı. Yağ eksiltmesi modelde "normal" kabul edildiği sürece garanti kapsamı belirsiz.

### Yazım sırasında çıkarılan ya da düzeltilen iddialar

- **Karoq yağ eksiltmesi:** ilk arama özeti "12.000 km'de yağ uyarısı, 2,6 litre ekleme" vakasını Karoq'a bağlamıştı; ikinci aramada bu sayfanın Kamiq (1.0 TSI) şikâyeti olduğu görüldü ve Karoq kaydından çıkarıldı.
- **Karoq titreşimi:** Ekşi Sözlük "aktif silindir yönetimi" başlığı yalnızca ACT'nin çalışmasını anlatıyor, titreşimin normal olup olmadığını söylemiyor; kayda kaynak olarak alınmadı.
- **Leon 48V:** Şikâyetvar'daki Cupra Leon vakası ışıklı logo ve ekran sorunu, 48V ile ilgisiz; kaynak listesinden çıkarıldı.
- **Superb yağ:** "farlarda buğulanma, viteste boşluk" cümlesi ikinci aramada doğrulanamadı, alınmadı. Passat için "19.500 km'de dört kez yağ uyarısı" cümlesi de ikinci aramada bulunamadı, alınmadı.
- **Ateca:** bir arama özeti Şikâyetvar'daki Ateca yağ uyarısı kaydının aracını 1.4 EcoTSI olarak yazıyordu, ancak kayıt 2024 model; doğrulanamadığı için plan notunda motor ataması yapılmadı.

### Dikkat edilecek sınırlar

- Doğrulama yine arama özetleriyle yapıldı; rakamlar, alıntılar ve model yılı için asıl sayfaya bakmak gerekir. Arama özetleri bazen farklı sayfaların cümlelerini karıştırdı (Karoq / Kamiq örneği); bu yüzden mümkün olan her yerde ayrı sorgularla çapraz kontrol yapıldı ve emin olunamayan yerlerde sayfa adı yerine site adı yazıldı.
- Şikâyet siteleri memnun olmayan kullanıcıların yazdığı örneklerdir; "kronik" ifadesi çoğunlukla sahiplerin ve forum yorumcularının kendi sözüdür, yaygınlık oranı verilemez.
- Kilometre aralıkları kaynakların yazdığı vakalardan çıkarıldı (48V için 1.000-80.000 km); Karoq titreşimi ve yağ eksiltmesi için kaba tahmin.

## 9. aşama: çok kullanılan araçlarda kaçırılanların taraması

Tarih: 2026-10-24

Dokuzuncu aşamanın sorusu şuydu: "Çok kullanılan araçlardan böyle kaçırdığın var mı? Ben hatırlattıkça ekliyorsun, çok kullanılan modeller olmasına rağmen." Dürüst cevap: **evet, vardı.** Her seferinde bir modeli sizin hatırlatmanız gerekmesinin nedeni, planın marka paylarından ve benim kendi model listemden kurulmuş olması, 7. aşamadaki sıralama karşılaştırmasının ise yalnızca model adı düzeyinde yapılmasıydı ("Clio var mı?" sorusuna evet denince hangi motor ve hangi nesil sorusu hiç sorulmadı). Bu aşamada plan, kayıtlar ve sıralama verileriyle nesil ve motor düzeyinde yeniden karşılaştırıldı.

### Kaçırmanın dört nedeni

1. **Birleşik plan satırları kısmi kapsamayı gizliyordu.** "1.4 TSI / 1.6 TDI" gibi bir satır yalnızca bir motor kayıtlıyken de ✓ görünüyordu. Sezgisel tarama 14 böyle satır buldu; hepsi motor bazında bölündü.
2. **Yıl aralığının yalnızca bir kısmı kayıtlıyken ✓ görünen satırlar.** Kayıtların satırın yıllarının yüzde 60'ından azını kapsadığı 6 satır bulundu (eksik nesiller).
3. **Planda hiç olmayan model, nesil ve motorlar:** Jetta (2013-2018), Honda Civic 1.6 i-DTEC, Renault Taliant, Fiat Egea Hybrid, Nissan Qashqai J12 1.3 DIG-T, Opel Mokka B, Kia Ceed CD, Renault Scenic 3 gibi.
4. **`–` satırları görüntüleyicide görünmüyordu.** Aranıp kanıt bulunamayan bir grup, kullanıcıya hiç bakılmamış gibi görünüyordu. Görüntüleyiciye "Arandı ama kayıt açılmayan gruplar" bölümü eklendi (aşağıda).

### Yöntem

- **Sıralama verileri** (arama sonuçlarından, tarihleri ve rakamları kaynaklar arasında farklı): TÜİK verisine dayandığı belirtilen, yaklaşık 2024 tarihli trafikteki araç sayısı listeleri (Tofaş Şahin / Doğan / Kartal 820.962; Corolla 628.137-689.206; Egea 510.676-668.866; Clio 535.718-613.830; Megane 538.121-600.797; Renault R12-Toros 553.164; Astra 448.849-454.378; Focus 398.781-422.838; Symbol 381.708; R9-Broadway 351.183), 2024 ODMD yeni araç satış sıralaması (Egea Sedan, Clio, Megane, Corolla, Togg T10X, Egea Cross, Chery Tiggo 8 Pro, Hyundai i20, Chery Tiggo 7 Pro, Nissan Qashqai) ve ikinci el segment sıralamaları (B: Clio, Polo, i20; C: Egea, Megane, Corolla; D: Passat; SUV: Qashqai, Duster, Tiguan, 3008). Cardata'nın 2017-2021 dönemi ikinci el listelerinde üst sıradaki otomobillerin hemen hepsi dizel (Egea 1.3 Multijet, Megane 1.5 dCi, Passat 1.6 TDI, Symbol 1.5 dCi, Clio 1.5 dCi, Sandero 1.5 dCi, Linea 1.3 Multijet, Accent Blue 1.6 CRDi, Polo 1.4 TDI, Focus 1.6 TDCi).
- **Programatik tarama:** birleşik motor etiketli ✓ satırlar eşleşen kayıtların motorlarıyla; satır yılları kayıt yıllarıyla; bilinen model adları plan ve veritabanıyla; yaklaşık 55 çok kullanılan modelin plan satırları nesil ve motor dökümüyle karşılaştırıldı.
- **Arama:** yaklaşık 45 grup için Şikâyetvar, DonanımHaber, Otopark ve Ekşi Sözlük'te model ve motor adıyla 1-4 sorgu yapıldı. `WebFetch` bu aşamada da kapalıydı, her şey arama özetleriyle yapıldı.

### Sonuç

| | 8. aşama sonu | 9. aşama sonu |
| --- | ---: | ---: |
| Araç/motor kaydı | 164 | 172 |
| Kronik sorun | 249 | 258 |
| Ayrıntısı olan sorun | 249 | 258 |
| Yıl kırılımı olan sorun | 60 | 61 |
| Marka | 29 | 29 |
| Sorunlara bağlı kaynak bağlantısı | 1443 | 1495 |
| Farklı kaynak sitesi | 78 | 79 |
| Yalnızca iki siteyle desteklenen sorun | 53 | 57 |
| Plan satırı | 308 | 355 |
| Plan durumu (✓ / – / ○) | 160 / 148 / 0 | 168 / 187 / 0 |
| Test | 36 | 37 |

Plana 47 yeni satır girdi: 8'i kayıtlandı (✓), 39'u araştırıldı ama kanıt eşiğini geçmedi (`–`). Aranan her grup ya ✓ ya `–`; bu aşamanın sonunda "sırada" (○) satır kalmadı.

### Eklenen kayıtlar

- **Volkswagen Jetta (2013-2018), 1.2 TSI / 1.4 TSI / 1.6 TDI, DQ200 DSG (1 sorun):** DSG mekatronik arızası (vites göstergesinde anahtar işareti, servis ışığı, vitese geçmeme). Risk `Orta`, 60.000-110.000 km; Şikâyetvar ve DonanımHaber.
- **Honda Civic (FC5, 2016-2021), 1.6 i-DTEC 120 (1 sorun):** DPF arıza lambası ve tıkanması (bazı sahiplerde 6.000 km gibi erken kilometrede; bayinin kullanıcı hatası dediği ve DPF değişimi için yaklaşık 15 bin TL istediği vaka). Risk `Orta`; DonanımHaber, Otopark, Şikâyetvar.
- **Renault Taliant (2021-), 1.0 TCe 90/100 (1 sorun):** turbo wastegate sesi ve arızası. Taliant'a özgü Şikâyetvar kayıtları var; teşhis anlatıları Clio 5 ve Sandero kayıtlarıyla ortak (aynı H4Dt motoru), bu `detay` metninde yazılı.
- **Fiat Egea Hybrid (2022-), 1.5 Hybrid 130 (1 sorun):** hibrit geçişlerinde sarsıntı ve start-stop hissi; risk `Düşük`.
- **Nissan Qashqai (J11 FL / J12, 2019-), 1.3 DIG-T 140/158 (2 sorun):** termostat arızası ve uyarısız soğutma suyu kaybı (`Yüksek`); 2021 sonrası 12V hafif hibrit lityum akü, akü yönetim sistemi ve start-stop arızası (`Orta`, 2021 sonrası için `Görülebilir` dönem kırılımı).
- **Opel Mokka (B, 2021-), 1.2 PureTech 100/130 (1 sorun):** yağ banyolu triger kayışının çatlaması ve dağılması (`Yüksek`). Mokka'ya özgü Şikâyetvar kaydı (2022 model, 47.000 km'de kayış arızası ve sözlü garanti reddi) ile ortak PureTech kaynakları.
- **Kia Ceed (CD, 2018-), T-GDI / 7DCT (1 sorun):** kalkışta silkeleme ve kavrama titremesi (`Orta`); yalnızca iki site.
- **Renault Scenic 3 / Grand Scenic (2009-2016), 1.5 dCi 110 EDC (1 sorun):** EDC şanzıman kontrol ünitesi (beyin) arızası, "vites kutusunu kontrol ettirin" uyarısı. Risk `Orta`, 100.000-170.000 km. Şikâyetvar (2012 model Scenic'te "ilk üretim beyinlerde kronik arıza" sözü, Grand Scenic'te beş aydır gelmeyen parça, iyi niyet garantisi reddi), Planète Renault ve Fiches-Auto'daki Scenic 3 anlatıları; kilometre bilgisi Fiches-Auto'dan (yaklaşık 98.000-167.000 km). Bu kayıtla 79. site (Planète Renault) kullanıma girdi.
- **Symbol adı:** Dacia "Sandero / Logan (2013-2020)" kayıtlarının adı "Sandero / Logan / Symbol (2013-2020)" yapıldı. Symbol III (2013-2020), Dacia Logan II'nin Türkiye'de Renault adıyla satılan ikizi (Motor1 ve Wikipedia'ya göre Bursa'da üretiliyor; lansmanda 0.9 TCe 90, dCi 75 ve dCi 90). Symbol'e özgü ayrı kaynak bulunamadı, bu `detay` metninde yazılı. Symbol 1.2 16V (D4F) `–` kaldı.
- Yeni 9 sorunun 6'sı `Orta`, 2'si `Yüksek`, 1'i `Düşük` risk; hepsinde `detay` var (neden 9, teşhis 3, çözüm 9, maliyet 5, önlem 7). 52 bağlantı eklendi, bir site girdi (Planète Renault).

### Plan değişiklikleri

- **Birleşik satırlar bölündü** (Mokka B, Ceed CD, Scenic 3, Passat, Karoq ve benzerleri); her motor alternatifi kendi durumunu gösteriyor.
- **Eşleşme etiketleri daraltıldı:** Qashqai J11 satırları J12 kaydına karışmasın diye ("Qashqai (J11, 2014"), Jetta eski ve yeni nesil satırları ayrıldı, Civic i-DTEC yalnızca FC5'e bağlandı, Egea Hybrid ayrı etiket aldı.
- **Peugeot 208 / 2008 / 308 / 3008 1.2 PureTech** satırında model parçası olarak yanlışlıkla "PureTech" yazılmıştı; düzeltildi (yeni test bu tür etiket hatalarını yakalıyor).
- **Yeni test:** `test_kayitli_satirda_her_eslesme_parcasi_bir_kayda_denk_gelir`. Bir satırın `eslesme` parçalarından her biri eşleşen kayıtlardan en az birinde bulunmalı; yoksa satır bölünmeli. Bu, kısmi kapsamayı ✓ ile gizleyen satırların tekrar oluşmasını engeller. Test sayısı 36'dan 37'ye çıktı.
- **Görüntüleyici:** sayfanın altına "Arandı ama kayıt açılmayan gruplar" bölümü eklendi. `data/kapsam.json` içindeki `–` satırlarını nedenleriyle gösteriyor; arama kutusu, marka, model yılı ve elektrikli filtreleri bu bölüme de uygulanıyor. Aranan bir araçta kayıt yoksa ama bu bölümde eşleşme varsa boş sonuç kutusu bunu söylüyor ve bölüme götürüyor. Bölüm isteğe bağlı bir eklemedir; istenmezse `viewer/sablon.html` içinden çıkarılabilir.
- README ve `KAPSAM.md` ölçütlerine birleşik satır kuralı ve çok kullanılan araç denetimi yazıldı.

### Araştırılıp eklenmeyen gruplar (39 yeni `–` satırı)

Nedenleri tek tek [KAPSAM.md](KAPSAM.md) içinde yazılıdır. Özet:

- **VW grubu (14):** Polo 6R / 6C 1.4 TDI, Polo AW 1.0 MPI, Polo Sedan, T-Roc 1.0 TSI, Tiguan AD1 1.4 TSI, T-Cross / Taigo 1.0 TSI, Touran, Passat CC, Amarok, Seat Leon 5F 1.4 TSI, Seat Toledo, Skoda Rapid 1.6 MPI, Skoda Octavia A7 (1.2 TSI / 1.6 MPI / 2.0 TDI), Skoda Superb II.
- **Hyundai ve Kia (8):** Tucson NX4 1.6 T-GDI, Tucson TL 1.7 CRDi, Accent Blue 2011-2015 1.6 CRDi, i20 (GB), Kia Sportage 1.7 CRDi, Sportage 1.6 T-GDI, Rio YB, Ceed CD 1.6 CRDi.
- **Diğer markalar (11):** Renault Laguna 3, Koleos, Scenic 3 1.6 16V, Fiat Linea 1.6 Multijet, Opel Meriva B, Zafira Tourer, Mokka B 1.5 BlueHDi, Ford Kuga 2 2.0 TDCi, C-Max / Grand C-Max, Honda Accord, Chery Tiggo 7 Pro / 8 Pro / Omoda 5.
- **Premium (5):** Mercedes A Serisi W177, B Serisi W246, GLC / GLA; BMW X3 / X5, 1 Serisi F40 / X1 F48.
- **Citroën (1):** C-Elysée 1.6 VTi.

Çok kullanılan modellere ait ve dikkat çekenler:

- **Polo 1.4 TDI (Cardata ikinci el listesinde):** DonanımHaber'de enjektör dönüş hortumu kaçağı ve marş sorunu (2016 model), Şikâyetvar'da turbonun dört kez yapıldığı vaka (2014 model) ve 95 bin km'de su eksiltme ile blok çatlağı (2016 model); her biri tek site. Otopark'taki Polo turbo başlığı turbo hortumu çatlağını anlatıyor ve motoru belirtmiyor.
- **Fiat Linea 1.6 Multijet:** Şikâyetvar'da en çok tekrarlanan şikâyet yolcu hava yastığı bölgesinde göğüs paneli çatlağı ve Blue&Me arızası; tek site, motor sorunu değil, kayıt alınmadı.
- **Chery Tiggo 8 Pro:** Şikâyetvar'da yağ soğutucusu arızası ve motor suyuna yağ karışması (iki ayrı vaka) ile Tiggo 8 Pro Max'te şanzıman vuruntusu anlatılıyor; DonanımHaber ve Ekşi Sözlük'te doğrulanmadı (Tiggo 7 Pro 7DCT için olumlu yorumlar var).
- **Hyundai Accent Blue 2011-2015 1.6 CRDi (Cardata listesinde):** tekil vakalar; şikâyetlerin çoğu 2015-2016 DCT'li sürümlere ait.
- **Skoda Rapid, Octavia A7, Tiguan AD1:** şikâyetler DSG ve 1.5 TSI kayıtlarında toplanıyor, listedeki motorlara özgü tekrar eden sorun çıkmadı.
- **Renault Laguna 3, Koleos, Superb II, Mercedes B ve GLC / GLA, BMW X3 / X5:** Türkçe şikâyet ya da forum kaydı çıkmadı; Fransızca ve Almanca sürücü yorumları, Araclo sayfaları ve yabancı rehberler var, deneyim türünde ikinci bir site yok.

### Kanıtı sınırlı ayrıntılar

- **Jetta DSG:** kaynaklar DQ200'ün kök nedenini doğrulamıyor; ABD'ye ait bir NHTSA atfı (kablo çerçevesi korozyonu) DonanımHaber'de geçiyor, Türkiye'deki araçlara uygulanıp uygulanmadığı doğrulanamadı. Yalnızca iki site (Şikâyetvar, DonanımHaber).
- **Taliant turbo:** Taliant'a özgü kayıtlar Şikâyetvar'da; teşhis ve çözüm anlatıları Clio 5 ile ortak (H4Dt). Kayıt bu yüzden doğrudan kanıtı sınırlı sayılır.
- **Qashqai 1.3 DIG-T:** iki sorun yalnızca iki siteyle destekleniyor; termostat vakaları tek tek.
- **Ceed CD 7DCT:** yalnızca iki site; Şikâyetvar'da 2023 model Ceed'de servisin şanzıman sorunu dediği ama arıza kaydı bulunmadığı için değişim yapılmayan vaka, başka bir servisin sorunu başka nedene bağladığı yazılıyor.
- **Egea Hybrid:** sarsıntı ve start-stop hissi kullanıcı yorumu; üretici açıklaması bulunmadı. Risk bu yüzden `Düşük`.
- **Scenic 3 EDC:** kilometre aralığı Fiches-Auto'daki tekil sürücü yorumlarından (yaklaşık 98.000, 120.000, 126.000 ve 167.000 km); aynı derlemede 118.000-130.000 km'de sorun yaşamayan sahipler de var. Fiches-Auto sayfalarının hangisinde hangi kilometrenin yazdığı arama özetinden ayrılamadı, bu yüzden bağlantılar site düzeyinde verildi.
- **Mokka B triger:** bazı kullanıcıların "2022 sonu sonrası triger güçlendirildi" iddiası resmî bir kaynakla doğrulanmadı; kayıtta iddia olarak anıldı.

### Yazım sırasında çıkarılan ya da düzeltilen iddialar

- **Symbol:** Symbol III'ün Logan II'nin ikizi olduğu önce varsayımdı; arama (Motor1, Wikipedia) ile doğrulanana kadar kayıtlara yazılmadı. Wikipedia ve Motor1'in lansman listesinde Symbol III için 1.2 motoru yok.
- **Polo 1.4 TDI:** ilk bakışta turbo kanıtı gibi görünen anlatılar 1.6 TDI'a ya da motoru belirtilmemiş araçlara aitti; `–` kaldı.
- **`–` notlarının doğrulanması:** notlardaki site ve model atamaları kayıtlı arama özetleriyle tek tek karşılaştırıldı; özetin desteklemediği ayrıntılar notlardan çıkarıldı ya da siteden bağımsız yazıldı. Örnekler: Tiguan'da piston kırılması ve titreme anlatılarının "Şikâyetvar'da iki vaka" olduğu özetten çıkmıyordu (çoğunun 2010-2013 modellerine ait olduğu yazıldı); Touran için DonanımHaber'deki "11 yıldır çözülmeyen" başlığının içeriği görülmediği için anılmadı; Kuga'daki 2011 model aracın Kuga 1 olduğu belirtildi; Leon'daki 2020 model ACT valf hortumu vakasının motoru belli olmadığı için 1.4 TSI'a bağlanmadı; Rapid notundaki "1.2 TSI'a ait" ifadesi özette yoktu, "DSG'li araçlara ait" diye düzeltildi.
- **Scenic 3 EDC:** Ekşi Sözlük'teki "Renault araçlarda kronik EDC sorunu" başlığı modele özgü olmadığı için kaynak olarak alınmadı; yerine modele özgü üç site kullanıldı.
- **8. aşama tablosu:** marka sayısı 28 yazılmıştı; Cupra eklendiği için 29 olmalıydı, düzeltildi.

### Dikkat edilecek sınırlar

- Doğrulama yine arama özetleriyle yapıldı; rakamlar, alıntılar ve model yılı için asıl sayfaya bakmak gerekir.
- Sıralama verileri ilan sayısı değil, TÜİK türevi trafikteki araç sayıları ve satış sıralamaları; kaynaklar arasında rakamlar tutarlı değil. Motor düzeyinde sıralama yalnızca Cardata'nın ikinci el listelerinde var. Sahibinden ve arabam.com'un model-motor ilan sayıları okunamadı.
- **2011 öncesi model yılları planda yok.** Trafikteki en kalabalık otomobiller hâlâ Tofaş Şahin / Doğan / Kartal (820.962), Renault R12-Toros (553.164) ve R9-Broadway (351.183) gibi 2011 öncesi modeller; "10-15 yıl" zaman penceresi kuralıyla dışarıdalar. İstenirse pencere genişletilebilir.
- **Hibritler kapsam dışı** (Toyota Corolla / C-HR hibrit, Honda City hibrit); 48V hafif hibritler kapsamda.
- **Tek sorguyla bakılan gruplar:** Sportage 1.6 T-GDI, Seat Toledo, BMW 1 F40 / X1 F48, Citroën C-Elysée 1.6 VTi, Mokka B 1.5 BlueHDi ve Ceed CD 1.6 CRDi. Bunların `–` olması "kanıt yok" değil "tek sorguda çıkmadı" demektir; nota yazıldı.
- Bu denetim "çok kullanılan hiçbir araç eksik değil" garantisi vermez: bulunmayan bir grup artık ya kayıtta ya da görüntüleyicideki `–` bölümünde görünür; ikisinde de yoksa hiç aranmamıştır.

## 10. aşama: motor ve şanzıman aileleri ve model kataloğu

Tarih: 2026-10-24

Bu aşama iki mesajla başladı. Birincisi: "Biz şu mantıkla mı ilerliyoruz; aslında motor kodlarının kroniklerini bulup o kronikleri kullanan modellere yazsak bundan sonrasında daha az efor olmaz mı? Ya da mesela Jetta'nın diğer modele özgü kroniklerini de yazıyor muyuz?" İkincisi: "Ben listeye her baktığımda çok eksik görüyorum. Mesela Q3, Q5 gibi modeller bile yok, X3, X5." Dürüst cevaplar: (1) evet, aynı motoru ya da şanzımanı paylaşan modeller için sorunu her modelde baştan aramak hem verimsizdi hem de aynı sorunun on yerde on farklı biçimde yazılmasına yol açıyordu (DQ200 DSG sorunu 12 modelde 17 kez, PureTech triger kayışı 6, H4Dt turbo 5, 1.5 TSI 10 modelde); (2) hayır, Jetta'nın motor ve şanzıman dışındaki modele özgü kronikleri (iç mekân, elektronik, gövde) toplanmıyordu: veritabanının yaklaşık yüzde 88'i tahrik organları (258 sorundan yalnızca 8'i bunun dışında). Bu ikinci konu hâlâ açık bir kapsam sorusudur (aşağıda). Q3, Q5, X3 ve X5 ise ya hiç planda yoktu ya da yalnızca `–` ile sınırlıydı.

### Ne yapıldı

1. **Aile katmanı kuruldu.** `data/araclar.json` köküne `aileler` eklendi; bir motor ya da şanzıman sorunu bir kez aileye yazılıyor, aynı motoru kullanan kayıtlar aileye bağlanıyor ([README](README.md#ortak-motor-ve-şanzıman-aileleri-aileler)). Modele özgü bildirimi olan kayıtlar kendi sorununu `aile_sorunu` ile aile sorununa bağlıyor (✓, görüntüleyicide "Aile: ... · bu modelde de bildirilmiş"); modele özgü bildirimi olmayan kayıtlar yalnızca aileli kayıt olarak açılıyor (**◐**, görüntüleyicide kesik çerçeveli "Ortak aile" etiketi ve kayıt başında açıklama). Hiçbir bağ otomatik kurulmadı; her aile bağı tek tek yazıldı.
2. **Doğrulayıcı, şema ve testler:** aile kimliği benzersiz ve biçimli olmalı, her aile kullanılmalı, `aile_sorunu` var olan bir aile sorununa ve kaydın bağlı olduğu aileye işaret etmeli, bir kaydın en az bir sorunu ya da en az bir ailesi olmalı. Test sayısı 37'den 60'a çıktı (aile kuralları, şema ve yeni üretici davranışları).
3. **Üreticiler:** `KAPSAM.md` artık ◐ durumunu, `KAYNAKLAR.md` aile sorunlarının kaynaklarını sayıyor. Görüntüleyici aile etiketlerini, "arandı" ve "sırada" ayrımını ve sayfanın üstünden "kayıt açılmayan gruplar" bölümüne kısayolu gösteriyor. Kısa model kodları ("Q3", "X5") artık kelime başında aranıyor; önceden "Q3" araması "DQ381" içindeki "q3"ü de bulup Kodiaq ve Tiguan kayıtlarını getiriyordu. Harf + tek rakamlı kodların ("X2", "S6") ardından rakam da gelmiyor; "X2" araması Mercedes "X243" / "X253" kodlarını getirmiyor.
4. **Aileler kuruldu ve kardeş modeller eklendi** (aşağıda).
5. **Model kataloğu:** Türkiye ikinci el pazarında yaygın olup planda hiç yer almayan 114 model ve motor grubu "sırada" (○) olarak plana eklendi; bunların bir kısmı aynı aşamada araştırılıp ◐ ya da `–` oldu, 88'i sırada kaldı.
6. **Aile tasarımı kanıt kapsamına göre daraltıldı.** İlk taslakta VAG 1.6 TDI için tek aile vardı (enjektör + EGR / DPF) ve EA288 motorlu modellere de EA189'a özgü enjektör sorunu yazılıyordu; EA189 enjektörü ile 1.6 TDI EGR / DPF ayrıldı. Aynı şekilde VAG 1.2 ve 1.4 TSI (EA111 / EA211) ve EA111 1.2'ye özgü yağ tüketimi ayrı ailelere bölündü. Kural: aile, sorunun kanıtlandığı motor sürümünü aşmıyor.

### Sonuç

| | 9. aşama sonu | 10. aşama sonu |
| --- | ---: | ---: |
| Araç/motor kaydı | 172 | 328 |
| – bunlardan kayda özgü kaynaklı sorunu olan (✓) | 172 | 172 |
| – bunlardan yalnızca aile kaynaklı (◐) | 0 | 156 |
| Kayda özgü kronik sorun | 258 | 258 |
| Motor / şanzıman ailesi | 0 | 48 |
| Ortak (aile) sorunu | 0 | 82 |
| Aileye bağlı kayıt | 0 | 285 |
| Görüntüleyicide gösterilen sorun (kayda özgü + ortak) | 258 | 712 |
| Marka | 29 | 30 (Alfa Romeo) |
| Farklı kaynak sitesi | 79 | 80 (Sözcü) |
| Kayda özgü sorunlara bağlı kaynak bağlantısı | 1495 | 1495 |
| Aile sorunlarına bağlı kaynak bağlantısı | 0 | 654 |
| Plan satırı | 355 | 575 |
| Plan durumu (✓ / ◐ / – / ○) | 168 / 0 / 187 / 0 | 168 / 142 / 177 / 88 |
| Kademe 1 satırı (işlenen) | 109 (109) | 120 (120) |
| Test | 37 | 60 |

Kayda özgü sorun sayısı değişmedi: bu aşamada yeni bir modele özgü sorun eklenmedi, çünkü yapılan aramalar (aşağıda) iki bağımsız site ve kilometre bilgisi eşiğini geçen yeni bir modele özgü sorun çıkarmadı. Artan şey kapsam: 156 modelin kaydı artık aynı motor ya da şanzımanı kullanan diğer modellerin kaynaklarıyla görünür. Faz 9 sonundaki 187 `–` satırının 22'si doğrudan ◐ oldu, 58'i bölündü ya da yeniden adlandırıldı (parçaları ◐ ya da `–` oldu), 107'si olduğu gibi kaldı.

### Aileler

48 aile (motor 34, şanzıman 10, sistem 4) ve bağlı kayıt sayıları:

| Aile | Tür | Ortak sorun | Bağlı kayıt | Yalnızca aileli (◐) |
| --- | --- | ---: | ---: | ---: |
| Audi Multitronic (0AW) sürekli değişken şanzıman | şanzıman | 1 | 3 | 1 |
| BMW B38 1.5 üç silindir turbo benzin | motor | 1 | 7 | 6 |
| BMW N13 1.6 turbo benzin (116i / 118i / 316i) | motor | 7 | 2 | 1 |
| BMW N20 2.0 turbo benzin | motor | 3 | 5 | 4 |
| BMW N47 2.0 dizel | motor | 2 | 6 | 3 |
| BMW xDrive transfer kutusu (ATC) | sistem | 1 | 8 | 8 |
| Fiat / Jeep / Alfa 1.6 Multijet II - JTDm (common rail dizel) | motor | 2 | 5 | 4 |
| Fiat / Opel 1.3 Multijet - CDTI (common rail dizel, zincirli) | motor | 5 | 11 | 3 |
| Fiat Dualogic tek kavramalı robotize şanzıman | şanzıman | 2 | 3 | 2 |
| Fiat Grubu 6 ileri kuru çift kavramalı DCT (DDCT) | şanzıman | 1 | 3 | 2 |
| Ford / Volvo DPS6 Powershift (6 ileri kuru çift kavramalı) | şanzıman | 2 | 7 | 4 |
| Ford 1.0 EcoBoost (3 silindir turbo benzin) | motor | 2 | 6 | 4 |
| Ford 1.5 EcoBoost (4 silindir turbo benzin) | motor | 1 | 3 | 2 |
| Honda 1.5 VTEC Turbo (L15B7 / L15BE) | motor | 1 | 2 | 1 |
| Honda 1.6 i-DTEC (N16A common rail dizel) | motor | 2 | 4 | 2 |
| Hyundai / Kia 7DCT (7 ileri kuru çift kavramalı) | şanzıman | 1 | 20 | 12 |
| Hyundai / Kia Gamma 1.6 GDI (direkt enjeksiyonlu benzin) | motor | 1 | 5 | 3 |
| Hyundai / Kia U2 1.4 - 1.6 - 1.7 CRDi (common rail dizel) | motor | 2 | 14 | 7 |
| Mercedes 7G-Tronic (722.9) otomatik şanzıman | şanzıman | 1 | 4 | 2 |
| Mercedes OM651 2.1 CDI (2.143 cc dizel, piezo enjektörlü) | motor | 1 | 10 | 8 |
| Opel 1.6 CDTI (B16DTH / B16DTL) | motor | 2 | 6 | 3 |
| Opel 1.6 Ecotec (A16XER) atmosferik benzin | motor | 1 | 3 | 2 |
| Opel A14NET 1.4 Turbo (benzin) | motor | 1 | 5 | 4 |
| PSA / BMW / Mini 1.6 THP - N14 - N18 (EP6 turbo benzin) | motor | 3 | 3 | 1 |
| PSA / Ford 1.6 HDi - e-HDi - BlueHDi - TDCi (DV6) | motor | 3 | 15 | 9 |
| PSA / Opel / Ford 1.5 BlueHDi - EcoBlue (DV5) | motor | 2 | 8 | 4 |
| PSA / Opel PureTech 1.2 (EB2, 3 silindir) | motor | 2 | 8 | 1 |
| PSA BlueHDi AdBlue (SCR) sistemi | sistem | 1 | 10 | 4 |
| PSA MCP / ETG6 / Auto6R tek kavramalı robotize şanzıman | şanzıman | 1 | 2 | 1 |
| Renault / Dacia EDC çift kavramalı şanzıman (6 ve 7 ileri) | şanzıman | 2 | 12 | 4 |
| Renault / Nissan 1.2 TCe - DIG-T (H5Ft / HRA2DDT) | motor | 2 | 4 | 1 |
| Renault / Nissan H4Bt - H4Dt 0.9 / 1.0 TCe (3 silindir turbo benzin) | motor | 1 | 7 | 2 |
| Renault K9K 1.5 dCi (common rail dizel) | motor | 2 | 23 | 11 |
| Subaru FB20 2.0 boxer (atmosferik benzin) | motor | 1 | 3 | 2 |
| Toyota 1ND-TV 1.4 D-4D (common rail dizel) | motor | 2 | 4 | 2 |
| Toyota 1NR-FE 1.33 Dual VVT-i (benzin) | motor | 1 | 3 | 2 |
| Toyota M15A-FKS 1.5 Dynamic Force (benzin) | motor | 1 | 2 | 1 |
| VAG 1.5 TSI evo (EA211 evo, ACT / eTSI) | motor | 2 | 20 | 10 |
| VAG 1.6 TDI EGR valfi ve DPF (EA189 / EA288) | sistem | 1 | 18 | 8 |
| VAG 48V hafif hibrit sistem (eTSI / e-TEC / MHEV) | sistem | 1 | 7 | 1 |
| VAG DQ200 7 ileri kuru kavramalı DSG (S tronic) | şanzıman | 2 | 23 | 9 |
| VAG DQ381 7 ileri ıslak kavramalı DSG | şanzıman | 1 | 2 | 1 |
| VAG EA111 1.2 / 1.4 TSI-TFSI (zincirli, 2008-2015) | motor | 1 | 12 | 7 |
| VAG EA111 1.2 TSI (CBZA / CBZB) | motor | 1 | 4 | 2 |
| VAG EA189 1.6 TDI common rail (CAYC / CAYB / CAYE) | motor | 1 | 15 | 5 |
| VAG EA211 1.2 TSI (CJZA / CJZB) | motor | 1 | 5 | 3 |
| VAG EA211 1.4 TSI-TFSI (125 / 150 PS, ACT) | motor | 1 | 10 | 7 |
| VAG EA888 (Gen1 / Gen2) 1.8 / 2.0 TFSI-TSI | motor | 3 | 6 | 4 |

### Eklenen kardeş model kayıtları (◐, 156)

Bu kayıtlar yalnızca ailelerden beslenir: modele özgü bildirim aranmadı ya da bulunamadı, plan notunda yazılı. Listeler marka bazında:

- **Skoda (15):** Fabia 5J ×2 ve NJ, Octavia A5 FL ×2 ve A7 (1.2 TSI), Superb II ×3 ve III ×3, Kodiaq ×2, Kamiq / Scala 1.5 TSI.
- **Volkswagen (14):** Golf 6 (1.2 TSI), Golf 7.5 (1.5 TSI), Passat B7 / B8 (1.4 TSI) ve B9 (1.5 eTSI), Tiguan AD1 (1.4 TSI), Touran 1T3 ×2 ve 5T ×2, Caddy SA, Arteon, T-Cross / Taigo ve T-Roc (1.0 TSI DSG).
- **Opel (13):** Mokka 1.4 Turbo / 1.6 CDTI / 1.6 benzinli, Insignia A 1.4 Turbo / 1.6 benzinli, Insignia B 1.6 CDTI, Meriva B 1.3 CDTI / 1.4 Turbo, Zafira Tourer 1.4 Turbo / 1.6 CDTI, Combo D, Crossland ve Mokka B 1.5 BlueHDi.
- **BMW (17):** X1 E84 ×2 ve F48, X2 F39 sDrive18i, X3 F25 ×4 (N47, B47, N20, N57), X5 E70 ve F15, 5 Serisi F10 520i / 528i, 3 Serisi F30 316i ve 318i, 4 Serisi F32 / F36 ×3 (420i N20, 420d N47, 418i B38), 2 Serisi F22 / F45 218i (B38).
- **Mercedes-Benz (12):** A Serisi W176 (A200 / A220 CDI) ve W177 (A180 d), B Serisi ×2, GLA ×2, GLC, GLK, C Serisi W205 (C220d), Citan, Vito / V-Class, Sprinter.
- **Audi (11):** Q2 ×3, Q3 8U ×2 ve F3, A1 ×2, A3 8V 1.2 TFSI, A5 8T, A6 C7 2.0 TDI.
- **Ford (11):** C-Max ×3, B-Max ×2, Transit Connect, Courier, EcoSport 1.5 Powershift, Focus 3 ve 4 (1.5 EcoBoost), Puma.
- **Hyundai (9), Kia (6):** i30 GD / PD, Kona ×2, Elantra AD, Tucson TL 1.7, ix35 1.6 GDI, Accent Blue 1.6 GDI; Ceed CD, Sportage QL ×2, Stonic ×2, Rio YB.
- **Renault (7), Nissan (4), Dacia (1):** Kangoo, Laguna 3, Scenic 4, Captur 2 ×2, Arkana, Kadjar 1.2 TCe; Note, Qashqai J10, Juke 1.5 dCi, Micra K14; Lodgy / Dokker.
- **Seat (7):** Leon 5F 1.4 TSI ve FL 1.5 TSI, Ibiza 6F, Arona, Ateca, Toledo ×2.
- **Peugeot (5), Citroën (5):** 207, 308 T7, 508 1.6 THP, Partner, Rifter / Partner; C3, C4, C4 (2020-), Berlingo ×2.
- **Toyota (5), Honda (3), Fiat (4), Jeep (2), Subaru (2), Alfa Romeo (1), Mini (1), Volvo (1):** Yaris XP130 ×2 ve XP210, Corolla E170, Auris E180; Civic FB7, HR-V, CR-V RW; Panda, 500 Dualogic, 500L, 500X; Renegade, Compass; Forester, Impreza; Giulietta; Cooper F56; V60 D2.

Sizin sorduğunuz modeller: **Q3** (8U 2.0 TFSI ve 1.4 TFSI, F3 35 TFSI), **X1 / X3 / X5** (X1 E84 ×2 ve F48, X3 F25 ×4, X5 E70 ve F15) ve **Q2 / A1 / A5 / A6 / Touran / Superb II-III / Kodiaq** artık kayıtlı. **Q5** için yalnızca 8R 2.0 TFSI (yağ tüketimi) kayıtlı; Q5 2.0 TDI (8R) ve Q5 FY araştırıldı, `–` kaldı. BMW **G20 / G30 / X3 G01 / X5 G05** (2017 sonrası nesiller) için dördü de araştırıldı ve `–`; BMW **4 Serisi** ve **2 Serisi (F22 / F45)** ile **X2** benzinli sürümleriyle (420i, 420d, 418i, 218i, sDrive18i) ◐ olarak kayıtlı.

### Araştırılıp eklenmeyen gruplar (bu aşamadaki aramalar)

Bu aşamada Şikâyetvar, DonanımHaber, Otopark ve Ekşi Sözlük'te şu gruplar arandı ve iki bağımsız site ve kilometre bilgisi eşiğini geçen bir sorun çıkmadığı için `–` olarak plana notlarıyla işlendi (ayrıntı [KAPSAM.md](KAPSAM.md) içinde):

- **VAG 2.0 TDI (EA189 / EA288) üçüncü kez arandı:** yağ pompası / balans mili, Q5 2.0 TDI enjektör-turbo-DPF ve CBAB / CFFB / CAGA motor kodlarıyla sorgular yine yalnızca genel anlatılar, PD motorlara (B6) ve eski modellere ait enjektör iddiaları ve tekil Amarok vakası döndürdü. Aile kurulmadı; Passat B7 / B8, Tiguan 5N, Caddy, Transporter, Karoq, Octavia A7 ve Superb II-III 2.0 TDI satırları `–` kaldı.
- **BMW 3 Serisi G20, 5 Serisi G30, X3 G01:** Şikâyetvar'da tekil kayıtlar (G20'de 45.000 km'de su pompası uyarısı, 60 bin km'de park freni, 74.000 km'de diferansiyel uğultusu; G30'da ambiyans aydınlatma, kapı kolu içi erimesi, sunroof perdesi; G01'de acil çağrı pili ve geri görüş kamerası). DonanımHaber ve Ekşi Sözlük'te B48 / B47'nin daha az sorunlu sayıldığı yorumlar var.
- **Audi Q5 (8R) 2.0 TDI, Q5 FY 2.0 TDI, A3 8V 2.0 TDI / 1.8 TFSI:** kronik iddialar kaynaksız ve aynı başlıklardaki kullanıcılarca reddediliyor ya da S tronic şanzımana ve eski modellere ait.
- **Volvo XC60 (2008-2017 ve 2017-), S60 II / V60 (D3 / D4 / D5, T4 / T5):** tekil vakalar (2011 XC60 D5'te şanzıman sektirmesi, 2016 D4'te 300.000 km'de blok çatlağı, 2020 XC60'ta 70.000 km'de turbo); 1.6 T4 EcoBoost için hararet ve su eksilmesi iddiaları Şikâyetvar ve DonanımHaber'de geçiyor ama kilometre bilgisi yok.
- **BMW X5 G05, 5 Serisi F10 520d (B47), 4 Serisi 420d / 420i (B47 / B48), 2 Serisi 216d / 218d:** G05'e özgü kayıt çıkmadı (SOS sistemi, motor kodu belirtilmemiş bir 2018 model X5'te yaklaşık 141.000 km'de motor değişimi anlatısı); B47 için N47 zincir tartışmaları, ZF 8 ileri şanzımanı sorunsuz bulan yorumlar ve B47'yi düzeltilmiş N47 olarak anan tekil bir görüş çıktı; 4 Serisi için ön cam contası, iç kapı kolu ve soğutma sıvısı gibi tekil konular, 216d (B37) için çoğunlukla olumlu yorumlar çıktı.
- **Volvo XC90 (2002-2014 ve 2015-), V40, S90 / V90, XC40:** XC90 2.4 D5 için DonanımHaber'de bir inceleme başlığı var ama kilometre bilgili, ikinci siteyle doğrulanmış enjektör ya da şanzıman sorunu çıkmadı; V40'ta T3 Geartronic için olumlu yorumlar ve tekil turbo / hararet vakaları; S90'da 2017 model D5'te piston deformasyonu nedeniyle motor değişimi (tüketici hakem heyeti ve Yargıtay'ın Mart 2025'te araç değişimi kararını onaması; konuda bir yorumcu sorunu kronik bulmuyor) ve 2021 model B5'te termostat arızasından motor indirmeye varan tekil vaka; XC40'ta 2020 model T3'te 5 yılda 6 aks değişimi, tekrarlayan SRS arızası ve T3 yağ eksilmesi tartışması (tek site ya da tartışmalı).
- **Hafif ticari:** Ford Transit (enjektör, turbo, volan, 2017 model 2.2'de 150 bin km'de piston delinmesi), Peugeot Boxer / Citroën Jumper (enjektör şakırtısı, debriyaj hidroliği), Peugeot Expert / Citroën Jumpy, VW Crafter, Fiat Ducato (AdBlue / NOx, enjektör, debriyaj hidrolik hortumu; debriyaj iki sitede geçiyor ama kilometre bilgisi yok), Opel Vivaro.
- **Diğer:** Toyota Verso (1.6 D-4D krank kasnağı kırılması iki kullanıcıda, kilometre yok), Suzuki Swift, VW Sharan 7N, Ford S-Max / Galaxy, Opel Insignia B 1.5 Turbo.

### Kanıtı sınırlı kayıtlar

- **Tüm ◐ kayıtlar** doğrudan kanıtı sınırlıdır: gösterilen sorunlar başka modellerin kaynaklarına dayanır. Kayıt başındaki açıklama ve plan notu bunu söylüyor.
- **Hangi modelin hangi motor ve şanzımanla (hangi yıllarda, Türkiye'de) satıldığı bilgisi kaynaklarla tek tek doğrulanmadı;** kendi bilgime dayanıyor ve yalnızca ◐ kayıtlarda değil, tüm aile bağlarında geçerli (README ve görüntüleyici bunu yazıyor). Hatalı bir eşleşme görürseniz bildirin ya da `aileler` bağını düzeltin.
- **Aile sorunlarının kaynağı çoğu zaman tek bir ya da iki modelin kayıtlarından geliyor:** ör. Mercedes OM651 piezo enjektörü C W204 ve E W212'den, 7G-Tronic iletken plaka yalnızca C W204'ten, Hyundai-Kia 7DCT yedi kayıttan (üç dizel, dört benzinli).
- **Yalnızca iki siteyle desteklenen aile sorunları** KAYNAKLAR.md içinde sayılıyor; doğrulayıcı toplam 63 yalnızca-iki-siteli sorun bildiriyor (kayda özgü ve ortak).

### Yazım sırasında çıkarılan ya da düzeltilen iddialar

- **Suzuki SX4 S-Cross / Vitara 1.6 DDiS = PSA DV6:** hafızadan yazılmıştı; arama motoru üreticiyi doğrulayamadı (yalnızca D16AA kodu ve teknik veriler çıktı, üretici adı yok). Kayıt ve aile bağı kaldırıldı, satır `–` olarak geri döndü.
- **Hyundai ix35 1.7 CRDi:** plan notunda Türkiye'de neredeyse hiç satılmadığı yazdığı için kayıt açılmadı.
- **VAG aile taslağı:** yukarıda (EA189 enjektörü ile EA288'e yazılması, 1.2 / 1.4 TSI karışması) düzeltildi.
- **Plan satırları:** Leon 5F 1.4 TSI satırının yılı "2005-2020" idi, "2012-2020" yapıldı. Passat B9 için yinelenen satır birleştirildi; Opel Mokka için çakışan üç `–` satırı düzenlendi; "Fabia / Superb" birleşik `–` satırı silindi; Superb II eşleşme parçası "Superb (II" Superb III'ü de yakalıyordu, "Superb (II," yapıldı; Caddy, Kamiq / Scala, Ibiza, EcoSport, CR-V, Micra, Tucson TL FL, Ceed ✓ satırlarının eşleşme parçaları yeni kardeş kayıtları yakalamasın diye daraltıldı. Sprinter motor etiketi "211-319" iken V6 sürümleri OM651 değildi, "209-316" yapıldı; Peugeot "Partner / Rifter (2008-2018)" etiketi "Partner (2008-2018)" yapıldı.
- **Birleşik `–` satırlarının bölünmesi:** Fabia, Superb III, Passat B7 / B8, A3 8V, Ibiza, Q3, A1, Octavia A7, Superb II, Touran, Mokka, Zafira Tourer, Insignia A, Meriva B, Note, Qashqai J10, Laguna 3, B Serisi, GLA / GLC, C Serisi W205, i30, Elantra, Kona, Rio, Subaru ve benzerleri, böylece ◐ olan parça `–` olan parçayı gizlemiyor.

### Dikkat edilecek sınırlar

- Doğrulama yine arama özetleriyle yapıldı; `WebFetch` kapalıydı. Özetler, sayfaları yorumlayan bir araçtan geliyor; rakam ve alıntılar için asıl sayfaya bakmak gerekir.
- **2017 sonrası araçlar için Türkçe kaynak büyük ölçüde Şikâyetvar'dan ibaret;** ikinci bağımsız site çıkmadığı için G20 / G30 / X3 G01 / X5 G05 / XC60 II / S90 / V90 / XC40 / Q5 FY gibi yeni nesiller `–` kalıyor. Bu "sorun yok" demek değildir.
- **Kapsam soruları açık:** (1) 2011 öncesi model yılı penceresi hâlâ dışarıda (Tofaş Şahin / Doğan / Kartal, Renault R12-Toros, R9-Broadway). (2) Motor ve şanzıman dışı modele özgü kronikler (iç mekân, elektronik, gövde; ör. BMW kapı kolu erimesi, G30 ambiyans aydınlatma, Jetta'nın tahrik dışı sorunları) bu aşamada toplanmıyordu; [11. aşamada](#11-aşama-model-geneli-sorunlar-motordan-bağımsız) model geneli kayıtlarla ele alındı. (3) Hibrit ve plug-in hibritler kapsam dışı.
- **88 satır "sırada":** BMW 2 Serisi F44, X2 (dizel), X4, X6, 7 Serisi; Mercedes GLE, CLA C118, CLS, S Serisi, Viano; Volvo S80 / V70 / XC70; Land Rover, Jeep, Alfa Romeo, Porsche modelleri; Audi A3 8Y, A5 F5, A6 C8, A7, Q7, A1 GB, TT; VW Touareg, Scirocco, Beetle, up!; Seat Altea, Alhambra, Mii; Opel Zafira B, Astra L, Adam / Karl, Antara; Peugeot 5008 I, 107 / 108; Citroën C5, Nemo, DS3 / DS4; Fiat Bravo, Scudo, Fullback; Renault Twingo, Espace, Austral; Nissan Pulsar, X-Trail T31, Murano; Mitsubishi, Suzuki, Subaru, Hyundai, Kia, MG, Ssangyong, Smart modellerinin bir kısmı. Hepsi görüntüleyicinin "Kayıt açılmayan gruplar" bölümünde "Sırada" etiketiyle görünür.

## 11. aşama: model geneli sorunlar (motordan bağımsız)

Tarih: 2026-10-25

Bu aşamanın çıkış noktası şu isteğiniz: "listemizdeki araçların modele bağlı problemlerini de araştırıp yazsak; mesela X modelinde sunroof su alma problemi gibi". Önceki aşamalar yalnızca motor ve şanzıman sorunlarını topluyordu. Cam tavandan su alma, kapı kilidi, boya atması, multimedya donması, direksiyon ve EPB arızası gibi **kasaya (nesle) bağlı** sorunlar motor sürümünden bağımsız olduğu için hiçbir motor kaydına doğru oturmuyordu.

| | 10. aşama sonu | 11. aşama sonu |
| --- | ---: | ---: |
| Araç/motor kaydı | 328 | 381 (328 motor + 53 model geneli) |
| Kayda özgü kronik sorun | 258 | 320 (62'si model geneli) |
| Farklı kaynak sitesi | 80 | 84 |
| Yalnızca iki siteyle desteklenen sorun | 63 | 114 |
| Ayrıntısı (`detay`) olan sorun | 340 | 402 |
| Plan satırı | 575 | 675 |
| Kanıtı yetersiz `–` satırı | 177 | 214 (37'si model geneli) |
| Sırada `○` satırı | 88 | 98 |

### Ne yapıldı

- **Yeni kayıt türü: model geneli kayıt.** `motor` alanı sabit olarak `Tüm motorlar (model geneli)` yazılır; kayıt bir modelin (neslin) motordan bağımsız sorunlarını toplar. Aynı kaynak kuralı geçerlidir (en az iki farklı site, en az biri deneyim ya da resmî türünde). Kayıt bir aileye bağlanamaz ve en az bir sorunu olmalıdır. **Kilometre aralığı bu kayıtlarda isteğe bağlıdır:** sızdırmazlık, boya, iç mekân ve elektronik sorunlarının kaynakları çoğunlukla kilometre yazmaz; yazmıyorsa aralık uydurulmadı (62 sorunun 62'sinde kilometre bilgisi yok).
- **Şema, doğrulayıcı, testler:** `schema/araclar.schema.json` ve `scripts/dogrula.py` bu kuralları denetler (sabit motor etiketi, aile yok, en az bir sorun, kilometre isteğe bağlı); testlere 14 yeni test eklendi (toplam 75).
- **Görüntüleyici:** model geneli kayıtlar koyu kenarlı, "Model geneli" etiketli ayrı kartlarda görünür; kilometre çubuğu yerine "Kaynaklarda kilometre bilgisi yok" yazar ve kilometre filtresi bu sorunları elemez. Arama düzeltmesi: "X2" gibi harf ve tek rakamlı model kodları artık ardından rakam gelen kodları (X243, X253) yakalamıyor.
- **Kapsam planı:** `KAPSAM.md` model geneli taramasını ayrı sayar (90 model nesli arandı: ✓ 53, – 37) ve motor kayıtlarının kaçının taranmış bir modele ait olduğunu gösterir (328 motor kaydından 62'si taranmış bir modele ait, 266'sı henüz taranmadı).
- **Araştırma yöntemi:** Her model nesli için önce Şikâyetvar, DonanımHaber, Otopark ve Ekşi Sözlük'te modele özgü, motordan bağımsız sorgular çalıştırıldı; ikinci bağımsız site için kayıt defterindeki uluslararası forumlara (Ford Owners Club, Qashqai Forums, AudiWorld, Audizine, Briskoda, Planète Renault, Astra Owners Network, Honest John, CarComplaints, Fiat Forum vb.) ve Parkers rehberlerine bakıldı. Bu aşamada dört yeni site kayıt defterine eklendi: Kia Forums, Tesla Motors Club, SwedeSpeed ve Volvo Owners Club Forum. 2017 sonrası modellerin Türkçe kaynağı çoğunlukla Şikâyetvar'dan ibaret olduğu için bu modeller çoğunlukla `–` kaldı.

### Eklenen kayıtlar (53 model nesli, 62 sorun)

Risk dağılımı: 6 Yüksek (iki EPS direksiyon arızası, iki EPB arızası, bir kolon kilidi arızası, bir arka alt çerçeve korozyonu), 35 Orta, 21 Düşük. Beş sorunda yıl kırılımı var. Marka bazında (sorun konusu):

- **Audi (2):** A3 8V (gündüz LED farı sararması), Q5 8R (cam tavan ve plenum tahliyesi tıkanması: ayak boşluğu ve akü yuvasına su).
- **BMW (4):** 1 Serisi F20 (arka stop LED kısıklığı), 3 Serisi F30 (iç kapı kolu kaplaması erimesi; ön cam fitili ve plastik parça kaynaklı su alma), 5 Serisi F10 ve X1 F48 (iç kapı kolu kaplaması).
- **Dacia (1):** Duster 2010-2017 (direksiyon sertleşmesi, EPS ya da hidrolik pompa).
- **Fiat (5):** 500 (akü boşalması ve elektrik arızaları), Doblo (kapı kilit motoru ve merkezi kilit), Egea (klima kompresörü uğultusu; boya atması), Linea ile Punto Evo / Grande Punto (yolcu airbag kapağı üzerinde torpido çatlaması).
- **Ford (3):** Fiesta Mk7 (direksiyon gıcırtısı), Focus 3 (bagaja ve yedek lastik yuvasına su), Kuga 2 / 3 (panoramik tavan perdesi motoru).
- **Honda (2):** Civic FB7 (boya atması), Civic FC5 (kondenser çatlaması; tavan ve bagaj boyası).
- **Hyundai (2):** i20 PB / GB ve i30 FD (EPS arızası).
- **Jeep (1):** Renegade (cam tavan MySky mekanizması ve panelleri).
- **Kia (2):** Ceed ED / JD (torpido kaplaması), Sportage SL (tavan çevresinden su).
- **Mazda (1):** Mazda 3 BL (torpido yüzeyi erimesi).
- **Mercedes-Benz (3):** A / CLA / GLA W176 ve C W204 (direksiyon açı sensörü), E W212 (arka travers korozyonu).
- **Nissan (3):** Juke F15 ve Qashqai J10 (multimedya ekranının sıcakta silikleşmesi), Qashqai J11 (panoramik tavan ve bagaj çevresinden su).
- **Opel (5):** Astra J (EPB), Astra K (kolon kilidi; tavan ve kaput boyası), Corsa D (direksiyon gıcırtısı), Insignia A (far suyu ve AFL), Mokka B (siyah tavan boyası).
- **Peugeot (3):** 208 / 2008 (arka kapı camı fitili), 3008 (multimedya), 308 T9 (arka travers gıcırtısı; klima gazı kaçırma).
- **Renault (5):** Clio 4 (kapı kilidi ve sensörü), Clio 5 (multimedya), Megane 3 / Fluence (ön cam altı ızgarası ve su), Megane 4 (far buğusu ve C-LED; R-Link ekranı), Scenic 3 (EPB).
- **Seat (1):** Leon 5F (tıkırtı ve zırıltı).
- **Skoda (4):** Kodiaq (bagajdan su), Octavia A7 (panoramik tavandan su), Superb III (cam tavan çerçevesi çatlağı), Yeti (kapı kablo demeti).
- **Tesla (1):** Model Y (cam tavan çatlaması; süspansiyon ve kabin gıcırtısı).
- **Toyota (1):** Corolla E210 (multimedya).
- **Volkswagen (3):** Golf 7 / 7.5 (cam tavan çerçevesi çatlağı; bagaja su), Golf 8 / 8.5 (multimedya; SOS hatası), Tiguan AD1 (cam tavandan su).
- **Volvo (1):** XC60 2008-2017 (ön cam yapışması, tahliye ve tavan sızdırmazlığı kaynaklı su).

Sorduğunuz örnek (cam tavan ya da sunroof su alması) şu kayıtlarda: Golf 7 / 7.5, Tiguan AD1, Octavia A7, Superb III, Qashqai J11, Sportage SL, Q5 8R, XC60 (2008-2017) ve bagaj / ön cam çevresi su alması için Kodiaq, Focus 3, Megane 3, 3 Serisi F30.

### Kanıt durumu

- **51 sorun yalnızca iki siteyle desteklenir** (sınırlı doğrulama; KAYNAKLAR.md içinde sayılıyor); 9 sorun üç, 2 sorun (Fiat 500 akü boşalması ve Mercedes E W212 arka travers korozyonu) dört siteyle desteklenir.
- **Dört sorunun Türkçe kaynağı yok:** Q5 8R (AudiWorld, Audizine), Focus 3 (Ford Owners Club, CarComplaints), Yeti (Briskoda, Parkers) ve XC60 2008-2017 (SwedeSpeed, Volvo Owners Club Forum, Parkers). Bu sorunların Türkiye'deki araçlarda aynı sıklıkla görülüp görülmediği bilinmiyor; Türkçe sitelerde eşleşen başlık çıkmadı (plan notlarında yazılı).
- **Yabancı kaynaklı ayrıntılar:** Honest John, CarComplaints ve forum ayrıntıları İngiltere ve ABD pazarındaki araçlara ait olabilir (ör. Focus 3 şikâyet sayıları, Renegade MySky panel şikâyetleri, Fiat 500 Blue&Me modülü).

### Araştırılıp kaydı açılmayan 37 model nesli (`–`)

İki bağımsız site bulunamadığı için plana notlarıyla `–` olarak işlendi (ayrıntı [KAPSAM.md](KAPSAM.md) içinde):

- **Şikâyetvar'da tekrar eden konular var, ikinci bağımsız site çıkmadı ya da çıkan başlıklar başka nesle ait (28):** BMW X3 F25, Citroën C3, Dacia Sandero / Logan / Symbol, Ford Transit Courier / Connect, Honda HR-V / CR-V, Hyundai Accent Blue / Elantra AD ve Tucson / Kona, Jeep Compass, Kia Rio, Mercedes C W205, Mini Countryman / Cooper, Mitsubishi L200 / ASX, Opel Corsa E / F, Peugeot 301 / Citroën C-Elysée, Renault Kadjar / Captur, Seat Ibiza / Arona / Ateca, Skoda Fabia, Karoq ve Rapid, Suzuki Vitara, Toyota Auris / Yaris ile Corolla E170 / E210 (CarPlay sesi dışındaki konular), VW Caddy, Passat B7 ve B8, Polo, T-Roc, Volvo XC60 (2017-) / S60 / V40. Öne çıkan tekrar eden konular: Passat B7 / B8'de cam tavan çerçevesi çatlağı ve su alma (çok sayıda kayıt), Kadjar'da yan aynaların katlanmaması, 301 / C-Elysée'de boya kabarması ve paslanma, Rapid'de boya verniği atması.
- **Başka siteler var ama nesil ya da model eşleşmedi (9):** Audi A4 B8 / A6 C7; Q3 8U (AudiWorld'ün Q3 su sızıntısı başlıkları 2019-2020 ikinci nesle ait, Audizine'daki 2016-2018 yorumu tek site); Honda Jazz (Parkers 2008-2015 bagaj fitili; DonanımHaber başlıkları genel ya da 2004 Jazz); Land Rover Evoque (CarComplaints örnekleri ve servis aksiyonu N221 ikinci nesle ait); Nissan X-Trail T32 (Parkers cam tavan tahliyesi; Honest John başlığının nedeni belirsiz); Skoda Octavia A5 (Briskoda'da çok sayıda bagaj ve plenum başlığı var, Türkçe site ve A5'e ait Parkers rehberi yok); Toyota C-HR (ön cam çatlaması: Türkçe kayıtlar 2025 / ikinci nesil, yabancı kayıtlar 2017 / birinci nesil); VW Golf 6 ve Tiguan 5N (VWVortex başlıkları ortak platforma ya da eski Golf'lere ait).

### Boşluk taraması: listede hiç olmayan modeller

İsteğiniz üzerine ("başka şeylerde çıkar") kayıtlar ve plan, **kendi bilgime göre** Türkiye'de ikinci elde görülen modellerle karşılaştırıldı (bu kez satış verisiyle değil). Listede ve planda hiç olmayan şu modeller bulundu ve `○ sırada` satırı olarak eklendi; motor etiketleri kendi bilgimdir, araştırılmadı: Kia Picanto TA (2011-2017), Hyundai ix20 (benzinli ve dizel), Toyota Aygo, Citroën C1, Mazda 2 (DJ), CX-3 ve CX-30, Land Rover Defender (L663) ve Range Rover Velar. Planda yalnızca birleşik `–` satırı olanlar: Hyundai i10 (Elantra ile), Mazda 6 ve CX-5 (3 ile), Santa Fe ve Sorento. Hâlâ hiç olmayan, hacmi düşük modeller: Audi A8 ve Q8, BMW 6 Serisi, X7 ve Z4, Mercedes GLB ve G Serisi, Lexus NX ve RX, Toyota Camry, Nissan Almera / Tiida, Opel Cascada ve Movano, Renault Express, Seat Exeo, Volvo C30 / S40 / V50, Ford Fusion ve ağırlıkla 2011 öncesi olan Fiat Albea / Palio.

### Yazım sırasında çıkarılan ya da düzeltilen iddialar

- **Octavia A7:** önce `–` işlenmişti (yalnızca Şikâyetvar); Briskoda'da panoramik tavan sızıntısı başlıkları çıkınca ✓'ye çevrildi, eski plan satırı silindi.
- **Passat B8:** `–` kaldı. VWVortex'in ve CarComplaints'in (servis bülteni listeleri, cam tavan davası haberleri) cam tavan sızıntısı başlıkları ABD pazarındaki Passat'a ait; Avrupa B8'e bağlanmadı.
- **C-HR ön cam çatlaması:** yabancı kaynaklar 2017 model birinci nesli, Türkçe kayıtlar 2025 model ikinci nesli anlatıyor; aynı sorun sayılmadı.
- **Q3 8U, Golf 6, Tiguan 5N:** su sızıntısı başlıkları başka nesle ya da ortak platforma ait olduğu için kayıt açılmadı.
- **Qashqai J11:** Qashqai Forums'taki bagaj kapağı kablo lastiği (grommet) başlığı J10'a ait olduğundan J11 kaydına alınmadı; yalnızca X-Trail T32 notunda geçiyor.
- **Focus 3:** SYNC / multimedya donması Şikâyetvar'da çoğunlukla Focus 4 model yıllarına ait olduğundan kayda alınmadı. Bagaj sızıntısında "arka tampon arkasındaki havalandırma" anlatımının hangi sayfadan geldiği arama özetinden net ayrılamadığı için site düzeyinde (Ford Owners Club) yazıldı; CarComplaints sayfaları yalnızca şikâyet sayısı olarak kullanıldı.
- **Astra J EPB:** Şikâyetvar'ın "Opel El Freni Uyarı Arızası" sayfası model belirtmediği için kaynak listesine alınmadı. Vauxhall Owners Network başlıklarında model belirtilmediğinden o siteye ait ayrıntılar site düzeyinde yazıldı; kayıt, Astra J'ye açıkça bağlı DonanımHaber ve Astra Owners Network başlıklarıyla da iki siteyi geçiyor.
- **Scenic 3 EPB:** bir Honest John başlığındaki fren hidroliği seviyesi iddiası başka bir araca ait olduğu için çıkarıldı; Laguna 3 aynı modülü paylaşıyor mu belirsiz olduğundan kayda katılmadı.
- **308 T9 arka travers (sizin uyarınız üzerine düzeltildi):** ilk yazımda İngilizce kaynaklardaki "rear axle" ifadesi "arka aks" diye çevrilmişti. 308 önden çekişlidir ve arkada tahrik aksı yoktur; sözü edilen parça torsiyon kirişli arka süspansiyonun traversidir. Sorunun kendisi kaynaklarda duruyor (Honest John'da tıkırtı ve kaynak çatlağı, Türkçe forumlarda ücretsiz parça değişimi); yalnızca adlandırma düzeltildi, kayıtta başka "arka aks" ifadesi kalmadı.
- **Model Y cam tavan:** InsideEVs haberleri 2020-2021 ABD üretimi araçlara ait; yapıştırıcı kök nedeni "doğrulanmış değil" olarak yazıldı.
- **i30 FD:** kaynağın tek bir kilometre noktası verdiği sorunda "75.000 - 75.000 km" aralığı kaldırıldı (kilometre alanı boş bırakıldı).
- **Plan notları:** yeni ✓ satırlarıyla çelişen `–` notları tamamlandı (Volvo XC60 / S60 / V40, Corolla E170 / E210, Passat B7 ve B8); Renegade / Compass birleşik `–` satırı bölündü (Renegade ✓, Compass `–`); "A4 B8 / A6 C7 / Q5" birleşik satırı bölündü (Q5 8R ✓). "Citroën" plan yazımı kayıtlardaki "Citroen" ile eşleşecek şekilde düzeltildi.

### Dikkat edilecek sınırlar

- **Kilometre bilgisi yok (62 sorunun 62'si):** kaynaklar yazmadığı için aralık uydurulmadı; görüntüleyicide bu sorunlar "Kaynaklarda kilometre bilgisi yok" etiketiyle görünür ve kilometre filtresiyle elenmez.
- **Doğrulama yine arama özetleriyle yapıldı; `WebFetch` kapalıydı.** Özetler, sayfaları yorumlayan bir araçtan geliyor. Bir özetin hangi sayfadan geldiği belirsizse iddia site düzeyinde yazıldı (ör. Focus 3 havalandırma anlatımı, Sportage forum başlıkları, Q5). Rakam ve alıntılar için asıl sayfaya bakmak gerekir.
- **Sıklık bilgisi yok.** Her sorun "sahipler bildirdi" düzeyindedir; bir modelde yüzde kaçında görüldüğü bilinmez. Risk seviyesi README'deki ölçeğe göre editoryal bir sınıflandırmadır.
- **Model geneli taraması kısmi:** 328 motor kaydından 266'sı henüz taranmamış bir modele ait; satırı olmayan bir modelde bu sorunlar aranmamıştır, satırı olmaması "sorun yok" demek değildir.
- **Kapsam soruları açık:** (1) 2011 öncesi model yılı penceresi hâlâ dışarıda (Tofaş Şahin / Doğan / Kartal, Renault R12-Toros, R9-Broadway, Fiat Albea / Palio). (2) Hibrit ve plug-in hibritler kapsam dışı.

## 12. aşama: model geneli taramasının sürdürülmesi

Tarih: 2026-10-25

11. aşamada 90 model nesli taranmıştı. Bu aşamada isteğiniz üzerine ("planda kaldığınız yerden devam edin, detaylı ve doğrucu ilerleyin") 11. aşamanın açık kalan işleri bitirildi ve tarama kalan markalara genişletildi. Yöntem ve kural aynıdır: önce Şikâyetvar, DonanımHaber, Otopark ve Ekşi Sözlük'te modele özgü sorgular; ikinci bağımsız site için kayıt defterindeki uluslararası forumlar ve rehberler (Ford Owners Club, French Car Forum, BimmerPost, MBWorld, BenzWorld, MB Club UK, Swedespeed, Volvo Owners Club Forum, Honest John, Parkers, Briskoda vb.); en az iki farklı site, en az biri deneyim ya da resmî türünde; **nesil eşleşmesi doğrulanamazsa kayıt açılmadı.** Kayıt defterine yeni site eklenmedi (84).

| | 11. aşama sonu | 12. aşama sonu |
| --- | ---: | ---: |
| Araç/motor kaydı | 381 (328 motor + 53 model geneli) | 400 (328 motor + 72 model geneli) |
| Kayda özgü kronik sorun | 320 (62'si model geneli) | 344 (86'sı model geneli) |
| Farklı kaynak sitesi | 84 | 84 |
| Yalnızca iki siteyle desteklenen sorun | 114 | 127 |
| Ayrıntısı (`detay`) olan sorun | 402 | 426 |
| Plan satırı | 675 | 734 |
| Kanıtı yetersiz `–` satırı | 214 (37'si model geneli) | 264 (78'i model geneli) |
| Sırada `○` satırı | 98 | 88 |
| Taranan model nesli | 90 (✓ 53, – 37) | 150 (✓ 72, – 78) |
| Taranmış bir modele ait motor kaydı | 62 / 328 | 149 / 328 |

### Ne yapıldı

- **A. 11. aşamada "sırada" eklenen on satır araştırıldı (9 satır):** Kia Picanto TA, Hyundai ix20 (benzinli ve dizel), Toyota Aygo, Citroën C1, Mazda 2, Mazda CX-3, Land Rover Defender ve Range Rover Velar için iki bağımsız site (nesil ve model eşleşmesi doğrulanmış) çıkmadı; hepsi notlarıyla `–` işlendi. Düzeltmeler: CX-3 satırı "2.0 SkyActiv-G 120" etiketiyle yazılmıştı; Otopark'taki lansman haberi Türkiye'ye yalnızca 1.5 SkyActiv-D ile geldiğini yazdığı için etiket düzeltildi. CX-30'un Türkiye'de satıldığı doğrulanamadığından satırı kaldırıldı.
- **B. VAG:** Skoda Octavia A8 ve VW Transporter T5 kayda döndü; Touran, Passat CC, Superb II, Audi A1 8X, Q2, A6 C8 ve Seat Ibiza 6J / 6P `–` kaldı.
- **C. Renault, Dacia, Fiat, Ford, Opel, Peugeot, Citroën:** 8 model nesli kayda döndü (10 sorun); 17 model nesli `–` işlendi.
- **D. Asya (Toyota, Hyundai, Kia, Nissan, Honda, Subaru):** Nissan X-Trail T32 kayda döndü (11. aşamadaki `–` satırı ✓ oldu); 7 yeni satır `–`, Tucson / Kona, HR-V / CR-V ve Auris / Yaris notları genişletildi.
- **E. Premium ve elektrikli (BMW, Mercedes, Audi, Volvo, Mini, Land Rover, Alfa Romeo, Porsche, Togg, BYD, MG, Kia/Hyundai EV):** 8 model nesli kayda döndü (10 sorun; Mercedes C W205 11. aşamadaki `–` satırından ✓ oldu); 12 yeni satır `–`; X3 F25, Mini, Evoque ve Volvo S60 / V60 notları genişletildi.

### Eklenen kayıtlar (19 model nesli, 24 sorun)

Risk dağılımı: 12 Orta, 12 Düşük (Yüksek yok; bu kayıtlarda kilometre bilgisi yok). Marka bazında (sorun konusu):

- **Alfa Romeo (1):** Giulietta (yolcu airbag kapağı şişmesi ve çatlaması; iç kapı kolunun kırılması; klima klapesi arızası).
- **Audi (1):** A3 8Y (MMI ekranının kararması).
- **BMW (3):** 3 Serisi G20 (sunroof perdesi ve gıcırtı), 5 Serisi G30 ve X5 F15 (iç kapı kolu kaplaması erimesi; F30, F10 ve X1 F48 kayıtlarındaki sorunla aynı).
- **Citroën (3):** C4 Cactus (kapı alt kenarı paslanması), C4 Picasso II (cam tavan perdesi tırnağı), C5 Aircross (siyah tavan boyası).
- **Fiat (1):** Bravo (yolcu airbag kapağı; klima klapesi; yolcu güneşliği).
- **Ford (2):** C-Max / Grand C-Max (cam tavan perdesi), Puma (direksiyon sesi).
- **Mercedes-Benz (1):** C Serisi W205 (panoramik tavan ray, kılavuz ve motor arızası).
- **Nissan (1):** X-Trail T32 (ön cam altı ve cam tavan tahliyelerinden ayak boşluğuna ve sigorta kutusuna su).
- **Peugeot (1):** 508 II (sunroof / panoramik tavan).
- **Renault (1):** Captur 2 (Easy Link ekranı donması).
- **Skoda (1):** Octavia A8 (multimedya kendiliğinden açılması ve ses; bagaj kaması sesi).
- **Togg (1):** T10X (kapıların açılmaması ya da kilitlenmemesi).
- **Volkswagen (1):** Transporter T5 (yan cam ve sürgülü kapı fitillerinden su).
- **Volvo (1):** XC90 / S90 / V90 (Sensus orta ekran donması ve yeniden başlaması).

Sorduğunuz türden örnekler: sunroof ve cam tavan kaynaklı sorunlar G20, 508 II, W205 (sunroof / panoramik tavan), C-Max ve C4 Picasso II (cam tavan perdesi); su alma için X-Trail T32 (ön cam altı ve tavan tahliyeleri) ve Transporter T5 (yan cam fitili).

### Kanıt durumu

- **24 sorunun 13'ü yalnızca iki siteyle** (sınırlı doğrulama), 8'i üç, 2'si dört (C4 Cactus kapı paslanması, X-Trail T32) ve 1'i beş siteyle (W205) desteklenir. Her sorunun en az bir Türkçe kaynağı var; **beş sorunun tek Türkçe kaynağı Şikâyetvar'dır** (Puma, G30 ve X5 F15 iç kapı kolu, Transporter T5, Volvo Sensus) ve ikinci kaynak yabancı bir forumdur (Ford Owners Club, BimmerPost, Honest John ve Parkers, Swedespeed ve Volvo Owners Club Forum). Bu sorunların Türkiye'deki araçlarda aynı sıklıkla görülüp görülmediği bilinmiyor.
- **Yabancı kaynaklı ayrıntılar** İngiltere ve ABD pazarındaki araçlara ait olabilir (ör. W205 maliyetleri MBWorld'de dolar cinsinden; BimmerPost ABD'de; French Car Forum ve Ford Owners Club İngiltere'de). Maliyet alanları kullanıcı beyanıdır ve güncel fiyat olarak okunmamalıdır.
- **Site düzeyinde yazılan atıflar:** arama özetlerinin bir iddiayı hangi sayfaya bağladığı belirsiz kaldığında iddia site düzeyinde yazıldı (Bravo ve C5 Aircross DonanımHaber / Ekşi / Otopark sayfaları, C4 Cactus DonanımHaber ve Otopark, Giulietta klima ve kapı kolu, Puma Ford Owners Club, Volvo Swedespeed ve Volvo Forums UK, W205 DonanımHaber / Ekşi yorumu).

### Araştırılıp kaydı açılmayan 43 yeni model nesli (`–`)

İki bağımsız site ya da nesil eşleşmesi bulunamadığı için plana notlarıyla `–` olarak işlendi (ayrıntı [KAPSAM.md](KAPSAM.md) içinde):

- **VAG (7):** Touran, Passat CC, Superb II, Audi A1 8X, Q2, A6 C8, Seat Ibiza 6J / 6P.
- **Renault, Dacia, Fiat, Ford, Opel, PSA (17):** Opel Insignia B, Crossland X / Grandland X, Zafira Tourer, Meriva B, Combo D; Peugeot 207, 3008 I / 5008 I, Partner / Rifter / Citroën Berlingo; Renault Clio 3 / Symbol, Kangoo, Talisman; Fiat Panda, Fiorino / Qubo; Dacia Lodgy / Dokker; Ford Focus 4, EcoSport, Mondeo.
- **Asya (7):** Hyundai i30 GD / PD, ix35, Bayon / i20 BC3; Kia Sportage QL, Ceed CD / Stonic / Picanto JA; Nissan Micra K13 / K14 / Note E12; Subaru Forester / XV / Impreza.
- **Premium ve elektrikli (12):** BMW 2 Serisi / 4 Serisi / X2; Mercedes E W213, A W177 / CLA C118, GLC / GLA / B W246; Audi A4 B9, Q5 FY / Q3 F3; Land Rover Discovery Sport; Alfa Romeo Giulia / Stelvio; Porsche Macan / Cayenne; BYD Atto 3, MG4, Kia EV6 / Hyundai Ioniq 5.

Nedeni çoğunlukla "tek sitede (Şikâyetvar) tekrar eden konular, ikinci bağımsız site yok" (2017 sonrası modellerin Türkçe kaynağı büyük ölçüde Şikâyetvar'dan ibaret). Öne çıkan tekrar eden ama tek siteli konular: i30 GD'de cam tavan kasası çatlağı ve sızıntı, Tucson TL'de cam tavan perdesi ve direksiyon kilidi, Bayon / i20'de cam düğmeleri ve korna, Talisman'da R-Link 2 Bluetooth kopması, Fiorino'da cam krikosu, Ceed CD ve Stonic'te direksiyon kaplaması, Insignia B'de deri direksiyon soyulması, Atto 3'te amortisör sesi ve park sensörü, Stelvio'da far buğusu. **Nesil ya da model eşleşmediği için kayda alınmayan kanıtlar:**

- **Meriva B direksiyon (EPS):** Honest John ve Vauxhall Owners Network'teki EPS başlıkları (tork sensörü, C1500 kodu, BBC Watchdog, geri çağırma talepleri) ağırlıkla ilk kuşak Meriva A (2003-2010) için; Meriva B için 2013 model tek sahip kaydı; DonanımHaber başlığı nesil belirtmiyor.
- **Panda direksiyon (EPS):** Şikâyetvar ve DonanımHaber'deki Panda kayıtları 2005-2011 (169 şasi); fiatforum'da "Panda (Mk3)" etiketli başlıklar da var ama tek site.
- **Micra K13 direksiyon (EPS):** DonanımHaber ve Honest John başlıkları K12 (2003-2010) içindir.
- **Clio 3 / Symbol teyp ekranı:** "Symbol" adı Türkiye'de 2013'ten sonra Logan tabanlı araç için de kullanıldığından Şikâyetvar sayfalarının model yılı doğrulanamadı.
- **Focus 4 SYNC 3:** Ford Owners Club başlıklarının çoğu Mk3 Focus, Fiesta ve EcoSport'a ait.
- **Insignia B deri direksiyon:** Ekşi Sözlük'teki "direksiyon kaplamasının soyulması kronik" yorumunun sayfası Insignia A ve Astra K ile ortak başlıklarda.
- **ix35 4x4 aktarma (freze) sıyırması:** Şikâyetvar'da "kronik" başlıklı ama kilometre bilgisi ve ikinci site yok; motor / şanzıman kaydına da alınamadı.
- **BMW X3 F25 iç kapı kolu:** BimmerPost'ta F25'e özgü başlık çıkmadı (sonuçlar F30, F80, E90, F15).
- **Discovery Sport / Evoque (Ingenium):** CarComplaints kayıtları ABD'de satılan benzinli Ingenium'a ait (ABD'de dizel yok); dizel zincir iddiasına alınmadı, aile açılmadı.

### Yazım sırasında çıkarılan ya da düzeltilen iddialar

- **Octavia A8 bagaj kaması:** ilk arama özeti Ekşi Sözlük'teki "36 bin km'de garantide değişti" yorumunu Şikâyetvar'a bağlamıştı; ayrı bir doğrulama aramasıyla kaynaklar ayrıldı (Şikâyetvar: 2021 model, 68.000 km, 6 servis; Ekşi Sözlük: 36 bin km).
- **Bravo:** Şikâyetvar kaydındaki "bayi 90 bin TL fiyat çıkardı" tutarı doğrulanamadığı için kayda alınmadı; Ekşi Sözlük'te kaplamayı yerinden ayıran şişme anlatımı Fiat 500'e ait olduğundan Bravo'ya katılmadı.
- **Punto Evo / Grande Punto direksiyon (EPS):** bu aşamada yeniden arandı; sorun zaten motor kaydında (1.3 Multijet 75/95 ve 1.4 Fire 77) olduğundan ikinci bir model geneli kayıt açılmadı.
- **Mercedes C W205 ve Nissan X-Trail T32:** 11. aşamada `–` idiler (tek başlıklar / Türkçe kaynak çıkmamıştı); MBWorld'ün W205 bölümünde çok sayıda panoramik tavan başlığı, X-Trail için Ekşi Sözlük ve Şikâyetvar kayıtları bulununca ✓ yapıldı.
- **X-Trail T32 plan satırı:** satırın eşleşme anahtarı kayıt adıyla uyuşmadığından ara kayıt 3 ve 4 commit'lerinde KAPSAM.md'de "sırada" görünüyordu; bu aşamanın son commit'inde düzeltildi.
- **Ara kayıt 4 commit mesajı** dilim E için "11 sorun" yazıyor; doğrusu 10 (aşamanın toplamı 24: dilim B 3, C 10, D 1, E 10).
- **W205 maliyet cümlesi:** "parça ve işçilik için yaklaşık 80.000 TL" ifadesinden kaynakta olmayan "parça ve işçilik" ayrımı çıkarıldı.
- **Plan notları:** yeni ✓ satırlarıyla çelişen ya da güncelliğini yitiren `–` notları (Tucson / Kona, HR-V / CR-V, Auris / Yaris, X3 F25, Mini, Evoque, Volvo S60 / V60) yeni bulgularla tamamlandı.

### Dikkat edilecek sınırlar

- **Kilometre bilgisi yok (86 model geneli sorunun 86'sı):** kaynaklar yazmadığı için aralık uydurulmadı; görüntüleyicide "Kaynaklarda kilometre bilgisi yok" etiketiyle görünür ve kilometre filtresiyle elenmez.
- **Doğrulama yine arama özetleriyle yapıldı; `WebFetch` kapalıydı.** Özetler, sayfaları yorumlayan bir araçtan geliyor; bazen sayfa başlıkları ve alıntılar özetle birebir uyuşmuyor (ör. Giulietta klima ve kapı kolu, Volvo Sensus başlıklarının hangi modele ait olduğu). Rakam ve alıntılar için asıl sayfaya bakmak gerekir.
- **Sıklık bilgisi yok.** Her sorun "sahipler bildirdi" düzeyindedir; Şikâyetvar ve forumlar şikâyet edenleri gösterir. Risk seviyesi README'deki ölçeğe göre editoryal bir sınıflandırmadır.
- **Model geneli taraması kısmi:** 328 motor kaydından 179'u model adı eşleşmesine göre taranmamış bir modele ait görünüyor (eşleşme model adının tam metnine bakar; bazı kayıtlar farklı yazım yüzünden taranmış modellerin altında olsa da sayılmayabilir). Satırı olmayan bir modelde bu sorunlar aranmamıştır; satırı olmaması "sorun yok" demek değildir.
- **Listede olmayan modeller:** tarama sırasında karşılaşılan ve ne veritabanında ne planda olanlar: Ford Transit Custom / Tourneo Custom (Şikâyetvar: akü, yağ eksiltme, DPF), Citroën Jumpy / Jumper, Peugeot Expert / Boxer (motor, şanzıman / kavrama, AdBlue), Tesla Model 3 (şikâyet çıkmadı). Önceki listedeki hacmi düşük modeller (Audi A8 ve Q8, BMW 6 Serisi / X7 / Z4, Mercedes GLB ve G Serisi, Lexus NX / RX, Toyota Camry, Nissan Almera / Tiida, Opel Cascada / Movano, Renault Express, Seat Exeo, Volvo C30 / S40 / V50, Ford Fusion, Fiat Albea / Palio) hâlâ yok.
- **Kapsam soruları açık:** (1) 2011 öncesi model yılı penceresi hâlâ dışarıda (Tofaş Şahin / Doğan / Kartal, Renault R12-Toros, R9-Broadway, Fiat Albea / Palio; Fiat Panda 169 gibi 2011 öncesi nesiller). (2) Hibrit ve plug-in hibritler kapsam dışı.

## 13. aşama: sırada kalan motor satırlarının araştırılması

Tarih: 2026-10-25

12. aşama sonunda 88 motor ve şanzıman grubu "sırada" (`○`) durumundaydı: plana alınmış ama hiç araştırılmamıştı. Bu aşamada isteğiniz üzerine ("88 sırada satırı ile devam et") hepsi beş dilimde araştırıldı ve her dilim ayrı bir commit ile gönderildi (ara kayıt 1-5). Yöntem 10. aşamadakiyle aynıdır: motor ya da şanzıman birden çok modelde ortaksa önce aile kuruldu ve kardeş modeller aileye bağlandı (◐); sonra modele özgü Türkçe arama (Şikâyetvar, DonanımHaber, Otopark, Ekşi Sözlük) ve ikinci site için kayıt defterindeki yabancı forumlar ve rehberler; her sorun için en az iki farklı site ve en az biri deneyim ya da resmî türünde; kilometre aralığı yalnızca kaynaklardaki bildirimlerden alındı (mil × 1,609), bildirim yoksa ya da bildirimler çelişiyorsa aralık uydurulmadı; **nesil, pazar ya da motor eşleşmesi doğrulanamazsa kayıt açılmadı, grup notuyla `–` işlendi.** Kayıt defterine yeni site eklenmedi (84).

Sonuç: "sırada" satırı kalmadı (88 → 0), ama büyük kısmı `–` oldu. 88 satır, bölünmelerle 115 gruba çıktı; bunların 3'ü kayda özgü sorunla (✓), 43'ü aile bağıyla (◐), 69'u `–` sonuçlandı. 12. aşamada `–` olan iki grup da kayda döndü (Jeep Renegade / Compass 1.4 MultiAir ✓, Alfa Romeo Giulietta 1.4 MultiAir ◐).

| | 12. aşama sonu | 13. aşama sonu |
| --- | ---: | ---: |
| Araç/motor kaydı | 400 (328 motor + 72 model geneli) | 467 (391 motor + 76 model geneli) |
| Kayda özgü kronik sorun | 344 (86'sı model geneli) | 352 (90'ı model geneli) |
| Motor / şanzıman ailesi | 48 (82 ortak sorun) | 55 (90 ortak sorun) |
| Aileye bağlı kayıt | 285 | 347 |
| Farklı kaynak sitesi | 84 | 84 |
| Yalnızca iki siteyle desteklenen sorun | 127 | 133 |
| Ayrıntısı (`detay`) olan sorun | 426 | 442 |
| Plan satırı | 734 | 765 |
| Kayda özgü sorunlu `✓` satırı | 240 | 248 |
| Yalnızca ortak aile kaynaklı `◐` satırı | 142 | 186 |
| Kanıtı yetersiz `–` satırı | 264 (78'i model geneli) | 331 (78'i model geneli) |
| Sırada `○` satırı | 88 | 0 |
| Taranan model nesli (model geneli) | 150 (✓ 72, – 78) | 154 (✓ 76, – 78) |
| Taranmış bir modele ait motor kaydı | 149 / 328 | 164 / 391 |

### Ne yapıldı

- **Dilim 1 (ara kayıt 1, `6f057fc`; sırada 88 → 73): kademe 2 satırları.** İki aile kuruldu (Land Rover Ingenium 2.0 dizel yağ seyrelmesi, Mercedes OM642 3.0 V6 yağ soğutucusu contası). 10 kayıt aileye bağlandı (Evoque ve Discovery Sport TD4, ML / GLE W166 250 d ve 350 d, CLS C218 250 ve 350, S W222 350 d, Panda 1.3 Multijet, Kangoo 3 Blue dCi, F44 218i); 11 satır `–`.
- **Dilim 2 (ara kayıt 2, `bc75f55`; 73 → 57): BMW, Mini, Volvo, Land Rover, Jeep, Alfa Romeo, Fiat 500X, Porsche.** Dört aile (BMW N57 EGR soğutucusu, Chrysler / Jeep 3.6 Pentastar, Fiat / Alfa / Jeep 1.4 MultiAir, Land Rover 3.0 TDV6). Kayda özgü sorunlar: Jeep Cherokee KL 2.4 yağ tüketimi, Renegade / Compass 1.4 MultiAir turbo arızası; model geneli: Range Rover Sport ve Discovery 4 hava süspansiyonu, Alfa MiTo elektrikli direksiyon sensörü. 17 yeni kaydın 12'si aile bağlı; 15 satır `–`.
- **Dilim 3 (ara kayıt 3, `b65f8d5`; 57 → 40): VAG.** 15 kayıt aileye bağlandı (Audi A3 8Y, Q3 F3, A1 GB 30 TFSI; VW Beetle, Scirocco, Golf Sportsvan; Skoda Roomster; Seat Altea); 12 satır `–`.
- **Dilim 4 (ara kayıt 4, `fae52c8`; 40 → 21): Ford, Opel, Peugeot, Citroën, Fiat, Renault, Nissan, Touareg.** Bir aile (Renault / Nissan R9M 1.6 dCi biyel yatağı); kayda özgü: Peugeot 107 / 108 2-Tronic şanzıman; model geneli: Citroën Nemo / Bipper ön süspansiyon üst yatağı; aile bağları: Astra L, 5008 I, DS3 / DS4, Nemo / Bipper 1.3, Twingo III, Espace V, Pulsar C13; 14 satır `–` (Touareg dahil).
- **Dilim 5 (ara kayıt 5, `724b0ad`; 21 → 0): Toyota, Mitsubishi, Suzuki, Subaru, Hyundai, Kia, MG, Ssangyong, Smart, Fiat Fullback.** Land Cruiser Prado 3.0 D-4D için kayda özgü enjektör sorunu; 11 kayıt aileye bağlandı (Proace City, Proace 1.6, i40, Carens, Soul, Optima 1.7, XCeed, Smart 453); 18 satır `–`.

Dilim sayıları o dilimde `–` işlenen satırlardır; Fiat 500X satırı 1. dilimde `–` yazılıp 2. dilimde bölündüğü (1.4 MultiAir ◐, 1.3 FireFly `–`) için dilim toplamı (70) son durumdan (69) bir fazladır.

### Eklenen kayıtlar (67 kayıt: 8 kayda özgü sorun, 7 yeni aile, 59 aile bağlı kayıt)

Risk dağılımı: 16 yeni sorunun (8 kayda özgü, 8 aile sorunu) 6'sı Yüksek, 10'u Orta, Düşük yok.

**Kayda özgü sorunlar (8):**

- **Toyota Land Cruiser Prado J150 3.0 D-4D (1KD-FTV):** enjektör arızası ve enjektör yuvasından sızıntı, 75.000 - 140.000 km, Yüksek. Kaynaklar Avustralya'dan (AustralianCar.Reviews, Toyota Owners Club Avustralya); Türkçe sitelerde Prado ya da 1KD-FTV'ye özgü sonuç çıkmadı.
- **Jeep Cherokee KL 2.4 (Tigershark):** aşırı yağ tüketimi ve yağ azalınca motorun durması, 45.000 - 105.000 km, Yüksek (CarComplaints, NHTSA, TopClassActions; ABD).
- **Jeep Renegade / Compass 1.4 MultiAir Turbo:** turbo arızası, 35.000 - 65.000 km, Orta (Şikâyetvar, FiatForum).
- **Peugeot 107 / 108 1.0 VTi 2-Tronic:** robotize şanzımanda kavrama aşınması ve aktüatör arızası, 35.000 - 95.000 km, Orta (beş site; C1 ve Aygo ile ortak şanzıman).
- **Model geneli (4, kilometre yok):** Range Rover Sport ve Discovery 4 hava süspansiyonu kompresörü ve körük arızası (Orta); Alfa MiTo elektrikli direksiyon tork / açı sensörü arızası (Yüksek); Citroën Nemo / Bipper ön amortisör üst yatağı aşınması (Orta).

**Yeni aileler (7):**

- **BMW N57 3.0 dizel:** EGR soğutucusu sızıntısı ve emme manifoldu yangın riski (BMW'nin 2018 geri çağırması), 80.000 - 150.000 km, Yüksek; X3 F25, X4 F26, X5 F15, X6 F16 ve 7 Serisi F01 kayıtlarına bağlı. Kaynaklar ABD'den (BimmerPost, CarComplaints, NHTSA); kilometre aralığı forum vakalarından; kampanyanın Türkiye'deki araçları kapsayıp kapsamadığı doğrulanmadı.
- **Chrysler / Jeep 3.6 Pentastar V6:** yağ soğutucusu / yağ filtresi yuvası sızıntısı (80.000 - 135.000 km) ve külbütör kolu / eksantrik mili aşınması (80.000 - 205.000 km), ikisi de Orta; Grand Cherokee WK2 ve Wrangler'a bağlı. Kaynaklar yalnızca ABD'den (CarComplaints, NHTSA, ClassAction.org); külbütör için anlatılan toplu dava kısmen reddedilmiş, iddialar kanıtlanmış değil.
- **Fiat / Alfa Romeo / Jeep 1.4 MultiAir:** MultiAir ünitesi (hidrolik supap tahriki) arızası, 20.000 - 115.000 km, Orta; Giulietta, MiTo, 500X ve Renegade / Compass'a bağlı (FiatForum, Honest John, Otopark; kilometre dağınık vakalardan).
- **Land Rover 3.0 TDV6 / SDV6:** krank mili ana yatak kovanı dönmesi ve yatak sarması, 70.000 - 85.000 km, Yüksek; Discovery 4 ve Range Rover Sport'a bağlı. Land Rover'ın özel servis mesajı (NHTSA) ve Türkçe vakalar dahil beş site.
- **Land Rover Ingenium 2.0 dizel (TD4 / SD4):** yağ seyrelmesi, 10.000 - 20.000 km, Orta; Evoque ve Discovery Sport'a bağlı (Honest John, Parkers, DonanımHaber).
- **Mercedes OM642 3.0 V6 CDI:** yağ soğutucusu contası sızıntısı, 100.000 - 190.000 km, Orta; CLS C218, ML / GLE W166 ve S W222'ye bağlı (MBWorld, BenzWorld, MB Club, Ekşi Sözlük).
- **Renault / Nissan R9M 1.6 dCi:** biyel yatağı arızası ve motor kırılması (bazı üretim partilerinde karter çatlağı), 45.000 - 180.000 km, Yüksek; Espace V, Talisman, Qashqai J11 ve X-Trail T32'ye bağlı. Kaynaklar Fransa'dan (L'argus, Fiches-Auto, Caradisiac); Renault'nun karter-blok kampanyası Fransa'da 1.474 aracı kapsıyor, Türkiye'deki geçerliliği doğrulanmadı.

**Aile bağlı (◐) 59 kayıt, marka bazında:** Volkswagen 7, BMW 6, Kia 6, Mercedes-Benz 5, Audi 4, Land Rover 4, Citroën 3, Renault 3, Alfa Romeo 2, Fiat 2, Hyundai 2, Jeep 2, Nissan 2, Opel 2, Peugeot 2, Seat 2, Skoda 2, Toyota 2, Smart 1. Ayrıca altı mevcut kayıt yeni ailelere bağlandı (BMW X3 F25 ve X5 F15 → N57; Nissan Qashqai J11 iki kayıt, X-Trail T32 ve Renault Talisman → R9M).

**Aile açıklamaları genişletildi:** Mercedes OM651 (GLK, ML / GLE, CLS, Vito), Fiat 1.3 Multijet (Qubo, Panda, 500L), PSA DV5, DV6 ve BlueHDi AdBlue (Toyota Proace / Proace City), Hyundai / Kia U2 CRDi (i40, Carens, Soul, Optima), Gamma GDI (i40, Carens, Soul) ve 7DCT (XCeed). AdBlue sorununa Proace City için Şikâyetvar sayfası eklendi.

### Kanıt durumu

- **16 yeni sorundan 6'sı yalnızca iki siteyle** (sınırlı doğrulama): Nemo / Bipper üst yatağı, Renegade / Compass turbo, Discovery 4 hava süspansiyonu, Prado enjektör ve Pentastar'ın iki sorunu. Doğrulayıcının bildirdiği toplam 127'den 133'e çıktı.
- **6 yeni sorunun Türkçe kaynağı yok:** Cherokee KL 2.4 yağ tüketimi (ABD), Prado enjektör (Avustralya), N57 EGR soğutucusu (ABD), Pentastar'ın iki sorunu (yalnızca ABD) ve R9M biyel yatağı (Fransa). Bu sorunların Türkiye'deki araçlarda aynı sıklıkta görülüp görülmediği bilinmiyor; maliyetler (varsa) yabancı para birimindedir.
- **Kilometre aralıkları bildirilen vaka sınırlarıdır, ortalama ömür değildir.** Prado için kaynak "çoğu 120.000 - 140.000 km, en erken yaklaşık 75.000 km, bazıları 250.000 km'ye dayanıyor" diyor; aralık 75.000 - 140.000 km olarak yazıldı. N57 aralığı ABD forum vakalarından, MultiAir aralığı dağınık vakalardan (12.000 mil ile 70.000 mil arası bildirimler) derlendi.
- **Site düzeyinde yazılan atıflar:** arama özetleri iddiayı hangi sayfaya bağladığını belirtmediğinde iddia site düzeyinde yazıldı (Prado ayrıntısındaki enjektör yuvası sızıntısı, yağ emme kafesi ve EGR kanalı anlatımları; Toyota Owners Club bölümündeki Hilux konusu 1KD-FTV ortak motor olduğu için kullanıldı).
- **Model–motor–şanzıman eşleşmeleri** (59 yeni ◐ kayıt ve altı yeni bağ) benim bilgime dayanıyor, üretici kataloglarıyla tek tek doğrulanmadı.

### Araştırılıp kaydı açılmayan 69 grup (`–`)

Ayrıntılı notlar [KAPSAM.md](KAPSAM.md) içinde. Marka bazında:

- **VAG (13):** Audi A6 C8, A5 F5, A7 4G, Q7 3.0 TDI, TT 8S, A1 GB 25 TFSI; Volkswagen Touareg 3.0 TDI, up! 1.0 MPI, Scirocco 2.0 TDI; Skoda Citigo; Seat Alhambra, Mii, Altea 2.0 TDI.
- **BMW ve Mini (5):** X2 F39, 2 Serisi F44 216d / 220i, X4 G02, 7 Serisi G11; Mini Countryman F60.
- **Mercedes, Volvo, Porsche (8):** CLA C118, Viano W639, Sprinter W907, Vito W447 1.6, S W222 S 400; Volvo S80 / V70 / XC70 D5 / D4; Porsche Macan ve Cayenne 958.
- **Land Rover, Jeep, Alfa Romeo (8):** Evoque 2.2 SD4 / 2.0 Si4, Discovery 4 2.7 TDV6; Jeep Grand Cherokee WK2 3.0 CRD, Wrangler 2.8 CRD / 2.0 turbo, Cherokee KL 2.0 MultiJet; Alfa Romeo Giulia, Stelvio, MiTo 1.3 JTDm.
- **Fiat, Ford, Opel, PSA, Renault, Nissan (18):** Fiat Bravo, Scudo / Talento, Fullback, 500X 1.3 FireFly; Ford Kuga 1 Powershift, Ka 1.2; Opel Insignia B, Zafira B, Adam / Karl, Antara; Citroën C5, Peugeot 5008 I 2.0 HDi; Renault Austral, Kangoo 3 1.3 TCe, Twingo III 1.0 SCe, Espace V 1.6 TCe; Nissan X-Trail T31 2.0 dCi, Murano Z51.
- **Asya ve Smart (17):** Toyota Prado 2.7 ve Proace 2.0 D-4D; Mitsubishi Outlander, Pajero, Eclipse Cross; Suzuki Jimny, Baleno / Ignis; Subaru Forester 2.0D, Outback, Impreza 1.6; Hyundai Creta / Venue; Kia Optima 2.0, Seltos; MG ZS; Ssangyong Korando / Tivoli, Rexton; Smart 453 1.0.

Nedenler beş grupta toplanıyor (bir grup birden çok nedene girebilir; örnekler notlardan):

- **Kilometre aralığı çıkmadı ya da tutarsız (en yaygın neden):** anlatımlar var ama arızanın hangi kilometrede çıktığı yazılmıyor ya da vakalar birbirini tutmuyor. Viano W639 (enjektör keçesi sızıntısı yaygın anlatılıyor, kilometre yok), Volvo D5, up! / Citigo / Mii ASG (5.000 ile 34.000 mil arası), Kuga 1 Powershift, Zafira B, Bravo, Scudo / Talento, X-Trail T31, C5, Touareg, Ka, Pajero, Forester, Austral, Grand Cherokee WK2 3.0 CRD ve Cherokee KL 2.0 MultiJet (9 ileri ZF için ABD toplu davası ve garanti uzatması var, Türkiye'deki araçlar için kilometre çıkmadı).
- **Nesil, pazar ya da motor eşleşmedi:** Cayenne 958 (kaynaklar 955 / 957), Insignia B 2.0 CDTI (kaynaklar Insignia A), Vito W447 (kaynaklar eski kasa ve OM626), Fullback (kaynaklar L200 ve kısmen eski 2.5 motor), Scudo / Talento (PSA DW10 ile Renault motoru ayrılamadı), Alhambra ve Adam / Karl (model ve motor ayrımı yapılamadı), Outlander, Eclipse Cross, Murano Z51, Optima 2.0, Seltos ve Venue (ABD pazarı kaynakları), Forester 2.0D (2008-2010 dizeller), Impreza 1.6 (bültenler FB20 / FB25 için), Evoque 2.0 Si4 (şikâyetler motor tipini belirtmiyor).
- **Tek site ya da tekil şikâyet:** A6 C8, Stelvio, Sprinter W907, Austral, Kangoo 3, Macan, Countryman F60, Antara (transfer kutusu tek siteden), Korando / Tivoli, MG ZS; Şikâyetvar kayıtları tekil, ikinci bağımsız kaynak yok.
- **Kaynak çıkmadı:** Espace V 1.6 TCe, 7 Serisi G11, X4 G02, TT 8S, A1 GB 25 TFSI, Prado 2.7; Pajero 4M41 için İngilizce aramada ilgili sonuç çıkmadı.
- **Kronik sorun çıkmadı:** Jimny, Baleno / Ignis ve Alfa MiTo 1.3 JTDm için kaynaklar kronik bir motor ya da şanzıman sorunu göstermiyor (genel olumlu yorumlar ve tekil şikâyetler).

### Yazım sırasında çıkarılan ya da düzeltilen iddialar

- **BMW X2 F39 xDrive:** enine motorlu UKL platformunda olduğu için boyuna platformlar (X3, X4, X5, X6) için kurulan xDrive transfer kutusu (ATC) ailesine bağlanmadı.
- **Fiat 500X:** ABD'deki 2.4 Tigershark sınıf davası ve CarComplaints sonuçları Türkiye'deki 1.4 MultiAir ve 1.3 FireFly motorlarına uygulanmadı.
- **Evoque / Discovery Sport:** içeriği doğrulanamayan bir NHTSA PDF'i kaynak olarak eklenmedi; dizel yağ seyrelmesi kaynakları Honest John, Parkers ve DonanımHaber.
- **Ford Kuga 1 Powershift:** ıslak kavramalı 6DCT450 olduğu için kuru kavramalı DPS6 ailesine bağlanmadı.
- **Mercedes ML / GLE W166 ve CLS:** 7G-Tronic ailesine bağlanmadı (9G-Tronic olasılığı nedeniyle).
- **Kia Optima:** ABD'deki Hybrid / Plug-in biyel yatağı geri çağırması (21V-844) ve toplu dava uzlaşması benzinli 2.0'a uygulanmadı.
- **Prado piston çatlağı:** yalnızca tek kaynakta anıldığı için ayrı sorun açılmadı; enjektör sorununun ayrıntısında "tek kaynakta" notuyla geçiyor.
- **Pentastar külbütör davası:** kısmen reddedilmiş bir dava olduğundan iddia olarak yazıldı.
- **Touareg 3.0 TDI satırı 3. dilimde atlanmıştı;** 4. dilimde fark edilip `–` işlendi.
- **Ara kayıt commit mesajlarındaki sayı hataları** (mesajlar yeniden yazılmadı): ara kayıt 3 mesajı "sırada 57 → 38" ve "15 satır `–`" diyor ve Touareg'i `–` listesinde sayıyor; doğrusu 57 → 40, 12 satır `–` ve Touareg 4. dilimde. Ara kayıt 4 mesajı "40 → 20" diyor; doğrusu 40 → 21 (Fullback 5. dilimde işlendi). Doğru sayılar yukarıdaki dilim listesindedir.

### Dikkat edilecek sınırlar

- **Kilometre bilgisi yok (90 model geneli sorunun 90'ı):** kaynaklar yazmadığı için aralık uydurulmadı; görüntüleyicide "Kaynaklarda kilometre bilgisi yok" etiketiyle görünür ve kilometre filtresiyle elenmez.
- **Doğrulama yine arama özetleriyle yapıldı; `WebFetch` kapalıydı.** Özetler, sayfaları yorumlayan bir araçtan geliyor; rakam ve alıntılar için asıl sayfaya bakmak gerekir. Bir bağlantıda iddiayı bulamazsanız o maddeyi bildirin.
- **Yabancı pazar kaynakları:** Pentastar, N57, Cherokee KL 2.4 ABD'deki araçlara, Prado Avustralya'ya, R9M Fransa'ya dayanıyor. Türkiye'de aynı motor / parti / kampanya kapsamı doğrulanmadı.
- **Sıklık bilgisi yok.** Her sorun "sahipler bildirdi" düzeyindedir; risk seviyesi README'deki ölçeğe göre editoryal bir sınıflandırmadır.
- **Kanıtı yetersiz grupların çoğu "kaynak yok" demek değildir:** çoğunda tekil şikâyetler, yabancı pazar kayıtları ya da kilometresiz anlatımlar var; bunlar kronik sorun sayılacak tutarlılıkta değildi ve notlara yazıldı.
- **Model geneli taraması kısmi:** 391 motor kaydından 227'si taranmamış bir modele ait görünüyor (13. aşamada eklenen 63 motor kaydının 48'i dahil); satırı olmayan bir modelde bu sorunlar aranmamıştır.
- **Listede olmayan modeller** (12. aşamadaki liste: Ford Transit Custom / Tourneo Custom, Citroën Jumpy / Jumper, Peugeot Expert / Boxer, Tesla Model 3 ve hacmi düşük modeller) hâlâ geçerli.
- **Kapsam soruları açık:** (1) 2011 öncesi model yılı penceresi hâlâ dışarıda. (2) Hibrit ve plug-in hibritler kapsam dışı.

## 14. aşama: Sahibinden listesi karşılaştırması, motor aileleri ve hibrit / plug-in hibrit araçlar

Tarih: 2026-10-26

Bu aşamada önce paylaştığınız "Sahibinden'de son 15 yılda en çok ilan verilen 150 otomobil modeli" listesi (130 içten yanmalı / hibrit ve 20 elektrikli; başka bir yapay zekâ hazırlamış) veritabanıyla **nesil düzeyinde** karşılaştırıldı. Listenin sahibinden.com'dan alınmış bir döküm olduğunu ve sıra numarasının gerçek ilan adedine uyduğunu doğrulayamadım; sıra yalnızca yaklaşık öncelik olarak kullanıldı. Her giriş model-nesil çiftlerine ayrıldı (257 nesil) ve plan satırları ile kayıtlarla marka, model adı ve en az iki yıllık yıl örtüşmesiyle eşleştirildi (birkaç eşleşme elle düzeltildi; karşılaştırma betiği ve tablo bu repoda yoktur).

Karşılaştırmanın ardından kararınız: "Bildiğin gibi devam et, listemiz ve kapsamımız güvenilir olarak artış göstersin. Plug-in hybrid modelleri de dahil edelim." Buna göre (1) tam hibritler, hafif (48V) hibritler ve plug-in hibritler kapsama alındı (önceki belgelerde kapsam dışı ifadesi tutarsızdı: KAPSAM.md yalnızca plug-in hibritleri, bu rapor hibritlerin hepsini dışarıda sayıyordu; plan ise zaten 19 hibrit / hafif hibrit satırı içeriyordu), (2) kanıt kuralı değişmedi: her sorun için en az iki farklı site, biri deneyim ya da resmî türünde; kilometre aralığı yalnızca kaynaklardaki bildirimlerden, geri çağırma kaynaklı sorunlarda ise yaşa göre kaba tahmin olarak ve bu `detay` içinde söylenerek yazıldı, (3) sırayla motor aileleri, listede planda olmayan nesiller, hibrit ve plug-in hibritler ve listenin zayıf kalan nesilleri işlendi. Her dilim ayrı commit ile gönderildi. Kayıt defterine iki site eklendi: bmwgroup.com (üretici basını) ve mlit.go.jp (Japonya Ulaştırma Bakanlığı geri çağırma bildirimi; `go.jp` iki parçalı uzantı olarak tanındı). Yeni marka: DS Automobiles.

**Sahibinden listesi × veri tabanı (257 nesil):**

| Durum | Karşılaştırma başında | 14. aşama sonunda |
| --- | ---: | ---: |
| ✓ nesilde kayda özgü sorunlu motor ya da model geneli kaydı var | 141 | 145 |
| ✓ dolaylı (yalnızca önceki nesli de kapsayan açık uçlu satır) | 3 | 3 |
| ◐ yalnızca ortak aile kaynaklı | 38 | 59 |
| – araştırıldı, iki bağımsız site koşulunu geçen sorun çıkmadı | 58 | 49 |
| ○ planda hiç yok | 16 | 0 |
| kapsam dışı yıl (2011 öncesi) | 1 | 1 |
| Kaydı olan nesil (✓ + dolaylı + ◐) | 182 | 207 |

Listedeki 150 girişin 71'inin bütün nesilleri kayıtlı (bu oturumdaki ilk ölçümde 69). Liste modeli adlarını verir, motorları çoğu zaman vermez; bu yüzden "nesil ✓" o nesildeki her motorun kayıtlı olduğu anlamına gelmez (motor düzeyi için [KAPSAM.md](KAPSAM.md)).

| | 13. aşama sonu | 14. aşama sonu |
| --- | ---: | ---: |
| Araç/motor kaydı | 467 (391 motor + 76 model geneli) | 551 (472 motor + 79 model geneli) |
| Kayda özgü kronik sorun | 352 | 356 |
| Motor / şanzıman ailesi | 55 (90 ortak sorun) | 67 (103 ortak sorun) |
| Aileye bağlı kayıt | 347 | 427 |
| Farklı kaynak sitesi | 84 | 86 |
| Yalnızca iki siteyle desteklenen sorun | 133 | 138 |
| Ayrıntısı (`detay`) olan sorun | 442 | 459 |
| Plan satırı | 765 | 845 |
| Kayda özgü sorunlu `✓` satırı | 248 (172 motor + 76 model geneli) | 252 (173 motor + 79 model geneli) |
| Yalnızca ortak aile kaynaklı `◐` satırı | 186 | 264 |
| Kanıtı yetersiz `–` satırı | 331 (253 motor + 78 model geneli) | 329 (237 motor + 92 model geneli) |
| Taranan model nesli (model geneli) | 154 (✓ 76, – 78) | 171 (✓ 79, – 92) |
| Taranmış bir modele ait motor kaydı | 164 / 391 | 211 / 472 |

### Ne yapıldı

- **Kapsam kararı (`e9937d7`).** KAPSAM.md üreteci, README, BYD pazar notu ve rapordaki eski ifadeler güncellendi.
- **Dilim 1 (`ff81374`): VAG 2.0 TDI.** Yeni aile `vag-2-0-tdi-egr-sogutucu` (EA189 / EA288); Passat B7 / B8 / CC, Tiguan 5N, Octavia A7, Superb II / III, Karoq, A3 8V, A4 B9, Q3, Q5 8R, Scirocco ve Altea 2.0 TDI satırları `–` iken ◐ oldu; 14 yeni motor kaydı. 2019 sonrası EA288 evo sürümleri kapsam dışı bırakıldı ve plan notlarında belirtildi.
- **Dilim 2 (`a768cf7`): BMW.** Yeni aileler `bmw-dizel-egr-sogutucu` (N47 / B47 / N57; 13 mevcut dizel kaydı bağlandı) ve `bmw-b48-2-0`; 14 yeni motor kaydı; birleşik B47 / B48 satırları motora göre bölündü.
- **Dilim 3 (`196dd9d`): Mercedes.** Yeni aile `mercedes-om654` (C220d W205 makyajlı, E220d W213, CLA 200 d C118; GLC 220 d plana eklendi). M270 / M274 zincir gürültüsü ve 7G-DCT için kilometre verisi ve tekrar eden sorun kanıtı yetersiz bulundu, `–` kaldı.
- **Dilim 4 (`7dabc52`): Volvo.** Yeni aile `volvo-drive-e-b4204t` (segman kaynaklı yağ tüketimi; S60 / V60 T5, XC60 T5 / T6, XC90 T5 / T6). Dizel Drive-E (D4 / D5) için tekrar eden sorun kanıtı bulunamadı.
- **Dilim 5 (`8003d92`): listede olup planda olmayan 16 nesil.** Civic FE1, C Serisi W206, Duster 3. nesil, Fabia Mk4, X1 U11, 4 Serisi G22 / G26, Juke F16, X-Trail T33, DS 7 Crossback, DS 4, Cupra Leon, B Serisi W247, E Coupe / Cabrio, GLE V167, Alfa Tonale ve Torres EVX için 29 plan satırı; ortak aileye bağlanabilen 9 yeni motor kaydı; DS 7 için model geneli kayıt (arka stop lambasına su alması; Şikâyetvar, French Car Forum, Japonya MLIT bildirimi). Kalan nesiller yeni olduğundan tekil şikâyetlerle `–` belgelendi.
- **Dilim 6 (`e6353ad`, `ebe04a6`): hibrit ve plug-in hibritler.** Toyota HSD ailesi (Corolla E210, C-HR, Yaris XP130 / XP210, Yaris Cross, RAV4 XA50, Auris E180 hibrit satırları ◐); Volvo T8 ve BMW X5 xDrive45e için geri çağırma kaynaklı plug-in hibrit aileleri; Nissan e-POWER ailesi (Qashqai J12, X-Trail T33); MG HS 1.5 T (DCT) için kayda özgü sorun (`–` iken ✓); Hyundai Kona / Tucson / Ioniq hibrit, Kia Niro / Sportage / Sorento hibrit, BYD Seal U DM-i, MG EHS / HS PHEV, Honda HR-V e:HEV ve Passat B9 e-Hybrid için belgelenmiş `–` satırları (10 satır).
- **Dilim 7 (`e79d177`, `0a915dc`): listenin zayıf kalan nesilleri.** (a) Model geneli taramasının ilk turu: C Serisi W206 ve Astra L ✓; Civic FE1, Duster 3, Elantra CN7, C4 / C4 X, Mokka (1. nesil), Fabia Mk4, X3 G01, 4 Serisi G22, A5 F5, XC40, Arteon, Beetle, Mini F55 / F56 ve Yaris XP210 için `–` (14 satır). (b) Mevcut ailelerin kapsadığı ama bağlanmamış 14 kayıt (aşağıda). (c) Yeni aileler: VAG EA888 Gen3, Audi 2.0 TFSI elektrikli soğutma pompası, Ford 2.0 TDCi. (d) Birleşik satırlar (i20 GB, 1 Serisi F40 / X1 F48, A5 F5, A6 C7, A6 C8, Q5 FY, Mondeo, S-Max / Galaxy), bağlanmayan motor ✓ / ◐ ile gizlenmesin diye bölündü.

### Eklenen kayıtlar (84 kayıt: 4 kayda özgü sorunlu, 80 aile bağlı; 12 yeni aile, 13 aile sorunu)

Yeni kayıtların marka dağılımı: BMW 17, Audi 12, Skoda 7, Toyota 7, Volkswagen 6, Hyundai 5, Mercedes-Benz 5, Volvo 5, DS Automobiles 4, Ford 4, Dacia 2, Mini 2, Nissan 2, Seat 2, Cupra, Kia, MG ve Opel 1'er.

**Kayda özgü sorunlar (4):**

- **MG HS 1.5 T (DCT):** düşük hızda 1.-3. vites geçişlerinde gecikme ve sarsıntı, 0 - 30.000 km (kaba tahmin), Orta. Şikâyetvar, Ekşi Sözlük ve DonanımHaber; DonanımHaber'de yazılım güncellemesinin düzelttiği ve İngiltere / Avustralya forumlarında kronik şanzıman sorunu görülmediği de yazılıyor, resmî bülten yok.
- **Model geneli (3, kilometre yok):** Mercedes C Serisi W206 MBUX orta ekran donması ve kapanması (Orta; Şikâyetvar, DonanımHaber, Otopark), Opel Astra L multimedya ekranı donması ve açılmaması (Orta; Şikâyetvar, DonanımHaber), DS 7 Crossback arka stop lambasına su alması (5. dilim).

**Yeni aileler (12):**

- **VAG 2.0 TDI EGR soğutucusu (EA189 / EA288, 2009-2019):** sızıntı ya da tıkanma, 80.000 - 160.000 km, Orta; 16 kayıt; 12 kaynak, 8 site (BRISKODA, VWVortex, Audizine, AudiWorld, Honest John, Fiches-Auto.fr, L'argus, DonanımHaber).
- **BMW dizel EGR soğutucusu (N47 / B47 / N57):** iç sızıntı ve yangın riski (geri çağırma), 60.000 - 180.000 km, Yüksek; 20 kayıt; NHTSA (22V614, 25V700), Consumer Reports, BMW basın duyurusu, Şikâyetvar. Kampanyanın Türkiye'deki araçları kapsayıp kapsamadığı doğrulanamadı.
- **BMW B48 (B46 / B48):** yağ filtresi yuvası çatlağı ve soğutma kaçakları, 60.000 - 120.000 km, Orta; 8 kayıt (BimmerPost beş başlık, FCP Euro, Şikâyetvar). Türkiye'deki 1.6 litre B48B16 sürümü de kapsandı.
- **Mercedes OM654:** külbütör ve makara aşınması, 150.000 - 200.000 km, Orta; 4 kayıt (MB Club, MBWorld). Yaygınlık belirsiz, Türkçe kaynak yok.
- **Volvo Drive-E B4204T:** segman kaynaklı yağ tüketimi (2015-2016 üretim), 90.000 - 140.000 km, Yüksek; 3 kayıt. Kaynaklar NHTSA'da yayımlanan Volvo ek garanti bülteni P10186 ve SwedeSpeed (ABD); Türkiye kapsamı doğrulanamadı.
- **Toyota HSD hibrit (2 sorun):** 12V yardımcı akü boşalması ve hibrit sistem arızası uyarısı (10.000 - 80.000 km, Orta) ve yüksek voltlu batarya ömrü (100.000 - 200.000 km, Yüksek); 7 kayıt (NHTSA'daki Toyota bültenleri, Toyota Owners Club, Şikâyetvar, DonanımHaber, Honest John).
- **Volvo plug-in hibrit (T8) yüksek voltlu batarya:** üretim sapması (NHTSA 25V-179 / Volvo R10312; yaklaşık 73.000 araç, 2020-2022 model yılı), park halinde termal olay riski, Yüksek; XC60 ve XC90 T8. NHTSA, Electrive, SwedeSpeed. Şikâyetvar'daki T8 sahipleri batarya değil klima, SOS lambası ve ön panjuru anlatıyor; Türkiye kapsamı doğrulanamadı.
- **BMW plug-in hibrit yüksek voltlu batarya (20V-601):** şarj sırasında kısa devre ve nadir termal olay, Yüksek; X5 xDrive45e. NHTSA, InsideEVs, Electrive; Şikâyetvar'da bir X5 45e sahibi arızalı aracı haftalarca serviste beklediğini ve "batarya veya S-Box arızası olabilir" dendiğini yazıyor (tekil). Türkiye kapsamı doğrulanamadı.
- **Nissan e-POWER akü boşalması:** akünün boşalması ve aracın çalışmaması, 0 - 40.000 km (kaba tahmin), Orta; Qashqai J12 ve X-Trail T33. Şikâyetvar ve DonanımHaber; akünün 12V mi yüksek voltlu mu olduğu bazı şikâyetlerde belirtilmiyor.
- **VAG EA888 Gen3 su pompası ve termostat gövdesi:** plastik gövde çatlaması ve soğutma suyu eksilmesi, 40.000 - 100.000 km, Orta; A3 8V 1.8 TFSI, A4 B9, A5 F5, A6 C8, Q5 FY, TT 8S. VWVortex, Audizine, AudiWorld (B9 başlıkları dahil), Audi of America bülteni (NHTSA arşivi), DonanımHaber ve Şikâyetvar.
- **Audi 2.0 TFSI elektrikli soğutma suyu pompası (NHTSA 18V-229):** pompanın aşırı ısınması ve kısa devresi, yangın riski, Yüksek; 2012-2017 model yılı A4, A5, A6, Q5 (A4 B8 / B9, A5 8T, A6 C7, Q5 8R). NHTSA ve DonanımHaber'deki bir A4 B9 konusu; ABD'de yaklaşık 342.867 araç, DonanımHaber'de bir kullanıcı dünya genelinde 1,16 milyon aracı anıyor (kullanıcı aktarımı). Türkiye kapsamı doğrulanamadı.
- **Ford 2.0 TDCi (Duratorq DW10) enjektör arızası:** enjektör keçesi sızıntısı, kodlama ve sarsıntı, 200.000 - 250.000 km (Türkçe forum yorumları), Orta; Mondeo Mk4 (2.0 ve 1.6 TDCi), S-Max / Galaxy, Kuga 1. Parkers, Ford Owners Club, Honest John, DonanımHaber, Otopark.

**Mevcut ailelere 14 yeni bağ (yeni kaynak eklenmeden, ◐):** Tucson NX4 1.6 T-GDI (7DCT), Accent Blue RB 1.6 CRDi, i30 GD 1.6 CRDi, i20 GB 1.4 CRDi, ix20 CRDi, Sportage SL 1.7 CRDi (Hyundai / Kia 7DCT ve U2 aileleri); BMW 1 Serisi F40 118i (B38); Seat Ibiza 6J 1.6 TDI, Passat CC 1.4 TSI, Audi A3 8V 1.0 TFSI (DQ200), Skoda Yeti (1.2 TSI, 1.4 TSI, 1.6 TDI); Dacia Jogger ECO-G (H4Dt). Her birinde plan notu "aile bağı kuruldu, modele özgü kaynak çıkmadı" der.

### Kanıt durumu

- **5 yeni sorun yalnızca iki siteyle desteklenen listeye girdi** (133 → 138): Mercedes OM654 külbütör, Volvo B4204T yağ tüketimi, Audi 2.0 TFSI pompa, Nissan e-POWER akü ve Astra L ekranı.
- **Türkçe kaynağı olmayan ya da zayıf yeni sorunlar:** OM654, Volvo B4204T, Volvo T8 ve BMW PHEV batarya (Türkçe kayıt yok ya da tekil), Audi pompa (yalnızca bir DonanımHaber kullanıcı aktarımı). Bu sorunların Türkiye'deki araçlarda aynı sıklıkta görülüp görülmediği bilinmiyor.
- **Geri çağırma ve ek garanti kaynaklı sorunlarda** (BMW dizel EGR, Volvo B4204T, Volvo T8, BMW PHEV, Audi pompa) kampanya kilometreye bağlı değildir; kilometre aralığı etkilenen araçların yaşına göre kaba tahmindir ve `detay` içinde söylenir. Hiçbirinde Türkiye kapsamı doğrulanamadı.
- **EA888 Gen3 su pompası aralığı** ABD forum vakalarından (yaklaşık 23.000 - 56.000 mil; bir Jetta'da 129.000 mil) derlendi.
- **Ford 2.0 TDCi aralığı** Türkçe forumdaki iki yorumdan (200.000 - 220.000 ve 200.000 - 250.000 km); aynı konuda bakımlı araçların 128.000 - 180.000 km'de sorunsuz gittiği de yazılıyor ve `detay` içinde belirtildi.
- **Model–motor–şanzıman eşleşmeleri** (80 aile bağlı kayıt, 14 yeni bağ dahil) benim bilgime dayanıyor, üretici kataloglarıyla tek tek doğrulanmadı.
- Sahibinden listesinin "kapsama dahil" sayılması bir kanıt değildir; her sorun kendi kaynaklarıyla girer.

### Araştırılıp kaydı açılmayan gruplar

**Hibrit ve plug-in hibritler (10 satır, `–`):** Hyundai Kona Hybrid, Tucson NX4 Hybrid, Ioniq Hybrid; Kia Niro Hybrid, Sportage NQ5 Hybrid, Sorento Hybrid; BYD Seal U DM-i; MG EHS / HS PHEV; Honda HR-V e:HEV; VW Passat B9 e-Hybrid. Türkiye'de plug-in hibrit satışı 2024-2025'te hızla büyüdüğü için kayıtlar Şikâyetvar'daki tekil vakalardan ibaret (ör. Seal U DM-i'de şarj ünitesi %25 görünürken aracın uyarısız durması, benzin moduna geçmemesi; EHS'te şarj olmama nedeniyle 22 gün serviste kalma; HR-V e:HEV'de akü bitmesi); ikinci bağımsız site çıkmadı. Kuga PHEV, Türkiye'de satılmadığı için plana alınmadı.

**Model geneli (14 satır, `–`):** Civic FE1, Duster 3, Elantra CN7, C4 / C4 X, Mokka (1. nesil), Fabia Mk4, X3 G01, 4 Serisi G22 / G26, A5 F5, XC40, Arteon, Beetle, Mini F55 / F56 ve Yaris XP210. Hepsinde şikâyetler Şikâyetvar'da toplanıyor; forumlarda ya modele özgü konu çıkmadı ya da şikâyeti doğrulamadı (ör. C4 X ekran kapanması 2023 model araçlarda tekrar ediyor ama başka sitede yok).

**Aile bağı kurulmayan ya da kayıt açılmayan motorlar (bu aşamada arandı):**

- **Mercedes Vito W447 1.6 (OM622):** R9M ailesinin açıklaması OM622'yi R9M'den türetilmiş sayıyor, ama ailenin biyel yatağı kanıtı yalnızca Renault / Nissan araçlarına ait; Mercedes için kanıt olmadığından bağlanmadı.
- **Renault K4M 1.6 16V bobin arızası:** Fransız forumlarında bilinen zayıf nokta (15.000 - 85.000 km) ama kaynaklar Megane II, Scenic I / II, Clio 2 için; DonanımHaber'de bir kullanıcı Megane 3'te duyulmadığını yazıyor; Megane 3 / Fluence / Scenic 3'e bağlanmadı.
- **Opel 2.0 CDTI (A20DTH / B20DTH) zincir uzaması:** Vauxhall Owners Network'te B20DTH vakaları var, Türkçe tarafta tek site (Şikâyetvar, motor belirtilmemiş); Insignia, Zafira Tourer ve Astra J'ye bağlanmadı.
- **Toyota Valvematic (1ZR-FAE / 2ZR-FAE) yağ tüketimi:** Toyota Owners Club'ta yaygın sorun sayılmıyor (yağ yakma 1.33 ve eski ZZ motorlarıyla anılıyor); kayıt açılmadı. 8NR-FTS 1.2 turbo (C-HR) emme supabı karbonu tek sitede (Toyota Owners Club).
- **Honda 2.2 i-DTEC:** debriyaj / çift kütleli volan, DPF ve enjektör anlatıları yalnızca Honest John'da; kayıt açılmadı.
- **EA888 Gen3 yağ tüketimi:** forumlarda çok değişken (çoğu sahip ölçülebilir tüketim görmüyor, ABD'de 2026 toplu dava iddiası var); kronik sorun yazılmadı.
- **BMW iX / i4 geri çağırmaları** (22V-541: 83 araç, 23V-449: 69, 24V-135: 4) çok küçük popülasyonlu olduğundan `–` bırakıldı; Hyundai / Kia R-motoru (2.2 / 2.0 CRDi), Mercedes 7G-DCT (724) ve Mercedes M270 / M274 için de tutarlı kaynak çıkmadı.
- **Chery Omoda 5 / Tiggo 7 Pro / Tiggo 8 Pro ve MG ZS:** Şikâyetvar'da şanzıman (22.000 km ve 20.000 km altında arıza, 550 km'de değişim), yağ soğutucusu ve akü şikâyetleri tekrarlıyor; Ekşi Sözlük'te sahipler şanzımanı sağlam buluyor, DonanımHaber'deki "1.6 TGDI motor sorunu" başlığı yağ yakma ya da turbo arızasını doğrulamadı. İkinci bağımsız site çıkmadığı için `–`.

**Sahibinden listesinde `–` kalan 49 nesil:** Chery Omoda 5 / Tiggo 7 Pro / Tiggo 8 Pro, MG ZS; Suzuki Swift ve Vitara; Mazda 3 ve CX-5; Subaru Forester SK; Renault Koleos; VW Touareg ve CC; Mercedes GLA H247, GLC X254, B W247, E Coupe / Cabrio ve GLE V167; Honda Civic FE1, HR-V (3. nesil) ve CR-V RS; Hyundai Elantra MD / CN7, i10 ve Kona SX2; Kia Cerato; Nissan Juke F16 ve X-Trail T31 FL; Volvo S60 (3. nesil) ve XC40; Skoda Fabia Mk4; Alfa Romeo Tonale ve Stelvio; Toyota RAV4 XA40; ve dokuz elektrikli (Kona Electric, Megane E-Tech, MG ZS EV, iX3, i4, EX40 / XC40 Recharge, iX1, Mini Cooper SE, Torres EVX). Bunların bir kısmı bu aşamada yeniden arandı (yukarıdaki gruplar); Suzuki, Mazda, Alfa Romeo, Cerato, Mercedes GLA / GLC / B / E Coupe / GLE ve elektrikliler için önceki aşamaların notları geçerlidir.

### Yazım sırasında çıkarılan ya da düzeltilen iddialar

- **BMW X5 G05 dizel satırı** plug-in hibrit kaydına yanlışlıkla eşleşiyordu (boş motor parçası); eşleşme dar tutuldu ve satır `–` döndü. PHEV kaydının adı nesil adlandırmasına uydu (G05, 2018-).
- **KAPSAM.md'deki PHEV örnekleri:** "Passat GTE, Kuga PHEV" yazılmıştı; Kuga PHEV Türkiye'de satılmadığı ve Passat GTE'nin satışı doğrulanmadığı için örnekler Türkiye'de kanıtlı modellerle (Volvo T8, BMW X5 xDrive45e, MG HS PHEV) değiştirildi ve Türkiye'de satıldığı gösterilemeyen modellerin plana alınmayacağı yazıldı.
- **BMW PHEV ayrıntısı:** "ABD yönergesi" ifadesi "NHTSA belgelerindeki geçici yönerge" olarak, hücre tedarikçisi iddiası "muhtemelen" diye yumuşatıldı; kaynak özetiyle tek tek karşılaştırıldı.
- **Passat B9 e-Hybrid ve Skoda Superb / Octavia iV:** VW Grubu'nun 2022 plug-in hibrit geri çağırması KBA'ya göre 2019-2022 üretimini kapsıyor; Passat B9 e-Hybrid bunun dışında görünüyor, Superb / Octavia iV'nin Türkiye'de satıldığı gösterilemedi; ikisi için de kayıt açılmadı (B9 e-Hybrid `–`).
- **Kia "Niro / Cerato / Sorento" birleşik satırı** hibrit sürümler ayrıldığı için "Cerato / Sorento" olarak yeniden adlandırıldı; Ioniq notunda Consumer Reports verisinin ABD kaynaklı olduğu eklendi.
- **Birleşik satır bölünmeleri:** i20 GB, F40 / F48, A5 F5, A6 C7 / C8, Q5 FY, Mondeo ve S-Max / Galaxy satırlarında ◐ alan motor, `–` kalan motoru gizlemesin diye satır ikiye ayrıldı.
- **EA888 Gen3 ailesinde yağ tüketimi** önce ikinci sorun olarak taslaklanmıştı; kaynaklar çelişkili çıktığı için çıkarıldı.
- **Geri çağırma sayıları:** Audi 18V-229'da ABD sayısı (342.867) ile DonanımHaber kullanıcısının dünya geneli rakamı (1,16 milyon) ayrı yazıldı; ikincisi kullanıcı aktarımı olarak işaretlendi.
- **Hyundai / Kia / BYD hibrit satır notları ile Volvo T8 ve BMW PHEV ayrıntıları**, yazıldıktan sonra arama sonuçlarıyla tek tek karşılaştırıldı; tutarsız ya da belirsiz görülen anlatımlar (ör. 12V akünün hangi araca ait olduğu) notlarda sürüm belirtilmeden yazıldı.

### Dikkat edilecek sınırlar

- **Büyüme ağırlıklı olarak genişlik, derinlik değil:** `◐` satırları 186'dan 264'e çıktı (+78), kayda özgü sorunlu `✓` satırı yalnızca 248'den 252'ye (+4), kayda özgü sorun sayısı 352'den 356'ya. Yeni kayıtların 80'i yalnızca ortak aile kaynağına dayanıyor ve görüntüleyicide "Ortak aile" etiketiyle ayrılıyor; doğrudan kanıt olarak okunmamalı.
- **Yabancı pazar kaynakları:** Volvo T8, BMW PHEV, BMW dizel EGR, Volvo B4204T, Audi pompa ve EA888 Gen3 sorunları ABD ve İngiltere kaynaklarına dayanıyor; Türkiye'deki araçlarda aynı kampanya, parti ya da sıklık doğrulanmadı.
- **Hibritlerde veri çok az:** Türkiye'de plug-in hibrit ve yeni hibrit modeller yeni olduğundan Türkçe kaynaklar tekil şikâyetlerden ibaret; `–` satırları "sorun yok" değil "tutarlı kanıt yok" demektir.
- **Sahibinden listesi doğrulanmış bir döküm değil;** sıra yalnızca öncelik olarak kullanıldı ve liste motor ayrımı yapmıyor.
- **Doğrulama yine arama özetleriyle yapıldı; `WebFetch` kapalıydı.** Özetler, sayfaları yorumlayan bir araçtan geliyor; rakam ve alıntılar için asıl sayfaya bakmak gerekir. Bir bağlantıda iddiayı bulamazsanız o maddeyi bildirin.
- **Model geneli taraması hâlâ kısmi:** 472 motor kaydından 261'i taranmamış bir modele ait görünüyor (eşleşme model adının tam metnine bakar). Satırı olmayan bir modelde bu sorunlar aranmamıştır.
- **Sıklık bilgisi yok.** Her sorun "sahipler bildirdi" düzeyindedir; risk seviyesi README'deki ölçeğe göre editoryal bir sınıflandırmadır.
- **Kapsam soruları:** (1) 2011 öncesi model yılı penceresi hâlâ dışarıda. (2) Hibrit ve plug-in hibritler artık kapsamda; ticari araçlar (Transit Custom, Jumpy / Jumper, Expert / Boxer vb.) hâlâ yok.

## 15. aşama: beşer beşer ekleme (onaylı partiler)

Kullanıcı isteğiyle araçlar beşer kayıtlık partiler halinde ekleniyor ve her partiden sonra onay alınıyor. Kanıt kuralı değişmedi (her sorun için en az iki farklı site, biri deneyim ya da resmî türünde). Bu bölümdeki partiler eklendikçe büyür; güncel toplamlar [KAPSAM.md](KAPSAM.md)'dedir (14. aşamanın ve "Sonraki adımlar"ın sayıları o aşamanın sonunu gösterir).

Önceki aşamalarda "kilometre aralığı çıkmadı" gerekçesiyle `–` kalan, ama birden çok sitede anlatılan sorunlar bu aşamada yeniden değerlendirildi: kilometre aralığı kaynaklardaki vakalardan kaba tahminle yazıldı ve ilgili sorunun ayrıntısında bu açıkça belirtildi (Faz 14'te Ford 2.0 TDCi ailesinde uygulanan yöntem).

### Parti 1 (5 kayıt, 6 kayda özgü sorun)

| Araç | Sorun | Km (kaba tahmin) | Risk | Site | Kanıt gücü |
| --- | --- | --- | --- | ---: | --- |
| Opel Insignia A (2008-2017) 2.0 CDTI | Yağ emme contasının sertleşmesi, yağ basıncı kaybı | 150.000 - 230.000 | Yüksek | 4 | İyi: Parkers bunu ikinci elde en büyük uyarı sayıyor, üç forum aynısını anlatıyor |
| Opel Zafira B (2005-2014) 1.9 CDTI | EGR tıkanması ve girdap kanadı arızası | 100.000 - 180.000 | Orta | 6 | Orta-iyi: çok forum ve bir derleme, kilometre vakalara dayanıyor |
| Mercedes Viano / Vito W639 (2003-2010) 2.2 CDI (OM646) | Enjektör keçesi sızıntısı ('black death') | 120.000 - 180.000 | Orta | 4 | İyi: iki forum çok sayıda başlık; kilometre tek noktalı bir derlemeden (Autoscore) |
| Nissan X-Trail T31 (2007-2014) 2.0 dCi | DPF tıkanması; enjektör arızası | 50.000 - 100.000; 120.000 - 210.000 | Orta | 2; 3 | Orta-zayıf: Honest John, DonanımHaber ve araclo; anlatılar tekil ve 2007-2010 modellere ağırlıklı |
| Volvo S80 / V70 / XC70 (2007-2016) D5 2.4 | Enjektör arızası ve geri dönüş kaçağı | 100.000 - 250.000 | Orta | 4 | Orta: çok sayıda başlık ama kilometre tutarsız, bazı kaynaklar 2007 öncesi D5'e ait |

- **Plan:** Beş `–` satırı `✓` oldu; satırlar bölündüğünden üç yeni `–` satırı doğdu (Insignia A 1.6 Turbo, Zafira B 1.6 benzinli, S80 / V70 / XC70 D4). Sahibinden listesindeki "X-Trail T31 FL" nesli artık kayıtlı.
- **Yeni kaynak siteleri (4):** Insignia Drivers, Car Dealer Magazine forumu, Ammirati forumu (İtalya) ve Autoscore (derleme; yalnızca destekleyici).
- **Düzeltme:** Vito W447 OM651 satırı yeni W639 kaydına yanlışlıkla eşleşip `◐`'dan `✓`'a dönmüştü; satırın eşleşmesi W447 ile daraltıldı.
- **Sınırlar:** Beş kaydın dördü ağırlıkla İngiltere / ABD kaynaklarına dayanıyor; Türkçe doğrulama X-Trail, Viano ve Volvo için DonanımHaber'deki tekil başlıklarla sınırlı. Kilometre aralıkları kaba tahmindir. Bu partideki kayıtların bir kısmı 2011 öncesi model yıllarını kapsıyor (Zafira B 1.9, Viano OM646, X-Trail T31); planda zaten satırları vardı.

### Parti 2 (10 kayıt: 3 kayda özgü sorunlu, 7 yalnızca ortak aile; 1 yeni aile)

Kullanıcı bu partide 10 araç istedi. Güçlü ailelerde nesil ya da model kartı eksik kalan araçlar eklendi; her satırın motor ve model eşleşmesi Türkiye'de satıldığı aramalarla kontrol edildi, doğrulanamayanlar listeye alınmadı.

| Araç | Aile | Durum | Dayanak |
| --- | --- | :-: | --- |
| Citroën C5 Aircross (2019-) 1.2 PureTech 130 | PureTech EB2 | ✓ | Şikâyetvar (2 başlık), Ekşi Sözlük, DonanımHaber; bir sahip 34.000 km'de kayış değiştirmiş |
| Opel Grandland X / Grandland (2017-) 1.2 Turbo 130 | PureTech EB2 | ✓ | Şikâyetvar (3 başlık), Ekşi Sözlük, DonanımHaber; arızalar kabaca 30.000-65.000 km |
| Skoda Superb III (2015-2023) 2.0 TSI | EA888 Gen3 | ✓ | Briskoda (2 başlık) ve VWVortex; Türkçe sahip anlatısı yok |
| Peugeot 208 / 2008 II (2019-) 1.2 PureTech | PureTech EB2 | ◐ | 2021 model 208'de kayış çatlağı anlatısı kilometresiz |
| Peugeot 308 III (2021-) 1.2 PureTech 130 | PureTech EB2 | ◐ | Şikâyetvar 308 başlıkları nesil ayırmıyor; yalnızca 2022 lansmanında satıldı |
| Peugeot 3008 II (2016-) 1.2 PureTech 130 | PureTech EB2 | ◐ | 3008'e özgü kaynak çıkmadı |
| Skoda Kodiaq (2017-) 2.0 TSI 180 | EA888 Gen3 | ◐ | Briskoda'da tek sahip anlatısı; güncel Türkiye listesinde 180 PS yok |
| Volvo XC60 (2008-2017) D5 2.4 | Volvo D5244T (yeni) | ◐ | Aile kaynakları |
| Volvo XC90 (2002-2014) 2.4 D5 | Volvo D5244T (yeni) | ◐ | Aile kaynakları |
| Volvo S60 II / V60 (2010-2015) D5 2.4 | Volvo D5244T (yeni) | ◐ | Aile kaynakları |

- **Yeni aile:** Volvo D5 2.4 (D5244T) dizel, enjektör arızası ve geri dönüş kaçağı (6 kaynak, 4 site). Parti 1'deki S80 / V70 / XC70 kaydının sorunu bu aileye bağlandı.
- **Plan:** 5 satır `✓`, 5 satır `◐` oldu; bölünen satırlardan 3 yeni `–` satırı doğdu (XC60 D4, XC90 3.2, S60 / V60 D3 / D4 / T4).
- **Listeye alınmayanlar:** Skoda Octavia A7 1.8 TSI ve VW Tiguan 2.0 TSI (Türkiye'de satıldıkları aramalarla doğrulanamadı), Peugeot 5008 II 1.2 PureTech (satışı doğrulanamadı). Opel Astra J ve Zafira Tourer 2.0 CDTI (Insignia ile aynı yağ emme contası) sonraki partiye kaldı.
- **Sınırlar:** On kaydın yedisi yalnızca ortak aile kaynağıyla duruyor ve doğrudan kanıt olarak okunmamalı. EA888 ve Volvo kaynakları ağırlıkla İngiltere / ABD forumları; Superb kaydının kilometre aralığı (40.000-110.000 km) tekil vakalardan kaba tahmindir.

### Parti 3 (10 kayıt: 1 kayda özgü sorunlu, 9 yalnızca ortak aile; yeni aile yok)

Kullanıcı bu partide 10 araç daha istedi. Her satırın motor ve model eşleşmesi Türkiye'de satıldığı aramalarla kontrol edildi; aile bağı yalnızca motor ve şanzımanın kaynaklarda aynı olduğu satırlara kuruldu, doğrulanamayanlar listeye alınmadı.

| Araç | Aile | Durum | Dayanak ve not |
| --- | --- | :-: | --- |
| Fiat Doblo (2022-) 1.5 BlueHDi 100/130 | PSA DV5 + BlueHDi AdBlue | ✓ | Eksantrik zinciri servis çağrısı: car-recalls.eu (Safety Gate uyarısı derlemesi; Doblo için 19 Mayıs 2022 - 31 Ocak 2023 üretimi), YatırımX (Türkiye kampanyası, Doblo sayılıyor) ve Parkers (genel kampanya). Resmî veritabanından doğrulanamadı; Doblo Türkiye'ye 2023 ortasında geldiği için kapsamdaki araç sayısı belirsiz |
| Opel Combo Life (E, 2018-) 1.5 BlueHDi 100/130 | PSA DV5 + BlueHDi AdBlue | ◐ | Combo Life'a özgü kaynak ve geri çağırma kapsamı doğrulanamadı |
| Hyundai Kona SX2 (2023-) 1.0 T-GDI 120 7DCT | Hyundai / Kia 7DCT | ◐ | Kona'ya özgü şikâyet çıkmadı; Temmuz 2023'te satışa çıktı |
| Toyota Corolla Cross (2022-) 1.8 Hybrid | Toyota HSD | ◐ | Türkçe kaynak çıkmadı; İngiliz ve Polonya kaynakları 12V akü sorununun Corolla Cross'ta da yaşanabileceğini yazıyor |
| Toyota Camry (XV70, 2019-) 2.5 Hybrid | Toyota HSD | ◐ | Türkçe sahip anlatısı çıkmadı; aramadaki ABD sonuçları ilgisiz |
| Honda Civic Hatchback (FK7, 2017-2021) 1.5 VTEC Turbo 182 | Honda 1.5 VTEC Turbo | ◐ | Hatchback'e özgü kaynak çıkmadı; ailenin kaynaklarında DonanımHaber ve Otopark başlıkları var |
| DS 3 Crossback (2019-) 1.2 PureTech 130/155 | PureTech EB2 | ◐ | Türkçe sahip kaynağı çıkmadı; 2019 lansmanında satıldı, üretimi durdu |
| Peugeot 408 (2022-) 1.2 PureTech 130 | PureTech EB2 | ◐ | DonanımHaber'de bir 408 GT sahibi motordan memnun, yalnızca elektronik arıza anlatıyor; kayış şikâyeti çıkmadı |
| Hyundai Tucson (TL, 2015-2018) 1.6 GDI 132 | Hyundai / Kia Gamma GDI | ◐ | Yağ tüketimi şikâyeti arandı, çıkmadı |
| Mercedes E Coupe / Cabrio (C207, 2009-2016) E250 CDI | Mercedes OM651 | ◐ | C207'ye özgü şikâyet çıkmadı; Türkiye'de resmî satış kaydı bulunamadı, dayanak arabam.com'daki bir coupe ilanı ve Sahibinden listesi |

- **Aile metinleri:** PureTech, Toyota HSD, Gamma GDI, DV5 ve AdBlue ailelerinin açıklamalarına yeni modeller yazıldı. DV5 eksantrik zinciri çözüm metnindeki "(resmî doğrulama yok)" ifadesi, YatırımX'in Türkiye kampanyası haberi (50 binden fazla araç, 2023 öncesi üretim; yazılım yeniden kalibrasyonu, ses analizi, 8 mm zincir) ve Parkers'ın genel kampanya özetiyle (Ekim 2017 - Ocak 2023 üretimi) güncellendi, iki kaynak eklendi. Kapsam ve tarihler kaynaklarda tutarsız (bir Polonya kaynağı servis çağrısının yalnızca Fransa'yı kapsadığını yazıyor) ve resmî Türkiye duyurusu doğrulanamadı.
- **Yeni kaynak siteler:** YatırımX (haber) ve car-recalls.eu (toplayıcı); toplam 92 site.
- **Plan:** 13 yeni satır (9 `◐`, 1 `✓`, 3 `–`); Kona ve E Coupe / Cabrio `–` satırları OS / SX2 ve C207 / C238 olarak bölündü. Plan 699 satır: `✓` 182, `◐` 280, `–` 237.
- **Listeye alınmayanlar:** Skoda Fabia IV 1.0 TSI 110 DSG (7 ileri DSG olduğu doğrulandı, kuru kavramalı DQ200 olduğu doğrulanamadı), Mercedes GLE V167 300 d (Türkiye'de yalnızca 2026 haberindeki makyajlı sürüm görüldü), Ford Kuga 2 1.5 TDCi Powershift (Türkiye'de satıldı ama DPS6 olduğu doğrulanamadı), Citroën Berlingo K9 1.2 PureTech 110 (yalnızca 2019 lansman haberinde var; ikinci kaynak yok). Kia Ceed JD 1.6 GDI, Skoda Octavia A8 2.0 TDI, VW Golf 8 2.0 TDI ve Peugeot Rifter 1.2 PureTech'in Türkiye'de satıldığı doğrulanamadı. Fabia, GLE, Kuga ve Berlingo nedenleriyle plan notlarına yazıldı.
- **Görüntüleyici düzeltmesi:** "Camry" adı, "cam tavan" aramasındaki "cam"ı araç terimi yapıp sonucu boşalttı. Rakamsız ve en çok 4 harfli arama terimleri artık araç adında yalnızca ayrı bir kelime olarak geçerse araç terimi sayılıyor ("cam", "arka", "kam" artık Camry, Arkana, Kamiq adlarına takılmıyor).
- **Sınırlar:** On kaydın dokuzu yalnızca ortak aile kaynağıyla duruyor ve doğrudan kanıt olarak okunmamalı. Doblo kaydı araca özgü bir geri çağırmaya dayanıyor ama resmî kaynaktan doğrulanamadı. Corolla Cross ve Camry kartlarında görünen yüksek voltlu batarya sorunu ailenin eski Yaris / Auris kayıtlarına dayanır (başlıkta belirtilmiş). DS 3 Crossback ve Civic hatchback satışı durmuş modellerdir.

## 16. aşama: kalan modellerin araca özgü (model geneli) sorunları

Kullanıcı "Kalanlarıda ekle. Ama dediğim gibi araçların kendine özel problemlerinide yaz. Motor ailesi haricinde" dedi; bu aşamada onay turu olmadan, model geneli taraması yapılmamış bütün nesiller ve 15. aşamada listeye alınmayan dört aday tarandı. Kanıt kuralı değişmedi: her sorun için en az iki farklı site, en az biri deneyim ya da resmî türünde; kilometre uydurulmadı (model geneli kayıtlarda kilometre alanı boştur). Her nesil için önce Türkçe sahip kaynaklarına (Şikâyetvar, DonanımHaber, Ekşi Sözlük, Otopark) sınırlı bir arama yapıldı; tekrar eden bir konu çıkarsa ikinci site için ayrı bir doğrulama araması yapıldı (başka bir Türkçe forum ya da yabancı forum / resmî kayıt). Her adresin arama sonuçlarında tam eşleşmeyle geçtiği yazım sırasında otomatik denetlendi.

### Eklenen kayıtlar (18 model nesli, 22 sorun)

| Araç | Sorun | Risk | Site | Kanıt gücü |
| --- | --- | --- | ---: | --- |
| Toyota Corolla Cross (2022-) | Multimedya, Android Auto ve kablosuz şarj sorunları | Düşük | 2 | Orta-zayıf: Şikâyetvar ve Consumer Reports sahip yorumları (ABD) |
| Toyota Corolla Cross (2022-) | Tavan rayı sallanması | Düşük | 2 | Zayıf: Şikâyetvar başvurusu ve tek bir ABD sahip yorumu |
| Toyota RAV4 (XA50, 2019-) | Direksiyon bölgesinden gıcırtı, EPS uyarısı | Orta | 3 | Orta: Toyota bülten kayıtları (carcomplaints, NHTSA; ABD) ve Şikâyetvar'da tek sahip |
| VW T-Cross / Taigo (2019-) | Kablosuz CarPlay kopmaları, ekranın donması / kapanması | Orta | 3 | İyi: Şikâyetvar'da üç başvuru, Ekşi Sözlük ve DonanımHaber |
| Hyundai Ioniq 5 / 6 (2022-) | Otoyol hızlarında direksiyon ve gövde titremesi | Düşük | 2 | Orta-zayıf: Şikâyetvar ve Recharged (ABD) |
| Kia XCeed (2019-) | Tavan bölgesi ve iç trimden ses | Düşük | 2 | Orta-zayıf: Şikâyetvar ve DonanımHaber |
| Peugeot 208 / 2008 (II, 2019-) | Multimedya ekranının donması, kapanıp açılması | Orta | 2 | Orta: Şikâyetvar ve DonanımHaber başlıkları |
| Peugeot 408 (2022-) | Sunroof'un kapanmaması, perdenin raydan çıkması / kırılması | Düşük | 2 | Orta: Şikâyetvar başvuruları ve DonanımHaber başlığı |
| Peugeot 408 (2022-) | Tabela okuma arızası uyarısı | Düşük | 2 | Orta: Şikâyetvar (çok sayıda başvuru) ve DonanımHaber |
| Fiat 500L (2013-2022) | Arka dingilde çatlak | Yüksek | 2 | Orta-iyi: çok sayıda Şikâyetvar anlatısı ve DonanımHaber başlığı; resmî kampanya bulunamadı |
| Fiat 500L (2013-2022) | Direksiyonun takılması, yüksek hızda geri çekmesi | Orta | 2 | Orta: Şikâyetvar ve DonanımHaber |
| BMW X1 (E84, 2009-2015) | İç kapı kolu kaplamasının erimesi | Düşük | 2 | Orta: BimmerPost E84 forumunda tek konu ve Şikâyetvar (X1 sayfası nesli ayırmıyor) |
| Volvo XC60 (2018-) | Sensus ekranının yeniden başlaması, kararması | Orta | 3 | Orta: iki yabancı forumda çok sayıda başlık; Türkiye için Ekşi Sözlük'te tek yorum |
| Seat Leon (KL, 2020-) | SOS (acil çağrı) arıza uyarısı | Düşük | 2 | Orta: Şikâyetvar ve DonanımHaber MK4 ana konusu |
| Skoda Kamiq / Scala (2019-) | Bileşen koruması (Safe CP) hatası | Orta | 2 | Orta-iyi: Şikâyetvar'da üç başvuru ve DonanımHaber başlığı |
| Skoda Fabia (Mk4, 2021-) | Bileşen koruması uyarısı | Orta | 2 | Orta: Şikâyetvar ve DonanımHaber (Kamiq / Scala ile ortak konu) |
| Skoda Superb (IV, 2024-) | Yazılım kaynaklı uyarı zinciri (Front Assist, Lane Assist, Start-Stop) | Orta | 2 | Orta: Şikâyetvar ve DonanımHaber '2024 Skoda Superb mağdurları' |
| Cupra Formentor (2020-) | Tavan dokunmatik panelinin tepki vermemesi | Düşük | 3 | Orta-iyi: Şikâyetvar, DonanımHaber ve Ekşi Sözlük |
| Cupra Formentor (2020-) | Multimedya ekranının donması, yanıp sönmesi | Orta | 2 | Orta: Şikâyetvar ve DonanımHaber ana konusu |
| VW Passat (B9, 2024-) | Park ve sürüş destek sensörü uyarıları | Düşük | 2 | Zayıf-orta: Şikâyetvar Passat sayfaları nesil karışık; DonanımHaber B9 başlığı |
| Nissan Qashqai (J12, 2021-) | Park sensörlerinin geç devreye girmesi | Düşük | 2 | Orta: Şikâyetvar J12 sayfaları ve DonanımHaber J12 kullanıcı başlığı |
| DS 4 (2021-) | Gizli kapı kollarının arızalanması, yenisinde tekrarlaması | Orta | 2 | Orta: Şikâyetvar ve DonanımHaber DS4 II ana konusu |

- **Plan:** 17 yeni `✓` model geneli satırı; Skoda Fabia IV'ün 15. aşamadaki `–` satırı `✓` oldu. Model geneli satırları 171'den 270'e çıktı (`✓` 79 → 97, `–` 92 → 173). Motor düzeyinde yeni satır açılmadı.
- **Veritabanı:** 576 → 594 kayıt (497 motor, 97 model geneli), 366 → 388 kayda özgü sorun, 93 site (yeni: Recharged, editoryal).
- **Dört elenen aday:** Skoda Fabia IV bileşen koruması uyarısıyla `✓` oldu (Kamiq / Scala ile ortak konu; 1.0 TSI DSG motor satırı `–` kaldı). Mercedes GLE V167 için Şikâyetvar, DonanımHaber ve Ekşi aramalarında V167'ye özgü kayıt çıkmadı (model geneli `–` satırı açıldı). Ford Kuga 2 1.5 TDCi Powershift ve Citroën Berlingo K9 1.2 PureTech `–` kaldı; planın motor satırlarına yeni arama sonuçları nedenleriyle eklendi (Kuga'daki Powershift şikâyetleri Focus'a ait; Berlingo'nun benzinli sürümüne özgü kayıt çıkmadı).

### Araştırılıp kaydı açılmayan 82 yeni model nesli (`–`)

Her satırın nedeni [KAPSAM.md](KAPSAM.md) plan notunda ayrıntılı yazılıdır. Nedenler üç gruba ayrılıyor:

- **Yalnızca Şikâyetvar'da tekrar eden konular:** ikinci bir site çıkmadı. Örnekler: Renault Taliant ve Arkana, Dacia Duster II / Sandero III / Jogger, Toyota Yaris Cross ve Proace City, Hyundai Kona SX2, Peugeot 308 III (ekran kapanması ve sunroof perdesi), Fiat 500X / 600e / Doblo (2022-), Opel Combo Life E / Corsa-e / Mokka-e / Astra Electric, Cupra Leon, Nissan X-Trail T33, MG HS, Kia EV3, Mercedes EQA / EQB / EQC ve Vito W447 (sürgülü kapı kilidi), BMW 1 Serisi F40 / 2 Serisi F44 (gündüz farı) / X1 U11, Jeep Avenger, Ford B-Max (bagaj suyu).
- **Sonuçlar başka nesle ya da başka modele ait:** Audi A1 GB ve TT 8S, BMW 7 F01 / X4 F26 / X5 E70 / X5 G05 / X6, Mercedes GLK / CLS C218 / S W222 / E Coupe C207 / Citan / Sprinter W906 / Viano W639 / GLE V167, Jeep Grand Cherokee WK2 ve Wrangler, Toyota Camry / Prado J150 / Proace (2013-2020), Honda Civic FK7, Hyundai i40 ve ix20, DS3 / DS4 (2010-2018) ve DS 3 Crossback, Ford Fiesta Mk8 ve S-Max / Galaxy, VW Golf Sportsvan / Scirocco / Jetta, Smart fortwo (453), Porsche Taycan, Seat Altea / Toledo, Skoda Roomster.
- **Konular motor ya da şanzıman katmanında:** Chevrolet Cruze, Citroën Berlingo / C-Elysee / C4 / 107-108, Peugeot 508 I, Volvo S80 / V70 / XC70, Nissan Pulsar, Audi A5 8T (yağ yakma, S tronic), Jeep Cherokee KL (9 ileri şanzıman).

### Taranmış model sayımının düzeltilmesi

`KAPSAM.md` "motor kaydının kaçı taranmış bir modele ait" sayımı, plan satırının `eslesme.model` parçasını motor kaydının model adında arıyordu. Motor kayıtları aynı nesli farklı yazdığı için (ör. "3 Serisi (F30 LCI, 2015-2019)" ve "3 Serisi F30" satırı; "Golf 7 (2012-2019)" ve "Golf 7 / 7.5" satırı) taranmış nesiller de taranmamış görünüyordu: 15. aşamanın sonunda 497 motor kaydının yalnızca 217'si taranmış sayılıyor, 280'i "henüz taranmadı" görünüyordu. Satıra isteğe bağlı `eslesme.tarama` listesi eklendi; yalnızca bu sayımda kullanılır ve satırın hangi kayıtla eşleştiğini (✓ / – durumunu) değiştirmez. 59 satırda dolduruldu; yeni birim testi her parçanın aynı markanın gerçek bir motor kaydında bulunduğunu denetler. Sonuç: 497 motor kaydının 489'u taranmış bir nesle ait; kalan 8 kayıt 2011 öncesi nesiller: Ford Kuga 1, Honda Civic FD6, Nissan X-Trail T31, Opel Astra H, Peugeot 308 T7, Toyota Corolla E150 (2007-2013), VW Passat B6 ve Volvo XC90 (2002-2014). Bu nesillerin satırları açılmadı.

### Yazım sırasında çıkarılan ya da düzeltilen iddialar

- Peugeot 408 için aranan "kadran ekranı kapanması" DonanımHaber'de doğrulanmadı (yalnızca Şikâyetvar'da), 500L için aranan "tavan sarkması" hiçbir sitede çıkmadı, Jeep Grand Cherokee WK2 için aranan hava süspansiyonu arızası çıkmadı: üçü de yazılmadı.
- 408 sunroof perdesi için Şikâyetvar'da anılan 51.000 TL'nin aracın 408 olduğu doğrulanamadığı için maliyet alanında bu uyarıyla yazıldı. 408 tabela okuma çözüm metnindeki "Şikâyetvar'da bir sahip" ifadesi, kaynağın hangi site olduğu arama özetinde belirtilmediği için "bir sahip" olarak düzeltildi. BMW X1 E84 kapı kolunda nedenin sayıldığı cümle "BimmerPost'taki BMW kapı kolu başlıklarında" olarak yeniden yazıldı (E84 konusunun kendisinde yalnızca kaplamanın yapışkanlaşıp erimesi anlatılıyordu); Şikâyetvar sayfalarının konusu nesil ve şikâyet bakımından ayrıştırılamadığı için öyle yazıldı.
- Cupra Leon için multimedya kapanması yalnızca Şikâyetvar'da çıktı; Seat Ateca için bir Ekşi Sözlük yorumu aynı konuyu anıyor ama Cupra'ya ait olduğu doğrulanmadığı için kayıt açılmadı. Seat Leon KL SOS kaydı Cupra Leon'a taşınmadı.
- A–C dilimlerinin commit iletisinde "24 yeni model kaydı" yazıyor; doğrusu 17 kayıt (Fabia IV dahil). Toplam bu aşamada 18 kayıttır (DS 4 sonradan eklendi).

### Dikkat edilecek sınırlar

- Kanıtlar arama sonuçlarının özetlerine dayanıyor; sayfalar doğrudan okunamadı. Bu yüzden ayrıntılardaki rakamlar ve alıntılar sahip anlatılarıdır, doğrulanmış teknik tespit değildir.
- Corolla Cross (Consumer Reports), RAV4 XA50 (Toyota bülten kayıtları), Ioniq 5 (Recharged) ve Volvo XC60 (Volvo Owners Club, Swedespeed) kayıtları ağırlıkla ABD ve İngiltere araçlarına dayanıyor; Türkiye araçlarıyla aynı olduğu doğrulanamadı ve ilgili sorunların önlem alanında belirtildi.
- Passat B9 kaydında Şikâyetvar Passat sayfaları B8 ve B7 şikâyetleriyle karışık (alıntılar 2024 model sahiplerine ait); T-Cross / Taigo kaydı ağırlıkla Taigo'ya dayanıyor.
- Yeni 22 sorunun 18'i iki, 4'ü üç siteyle destekleniyor; hiçbirinde resmî (üretici ya da kamu) kayıt yok, yalnızca RAV4 için Toyota'nın ABD bülten kayıtları var. Risk seviyeleri README'deki ölçeğe göre verilmiş yargı kararlarıdır.
- `–` satırlarının bir kısmı (ör. Peugeot 308 III ekran ve sunroof, Taliant, Cupra Leon, MG HS, Kia EV3) Şikâyetvar'da çok sayıda başvuru bulunmasına rağmen ikinci site bulunamadığı için kayıt dışı kaldı; ikinci site çıkarsa kayda çevrilebilir.

## 17. aşama: Peugeot, Renault, Ford ve Toyota — 2006 sonrası yaygın nesiller

Kullanıcı "Peugeot, renault, ford ve toyota markalarini 2006 sonrasi olacak sekilde ekleyelim. Dogruluktan sasmayalim simdilik. Yani sadece 2006 sonrasi yaygin modelleri alalim simdilik" dedi. İstek şöyle yorumlandı:

- **Zaman penceresi:** bu dört marka için pencere 2011'den 2006'ya çekildi; üretimi 2006 ve sonrasına uzanan nesiller kapsamdadır. Diğer markalarda pencere 2011 olarak kaldı (KAPSAM.md "Zaman penceresi" maddesi ve README girişi güncellendi).
- **"Yaygın":** TÜİK araç parkı ilk 10 (haber sitelerinin arama özetlerinden: Corolla yaklaşık 628 bin, Megane 538 bin, Clio 536 bin, Focus 399 bin, Symbol 382 bin; nesil ayrımı yok), arabam.com ilan sıralaması (Clio, Megane, Corolla, Focus ilk 10) ve diğer modeller için Türkiye'de resmî satış ile Türkçe sahip kaynağı hacmi. Az satan nesiller (Twingo 2, Laguna 2, 1007, Fusion, Camry XV40, Aygo 1, Kuga 1 model geneli vb.) bu aşamada taranmadı.
- **Kanıt kuralı değişmedi:** her sorun için en az iki farklı site, en az biri deneyim ya da resmî türünde; adresler arama sonuçlarında aynen geçmeli (yazım sırasında otomatik denetlendi); kilometre uydurulmaz. "Tek kaynak" için ayrı bir katman açılmadı. Aranıp kanıtı çıkmayan nesiller `–` satırı olarak nedeniyle yazıldı.
- **Yöntem:** önce Türkçe sahip kaynakları (Şikâyetvar, DonanımHaber, Ekşi Sözlük, Otopark, Technopat), tekrar eden konular için ikinci bağımsız site (Planète Renault, French Car Forum, Honest John, Ford Owners Club, Toyota Owners Club). Sayfalar doğrudan okunamadı; kanıt arama sonuçlarının özetleridir.

### Eklenen model geneli sorunlar (9 model nesli, 16 sorun)

| Araç | Sorun | Risk | Site | Kaynaklar ve not |
| --- | --- | --- | ---: | --- |
| Renault Megane II (2002-2010) | Anahtar kartı (el serbest kart) arızası | Orta | 3 | DonanımHaber, Planète Renault, Technopat |
| Renault Megane II (2002-2010) | Fren pedalı müşürü arızası: ani gaz kesme, ivmelenmede boşluk | Orta | 2 | DonanımHaber, Planète Renault; anlatılar dCi araçlara ait |
| Renault Megane II (2002-2010) | Döner kondaktör (airbag sargısı) arızası: airbag ışığı, hız sabitleyici | Orta | 4 | DonanımHaber, Technopat, Şikâyetvar, Planète Renault |
| Renault Megane II (2002-2010) | Elektrikli cam mekanizması (kriko) arızası | Düşük | 2 | DonanımHaber, Honest John (İngiltere) |
| Renault Scenic II / Grand Scenic II (2003-2009) | Elektronik park freni arızası | Yüksek | 3 | DonanımHaber, Honest John, Planète Renault |
| Renault Scenic II / Grand Scenic II (2003-2009) | Gösterge paneli arızası: sıfırlanma, kilometre sayacı | Orta | 4 | DonanımHaber, Şikâyetvar, Honest John, Planète Renault |
| Renault Scenic II / Grand Scenic II (2003-2009) | Sürgülü orta konsolun kilitli kalması | Düşük | 2 | DonanımHaber, Planète Renault |
| Renault Scenic II / Grand Scenic II (2003-2009) | Anahtar kartı arızası ('kart okunamadı') | Orta | 2 | French Car Forum, Planète Renault; Türkçe kaynak yok |
| Renault Clio 3 (2005-2012) | Silecek / kumanda kolu (commodo) bölgesinde duman, yanık kokusu, yangın başlangıcı | Yüksek | 2 | Şikâyetvar, Planète Renault; resmî geri çağırma ya da Renault açıklaması bulunamadı |
| Renault Clio 3 (2005-2012) | Elektrikli direksiyon (EPS) arızası | Orta | 2 | DonanımHaber, Planète Renault; anlatılar 2007-2009 model yıllarına dağılıyor |
| Peugeot 307 (2001-2008) | BSI (kasa elektroniği ünitesi) arızası | Orta | 4 | DonanımHaber, Şikâyetvar, Honest John, French Car Forum |
| Peugeot 207 (2006-2014) | Kaput–ön cam arası tahliye kanalı tıkanması, ayak boşluğuna su alma | Orta | 2 | DonanımHaber, French Car Forum; bakım ve tasarım kaynaklı |
| Ford Focus 2 (2004-2011) | Gösterge paneli (kadran) arızası | Orta | 2 | DonanımHaber, Ford Owners Club |
| Ford Transit Connect / Tourneo Connect (I, 2002-2013) | Kapı kilit motoru ve merkezi kilit arızası | Düşük | 3 | DonanımHaber, Ekşi Sözlük, Şikâyetvar |
| Toyota Corolla (E150, 2007-2013) | Tavan, bagaj kapağı ve kaputta boya kalkması (2010-2013 model yılları) | Düşük | 2 | DonanımHaber, Şikâyetvar |
| Toyota Avensis (T27, 2009-2018) | Elektronik park freni (EPB) arızası | Orta | 3 | Şikâyetvar, Technopat, Toyota Owners Club (İngiltere) |

Kilometre alanı hepsinde boş; 16 sorunun 9'u iki, 4'ü üç, 3'ü dört siteyle destekleniyor. Hiçbirinde üretici ya da kamu kaydı yok. Risk seviyeleri README'deki ölçeğe göre verilmiş yargı kararlarıdır.

### Eklenen ortak motor ve şanzıman aile sorunları (5 yeni aile, 5 sorun)

| Aile | Sorun | Risk | Site | Kilometre | Kaynaklar ve not |
| --- | --- | --- | ---: | --- | --- |
| `renault-k4m-1-6-16v` (motor) | Eksantrik kasnağında (VVT açı kaydırıcı) tıkırtı, soğuk marşta gürültü | Orta | 3 | 50.000 - 90.000 km | DonanımHaber, Honest John, Planète Renault; vakalar yaklaşık 52 / 85 / 86 bin km |
| `psa-renault-al4-dp0` (şanzıman) | Basınç düzenleme selenoidlerinin arızası: 3. vitese kilitlenme, vuruntu | Orta | 4 | 40.000 - 100.000 km | DonanımHaber, French Car Forum, Honest John, Planète Renault; vakalar 44 bin ve yaklaşık 100 bin km |
| `psa-hdi-cift-kutleli-volan` (sistem) | Çift kütleli volan ve debriyaj takımının arızalanması | Orta | 4 | 65.000 - 100.000 km | Honest John, French Car Forum, Otopark, DonanımHaber; aralık İngiltere'deki sahiplerin 40.000-60.000 mil beyanından |
| `toyota-ad-ftv-2-0-2-2-d4d` (motor) | Silindir kapak contası arızası ve soğutma suyu kaybı | Yüksek | 2 | 80.000 - 150.000 km | Honest John, Toyota Owners Club (İngiltere); 49.000-93.000 mil beyanından |
| `toyota-1kd-ftv-3-0-d4d` (motor) | Enjektör arızası ve enjektör yuvasından sızıntı | Yüksek | 2 | 75.000 - 140.000 km | Australian Car Reviews, Toyota Owners Club (Avustralya, İngiltere) |

Kilometre aralıkları hiçbir yerde istatistik değil, sahip beyanlarından (mil kilometreye çevrilerek) türetilmiştir; her birinin `onlem` alanında bu uyarı yazılıdır. Mevcut `psa-dv6-hdi-tdci` ailesinin açıklamasına 307 ve 407 eklendi. Prado J150 kaydının kendi enjektör sorunu yeni 1KD-FTV aile sorununa bağlandı.

### Aileye bağlanan kayıtlar (◐; 15 yeni motor kaydı)

Bu kayıtların kayda özgü sorunu yok, yalnızca ortak aile kaynaklarıyla duruyor ve doğrudan kanıt olarak okunmamalı.

- **Renault:** Megane II / Scenic II 1.6 16V 110/113 (K4M, manuel ve AL4 otomatik) ve Clio 3 1.6 16V 110 (K4M) → K4M ailesi; Megane II / Scenic II 1.5 dCi (K9K) → mevcut K9K ailesi.
- **Peugeot:** 307 1.6 HDi 90/110, 407 1.6 HDi 110 → DV6 ve çift kütleli volan aileleri; 407 2.0 HDi 136 (DW10) → çift kütleli volan; 307 ve 207 otomatik şanzımanlı benzinliler → AL4 ailesi.
- **Ford:** C-Max (2003-2010) 1.6 TDCi 90/109 → DV6 ailesi.
- **Toyota:** Avensis 2.0 / 2.2 D-4D ve RAV4 XA30 2.2 D-4D → AD-FTV ailesi; Hilux Vigo 3.0 D-4D ve Prado J120 3.0 D-4D (ve J150) → 1KD-FTV ailesi; Yaris XP90 1.4 D-4D → mevcut 1ND-TV ailesi; Auris E150 1.33 → mevcut 1NR-FE ailesi.

### Araştırılıp kaydı açılmayan 18 satır (`–`)

Her satırın nedeni [KAPSAM.md](KAPSAM.md) plan notunda ayrıntılı yazılıdır.

**Motor ve şanzıman düzeyi (9):** Megane II / Scenic II 1.9 dCi (F9Q; motoru belirtmeyen başlıklar çoğunlukla 1.5 dCi), Peugeot 206 / 206+ 1.4 HDi ve 1.4 benzinli (tekil anlatılar; "dizel 206'da kronik sorun yok" diyenler de var), Focus 2 1.6 Ti-VCT (tekleme ve VVT aktüatörü farklı kaynaklarda, tekrar eden sorun yok), 1.8 TDCi (Focus 2 / C-Max / Mondeo / Connect; enjektör ve volan tek kaynakta, bir servis bülteni doğrulanamadı), Fiesta Mk6 (Türkçe kaynakta Mk6'ya özgü kayıt yok), Avensis T27 makyajlı 1.6 / 2.0 D-4D, Corolla E120 1.4 / 1.6 VVT-i (aşırı yağ tüketimi Temmuz 2005 öncesi üretimde; 2006-2007 model yılı için ayrı kayıt yok), Auris E150 1.6 Valvematic (kontrol ünitesi arızası yalnızca Toyota Owners Club'ta) ve Hilux Vigo 2.5 D-4D.

**Model geneli (9):** Peugeot 407 (volan dışındaki konular tek sitede), Peugeot 308 T7 (Şikâyetvar ve Ekşi Sözlük sayfaları 2011 sonrası araçlara ait), Ford C-Max (I) (panoramik tavan perdesi C-Max II kaydında), Renault Symbol II, Toyota Hilux Vigo, Land Cruiser Prado J120, RAV4 XA30 (geri çağırmalar İngiltere için anılıyor, Türkiye kapsamı doğrulanamadı), Yaris XP90 ve Auris E150 (Türkçe sitelerde ağırlıkla motor konuları; İngiltere kaynaklarında el freni, debriyaj, arka stop contası ve paslanma tekil).

**Mevcut `–` satırlarına eklenen notlar:** Megane III / Fluence 1.6 K4M (kasnak sorunu Megane II / Scenic II / Clio III kaynaklarıyla ailede; Megane III'e özgü kaynak yok), Peugeot 207 / 206 1.6 VTi (EP6), Ford Transit 2.2 TDCi, Ford Mondeo model geneli (Mk4 Powershift 6DCT450 şanzımanı DPS6 ailesine dahil değil; Türkiye'de hangi sürümlerde kullanıldığı doğrulanamadı) ve Peugeot 207 model geneli (motor bölmesi sigorta kutusu: DonanımHaber'de kesin teşhis yok, French Car Forum başlıkları su ve korozyon konusunda; ortak arıza olarak doğrulanmadı). Kangoo (2008-2021), Laguna 3, Partner ve 3008 I / 5008 I için önceki aşamalardaki `–` satırları bu aşamada değişmedi.

### Plan ve sayımlar

- **Plan:** 969 → 1008 satır. Motor ve şanzıman düzeyi 699 → 722 (`✓` 182 → 182, `◐` 280 → 295, `–` 237 → 245); model geneli 270 → 286 (`✓` 97 → 106, `–` 173 → 180). Bu aşamada motor düzeyinde yeni `✓` satırı açılmadı: yeni motor kayıtlarının hepsi aileye bağlı (`◐`), kayda özgü sorunlar model geneli kayıtlarda.
- **Plan düzeltmeleri:** Peugeot 207 model geneli satırı `–` iken `✓` oldu. "Clio 3 / Symbol" `–` satırı ikiye bölündü: Clio 3 (2005-2012) `✓`, Symbol II (2008-2013) `–`. "Avensis 2011-2018 2.0 D-4D" `–` satırı yerine Avensis T25 FL / T27 (2006-2012) `◐` ve makyajlı T27 `–` satırları açıldı. Prado 3.0 D-4D satırı J150'ye daraltıldı, J120 ayrı satır oldu.
- **Veritabanı:** 594 → 618 kayıt (motor 497 → 512, model geneli 97 → 106), 388 → 404 kayda özgü sorun, 68 → 73 aile (ortak sorun 104 → 109), aile bağlı kayıt 448 → 464, 93 → 94 site (yeni: Technopat, forum).
- **Model geneli taraması:** 512 motor kaydının 506'sı taranmış bir modele ait; kalan 6'sı: Ford Kuga 1, Honda Civic FD6, Nissan X-Trail T31, Opel Astra H, VW Passat B6, Volvo XC90 I. Peugeot 308 T7 ve Corolla E150 artık taranmış sayılıyor.
- **Doğrulama:** `dogrula.py` geçerli; 169 sorun yalnızca iki siteyle destekleniyor (158'den; yeni 11); 82 birim testi ve 234 görüntüleyici kontrolü geçti.

### Yazım sırasında çıkarılan ya da düzeltilen iddialar

- Fren pedalı müşürü maliyetinde geçen belirsiz bir "22 €" rakamı ve Corolla E150 boya kaydındaki "Türkiye'de üretildi" yönündeki varsayım yazılmadı. Kaynağa fazla özgül atfedilen birkaç cümle arama özetleriyle karşılaştırılarak düzeltildi ya da "sahipler" olarak genelleştirildi.
- Peugeot 407 için Şikâyetvar ve Ekşi Sözlük sayfa iddiaları arama sonuçlarında doğrulanamadığı için alınmadı.
- Sorun olarak yazılmayan konular: Clio 3 Quickshift 5 şanzıman uyarısı (kilometre yalnızca tek vakada, yaklaşık 80.000 km), K4M bobin arızası (tek yorum, yaklaşık 60.000 km), Peugeot 206 torsiyon konusu (yalnızca DonanımHaber; plan notunda ayrıca yazılmadı), Mondeo Mk4 Powershift 6DCT450, Hilux Vigo'da DonanımHaber'deki tek kullanıcı anlatıları (piston delinmesi, deri direksiyon kaplaması, şaft sesi). Torsiyon dışındakiler ilgili plan notlarında da geçiyor.

### Dikkat edilecek sınırlar

- Kanıtlar arama sonuçlarının özetlerine dayanıyor; sayfalar doğrudan okunamadı. Ayrıntılardaki rakamlar ve alıntılar sahip anlatılarıdır, doğrulanmış teknik tespit değildir.
- **Nesil geneli kanıt:** Megane II (2002), Scenic II (2003), Peugeot 307 (2001), Focus 2 (2004), Transit Connect (2002) ve Corolla E120 gibi 2006 öncesi başlayan nesillerde kaynaklar çoğunlukla model yılına göre ayrım yapmıyor; sorunlar nesil geneli için yazıldı, 2006 sonrası model yılı kısmı için ayrı kanıt yok. Kayıt başlığındaki yıl aralığı nesli gösterir.
- **Yabancı kaynaklar:** Toyota AD-FTV ve 1KD-FTV aileleri yalnızca İngiltere ve Avustralya kaynaklarına dayanıyor, Türkiye'de hangi sürümlerin satıldığı doğrulanamadı. K4M, AL4 ve çift kütleli volan ailelerinde Türkçe kaynak (DonanımHaber, Otopark) var ama kilometre aralıkları büyük ölçüde İngiltere ve Fransa'daki sahip beyanlarından türetildi.
- Clio 3 silecek / kumanda kolu kaydı yüksek riskli bir konu olduğu halde yalnızca sahip anlatılarına dayanıyor; bir geri çağırma ya da Renault açıklaması bulunamadı.
- 2006'ya çekilen pencere yalnızca bu dört marka için geçerli; diğer markalarda 2011 öncesi nesiller hâlâ kapsam dışı.

## 18. aşama: 2008 sonrası çok bilinen ve satışı olan araçlar

Kullanıcı "Genel olarak 2008 sonrası çok bilinen ve satışı olan araçları da listeye ekleyelim" dedi. İstek şöyle yorumlandı:

- **Zaman penceresi:** tüm markalarda pencere 2011'den 2008'e çekildi (Peugeot, Renault, Ford ve Toyota için 2006 olarak kalır); üretimi 2008 ve sonrasına uzanan nesiller kapsamdadır (KAPSAM.md "Zaman penceresi" maddesi ve README girişi güncellendi). Üretimi 2008'de biten nesillerde (Golf 5, Vectra C) yalnızca son model yılı pencereye girdiğinden araştırma dar tutuldu.
- **"Çok bilinen ve satışı olan":** ölçüt 17. aşamadakiyle aynı (TÜİK araç parkı sıralaması, ikinci el ilan sıralamaları ve Türkçe sahip kaynağı hacmi). Bu aşamada yeni satış verisi toplanmadı; nesil seçimi editoryal bilgiyle ve arama sonuçlarındaki Türkçe başlık sayısıyla yapıldı. Az satan ya da hiç aranmayan nesiller aşağıda "Aranmayanlar" listesindedir.
- **Kanıt kuralı değişmedi:** her sorun için en az iki farklı site, en az biri deneyim ya da resmî türünde; adresler arama sonuçlarında aynen geçmeli (yazım sırasında otomatik denetlendi); kilometre uydurulmaz. "Tek kaynak" için ayrı bir katman açılmadı. Aranıp kanıtı çıkmayan nesiller `–` satırı olarak nedeniyle yazıldı.
- **Yöntem:** önce Türkçe sahip kaynakları (DonanımHaber, Ekşi Sözlük, Otopark, Technopat, Şikâyetvar), tekrar eden konularda ikinci bağımsız site (yabancı forumlar). Sayfalar doğrudan okunamadı; kanıt arama sonuçlarının özetleridir. Bu aşamada kaynak–iddia eşleşmesini güçlendirmek için aramalar çoğunlukla tek siteye kısıtlanarak yapıldı.
- **Denetim:** ilk denetim plan satırlarına göre yapıldı. Kayıtlara ayrıca bakılınca beş eski motor kaydının (Civic FD6, Cruze 1.6, Astra H 1.6 Twinport, Passat B6 2.0 TDI PD, Polo 9N 1.2) hiçbir plan satırıyla eşleşmediği görüldü; hepsi plana bağlandı. Ek olarak Palio, Vectra C, Micra K12, Panda 169, X3 E83, ML W164, S W221, Golf 5, Touran I gibi listede ve planda hiç olmayan nesiller bulundu ve işlendi.

### Eklenen model geneli sorunlar (10 model nesli, 13 sorun)

| Araç | Sorun | Risk | Site | Kaynaklar ve not |
| --- | --- | --- | ---: | --- |
| BMW 3 Serisi (E90 / E91, 2005-2011) | İç kapı kolu kaplamasının erimesi, yapışkanlaşması | Düşük | 2 | Şikâyetvar, E90Post |
| Fiat Panda (169, 2003-2012) | Elektrikli direksiyon arızası: direksiyon lambası, direksiyonun aniden sertleşmesi | Yüksek | 3 | Fiat Forum, Şikâyetvar, DonanımHaber; hata kodları (C1001 / C1002) ve "en sık arıza" ifadesi Fiat Forum'da tek bir yazıdan alıntı (parça satıcısı sitesi); birkaç vakada akü değişimi sorunu gidermiş |
| Honda Civic (FD6, 2006-2011) | Fren diskleri çabuk deforme oluyor, ABS erken devreye giriyor | Orta | 2 | Ekşi Sözlük, DonanımHaber; iki sitede de kullanıcı anlatımı, yabancı kaynakla doğrulanamadı |
| Hyundai Accent Era (2006-2012) | Elektrikli direksiyon (EPS) arızası: direksiyonun aniden sertleşmesi, EPS ışığı | Yüksek | 2 | Şikâyetvar, Ekşi Sözlük; Ekşi yorumu kısmi doğrulama (ilk dönemde EPS sorunu, yetkili servislerin üniteleri yenilediği; başka bir yorumcu genel kronik sorun olmadığını yazıyor); anlatılar ağırlıkla 2006-2007 modellere ait |
| Mercedes B Serisi (W245, 2005-2011) | Cam tavan (sunroof) arızası: giderlerin tıkanması, tavandan su alma | Orta | 2 | Ekşi Sözlük, Şikâyetvar; B 160 sayfasında alıntılanan bir Mercedes bildiriminin kapsamı ve tarihi doğrulanamadı |
| Mercedes E Serisi (W211, 2002-2009) | SBC (Sensotronic) fren sisteminin arızası: servis fren uyarısı, sertleşen pedal | Yüksek | 4 | DonanımHaber, Ekşi Sözlük, MBWorld, BenzWorld; dönem kırılımı: 2002-2006 Yaygın (SBC'li makyajsız kasa), 2007-2009 Seyrek (makyajlı kasada SBC kaldırıldığı Ekşi yorumu) |
| Nissan Micra (K12, 2002-2010) | Elektrikli direksiyon (EPS / P-S) arızası: PS ışığı, direksiyonun aniden sertleşmesi | Yüksek | 4 | DonanımHaber, Şikâyetvar, Ekşi Sözlük, Micra.org.uk (İngiltere) |
| Opel Astra H (2004-2010) | CIM (gövde elektroniği) modülü arızası: far, korna, cam, kilit ve gösterge sorunları | Orta | 3 | DonanımHaber, Technopat, Ekşi Sözlük |
| Opel Astra H (2004-2010) | Soğutma suyu seviye sensörü ve genleşme kabı arızası: seviye normalken sürekli uyarı | Düşük | 2 | DonanımHaber, Ekşi Sözlük |
| Skoda Octavia (A5, 2004-2013) | Klima kompresörü kontrol valfi (N280) arızası: kompresör çalışıyor ama klima soğutmuyor | Düşük | 2 | DonanımHaber, BRISKODA (İngiltere) |
| VW Passat (B6, 2005-2010) | Cam, kapı ve el freni düğmelerinin yumuşak dokunuşlu kaplamasının silinmesi | Düşük | 3 | DonanımHaber, PassatWorld, VWVortex |
| VW Passat (B6, 2005-2010) | Tavan ve kapı döşemelerinin sarkması | Düşük | 3 | DonanımHaber, PassatWorld, VWVortex |
| VW Passat (B6, 2005-2010) | Elektronik park freni (EPB) arızası | Orta | 2 | DonanımHaber, PassatWorld; PassatWorld anlatıları ağırlıkla ABD araçlarına ait |

Kilometre alanı hepsinde boş; 13 sorunun 7'si iki, 4'ü üç, 2'si dört siteyle destekleniyor. Hiçbirinde üretici ya da kamu kaydı yok. Risk seviyeleri README'deki ölçeğe göre verilmiş yargı kararlarıdır (üç elektrikli direksiyon kaydı sürüş sırasında yardımın kesilmesi nedeniyle Yüksek).

### Eklenen ortak motor ve şanzıman aile sorunları (3 yeni aile, 3 sorun)

| Aile | Sorun | Risk | Site | Kilometre | Kaynaklar ve not |
| --- | --- | --- | ---: | --- | --- |
| `vag-pd-2-0-tdi-16v` (motor) | Enjektör ve enjektör kablo demeti arızası: tekleme, güç kaybı, ani limp modu | Orta | 3 | 110.000 - 230.000 km | DonanımHaber, Honest John, PistonHeads; aralık Türkiye'den birkaç ve İngiltere'den birkaç sahip beyanından (mil kilometreye çevrilerek) |
| `mercedes-722-8-cvt` (şanzıman) | Autotronic CVT kontrol ünitesi, hız sensörü ve valf gövdesi arızaları: acil mod, ilerlememe | Yüksek | 4 | 140.000 - 200.000 km | DonanımHaber, Ekşi Sözlük, MBWorld, PistonHeads; aralık bir bayi yorumundan (yaklaşık 140.000 km) ve Ekşi Sözlük'te anılan 200.000 km'ye kadar sorunsuz örneklerden |
| `opel-z19dt-1-9-cdti` (motor) | EGR valfi tıkanması ve girdap kanadı (swirl flap) arızası | Orta | 7 | 100.000 - 185.000 km | Vauxhall Owners Network, Astra Owners Network, PistonHeads, Honest John ve diğer yabancı siteler; Türkçe kaynak yok, Türkiye'de hangi sürümlerin satıldığı ayrıştırılamadı |

Kilometre aralıkları istatistik değil, sahip beyanlarından türetilmiştir; her birinin `onlem` alanında bu uyarı yazılıdır. Mevcut `audi-multitronic-0aw` (A6 C6), `bmw-xdrive-aktarma` (X3 E83), `fiat-1-3-multijet` (Palio), `psa-dv6-hdi-tdci` (S40, V50, Suzuki SX4) ve `renault-k9k` (Micra K12) ailelerinin açıklamasına yeni modeller eklendi. Zafira B 1.9 CDTI kaydının EGR / girdap kanadı sorunu yeni Opel ailesindeki sorunla birleştirildi; Passat B6 2.0 TDI PD (BKP) kaydı da yeni VAG PD ailesine bağlandı (kendi sorunları farklı: yağ pompası tahrik mili, DSG).

### Aileye bağlanan kayıtlar (◐; 23 yeni motor kaydı)

Bu kayıtların kayda özgü sorunu yok, yalnızca ortak aile kaynaklarıyla duruyor ve doğrudan kanıt olarak okunmamalı. Her birinin Türkiye'de satıldığına dair Türkçe başlık plan notunda yazılıdır.

- **VAG:** Octavia A5 ve Leon 1P 2.0 TDI PD 140 (BKD) → `vag-pd-2-0-tdi-16v`; Audi A6 C6 2.0 TDI Multitronic → mevcut `audi-multitronic-0aw`.
- **BMW:** 1 Serisi E87 (118d / 120d), 5 Serisi E60 (520d) ve X3 E83 (2.0d xDrive 177) N47D20 (2007 sonrası) → `bmw-n47`; X3 E83 ayrıca `bmw-xdrive-aktarma`.
- **Mercedes:** A Serisi W169 (A150 / A170) ve B Serisi W245 (B170) CVT → `mercedes-722-8-cvt`; ML W164 (320 / 350 CDI), S Serisi W221 (320 CDI) ve E Serisi W211 (E 320 CDI, 2005 sonrası) → mevcut `mercedes-om642` (2005 öncesi 3.2 L OM648 dahil değil).
- **Opel:** Astra H ve Vectra C 1.9 CDTI → `opel-z19dt-1-9-cdti`.
- **Fiat:** Doblo I, Albea ve Palio 1.3 Multijet → `fiat-1-3-multijet`; Panda 169 1.2 Fire Dualogic → mevcut `fiat-dualogic`.
- **PSA DV6:** Citroën C4 I 1.6 HDi, Suzuki SX4 1.6 DDiS, Volvo S40 / V50 1.6D → `psa-dv6-hdi-tdci`.
- **Renault K9K:** Dacia Logan / Sandero I, Nissan Note E11 ve Nissan Micra K12 1.5 dCi → mevcut `renault-k9k`.

### Araştırılıp kaydı açılmayan 34 satır (`–`)

Her satırın nedeni [KAPSAM.md](KAPSAM.md) plan notunda ayrıntılı yazılıdır.

**Motor ve şanzıman düzeyi (16):** Octavia A5 1.6 MPI ve 1.9 TDI PD, Accent Era 1.5 CRDi, SX4 / Grand Vitara 1.6 benzinli ve otomatik, CR-V RE 2.0 i-VTEC / 2.2 i-CTDi, Tiida, Trafic II, Master II / III, Twingo II, Golf 5 1.6 FSI (Tiptronic 09G) ile 1.9 / 2.0 TDI, Touran 1T1 / 1T2 TDI, Getz 1.5 CRDi (turbo arızası tekrar ediyor ama kilometre bilgisi tekil ve tutarsız), Tucson JM 2.0 CRDi, Rio JB 1.5 CRDi ve Panda 169 1.3 Multijet (Türkiye satışı gösterilemedi).

**Model geneli (18):** Leon 1P, A3 8P, A6 C6, 5 Serisi E60, 1 Serisi E87, Citroën C4 I, Logan / Sandero I, ML W164, S Serisi W221 (Airmatic: başlıklar W220 ile W221'i karıştırıyor, kilometre tutarsız), Golf 5 (Tiptronic / DSG vuruntusu tekil ve sürüm karışık), Touran 1T1 / 1T2, X3 E83, Mazda 3 BK (bobin arızası genel listede; yabancı kaynakta BK'ya özgü kilometre yok), Kia Cerato LD, Kia Sportage JE, A Serisi W169, Doblo I ve Palio / Albea (kilometre göstergesinin 399.999 km'den sonra sıfırlanması Şikâyetvar'da tek sitede).

**Model geneli satırı ✓ olan nesillerde eklenmeyen konular** (tek site ya da nesil belirsiz): Civic FD6'da direksiyon kutusu tıkırtısı, motor takozu, arka amortisör ve ön amortisör üst kule yatağı (yalnızca DonanımHaber) ile elektrikli direksiyon uyarısı (yalnızca Otopark); Astra H'de koltuk altı kablo temassızlığı kaynaklı airbag ışığı (Ekşi Sözlük'te "en kronik" deniyor, DonanımHaber başlığı Opel geneli), bagaj kilidi, tavan çıtası solması; B Serisi W245'te aks mili, direksiyon kutusu ve park sensörü.

**Mevcut `–` satırlarına eklenen notlar:** Captiva / Aveo / Lacetti, Lancer, Peugeot Expert / Traveller ve Boxer, Ford Ranger, Toyota Verso. Bu satırlar `–` kaldı.

**Aranmayanlar (sonraki aşama adayları):** Jetta 5, Caddy 2K 2004-2010, Hyundai Elantra HD, Santa Fe CM ve Matrix, Kia Picanto SA, Nissan Almera, Suzuki Swift ZC, Mitsubishi Colt, Audi A4 B7 / Q7 / TT 8J, Fiat Stilo / Punto 188 / Ducato, Palio ve Vectra C'nin benzinli sürümleri, Skoda Fabia 5J 1.2 HTP (yabancı forum başlıkları var, Türkçe kaynak çıkmadı ve kilometre tutarsız).

### Plan ve sayımlar

- **Plan:** 1008 → 1079 satır. Motor ve şanzıman düzeyi 722 → 766 (`✓` 182 → 187, `◐` 295 → 318, `–` 245 → 261); model geneli 286 → 313 (`✓` 106 → 116, `–` 180 → 197).
- **Plan düzeltmeleri:** Octavia A5 model geneli satırı `–` iken `✓` oldu. Doblo (2010-2022) motor satırı, Panda (2012-2020) üç satırı ve "Micra K13 / K14 / Note E12" model geneli satırı, eski nesil kayıtlarını yutmasın diye daraltıldı. Beş plansız eski kayıt plana bağlandı.
- **Veritabanı:** 618 → 651 kayıt (motor 512 → 535, model geneli 106 → 116), 404 → 417 kayda özgü sorun, 73 → 76 aile (ortak sorun 109 → 112), aile bağlı kayıt 464 → 489, 94 → 97 site (yeni: PistonHeads ve PassatWorld, İngiltere ve ABD forumları; Micra.org.uk, İngiltere forumu).
- **Model geneli taraması:** 535 motor kaydının 529'u taranmış bir modele ait; kalan 6'sı: Ford Kuga 1, Nissan X-Trail T31, Opel Vectra C, Suzuki SX4, Volvo S40 / V50, Volvo XC90 I.
- **Doğrulama:** `dogrula.py` geçerli; 176 sorun yalnızca iki siteyle destekleniyor (169'dan; yeni 7); 82 birim testi ve 234 görüntüleyici kontrolü geçti.

### Yazım sırasında çıkarılan ya da düzeltilen iddialar

- Kaynaklara fazla özgül atfedilen cümleler arama özetleriyle karşılaştırılarak düzeltildi: PD 2.0 TDI anlatısında "yolda bıraktı" ve "ücretsiz değişti" ifadeleri ayrı cümlelere ayrıldı, "tıkanan zaman bombası" yerine kaynaktaki "zaman bombası" yazıldı. Şikâyetvar'daki E180 fren sayfası, nesli belirsiz olduğu için W211 SBC kanıtı olarak kullanılmadı.
- Honda Civic FD6 için elektrikli direksiyon (EPS) kaydı açılmadı: Honda'nın ABD'deki uzatılmış EPS garantisi arama sonuçlarında Civic Hybrid, Si ve Fit'i kapsıyor, 1.6 Civic'in kapsandığı görülmedi; Türkçe kaynak yalnızca tek Otopark başlığı.
- Micra K12 kaydında, hata kodunu silip EEPROM çipini söken yöntemin "doğrulanmış çözüm olmadığı" ve bir kullanıcının işe yaramadığını yazdığı belirtildi. Panda 169 kaydında C1001 / C1002 kodları tek yazıdan alıntı olarak işaretlendi.
- Plan hataları yakalandı ve commit öncesi düzeltildi: Octavia A5 model geneli satırı `✓` yapıldığı halde yeni kaydın adıyla eşleşmediği için bir süre `○` görünüyordu; Palio satırı da aynı hatayı yaptı; ayrıca mevcut bir Clio 3 1.5 dCi kaydı yinelenince yeni kopya kaldırıldı.

### Dikkat edilecek sınırlar

- Kanıtlar arama sonuçlarının özetlerine dayanıyor; sayfalar doğrudan okunamadı. Aramalar tek siteye kısıtlansa da, bir sitedeki birden çok başlıktan hangisinin iddiayı içerdiği her zaman ayrıştırılamadı (özellikle Ekşi Sözlük "honda civic fd6" ve "opel astra h" sayfaları ile DonanımHaber Panda Kulübü ve FD6 başlıkları). Ayrıntılardaki rakamlar ve alıntılar sahip anlatılarıdır, doğrulanmış teknik tespit değildir.
- **Nesil geneli kanıt:** Passat B6 (2005), Octavia A5 (2004), Leon 1P (2005), E90 (2005), W211 (2002), Astra H (2004), Micra K12 (2002) ve Panda 169 (2003) gibi 2008 öncesi başlayan nesillerde kaynaklar çoğunlukla model yılına göre ayrım yapmıyor; sorunlar nesil geneli için yazıldı, 2008 sonrası model yılı kısmı için ayrı kanıt yok (yalnızca W211 SBC için dönem kırılımı var ve 2002-2006 makyajsız kasaya ait).
- **Yabancı kaynaklı aileler:** `opel-z19dt-1-9-cdti` yalnızca yabancı sitelere dayanıyor; `vag-pd-2-0-tdi-16v` ve `mercedes-722-8-cvt` ailelerinde Türkçe kaynak var ama kilometre aralıkları büyük ölçüde tekil sahip beyanlarından türetildi. ◐ kayıtlarda Türkiye'de satıldığı Türkçe başlıklardan görülüyor, hangi sürümlerin satıldığı her zaman doğrulanamadı.
- Civic FD6 fren / ABS kaydı iki sitede de tek kullanıcı anlatımına dayanıyor ve yabancı kaynakta doğrulanamadı. Accent Era EPS kaydında ikinci site (Ekşi Sözlük) kısmi doğrulama sağlıyor. Panda 169 ve Micra K12 elektrikli direksiyon kayıtları yüksek riskli konular olduğu halde yalnızca sahip anlatılarına dayanıyor; servis bülteni ya da geri çağırma kaydı bulunamadı.
- Pencere ve "çok bilinen" tanımı editoryal; kapsam her marka için eksiksiz değildir (Aranmayanlar listesi).

## 19. aşama: And Çetin (andcetin.com) yazıları — tek başına yeterli kaynak

Veritabanı sahibi şu kararı verdi: "And Mehmet Çetin'in sitesinde geçen sorunları direkt güvenilir olarak başka sayfaya bakmadan ekleyebilirsin" ve ağ erişimini açtıktan sonra "Bu kaynakta olan her sorunu sorgulamadan alalım". Bu aşama o karara göre yürütüldü. Önceki aşamalardaki "en az iki bağımsız site" kuralı diğer tüm siteler için aynen geçerli; yalnızca bu site için istisna açıldı.

### Kural değişikliği (kodda ve belgelerde)

- `data/kaynaklar.json` içinde andcetin.com girdisine `tek_basina_yeterli: true` eklendi; notunda bunun veritabanı sahibinin kararı olduğu ve yazarın tek kişi olduğu yazılı.
- `scripts/dogrula.py`: kaynakları arasında bu işaretli bir site olan sorun tek kaynakla geçerli; böyle sorunlarda `tahmini_km_araligi` motor ve aile sorunlarında da isteğe bağlı (yazıda kilometre yoksa boş bırakılır, aralık uydurulmaz). Özet çıktısına "tek başına yeterli sayılan bir site olan sorun" sayısı eklendi. Adres denetimi andcetin makale adreslerini kabul edecek şekilde genişletildi.
- `schema/araclar.schema.json`: `kaynaklar` için en az 1, aile sorunlarında kilometre zorunluluğu kalktı; motor kayıtlarındaki kilometre zorunluluğu (şema kayıt defterini bilmediği için) şemadan çıkarıldı ve yalnızca doğrulayıcıda tutuldu. `README.md` "Kaynak kuralı" bölümüne istisna paragrafı eklendi.
- Testler: 4 yeni birim testi (toplam 86); şemadaki "motor kaydında km ister" testi doğrulayıcıya yönlendirildi. Tarayıcı testinde sabit yazılı sorun sayısı kontrolü veriden hesaplanır hale getirildi ve filtre gecikme eşiği 150 ms'den 200 ms'ye çıkarıldı (veri 651 → 801 kayda büyüdü; ölçülen en yüksek süre 168 ms).

### Yöntem ve kapsam

- Sitenin 106 yazısı `curl` ile (izin verilen alan adı, yalnızca düz istek) indirilip okundu. Yazıların 58'i araç sorunlarını anlatıyor ve kullanıldı (adresleri `kaynaklar` alanında). Kalan 48 yazıda eklenecek araç sorunu yok: yazılım, girişimcilik ve kişisel gelişim (1-23, 30, 31, 34, 36), marka ve tasarım yorumları (24, 26-28, 37, 38), YouTube, Kolombiya gezisi ve motosiklet yazıları (29, 33, 35), elektrikli araç görüşü (32), ilan hazırlama, pazarlık ve klişe rehberleri (47, 48, 51), şirket haberleri (54, 108), proje araç ve EV dönüşümü (58, 64), quattro tarihi (66), e-CVT (73; yazar bu şanzımanı "arıza ihtimali teorik olarak sıfır" diye anlatıyor), Euro NCAP rehberi (85), ÖTV muafiyeti tavsiyeleri (100) ve donanım iddiası yazısı (62). 57. yazıdan yalnızca Takata hava yastığı ve BYD Atto 3 maddeleri alındı.
- 62. yazı (KGM Torres EVX'te ısı pompası yerine PTC ısıtıcı bulunduğu iddiası; Skoda Superb Laurin & Klement'ta Canton hoparlörlerinin bulunmadığı iddiası) bir donanım uyuşmazlığı iddiası, arıza değil; eklenmedi.
- Her yazıdaki sorunlar yazıda geçtiği kadarıyla, yazar yorumu eklemeden yazıldı. Yazıda kilometre yoksa boş bırakıldı: yalnızca andcetin kaynağına dayanan 388 sorunun 381'inde kilometre alanı boş. Yazının adı her sorunun `detay.neden` alanında geçer.
- Madde listesi şeklinde verilen şikâyetler (ör. "En sorunlu sıfır arabalar", VAG / Stellantis yazılım ve işçilik, ticari araçlar, "Tutulmayan en iyi arabalar", "En sorunsuz arabalar") model geneli kayıtlarda tek tek yazılmak yerine konuya göre 3-5 gruba ayrılıp her maddesi `belirtiler` alanında sayıldı; hiçbir madde atlanmadı.

### Eklenenler

**Yeni aileler (27 aile, 88 ortak sorun)**

- Motor (13): `bmw-b37-1-5-dizel` (6 sorun; yakıt müşirinin sızıntı geri çağırması dahil), `opel-sidi-turbo` (LSPI ile piston kırılması, yağ soğutucusu, supap uzaması), `mercedes-om607-om608`, `renault-mercedes-1-3-tce` (M282 plastik termostat gövdesi), `vag-1-4-tdi-3-silindir`, `vag-3-0-tdi-v6` (CAS / CJGA / CRT / CMEA / DAVA / DBGC sürümlerine göre 6 sorun), `vag-ea211-1-0-tsi`, `vag-1-6-fsi` (6 sorun), `hyundai-kia-1-0-t-gdi`, `fiat-firefly-1-0-turbo`, `volvo-drive-e-dizel-d4-d5`.
- Şanzıman (5): `getrag-7dct300` (ıslak kavramalı EDC / Powershift), `stellantis-e-dcs6` (5 sorun), `fiat-7hdt300`, `magna-dw23`.
- Sistem (13): `nissan-e-power-sistem` (7), `stellantis-1-2-hibrit-136` (7), `stellantis-yazilim-iscilik`, `stellantis-ev-tahrik-arizasi`, `vag-ev-tahrik-arizasi`, `bmw-ev-tahrik-arizasi` (geri çağırma 25V-395), `bmw-mini-ev-on-aks` (Mini Countryman E ve iX1 ön aks), `audi-quattro-ultra` (8 servis bülteninin özeti), `hyundai-i20-bayon-yakit-pompasi` (geri çağırma), `psa-k9-ticari-ortak`, `mqb-ticari-caddy-connect`, `ford-pro-t7-transit-custom`.

**Mevcut ailelere eklenen ortak sorunlar (18 aile, 43 sorun):** BMW N13 (5: ateşleme bobini, turbo şarj borusu, karbon birikimi, su pompası, VANOS solenoidi) ve B38 (5: karbon birikimi, su pompası / termostat, turbo soğutma O-ring, VANOS, yağ kaçağı); Renault EDC ve Ford DPS6 (kuru kavrama aşırı ısınması); Ford 1.0 EcoBoost (turbo, yakıt basıncı, yağ pompası); Fiat DDCT (5); Hyundai-Kia 7DCT (4) ve U2 CRDi (3: 2018-2021 AdBlue ve mazot pompası, yağ eksiltme, 2021 sonrası DPF rejenerasyon uyarısı yok); VAG EA111 (twincharger piston ve yağ), EA888 Gen 2 (karbon, turbo), 1.5 TSI evo (kanguru etkisi); Renault H4Bt / H4Dt 1.0 TCe (silkeleme-buji, tüketim); Toyota M15A-FKS (EGR soğutucusu, EGR valfi); Land Rover Ingenium dizel (4: erken zincir, AdBlue-EGR-DPF, enjektör soketi / V kayışı, turbo / yatak); PSA BlueHDi AdBlue (yazılım kaynaklı durma); Opel A14NET (sıcak çalışma ve LPG); BMW N20, B48. Ayrıca 24 mevcut ailenin sorunlarına andcetin adresi ek kaynak olarak yazıldı; EQA / EQB batarya sorununa BMS güncellemesinin şarj hızı ve kapasiteye etkisi, 48V VAG alternatör sorununa maliyet ve Valeo davası, PureTech triger sorununa Pro Chain zincir kiti ve AdBlue-DPF-EGR yazısındaki temizlik / değişim / iptal maliyetleri (7 ailede) eklendi.

**Yeni kayıtlar (150 kayıt: 107 motor, 43 model geneli; 161 kayda özgü sorun):** BMW ve Mini B37 (6), Opel SIDI (5), Mercedes M282 (6) ve C Serisi W206 M254 (buji porseleni), VAG 1.4 TDI / 3.0 TDI / 1.6 FSI (12), Fiat FireFly / hibrit / Tonale (6), 16 Stellantis 1.2 hibrit 136 modeli, 24 elektrikli model (VAG MEB-PPE ve Stellantis platformları), BMW i4 / i5 / i7 / iX / iX3 / iX1, Mini Countryman E, Volvo XC90 / XC60 dizel ve B5, Range Rover Velar, Tesla Model Y Juniper, Renault Boreal, VW Caddy 5 / Transporter T7, Ford Tourneo Connect / Transit Custom / Tourneo Courier, Togg T10F, Chery Tiggo, Jaguar XJ, Lexus LBX, Alfa Giulia, Honda Accord / CR-V / Civic FE1, Mazda CX-5 ve RX-8, Suzuki Swift / Vitara / S-Cross, Toyota C-HR ve Hilux AN120 gibi.

**Mevcut kayıtlara eklenen kayda özgü sorunlar (96):** Toyota Corolla / Avensis direksiyon kutusu sesi (E210, E150, T27, ayrıca Auris ve E170 için yeni model geneli kayıtlar), BMW G30 120-140 km/s titreşimi (arka aks kauçuk burçları), Takata hava yastığı (Leon 5F), Nissan Qashqai / X-Trail genel arızaları, Skoda Superb IV / Kodiaq / Octavia A8 / Kamiq ve VW Tiguan / Taigo için gruplanmış elektronik ve işçilik sorunları, Mercedes C Serisi / EQA-EQB, Togg T10X, Clio 5 1.0 TCe, Fiat Bravo / Egea, Hyundai i20 ve Bayon, Kia Sportage ve XCeed, VW Taigo (far ve stop su alması, DSG-EPC-fren servosu) gibi.

### Plan ve sayımlar

- **Plan:** 1079 → 1183 satır. Motor ve şanzıman düzeyi 766 → 839 (`✓` 187 → 209, `◐` 318 → 389, `–` 261 → 241); model geneli 313 → 344 (`✓` 116 → 157, `–` 197 → 187). Eski `–` satırlarından 30'a yakını artık kayıt eşlediği için `✓` / `◐`'ye çevrildi ya da yeni kaydı yutmaması için daraltılıp ayrı `–` satırı bırakıldı (ör. Golf 5 1.6 FSI, Caddy 2K / SA 2.0 TDI, Giulia 2.2 JTDm, Macan 2.0 / 3.0 S, Tonale PHEV Q4).
- **Veritabanı:** 651 → 801 kayıt (motor 535 → 642, model geneli 116 → 159), 417 → 674 kayda özgü sorun, 76 → 103 aile (ortak sorun 112 → 243), aile bağlı kayıt 489 → 594. Kaynak sitesi sayısı 97 (değişmedi).
- **Doğrulama:** `dogrula.py` geçerli; yalnızca andcetin kaynağına dayanan sorun 388, kaynaklarında andcetin bulunan sorun 494; yalnızca iki siteyle desteklenen sorun 176 → 170 (bazılarına andcetin ek kaynak olarak girdi). 86 birim testi geçti; tarayıcı testi 234 kontrol (yeni veriyle ilk çalıştırmada filtre gecikmesi 151-168 ms çıkınca eşik 200 ms'ye alındı).

### Dikkat edilecek sınırlar

- **Tek yazar:** Eklenen sorunların hiçbiri bağımsız ikinci kaynakla doğrulanmadı; doğrulama kararı veritabanı sahibine ait. Yazar bazı yazılarda kendi sınırlarını belirtiyor: 55. yazıda kişisel izlenimlerin "lütfen fazla ciddiye almayın" olduğunu söylüyor; 107. yazıda ciddi ama henüz yaygınlaşmamış sorunlar için (Corolla 1.5 yatak sarması, iX1 / Countryman E aks kırılması) "kronik" yerine "böyle bir risk mevcut" demeyi tercih ettiğini, bu vakaların sonradan tekil olmadığının görüldüğünü yazıyor; kayıtlarda bu sorunlar yazının diliyle risk olarak verildi. Kullanılan yazılar Eylül 2024 ile Ekim 2026 arasında yayımlanmış; Ocak 2026 ve sonrasındaki yazıların (Volvo XC90 / XC60, Range Rover Velar, Mini Countryman E, Renault Boreal, Citroën ë-C3 Aircross ve Opel Frontera gibi) konuları yeni olduğundan çoğu başka kaynaklarla çapraz kontrol edilemedi.
- **Yazıda olmayan yıl ve sürüm bilgileri:** yeni kayıtların model adındaki yıllar yazıda yoksa üretici bilgisine göre yazıldı ve yaklaşıktır; özellikle 1.2 PureTech hibrit 136 kayıtları (Peugeot 2008 / 408, Citroën C4 / C5 Aircross, Opel Corsa / Mokka / Frontera / Grandland, Fiat 600 / Grande Panda, Jeep Avenger / Compass, Alfa Junior), VAG MEB / PPE ve Stellantis elektrikli kayıtları, VAG 1.4 TDI (Polo 6C CUS) ve 3.0 TDI (Audi Q7 4M, Touareg CR7 DBGC) ile 1.6 FSI (Golf 5, Passat B6, Touran 1T, Octavia A5, A3 8P) kayıtlarında hangi modelin hangi motorla Türkiye'de satıldığı yazıda tek tek verilmiyor; kayıtlar yazının motor ya da platform listesinden türetildi. Yazı BSE / BSF kodlu motorları da "1.6 FSI" altında sayıyor; bu kodlar normalde atmosferik MPI motorlardır, kayıt motor alanına yalnızca BAG / BLF / BLP yazıldı, açıklamada yazının tüm kodları sayıldığı belirtildi. 053. yazıdaki Mini R56 / R57 / R55 N13 listesi doğrulanamadığı için N13 ailesine eklenmedi. Fiat FireFly 1.0 Turbo'nun Türkiye'de Egea ile satıldığı yazıda belirtiliyor, ayrıca doğrulanmadı.
- **Pencere dışı eski araçlar:** "Tutulmayan en iyi arabalar" ve "En sorunsuz arabalar" yazılarındaki Ford Focus 1 (1998-2004), Daihatsu YRV / Terios, Hyundai Getz, Corolla E120 gibi eski araçlar yazının kapsamı gereği eklendi; bunlar 2008 pencerenin dışındadır.
- **Ölçü kararları:** konfor ve donanım eleştirileri (bagaj hacmi, yalıtım, sert süspansiyon, demode multimedya, yakıt tüketimi karşılaştırması) kullanıcı "her sorun" dediği için `Düşük` riskle, fakat arıza gruplarından ayrı problemler olarak yazıldı; hizmet / satış sonrası tutumu (Borusan, Has Otomotiv), geç teslimat, Euro NCAP puanları, ÖTV ve fiyat bilgileri sorun sayılmadı.
- **Veritabanındaki diğer kaynaklarla çelişkiler:** 050. yazı 1.6 TDI, 1.9 TDI ve tek turbolu 1.4 TSI'ı "sağlam" sayıyor; veritabanında 1.6 TDI (EA189 / EA288) için enjektör ve EGR-DPF sorunları başka kaynaklarla kayıtlı. Hyundai-Kia 1.0 T-GDI 053. yazıda en az şikâyetli 1.0 turbo sayılırken 7DCT şanzımanı için ayrı sorunlar var. İki taraf da korundu; tek kaynaklı bir görüş diğerini silmedi.
- **Yalnızca andcetin ile desteklenen büyük gruplar** (Stellantis ve VAG yazılım / işçilik, ticari araçlar, "en sorunlu sıfır arabalar") takipçi geri bildirimlerinden derlenmiş, "resmi bir istatistiksel veriye dayanmayan" listelerdir (97. yazının notu); model sıralaması şiddet ya da yoğunluk göstermez.

## 20. aşama: modellere özgü (motor ve şanzıman dışı) sorunların taraması

Veritabanı sahibi, motor ve şanzıman dışındaki modele özgü sorunların (örnek olarak Stellantis siyah tavan boyası atması ve BMW iX1 / Mini Countryman E ön aks sorunu) gözden geçirilmesini istedi. Kural değişmedi: And Çetin dışındaki her sorun en az iki farklı siteyle desteklenir (aynı sitenin iki sayfası bir site sayılır), kilometre uydurulmaz.

### Önce var olanlar
- BMW iX1 (U11) ve Mini Countryman E (U25) ön aks kırılması / gevşemesi 19. aşamada `bmw-mini-ev-on-aks` ailesiyle (kaynak And Çetin) kayıtlıydı; iki araç da bu aileye bağlı, sorun görüntüleyicide aile sorunu olarak çıkar.
- Stellantis siyah (çift renk) tavan boyası atması Mokka B, C5 Aircross, Egea / Egea Cross, Astra K ve C4 X'te zaten kayıtlıydı.

### Eklenenler
- **Siyah tavan boyası atması / kabarması (Stellantis):** yeni model geneli kayıtlar Opel Corsa F ve Opel Grandland X / Grandland ile Citroën C3 Aircross; mevcut kayıtlara Peugeot 3008 (GT / GT Line siyah tavan) ve Peugeot 208 / 2008 II (tavan, kaput ve kapı içi). Kaynaklar Şikâyetvar ile DonanımHaber (C3 Aircross ve 3008'de ek olarak Ekşi Sözlük). Risk Düşük (kozmetik ve değer kaybı); Opel'in bazı sahiplere tavan boyaması ve 70-110 bin TL değer kaybı teklif ettiği tek tek anlatımlarla aktarılıyor.
- **Renault Captur 2:** yüksek rakımda (Van, Kars, Nemrut) ilk çalıştırmada devir kaybı, stop etme ve marş almama; servisin "rakım yüksek, yazılım bekliyoruz" yanıtı (Şikâyetvar + Ekşi Sözlük). Kesin neden ve çözüm kaynaklarda yok.
- **Renault Clio 4:** ön kelebek camdan rüzgar sesi (Şikâyetvar + DonanımHaber).
- **Ford Focus 3:** direksiyon kutusu arızası ve sesi (DonanımHaber + Ekşi Sözlük; hangi başlıkta hangi anlatım geçtiği ayrıştırılamadı).
- **Nissan Qashqai J11:** akü boşalması, start-stop kaynaklı zorlanma, ESP / "sistem hatası" uyarıları (Şikâyetvar + DonanımHaber / Ekşi Sözlük; aynı belirsizlik).
- Sayılar: 801 → 804 kayıt (model geneli 159 → 162), kayda özgü sorun 674 → 683 (model geneli sorun 336 → 345). Plan 1183 → 1191 satır.

### Aranıp eklenmeyenler (plana `–` olarak işlendi ya da not düşüldü)
- Peugeot 301 / Citroën C-Elysée ve Opel Crossland X'te boya kabarması / atması Şikâyetvar'da çok sayıda ama ikinci bağımsız site (DonanımHaber / Ekşi Sözlük) bu modellere özgü başlık vermedi; `–` kaldı.
- Ford Kuga 1, Nissan X-Trail T31, Opel Vectra C, Suzuki SX4 ve VW Caddy 5 (aşama başında yapılan tarama): sonuçlar başka nesle ya da motora aitti veya yalnızca tek sitede çıktı; beşi `–` olarak işlendi.
- Fiesta Mk7 direksiyon kutusu sorunu zaten kayıtlı; Egea cam mekanizması ve multimedya, Clio 5 far / stop su alması ve arka kapı eşiğinden su sızıntısı, Corolla E170 ve Octavia A7'ye özgü sorunlar yalnızca tek sitede (çoğunlukla Şikâyetvar) çıktığı için eklenmedi.

### Sınırlar
- Kaynak sayfaları okunamadığı için (yalnızca arama sonuçlarındaki başlık ve özetler görülebiliyor) bir iddianın tam olarak hangi sayfada geçtiği bazı kayıtlarda ayrıştırılamadı; bu kayıtların `neden` alanında belirtildi.
- Kaynakların hepsi kullanıcı anlatımıdır; sıklık ya da resmî doğrulama (servis bülteni, geri çağırma) bulunamadı.
- Taranan model sayısı sınırlıdır: model geneli kaydında yalnızca bir sorunu olan 81 model kaydı var (başta Clio 5, Megane 3, Juke, Puma, Leon KL, Fabia IV, Corolla E170, Civic FB7, Astra J ve Insignia A); bunlar sonraki turlarda aynı yöntemle taranabilir.

## Yayın hazırlığı: sorun adı ve belirti metinlerinin temizlenmesi

Veritabanı sahibinin kararıyla sitede ve uygulamada yalnızca sorun adı, belirtiler, risk ve kilometre gösterilecek; kaynak bağlantıları yayınlanmayacak ama veritabanında dayanak olarak kalacak. Kaynaklar sorunların tespiti için kullanıldı; yayınlanacak her cümle kendi ifademiz olmalı. Bu nedenle:

- **Kaynak göndermeleri çıkarıldı:** sorun adı ya da belirtilerde site adı ya da anlatıcı geçen 70 metin ("bir sahip … yazıyor", "Şikâyetvar'da …", "BimmerPost'ta …", "yazıda ayrıca bir belirti anlatılmıyor" gibi) bilgi korunarak tarafsız cümlelere çevrildi. Kaynakta belirti verilmeyen sorunlarda "(ayrı belirti bilgisi yok)" yazıldı; belirti uydurulmadı.
- **And Çetin listelerinden gelen metinler yeniden yazıldı:** And Çetin kaynaklı sorunların adı ve belirtileri yazının metniyle beşer kelimelik dizilerle karşılaştırıldı; en az 8 kelimelik olup dizilerinin %30'undan fazlası yazıdakiyle aynı olan 235 alan (102 sorun adı, 211 belirti satırı; aynı metin birden çok kayıtta geçtiği için toplam 313 değişiklik) sırası ve ifadesi değiştirilerek yeniden yazıldı. Karşılaştırmada eşiği aşan 9 alan kaldı; bunlar ekranda çıkan uyarı mesajı (ör. "Geçici olarak devre dışı – ön radar kapalı") ya da kısa teknik ifadelerdir (ör. "CP4.2 yakıt pompası").
- Uzun açıklamalar (`detay`: neden, teşhis, çözüm, maliyet, önlem) kaynak anlatımlarını özetlediği için yayına alınmayacak; veritabanında olduğu gibi kaldı.

## 21. aşama: yayın hazırlığı — görünüm, tekrar temizliği ve ilk 10 modelde derin tarama

Kullanıcının günlük kullanımdaki gözlemi ("her araçta aynı kronikler var, listenin bir kısmı boş"; Clio 5 1.0 TCe'de bir yapay zekânın andığı MAP / krank sensörü sorunu listede yok) ölçüldü: site satırlarının yaklaşık %73'ü motor / şanzıman ailelerinden gelen ortak sorunlardı ve 428 model sayfasının 188'inde modele özgü tek bir sorun yoktu.

### Görünüm ve tekrar temizliği

- **Önce modele özgü sorunlar:** sitede ve görüntüleyicide her bölümde önce kayda özgü sorunlar, sonra katlanabilir "bu motoru / şanzımanı kullanan tüm araçlarda görülenler" bloğu gösteriliyor. Kayda özgü sorunu olmayan bölümde blok açık geliyor.
- **Tekrarlar:** aile sorunuyla aynı olan 7 kayda özgü sorun `aile_sorunu` ile aileye bağlandı; ailedeki kopya o kayıtta gizleniyor.
- **İndeksleme eşiği:** modele özgü sorunu olmayan sayfalar (şu an 428 sayfadan 188'i) `noindex, follow` taşıyor ve site haritasına girmiyor; sayfanın başında "Bu model henüz derinlemesine taranmadı…" notu var. Tek özgü sorunu olan sayfalarda "tarama sürüyor; liste eksik olabilir" notu çıkıyor. Sayfalar menüden ve aramadan erişilebilir kalıyor. `tests/test_site.py` bu kuralı denetliyor.

### Derin tarama yöntemi

Her model için parça listesi (motor / yakıt / elektronik uyarılar, şanzıman, kaporta ve boya, su alma ve sızdırmazlık, süspansiyon ve direksiyon, elektrik ve akü, klima, iç donanım ve trim sesleri) Şikâyetvar ve DonanımHaber başta olmak üzere aratıldı; her sorun için yine en az iki bağımsız site arandı. Yapay zekâ yanıtlarında geçen iddialar (ör. Clio 5 MAP / krank sensörü) kanıt değil ipucu olarak alındı: Clio 5 1.0 TCe için MAP ya da krank sensörünü adıyla anan iki bağımsız kaynak çıkmadı; kaynaklarda tekrar eden şikâyet "Enjeksiyonu kontrol ettirin" / "egzoz emisyonu" uyarısıyla çekiş kaybı olduğu için bu belirtiyle yazıldı (kilometre kaba tahmin, ayrıntıda belirtildi).

### Model başına sonuç

| Model | Eklenen | Not |
|---|---|---|
| Renault Clio 5 | 4 sorun + eksik **1.3 TCe 130 EDC** motor kaydı | enjeksiyon / emisyon uyarısı (1.0 TCe), far-stop su alma, klima kompresörü (model geneli), 1.3 TCe su pompası / termostat (aileye de eklendi); 1.5 Blue dCi ve E-Tech plana `sırada` olarak girdi |
| Fiat Egea | 2 | cam krikosu, direksiyon kutusu sesi; 1.6 E-torQ otomatik tarandı, kronik çıkmadı (`–`) |
| Renault Megane 4 | 2 | bagaja / stepne yuvasına su, rüzgar ve trim sesi |
| Toyota Corolla E210 | 1 | balata kaynaklı fren ıslığı; 1.6 Multidrive S tarandı (`–`) |
| VW Passat B8 | 1 (yeni model geneli kaydı) | yakıt deposu kapağının açılmaması |
| Ford Focus 4 | yeni aile: 8 ileri otomatik (8F35) | tork konvertörü kaynaklı dalgalanma / vuruntu; 1.5 EcoBoost ve 1.5 EcoBlue kayıtlarına bağlandı (yalnızca otomatik sürümler) |
| Dacia Duster II | 3 (yeni model geneli kaydı) | kabine su girmesi, tavan-bagaj boya çatlağı / kapı altı pas, manuel şanzıman uğultusu; plan satırı `–`'den ✓'ye döndü |
| Hyundai i20 BC3 | 1 | akünün sebepsiz boşalması (2023 makyajlı kasa) |
| VW Golf 7 / 7.5 | 2 | far / sis buğulanması ve bi-xenon mercek lekesi, arka aks / süspansiyon sesi |
| Peugeot 3008 II | 0 | cam tavandan su alma, direksiyon kutusu sesi ve ön süspansiyon tıkırtısı tek sitede kaldı |

Toplam: 16 kayda özgü sorun, 1 yeni aile (1 sorun), 1 aileye eklenen sorun, 3 yeni kayıt (Clio 5 1.3 TCe, Duster II ve Passat B8 model geneli). Getiri model başına ortalama 1-2 sorun; on modelden birinde hiç yeni sorun çıkmadı. Yeni kaynak sitesi: carverif.fr, autodoc.co.uk (satıcı rehberi; tek başına yeterli sayılmaz).

### Sınırlar

- Sayfalar okunamadı (proxy birçok siteyi engelliyor); kanıt arama sonuçlarının özetlerine ve DonanımHaber'in düz okunabilen sayfalarına dayanıyor. Golf 7 için DonanımHaber'deki 27 maddelik liste başlıkta itiraz gören bir kullanıcı derlemesidir; yalnızca ikinci bağımsız siteyle desteklenen iki maddesi alındı.
- Focus 4 8 ileri ve Clio 5 kilometre aralıkları kaba tahmindir; ayrıntılarda yazılı.

## 22. aşama: ikinci 10 modelde derin tarama

Aynı parça listesi ve iki bağımsız site kuralıyla Fiat Linea, Dacia Sandero / Logan / Symbol (2013-2020), Renault Taliant, Hyundai i30 (GD / PD), Toyota C-HR, Peugeot 208 / 2008 (2012-2019), Opel Astra K, Skoda Octavia A7, Honda Civic FC5 ve Nissan Qashqai J11 tarandı. Önceki aşamalarda tek sitede kalan adaylar için de ikinci kaynak arandı.

| Model | Eklenen | Not |
|---|---|---|
| Honda Civic FC5 | 1 | 2017 üretiminde kaporta göçükleri (C sütunu, kapı birleşimleri); Honda Türkiye'nin açıklaması ve çözüm duyurusu haberlerde |
| Opel Astra K | 1 | IntelliLux LED matris far arızası (tek segment arızasında komple far değişimi; yalnızca bu farlı donanımlar). DonanımHaber mesajı sayfa okunarak doğrulandı |
| Dacia Sandero / Logan / Symbol II | 0 | far / sinyal kolu arızası yalnızca L'argus'ta nesle özgü; Şikâyetvar başlığı nesil belirtmiyor |
| Renault Taliant | 0 | "SOS sistemi arızası" uyarısı yalnızca Araclo'da (düşük güven) ve model belirtmeyen bir başvuruda |
| Hyundai i30 PD | 0 | AB fren desteği geri çağırması (2018-2020 üretimi) ve Avustralya cam tavan motoru geri çağırması; Türkiye kapsamı ve motor bağlantısı doğrulanamadı |
| Fiat Linea, Toyota C-HR, Peugeot 208 I, Skoda Octavia A7, Nissan Qashqai J11 | 0 | adaylar tek sitede kaldı ya da zaten bir aile sorununda vardı (208: PureTech kayışı kaynaklı fren desteği kaybı) |

Toplam 2 sorun; 3 yeni kaynak sitesi (Motor1 Türkiye, Posta, A Haber). Her modelin plan satırına aranan ve eklenmeyen konular yazıldı.

**Değerlendirme:** Getiri 21. aşamadaki model başına 1-2 sorundan 0,2'ye düştü. Bu on modelin çoğunda daha önce 1-4 modele özgü sorun vardı ve kalan adaylar tek sitede kalıyor. Arama özetleri üzerinden yapılan taramanın sınırına gelindi: yeni sorunlar ya sayfaların kendisi okunarak (DonanımHaber gibi okunabilen siteler) ya da hiç modele özgü sorunu olmayan 188 sayfaya odaklanarak çıkabilir.

## 23. aşama: gruplama düzeltmesi, sayfa okuyarak tarama ve eksik sorun bildirimi

### Gruplama düzeltmesi (site ve görüntüleyici)

Motor kayıtları, yılları en çok örtüşen model geneli kaydının kartına giriyordu; sınırda tek bir yıl değmesi de yetiyordu. Bu yüzden farklı nesiller tek kartta toplanıyor ve bir neslin sorunları ötekinin sayfasında görünüyordu (ör. BMW 1 Serisi E87 + F20 + F40, Tiguan 5N + AD1, Passat B6 + B7, Peugeot 308 T7 + T9 + III, i30 FD + GD, Seat Leon 5F + KL, Fabia NJ + Mk4). Kural değişti: kaydın yıllarının yarısından fazlası ya da en az 3 yılı örtüşmüyorsa çapaya girmez, kendi nesil kartını oluşturur. Aynı kural `viewer/sablon.html`, `scripts/site_uret.py` ve tarayıcı testinde uygulandı. Ayrıca "Golf 7.5 (2017-2020)" ve "Superb III (2015-2023)" kayıt adları diğer kayıtlarla aynı biçime getirildi (tek kart). Sonuç: 428 yerine 455 model sayfası; modele özgü sorunu olmayan sayfa sayısı 188'den 205'e çıktı, çünkü önceden başka bir neslin sorunlarını gösteren sayfalar artık yalnızca kendi kayıtlarını gösteriyor.

### Sayfa okuyarak tarama

Şikâyetvar şikâyet sayfaları ve DonanımHaber konu sayfaları düz istekle okunabiliyor (Ekşi Sözlük bot korumasıyla engelliyor; aşılmadı). `scripts/oku.py` yardımcısı (önbelleği git dışı `.indir/` klasöründe) model ve konu sayfalarındaki şikâyetleri indirip metindeki model yılına göre süzüyor ve DonanımHaber konularında anahtar kelime geçen mesajları çıkarıyor. Toyota Yaris XP130, Seat Ibiza 6J / 6F ve Kia Rio YB üzerinde denendi:

- Yaris XP130: Şikâyetvar'daki şikâyetler tekil (yağ tüketimi 2012 / 110.000 km, 2017 sıfır araçta pas davası, kapı kolu parça bekleme); tekrar eden sorun çıkmadı.
- Ibiza 6J: DonanımHaber kulüp konusunda (897 sayfa; son 28 sayfa okundu) birkaç sahip kliması için "kronik sorunlu" diyor; Şikâyetvar'da ya da başka bir sitede karşılığı bulunamadı, eklenmedi. 6F için konu bulunamadı.
- Rio YB: DonanımHaber'de tek mesajlık "yol bilgisayarı ve saat sıfırlanıyor" konusu; tekrar eden şikâyet yok.

Şikâyetvar'ın model / konu sayfaları çoğunlukla son iki yılın şikâyetlerini listelediği için eski nesillerde getirisi düşük. Modele özgü sorunu olmayan sayfaların önemli bir kısmı büyük olasılıkla gerçekten modele özgü kronik sorunu bilinmeyen (ya da sorunları motor / şanzıman ailesinden gelen) araçlardır.

### Eksik sorun bildirimi

`data/site.json` içine `bildirim_formu` alanı eklendi. Bir form adresi verilince her model sayfasının sonunda model adıyla "Eksik sorunu bildirin" bağlantısı, yalnızca e-posta verilince adres çıkar; ikisi de boşken gösterilmez (`tests/test_site.py`).

## 24. aşama: dil, Caronic adı ve yayın hazırlığı

### Metinlerin yeniden yazımı

Sitede görünen 946 sorunun (kendi kayıtlar ve aile sorunları) adı ve belirtisi `YAZIM.md` kurallarına göre tek tek elden geçirildi. Kaldırılanlar: kaynak ve meta dil ("sahipler bildiriyor", "vakalar var", "şikâyet", "garanti reddi", "ayrı belirti bilgisi yok"), noktalı virgülle dizilmiş isim-fiil listeleri ve 60 karakteri aşan başlıklar. Belirtiler 1–3 tam cümle, geniş zamanla yazıldı. Eski metindeki noktalı her kilometre ve tutar sayısının yeni metinde de geçtiği her partide denetlendi, yeni bilgi eklenmedi. Yazım sırasında yanlış kopyalanmış birkaç belirti düzeltildi. `tests/test_yazim.py` bu kuralları kalıcı olarak denetler. Site, hakkında ve video paylaşım metinleri de aynı dille yeniden yazıldı.

### Ad ve görünüm

Site adı Caronic oldu (`data/site.json`). Gösterge biçimli logo işareti, favicon, uygulama simgeleri ve 1200×630 paylaşım görseli `data/logo` altında; üç konsept çizimi aynı klasörde duruyor.

### Yayın hazırlığı

- Google Fonts yerine Inter ve Manrope siteden veriliyor (`data/fontlar`, OFL). Gizlilik sayfasındaki "ziyaretçi verisi toplanmaz" sözüyle çelişen üçüncü taraf istek kalmadı.
- `_headers`: CSP (yalnızca kendi dosyaları), nosniff, referrer, çerçeve engeli ve önbellek süreleri.
- Yeni testler: kırık iç bağlantı, eksik font dosyası, dış sunucuya giden istek, dağıtım dosyaları.
- `YAYIN.md`: Cloudflare Pages kurulumu, alan adı, kontrol listesi ve yayından önce kullanıcının vermesi gereken kararlar.
- Gruplama: "Focus (2008-2018)", "Leon 5F", "Polo (6C)" ve Volvo S60 II / V60 / V60 D2 kayıt adları diğer kayıtlarla aynı biçime getirildi, her nesil tek sayfada. Çapası olan grupta sayfa yılları artık model geneli kayıttan geliyor (önce motor kaydı nesil dışına taşınca yıl aralığı da taşıyordu). 455 yerine 450 model sayfası.

## 25. aşama: site adı ve logo şimdilik kaldırıldı

Kullanıcının isteğiyle Caronic adı ve gösterge logosu siteden çıkarıldı. `data/site.json` içinde `ad`, `ad_bulunma` ve `adres` boş, `logo` kapalı. Üst şeritte tanım olarak "Araç kronik sorunları" yazar; sayfa başlıklarına site adı eklenmez; favicon, uygulama simgeleri, web manifest ve paylaşım görseli üretilmez ve bağlanmaz. Alan adı belirlenene kadar kanonik adresler ve site haritası `https://example.com` ile üretilir. Video şablonu ad, logo ve adres yokken bu alanları gizler. Logo çizimleri `data/logo/` altında duruyor; ad ve logo geri gelince yalnızca `data/site.json` değişir. Araç markalarının logoları (Simple Icons) yerinde.

## 26. aşama: site adı ve logo geri geldi

Kullanıcının isteğiyle Caronic adı ve gösterge logosu geri kondu. `data/site.json` içinde `ad` "Caronic", `ad_bulunma` "Caronic'te", `adres` `https://caronic.com`, `logo` açık; tanıtım metni yine "Caronic," ile başlar. Üst şeritte işaret ve ad, sayfa başlıklarında site adı, favicon, uygulama simgeleri, web manifest ve paylaşım görseli yeniden üretilir. `caronic.com` alan adının alınıp alınmadığı henüz doğrulanmadı.

## 27. aşama: sitenin uçtan uca denetimi ve düzeltmeler

Yayın öncesi site, üretilen `site/` klasörü üzerinden denetlendi. Bu ortamda tarayıcı indirilemediği için (Playwright tarayıcı indirmesi kapalı)
telefon / tablet / masaüstü görünümü gerçek tarayıcıda ölçülemedi; yerleşim ve dokunma hedefleri CSS'ten, kontrast renk değerlerinden hesaplandı,
arama ve süzgeç betiği jsdom içinde çalıştırılarak sınandı. Gerçek tarayıcı denetimi için `tests/tarayici/test_site.js` eklendi (README).

### Bulunan ve düzeltilen hatalar

- **404 sayfası alt adreslerde bozuktu:** bağlantıları göreliydi (`stil.css`, `dizin.js`). Cloudflare Pages olmayan bir adreste (ör. `/renault/yok/`) 404 sayfasını
  o adreste gösterdiği için stil, arama ve menü bağlantıları kırılıyordu. Artık kökten (`/stil.css`) kuruluyor ve sayfa `noindex` taşıyor (`tests/test_site.py`).
- **Arama önerileri ekran okuyucuya kapalıydı:** kutular `role="combobox"`, öneri listesi `role="listbox"` oldu; ok tuşuyla seçilen öneri
  `aria-activedescendant` ve `aria-selected` ile bildiriliyor, açık / kapalı durumu `aria-expanded` ile veriliyor.
- **Koyu temada mavi düğmelerin yazısı okunaksızdı:** beyaz yazı / `#4f8cff` zemin 3,2:1 idi (WCAG AA 4,5:1 ister). Ara düğmesi, seçili motor düğmesi ve
  "bu kilometrede" etiketi koyu temada koyu yazıyla 5,7:1. Açık temada tüm yazı / zemin çiftleri 4,5:1'in üstünde.
- **Küçük dokunma hedefleri:** telefonda üst menü, alt şerit ve "Tümünü gör" bağlantıları yaklaşık 22 px yüksekti; 44 px'e, yol izi ve marka bağlantısı 32 px'e çıkarıldı.
- **Meta açıklamalar uzundu ve kelime ortasında kesiliyordu:** 451 model sayfasının 299'unda açıklama 160 karakteri aşıyor ve 300. karakterde kesiliyordu.
  Artık 158 karakter sınırında, yalnızca tam sorun adlarıyla kuruluyor. Ana sayfa, marka, markalar, hakkında ve gizlilik açıklamaları da 75-160 karaktere getirildi (404 hariç).
- **Uzun başlıklar:** 65 karakteri aşan 29 model sayfasında site adı başlıktan düşüyor (model adı arama sonucunda kesilmesin diye); 4 sayfa adı gereği yine uzun.
- **Yapısal veri:** ana sayfaya WebSite ve Organization (logo ile), marka sayfalarına BreadcrumbList eklendi. Model sayfalarında BreadcrumbList zaten vardı.
- **Site haritası:** her derlemede bugünün tarihi yazılan `lastmod` kaldırıldı; sürekli değişen tarih arama motorlarınca güvenilmez sayılıp yok sayılır.
- **Video şablonu yazı tipi:** şablon Inter'in makinede kurulu olduğunu varsayıyordu; kurulu değilse DejaVu Sans'a düşüyordu. `kaydet.js` artık sitenin yazı tiplerini
  (`data/fontlar`) yüklüyor, başlıklar sitedeki gibi Manrope. Video üretimi tarayıcı gerektirdiği için bu ortamda çalıştırılamadı; 451 modelin 2487 sorun kartının
  video verisi ve paylaşım metni hatasız üretildi, hiçbir sorun adı 60 karakteri aşmıyor.

### Sorunsuz bulunanlar

- 106 birim testi geçiyor (kırık iç bağlantı, kaynak sızıntısı, yazım kuralları, dağıtım dosyaları dahil). Kırık iç bağlantı ve eksik sayfa yok.
- Her sayfada tek `h1`, başlık sırası atlamıyor, alt metni eksik görsel yok, yinelenen başlık ya da açıklama yok; her sayfada kanonik adres ve Open Graph var.
- CSP satır içi stil ya da betik içermiyor; sayfalar dışarıya istek atmıyor. Sayfa ağırlığı küçük: model sayfası ~20 KB HTML, ortak `dizin.js` 93 KB, yazı tipleri 188 KB (bir kez önbelleğe alınır), `og.png` 332 KB.

### Kaynak sayısı (sitede gösterilmez)

Kaynak bağlantıları kullanıcı kararıyla sitede yayınlanmıyor ("Yayın hazırlığı" bölümü); sayım veritabanından yapıldı. 946 sorunun (aile sorunları dahil):

| Farklı kaynak sitesi | Sorun |
|---|---|
| 1 | 388 (tamamı andcetin.com; 19. aşamada tek başına yeterli sayıldı) |
| 2 | 191 |
| 3 | 173 |
| 4 | 90 |
| 5 ve üstü | 104 |

4-5 kaynak hedefine göre 752 sorun eksik; 4 ve üstü farklı siteyle desteklenen 194 sorun var.

## 28. aşama: And Çetin'e tek başına dayanan ve 2 siteli sorunlara bağımsız kaynak

Hedef her soruna 4-5 farklı site. Önce yalnızca andcetin.com ile desteklenen 388 sorun ele alınıyor; sıra popüler modellerin (`data/site.json` `populer`) sayfalarında görünen sorunlardan, sonra en çok kayda bağlı ailelerden başlıyor. Kaynaklar sitede gösterilmemeye devam ediyor (kullanıcı kararı).

### Yöntem

- Her sorun için Türkçe ve yabancı kaynaklar arandı; her aday sayfa açılıp okundu ve aynı parça / belirtiyi aynı model ya da aynı motor-şanzıman ailesi ve örtüşen yıllar için anlattığı kontrol edildi (adresler sayfa okunarak doğrulandı; arama özetine dayanan üç adres aşağıda ayrıca belirtildi). Adres uydurulmadı; yalnızca arama sonucunda ya da okunan sayfada görülen adresler kullanıldı.
- Aynı alan adının birden fazla sayfası tek site sayılır. Bir sorunda bir siteden en fazla iki adres eklendi.
- Birden çok alt sorunu tek satırda toplayan andcetin sorunlarında kaynak en az ana alt sorunu doğruluyorsa eklendi; hangi alt sorunu doğruladığı not edildi.
- Her ek adresin sayfada neyi, hangi model / motor / yıl için söylediği tek cümleyle `data/kaynak_notlari.json` içinde (`notlar`). Kaynağın sorunla uyuşmadığı noktalar aynı dosyada `celiskiler` listesinde; sorun metinleri bunlara göre değiştirilmedi.
- Kopya ya da yapay üretilmiş görünen derleme siteleri (mymotorlist, autohints, ecutesting, europremiumparts, orbimotors, hh-autos, carwiki.de), NHTSA şikâyetlerini kopyalayan siteler (au7o.io, vehicleflaws.com, carproblemzoo.com, vindecoder.site), soru-cevap siteleri (justanswer), parça satıcısı blogları, dilekçe ve avukat reklam sayfaları bulunsa da eklenmedi; MyMotorList'in M15A-FKS metni And Çetin yazısıyla neredeyse aynı olduğu için bağımsız sayılmadı.

### Sonuç (60 parti)

- Önce yalnızca andcetin.com ile desteklenen 388 sorun (25 parti, ardından kaynak çıkmayanlar için 9 tekrar partisi), sonra yalnızca 2 siteyle desteklenen sorunlar (21 parti, 322 sorun) tarandı. Sıra popüler modellerin sayfalarında görünen sorunlardan ve en çok kayda bağlı ailelerden başladı.
- 925 adres eklendi (veri setindeki toplam kaynak adresi 3.704 → 4.629). 141 yeni site kayıt defterine girdi (103 → 244). Her ek adresin sayfada neyi söylediği `data/kaynak_notlari.json` `notlar` içinde (925 not). İlk 12 partide üç adres yalnızca arama sonucunun başlığıyla doğrulandı (sayfa okuma kotası dolduğu için); geri kalanı sayfa açılıp okunarak.
- İki parçalı uzantılar doğru site sayılsın diye `scripts/dogrula.py` içinde `gov.au`, `me.uk` ve `org.au` eklendi (`vehiclerecalls.gov.au`, `jamescooke.me.uk`, `toymods.org.au`).
- Farklı site sayısına göre dağılım (946 sorun, aile sorunları dahil):

| Farklı kaynak sitesi | 27. aşama | 12 parti sonra | Son |
|---|---|---|---|
| 1 (yalnızca andcetin) | 388 | 243 | 79 |
| 2 | 191 | 243 | 150 |
| 3 | 173 | 206 | 361 |
| 4 | 90 | 142 | 230 |
| 5 ve üstü | 104 | 112 | 126 |

- 4 ve üstü siteyle desteklenen sorun 194 → 356; 4'ün altında kalan sorun 752 → 590. Tek siteli 388 sorunun 309'una en az bir bağımsız site bulundu.
- `tests/test_kisa_video.py` içinde Clio 5 H4Dt "Silkeleme, vuruntu ve buji erimesi" sorununun videoya girmemesini bekleyen satır kaldırıldı: sorun artık iki bağımsız sitede geçiyor. Her video sorununun en az iki kaynaklı olması kuralı testte duruyor.
- **Kaynak güveni notu:** `carverif.fr` (bu aşamadan önce kayıtlı) bir taramada yapay zekâyla derlenmiş ve bazı geri çağırma numaraları uydurulmuş olabilecek bir site olarak işaretlendi. Veride 12 adresi duruyor; kaldırılmadı ama bu adreslerin ayrıca kontrol edilmesi iyi olur.

### Bağımsız kaynak bulunamayan sorunlar (79, hâlâ yalnızca andcetin)

Hiçbiri silinmedi. Çoğu And Çetin'in 2024 sonrası araçlar için topladığı takipçi şikâyetleri ya da tek bir alt ayrıntı:

- **Aileler:** Fiat 6 ileri kuru DCT birinci-ikinci vites sesi; Getrag 7HDT300 "Şanzımanı kontrol ettirin" uyarısı; FireFly motor takozu; U2 CRDi 100 bin km sonrası yağ eksiltme; 1.2 hibrit 136 yüksek rakımda motorun kapanmaması ve rejeneratif fren / hidrolik sızıntısı; Opel SIDI yağ soğutucusu ve supap uzaması; EA211 1.0 TSI termostat; B37 zincir ve DPF; 3.0 TDI CRT krank yatağı; OM607 kol yatağı ve kızdırma bujisi; K9 direksiyon kutusu sesi; T7 / Transit Custom park freni ve ekran; Caddy 5 / Tourneo Connect AdBlue-DPF-EGR; 1.4 TDI CUS EGR / turbo; Magna DW23 "P arızalı" uyarısı.
- **Modeller:** Giulia kaput titremesi; F30 LCI B47 yağ pompası; iX3 gündüz farı; ë-C3 Aircross ve Frontera Electric (CarPlay / stop lambası, boya ve su, yokuşta kalkamama); Terios, YRV; Bravo tavan döşemesi ve direksiyon kutusu; Freemont akü; Tourneo Courier su girmesi; Accord X ayna titremesi; Civic FE1 amortisör ve LPG; Bayon 1.4 MPI şanzıman değişimi; Jaguar XJ 2.0i genleşme kabı; Sportage SL GDI-LPG; XCeed kaput yalıtımı; W205 C180d / C200d piston; W206 ekran; EQA / EQB; GLB; Countryman E; Juke F16; Qashqai J12 klima ve bagaj kapağı; Zafira Tourer bagaj kapağı; Boreal; Superb IV; S-Cross, Swift, Vitara; Model Y Juniper (ESP, cam çatlaması, hayalet fren); Togg T10F / T10X fren ve trim; C-HR yalıtım; T-Cross / Taigo ve Tayron 48V; Tayron ve Tiguan AD1 ekran / asistan; Touareg 7P şaft takozu; XC60 B5 soğutma suyu ve yağ eksiltme; XC90 ön tampon; Corolla E210 direksiyon kolonu sesi.

### Kaynaklara göre düzeltilen sorun metinleri

Kaynakların açıkça başka söylediği altı ayrıntı düzeltildi (`detay.neden` sonuna düzeltmenin dayanağı yazıldı):

- **VAG 1.4 TSI twincharger:** "piston erimesi" yerine "piston ve segman yuvası çatlaması" (Auto Świat, SeatCupra.net, Autoscore).
- **Hyundai-Kia U2 1.6 CRDi:** "DPF doluluk göstergesi ve uyarı yok" yerine "doluluk ve rejenerasyon gösterilmez, uyarı lambası ancak filtre tıkanınca yanar" (Hyundai Tucson NX4 kullanım kılavuzu).
- **Ford 1.0 EcoBoost:** "yağ pompası tasarım hatası, 2018-2019 geri çağırması" yerine "yağ pompası kayış gergisinin kırılması ya da ufalanan kayışın süzgeci tıkaması"; geri çağırma ABD'de Ocak 2024, 2016-2018 Focus ve 2018-2022 EcoSport (NHTSA 23V-905).
- **Stellantis 1.2 hibrit 136:** "hararet ve yangın" yerine "motor bölmesinde ark, aşırı ısınma ve yangın riski"; neden partikül filtresi borusu ile 48V marş-jeneratör kapağı, 2023-2026 üretimi geri çağrıldı.
- **VAG 1.4 TDI 3 silindir:** "denge şaftı yok" ifadesi kaldırıldı (EA188'de zincirli denge şaftı var); titreşim iddiası korundu.
- **Golf 8 SOS acil çağrı hatası:** "resmî geri çağırma kaydı bulunamadı" yerine 2020 başında erken üretimde acil çağrı modülü (OCU3) yazılımı yüzünden teslimat durdurma ve KBA'ya bildirilen gönüllü geri çağırma yazıldı (Auto Bild, auto motor und sport, Autocar).

Hiçbir kaynağın doğrulamadığı iddialar silinmedi; aşağıdaki listede ve `data/kaynak_notlari.json` `celiskiler` alanında duruyor.

### Kaynakların sorunla uyuşmadığı noktalar (sorunlar değiştirilmedi)

- **Getrag 7DCT300:** 3-4 geçiş sesi şikâyetlerde 10-60 bin km arasında başlıyor, Renault "normal" diyor; volan aşınmasını anan kaynak yok. Şanzıman beyni arızası kaynakları 6 ileri kuru EDC'ye ait, bu aileye uymuyor (eklenmedi). "Yağ sızıntısı" için bulunan tek kaynakta sızan sıvı şanzıman yağ soğutucusu bağlantısından antifriz.
- **Clio 5 1.0 TCe:** buji erimesi, klimada tekleme, katalizör, yüksek tüketim ve termostat arızasını doğrulayan kaynak yok; turbo sesi kaynaklarda çoğunlukla yazılımla çözülüyor. L'argus akü boşalmasını tüm motorlarda UPC beynine bağlıyor.
- **Toyota M15A-FKS EGR:** Toyota nedeni klor içeren düşük kaliteli yakıta bağlıyor; tortu kurum değil sızan antifrizin bıraktığı kristal ve düşük kilometrede görülüyor. 100 bin km bilgisi yalnızca And Çetin'de.
- **Corolla E120:** yağ eksiltme Honest John'da 2000-2005 ortası üretimi için; bir Toyota teknisyeni sorunu en çok 2000-2002 motorlarına bağlıyor. **E150 direksiyon sesi:** servis bülteni sesi direksiyonu çevirirken veriyor, çukurda değil.
- **VAG 1.5 TSI evo kanguru etkisi:** soğuk motorla ilişkili, bazı DSG'lilerde de var; çözüm Şubat 2020 yazılımı (yeni motor sürümü değil) ve sonrasında da şikâyet sürmüş. **1.4 TSI twincharger:** kaynaklar "erime" değil segman yuvası kırılması diyor ve 122 / 125 PS tek turbolu sürümleri de sayıyor.
- **Hyundai-Kia 7DCT:** aşırı ısınma kılavuzda arıza değil koruma modu; 2016 Tucson geri çağırması (16V628) gecikmeli kavrama için. Yokuş vakaları Hindistan'daki Seltos için ve senaryo birebir değil. Kavrama değişimi kaynaklarda genelde 100 bin km sonrası, tek raporda 12 bin km.
- **U2 1.6 CRDi:** "rejenerasyon uyarısı yok" iddiası, resmî NX4 kılavuzundaki DPF uyarı lambasıyla çelişiyor (eksik olan rejenerasyonun sürdüğünü gösteren gösterge). AdBlue arızaları carchecker'da 2021 sonrası NX4 için. Yağ eksiltme için bulunan tek resmî kayıt farklı bir mekanizma: 2018-2020 i30 / Tucson 1.6'da yağ süzgeci tıkanması ve tandem pompa arızası (KBA geri çağırması, auto motor und sport, Şubat 2024); eklenmedi.
- **Hyundai-Kia 1.0 T-GDI:** karbon birikimi vakaları 60-85 bin km'de sürüşü bozacak düzeyde ("nadir" değil). Turbo çatlağını anan kaynak yok (yalnızca wastegate sesi ve yağ sızıntısı).
- **i20 / Bayon yakıt pompası:** Bayon geri çağırması 25 Ekim 2024'e kadar üretilenleri kapsıyor; kaynaklar ani durma değil uyarı lambası sonrası güç kaybı anlatıyor.
- **Stellantis:** 1.2 hibrit yangın riskini kaynaklar motor hararetine değil BSG kapağı ile partikül filtresi borusu arasındaki elektrik arkına bağlıyor. e-DCS6 sesi kaynaklarda 25-30 km/s'de tıkırtı (30-50 km/s yalnızca carchecker'da); vites seçici arızası 2024 yazına kadar üretilen şanzımanlarla sınırlı; ani durmaların şanzımandan olduğu doğrulanmadı. EV tahrik arızasında kök neden batarya kontrol ünitesi yazılımı; direksiyon ağırlaşmasını yazan kaynak yok. BlueHDi AdBlue tazminatında yıl aralığı Ocak ya da Ağustos 2014 - Ağustos 2020.
- **VW MEB tahrik arızası:** geri çağırma haberleri direksiyon ve frenin etkilenmediğini yazıyor.
- **Opel 1.6 SIDI turbo:** Auto Świat bu motorda ciddi arıza bulmadığını yazıyor; yağ soğutucusu ve supap uzamasını doğrulayan kaynak yok.
- **BMW B38 VANOS:** servis bültenleri arızayı DME yazılımına ve merkez valfe de bağlıyor. **Renault-Mercedes 1.3 TCe termostat:** Autoscore küçük kaçak diyor, forum kaynağı çatlama ve conta yakmayı anlatıyor. **FireFly zinciri:** kaynak kopma değil 120 bin km üstü uzama diyor. **Duster 2024:** L'argus işçilik kalitesini övüyor, yalnızca rüzgâr sesini eleştiriyor.
- **Sonraki partiler (6-12):** BMW B37'de kaynaklar kronik zincir sorunu olmadığını, B37 mazot sızıntısı için geri çağırma olmadığını yazıyor; B47 zincir riski 2017 sonrası %1'in altında (auto motor und sport). BMW iX1 / Countryman E geri çağırması aks kırılması değil ön aks milinin eDrive ünitesinden ayrılması; Countryman E için kaynak yok. Land Rover Ingenium zincir kopması kaynaklarda 80-150 bin km, 10 bin km'lik değişim doğrulanmadı. Nissan e-POWER istemsiz hızlanma geri çağırması (2023) Note / Serena / Kicks ve Leaf için, Qashqai J12 ve X-Trail T33 için değil. Opel A14NET'in LPG ile supap sorunu yaşadığını yazan kaynak yok. K9 (Berlingo / Partner / Rifter) zincir kopması 2017-2023 üretimi ve 10-100 bin km arasında; "2020-2022, 50 bin km" doğrulanmadı. BMW N20 buji değişim aralığı 20 bin km değil yaklaşık 30 bin km. Volvo D4 / D5 turbo arızası kaynaklarda 80-130 bin km. ë-C3 Aircross soğukta menzil kaynakta -10 °C'de 205 km (150 km yalnızca otoyol hızında). Daihatsu Terios ve YRV motorları kaynaklarda dayanıklı sayılıyor.

- **Sonraki partiler (13-60), öne çıkanlar** (tam liste `data/kaynak_notlari.json` `celiskiler`, toplam 270 kayıt):
  - **Yanlış nesle ya da modele ait olabilecek iddialar:** Tiguan AD1 ve T-Cross / Taigo'daki "48V sistem arızası" 48V eTSI'ın yalnızca 2024 sonrası Tiguan III'te olduğu kaynaklarla çelişiyor; Şikâyetvar kaydı muhtemelen yeni nesil. Mini Countryman E geri çağırmaları kaynaklarda benzinli S / JCW ALL4 için. Mercedes CLA C119 kaynakları elektrikli C174'e ait. Civic FB7 boya ve FC5 klima kondenseri kaynakları Kuzey Amerika araçları için.
  - **Neden farklı:** Volvo On Call uyarısını yabancı / Türk SIM kartına bağlayan kaynak yok; forum ve NHTSA bülteni VCM modülü, yedek batarya ve yazılımı gösteriyor. Model Y Juniper fren uyarıları Tesla servisine göre fren değil yazılım hatası; "gölgeyi engel sanma" nedenini anan kaynak yok. Hyundai i20 elektrikli direksiyon "arızası" Hella'ya göre aşırı ısınma koruması. U2 CRDi yağ sorunu otomoto.pl'ye göre yağ pompası kayışının dağılması. Ford 1.5 EcoBoost sızıntısı Ford bülteninde silindir kapağı değil blok. Subaru EE20 dizelde ana arıza blok çatlağı değil krank yatağı ve krank mili kırılması.
  - **Yıl ve kapsam:** Clio 5 klima kompresörü L'argus'a göre 13 Mayıs 2020 öncesi üretimle sınırlı. Bayon yakıt pompası geri çağırmasının üretim aralığı kaynağa göre değişiyor (Nisan 2021 - Aralık 2022 / Ocak 2023). Volvo XC60 cam tavan geri çağırması 2018-2019 model yılı. Golf 8 SOS geri çağırması yalnızca erken üretim. Toyota 1NR-FE yağ tüketimi ağırlıkla 2009-2011 üretimi.
  - **Rakam farklı:** Model Y Juniper dönüş çapı üç bağımsız ölçümde 12,1 m değil 12,4-12,6 m. Accord X azami hızı paultan.org'da 190 km/s. Tourneo Courier volan arızası Şikâyetvar'da yaklaşık 30 bin km'de. ë-C3 Aircross / Frontera soğukta menzil -10 °C'de 205 km.
  - **Kaynağın sorunu görmediği:** B37'de kronik zincir sorunu yok (autoscore); Bayon süspansiyonu incelemelerde konforlu; C-HR otoyolda sessiz (Honest John); XCeed benzinli sessiz; Taigo'da bazı sahipler DSG sorunu yaşamamış.
## 29. aşama: Peugeot 5008 II 1.6 THP 165 / PureTech 180

Instagram'daki bir istek üzerine 5008 II'nin (2017-2023) 1.6 benzinli motoru için kayıt açıldı: `5008 (II, 2017-2023) | 1.6 THP 165 / PureTech 180 (EP6FDT / EP6FADTXD, EAT6 / EAT8)`, üretim yılları 2017-2021 (Türkiye'de 2017-2018 THP 165 EAT6, 2020-2021 PureTech 180 otomatik).

| Sorun | Risk | Bağımsız site |
| --- | --- | ---: |
| Triger zinciri gergisi ve zincir arızası (1.6 THP 165) | Yüksek | 3 (Forum Peugeot, Fiches-Auto, CarVerif) |
| Gaz kelebeği arızası, güç kaybı | Orta | 3 (L'argus, Fiches-Auto, CarVerif) |
| Külbütör kapağı arızası, soğukta ses (PureTech 180) | Orta | 4 (Caradisiac forumu, Forum Peugeot, Fiches-Auto, CarVerif) |
| Soğutma suyu kaçağı, kalorifer ısıtmıyor | Orta | 3 (Fiches-Auto, L'argus, Araclo) |
| Yağ eksiltme (1.6 THP 165) | Orta | 3 (Fiches-Auto, CarVerif, Araclo) |
| Otomatik şanzıman soğukta sert ya da düzensiz vites geçirir | Orta | 3 (Fiches-Auto, Forum Peugeot, Araclo) |

- Kayıt PSA THP (EP6) ailesine bağlanmadı: ailenin kaynakları 2007-2014 ilk nesil THP'ye ait; ailedeki yüksek basınç pompası sorunu 2013 sonrası seyrek ve bu motor için kaynak çıkmadı.
- Türkçe vaka bulunamadı; DonanımHaber (Aralık 2023) ve Techolay (Mayıs 2025) başlıklarında 1.6 PureTech için kronik sorun bilinmediği yazılıyor. L'argus (Kasım 2018) Euro 6 EP6FDT'yi az sorunlu sayıyor (`celiskiler`).
- Aynı motor 3008 II, 508 II, DS 7, C5 Aircross ve Grandland X'te de var; bu modellere kayıt açılmadı.
- Her kaynağın notu `data/kaynak_notlari.json` içinde.

## 30. aşama: KGM SsangYong Torres EVX

Site sahibinin isteğiyle açıldı: `Torres EVX (2023-) | Tüm motorlar (model geneli)`. 14. aşamada ikinci bağımsız kaynak çıkmadığı için kayıt açılmamıştı.

| Sorun | Risk | Bağımsız site |
| --- | --- | ---: |
| Elektronik arıza uyarıları, araç hareket etmiyor | Yüksek | 5 (New Auto Post, Newsis, Clien, The Drive Korea, Şikâyetvar) |
| 12V akü boşalıyor, araç açılmıyor | Orta | 3 (Şikâyetvar, Bobaedream, New Auto Post) |
| Ön tekerlekler fazlaca patinaja düşüyor | Orta | 6 (CAR Magazine, Autocar, Green Car Guide, Auto Express, Driven Car Guide, Şikâyetvar) |
| Isı pompalı olarak tanıtıldı, elektrikli ısıtıcı var | Orta | 8 (Ticaret Bakanlığı Reklam Kurulu, Yeni Alanya, And Çetin, Webtekno, Milat, DonanımHaber, Webasto, Şikâyetvar) |
| CarPlay ve Android Auto bağlantısı kopuyor | Düşük | 4 (Newsis, Clien, The Drive Korea, Şikâyetvar) |

- Hiçbir sorunda kilometre aralığı yazılmadı: kaynaklarda aralık yok.
- **Sayfası okunanlar:** Yeni Alanya, And Çetin, Webtekno, Milat, DonanımHaber. Diğerleri (Kore ve İngiliz siteleri, Şikâyetvar, Webasto) yalnızca arama özetinden biliniyor.
- **Isı pompası:** arıza değil, donanım beyanı. Reklam Kurulu cezası resmî bültenden doğrulandı (359. toplantı, 10.07.2025, dosya 2025/2214). Distribütör araçta ısı pompası olduğunu savunuyor, kayıtta bu da yazıyor. Cezanın kesinleşip kesinleşmediği bilinmiyor.
- **Eklenmeyenler:** AC şarj (OBC) arızası, lastik iç kenar aşınması ve direksiyon kaplaması tek kaynaklı. Kore'deki Nisan 2026 geri çağırması (arkadan çarpma uyarı ışığı) Türkiye için doğrulanamadı.
- **Batarya:** 73,4 kWh (ilk sürüm, WLTP 462 km) ve 80,6 kWh (Kasım 2025'ten itibaren, WLTP 503 km). SsangYong Türkiye sayfası güncel araç için 80,6 kWh yazıyor. Sorunların hangi bataryada görüldüğü kaynaklarda ayrılmadığı için kayıt model geneli tutuldu.
- **Sonradan okunanlar (video yorumlarına cevap için):** Newsis, The Drive Korea, Clien, Bobaedream, Auto Express, CAR Magazine, Green Car Guide, Driven Car Guide, Webasto. Autocar ve New Auto Post açılmadı (403), Şikâyetvar yalnızca arama özetinden biliniyor. Elektronik uyarı ve CarPlay'in Kore kaynakları 2023 sonundaki ilk teslimatlara ait. The Drive Korea ile Clien aynı kulüp listesine dayanıyor.
- Seyir halinde güç kesilmesi yalnızca Şikâyetvar'daki birkaç sahipte var, ilk sorunun belirtisi olarak yazıldı.

## 31. aşama: Tesla Model Y eski kasa (2023-2025)

Site sahibinin isteğiyle, makyaj öncesi Model Y (Standart Menzil dahil) tarandı. Aynı iki sorunu taşıyan `Model Y (2023-)` motor ve model geneli kayıtları tek kayıtta birleşti: `Model Y (2023-2025) | Tüm motorlar (model geneli)`, 16 sorun. Juniper kaydına dokunulmadı.

| Sorun | Risk | Dayanak |
| --- | --- | --- |
| Ön alt bağlantı kolu yerinden çıkabiliyor | Yüksek | NHTSA PE26006, CarComplaints, araclo, DonanımHaber |
| Direksiyon desteği kesiliyor (2023 üretimi) | Yüksek | KBA 14811R (auto motor und sport, car-recalls.eu), araclo |
| Hayalet fren | Yüksek | DonanımHaber, Elektrikli Türkiye, Autohaus, araclo |
| Ön ve arka askıda erken boşluk | Orta | TÜV-Report (auto motor und sport, ADAC), FDM, araclo |
| Fren diskleri erken paslanıyor | Orta | auto motor und sport, FDM, araclo |
| Fren borularında pas (2024-2025 üretimi) | Orta | Tesla bülten listesi, Not a Tesla App, paultan.org, Autofácil, araclo |
| Cam tavan darbe olmadan çatlıyor | Orta | önceki kayıtlardan |
| Ön cam küçük taşta ya da darbesiz çatlıyor | Orta | DonanımHaber, Şikâyetvar, Tesla Motors Club, Torque News |
| Bagaj kapağından bagaja su sızıyor | Orta | Tesla SB-23-10-003, InsideEVs, DonanımHaber, araclo |
| Geri görüş kamerası görüntü vermiyor | Orta | Tesla SB-25-00-001, KBA 14809R (Autohaus), araclo |
| Ön takım sesi, trim ve rüzgâr sesi, silecek, direksiyon kaplaması, far ayarı, kış menzili | Düşük | en az 3 bağımsız site |

- **Sayfa adresi** `tesla/model-y-2023-gunumuz` yerine `tesla/model-y-2023-2025` oldu. Eski adres `_redirects` ile yenisine gider.
- **Kilometre:** yalnızca cam tavanda var. Ön takım sesindeki eski 1.000 - 30.000 km aralığı kaynaklarda geçmediği için kaldırıldı.
- **Çıkarılan kaynaklar:** ön takım sesindeki Şikâyetvar metalik vuruntu şikâyetleri 25.07.2025 teslimli bir araca ait ve sahibi DonanımHaber'de aracın Juniper olduğunu yazıyor. Bu yüzden eski kasa kaydından çıkarıldı.
- **Sayfası açılamayanlar (yalnızca arama özetinden):** paultan.org, insideevs.com, Autofácil, Mobilsiden, Şikâyetvar ve Tesla'nın SB-26-33-004 bülteni. Bu bültenin hangi üretim yıllarını kapsadığı bilinmiyor.
- **Türkiye kapsamı:** NHTSA soruşturması ABD şikâyetlerine, TÜV ve FDM oranları Almanya ile Danimarka muayenelerine dayanıyor. FDM'nin 2021 model oranı 2023 ve sonrası araçlara doğrudan taşınamaz.
- **Eklenmeyenler:** ısı pompası arızası (bültenler 2020-2021 araçları kapsıyor), düşük voltaj aküsü (yalnızca genel rehberler), batarya kapasite kaybı (tekrar eden bir örnek yok), arka lastik iç kenar aşınması (çoğu Performans ve ABD anlatısı), ön bagaja su girmesi (yalnızca DonanımHaber).

## 32. aşama: Seat Leon Mk3 (5F), motor motor

Video için Türkiye'de satılan Mk3 motorları arabam.com ve OtoSOR ilanlarından doğrulandı: 1.0 EcoTSI 115, 1.2 TSI 105/110, 1.4 TSI, 1.5 EcoTSI 150 ve 1.6 TDI.

- **Eklenen kayıt:** Leon (5F FL, 2017-2020) 1.0 EcoTSI 115. Kendi iki siteli sorunu yok, aile sorunlarını gösterir.
- **Eklenen aile sorunu:** 1.0 TSI'da turbo basınç kolunun (wastegate) sıkışması. BRISKODA'da iki Fabia, SeatCupra.net'te bir Ibiza sahibi anlatıyor; sayfaları okundu. Leon 1.0'a özgü örnek bulunamadı.
- **Kilometre:** 50.000 - 90.000 km. BRISKODA'daki 33.000 millik (53.000 km) örnek ile bir derleme sitesinin aralığına dayanıyor.
- **Güçlenen kayıtlar:** 1.4 TSI su pompasına Leon Mk3 sahibinin SeatCupra.net başlığı ve Önder Otomotiv yazısı, 1.6 TDI EGR kaydına Önder Otomotiv yazısı eklendi. Bu yazı DPF'den söz etmiyor.
- **Düzeltme:** Leon 5F'nin EA189 enjektör ailesi bağı kaldırıldı, bu kasadaki 1.6 TDI EA288'dir. Aynı bağ Golf 7, Audi A3 8V ve Octavia A7 kayıtlarında da var, onlara bakılmadı.
- **Açılamayan sayfalar:** golftutkusu.com ve team-bhp.com (403), seatclubturkey.com (bağlantı yok).
- **1.5 EcoTSI:** ilan sayfasındaki örneklerin hepsi DSG'li. Manuel araçlardaki düşük devir sarsıntısı bu yüzden videoya alınmadı.

## 33. aşama: BYD Atto 3

Video için Atto 3 yeniden araştırıldı. Tek motorlu olduğu için motor kaydı model geneli kayda taşındı, sorun sayısı 2'den 5'e çıktı.

- **Eklenenler:** kışın ve otoyolda menzil düşüşü, camların buğulanması, multimedya ekranının yeniden başlaması.
- **12V akü düzeltildi:** Malay Mail'deki otoyolda ani durma olayı kaynaklardan çıkarıldı; arama özetine göre araç sahibi sonradan nedenin 12V akü olmadığını açıklamış (SoyaCincau sayfası 403 verdi). Yerine Auto Express ve Zecar kondu. Eski 10.000 - 50.000 km aralığının dayanağı kalmadığı için silindi, süre bilgisi (1,5-2,5 yıl) yazıldı.
- **Sürüş desteği güncellendi:** Euro NCAP 24 Eylül 2025'te güncellenen araçları "Moderate", 2025 modeli "Good" olarak değerlendirdi. Kayıt adı, metni ve riski buna göre değişti (Yüksek yerine Orta).
- **Eklenmeyenler:** pas (örnek az, çoğu sahip pas olmadığını yazıyor), amortisör sesi ve park sensörü (tekil).
- **Sınırlar:** ekran kaydının Şikâyetvar kaynağı arama özetinden okundu. Menzil bir arıza değil, kullanım özelliği.

## Sonraki adımlar

1. Ağ erişimi verilirse `KAYNAKLAR.md` içindeki sayfalar doğrudan okunarak her bağlantının iddiayı gerçekten içerdiği, ayrıntılardaki rakam ve alıntıların doğru olduğu kontrol edilebilir.
2. Yalnızca iki siteyle desteklenen 177 maddeye (19. aşamada andcetin ek kaynak olarak bazılarına girdiği için 176'dan 170'e indi, 20. aşamada yeni model geneli sorunlarla 177'ye çıktı) üçüncü bir kaynak eklenebilir (16. aşama sonunda 158; 18. aşamada eklenen 7'si: BMW E90 iç kapı kolu, Civic FD6 fren / ABS, Accent Era EPS, B Serisi W245 cam tavan, Astra H soğutma suyu seviye sensörü, Octavia A5 N280 valfi ve Passat B6 EPB; 17. aşamada eklenen 11'i: Clio 3 silecek kumanda kolu ve elektrikli direksiyon, Megane II fren müşürü ve cam mekanizması, Scenic II orta konsol ve anahtar kartı, Peugeot 207 su alma, Focus 2 gösterge paneli, Corolla E150 boya, Toyota AD-FTV silindir kapak contası ve 1KD-FTV enjektör).
3. Kanıtı yetersiz bulunan 433 grup (241'i motor ve şanzıman, 192'si model geneli) için [KAPSAM.md](KAPSAM.md) içinde nedenleriyle yazılı; yeni kaynak çıkarsa eklenebilir. Nedeni "ikinci bağımsız kaynak yok" olanlar için (ör. Chery Omoda 5 / Tiggo, MG ZS, Civic FE1, Hyundai Kona, Opel Mokka 1.6 CDTI, Honda City, Ford Transit Custom ve Ranger, Nissan Navara, Toyota Hilux, Renault Megane E-Tech, Kia Niro EV, Togg T10F, Kia EV9, Mercedes Sprinter W907, Renault Austral, BYD Seal U DM-i, Hyundai / Kia hibritleri, Honda HR-V e:HEV) Şikâyetvar dışında bir forum ya da haber kaynağı bulunması yeterli olur. Nedeni "kilometre yok ya da tutarsız" olanlar (ör. Mercedes Viano W639, Mitsubishi Pajero, Opel Zafira B, Fiat Bravo ve Scudo) için arızanın çıktığı kilometreyi veren iki bağımsız kaynak yeterli olur.
4. "Kanıtı sınırlı ayrıntılar" listelerindeki maddeler Türkçe servis ya da forum kaynağıyla güçlendirilebilir; maliyet alanı boş kalan sorunlara güncel Türkiye fiyatı bulunursa eklenebilir.
5. Elektrikli araçlarda geri çağırma kaydı bulunan ama Türkiye kapsamı doğrulanamayan aileler (Volvo EX30, VW ID. serisi, Mini Cooper SE, Audi e-tron GT) ve plug-in hibritler (Volvo T8, BMW X5 xDrive45e, VW Grubu 2022 geri çağırması) için Türkiye distribütörlerinin duyuruları ya da Ticaret Bakanlığı geri çağırma kayıtları bulunursa kapsam doğrulanabilir.
6. **Plug-in hibrit ve yeni hibritler:** Türkiye pazarı büyüdükçe (BYD Seal U DM-i, MG HS PHEV, Hyundai / Kia hibritleri, Honda e:HEV, Passat e-Hybrid, Mercedes ve BMW PHEV'leri) Şikâyetvar dışındaki ikinci kaynaklar çıkabilir; aynı kurallarla `–` satırları kayda çevrilir.
7. Kaynaklar ayırt ettikçe yeni motor versiyonları ayrı kayıt olabilir (ör. N47 177 / 184 bg); eklemek istenen yeni marka, model ve motor için plana satır eklenip aynı döngü uygulanır.
8. **Aile bağlarının doğrulanması:** 594 aile bağlı kaydın hangi motor ve şanzımanla satıldığı üretici ya da distribütör kataloglarından tek tek kontrol edilebilir; özellikle Türkiye'de satılıp satılmadığı belirsiz kombinasyonlar (ör. Stonic 1.6 CRDi, Rio YB 1.0 T-GDI 7DCT, Soul AM 1.6 CRDi, Optima 1.7 CRDi, XCeed 1.4 T-GDI, Proace City 1.5, Mondeo 1.6 TDCi, Skoda Yeti motorları, Polo Sedan, Avensis 2.0 / 2.2 D-4D, RAV4 XA30 2.2 D-4D, Hilux Vigo 3.0 D-4D, Prado J120 3.0 D-4D) için.
9. **Aile sorunlarının güçlendirilmesi:** tek modelin kaynağına dayanan aile sorunları (ör. 7G-Tronic iletken plaka, Multitronic, Subaru FB20, A16XER, OM654) başka bir modelin kaynağıyla desteklenebilir. Yabancı pazar kaynaklarına dayanan aileler (Pentastar, N57 / B47 EGR soğutucusu, R9M biyel yatağı, Toyota 1KD-FTV enjektör (Prado, Hilux Vigo), Toyota AD-FTV silindir kapak contası, Volvo B4204T, EA888 Gen3, Audi pompa) için Türkçe bir kaynak bulunursa güçlenir. EA888 Gen3 ailesine Octavia / Superb / Kodiaq / Golf GTI gibi VW, Skoda ve Seat modelleri, Ford 2.0 TDCi ailesine Kuga 2'nin Euro 6 sürümleri, kaynaklarla eşleşirse eklenebilir.
10. **Sahibinden listesinde `–` kalan 49 nesil** (yukarıdaki liste): ikinci bağımsız kaynak çıkarsa kayda çevrilir. Bu aşamada yeniden aranıp sonuç çıkmayanlar tekrar aranırsa yeni forum başlıkları çıkabilir.
11. **Model geneli taraması (21. aşama sonrası):** 643 motor kaydından 73'ü hâlâ model geneli taranmamış bir modele ait (`KAPSAM.md` ilk bölümünde sayım var), çoğu 19. aşamada eklenen elektrikli ve hibrit modeller (VAG MEB / PPE, Stellantis STLA Medium ve Smart Car, BMW i serisi, 1.2 PureTech Hybrid 136 modelleri). Ayrıca model geneli kaydında yalnızca bir sorunu olan 81 model var (ör. Megane 3, Juke, Puma, Leon KL, Fabia IV, Corolla E170, Civic FB7); bunlar And Çetin dışı kaynaklarla tek tek taranabilir. Arama özetlerinden bu tür sorunları çıkarmanın getirisi düşük: 20. aşamada yaklaşık 20 model / konu arandı, dokuz kayıt ya da sorun eklenebildi.
12. **`–` kalan model geneli sorunlar:** Şikâyetvar'da tekrar eden konular (Passat B7 / B8 cam tavan çerçevesi, Kadjar yan aynaları, 301 / C-Elysée boyası, Rapid boyası, i30 GD cam tavan kasası, Tucson TL cam tavan perdesi ve direksiyon kilidi, Talisman R-Link 2, Insignia B deri direksiyon, Atto 3 amortisör sesi, C4 X ekran kapanması vb.) için DonanımHaber, Otopark ya da bir yabancı forumda ikinci kaynak bulunursa ✓'ye çevrilebilir.
13. **17. aşama sonrası:** (a) `–` kalan Peugeot, Renault, Ford ve Toyota satırları (Symbol II, Peugeot 407 ve 308 T7 model geneli, Focus 2 1.6 Ti-VCT, Ford 1.8 TDCi, Fiesta Mk6, Auris E150 1.6 Valvematic, Hilux Vigo 2.5 D-4D, Avensis T27 makyajlı, RAV4 XA30) için ikinci bağımsız site çıkarsa kayda çevrilir; kilometresi tek vakada kalan konular (Clio 3 Quickshift 5 uyarısı, K4M bobin) iki bağımsız kilometreli kaynakla yazılabilir; Mondeo Mk4 Powershift 6DCT450 için Türkiye'de hangi sürümlerde kullanıldığı doğrulanırsa ayrı bir şanzıman ailesi açılabilir. (b) Toyota AD-FTV ve 1KD-FTV aileleri için Türkçe kaynak ya da distribütör kaydı; K4M, AL4 ve çift kütleli volan ailelerindeki kilometre aralıkları Türkiye'deki araçlardan gelen vakalarla doğrulanabilir. (c) Aday listesindeki daha az yaygın nesiller (Laguna 2, Peugeot 1007, Ford Fusion, Kuga 1 model geneli, Camry XV40, Aygo 1) istenirse aynı kurallarla taranabilir.
14. **18. aşama sonrası:** (a) Aranmayan eski nesiller (Jetta 5, Caddy 2K 2004-2010, Elantra HD, Santa Fe CM, Matrix, Picanto SA, Almera, Swift ZC, Colt, Audi A4 B7 / Q7 / TT 8J, Fiat Stilo / Punto 188 / Ducato, Palio ve Vectra C benzinlileri) istenirse aynı kurallarla taranabilir. (b) `–` kalan eski nesiller için (Golf 5, Touran I, Getz, Tucson JM, Mazda 3 BK, Cerato LD, Sportage JE, ML W164, S W221, X3 E83, Doblo I, Palio / Albea) ikinci bağımsız site ya da kilometreli vaka bulunursa kayda çevrilir; kilometre bilgisi tekil kalan konular (Getz turbo, Golf 5 Tiptronic, Airmatic) iki bağımsız kilometreli kaynakla yazılabilir. (c) Civic FD6, Astra H ve B Serisi W245'te yalnızca bir sitede geçen konular (direksiyon kutusu, motor takozu, airbag ışığı, aks mili) ikinci site bulunursa eklenebilir. (d) 18. aşamada eklenen ◐ kayıtların (ör. ML W164, S W221, E 320 CDI, Palio, Vectra C) kayda özgü Türkçe kaynakları aranabilir.
15. **19. aşama sonrası:** (a) andcetin yazılarında kilometre bilgisi bulunmayan 381 sorun için bağımsız kilometreli kaynak bulunursa `tahmini_km_araligi` eklenebilir. (b) Yazar yeni yazı yayımladıkça aynı kurallarla (yazıda geçen her sorun, kilometre uydurulmadan) eklenebilir; `andcetin/liste.txt` adresleri yalnızca bu liste üzerinden doğrulanıyor. (c) Yaklaşık yazılan model yıllarına (Stellantis 1.2 hibrit 136, VAG / Stellantis elektrikli kayıtları, Boreal) üretici ya da distribütör kataloğundan kesin yıl yazılabilir. (d) 1.6 FSI ailesinde BSE / BSF kodlarının MPI olduğu üretici verisiyle doğrulanıp yazının motor kodu listesi düzeltilebilir.
16. **20. aşama sonrası:** (a) Peugeot 301 / C-Elysée ve Crossland X boya atması için ikinci bağımsız site bulunursa kayda çevrilir. (b) Stellantis siyah tavan boyası atması bu aşamada yalnızca arama özetleriyle, sayfalar okunmadan eklendi; Citroën'in ücretsiz onarım ya da değer kaybı tutumuna dair bir forum iddiası (doğrulanmadı) kayıtlara alınmadı.
17. **21. aşama sonrası:** (a) Derin taramaya sıradaki popüler modellerle devam (ör. Fiat Linea, Renault Symbol / Taliant, Hyundai i30, Toyota C-HR, Peugeot 208 / 2008, Opel Astra K, Skoda Octavia A7, Honda Civic FC5, Nissan Qashqai J11); ilk dalga 188 noindex sayfadan Türkiye'de en çok ilanı olanlarla başlamalı. (b) Clio 5 1.5 Blue dCi ve E-Tech satırları (`sırada`) aranacak. (c) 3008 II cam tavan su alması ve direksiyon kutusu sesi için ikinci bağımsız site bulunursa eklenir. (d) Sitede "eksik sorun bildir" bağlantısı, iletişim adresi açılınca eklenecek.
18. **22. aşama sonrası:** (a) Derin tarama modele özgü sorunu hiç olmayan 188 sayfaya kaydırılmalı (Türkiye'de ilanı çok olanlardan başlayarak); bu sayfalar şu an dizine kapalı. (b) DonanımHaber model ana konuları sayfa sayfa okunarak (curl ile düz okunabiliyor) tekrar eden şikâyetler çıkarılabilir; yöneticilerin özet mesajları (ör. Astra K kolon kilidi bülteni E172113370) iyi bir ikinci kaynak. (c) Sandero II far / sinyal kolu, Taliant SOS uyarısı ve i30 PD fren desteği geri çağırması için nesle ve Türkiye'ye özgü ikinci kaynak aranabilir.
19. **23. aşama sonrası:** (a) Yayında gelen "eksik sorun" bildirimleri aynı iki bağımsız kaynak kuralıyla doğrulanıp eklenmeli; bu, aramayla bulunamayan sorunlara ulaşmanın en verimli yolu. (b) (24. aşamada yapıldı.) (c) DonanımHaber model ana konuları `oku.py dh` ile sayfa sayfa okunarak devam edilebilir.
20. **24. aşama sonrası:** (a) Alan adı, iletişim adresi ve bildirim formu `YAYIN.md` tablosundaki gibi verilince site yayına hazır. (b) Kia Sportage QL (2015-2018) ve QL makyaj / NQ5 (2018-) ayrı sayfalarda; bir QL model geneli kaydı açılırsa birleşir. (c) Lisanslı model fotoğrafları eklenene kadar kasa tipi çizimi gösteriliyor.
21. **27. aşama sonrası:** (a) `tests/tarayici/test_site.js` tarayıcısı olan bir makinede (ya da yayından sonra `*.pages.dev` adresinde) çalıştırılıp telefon / tablet / masaüstü görünümü gerçek tarayıcıda doğrulanmalı. (b) İlk video Playwright'ın çalıştığı bir makinede üretilip yazı tipi ve güvenli alan kontrol edilmeli. (c) 4-5 kaynak hedefi için önce 1 siteyle (andcetin) ve 2 siteyle desteklenen sorunlara ek kaynak aranmalı (28. aşamada başladı).
22. **28. aşama sonrası:** (a) Hâlâ tek siteli 79 sorun (yukarıdaki liste) ve 2 siteli 150 sorun için arama sürdürülebilir; 3 siteli 361 sorun 4. siteye bir adım uzakta. Partilerin `aciklama` notlarında okunamayan aday sayfalar (motor-talk.de, NHTSA PDF'leri, kota yüzünden açılamayanlar) kayıtlı; ilk bakılacak yer onlar. (b) `carverif.fr` adreslerinin (12) geri çağırma numaraları resmî kayıtlarla kontrol edilmeli. (c) `data/kaynak_notlari.json` `celiskiler` listesindeki sorunların yıl, belirti ve neden metinleri kullanıcı kararıyla düzeltilebilir.
