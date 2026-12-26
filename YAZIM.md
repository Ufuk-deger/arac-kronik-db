# Yazım kılavuzu: sorun adı ve belirtiler

Sitede ve uygulamada yalnızca **sorun adı** ve **belirtiler** okunur. Okuyan kişi araç bakan biri; karşısında işini bilen, lafı dolandırmayan bir usta varmış gibi okumalı. Kaynakların dili, kaynakların kendisi ve uzun açıklamalar (`detay`) yayına girmez.

## Sorun adı

- Tek konu: hangi parça ve ne oluyor. "Turbodan cızırtı sesi", "Bagaja su girmesi", "Klima soğutmuyor".
- Kısa: 60 karakteri geçmesin. Ayrıntı belirtilere gider.
- Parantez yalnızca parça kodu ya da sürüm için: "Turbo wastegate sesi (1.0 TCe)". Başka açıklama parantezle eklenmez.
- "/" yerine "ya da" yazılır.
- Göstergedeki uyarı yazıları tırnak içinde, aynen yazılır: 'Vites kutusunu kontrol ettirin'.

## Belirtiler

- Sürücünün gördüğü, duyduğu ve hissettiği anlatılır: hangi durumda (soğukta, kalkışta, yokuşta), ne olur (ses, titreme, uyarı lambası).
- Bir-üç kısa cümle. Geniş zaman: "Gaza basınca uğultu gelir", "Uyarı lambası yanar". Her cümle tam cümledir.
- Kilometre ve sürüm bilgisi korunur: "Genelde 70.000 km'den sonra başlar", "Yalnızca otomatik şanzımanlı sürümlerde görülür".
- Gerekiyorsa son cümle sonucu söyler: "İlerlerse motor zarar görür", "Çoğu zaman yazılım güncellemesiyle düzelir".

## Yazılmayanlar

- Kaynak ve şikâyet dili: "sahipler bildiriyor", "vakalar", "şikâyetlerin çoğu", "garanti kapsamı dar", "servis reddediyor". Bu bilgi veritabanındaki `detay` alanında kalır.
- Noktalı virgülle dizilmiş isim yığınları ("titreme, ısınması; motor takozu; yağ eksilmesi").
- "-ması / -mesi" ile biten kopuk ifadeler ("camın kapı içine düşmesi"): bunun yerine "Cam kapının içine düşer".
- Kaynakta olmayan bilgi: belirti, kilometre ya da neden uydurulmaz. Kaynak belirti vermiyorsa en sade haliyle "… arızalanabiliyor" yazılır.
- Başka bir sitenin cümlesi aynen ya da kelime sırası değiştirilerek alınmaz; her metin baştan kendi cümlemizle yazılır.

## Video metinleri

`data/video/kisa_metinler.json` içindeki kısa metinler de aynı dille yazılır. Ek kurallar:

- Önce motora özel sorunlar anlatılır (termostat, su pompası, zincir, yağ kaçağı); şanzıman en çok bir sorun, iç trim ancak yer kalırsa. Ayrıntı: README, "Video kuralları".
- Kesin ve abartılı söz yok: "hiç", "kesin", "her araçta" yazılmaz. Kaynakta kilometre varsa yazılır, yoksa uydurulmaz.
- Listede arıza olmayan bir madde varsa (ör. donanım bilgisi) başlık ve açıklamada "sorun" yerine "konu" yazılır (`tek.json`: `"sozcuk": "konu"`).
- Kancada ve kapanışta "dur" denmez; açıklamada en çok 5 etiket olur.
