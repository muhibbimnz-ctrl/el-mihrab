# A1 Ünite 13 — Yol Tarifi (emir kipi: بـ + kök · olumsuz emir نـ · چپ / راست / مستقیم)
# Çalıştır: python3 tools/farsca/a1_13.py  →  data/farsca-ders/a1-13.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-13",
"giris": {"baslik": "Nerede?", "cumleler": [
 ["ببخشید، میدان کجاست؟", "Bebaḫšid, meydân kojâst?", "Affedersiniz, meydan nerede?"],
 ["مستقیم برو.", "Mostaqim bo-row.", "Düz git."],
 ["به چپ بپیچ.", "Be čap bepiç.", "Sola dön."],
 ["از علامت راست بپیچ.", "Az alâmat rast bepiç.", "Trafik ışığında sağa dön."],
 ["پل نزدیک است.", "Pol nazdik ast.", "Köprü yakın."],
 ["مسیر را بپرس.", "Masir-râ bepors.", "Adresi sor."]]},
"gramer": {
 "baslik": "Emir Kipi ve Yön Tarifi",
 "aciklama": "Emir kipi fiilin kökünün başına <span class='fa'>بـ</span> getirilerek yapılır: <span class='fa'>رفتن → برو</span> = git، <span class='fa'>آمدن → بیا</span> = gel. Olumsuz emir <span class='fa'>نـ</span> ile kurulur: <span class='fa'>نرو</span> = gitme. Nezaketle söylemek için sonuna <span class='fa'>لطفاً</span> eklenir.<br><br>Yön tarifinde üç temel ifade vardır: <span class='fa'>چپ</span> (sol)، <span class='fa'>راست</span> (sağ)، <span class='fa'>مستقیم</span> (düz). Sol ve sağ için yönelme edatı <span class='fa'>به</span> ya da <span class='fa'>از</span> kullanılır.",
 "tablolar": [
  {"baslik": "Emir kipi", "satirlar": [
   ["Fiil", "Mastar", "Emir (tekil)", "Emir (çoğul)", "Türkçe"],
   ["رفتن", "rah-", "برو", "بروید", "git"],
   ["آمدن", "ây-", "بیا", "بیایید", "gel"],
   ["پیچیدن", "piç-", "بپیچ", "بپیچید", "dön"],
   ["ایستادن", "ist-", "بایست", "بایستید", "dur"],
   ["پرسیدن", "pors-", "بپرس", "بپرسید", "sor"]]}
 ],
 "kartlar": [
  ["مستقیم برو", "düz git", "مستقیم برو"],
  ["به چپ بپیچ", "sola dön", "به چپ بپیچ"],
  ["از راست بپیچ", "sağdan dön", "از راست بپیچ"],
  ["اینجا بایست", "burada dur", "اینجا بایست"],
  ["نرو", "gitme", "نرو"],
  ["ببخشید، کجاست؟", "affedersiniz, nerede?", "ببخشید، کجاست؟"]],
 "notlar": [
  "<b>Olumsuz emir:</b> <span class='fa'>بـ</span> yerine <span class='fa'>نـ</span> gelir: <span class='fa'>نرو</span> = gitme، <span class='fa'>نیا</span> = gelme.",
  "<b>Yön:</b> <span class='fa'>روبه‌روی</span> = karşısında، <span class='fa'>نزدیک</span> = yakın، <span class='fa'>دور</span> = uzak. Bu kelimeler yön tarifinde sık kullanılır."],
 "ornekler": [
  ["مستقیم برو تا به میدان برسی.", "Mostaqim bo-row tâ be meydân beresi.", "Meydana varana kadar düz git."],
  ["از علامت به چپ بپیچ.", "Az alâmat be čap bepiç.", "Trafik ışığında sola dön."],
  ["بیا اینجا، لطفاً.", "Biyâ injâ, lotfan.", "Lütfen buraya gel."],
  ["مسیر خانه را بپرس.", "Masir-ye ḫâne-râ bepors.", "Evin adresini sor."],
  ["این خیابان دور است.", "In ḫiyâbân dur ast.", "Bu cadde uzak."],
  ["پل روبه‌روی بانک است.", "Pol ruberu-ye bânk ast.", "Köprü bankanın karşısında."],
  ["نرو، خیابان بسته است.", "Naro, ḫiyâbân basta ast.", "Gitme, cadde kapalı."],
  ["کمی جلوتر بایست.", "Kami jelo-tar bâyest.", "Biraz daha ileride dur."],
  ["راهنما را نگاه کن.", "Râhnamâ-râ negâh kon.", "Haritaya bak."],
  ["تقاطع را از سمت راست رد کن.", "Taqâte'-râ az samt-e râst rad kon.", "Kavşağı sağ taraftan geç."]]},
 "bosluk": [
  {"s": "مستقیم ___.", "c": ["برو", "نرو", "بروید"], "d": 0, "tr": "Düz git."},
  {"s": "به چپ ___.", "c": ["بپیچ", "نپیچ", "پیچیده"], "d": 0, "tr": "Sola dön."},
  {"s": "اینجا ___، لطفاً.", "c": ["بایست", "ایستاده", "بایستیم"], "d": 0, "tr": "Lütfen burada dur."},
  {"s": "مسیر را ___.", "c": ["بپرس", "پرسیدم", "پرسیده"], "d": 0, "tr": "Adresi sor."},
  {"s": "از ___ بپیچ.", "c": ["علامت", "راهنما", "نزدیک"], "d": 0, "tr": "Trafik ışığından dön."},
  {"s": "پل ___ بانک است.", "c": ["روبه‌روی", "دور", "چپ"], "d": 0, "tr": "Köprü bankanın karşısında."}],
 "secim": [
  {"c": ["برو!", "نرو!"], "d": 0, "neden": "Olumlu emir بـ ile"},
  {"c": ["نیا اینجا.", "نیا اینجا!"], "d": 0, "neden": "Olumsuz emir نـ ile"},
  {"c": ["به راست بپیچ.", "به راست پیچیده."], "d": 0, "neden": "Yön için emir kipi"},
  {"c": ["بایست اینجا.", "بایستاد اینجا."], "d": 0, "neden": "Emir için kök + بـ"},
  {"c": ["مستقیم بروید.", "مستقیم رفته."], "d": 0, "neden": "Çoğul emir -ـید"},
  {"c": ["راهنما را بپرس.", "راهنما را پرس."], "d": 0, "neden": "Emir için بـ eklenir"}],
 "diyaloglar": [
  {"baslik": "Yolu Soruyorum (Emre ve Sara)", "durum": "Emre bir arkadaşına yolu soruyor.",
   "kisiler": {"Emre": 0, "Sara": 1}, "satirlar": [
   ["Emre", "ببخشید، میدان کجاست؟", "Bebaḫšid, meydân kojâst?", "Affedersiniz, meydan nerede?"],
   ["Sara", "مستقیم برو تا به علامت برسی.", "Mostaqim bo-row tâ be alâmat beresi.", "Trafik ışığına varana kadar düz git."],
   ["Emre", "بعد کجا بپیچم؟", "Ba'd kojâ bepiçam?", "Sonra nereden döneyim?"],
   ["Sara", "از علامت به راست بپیچ.", "Az alâmat be râst bepiç.", "Trafik ışığında sağa dön."],
   ["Emre", "آن خیابان دور است؟", "Ân ḫiyâbân dur ast?", "O cadde uzak mı?"],
   ["Sara", "نه، نزدیک است. پل را رد کن.", "Na, nazdik ast. Pol-râ rad kon.", "Hayır, yakın. Köprüyü geç."],
   ["Emre", "پل کجاست؟", "Pol kojâst?", "Köprü nerede?"],
   ["Sara", "روبه‌روی بانک است.", "Ruberu-ye bânk ast.", "Bankanın karşısında."],
   ["Emre", "ممنون. راهنما هم دارید؟", "Mamnun. Râhnamâ ham dârid?", "Teşekkürler. Haritanız da var mı?"],
   ["Sara", "نه، اما مسیر را بپرس.", "Na, ammâ masir-râ bepors.", "Hayır, ama adresi sor."],
   ["Emre", "باشد. تو هم این طرف زندگی می‌کنی؟", "Bâšad. To ham in taraf zendegi mi~koni?", "Tamam. Sen de bu tarafta mı yaşıyorsun?"],
   ["Sara", "بله، نزدیک همین تقاطع.", "Bale, nazdik-e hamin taqâte'.", "Evet, tam bu kavşağın yakınında."],
   ["Emre", "پس با من بیا تا میدان.", "Pas bâ man biyâ tâ meydân.", "O zaman benimle meydana gel."],
   ["Sara", "باشد، بیا برویم.", "Bâšad, biyâ beravim.", "Olur, gidelim."]]},
  {"baslik": "Otobüs Durağı (Meryem ve Ali)", "durum": "Meryem, Ali'ye otobüs durağını tarif ediyor.",
   "kisiler": {"Meryem": 0, "Ali": 1}, "satirlar": [
   ["Meryem", "علی، ایستگاه اتوبوس کجاست؟", "'Ali, istgâh-e otobus kojâst?", "Ali, otobüs durağı nerede?"],
   ["Ali", "از این خیابان مستقیم برو.", "Az in ḫiyâbân mostaqim bo-row.", "Bu caddeden düz git."],
   ["Meryem", "بعد چه کنم؟", "Ba'd če konam?", "Sonra ne yapayım?"],
   ["Ali", "به سمت چپ بپیچ و کنار پارک بایست.", "Be samt-e čap bepiç va kenâr-e pârk bâyest.", "Sola dön ve parkın yanında dur."],
   ["Meryem", "اتوبوس از کجا می‌آید؟", "Otobus az kojâ mi~âyad?", "Otobüs nereden geliyor?"],
   ["Ali", "از سمت راست. اما نرو تا علامت، بایست همین‌جا.", "Az samt-e râst. Ammâ naro tâ alâmat, bâyest hamin-jâ.", "Sağ taraftan. Ama trafik ışığına gitme, burada dur."],
   ["Meryem", "باشد. اگر گم شدم، راهنما را نگاه می‌کنم.", "Bâšad. Agar gom šodam, râhnamâ-râ negâh mi~konam.", "Tamam. Kaybolursam haritaya bakarım."],
   ["Ali", "نه، راهنما را بپرس از راننده.", "Na, râhnamâ-râ bepors az rânande.", "Hayır, haritayı şoförden sor."],
   ["Meryem", "خوب است. ببخشید، این اتوبوس به میدان می‌رود؟", "Ḫub ast. Bebaḫšid, in otobus be meydân mi~ravad?", "Güzel. Affedersiniz, bu otobüs meydana gidiyor mu?"],
   ["Ali", "بله، سوار شو.", "Bale, savâr šo.", "Evet, bin."],
   ["Meryem", "ممنون. تو هم بیا!", "Mamnun. To ham biyâ!", "Teşekkürler. Sen de gel!"],
   ["Ali", "نه، من پیاده می‌روم. نزدیک است.", "Na, man piyâde mi~ravam. Nazdik ast.", "Hayır, ben yürüyeceğim. Yakın."],
   ["Meryem", "پس تا بعد!", "Pas tâ ba'd!", "O zaman görüşürüz!"],
   ["Ali", "مواظب باش، و از خیابان دور نشو.", "Movâzeb bâš, va az ḫiyâbân dur našo.", "Dikkatli ol ve caddeden uzaklaşma."],
   ["Meryem", "باشد، خداحافظ!", "Bâšad, ḫodâḥâfez!", "Tamam, hoşça kal!"]]}
 ],
 "esle": [
  ["میدان کجاست؟", "مستقیم برو."],
  ["کجا بپیچم؟", "به چپ بپیچ."],
  ["مسیر را بپرسم؟", "بله، بپرس."],
  ["پل نزدیک است؟", "بله، روبه‌روی بانک است."],
  ["اینجا بایستم؟", "بله، لطفاً بایست."],
  ["راهنما داری؟", "نه، اما مسیر را دارم."]],
 "okuma": {"baslik": "Gümüşlü Sokaktaki Adres", "baslikTr": "Gümüşlü Sokaktaki Adres", "paragraflar": [
  ["روز اول به شهر جدید که رسیدم، گم شدم. کوچه‌ها پیچ در پیچ بودند و هیچ علامتی نبود. یک زن مسن را دیدم و گفتم: «ببخشید، خیابان گلستان کجاست؟» او با لبخند جواب داد و شروع به توضیح داد.",
   "Yeni şehre vardığım ilk gün kayboldum. Sokaklar birbirine dolanmış, hiçbir işaret yoktu. Yaşlı bir kadın gördüm ve dedim ki: «Affedersiniz, Gülistan Caddesi nerede?» Gülümseyerek cevap verdi ve anlatmaya başladı."],
  ["او گفت: «از این کوچه مستقیم برو تا به میدان بزرگ برسی. آنجا به راست بپیچ و از کنار مسجد رد شو. خیابان گلستان روبه‌روی بیمارستان است.» من راهنما‌ام را درآوردم و او با دست نشان داد.",
   "Dedi ki: «Bu sokaktan düz git, büyük meydana varana kadar. Orada sağa dön ve camiinin yanından geç. Gülistan Caddesi hastanenin karşısında.» Haritamı çıkardım ve o eliyle gösterdi."],
  ["در راه، از یک پل کوچک گذشتم و به علامت راهنمایی رسیدم. علامت قرمز بود، پس ایستادم. وقتی سبز شد، به چپ پیچیدم و از کنار یک کافه گذشتم. کافه پر از مردم بود و بوی قهوه می‌آمد.",
   "Yolda küçük bir köprüden geçip trafik ışığına geldim. Işık kırmızıydı, durdum. Yeşil olunca sola döndüm ve bir kafenin yanından geçtim. Kafe insanla doluydu ve kahve kokusu geliyordu."],
  ["یک جوان هم از من پرسید که کجا می‌روم. گفتم: «مسیر خیابان گلستان را دارم، اما گم شده‌ام.» او گفت: «نزدیک است. فقط کمی جلوتر بایست و از آنجا به راست نگاه کن.» واقعاً همان‌جا بود.",
   "Bir genç de nereye gittiğimi sordu. Dedim ki: «Gülistan Caddesi'nin adresi bende ama kayboldum.» Dedi ki: «Yakın. Sadece biraz ileride dur ve oradan sağa bak.» Gerçekten de tam oradaydı."],
  ["وقتی به خانه‌ی دوستم رسیدم، او در آستانه‌ی در ایستاده بود. گفت: «نرو، این روزها باران زیاد است، اما بیا تو.» من خندیدم و گفتم: «مسیر را خیلی خوب پیدا کردم!» او گفت: «حالا فردا می‌توانی تنها بیایی.»",
   "Arkadaşımın evine vardığımda kapıda duruyordu. «Gitme, bu günlerde yağmur çok, içeri gel» dedi. Güldüm ve dedim ki: «Adresi çok iyi buldum!» Dedi ki: «Artık yarın yalnız da gelebilirsin.»"]
 ], "sorular": [
  {"s": "راوی اول روز چه شد؟", "tr": "Anlatıcı ilk gün ne oldu?", "c": ["گم شد", "به مدرسه رفت", "خوابید"], "d": 0},
  {"s": "زن مسن کجا را نشان داد؟", "tr": "Yaşlı kadın nereyi gösterdi?", "c": ["میدان بزرگ", "بازار ماهی", "ایستگاه قطار"], "d": 0},
  {"s": "راوی وقتی علامت قرمز بود چه کرد؟", "tr": "Işık kırmızıyken anlatıcı ne yaptı?", "c": ["ایستاد", "دوید", "برگشت"], "d": 0},
  {"s": "خیابان گلستان کجا است؟", "tr": "Gülistan Caddesi nerede?", "c": ["روبه‌روی بیمارستان", "کنار دریا", "در بازار"], "d": 0},
  {"s": "دوستش به راوی چه گفت؟", "tr": "Arkadaşı anlatıcıya ne dedi?", "c": ["فردا می‌توانی تنها بیایی", "خانه بمان", "برو به کافه"], "d": 0}]},
 "kur": [
  {"tr": "Düz git.", "parca": ["مستقیم", "برو."], "sahte": ["مستقیمم", "هستم."]},
  {"tr": "Sola dön.", "parca": ["به چپ", "بپیچ."], "sahte": ["چپ‌ها", "هستیم."]},
  {"tr": "Adresi sor.", "parca": ["مسیر", "را", "بپرس."], "sahte": ["مسیر‌ها", "هستم."]},
  {"tr": "Köprü bankanın karşısında.", "parca": ["پل", "روبه‌روی", "بانک است."], "sahte": ["پل‌ها", "هستیم."]}],
 "kelimeler": [
  {"k": "خیابان", "ok": "ḫiyâbân", "t": "isim", "tr": "cadde", "tanim": "راهی عریض که ماشین‌ها در آن رفت‌وآمد می‌کنند.", "tanimTr": "Araçların gidip geldiği geniş yol.", "ornek": "خیابان شلوغ است.", "ornekOk": "Ḫiyâbân šolug ast.", "ornekTr": "Cadde kalabalık."},
  {"k": "میدان", "ok": "meydân", "t": "isim", "tr": "meydan", "tanim": "فضای بازی که چند خیابان به آن می‌رسند.", "tanimTr": "Birkaç caddenin birleştiği açık alan.", "ornek": "میدان بزرگ است.", "ornekOk": "Meydân bozorg ast.", "ornekTr": "Meydan büyük."},
  {"k": "چپ", "ok": "čap", "t": "sıfat", "tr": "sol", "tanim": "طرفی که قلب در آن است، برای کسی که رو به جلو می‌رود.", "tanimTr": "İleriye bakan kişinin kalbinin olduğu taraf.", "ornek": "دست چپ من درد می‌کند.", "ornekOk": "Dast-e čap-e man dard mi~konad.", "ornekTr": "Sol elim ağrıyor."},
  {"k": "راست", "ok": "râst", "t": "sıfat", "tr": "sağ, doğru", "tanim": "طرفی مقابل چپ، یا درست.", "tanimTr": "Solun karşısındaki taraf ya da doğru.", "ornek": "راست برو.", "ornekOk": "Râst bo-row.", "ornekTr": "Sağa git."},
  {"k": "مستقیم", "ok": "mostaqim", "t": "zarf", "tr": "düz", "tanim": "بدون پیچیدن به چپ یا راست.", "tanimTr": "Sola ya da sağa dönmeden.", "ornek": "مستقیم برو.", "ornekOk": "Mostaqim bo-row.", "ornekTr": "Düz git."},
  {"k": "علامت", "ok": "alâmat", "t": "isim", "tr": "ışık, trafik ışığı", "tanim": "وسیله‌ای که نور می‌دهد یا برای کنترل ترافیک است.", "tanimTr": "Işık veren ya da trafiği yöneten araç.", "ornek": "علامت قرمز است.", "ornekOk": "Alâmat-e qermez ast.", "ornekTr": "Işık kırmızı."},
  {"k": "تقاطع", "ok": "taqâte'", "t": "isim", "tr": "kavşak", "tanim": "جایی که دو یا چند خیابان به هم می‌رسند.", "tanimTr": "İki ya da daha fazla caddenin kesiştiği yer.", "ornek": "تقاطع شلوغ است.", "ornekOk": "Taqâte' šolug ast.", "ornekTr": "Kavşak kalabalık."},
  {"k": "گذرگاه", "ok": "gozargâh", "t": "isim", "tr": "yaya geçidi", "tanim": "جایی که عابران با امنیت از خیابان رد می‌شوند.", "tanimTr": "Yayaların güvenle caddeyi geçtiği yer.", "ornek": "گذرگاه را ببین.", "ornekOk": "Gozargâh-râ bebin.", "ornekTr": "Yaya geçidine bak."},
  {"k": "مسیر", "ok": "masir", "t": "isim", "tr": "adres", "tanim": "جایی که خانه یا محل در آن است.", "tanimTr": "Bir evin ya da yerin bulunduğu adres.", "ornek": "مسیر را نوشتم.", "ornekOk": "Masir-râ neveštam.", "ornekTr": "Adresi yazdım."},
  {"k": "ببخشید", "ok": "bebaḫšid", "t": "ifade", "tr": "affedersiniz", "tanim": "برای جلب توجه یا عذرخواهی به کار می‌رود.", "tanimTr": "Dikkat çekmek ya da özür dilemek için kullanılır.", "ornek": "ببخشید، کمک می‌کنید؟", "ornekOk": "Bebaḫšid, komak mi~konid?", "ornekTr": "Affedersiniz, yardım eder misiniz?"},
  {"k": "روبه‌روی", "ok": "ruberu-ye", "t": "edat", "tr": "karşısında", "tanim": "در طرف مقابل چیزی.", "tanimTr": "Bir şeyin tam karşı tarafında.", "ornek": "روبه‌روی خانه‌ی ما پارک است.", "ornekOk": "Ruberu-ye ḫâne-ye mâ pârk ast.", "ornekTr": "Evimizin karşısında park var."},
  {"k": "پل", "ok": "pol", "t": "isim", "tr": "köprü", "tanim": "سازه‌ای که روی رودخانه یا جاده ساخته می‌شود.", "tanimTr": "Nehir ya da yol üzerine yapılan yapı.", "ornek": "پل بزرگ است.", "ornekOk": "Pol bozorg ast.", "ornekTr": "Köprü büyük."},
  {"k": "سمت", "ok": "samt", "t": "isim", "tr": "taraf, yön", "tanim": "جهتی که به آن می‌روی.", "tanimTr": "Gittiğin yön.", "ornek": "به این سمت برو.", "ornekOk": "Be in samt bo-row.", "ornekTr": "Bu yöne git."},
  {"k": "دور", "ok": "dur", "t": "sıfat", "tr": "uzak", "tanim": "فاصله‌ی زیاد بین دو جا.", "tanimTr": "İki yer arasında büyük mesafe.", "ornek": "شهر دور است.", "ornekOk": "Šahr dur ast.", "ornekTr": "Şehir uzak."},
  {"k": "نزدیک", "ok": "nazdik", "t": "sıfat", "tr": "yakın", "tanim": "فاصله‌ی کم بین دو جا.", "tanimTr": "İki yer arasında kısa mesafe.", "ornek": "مدرسه نزدیک است.", "ornekOk": "Madrese nazdik ast.", "ornekTr": "Okul yakın."},
  {"k": "ایستادن", "ok": "istâdan", "t": "fiil", "tr": "durmak", "tanim": "بدون حرکت ماندن.", "tanimTr": "Hareket etmeden kalmak.", "ornek": "اینجا می‌ایستم.", "ornekOk": "Injâ mi~istam.", "ornekTr": "Burada duruyorum."},
  {"k": "پیچیدن", "ok": "pičidan", "t": "fiil", "tr": "dönmek, kıvrılmak", "tanim": "از یک جهت به جهت دیگر رفتن.", "tanimTr": "Bir yönden başka yöne gitmek.", "ornek": "به راست می‌پیچم.", "ornekOk": "Be râst mi~pičam.", "ornekTr": "Sağa dönüyorum."},
  {"k": "برو", "ok": "bo-row", "t": "fiil", "tr": "git", "tanim": "رفتن به جایی، امر به رفتن.", "tanimTr": "Bir yere gitmek; gitme emri.", "ornek": "امروز به مدرسه برو.", "ornekOk": "Emruz be madrese bo-row.", "ornekTr": "Bugün okula git."},
  {"k": "بیا", "ok": "biyâ", "t": "fiil", "tr": "gel", "tanim": "به سوی کسی یا جایی آمدن.", "tanimTr": "Birine ya da bir yere doğru gelmek.", "ornek": "بیا اینجا.", "ornekOk": "Biyâ injâ.", "ornekTr": "Buraya gel."},
  {"k": "بپرس", "ok": "bepors", "t": "fiil", "tr": "sor", "tanim": "برای دانستن چیزی سؤال کردن.", "tanimTr": "Bir şeyi öğrenmek için soru sormak.", "ornek": "از معلم بپرس.", "ornekOk": "Az moalem bepors.", "ornekTr": "Öğretmene sor."}
 ],
 "hikaye": {"baslik": "Yeni Şehirde İlk Gün", "baslikTr": "Yeni Şehirde İlk Gün", "paragraflar": [
  ["امروز اولین روزی بود که به این شهر آمدم و خیابان‌ها برایم عجیب بودند. راهنما‌ام را باز کردم، اما مسیر خانه‌ی دوستم را اشتباه خوانده بودم. ببخشید گفتم به یک مرد جوان که کنار یک ایستگاه کوچک بود. او گفت: «مستقیم برو تا میدان، بعد به راست بپیچ.»",
   "Bu şehre geldiğim ilk gündü ve caddeler bana tuhaf geliyordu. Haritamı açtım, ama arkadaşımın adresini yanlış okumuştum. Küçük bir durağın yanındaki genç bir adama «Affedersiniz» dedim. Dedi ki: «Düz git meydana kadar, sonra sağa dön.»"],
  ["من از میدان گذشتم و به یک تقاطع بزرگ رسیدم. علامت قرمز بود و چند ماشین ایستاده بودند. وقتی علامت سبز شد، به چپ پیچیدم و از کنار پل کوچک گذشتم. گذرگاه عابران هم آنجا بود. هوا گرم بود و عرق از پیشانی‌ام می‌ریخت. پل روبه‌روی یک مدرسه‌ی قدیمی بود.",
   "Meydandan geçtim ve büyük bir kavşağa vardım. Işık kırmızıydı ve birkaç araba duruyordu. Işık yeşil olunca sola döndüm ve küçük köprünün yanından geçtim. Yaya geçidi de oradaydı. Hava sıcaktı ve alnımdan ter akıyordu. Köprü eski bir okulun karşısındaydı."],
  ["راه پیچیدن در این شهر کمی سخت است، چون خیابان‌ها پیچ در پیچ هستند. یک نفر گفت: «نزدیک است، فقط دور نشو.» هرچند کمی طول کشید، اما خوشحال بودم. من خیابان را دنبال کردم و دیدم که خانه‌ی دوستم نزدیک یک درخت بزرگ است.",
   "Bu şehirde dönmek biraz zor, çünkü caddeler birbirine dolanmış. Biri dedi ki: «Yakın, sadece uzaklaşma.» Biraz zaman aldı ama mutluydum. Caddeyi takip ettim ve arkadaşımın evinin büyük bir ağacın yakınında olduğunu gördüm."],
  ["در خانه، دوستم گفت: «از کجا آمدی؟» گفتم: «از سمت شمال. دیدی که راهنما کار نکرد.» او خندید و گفت: «در این شهر هر وقت شک کردی بپرس، حتی اگر راهنما داری.» بعد برایم یک راهنما‌ی ساده کشید و مسیر را روی آن نوشت.",
   "Evde arkadaşım sordu: «Nereden geldin?» Dedim ki: «Kuzey tarafından. Haritanın işe yaramadığını gördün.» Güldü ve dedi ki: «Bu şehirde şüphelendiğin her an sor, haritan olsa bile.» Sonra bana basit bir harita çizdi ve adresi üstüne yazdı."],
  ["فردا صبح، همان مسیر را رفتم. ایستادن در تقاطع دیگر را به یاد آوردم و به خودم گفتم: بیا، فقط مستقیم برو و سپس به چپ. وقتی به خانه رسیدم، دوستم با یک لیوان چای در ایوان منتظر بود و گفت: «می‌بینی؟ برو و بیا، همه‌چیز آسان است.»",
   "Ertesi sabah aynı yoldan gittim. Diğer kavşakta durmayı hatırladım ve kendi kendime dedim: Gel, sadece düz git ve sonra sola. Eve vardığımda arkadaşım verandada bir bardak çayla bekliyordu ve dedi ki: «Gördün mü? Git ve gel, her şey kolay.»"],
  ["شب آن روز، همسایه‌ها برای خوشامدگویی آمدند. یکی‌شان گفت که شهر پر از راه‌های کوچک است و هر کس باید کم‌کم یاد بگیرد. ما درباره‌ی کافه‌ها، پارک‌ها و بازار حرف زدیم. من احساس کردم این شهر کم‌کم خانه‌ی من می‌شود.",
   "O gece komşular hoş geldin demeye geldi. Biri şehrin küçük yollarla dolu olduğunu ve herkesin zamanla öğrenmesi gerektiğini söyledi. Kafeler, parklar ve pazar hakkında konuştuk. Bu şehrin yavaş yavaş evim olduğunu hissettim."],
  ["هفته‌ی بعد دوباره گم شدم، اما این بار نترسیدم. راهنما را باز کردم، از یک نفر پرسیدم و به سرعت به خانه برگشتم. دوستم گفت: «می‌بینی، تو هم یاد گرفتی!» و هر دو به میدان رفتیم تا بستنی بخوریم و همه‌چیز خیلی زیبا بود. آن شب دوستم از من خواست با او به کافه‌ی سر کوچه برویم.",
   "Gelecek hafta yine kaybolduğumda korkmadım. Haritayı açtım, birine sordum ve hızla eve döndüm. Arkadaşım dedi ki: «Gördün mü, sen de öğrendin!» İkimiz de meydana gidip dondurma yedik. Her şey çok güzeldi. O gece arkadaşım benimle sokak başındaki kafeye gitmemi istedi."]
 ], "sorular": [
  {"s": "راوی اولین روز در شهر جدید چه کرد؟", "tr": "Anlatıcı yeni şehirdeki ilk gün ne yaptı?", "c": ["راهنما را باز کرد", "به خواب رفت", "به ساحل رفت"], "d": 0},
  {"s": "راوی بعد از میدان به کجا رسید؟", "tr": "Anlatıcı meydandan sonra nereye ulaştı?", "c": ["به یک تقاطع بزرگ", "به کتابخانه", "به ایستگاه قطار"], "d": 0},
  {"s": "وقتی علامت قرمز بود راوی چه کرد؟", "tr": "Işık kırmızıyken anlatıcı ne yaptı?", "c": ["ایستاد", "دوید", "از کنار کافه گذشت"], "d": 0},
  {"s": "دوستش به راوی چه توصیه‌ای کرد؟", "tr": "Arkadaşı anlatıcıya ne tavsiye etti?", "c": ["هر وقت شک کردی بپرس", "راهنما را دور بینداز", "تنها راه نرو"], "d": 0},
  {"s": "خانه‌ی دوست راوی نزدیک چه چیزی بود؟", "tr": "Arkadaşının evi neyin yakınındaydı?", "c": ["یک درخت بزرگ", "یک بانک", "یک کارخانه"], "d": 0},
  {"s": "در پایان داستان راوی چه احساسی داشت؟", "tr": "Hikâyenin sonunda anlatıcı nasıl hissediyordu?", "c": ["این شهر کم‌کم خانه‌اش می‌شد", "خیلی ناراحت بود", "می‌خواست برگردد"], "d": 0}],
  "ozet": {"tr": "Anlatıcı yeni bir şehirde yolunu kaybetti, insanlardan yön sorarak adresini buldu.", "parca": ["از این کوچه", "مستقیم برو", "تا به میدان برسی."], "sahte": ["کوچه‌ها", "هستیم."]}}
}

if __name__ == "__main__":
    yaz(U)
