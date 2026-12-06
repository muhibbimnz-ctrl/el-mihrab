# A1 Ünite 12 — Pazarda (fiyat sorma: چند است؟ · yüzlük sayılar · تومان/ریال · لطفاً)
# Çalıştır: python3 tools/farsca/a1_12.py  →  data/farsca-ders/a1-12.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-12",
"giris": {"baslik": "Pazarda Alışveriş", "cumleler": [
 ["این چند است؟", "In čand ast?", "Bu kaç para?"],
 ["قیمت این کیف چند تومان است؟", "Qeymat-e in kif čand tumân ast?", "Bu çantanın fiyatı kaç toman?"],
 ["لطفاً یک کیلو سیب بدهید.", "Lotfan yek kilu sib bedehid.", "Lütfen bir kilo elma verin."],
 ["این خیلی گران است.", "In ḫeyli gerân ast.", "Bu çok pahalı."],
 ["پنجاه تومان بیشتر نیست؟", "Panjâh tumân bištar nist?", "Elli tomandan fazla değil mi?"],
 ["بفرمایید، رسید شما.", "Befarmâyid, rasid-e šomâ.", "Buyurun, fişiniz."]]},
"gramer": {
 "baslik": "Fiyat Sorma ve Yüzlük Sayılar",
 "aciklama": "Fiyat sormak için <span class='fa'>چند است؟</span> kullanılır: <span class='fa'>این چند است؟</span> = Bu kaç para? Parayı belirtmek için sayı önce gelir: <span class='fa'>صد تومان</span> = 100 toman.<br><br>Para birimi: <span class='fa'>تومان</span> günlük konuşmada, <span class='fa'>ریال</span> resmî metinlerde kullanılır; 1 تومان = 10 ریال. Kibar istek için cümle başına veya sonuna <span class='fa'>لطفاً</span> eklenir.",
 "tablolar": [
  {"baslik": "Yüzlük sayılar", "satirlar": [
   ["Sayı", "Farsça", "Okunuş", "Türkçe"],
   ["100", "صد", "sad", "yüz"],
   ["200", "دویست", "devist", "iki yüz"],
   ["300", "سیصد", "sisad", "üç yüz"],
   ["500", "پانصد", "pânsad", "beş yüz"],
   ["1000", "هزار", "hezâr", "bin"],
   ["2000", "دو هزار", "do hezâr", "iki bin"]]}
 ],
 "kartlar": [
  ["این چند است؟", "bu kaç para?", "این چند است؟"],
  ["صد تومان", "100 toman", "صد تومان"],
  ["لطفاً", "lütfen", "لطفاً"],
  ["خیلی گران است", "çok pahalı", "خیلی گران است"],
  ["ارزان است", "ucuz", "ارزان است"],
  ["رسید لطفاً", "fiş lütfen", "رسید لطفاً"]],
 "notlar": [
  "<b>Fiyat yanıtı:</b> Cevapta <span class='fa'>است</span> kullanılır: <span class='fa'>صد تومان است</span>. Konuşmada kısaca yalnızca sayı da söylenebilir.",
  "<b>Pazarlık:</b> <span class='fa'>کمی کم کن</span> = biraz indir. <span class='fa'>تخفیف دارد؟</span> = indirimi var mı?"],
 "ornekler": [
  ["این کیسه چند است؟", "In kise čand ast?", "Bu poşet kaç para?"],
  ["یک کیلو گوجه صد و پنجاه تومان است.", "Yek kilu gujé sad va panjâh tumân ast.", "Bir kilo domates yüz elli toman."],
  ["لطفاً کمی کم کن.", "Lotfan kami kam kon.", "Lütfen biraz indir."],
  ["تخفیف دارد؟", "Taḫfif dârad?", "İndirimi var mı?"],
  ["این ترازو درست است.", "In tarâzu dorost ast.", "Bu terazi doğru."],
  ["دو هزار ریال بدهید.", "Do hezâr riâl bedehid.", "İki bin rial verin."],
  ["فروشنده پول نقد می‌خواهد.", "Furuşande pul-e naqd mi~ḫâhad.", "Satıcı nakit para istiyor."],
  ["این جنس خیلی ارزان است.", "In jens ḫeyli arzân ast.", "Bu ürün çok ucuz."],
  ["صندوق کجاست؟", "Sandoq kojâst?", "Kasa nerede?"],
  ["مشتری‌ها در صف هستند.", "Mošteri-hâ dar saf hastand.", "Müşteriler sırada."]]},
 "bosluk": [
  {"s": "این ___ است؟", "c": ["چند", "کجا", "کی"], "d": 0, "tr": "Bu kaç para?"},
  {"s": "لطفاً یک کیلو سیب ___.", "c": ["بدهید", "خرید", "ترازو"], "d": 0, "tr": "Lütfen bir kilo elma verin."},
  {"s": "این خیلی ___ است.", "c": ["گران", "رسید", "کیسه"], "d": 0, "tr": "Bu çok pahalı."},
  {"s": "صد ___ است.", "c": ["تومان", "هزار", "صندوق"], "d": 0, "tr": "100 toman."},
  {"s": "فروشنده ___ می‌خواهد.", "c": ["پول نقد", "مشتری", "صف"], "d": 0, "tr": "Satıcı nakit istiyor."},
  {"s": "این جنس ___ است.", "c": ["ارزان", "صندوق", "ترازو"], "d": 0, "tr": "Bu ürün ucuz."}],
 "secim": [
  {"c": ["این چند است؟", "این کجا است؟"], "d": 0, "neden": "Fiyat sorusu چند ile"},
  {"c": ["سیصد تومان.", "سه صد تومان."], "d": 0, "neden": "Yüzlük sayılar tek kelime"},
  {"c": ["لطفاً کمی کم کنید.", "کمی کم کنید لطفاً."], "d": 0, "neden": "Her iki sıra da olur; birincisi yaygın"},
  {"c": ["قیمت این کیف چند است؟", "قیمت این کیف چه است؟"], "d": 0, "neden": "Miktar için چند"},
  {"c": ["یک هزار ریال.", "هزار ریال."], "d": 1, "neden": "Bin sayısı tek başına هزار"},
  {"c": ["فروشنده رسید داد.", "فروشنده رسید دادم."], "d": 0, "neden": "Üçüncü kişi için ـ"}],
 "diyaloglar": [
  {"baslik": "Pazarda Pazarlık (Emre ve Satıcı)", "durum": "Emre pazarda elma alıyor.",
   "kisiler": {"Emre": 0, "Satıcı": 1}, "satirlar": [
   ["Emre", "ببخشید، این سیب‌ها چند است؟", "Bebaḫšid, in sib-hâ čand ast?", "Affedersiniz, bu elmalar kaç para?"],
   ["Satıcı", "یک کیلو صد و بیست تومان.", "Yek kilu sad va bist tumân.", "Bir kilosu yüz yirmi toman."],
   ["Emre", "این خیلی گران است!", "In ḫeyli gerân ast!", "Bu çok pahalı!"],
   ["Satıcı", "نه، سیب‌های تازه است.", "Na, sib-hâ-ye tâze ast.", "Hayır, elmalar taze."],
   ["Emre", "لطفاً کمی کم کن.", "Lotfan kami kam kon.", "Lütfen biraz indir."],
   ["Satıcı", "باشد، صد تومان بده.", "Bâšad, sad tumân bedeh.", "Tamam, yüz toman ver."],
   ["Emre", "تخفیف هم دارد؟", "Taḫfif ham dârad?", "İndirimi de var mı?"],
   ["Satıcı", "برای دو کیلو، خیلی خوب است.", "Barây-e do kilu, ḫeyli ḫub ast.", "İki kilo alırsan çok iyi olur."],
   ["Emre", "پس دو کیلو می‌خرم.", "Pas do kilu mi~ḫaram.", "O zaman iki kilo alırım."],
   ["Satıcı", "بفرمایید. پانصد تومان بدهید.", "Befarmâyid. Pânsad tumân bedehid.", "Buyurun. Beş yüz toman verin."],
   ["Emre", "این هم پول.", "In ham pul.", "İşte para."],
   ["Satıcı", "ممنون. رسید لازم دارید؟", "Mamnun. Rasid lâzem dârid?", "Teşekkürler. Fişe ihtiyacınız var mı?"],
   ["Emre", "بله، لطفاً.", "Bale, lotfan.", "Evet, lütfen."],
   ["Satıcı", "بفرمایید، رسید شما.", "Befarmâyid, rasid-e šomâ.", "Buyurun, fişiniz."]]},
  {"baslik": "Pazarda Karşılaşma (Meryem ve Ali)", "durum": "Meryem ve Ali pazarda ucuz bir ürün arıyor.",
   "kisiler": {"Meryem": 0, "Ali": 1}, "satirlar": [
   ["Meryem", "علی، این کیسه‌ها چند است؟", "'Ali, in kise-hâ čand ast?", "Ali, bu poşetler kaç para?"],
   ["Ali", "هزار تومان برای ده تا.", "Hezâr tumân barây-e dah tâ.", "On tane için bin toman."],
   ["Meryem", "این خیلی گران است. ارزان‌تر نداریم؟", "In ḫeyli gerân ast. Arzântar nadârim?", "Bu çok pahalı. Daha ucuzu yok mu?"],
   ["Ali", "چرا، آن‌جا صد و پنجاه تومان است.", "Čerâ, ân-jâ sad va panjâh tumân ast.", "Var, şurada yüz elli toman."],
   ["Meryem", "ترازو هم دارد؟", "Tarâzu ham dârad?", "Terazisi de var mı?"],
   ["Ali", "بله، ترازوی دیجیتال دارد.", "Bale, tarâzu-ye dijitâl dârad.", "Evet, dijital terazisi var."],
   ["Meryem", "خوب است. یک کیلو گوجه هم بخریم.", "Ḫub ast. Yek kilu gujé ham bḫarim.", "Güzel. Bir kilo domates de alalım."],
   ["Ali", "باشد. ببخشید، گوجه‌ها چند است؟", "Bâšad. Bebaḫšid, gujé-hâ čand ast?", "Olur. Affedersiniz, domatesler kaç para?"],
   ["Ali", "فروشنده گفت: یک کیلو دویست تومان است.", "Furuşande goft: yek kilu devist tumân ast.", "Satıcı dedi ki: bir kilo iki yüz toman."],
   ["Meryem", "لطفاً کمی کم کنید.", "Lotfan kami kam konid.", "Lütfen biraz indirin."],
   ["Ali", "فروشنده گفت: باشد، صد و هشتاد تومان بدهید.", "Furuşande goft: bâšad, sad va haštâd tumân bedehid.", "Satıcı dedi ki: tamam, yüz seksen toman verin."],
   ["Ali", "پول نقد می‌دهیم.", "Pul-e naqd mi~dahim.", "Nakit ödeyeceğiz."],
   ["Meryem", "صندوق کجاست؟", "Sandoq kojâst?", "Kasa nerede?"],
   ["Ali", "فروشنده گفت: آن طرف، نزدیک در.", "Furuşande goft: ân taraf, nazdik-e dar.", "Satıcı dedi ki: şu tarafta, kapının yakınında."],
   ["Ali", "ممنون. عالی بود!", "Mamnun. Âli bud!", "Teşekkürler. Harikaydı!"]]}
 ],
 "esle": [
  ["این چند است؟", "صد تومان است."],
  ["قیمت گوجه چند است؟", "یک کیلو دویست تومان است."],
  ["این خیلی گران است.", "لطفاً کمی کم کنید."],
  ["تخفیف دارید؟", "بله، برای دو کیلو تخفیف داریم."],
  ["صندوق کجاست؟", "آن طرف، نزدیک در."],
  ["رسید می‌خواهید؟", "بله، لطفاً."]],
 "okuma": {"baslik": "Bazar Sabahları", "baslikTr": "Pazar Sabahları", "paragraflar": [
  ["بازار محلی هر صبح جمعه شلوغ می‌شود. فروشنده‌ها میوه و سبزی را روی میزهای چوبی می‌چینند و مشتری‌ها از دور و نزدیک می‌آیند. قیمت‌ها روی تابلوها نوشته شده است، اما بیشتر مردم دوست دارند کمی چانه بزنند.",
   "Mahalli pazar her cuma sabahı kalabalıklaşır. Satıcılar meyve ve sebzeyi tahta tezgâhlara dizer, müşteriler uzak yakın her yerden gelir. Fiyatlar tabelalarda yazılıdır, ama çoğu insan biraz pazarlık yapmayı sever."],
  ["خانم رضایی، فروشنده‌ی گوشه‌ی بازار، هر روز ترازوی قدیمی‌اش را پاک می‌کند. او می‌گوید: «جنس خوب باید قیمت درست داشته باشد.» مشتری‌های همیشگی‌اش همیشه برای خرید به او سر می‌زنند.",
   "Pazarın köşesindeki satıcı Hanım Rızâyî, eski terazisini her gün siler. Der ki: «İyi ürünün doğru fiyatı olmalı.» Düzenli müşterileri onun yanına alışverişe hep uğrar."],
  ["امروز امره برای خرید سیب و کیسه آمده است. او پرسید: «این سیب‌ها چند است؟» خانم رضایی گفت: «یک کیلو صد و بیست تومان.» امره گفت: «لطفاً کمی کم کنید.» خانم رضایی لبخند زد و قیمت را به صد تومان رساند.",
   "Bugün Emre elma ve poşet almaya geldi. Sordu: «Bu elmalar kaç para?» Hanım Rızâyî dedi: «Bir kilo yüz yirmi toman.» Emre dedi: «Lütfen biraz indirin.» Hanım Rızâyî gülümsedi ve fiyatı yüz tomana indirdi."],
  ["در قسمت دیگر بازار، یک فروشگاه لوازم خانگی است. آن‌جا ترازوی دیجیتال و کیسه‌های پلاستیکی می‌فروشند. قیمت‌ها کمی بالاتر است، اما جنس بیشتر دوام دارد. بعضی‌ها می‌گویند پول بیشتر، آرامش بیشتر است.",
   "Pazarın başka bir bölümünde ev gereçleri dükkânı var. Orada dijital terazi ve plastik poşet satılıyor. Fiyatlar biraz daha yüksek, ama ürün daha dayanıklı. Bazıları, daha çok para, daha çok huzur derler."],
  ["وقتی خرید تمام شد، امره به صندوق رفت. او پرسید: «رسید لازم دارم، لطفاً.» صندوق‌دار رسید را داد و گفت: «ممنون که از ما خرید کردید.» امره با خوشحالی از بازار بیرون آمد و به خانه رفت.",
   "Alışveriş bitince Emre kasaya gitti. «Fişe ihtiyacım var, lütfen» dedi. Kasiyer fişi verdi ve «Bizden alışveriş yaptığınız için teşekkürler» dedi. Emre mutlu bir şekilde pazardan çıktı ve eve gitti."]
 ], "sorular": [
  {"s": "بازار محلی کی شلوغ می‌شود؟", "tr": "Mahalli pazar ne zaman kalabalıklaşır?", "c": ["هر صبح جمعه", "شب‌ها", "هر دوشنبه"], "d": 0},
  {"s": "خانم رضایی ترازوی خود را چگونه نگه می‌دارد؟", "tr": "Hanım Rızâyî terazisini nasıl tutar?", "c": ["هر روز پاک می‌کند", "در کیسه می‌گذارد", "فراموش می‌کند"], "d": 0},
  {"s": "امره برای سیب چه گفت؟", "tr": "Emre elma için ne dedi?", "c": ["لطفاً کمی کم کنید", "خیلی خوب است", "پول نقد ندارم"], "d": 0},
  {"s": "فروشگاه لوازم خانگی چه می‌فروشد؟", "tr": "Ev gereçleri dükkânı ne satar?", "c": ["ترازوی دیجیتال و کیسه", "میوه و سبزی", "گوشت و مرغ"], "d": 0},
  {"s": "امره وقتی خرید تمام شد کجا رفت؟", "tr": "Emre alışveriş bitince nereye gitti?", "c": ["به صندوق", "به ایستگاه", "به کتابخانه"], "d": 0},
  {"s": "کدام کار باعث شد قیمت کمتر شود؟", "tr": "Hangi davranış fiyatın düşmesini sağladı?", "c": ["کمی چانه زدن", "پول بیشتر دادن", "رسید نخواستن"], "d": 0}]},
 "kur": [
  {"tr": "Bu kaç para?", "parca": ["این", "چند است؟"], "sahte": ["چندها", "هستم."]},
  {"tr": "Lütfen bir kilo elma verin.", "parca": ["لطفاً", "یک کیلو", "سیب بدهید."], "sahte": ["سیب‌ها", "نیستم."]},
  {"tr": "Bu çok pahalı.", "parca": ["این", "خیلی", "گران است."], "sahte": ["گران‌ترها", "هستیم."]},
  {"tr": "Elli tomandan fazla değil mi?", "parca": ["پنجاه تومان", "بیشتر", "نیست؟"], "sahte": ["بیشترین", "هستم؟"]}],
 "kelimeler": [
  {"k": "بازار", "ok": "bâzâr", "t": "isim", "tr": "pazar, çarşı", "tanim": "جایی که مردم برای خرید کالا جمع می‌شوند.", "tanimTr": "İnsanların alışveriş için toplandığı yer.", "ornek": "بازار شلوغ است.", "ornekOk": "Bâzâr šolug ast.", "ornekTr": "Pazar kalabalık."},
  {"k": "قیمت", "ok": "qeymat", "t": "isim", "tr": "fiyat", "tanim": "مبلغی که برای یک چیز می‌دهیم.", "tanimTr": "Bir şey için ödediğimiz tutar.", "ornek": "قیمت کیف زیاد است.", "ornekOk": "Qeymat-e kif ziyâd ast.", "ornekTr": "Çantanın fiyatı yüksek."},
  {"k": "تومان", "ok": "tumân", "t": "isim", "tr": "toman", "tanim": "واحد پول ایران که در زبان روزمره استفاده می‌شود.", "tanimTr": "Günlük dilde kullanılan İran para birimi.", "ornek": "صد تومان بده.", "ornekOk": "Sad tumân bedeh.", "ornekTr": "Yüz toman ver."},
  {"k": "ریال", "ok": "riâl", "t": "isim", "tr": "rial", "tanim": "واحد پول رسمی ایران.", "tanimTr": "İran'ın resmi para birimi.", "ornek": "هزار ریال کم است.", "ornekOk": "Hezâr riâl kam ast.", "ornekTr": "Bin rial az."},
  {"k": "پول", "ok": "pul", "t": "isim", "tr": "para", "tanim": "چیزی که با آن خرید می‌کنیم.", "tanimTr": "Alışveriş yaptığımız şey.", "ornek": "پول ندارم.", "ornekOk": "Pul nadârom.", "ornekTr": "Param yok."},
  {"k": "ارزان", "ok": "arzân", "t": "sıfat", "tr": "ucuz", "tanim": "چیزی که قیمت کمی دارد.", "tanimTr": "Fiyatı düşük olan şey.", "ornek": "میوه ارزان است.", "ornekOk": "Mive arzân ast.", "ornekTr": "Meyve ucuz."},
  {"k": "گران", "ok": "gerân", "t": "sıfat", "tr": "pahalı", "tanim": "چیزی که قیمت زیادی دارد.", "tanimTr": "Fiyatı yüksek olan şey.", "ornek": "این کتاب گران است.", "ornekOk": "In ketâb gerân ast.", "ornekTr": "Bu kitap pahalı."},
  {"k": "لطفاً", "ok": "lotfan", "t": "zarf", "tr": "lütfen", "tanim": "برای خواهش مؤدبانه به کار می‌رود.", "tanimTr": "Kibarca rica ederken kullanılır.", "ornek": "لطفاً بیا.", "ornekOk": "Lotfan biyâ.", "ornekTr": "Lütfen gel."},
  {"k": "خریدار", "ok": "ḫaridâr", "t": "isim", "tr": "alıcı", "tanim": "کسی که چیزی را برای خرید انتخاب می‌کند.", "tanimTr": "Satın almak için bir şey seçen kişi.", "ornek": "خریدار جوان است.", "ornekOk": "Ḫaridâr-e javân ast.", "ornekTr": "Alıcı genç."},
  {"k": "مغازه", "ok": "maġâze", "t": "isim", "tr": "dükkân", "tanim": "محلی کوچک که کالا در آن فروخته می‌شود.", "tanimTr": "İçinde ürün satılan küçük yer.", "ornek": "مغازه باز است.", "ornekOk": "Maġâze bâz ast.", "ornekTr": "Dükkân açık."},
  {"k": "کیسه", "ok": "kise", "t": "isim", "tr": "poşet, torba", "tanim": "ظرفی از پارچه یا پلاستیک برای حمل چیزها.", "tanimTr": "Kumaş ya da plastikten, eşya taşımak için kap.", "ornek": "کیسه را بده.", "ornekOk": "Kise-râ bede.", "ornekTr": "Poşeti ver."},
  {"k": "ترازو", "ok": "tarâzu", "t": "isim", "tr": "terazi", "tanim": "وسیله‌ای برای سنجیدن وزن.", "tanimTr": "Ağırlığı ölçen alet.", "ornek": "ترازو را بیاور.", "ornekOk": "Tarâzu-râ biyâr.", "ornekTr": "Teraziyi getir."},
  {"k": "کیلو", "ok": "kilu", "t": "isim", "tr": "kilo", "tanim": "واحد وزن که هزار گرم است.", "tanimTr": "Bin gram olan ağırlık birimi.", "ornek": "یک کیلو برنج.", "ornekOk": "Yek kilu berenj.", "ornekTr": "Bir kilo pirinç."},
  {"k": "حراج", "ok": "harrâj", "t": "isim", "tr": "indirim, kapanış satışı", "tanim": "فروش ویژه‌ی کالا با قیمت کم.", "tanimTr": "Ürünün düşük fiyatla özel satışı.", "ornek": "حراج امروز است.", "ornekOk": "Harrâj emruz ast.", "ornekTr": "Kapanış satışı bugün."},
  {"k": "رسید", "ok": "rasid", "t": "isim", "tr": "fiş, makbuz", "tanim": "برگه‌ای که نشان می‌دهد پول پرداخت شده.", "tanimTr": "Ödemenin yapıldığını gösteren kâğıt.", "ornek": "رسید را نگه دار.", "ornekOk": "Rasid-râ negah dâr.", "ornekTr": "Fişi sakla."},
  {"k": "جنس", "ok": "jens", "t": "isim", "tr": "ürün, mal", "tanim": "کالایی که برای فروش است.", "tanimTr": "Satılan mal.", "ornek": "جنس خوب است.", "ornekOk": "Jens ḫub ast.", "ornekTr": "Ürün iyi."},
  {"k": "صندوق", "ok": "sandoq", "t": "isim", "tr": "kasa", "tanim": "جایی که پول دریافت و پرداخت می‌شود.", "tanimTr": "Paranın alındığı ve ödendiği yer.", "ornek": "صندوق بسته است.", "ornekOk": "Sandoq baste ast.", "ornekTr": "Kasa kapalı."},
  {"k": "خرید", "ok": "ḫarid", "t": "isim", "tr": "alışveriş", "tanim": "چیزی را با پول به دست آوردن.", "tanimTr": "Para ile bir şey edinme.", "ornek": "خرید امروز تمام شد.", "ornekOk": "Ḫarid-e emruz tamâm šod.", "ornekTr": "Bugünkü alışveriş bitti."},
  {"k": "فروش", "ok": "furuš", "t": "isim", "tr": "satış", "tanim": "دادن چیزی در ازای پول.", "tanimTr": "Bir şeyi para karşılığında vermek.", "ornek": "فروش خوب بود.", "ornekOk": "Furuš ḫub bud.", "ornekTr": "Satış iyiydi."},
  {"k": "نقد", "ok": "naqd", "t": "sıfat", "tr": "nakit", "tanim": "پولی که فوراً و با دست پرداخت می‌شود.", "tanimTr": "Hemen ve elden ödenen para.", "ornek": "نقد می‌دهم.", "ornekOk": "Naqd mi~daham.", "ornekTr": "Nakit öderim."},
  {"k": "کیفیت", "ok": "keyfiyat", "t": "isim", "tr": "kalite", "tanim": "خوب یا بد بودن یک جنس.", "tanimTr": "Bir ürünün iyi ya da kötü olması.", "ornek": "کیفیت این میوه عالی است.", "ornekOk": "Keyfiyat-e in mive âli ast.", "ornekTr": "Bu meyvenin kalitesi harika."}
 ],
 "hikaye": {"baslik": "Pazar Günü Alışverişi", "baslikTr": "Pazar Günü Alışverişi", "paragraflar": [
  ["امروز صبح زود به بازار رفتم تا برای خانه خرید کنم. بازار پر از مردم بود و بوی میوه‌ی تازه در هوا پیچیده بود و از نانوایی گوشه‌ی بازار، بوی نان تازه هم می‌آمد. اول به یک فروشنده‌ی سبزی رسیدم و پرسیدم: «این سبزی‌ها چند است؟» او گفت: «یک کیلو پنجاه تومان.»",
   "Bugün sabah erkenden evin ihtiyaçlarını almak için pazara gittim. Pazar insanla doluydu ve havada taze meyvenin kokusu vardı. İlk önce bir sebze satıcısına rastladım ve sordum: «Bu sebzeler kaç para?» Dedi ki: «Bir kilo elli toman.»"],
  ["بعد از آن به بخش میوه رفتم. یک جعبه سیب بود که به نظرم خیلی تازه می‌آمد. فروشنده گفت: «این سیب‌ها از باغ‌های شمال است.» من دو کیلو سیب برداشتم و کمی هم گیلاس خریدم، چون گیلاس در این فصل ارزان است.",
   "Sonra meyve bölümüne geçtim. Çok taze görünen bir kasa elma vardı. Satıcı dedi ki: «Bu elmalar kuzeyin bahçelerinden.» Ben iki kilo elma aldım, bir de kiraz aldım, çünkü bu mevsimde kiraz ucuz."],
  ["در راه، یک مغازه‌ی کوچک پوشاک دیدم. دو پیراهن سفید و یک کیف قرمز در ویترین بود. قیمت کیف کمی گران بود، پس فقط پرسیدم: «قیمت این کیف چند است؟» فروشنده گفت: «سیصد هزار تومان.» من خندیدم و گفتم: «لطفاً کمی کم کنید.»",
   "Yolda küçük bir giyim dükkânı gördüm. Vitrinde iki beyaz gömlek ve kırmızı bir çanta vardı. Çantanın fiyatı biraz pahalıydı, bu yüzden sadece sordum: «Bu çantanın fiyatı kaç?» Satıcı dedi ki: «Üç yüz bin toman.» Güldüm ve «Lütfen biraz indirin» dedim."],
  ["کنار بازار، یک فروشگاه ابزار و ترازو هم بود. می‌خواستم یک ترازوی دیجیتال بخرم تا وزن میوه‌ها را خودم بسنجم. فروشنده گفت: «تخفیف دارد، برای خرید نقد.» من هم پول نقد دادم و یک رسید گرفتم.",
   "Pazarın yanında bir alet ve terazi dükkânı da vardı. Meyvelerin ağırlığını kendim tartabilmek için dijital bir terazi almak istiyordum. Satıcı dedi ki: «Nakit alışverişte indirimi var.» Ben de nakit ödedim ve bir fiş aldım."],
  ["وقتی به خانه برگشتم، خریدهایم را روی میز چیدم. سیب‌ها سرخ و تازه بودند و گیلاس‌ها شیرین. برادرم گفت: «خرید خوبی کردی!» من گفتم: «بله، و قیمت هم کم شد.» رسید را در کیسه گذاشتم تا فراموش نکنم. کیفیت میوه‌ها واقعاً عالی بود و برادرم هم از آن‌ها خوشش آمد.",
   "Eve dönünce alışverişlerimi masaya dizdim. Elmalar kırmızı ve tazeydi, kirazlar tatlıydı. Kardeşim dedi ki: «İyi alışveriş yapmışsın!» Ben de dedim ki: «Evet, fiyat da düştü.» Fişi unutmayayım diye poşete koydum. Meyvelerin kalitesi gerçekten harikaydı ve kardeşim de onları beğendi."],
  ["در مغازه بعدی، یک خریدار پیر با دو کیسه‌ی سنگین ایستاده بود. او کنار صندوق پرسید: «این جنس حراج است؟» صندوق‌دار گفت: «بله، امروز فروش ویژه داریم.» قیمت‌ها روی تابلو به ریال نوشته شده بود و عده‌ای برای پرداخت پشت هم ایستاده بودند. کیفیت جنس‌ها خوب بود و هیچ‌کس شکایت نداشت. من هم پشت آن‌ها ایستادم و به فکر ترازوی جدیدم بودم. وقتی نوبت من شد، رسیدم را گرفتم و به خانه برگشتم.",
   "Bir sonraki dükkânda, iki ağır poşetle yaşlı bir alıcı duruyordu. Kasanın yanında sordu: «Bu ürün kapanış satışında mı?» Kasiyer dedi ki: «Evet, bugün özel satışımız var.» Fiyatlar tabelada rial cinsinden yazılmıştı ve bazıları ödeme için arka arkaya bekliyordu. Ürünlerin kalitesi iyiydi ve kimse şikâyet etmiyordu. Ben de onların arkasında durdum ve yeni terazimi düşündüm. Sıra bana gelince fişimi aldım ve eve döndüm."],
  ["شب، مادرم سیب‌ها را برای دسر آماده کرد. او گفت: «فردا دوباره به بازار می‌رویم، اما این بار زودتر.» من خوشحال شدم، چون صف‌های صبح کوتاه‌تر است. بازار صبح‌های جمعه همیشه جای دیدنی است.",
   "Akşam annem elmaları tatlı için hazırladı. Dedi ki: «Yarın yine pazara gideriz, ama bu sefer daha erken.» Ben sevindim, çünkü sabah kuyrukları daha kısa oluyor. Cuma sabahları pazar her zaman görülecek bir yerdir."]
 ], "sorular": [
  {"s": "راوی اول از کدام فروشنده پرسید؟", "tr": "Anlatıcı ilk önce hangi satıcıya sordu?", "c": ["فروشنده‌ی سبزی", "فروشنده‌ی پوشاک", "فروشنده‌ی ترازو"], "d": 0},
  {"s": "راوی چه چیزی را ارزان یافت؟", "tr": "Anlatıcı neyi ucuz buldu?", "c": ["گیلاس", "کیف قرمز", "ترازو"], "d": 0},
  {"s": "قیمت کیف قرمز چقدر بود؟", "tr": "Kırmızı çantanın fiyatı neydi?", "c": ["سیصد هزار تومان", "پنجاه تومان", "دو هزار ریال"], "d": 0},
  {"s": "راوی برای ترازو چگونه پرداخت کرد؟", "tr": "Anlatıcı terazi için nasıl ödeme yaptı?", "c": ["پول نقد", "با کارت", "قسطی"], "d": 0},
  {"s": "مادر راوی برای فردا چه گفت؟", "tr": "Annesi yarın için ne dedi?", "c": ["زودتر به بازار می‌رویم", "به بازار نمی‌رویم", "خرید اینترنتی می‌کنیم"], "d": 0},
  {"s": "چرا راوی از صف صبح خوشحال شد؟", "tr": "Anlatıcı sabah kuyruğu neden sevindi?", "c": ["چون کوتاه‌تر است", "چون رایگان است", "چون بازار بسته است"], "d": 0}],
  "ozet": {"tr": "Anlatıcı pazardan elma, kiraz ve terazi aldı; fiyat sordu ve pazarlık yaptı.", "parca": ["امروز صبح", "زود به بازار رفتم", "تا برای خانه خرید کنم."], "sahte": ["بازارها", "هستیم."]}}
}

if __name__ == "__main__":
    yaz(U)
