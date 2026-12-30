# Kaynaklar

Bu dosya `scripts/kaynaklar_md_uret.py` ile `data/kaynaklar.json` ve `data/araclar.json` içeriğinden üretilir. Elle düzenlemeyin; siteyi `data/kaynaklar.json` içinde değiştirip betiği yeniden çalıştırın.

## Kural

`data/araclar.json` içindeki her kronik sorun (araç kayıtlarındakiler ve motor/şanzıman ailelerinin ortak sorunları), `kaynaklar` alanında **en az iki farklı sitenin** sayfasıyla desteklenir. Kaynaklardan en az biri deneyime ya da resmî belgeye dayanmalıdır (forum, şikâyet, anket, dava haberi, haber veya resmî belge). Yalnızca blog, parça satıcısı ya da derleme sitesi olan sorunlar veritabanına alınmaz. `python3 scripts/dogrula.py` bu kuralı denetler.

## Nasıl okunmalı

Her sayfa yalnızca bir ipucudur. Bir forum yazısı tek bir aracı, bir şikâyet tek bir sürücüyü anlatır ve oran göstermez. Birden fazla bağımsız sitede aynı sorunun görülmesi güven verir; yine de kilometre aralıkları tahmindir ve satın alma ya da onarım kararından önce aracın yetkili serviste kontrol edilmesi gerekir.

| Tür | Anlamı |
| --- | --- |
| `resmi` | Resmî kurum belgesi (geri çağırma, servis bülteni, şikâyet kaydı) |
| `forum` | Kullanıcı forumu |
| `sikayet` | Şikâyet platformu veya sürücü yorumu derlemesi |
| `anket` | Sahip anketi |
| `dava-haberi` | Dava, toplu başvuru veya tüketici örgütü duyurusu |
| `haber` | Haber sitesi |
| `editoryal` | Editör veya blog yazısı |
| `parca-atolye` | Parça üreticisi, parça satıcısı veya atölye rehberi |
| `toplayici` | Başka kaynaklardan derleme yapan site |

Güvenilirlik sütunu sitenin türüne ve düzenine göre verilmiş bir değerlendirmedir: `yüksek` resmî belge veya köklü yayın, `orta` kullanıcı deneyimi içeren kalabalık kaynak, `düşük` ticari ya da zayıf kaynaklı site demektir. `düşük` kaynaklar tek başına yeterli sayılmaz.

## Doğrulama yöntemi ve sınırları

Bu çalışmayı yürüten ortamda dış sitelere doğrudan erişim kapalıydı. Aşağıdaki adreslere sayfa açma denemesi başarısız oldu (`WebFetch` alan adını çözemedi, `curl` proxy tarafından `403` ile reddedildi):

- `otopark.com`
- `andcetin.com`
- `carcomplaints.com`
- `honestjohn.co.uk`
- `araclo.com`
- `forum.donanimhaber.com`
- `static.nhtsa.gov`
- `planeterenault.com`
- `en.wikipedia.org`

Bu yüzden kaynaklar web araması sonuçlarından toplandı. Her bağlantı, arama sonucunda göründüğü sayfa başlığı ve özetine göre ilgili soruna eşlendi; sayfaların tamamı tek tek okunmadı. Bir bağlantıda iddia bulamazsanız `DOGRULAMA_RAPORU.md` içindeki bilgiyi ve ilgili sorunun diğer kaynaklarını kontrol edin, bulamadığınız maddeyi bildirin. Ortama ağ erişimi verilirse sayfalar doğrudan okunarak doğrulama derinleştirilebilir.

İlk istekte "Mehmet Çetin'in sitesi" diye anılan kaynak için `andcetin.com` ("And Mehmet Çetin") kullanıldı. Kastedilen site farklıysa `data/kaynaklar.json` güncellenmelidir.

Toplam 270 farklı site, 731 sorun için kullanıldı.

## Türkçe kaynaklar

