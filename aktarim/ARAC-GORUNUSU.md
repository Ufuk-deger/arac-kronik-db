# Videolardaki araç görünüşü: karar ve kalınan yer (23.12.2026)

Kullanıcı şimdiki araç gövdelerini beğenmedi ("hiç benzemiyor"). Örnek olarak bir Dacia Duster 3B model görüntüsü gönderdi ve kullanım hakkı sıfırlanınca o örnekteki gibi ilerlenmesini istedi.

**Hedef görünüş (örnekten):**
- Gerçek oranlı, panel panel modellenmiş gövde. Yuvarlak oyuncak kalıbı olmayacak.
- Camlar saydam; içeride koltuk, direksiyon ve gösterge paneli görünecek.
- Far, ızgara, tavan rayı, ayna, jant ve tampon koruması boyanmış değil, gerçek parça olacak.
- Temiz mat-parlak boya, yumuşak stüdyo ışığı, yerde yumuşak gölge.

**Yol:**
- Önce açık lisanslı hazır 3B model (glb/blend) aranacak ya da kullanıcı dosya yükleyecek. Her modelin lisansı tek tek kontrol edilecek. Gönderilen örnek görüntüdeki modelin lisansı kontrol edilmedi.
- Hazır modeli olmayan araç aynı düzeyde, parça parça modellenecek.
- 8 araç: Togg T10X, Qashqai J11, Focus 3, Corsa D, Tiguan 2, Duster 2, ë-C3, BMW F10.
- Kalan 7 video, yeni araç görünüşü onaylanmadan çizilmeyecek.

**Hazır olanlar:** sorun metinleri, onaylı sesler ve motor/elektrik sahneleri. Bunlar değişmiyor.

**Yarım deneme (silindi, e467b4d içinde):** `govde-deneme.patch` gerçek ölçülü gövde, yeni jantlar ve kabartmalı far/ızgara denemesidir; yalnız Qashqai'yi çizer, ana koda alınmadı. Kullanıcı bu yolu onaylamadı; jantlar işe yarayabilir.

## Güncelleme: ë-C3 gerçek model olarak kuruldu

Kullanıcı "Duster'la değil ë-C3'ü yap" dedi. Blender (`bpy` paketi) kurulabildiği için araç orada, 139 ayrı parça halinde modellendi: `scripts/arac/`, kullanım README'de "Gerçek 3B araç modeli".
Yandan çizim gerçek fotoğrafın üstüne bindirilip oranlar ölçüldü. Kullanıcıya görüntü gönderildi, onayı bekleniyor.
Eski deneme (`govde-deneme.patch`) silindi; yüzey üreticisi `scripts/arac/yuzey.py` içinde yaşıyor. Gerekirse git geçmişinde e467b4d commit'indedir.

## Güncelleme: ë-C3 onaylandı, iç parçalar ve film

Kullanıcı "Evet, ec3 videosunu bu modelle çiz" dedi. Eski iç parça animasyonlarını da amatör buldu ("Ic parca animasyonlari cok amator yine").
Bu yüzden motor, şarj, vites seçici ve akü sahneleri de Blender'da baştan modellendi; videonun bütün 3B görüntüsü artık oradan geliyor (`ec3ic.py`, `ec3film.py`, `film.py`).

Sıradaki: ë-C3 filminin tam boy çizimi, sonra öbür 7 araç aynı yolla (gövde ve iç parçalar; her birinin kareleri önce kullanıcıya gösterilir).

## Güncelleme: ë-C3 yerine ë-C3 Aircross

Kullanıcı "E c3 u ec3 aircross yap" dedi ve sonra yalnız bu videonun bitirilmesini istedi ("digerlerini durdur"). Öbür 7 aracın Blender'a taşınması durduruldu, kullanıcı istemeden sürdürülmez.
Video üç sorunlu: şarj soketi arızasını Aircross için yalnız bir kaynak anlatıyor (ikinci kaynak tahrik arızasından söz ediyor, web aramasında da başka kaynak çıkmadı), bu yüzden alınmadı.
Modeller, onaylı sesler ve film kareleri makineye bağlıdır; makine değişince silinir. Kod yazıldıkça commit edilmeli.

## Güncelleme: Togg T10X

Kullanıcı iki görünüşlü bir T10X resmi gönderip "Togg t10x videosunu hazirla bu resimleri kullan" dedi (24 Aralık 2026). Resmin kendisi döndürülemediği ve parçalarına ayrılamadığı için hatları örnek alındı, resim videoda kullanılmadı.
Metin ve sorunlar kadro.json'daki hazır hâliyle kaldı. Kalan araçlar (Duster, Qashqai, Tiguan, Focus 3, Corsa D, F10) kullanıcı istemeden başlatılmaz.