| Site | Ülke | Güvenilirlik | Kullanıldığı sorun sayısı | Not |
| --- | --- | --- | ---: | --- |
| [And Mehmet Çetin](https://andcetin.com/) | TR | orta | 495 | Motor ve şanzıman sorunlarını model ailesi bazında anlatan yazılar. Tek yazarın görüşü; okur yorumları ek bilgi veriyor. Veritabanı sahibinin kararıyla (19. aşama) bu sitede yazılan sorunlar tek başına yeterli sayılır. |
| [Şikâyetvar](https://www.sikayetvar.com/) | TR | orta | 485 | Kullanıcıların kendi bildirdiği şikâyetler. Oran göstermez; kilometre ve servis yanıtları işe yarıyor. |
| [DonanımHaber Forum](https://forum.donanimhaber.com/) | TR | orta | 448 | Çok sayıda 'kronik sorun var mı' başlığı. Kullanıcı deneyimi; doğruluk başlığa göre değişiyor. |
| [Araclo](https://www.araclo.com/) | TR | düşük | 168 | Model ve motor başına 'kronik sorunlar' sayfaları. Ticari bir site; sayfalar birbirine çok benziyor, tek başına yeterli sayılmaz. |
| [OTOPARK.COM Forum](https://otopark.com/forum/) | TR | orta | 139 | Marka ve model bazında 'nasıldır / kronik problemleri var mı' başlıkları. Kullanıcı deneyimi; bazı başlıklar eski veya kapalı. |
| [Ekşi Sözlük](https://eksisozluk.com/) | TR | düşük | 121 | Kısa kullanıcı girdileri. İpucu olarak kullanılır, tek başına kanıt sayılmaz. |
| [Autopartia](https://autopartia.com/) | TR | düşük | 10 | Yedek parça satıcısı; motor bazlı blog ve 'uzman' sayfaları. Ticari site, belirli bir OEM parçayı sürekli öneriyor; tek başına yeterli sayılmaz. |
| [Carsece](https://www.carsece.com/) | TR | düşük | 10 | Araç rehberi ve bakım blogu. Maliyet tahminlerinin kaynağını göstermiyor; tek başına yeterli sayılmaz. |
| [Drivisual](https://www.drivisual.tv/) | TR | düşük | 8 | Motor bazlı satın alma ve kronik sorun rehberleri (Türkçe ve İngilizce). Tek bir blog; bağımsız kaynakla karşılaştırılmalı. |
| [arabam.com Blog](https://www.arabam.com/blog/) | TR | düşük | 8 | İlan sitesinin blog yazıları. Genel bilgi verir; bazı yazılar motorun 'büyük bir kronik sorunu yoktur' gibi genellemeler içeriyor. |
| [Motor1 Türkiye](https://tr.motor1.com/) | TR | orta | 6 | Otomotiv haber sitesinin Türkiye baskısı; üretici açıklamaları ve kampanya haberleri. |
| [Elektrikli Türkiye](https://elektrikliturkiye.com/) | TR | düşük | 4 | Elektrikli araç rehberi, inceleme ve okur yorumları. Tek başına yeterli sayılmaz. |
| [Gazete Oksijen](https://gazeteoksijen.com) | TR | orta | 4 | Türk ulusal haber sitesi ve haftalık gazete. |
| [SıfırAraçAl](https://www.sifiraracal.com/) | TR | düşük | 4 | Türkiye'de yeni araç haberleri ve fiyat listeleri; model yenilemeleri ve motor/batarya verileri için. |
| [Technopat Sosyal](https://www.technopat.net/sosyal/) | TR | orta | 4 | Teknoloji ve otomobil başlıkları olan Türk forumu; marka ve model bazlı 'kronik sorun var mı' / 'alınır mı' konuları. Kullanıcı deneyimi; doğruluk başlığa göre değişiyor. |
| [Webtekno](https://www.webtekno.com/) | TR | orta | 3 | Türkiye'nin büyük teknoloji haber sitelerinden biri. |
| [YatırımX](https://www.yatirimx.com.tr/) | TR | düşük | 3 | Türkiye'de otomotiv ve ekonomi haberleri; PSA Grubu 1.5 BlueHDi eksantrik zinciri kampanyası haberi için. |
| [Önder Otomotiv](https://onderoto.com.tr/) | TR | orta | 2 | Özel servisin model bazlı kronik sorun yazıları. Ticari site, tek başına yeterli sayılmaz. |
| [A Haber](https://www.ahaber.com.tr/) | TR | orta | 1 | Ulusal haber kanalı sitesi; otomobil şikâyet haberleri. |
| [Milat Gazetesi](https://www.milatgazetesi.com) | TR | orta | 1 | Ulusal gazete, köşe yazısı. |
| [Milli Gazete](https://www.milligazete.com.tr) | TR | orta | 1 | Ulusal Türk günlük gazetesinin haber sitesi. |
| [Posta](https://www.posta.com.tr/) | TR | orta | 1 | Ulusal gazete; otomobil haberleri ve üretici açıklamaları. |
| [ShiftDelete.Net](https://shiftdelete.net) | TR | orta | 1 | Türkiye'nin büyük teknoloji ve otomobil haber sitesi. |
| [Sözcü](https://www.sozcu.com.tr/) | TR | orta | 1 | Ulusal gazete. Burada yalnızca yabancı toplu dava ve geri çağırma haberlerinin Türkçe aktarımı için kullanıldı. |
| [T.C. Ticaret Bakanlığı](https://ticaret.gov.tr/) | TR | yüksek | 1 | Reklam Kurulu basın bültenleri ve Bakanlık duyuruları. |
| [Yeni Alanya](https://www.yenialanya.com) | TR | orta | 1 | Yerel haber sitesi, Reklam Kurulu kararını aktardı. |

## Yurtdışı kaynaklar

### Resmî belgeler ve dava haberleri

| Site | Ülke | Güvenilirlik | Kullanıldığı sorun sayısı | Not |
| --- | --- | --- | ---: | --- |
| [NHTSA (ABD)](https://www.nhtsa.gov/) | US | yüksek | 62 | Resmî geri çağırma, servis bülteni (TSB) ve şikâyet kayıtları. |
| [Volkswagen Yeni Zelanda](https://www.volkswagen.co.nz/) | NZ | yüksek | 10 | Üretici kampanya sayfası (DQ200 mekatronik ünitesi, kampanya 35E5). Yeni Zelanda pazarı için yayımlanmış; Türkiye'de geçerliliği ayrıca doğrulanmalı. |
| [Vehicle Recalls (Avustralya hükümeti)](https://www.vehiclerecalls.gov.au) | AU | yüksek | 6 | Avustralya Altyapı ve Ulaştırma Bakanlığı'nın resmî araç geri çağırma veritabanı. |
| [ClassAction.org](https://www.classaction.org/) | US | orta | 4 | Toplu dava haberleri. Dava iddiaları kanıtlanmış kusur anlamına gelmez. |
| [MLIT (Japonya Ulaştırma Bakanlığı)](https://www.mlit.go.jp/en/) | JP | yüksek | 4 | Japonya'da resmî geri çağırma bildirimleri; Türkiye kapsamı ayrıca doğrulanmalıdır. |
| [OCU (İspanya)](https://www.ocu.org/) | ES | orta | 4 | İspanyol tüketici örgütünün Renault motoru için toplu başvuru sayfası. |
| [Que Choisir](https://www.quechoisir.org/) | FR | orta | 3 | Fransız tüketici örgütü (UFC-Que Choisir); sahip bildirimlerine dayanan araştırmalar yayımlar. |
| [ÖAMTC](https://www.oeamtc.at/) | AT | yüksek | 3 | Avusturya otomobil kulübü; geri çağırma duyurularını model ve üretim dönemiyle listeler. |
| [Tesla Service (servis bültenleri)](https://service.tesla.com) | US | yüksek | 2 | Tesla'nın resmî servis el kitabı ve servis bülteni yayın sitesi. |
| [Top Class Actions](https://topclassactions.com/) | US | orta | 2 | Toplu dava ve uzlaşma haberleri. |
| [ACM (Autoriteit Consument & Markt)](https://www.acm.nl/en) | NL | yüksek | 1 | Hollanda'nın resmî tüketici ve rekabet otoritesi. |
| [Ammons Law Firm](https://www.ammonslaw.com/) | US | düşük | 1 | Hukuk bürosu sayfası. Honda arka lastik aşınması için servis bülteni özetini içeriyor. |
| [Avrupa Komisyonu Fransa Temsilciliği](https://france.representation.ec.europa.eu/) | EU | yüksek | 1 | Avrupa Komisyonu'nun Fransa temsilciliğinin resmî duyuru sitesi. |
| [Euro NCAP](https://www.euroncap.com) | EU | yüksek | 1 | Avrupa'nın bağımsız yeni araç güvenlik değerlendirme programı; çarpışma ve sürüş desteği testlerini yayınlıyor. |
| [Hyundai Owner's Manual (resmî)](https://ownersmanual.hyundai.com) | KR | yüksek | 1 | Hyundai'nin resmî çevrimiçi kullanım kılavuzları sitesi. |
| [Mazda USA News](https://news.mazdausa.com) | US | yüksek | 1 | Mazda North American Operations'ın resmî basın bülteni sitesi. |
| [SEAT (resmî site)](https://www.seat.com) | ES | yüksek | 1 | Üreticinin resmî sitesi; geri çağırma kampanyaları ve şasi numarası sorgusu içeriyor. |
| [The Center for Auto Safety](https://www.autosafety.org) | US | orta | 1 | ABD’de kâr amacı gütmeyen tüketici güvenliği kuruluşu; geri çağırma, soruşturma ve NHTSA şikâyetlerini model bazında derliyor. |
| [Transport Canada Recalls and Safety Alerts](https://recalls-rappels.canada.ca/) | CA | yüksek | 1 | Kanada hükümetinin resmî araç geri çağırma ve güvenlik uyarıları veritabanı. |
| [Volvo Cars destek](https://www.volvocars.com/) | SE | yüksek | 1 | Üreticinin resmî destek ve kullanım kılavuzu sayfaları. |

### Forumlar

| Site | Ülke | Güvenilirlik | Kullanıldığı sorun sayısı | Not |
| --- | --- | --- | ---: | --- |
| [Honest John](https://www.honestjohn.co.uk/) | UK | orta | 80 | Forum ve editör yanıtları ('Ask HJ'). Forum yazıları çoğunlukla 10 yıldan eski olabiliyor. |
| [BRISKODA](https://www.briskoda.net/forums/) | UK | orta | 35 | Škoda sahipleri forumu. |
| [Fiat Forum](https://www.fiatforum.com/) | UK | orta | 33 | Fiat sahipleri forumu (Dualogic, Multijet, Tipo). |
| [MBWorld](https://mbworld.org/) | US | orta | 29 | Mercedes-Benz forumu. |
| [Planète Renault](https://www.planeterenault.com/forum/) | FR | orta | 28 | Fransızca Renault forumu. K9K yatak sorunu için moderatör yazısı bu sitede. |
| [Bimmerpost](https://f30.bimmerpost.com/) | US | orta | 27 | BMW F30 ve diğer kasa forumları. |
| [Ford Owners Club](https://www.fordownersclub.com/) | UK | orta | 26 | Ford sahipleri forumu (Focus, Fiesta, EcoBoost). |
| [French Car Forum](https://www.frenchcarforum.co.uk/) | UK | orta | 22 | Peugeot, Citroën ve Renault forumu. |
| [Forum Peugeot](https://www.forum-peugeot.com/) | FR | orta | 20 | Fransızca Peugeot forumu. |
| [Toyota Owners Club](https://toyotaownersclub.com/) | UK | orta | 18 | Toyota sahipleri forumu (Auris/Corolla D-4D). |
| [VWVortex](https://www.vwvortex.com/) | US | orta | 15 | Volkswagen forumu. |
| [Vauxhall Owners Network](https://www.vauxhallownersnetwork.co.uk/) | UK | orta | 14 | Vauxhall/Opel sahipleri forumu. |
| [AudiWorld](https://www.audiworld.com/) | US | orta | 13 | Audi forumu ve rehber yazıları. |
| [Audizine](https://www.audizine.com/) | US | orta | 9 | Audi forumu. |
| [MB Club UK](https://forums.mbclub.co.uk/) | UK | orta | 9 | Mercedes-Benz sahipleri forumu. |
| [Astra Owners Network](https://www.astraownersnetwork.co.uk/) | UK | orta | 8 | Opel/Vauxhall Astra forumu. |
| [Volvo Owners Club Forum](https://www.volvoforums.org.uk/) | UK | orta | 8 | Volvo Owners Club forumu; XC60 / S60 / V60 teknik başlıkları. |
| [BenzWorld](https://www.benzworld.org/) | US | orta | 7 | Mercedes-Benz forumu. |
| [SeatCupra.net](https://www.seatcupra.net) | GB | orta | 7 | İngiltere merkezli büyük Seat/Cupra sahipleri forumu. |
| [SwedeSpeed](https://www.swedespeed.com/) | US | orta | 7 | Volvo ve Saab sahipleri forumu (XC60, S60, V60 başlıkları). |
| [Forum Auto Matmut](https://forum-auto.matmut.fr) | FR | orta | 6 | Fransız sigorta şirketi Matmut'un, marka ve model başlıklarına ayrılmış otomobil sahipleri forumu. |
| [Nissan QashQai Forums](https://www.qashqaiforums.co.uk/) | UK | orta | 6 | Nissan Qashqai sahipleri forumu. |
| [PistonHeads](https://www.pistonheads.com/gassing/) | UK | orta | 6 | İngiltere'de genel otomobil forumu; Audi / Seat / Skoda / VW bölümünde eski dizel sorunları. Başlıkların çoğu 5-15 yıllık. |
| [CivicX](https://www.civicx.com/) | US | orta | 5 | Honda Civic (10. nesil) forumu. |
| [Quattroruote Forum](https://forum.quattroruote.it) | IT | orta | 5 | İtalya'nın köklü otomobil dergisi Quattroruote'nin kullanıcı forumu. |
| [Team-BHP](https://www.team-bhp.com) | IN | orta | 5 | Hindistan'ın en büyük ve moderasyonu sıkı otomobil sahipleri forumu. |
| [Tesla Motors Club](https://teslamotorsclub.com/) | US | orta | 5 | Tesla sahipleri ve meraklıları forumu (Model 3 / Model Y bölümleri). |
| [Audi Owners Club](https://www.audiownersclub.com) | UK | orta | 4 | İngiltere merkezli Audi sahipleri forumu. |
| [Berlingo Forum](https://www.berlingoforum.com/) | UK | orta | 4 | Citroën Berlingo ve PSA dizel (HDi) forumu. |
| [CruzeTalk](https://www.cruzetalk.com/) | US | orta | 4 | Chevrolet Cruze forumu. Konular çoğunlukla ABD'deki 1.4T ve 1.8 motorlar için. |
| [Elektroda](https://www.elektroda.com/) | PL | orta | 4 | Polonya merkezli büyük elektronik ve otomotiv elektroniği forumu. |
| [Renault E-Tech Topluluğu (communaute-etech.renault.fr)](https://communaute-etech.renault.fr) | FR | orta | 4 | Renault'nun kendi işlettiği, E-Tech hibrit/elektrikli sahiplerinin sorun paylaştığı resmî topluluk forumu. |
| [SpeakEV](https://www.speakev.com/) | UK | orta | 4 | İngiltere merkezli elektrikli araç sahibi forumu; Zoe, Peugeot e-208, BYD gibi modellerde 12V akü, şarj ve tahrik arızası konuları. |
| [E90Post](https://www.e90post.com/) | US | orta | 3 | BMW 3 Serisi E90/E92 forumu. |
| [German Car Forum](https://www.germancarforum.com/) | Global | orta | 3 | Alman markaları forumu. |
| [PassatWorld](https://www.passatworld.com/) | US | orta | 3 | VW Passat sahipleri forumu (ağırlıkla ABD pazarı; iç mekân ve gövde konuları Avrupa araçlarıyla ortaktır). |
| [VolvoForums.com](https://volvoforums.com/) | US | orta | 3 | ABD merkezli büyük Volvo sahipleri forumu (volvoforums.org.uk'den ayrı site). |
| [Ammirati Forum](https://ammirati.org/forum/) | IT | düşük | 2 | İtalyan oto tamircilerinin 'uzman yanıtlıyor' bölümü; hata kodu ve onarım vakaları. Kullanıcı deneyimi. |
| [Automobile Propre Forum](https://forums.automobile-propre.com/) | FR | orta | 2 | Fransızca elektrikli araç kullanıcıları forumu. |
| [Bimmerfest](https://www.bimmerfest.com/) | US | orta | 2 | BMW sahipleri forumu, ağırlıkla ABD. |
| [Car Dealer Magazine Forum](https://forum.cardealermagazine.co.uk/) | UK | düşük | 2 | İngiltere'de bayi ve ikinci el satıcılarının forumu; model bazında alım-satım deneyimleri. Kullanıcı görüşü. |
| [Clien](https://www.clien.net) | KR | orta | 2 | Güney Kore teknoloji ve otomobil forumu. |
| [Diag.net](https://diag.net) | US | orta | 2 | Profesyonel otomotiv teşhis teknisyenlerinin vaka paylaştığı tartışma topluluğu. |
| [GoingElectric](https://www.goingelectric.de/) | DE | orta | 2 | Almanya'nın en büyük elektrikli otomobil sahipleri forumu ve haber sitesi. |
| [HyundaiBoard.de](https://www.hyundaiboard.de/) | DE | orta | 2 | Almanca Hyundai sahip forumu. |
| [Micra.org.uk](https://micra.org.uk/) | UK | orta | 2 | Nissan Micra sahipleri forumu (İngiltere); K11 / K12 / K13 elektrikli direksiyon, motor ve elektrik başlıkları. Başlıkların çoğu 5-15 yıllık. |
| [MoneySavingExpert Forums](https://forums.moneysavingexpert.com) | GB | orta | 2 | İngiltere'nin büyük tüketici sitesi MoneySavingExpert'in kullanıcı forumu; otomobil bölümünde sahip deneyimleri paylaşılıyor. |
| [PassionFord](https://passionford.com/) | GB | orta | 2 | İngiltere merkezli köklü Ford sahipleri forumu. |
| [UK-Polos.net](https://uk-polos.net) | UK | orta | 2 | İngiltere merkezli VW Polo sahipleri forumu. |
| [boards.ie](https://www.boards.ie) | IE | orta | 2 | İrlanda'nın en büyük genel tartışma forumu, motor bölümünde sahip deneyimleri var. |
| [8thCivic](https://www.8thcivic.com/) | US | orta | 1 | Honda Civic (8. nesil, FD) forumu. |
| [9thGenCivic.com](https://www.9thgencivic.com/) | US | orta | 1 | 2012-2015 Honda Civic sahiplerinin İngilizce forumu. |
| [A2-Freun.de](https://a2-freun.de) | DE | orta | 1 | Audi A2 sahiplerinin Almanca/İngilizce forumu. |
| [AULRO (Australian Land Rover Owners)](https://www.aulro.com) | AU | orta | 1 | Avustralya'nın büyük Land Rover sahipleri forumu. |
| [AudiPassion (4Legend)](https://forums.audipassion.com) | FR | orta | 1 | Fransızca, model bölümlü büyük Audi sahipleri forumu. |
| [AudiSRS](https://audisrs.com/) | UK | orta | 1 | Audi ve VAG forumu. |
| [Australian X-Trail Forum](https://baustralianxtrail.runboard.com) | AU | orta | 1 | Avustralyalı Nissan X-Trail sahiplerinin runboard üzerinde barındırılan modele özel forumu. |
| [BMW 1er Forum & Community](https://www.1erforum.de) | DE | orta | 1 | Almanca BMW 1 Serisi sahipleri forumu. |
| [BMW 5er G30 G31 Forum](https://www.g30-forum.de) | DE | orta | 1 | Almanca BMW 5 Serisi G30/G31 sahipleri forumu. |
| [Bob Is The Oil Guy (BITOG)](https://bobistheoilguy.com/) | US | orta | 1 | Motor yağı ve bakım konulu köklü ABD forumu. |
| [Bobaedream](https://bobaedream.co.kr) | KR | orta | 1 | Güney Kore otomobil topluluğu, sahip anlatıları. |
| [Bronco Sport Forum](https://www.broncosportforum.com) | US | orta | 1 | Ford Bronco Sport sahiplerinin forumu. |
| [CR-V Owners Club](https://www.crvownersclub.com/) | US | orta | 1 | Honda CR-V sahiplerinin İngilizce forumu. |
| [CivInfo](https://www.civinfo.com/) | CA | orta | 1 | Kanada merkezli köklü Honda Civic sahip forumu. |
| [ClioSport](https://cliosport.net/) | GB | orta | 1 | Birleşik Krallık merkezli köklü Renault Clio sahip ve meraklı forumu. |
| [Dodge Journey Forum](https://dodgejourneyforum.com) | US | orta | 1 | Dodge Journey ve Fiat Freemont sahiplerinin İngilizce marka forumu. |
| [ElectricVehicleForums](https://electricvehicleforums.com/) | US | düşük | 1 | Civic Hybrid forumu; Honda 08-001 bülteni aktarımı içeriyor. |
| [FORScan Forum](https://forum.forscan.org/) | INT | orta | 1 | Ford/Mazda arıza teşhis yazılımı FORScan'in kullanıcı forumu. |
| [Ford Puma Forum (pumaforums.co.uk)](https://www.pumaforums.co.uk/) | GB | orta | 1 | Yeni nesil Ford Puma sahiplerinin İngiliz forumu. |
| [FordFiesta.org](https://www.fordfiesta.org/) | GB | orta | 1 | Ford Fiesta sahiplerinin İngilizce forumu. |
| [Insignia Drivers Forum](https://insignia-drivers.uk/forum/) | UK | orta | 1 | Vauxhall / Opel Insignia sahiplerinin teknik atölye bölümü; yağ basıncı, motor ve şanzıman konuları. Kullanıcı deneyimi. |
| [Kia Forums](https://www.kia-forums.com/) | US | orta | 1 | Kia sahipleri forumu; Sportage 3. nesil (2011-2016) dahil model bölümleri var. |
| [Land Rover Forums](https://landroverforums.com) | US | orta | 1 | Land Rover sahiplerinin model bazlı alt forumları olan büyük İngilizce forum. |
| [MG EVs Forum](https://www.mgevs.com) | UK | orta | 1 | MG elektrikli araç sahiplerinin İngilizce forumu. |
| [Nissan Owners Club](https://www.nissanownersclub.com) | UK | orta | 1 | Birleşik Krallık merkezli Nissan sahipleri forumu. |
| [NissanForums](https://www.nissanforums.com) | US | orta | 1 | Kuzey Amerika ağırlıklı genel Nissan sahipleri forumu. |
| [Overclockers UK Forums](https://forums.overclockers.co.uk) | GB | düşük | 1 | İngiliz donanım satıcısının genel forumu; otomobil alt bölümünde sahip deneyimleri paylaşılıyor. |
| [PicoAuto Forum](https://www.picoauto.com/support/) | UK | düşük | 1 | Tanı cihazı üreticisinin destek forumu. |
| [Singletrack World](https://singletrackworld.com/) | UK | düşük | 1 | İngiliz dağ bisikleti dergisinin genel konular bölümü olan forumu. |
| [StartMyCar](https://www.startmycar.com/) | AR | orta | 1 | Çok dilli araç sahibi topluluğu; model bazında kullanıcı arıza bildirimlerini ve soru-cevapları toplar. |
| [T6 Forum](https://www.t6forum.com/) | GB | orta | 1 | VW Transporter T6 sahiplerinin İngiliz forumu. |
| [Toymods](https://www.toymods.org.au/) | AU | orta | 1 | Avustralya merkezli köklü Toyota sahipleri ve modifiye forumu. |
| [VW Audi Forum (UK)](https://www.vwaudiforum.co.uk) | GB | orta | 1 | İngiltere merkezli VW/Audi sahipleri forumu. |
| [VW California Club](https://www.vwcaliforniaclub.com/) | GB | orta | 1 | T5/T6 tabanlı VW California karavan sahiplerinin İngiliz forumu. |
| [VWWatercooled Australia](https://www.vwwatercooled.com) | AU | orta | 1 | Avustralya'nın köklü Volkswagen sahipleri kulübü ve forumu. |
| [Which Mobility Car Forum](https://forum.whichmobilitycar.co.uk) | UK | orta | 1 | İngiltere'de Motability araç kullanıcılarının sahip deneyimlerini paylaştığı forum. |
| [iATN (International Automotive Technicians Network)](https://www.iatn.net) | US | orta | 1 | Profesyonel oto teknisyenlerinin vaka paylaştığı üyelikli teknik yardım ağı. |
| [uk.rec.cars.maintenance (Google Groups)](https://groups.google.com/g/uk.rec.cars.maintenance) | GB | düşük | 1 | İngiltere'nin eski Usenet otomobil bakım tartışma grubu, Google Groups arşivi. |

### Şikâyet platformları, sahip anketleri ve derlemeler

| Site | Ülke | Güvenilirlik | Kullanıldığı sorun sayısı | Not |
| --- | --- | --- | ---: | --- |
| [CarComplaints.com](https://www.carcomplaints.com/) | US | yüksek | 97 | NHTSA şikâyetlerini ve dava haberlerini model yılı bazında derler. Yalnızca ABD pazarındaki araçları kapsar. |
| [Fiches-Auto.fr](https://www.fiches-auto.fr/) | FR | orta | 64 | Sürücü yorumlarından derlenen arıza ve güvenilirlik sayfaları. |
| [CarChecker.pro](https://www.carchecker.pro/) | Global | düşük | 25 | Genel amaçlı model raporları; iddialar zayıf kaynaklıdır. |
| [Autoscore](https://autoscore.pro/) | Global | düşük | 10 | Motor kodu bazında arıza listesi ve kaba kilometre tahmini veren derleme site; kaynağı belirtilmiyor, yalnızca destekleyici olarak kullanıldı. |
| [Car-Recalls.eu](https://car-recalls.eu/) | Global | düşük | 9 | Avrupa geri çağırma ve Safety Gate (Rapex) uyarılarını araç bazında derleyen site; resmî veritabanıyla karşılaştırılmadı. |
| [Consumer Reports](https://www.consumerreports.org/) | US | yüksek | 8 | Sahip anketlerine dayalı güvenilirlik verisi ve kampanya haberleri. |
| [AustralianCar.Reviews](https://australiancar.reviews/) | AU | orta | 7 | Model bazında geri çağırma ve arıza listeleri. |
| [TrueDelta](https://www.truedelta.com/) | US | orta | 5 | Araç sahiplerinden toplanan arıza kayıtlarına dayanan ABD güvenilirlik anketi sitesi. |
| [au7o](https://au7o.io/) | Global | düşük | 4 | Arıza kodu ve bilinen sorun derlemesi. |
| [EV Database](https://ev-database.org) | NL | orta | 3 | Elektrikli araçların teknik verilerini ve hava koşuluna göre gerçek menzil tahminlerini derleyen bağımsız veri tabanı. |
| [Which?](https://www.which.co.uk) | UK | yüksek | 2 | İngiltere'nin bağımsız tüketici örgütü; araç güvenilirlik anketleri ve tüketici haberleri yayımlar. |
| [Altroconsumo – Bacheca dei reclami](https://www.altroconsumo.it/) | IT | orta | 1 | İtalya'nın en büyük tüketici derneğinin kullanıcı şikâyet panosu. |
| [BNNVARA Kassa](https://www.bnnvara.nl/kassa) | NL | orta | 1 | Hollanda kamu yayıncısının tüketici programı Kassa'nın okur soru-şikâyet platformu. |
| [Hellopeter](https://www.hellopeter.com) | ZA | orta | 1 | Güney Afrika'nın tüketici şikâyet ve değerlendirme platformu. |
| [RepairPal](https://repairpal.com/) | US | orta | 1 | Arıza belirtisi ve onarım maliyeti derlemesi. |
| [Tessie Stats](https://stats.tessie.com/) | US | orta | 1 | Tesla araç takip uygulaması Tessie'nin araçlardan toplanan uyarı kodlarını ve görülme sıklığını listeleyen veritabanı. |

### Editör yazıları ve haberler

| Site | Ülke | Güvenilirlik | Kullanıldığı sorun sayısı | Not |
| --- | --- | --- | ---: | --- |
| [Parkers](https://www.parkers.co.uk/) | UK | orta | 36 | İkinci el alım rehberleri ve haberler. |
| [L'argus](https://www.largus.fr/) | FR | yüksek | 33 | Fransız otomotiv yayını. Güvenilirlik yazıları, tekrarlayan arıza listeleri ve geri çağırma haberleri. |
| [What Car?](https://www.whatcar.com) | UK | yüksek | 18 | İngiltere'nin köklü otomobil test, satın alma rehberi ve güvenilirlik anketi yayını. |
| [auto motor und sport](https://www.auto-motor-und-sport.de/) | DE | yüksek | 18 | Alman otomotiv dergisi; geri çağırma haberlerinde KBA (Federal Motorlu Taşıtlar Dairesi) bildirimlerine dayanır. |
| [CarVerif](https://carverif.fr/) | FR | orta | 16 | Fransızca güvenilirlik incelemeleri (motor ve nesil bazında puan ve bilinen sorunlar). Editoryal derleme; tek tek vaka anlatımı değil. |
| [Auto Express](https://www.autoexpress.co.uk) | GB | yüksek | 12 | İngiltere'nin köklü haftalık otomobil dergisinin sitesi. |
| [AUTO BILD](https://www.autobild.de/) | DE | yüksek | 11 | Alman otomotiv yayını. Şikâyet sayıları ve üretici açıklamaları. |
| [InsideEVs](https://insideevs.com/) | US | orta | 11 | Elektrikli araç haberleri; geri çağırma ve yaygın arıza özetleri. |
| [Gebrauchtwagenberater](https://gebrauchtwagenberater.de/) | DE | düşük | 9 | Almanca ikinci el rehberi (Astra K). Resmî bir Opel belgesi değil. |
| [Caradisiac](https://www.caradisiac.com/) | FR | orta | 8 | Fransız otomotiv yayını. Güvenilirlik dosyaları ve forum bölümü var. |
| [electrive.com](https://www.electrive.com/) | DE | orta | 8 | Elektrikli araç ve şarj haberleri; Avrupa geri çağırmaları ve KBA kayıtlarına atıflar. |
| [Auto Świat](https://www.auto-swiat.pl) | PL | yüksek | 7 | Polonya'nın en büyük otomobil dergisinin (Auto Bild grubu) sitesi. |
| [CarsGuide](https://www.carsguide.com.au/) | AU | orta | 7 | Avustralya'nın köklü otomobil haber ve ikinci el inceleme sitesi. |
| [Torque News](https://www.torquenews.com/) | US | orta | 7 | ABD merkezli otomotiv haber sitesi; sahip deneyimlerini ve marka haberlerini yayımlıyor. |
| [AutoCentrum.pl](https://www.autocentrum.pl) | PL | orta | 6 | Polonya'nın kullanıcı yorumları ve motor ansiklopedisi yayımlayan otomobil portalı. |
| [CarExpert](https://www.carexpert.com.au) | AU | orta | 6 | Avustralya'nın büyük otomotiv haber ve inceleme sitesi. |
| [alVolante](https://www.alvolante.it) | IT | orta | 6 | İtalya'nın köklü otomobil dergisinin sitesi; yol testleri, kullanıcı görüşleri ve ikinci el rehberleri yayınlıyor. |
| [CompleteCar.ie](https://www.completecar.ie/) | IE | düşük | 5 | İrlanda merkezli araç sitesi; okur sorularına yanıt veriyor. |
| [The Autopian](https://www.theautopian.com/) | US | orta | 5 | Eski Jalopnik yazarlarının kurduğu ABD otomobil haber ve yorum sitesi. |
| [TorqueCars](https://www.torquecars.com/) | GB | orta | 5 | İngiliz otomobil modifiye ve teknik rehber sitesi; motor bazlı yaygın arıza rehberleri yayımlıyor. |
| [WardsAuto](https://www.wardsauto.com/) | US | orta | 5 | ABD otomotiv sektörü haber ve analiz yayını; üretici kampanyalarını aktarır. |
| [Autocar](https://www.autocar.co.uk) | UK | yüksek | 4 | 1895'ten beri yayımlanan İngiliz otomobil dergisi; yol testleri ve uzun dönem testleri yapar. |
| [Cars.com](https://www.cars.com) | US | orta | 4 | ABD'nin büyük otomobil ilan ve haber sitesi; geri çağırma duyurularını özetleyen editoryal yazılar yayımlıyor. |
| [FDM (Forenede Danske Motorejere)](https://fdm.dk/) | DK | yüksek | 4 | Danimarka'nın en büyük otomobil sahipleri kulübünün haber ve tüketici sitesi. |
| [The Connexion](https://www.connexionfrance.com/) | FR | orta | 4 | Fransa haberleri (İngilizce). UFC-Que Choisir'in 1.2 TCe yağ tüketimi uyarısını aktarıyor. |
| [BMWBLOG](https://www.bmwblog.com/) | US | orta | 3 | BMW ve Mini odaklı, uzun süredir yayında olan bağımsız otomotiv haber ve inceleme sitesi. |
| [Kolesa.ru](https://www.kolesa.ru/) | RU | orta | 3 | Rusya'nın köklü otomobil dergisi sitesi; ayrıntılı ikinci el model incelemeleri yayımlıyor. |
| [Otomoto News](https://www.otomoto.pl/news) | PL | orta | 3 | Polonya'nın en büyük ikinci el araç ilan sitesinin editoryal haber bölümü. |
| [Prestige & Performance Car](https://prestigeandperformancecar.com/) | UK | orta | 3 | İngiliz prestij ve performans otomobili dergisinin sitesi; ikinci el satın alma rehberleri yayımlıyor. |
| [Toyota-Club.net](https://toyota-club.net/) | RU | orta | 3 | Toyota motorları ve sistemleri hakkında servis bültenlerine dayalı ayrıntılı teknik SSS ve makaleler yayımlayan bağımsız Toyota meraklıları sitesi. |
| [T—Ж (Тинькофф Журнал)](https://t-j.ru) | RU | orta | 3 | Rus finans ve tüketici dergisi; araç rehberlerinde sahip ve okur deneyimlerini derliyor. |
| [Vehicle Service Pros](https://www.vehicleservicepros.com/) | US | orta | 3 | Servis atölyelerine yönelik, üretici teknik servis bültenlerini yayımlayan ABD otomotiv servis sektörü yayını. |
| [autohaus.de](https://www.autohaus.de/) | DE | orta | 3 | Alman otomotiv ticareti yayını; geri çağırma haberlerinde KBA referans numaralarını aktarır. |
| [ADAC Autotest](https://www.adac.de/) | DE | yüksek | 2 | Almanya'nın en büyük otomobil kulübünün bağımsız ölçümlü araç testleri. |
| [AutoTrader.ca Editorial](https://www.autotrader.ca/) | CA | orta | 2 | Kanada'nın büyük ilan sitesinin editoryal bölümü; ikinci el araç incelemeleri yayımlıyor. |
| [CarGuide.PH](https://www.carguide.ph/) | PH | orta | 2 | Filipinler otomotiv haberleri. BMW geri çağırma duyurusu. |
| [Classics World](https://classicsworld.co.uk/) | GB | orta | 2 | İngiliz klasik ve modern klasik otomobil dergisinin sitesi; model alım rehberleri yayımlar. |
| [GoAuto](https://www.goauto.com.au/) | AU | orta | 2 | Avustralya otomotiv sektörü haber sitesi; geri çağırma ve model haberleri yayımlıyor. |
| [Idéal Investisseur](https://www.ideal-investisseur.fr/) | FR | orta | 2 | Fransız ekonomi haber sitesi; şirketlere ait geri çağırma haberleri. |
| [Motorpasión](https://www.motorpasion.com) | ES | orta | 2 | İspanya'nın köklü otomotiv haber ve inceleme sitelerinden biri. |
| [New Auto Post](https://newautopost.co.kr) | KR | düşük | 2 | Güney Kore otomobil haberleri, sahip anlatılarını derliyor. |
| [Newsis](https://www.newsis.com) | KR | yüksek | 2 | Güney Kore haber ajansı. |
| [Stuttgarter Zeitung](https://www.stuttgarter-zeitung.de) | DE | orta | 2 | Mercedes'in merkezi Stuttgart'ta yayımlanan köklü bölgesel günlük gazete. |
| [Telex](https://telex.hu) | HU | orta | 2 | Macaristan'ın büyük bağımsız haber sitesi; otomobil vakaları teknoloji bölümünde yayımlanıyor. |
| [The Drive Korea](https://thedrive.co.kr) | KR | orta | 2 | Güney Kore otomobil haber sitesi. |
| [Unsealed 4X4](https://unsealed4x4.com.au/) | AU | orta | 2 | Avustralya'nın arazi aracı dergisi ve sitesi. |
| [Vi Bilägare](https://www.vibilagare.se/) | SE | yüksek | 2 | İsveç otomobil dergisi; geri çağırma haberleri. |
| [Wheels Australia (PressReader üzerinden)](https://www.pressreader.com) | AU | orta | 2 | Avustralya'nın köklü otomobil dergisi Wheels'in PressReader'daki dijital sayısı. |
| [Za Rulem (Za Rulyom)](https://www.zr.ru/) | RU | yüksek | 2 | Rusya'nın köklü otomobil dergisi ve sitesi. |
| [Zecar](https://zecar.com/) | AU | orta | 2 | Avustralya merkezli elektrikli araç rehberi; Atto 3 sahiplerinin bildirdiği sorunları ve çözümlerini derliyor. |
| [autoevolution](https://www.autoevolution.com/) | RO | orta | 2 | Romanya merkezli, İngilizce yayın yapan otomotiv haber ve inceleme sitesi; bu yazı sahip videoları ve BriSkoda forumunu derliyor. |
| [heise online / heise Autos](https://www.heise.de) | DE | yüksek | 2 | Köklü Alman teknoloji yayıncısı heise'nin otomobil test ve haber bölümü. |
| [kfz-betrieb (Vogel Communications)](https://www.kfz-betrieb.vogel.de/) | DE | yüksek | 2 | Alman otomotiv servis ve bayi sektörüne yönelik köklü ticari yayın. |
| [paultan.org](https://paultan.org/) | MY | orta | 2 | Malezya'nın köklü otomotiv haber ve inceleme sitesi. |
| [AUTODOC (İngiltere)](https://www.autodoc.co.uk/) | GB | orta | 1 | Yedek parça satıcısının model bazlı bilinen sorun ve bakım rehberleri. Editoryal derleme; tek tek vaka anlatımı değil, satıcı olduğu için tek başına yeterli sayılmaz. |
| [AutoGids](https://www.autogids.be/) | BE | yüksek | 1 | Belçika otomobil dergisi; elektrikli araçların gerçek menzilini kendi testinde ölçüyor. |
| [AutoGuide](https://www.autoguide.com) | US | orta | 1 | ABD merkezli otomotiv haber ve inceleme sitesi. |
| [AutoTrader New Zealand](https://autotrader.co.nz) | NZ | orta | 1 | Yeni Zelanda'nın ilan ve otomobil inceleme sitesi; editoryal uzun yol testleri yayımlıyor. |
| [Autocar India](https://www.autocarindia.com) | IN | yüksek | 1 | Hindistan'ın köklü otomobil dergisi Autocar India'nın sitesi. |
| [Autofácil](https://www.autofacil.es/) | ES | orta | 1 | İspanyol otomobil dergisi. |
| [Autotechnician](https://autotechnician.co.uk/) | GB | orta | 1 | Bağımsız tamirhanelere yönelik İngiliz teknik otomotiv dergisi. |
| [BMW Group Basın](https://www.press.bmwgroup.com/) | Global | yüksek | 1 | Üretici basın duyuruları (geri çağırma ve teknik kampanyalar); kampanyanın varlığı için güvenilir, arıza yaygınlığı kanıtı değildir. |
| [BMW Tuning](https://bmwtuning.co/) | US | düşük | 1 | BMW motorlarına ait sorun ve modifiye yazıları. |
| [CAA-Québec](https://www.caaquebec.com) | CA | yüksek | 1 | Québec otomobil kulübü; bağımsız yol testleri ve araç tavsiyeleri yayımlıyor. |
| [CAR Magazine](https://www.carmagazine.co.uk) | UK | yüksek | 1 | İngiliz otomobil dergisi, yol testleri. |
| [Car Throttle](https://www.carthrottle.com) | UK | orta | 1 | İngiltere merkezli otomobil haber ve inceleme sitesi. |
| [Car Tips Daily](https://cartipsdaily.com/) | US | düşük | 1 | Genel otomobil bilgi yazıları. |
| [Carbuyer](https://www.carbuyer.co.uk/) | GB | orta | 1 | İngiliz otomobil inceleme sitesi (Autovia grubu); sahip yorumları da yayımlar. |
| [Carscoops](https://www.carscoops.com) | US | orta | 1 | Geniş okur kitlesine sahip, geri çağırma ve sektör haberleri yayınlayan ABD merkezli otomotiv haber sitesi. |
| [Carwow España](https://www.carwow.es) | ES | orta | 1 | Otomobil karşılaştırma ve satış platformu Carwow'un İspanyolca haber bölümü. |
| [Clubic](https://www.clubic.com) | FR | orta | 1 | Fransız teknoloji ve tüketici haber sitesi. |
| [Drive (eski CarAdvice)](https://www.drive.com.au/) | AU | yüksek | 1 | Avustralya'nın köklü otomobil haber ve test sitesi. |
| [Driven Car Guide](https://www.drivencarguide.co.nz) | NZ | orta | 1 | Yeni Zelanda otomobil test sitesi. |
| [Electrek](https://electrek.co) | US | orta | 1 | Elektrikli araç ve temiz enerji odaklı ABD haber sitesi. |
| [Express & Star](https://www.expressandstar.com) | UK | orta | 1 | Birleşik Krallık bölgesel gazetesi; otomotiv bölümünde PA Media (PA Motoring) içerikleri yayımlıyor. |
| [GIGA](https://www.giga.de/) | DE | orta | 1 | Almanya'nın teknoloji ve tüketici haber sitesi; otomobil geri çağırmalarını KBA kaynaklı haberleştiriyor. |
| [Garage Dreams](https://garagedreams.net) | GB | orta | 1 | Performans ve klasik otomobiller için ayrıntılı ikinci el alım rehberleri yayımlayan İngiliz site. |
| [Garage Wire](https://garagewire.co.uk) | GB | orta | 1 | İngiltere'de bağımsız servisler için yayımlanan otomotiv sektör/teknik dergisi. |
| [Green Car Guide](https://www.greencarguide.co.uk) | UK | orta | 1 | Elektrikli ve düşük salımlı araç testleri. |
| [Jalopnik](https://www.jalopnik.com) | US | orta | 1 | ABD'nin köklü otomobil haber ve yorum sitesi. |
| [Kelley Blue Book](https://www.kbb.com/) | US | yüksek | 1 | ABD'nin köklü araç fiyat rehberi ve otomotiv haber sitesi. |
| [MBpassion](https://mbpassion.de) | DE | orta | 1 | Mercedes-Benz odaklı bağımsız Alman haber ve blog sitesi. |
| [Malay Mail](https://www.malaymail.com/) | MY | orta | 1 | Malezya haber sitesi; Passat 2.0 TDI yağ pompası geri çağırma haberi. |
| [Mobilsiden](https://mobilsiden.dk/) | DK | orta | 1 | Danimarka teknoloji ve elektrikli araç haberleri, muayene verilerini derliyor. |
| [NBC 6 South Florida (NBC Miami)](https://www.nbcmiami.com) | US | orta | 1 | NBC'nin Miami yerel haber kanalının sitesi. |
| [Not a Tesla App](https://www.notateslaapp.com/) | US | orta | 1 | Tesla haberleri ve yazılım güncellemelerini izleyen bağımsız site. |
| [Professional Motor Mechanic (PMM Online)](https://pmmonline.co.uk/) | UK | orta | 1 | İngiltere'de bağımsız tamircilere yönelik teknik otomotiv dergisi. |
| [RAC Drive](https://www.rac.co.uk/drive/) | GB | yüksek | 1 | İngiliz yol yardım kuruluşu RAC'ın otomobil inceleme ve tavsiye bölümü. |
| [Recharged](https://recharged.com/) | US | düşük | 1 | Elektrikli araç ikinci el alım rehberleri ve model yazıları. |
| [Spider's Web Autoblog](https://autoblog.spidersweb.pl) | PL | orta | 1 | Polonya'nın büyük teknoloji portalı Spider's Web'in otomobil bölümü. |
| [Stellantis Medya](https://www.media.stellantis.com/) | Global | yüksek | 1 | Üretici basın bültenleri (Türkiye bölümü dahil); batarya, güç ve menzil gibi teknik veriler için güvenilir, arıza kanıtı değildir. |
| [TCS Auto-Test](https://www.tcs.ch/) | CH | yüksek | 1 | İsviçre Touring Club'ın ölçümlü bağımsız araç test raporları. |
| [Testcoches](https://testcoches.es/) | ES | orta | 1 | İspanyol otomobil haber sitesi; model bazlı arıza ve geri çağırma haberleri. |
| [The Drive](https://www.thedrive.com) | US | orta | 1 | ABD merkezli otomobil haber ve inceleme sitesi. |
| [The Irish Times (Motors)](https://www.irishtimes.com/) | IE | yüksek | 1 | İrlanda'nın köklü gazetesi; otomobil bölümünde ikinci el alım rehberleri yayımlar. |
| [WheelStreet](https://www.wheelstreet.lt/) | LT | düşük | 1 | Litvanyaca ikinci el rehberi (Passat B6). |
| [ZigWheels Philippines](https://www.zigwheels.ph) | PH | orta | 1 | Filipinler merkezli otomobil haber sitesi; burada Avustralya geri çağırmasını aktarıyor. |
| [carsales editorial](https://www.carsales.com.au/) | AU | orta | 1 | Avustralya'nın büyük ilan sitesinin editoryal haber bölümü. |
| [unixnerd.co.uk](https://unixnerd.co.uk) | GB | düşük | 1 | BMW motorlarını anlatan kişisel teknik bilgi sitesi. |
| [Autónavigátor](https://www.autonavigator.hu/) | HU | orta | yalnızca rapor | Macarca yayın. 1.5 dCi için motor yenileyici görüşü içeren yazı (K9K biyel yatağı). |

### Parça ve atölye rehberleri

| Site | Ülke | Güvenilirlik | Kullanıldığı sorun sayısı | Not |
| --- | --- | --- | ---: | --- |
| [FCP Euro](https://www.fcpeuro.com/blog) | US | orta | 8 | Parça satıcısının adım adım onarım rehberleri. Ticari çıkarı olan bir kaynak. |
| [AutoPartsPro](https://www.autopartspro.co.uk/) | UK | düşük | 5 | Parça satıcısının genel arıza yazıları (SEO ağırlıklı); tek başına yeterli sayılmaz. |
| [HELLA TechWorld](https://www.hella.com/techworld/) | Global | orta | 4 | Parça üreticisinin atölye teknik bültenleri. Üretici (Opel/BMW) belgesi değil. |
| [Foreign Automotive](https://foreignautomotive.ca/) | CA | düşük | 3 | Kanada'da BMW atölyesi; blog yazıları pazarlama dilindedir. |
| [GoParts](https://www.go-parts.com/) | US | düşük | 3 | Parça satıcısı; OBD kodu ve parça rehberleri ticari amaçlıdır. |
| [Haynes](https://uk.haynes.com) | GB | orta | 3 | Onarım kılavuzlarıyla bilinen İngiliz yayıncının model bazlı yaygın sorun yazıları. |
| [WhoCanFixMyCar](https://www.whocanfixmycar.com) | GB | orta | 3 | İngiltere'de servis fiyat karşılaştırma platformu; atölye verisine dayalı model arıza rehberleri yayınlıyor. |
| [ALLTRANZ (Teknic bültenleri)](https://alltranzau.s08.system7.co.nz/) | AU | orta | 2 | Avustralya/Yeni Zelanda merkezli otomatik şanzıman parça tedarikçisinin teknik bülten sayfası (system7.co.nz barındırması). |
| [BimmerWorld](https://www.bimmerworld.com/) | US | düşük | 2 | Parça satıcısı. Ürün sayfalarındaki arıza anlatımları ticari amaçlı. |
| [EV Clinic](https://evclinic.eu/) | HR | orta | 2 | Hırvatistan merkezli, elektrikli araç batarya ve güç elektroniği onarımı yapan bağımsız atölyenin teknik blogu. |
| [Mercedes Medic](https://www.mercedesmedic.com/) | US | düşük | 2 | Mercedes şanzıman onarım atölyesi blogu. |
| [Service4Service](https://www.service4service.co.uk/) | UK | düşük | 2 | Şanzıman onarım atölyesi; Dualogic arızalarını anlatıyor. |
| [Autodata](https://www.autodata-group.com) | UK | yüksek | 1 | Bağımsız servislere teknik veri ve arıza vakası yayınlayan köklü otomotiv teknik bilgi sağlayıcısı. |
| [Dash Tech Services](https://dashtechservices.co.uk/) | GB | düşük | 1 | Gösterge paneli onarımı yapan İngiliz atölye; kendi hizmetini tanıtan sayfa. |
| [Euro Premium Parts](https://europremiumparts.com/) | US | düşük | 1 | Parça satıcısının motor rehberleri; ticari kaynak. |
| [EuroWerke](https://eurowerke.com.au) | AU | düşük | 1 | Sidney Castle Hill'de bağımsız BMW servis ve performans atölyesi. |
| [LIQUI MOLY](https://www.liqui-moly.com/) | DE | orta | 1 | Alman motor yağı ve katkı üreticisi; üretici yağ normlarına dair teknik bilgi belgeleri yayımlıyor. |
| [LR Direct](https://www.lrdirect.com) | GB | düşük | 1 | Land Rover parçaları satan İngiliz firmanın teknik rehberleri. |
| [TechTips.ie (AUTOBIZ)](https://www.techtips.ie/) | IE | orta | 1 | İrlanda otomotiv ticaret dergisi AUTOBIZ'in parça üreticileriyle hazırladığı atölye teknik ipuçları arşivi. |
| [The Jam Journal (jamescooke.me.uk)](https://www.jamescooke.me.uk) | GB | orta | 1 | Birleşik Krallık'ta çalışan bir oto teknisyeninin atölye vakalarını anlattığı kişisel blog. |
| [Webasto](https://www.webasto.com) | DE | yüksek | 1 | Araç ısıtıcısı üreticisinin ürün sayfası. |

## Denenmeye değer ek kaynaklar

Bu çalışmada kullanılmadı ve erişilip doğrulanmadı. İleride eklenebilecek kaynak türleri:

- **KBA (Almanya Federal Motorlu Taşıtlar Dairesi) geri çağırma listesi**: Avrupa'daki resmî geri çağırmalar.
- **ADAC arıza istatistikleri**: Marka ve model bazında yolda kalma verisi (Almanya).
- **TÜV Report**: Alman muayene sonuçlarına dayalı arıza oranları.
- **Which? ve What Car? güvenilirlik anketleri**: Birleşik Krallık'ta sahip anketleri.
- **Fabrika servis bültenleri (TSB) ve VIN ile kampanya sorgusu**: Markanın yetkili servisinden veya NHTSA sayfasından alınabilir.
