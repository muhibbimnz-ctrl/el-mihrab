# A1 Ünite 2 — Nerelisin? Ülkeler ve Diller (اهل، ـی milliyet eki، نیستم، می~ şimdiki zaman)
# Çalıştır: python3 tools/farsca/a1_02.py  →  data/farsca-ders/a1-02.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-02",
"giris": {"baslik": "Nerelisin? Ülke ve Dil Konuşmaları", "cumleler": [
 ["شما اهل کجا هستید؟", "Şomâ ahl-e kojâ hastid?", "Nerelisiniz?"],
 ["من اهل ایران هستم.", "Man ahl-e Irân hastam.", "Ben İranlıyım."],
 ["تو اهل کجایی؟", "To ahl-e kojâyi?", "Sen nerelisin?"],
 ["من اهل آلمان نیستم.", "Man ahl-e Âlmân nistam.", "Ben Almanyalı değilim."],
 ["من فارسی حرف می~زنم.", "Man fârsi harf mi~zanam.", "Farsça konuşuyorum."],
 ["بله، کمی فارسی می‌فهمم.", "Bale, kami fârsi mi~fahmam.", "Evet, biraz Farsça anlıyorum."]]},
"gramer": {
 "baslik": "Milliyet (ـی eki), «اهل» ve Olumsuz «نیستم»",
 "aciklama": "Ülke adına <b>ـی</b> eklenince milliyet ve dil adı olur: <span class='fa'>ایران ← ایرانی</span>، <span class='fa'>آلمان ← آلمانی</span>. «Nereli» sorusu için <b>اهل کجا؟</b> kalıbı kullanılır: <i>شما اهل کجا هستید؟</i> = Nerelisiniz? Cevap: <i>من اهل ایران هستم.</i> = İranlıyım.<br><br>Olumsuz yapmak için fiilin başına <b>ن</b> gelir: <span class='fa'>هستم ← نیستم</span>. Şimdiki zamanda fiilin başına <b>می</b> eklenir: <span class='fa'>حرف می~زنم</span> = konuşuyorum. Dil adından önce «حرف زدن» (konuşmak) fiili kullanılır.",
 "tablolar": [
  {"baslik": "Ülke → milliyet (ـی eki)", "satirlar": [
   ["Ülke", "Türkçe", "Milliyet", "Okunuş", "Örnek"],
   ["ایران", "İran", "ایرانی", "Irânî", "من ایرانی هستم."],
   ["آلمان", "Almanya", "آلمانی", "Âlmânî", "او آلمانی است."],
   ["ژاپن", "Japonya", "ژاپنی", "Žâponi", "کنجی ژاپنی است."],
   ["چین", "Çin", "چینی", "Çini", "لی چینی است."]]},
  {"baslik": "Şimdiki zaman ve olumsuz (حرف زدن)", "satirlar": [
   ["Zamir", "Türkçe", "Şimdiki zaman", "Olumsuz", "Okunuş (şimdiki)"],
   ["من", "ben", "حرف می~زنم", "حرف نمی~زنم", "man harf mi~zanam"],
   ["تو", "sen", "حرف می~زنی", "حرف نمی~زنی", "to harf mi~zani"],
   ["او", "o", "حرف می~زند", "حرف نمی~زند", "u harf mi~zanad"],
   ["ما", "biz", "حرف می~زنیم", "حرف نمی~زنیم", "mâ harf mi~zanim"],
   ["شما", "siz", "حرف می~زنید", "حرف نمی~زنید", "şomâ harf mi~zanid"],
   ["آنها", "onlar", "حرف می~زنند", "حرف نمی~زنند", "ânhâ harf mi~zanand"]]}
 ],
 "kartlar": [
  ["اهل کجا؟", "nereli?", "اهل کجا؟"],
  ["اهل ایران هستم", "İranlıyım", "اهل ایران هستم"],
  ["آلمانی", "Almanca / Almanyalı", "آلمانی"],
  ["نیستم", "değilim (olumsuz)", "نیستم"],
  ["فارسی حرف می~زنم", "Farsça konuşuyorum", "فارسی حرف می~زنم"],
  ["بله / نه", "evet / hayır", "بله، نه"]],
 "notlar": [
  "<b>Dil adı:</b> <span class='fa'>فارسی، ترکی، انگلیسی</span> gibi dil adları sıfat gibi çalışır; <span class='fa'>فارسی حرف می~زنم</span> ifadesinde başa gelir, Türkçedeki gibi fiilden önce.",
  "<b>«اهل» ile ülke:</b> «اهل» her zaman ülkenin <b>adıyla</b> kullanılır: <span class='fa'>اهل آلمان</span>. Milliyet (<span class='fa'>آلمانی</span>) ise <b>هستم/است</b> ile birlikte gelir: <span class='fa'>او آلمانی است</span>."],
 "ornekler": [
  ["تو اهل کجا هستی؟", "To ahl-e kojâ hasti?", "Sen nerelisin?"],
  ["او اهل آمریکا است.", "U ahl-e Âmrikâ ast.", "O Amerikalı."],
  ["ما اهل چین نیستیم.", "Mâ ahl-e Çin nistim.", "Biz Çinli değiliz."],
  ["شما زبان انگلیسی حرف می~زنید؟", "Şomâ zabân-e Engelisi harf mi~zanid?", "Siz İngilizce konuşuyor musunuz?"],
  ["نه، من ترکی حرف می~زنم.", "Na, man Torki harf mi~zanam.", "Hayır, ben Türkçe konuşuyorum."],
  ["پایتخت ژاپن توکیو است.", "Pâytaḫt-e Žâpon Tokyo ast.", "Japonya'nın başkenti Tokyo'dur."],
  ["در عراق مردم زیادی زندگی می~کنند.", "Dar Irâḳ mardom-e ziyâdi zendegi mi~konand.", "Irak'ta çok insan yaşıyor."],
  ["همسایه‌ی ما ایرانی است.", "Hamsâye-ye mâ Irâni ast.", "Komşumuz İranlı."],
  ["من کم حرف می~زنم، اما زیاد گوش می~دهم.", "Man kam harf mi~zanam, ammâ ziyâd guş mi~dahâm.", "Az konuşurum ama çok dinlerim."],
  ["ما هر دو فارسی را کمی بلدیم.", "Mâ har do fârsi-râ kami baladim.", "İkimiz de Farsçayı biraz biliyoruz."]]},
 "bosluk": [
  {"s": "من ___ هستم.", "c": ["ایرانی", "ایران", "فارسی"], "d": 0, "tr": "İranlıyım."},
  {"s": "او اهل ___ است.", "c": ["آلمان", "آلمانی", "آلمانها"], "d": 0, "tr": "O Almanyalı."},
  {"s": "ما ___ حرف می‌زنیم.", "c": ["فارسی", "فارسیم", "فارس"], "d": 0, "tr": "Biz Farsça konuşuyoruz."},
  {"s": "شما اهل ___ هستید؟", "c": ["کجا", "کی", "چه"], "d": 0, "tr": "Nerelisiniz?"},
  {"s": "من اهل آمریکا ___.", "c": ["نیستم", "هستم", "نیست"], "d": 0, "tr": "Ben Amerikalı değilim."},
  {"s": "تهران ___ ایران است.", "c": ["پایتخت", "کشور", "زبان"], "d": 0, "tr": "Tahran İran'ın başkentidir."}],
 "secim": [
  {"c": ["من اهل آلمان هستم.", "من اهل آلمانی هستم."], "d": 0, "neden": "«اهل» ile ülke adı gelir: اهل آلمان"},
  {"c": ["او آلمانی است.", "او آلمان است."], "d": 0, "neden": "Milliyet için ـی eki: آلمانی"},
  {"c": ["ما ایرانی هستیم.", "ما ایرانی است."], "d": 0, "neden": "ما ile هستیم kullanılır"},
  {"c": ["من فارسی حرف می~زنم.", "من فارسی حرف می~زنیم."], "d": 0, "neden": "من ile fiil -م biter"},
  {"c": ["بله، هستم.", "بله، هستید."], "d": 0, "neden": "من ile yanıt: هستم"},
  {"c": ["نه، من اهل ژاپن نیستیم.", "نه، من اهل ژاپن نیستم."], "d": 1, "neden": "من ile olumsuz: نیستم"}],
 "diyaloglar": [
  {"baslik": "Kim Nereli? (Emre ve Meryem)", "durum": "Farsça sınıfında Emre ile Meryem tanışıyor.",
   "kisiler": {"Emre": 0, "Meryem": 1}, "satirlar": [
   ["Emre", "سلام! من امره هستم. شما اهل کجا هستید؟", "Salâm! Man Emre hastam. Şomâ ahl-e kojâ hastid?", "Merhaba! Ben Emre'yim. Siz nerelisiniz?"],
   ["Meryem", "سلام امره! من مریم هستم. من اهل ایران هستم.", "Salâm Emre! Man Maryam hastam. Man ahl-e Irân hastam.", "Merhaba Emre! Ben Meryem'im. Ben İranlıyım."],
   ["Emre", "خوشبختم مریم. تو اهل کدام شهر هستی؟", "Ḫoşbaḫtam Maryam. To ahl-e kodâm şahr hasti?", "Memnun oldum Meryem. Hangi şehirdensin?"],
   ["Meryem", "من اهل تهران هستم. تهران پایتخت ایران است.", "Man ahl-e Tehrân hastam. Tehrân pâytaḫt-e Irân ast.", "Ben Tahranlıyım. Tahran İran'ın başkentidir."],
   ["Emre", "من اهل ترکیه هستم. زبان ما ترکی است.", "Man ahl-e Torkiye hastam. Zabân-e mâ Torki ast.", "Ben Türkiyeliyim. Dilimiz Türkçe."],
   ["Meryem", "پس شما ترکی حرف می‌زنید؟", "Pas şomâ Torki harf mi~zanid?", "Yani siz Türkçe mi konuşuyorsunuz?"],
   ["Emre", "بله، ترکی حرف می‌زنم. اما فارسی را کمی بلدم.", "Bale, Torki harf mi~zanam. Ammâ fârsi-râ kami balad-am.", "Evet, Türkçe konuşuyorum. Ama Farsçayı biraz biliyorum."],
   ["Meryem", "عالی است! من هم کمی ترکی می‌فهمم.", "Âli ast! Man ham kami Torki mi~fahmam.", "Harika! Ben de biraz Türkçe anlıyorum."],
   ["Emre", "واقعاً؟ کجا یاد گرفتی؟", "Vâqe'an? Kojâ yâd gereftî?", "Gerçekten mi? Nerede öğrendin?"],
   ["Meryem", "در یک مهمانی، با یک دوست ترک.", "Dar yek mehmâni, bâ yek dust-e Tork.", "Bir partide, bir Türk arkadaşımla."],
   ["Emre", "پس بیا فارسی را با هم حرف بزنیم!", "Pas biyâ fârsi-râ bâ ham harf bezanim!", "O zaman Farsçayı birlikte konuşalım!"],
   ["Meryem", "خوب است! نه، زیاد نه، اما خیلی دوست دارم.", "Ḫub ast! Na, ziyâd na, ammâ ḫeyli dust dâram.", "Olur! Hayır, çok değil, ama çok istiyorum."],
   ["Emre", "پس از فردا شروع می‌کنیم. تا فردا!", "Pas az fardâ şoru' mi~konim. Tâ fardâ!", "O zaman yarından başlıyoruz. Yarına kadar!"],
   ["Meryem", "تا فردا امره! خداحافظ.", "Tâ fardâ Emre! Ḫodâḫâfez.", "Yarına kadar Emre! Hoşça kal."]]},
  {"baslik": "Sokakta Tanışma (Kenji ve Sara)", "durum": "Kütüphanede Kenji, Lübnanlı Sara ile tanışıyor.",
   "kisiler": {"Kenji": 0, "Sara": 1}, "satirlar": [
   ["Kenji", "ببخشید، شما اهل کجا هستید؟", "Bebaḫşid, şomâ ahl-e kojâ hastid?", "Affedersiniz, siz nerelisiniz?"],
   ["Sara", "سلام! من اهل لبنان هستم. شما؟", "Salâm! Man ahl-e Lobnân hastam. Şomâ?", "Merhaba! Ben Lübnanlıyım. Siz?"],
   ["Kenji", "من اهل ژاپن هستم. من کنجی هستم.", "Man ahl-e Žâpon hastam. Man Kenji hastam.", "Ben Japonyalıyım. Ben Kenji'yim."],
   ["Sara", "خوشبختم کنجی! زبان شما ژاپنی است؟", "Ḫoşbaḫtam Kenji! Zabân-e şomâ Žâponi ast?", "Memnun oldum Kenji! Dilin Japonca mı?"],
   ["Kenji", "بله، ژاپنی حرف می‌زنم. فارسی را هم کمی یاد می‌گیرم.", "Bale, Žâponi harf mi~zanam. Fârsi-râ ham kami yâd mi~giram.", "Evet, Japonca konuşuyorum. Farsçayı da biraz öğreniyorum."],
   ["Sara", "من فارسی را خوب نمی‌فهمم. کمی می‌فهمم.", "Man fârsi-râ ḫub nemi~fahmam. Kami mi~fahmam.", "Farsçayı iyi anlamıyorum. Biraz anlıyorum."],
   ["Kenji", "نگران نباش! شما هم کمی آلمانی می‌فهمید؟", "Negarân nabâş! Şomâ ham kami Âlmâni mi~fahmid?", "Merak etme! Sen de biraz Almanca anlıyor musun?"],
   ["Sara", "نه، آلمانی بلد نیستم. زبان من عربی است.", "Na, Âlmâni balad nistam. Zabân-e man Arabi ast.", "Hayır, Almanca bilmiyorum. Benim dilim Arapça."],
   ["Kenji", "پس فارسی و انگلیسی؟", "Pas fârsi va Engelisi?", "O zaman Farsça ve İngilizce?"],
   ["Sara", "بله، انگلیسی را خوب می‌فهمم.", "Bale, Engelisi-râ ḫub mi~fahmam.", "Evet, İngilizceyi iyi anlarım."],
   ["Kenji", "عالی! ما می‌توانیم با هم تمرین کنیم.", "Âli! Mâ mi~tavânim bâ ham tamrin konim.", "Harika! Birlikte pratik yapabiliriz."],
   ["Sara", "بله، حتماً! در کتابخانه هر روز ساعت چهار هستم.", "Bale, hatmân! Dar ketâbḫâne har ruz sâ'at-e cahâr hastam.", "Evet, tabii! Kütüphanede her gün saat dörtte oluyorum."],
   ["Kenji", "پس فردا می‌بینمت. خداحافظ سارا!", "Pas fardâ mi~binamat. Ḫodâḫâfez Sara!", "O zaman öbür gün görüşürüz. Hoşça kal Sara!"],
   ["Sara", "خداحافظ کنجی! تا فردا.", "Ḫodâḫâfez Kenji! Tâ fardâ.", "Hoşça kal Kenji! Yarına kadar."]]}
 ],
 "esle": [
  ["شما اهل کجا هستید؟", "من اهل ایران هستم."],
  ["کدام زبان را حرف می‌زنید؟", "من فارسی حرف می‌زنم."],
  ["شما آلمانی حرف می‌زنید؟", "نه، فقط کمی آلمانی می‌فهمم."],
  ["او اهل کدام کشور است؟", "او اهل ژاپن است."],
  ["پایتخت ژاپن کجاست؟", "توکیو است."],
  ["شما هم اهل آمریکا هستید؟", "نه، من اهل چین هستم."]],
 "okuma": {"baslik": "زبان‌ها و کشورها", "baslikTr": "Diller ve Ülkeler", "paragraflar": [
  ["در کلاس فارسی، همه‌ی دانشجوها از کشورهای مختلف هستند. کلاس ما کوچک است و شانزده دانشجو دارد. هر دانشجو اهل یک کشور است. بعضی از آن‌ها اهل آلمان یا روسیه~اند و بعضی اهل ژاپن و چین هستند. همه‌ی ما در تهران زندگی می~کنیم و زبان فارسی یاد می~گیریم.",
   "Farsça sınıfımızdaki öğrencilerin hepsi farklı ülkelerden. Sınıfımız küçük ve on altı öğrencisi var. Her öğrenci bir ülkeli. Bazıları Almanya ya da Rusya'lı, bazıları Japonya ve Çin'li. Hepimiz Tahran'da yaşıyoruz ve Farsça öğreniyoruz."],
  ["سارا از لبنان است و زبان مادری‌اش عربی است. او کمی انگلیسی هم حرف می~زند، اما فارسی را تازه شروع کرده است. ایوان از روسیه است و زبان فارسی را از یک دوست یاد گرفته است. او می~گوید: «زبان فارسی شیرین است، اما فعل‌هایش در آخر جمله می~آیند.»",
   "Sara Lübnanlı ve ana dili Arapça. Biraz İngilizce de konuşuyor ama Farsçaya yeni başladı. İvan Rusya'lı ve Farsçayı bir arkadaşından öğrendi. Diyor ki: «Farsça tatlı bir dil, ama fiilleri cümlenin sonunda gelir.»"],
  ["امروز استاد دربارهٔ کشورها حرف زد. کنجی ژاپنی است و در توکیو زندگی می~کند. لی هم از چین است و در شانگهای درس می~خواند. تام از آمریکا است و زبان انگلیسی را خوب بلد است. استاد گفت: «هر کس زبانی را یاد بگیرد، دنیا را بهتر می~شناسد.» همه خندیدند.",
   "Bugün hoca ülkeler hakkında konuştu. Kenji Japon ve Tokyo'da yaşıyor. Li de Çin'den, Şanghay'da okuyor. Tom Amerikalı ve İngilizceyi iyi biliyor. Hoca dedi ki: «Her kim bir dili öğrenirse dünyayı daha iyi tanır.» Herkes güldü."]
 ], "sorular": [
  {"s": "کلاس فارسی چند دانشجو دارد؟", "tr": "Farsça sınıfında kaç öğrenci var?", "c": ["شانزده", "ده", "بیست"], "d": 0},
  {"s": "سارا از کجاست؟", "tr": "Sara nereli?", "c": ["لبنان", "روسیه", "آمریکا"], "d": 0},
  {"s": "ایوان زبان فارسی را از چه کسی یاد گرفته است؟", "tr": "İvan Farsçayı kimden öğrenmiş?", "c": ["از یک دوست", "از استاد", "در توکیو"], "d": 0},
  {"s": "کنجی در کدام شهر زندگی می‌کند؟", "tr": "Kenji hangi şehirde yaşıyor?", "c": ["توکیو", "شانگهای", "تهران"], "d": 0},
  {"s": "زبان فارسی به نظر سارا چطور است؟", "tr": "Sara'ya göre Farsça nasıl bir dil?", "c": ["شیرین", "سخت", "کوتاه"], "d": 0}]},
 "kur": [
  {"tr": "Ben İranlıyım.", "parca": ["من", "اهل ایران", "هستم."], "sahte": ["هستیم.", "است."]},
  {"tr": "Sen nerelisin?", "parca": ["تو", "اهل کجا", "هستی؟"], "sahte": ["هستم؟", "کجایی"]},
  {"tr": "Ben Almanyalı değilim.", "parca": ["من", "اهل آلمان", "نیستم."], "sahte": ["نیستی.", "اهل آلمانی"]},
  {"tr": "Biz Farsça konuşuyoruz.", "parca": ["ما", "فارسی", "حرف می‌زنیم."], "sahte": ["حرف می‌زنم.", "زبان"]},
  {"tr": "Evet, biraz Farsça anlıyorum.", "parca": ["بله،", "کمی فارسی", "می‌فهمم."], "sahte": ["نمی‌فهمم.", "کمی ترکی"]}],
 "kelimeler": [
  {"k": "کجا", "ok": "kojâ", "t": "soru zamiri", "tr": "nerede, nereye", "tanim": "جای چیزی یا کسی را می~پرسیم.", "tanimTr": "Bir şeyin ya da kişinin yerini sorarken kullanılır.", "ornek": "خانه‌ات کجاست؟", "ornekOk": "Ḫâne-at kojâst?", "ornekTr": "Evin nerede?"},
  {"k": "اهل", "ok": "ahl", "t": "isim", "tr": "nereli, … den olan", "tanim": "کسی که در یک شهر یا کشور به دنیا آمده یا آنجا زندگی می~کند.", "tanimTr": "Bir şehirde ya da ülkede doğan veya yaşayan kişi.", "ornek": "من اهل ایران هستم.", "ornekOk": "Man ahl-e Irân hastam.", "ornekTr": "Ben İranlıyım."},
  {"k": "ایران", "ok": "Irân", "t": "isim (özel)", "tr": "İran", "tanim": "پایتختش تهران است و زبانش فارسی است.", "tanimTr": "Başkenti Tahran, dili Farsça olan Asya ülkesi.", "ornek": "ایران کشور بزرگی است.", "ornekOk": "Irân keşvar-e bozorgi ast.", "ornekTr": "İran büyük bir ülkedir."},
  {"k": "آلمان", "ok": "Âlmân", "t": "isim (özel)", "tr": "Almanya", "tanim": "کشوری در اروپا که زبانش آلمانی است.", "tanimTr": "Avrupa'da, dili Almanca olan ülke.", "ornek": "آلمان در اروپا است.", "ornekOk": "Âlmân dar Orupâ ast.", "ornekTr": "Almanya Avrupa'dadır."},
  {"k": "روسیه", "ok": "Rusiye", "t": "isim (özel)", "tr": "Rusya", "tanim": "کشور بزرگی در شمال که پایتختش مسکو است.", "tanimTr": "Başkenti Moskova olan büyük, kuzey ülke.", "ornek": "روسیه زمستان سردی دارد.", "ornekOk": "Rusiye zemestân-e sardi dârad.", "ornekTr": "Rusya'nın soğuk bir kışı var."},
  {"k": "انگلیس", "ok": "Engelis", "t": "isim (özel)", "tr": "İngiltere", "tanim": "کشوری در جزیره‌ی بریتانیا که زبانش انگلیسی است.", "tanimTr": "Britanya Adası'nda, dili İngilizce olan ülke.", "ornek": "انگلیس کشور قدیمی است.", "ornekOk": "Engelis keşvar-e ğadimi ast.", "ornekTr": "İngiltere eski bir ülkedir."},
  {"k": "آمریکا", "ok": "Âmrikâ", "t": "isim (özel)", "tr": "Amerika", "tanim": "قاره‌ای بزرگ در غرب زمین که کشورهای زیادی دارد.", "tanimTr": "Dünyanın batısında, birçok ülkesi olan büyük kıta.", "ornek": "آمریکا قاره‌ی بزرگی است.", "ornekOk": "Âmrikâ qâre-ye bozorgi ast.", "ornekTr": "Amerika büyük bir kıtadır."},
  {"k": "ژاپن", "ok": "Žâpon", "t": "isim (özel)", "tr": "Japonya", "tanim": "کشوری در شرق آسیا که پایتختش توکیو است.", "tanimTr": "Doğu Asya'da, başkenti Tokyo olan ülke.", "ornek": "ژاپن جزیره‌ای است.", "ornekOk": "Žâpon jazire-i ast.", "ornekTr": "Japonya bir adadır."},
  {"k": "چین", "ok": "Çin", "t": "isim (özel)", "tr": "Çin", "tanim": "کشوری در شرق آسیا با جمعیت بسیار زیاد.", "tanimTr": "Doğu Asya'da, nüfusu çok fazla olan ülke.", "ornek": "چین کشور بزرگی است.", "ornekOk": "Çin keşvar-e bozorgi ast.", "ornekTr": "Çin büyük bir ülkedir."},
  {"k": "عراق", "ok": "Irâḳ", "t": "isim (özel)", "tr": "Irak", "tanim": "کشوری در غرب ایران که پایتختش بغداد است.", "tanimTr": "İran'ın batısında, başkenti Bağdat olan ülke.", "ornek": "عراق همسایه‌ی ایران است.", "ornekOk": "Irâḳ hamsâye-ye Irân ast.", "ornekTr": "Irak İran'ın komşusudur."},
  {"k": "ترکی", "ok": "Torki", "t": "isim", "tr": "Türkçe (dil)", "tanim": "زبانی که مردم ترکیه با آن حرف می~زنند.", "tanimTr": "Türkiye halkının konuştuğu dil.", "ornek": "ترکی زبان زیبایی است.", "ornekOk": "Torki zabân-e zibâyi ast.", "ornekTr": "Türkçe güzel bir dildir."},
  {"k": "انگلیسی", "ok": "Engelisi", "t": "sıfat / isim", "tr": "İngilizce", "tanim": "زبان مردم انگلیس، آمریکا و خیلی از کشورهای دیگر.", "tanimTr": "İngiltere, Amerika ve birçok ülkenin dili.", "ornek": "او انگلیسی حرف می‌زند.", "ornekOk": "U Engelisi harf mi~zanad.", "ornekTr": "O İngilizce konuşuyor."},
  {"k": "آلمانی", "ok": "Âlmâni", "t": "sıfat / isim", "tr": "Almanca, Alman", "tanim": "زبان مردم آلمان و کسی که اهل آلمان است.", "tanimTr": "Almanya'nın dili; Almanyalı olan kişi.", "ornek": "کتاب آلمانی دارم.", "ornekOk": "Ketâb-e Âlmâni dârum.", "ornekTr": "Almanca bir kitabım var."},
  {"k": "فارسی", "ok": "Fârsi", "t": "sıfat / isim", "tr": "Farsça, Farsça (dil)", "tanim": "زبان رسمی ایران، افغانستان و تاجیکستان.", "tanimTr": "İran, Afganistan ve Tacikistan'ın resmi dili.", "ornek": "فارسی زبان شیرینی است.", "ornekOk": "Fârsi zabân-e şirini ast.", "ornekTr": "Farsça tatlı bir dildir."},
  {"k": "بله", "ok": "Bale", "t": "ünlem", "tr": "evet", "tanim": "کلمه‌ای که وقتی موافق هستیم یا جواب مثبت می‌دهیم می‌گوییم.", "tanimTr": "Onayladığımızda ya da olumlu cevap verdiğimizde söylediğimiz kelime.", "ornek": "بله، من دانشجو هستم.", "ornekOk": "Bale, man dâneşcu hastam.", "ornekTr": "Evet, ben öğrenciyim."},
  {"k": "نه", "ok": "Na", "t": "ünlem", "tr": "hayır", "tanim": "کلمه‌ای که وقتی مخالف هستیم یا جواب منفی می‌دهیم می‌گوییم.", "tanimTr": "Katılmadığımızda ya da olumsuz cevap verdiğimizde söylediğimiz kelime.", "ornek": "نه، من خسته نیستم.", "ornekOk": "Na, man ḫaste nistam.", "ornekTr": "Hayır, yorgun değilim."},
  {"k": "کم", "ok": "Kam", "t": "sıfat / zarf", "tr": "az", "tanim": "چیزی که اندازه یا تعدادش کوچک است.", "tanimTr": "Miktarı ya da sayısı küçük olan şey.", "ornek": "چای کم است.", "ornekOk": "Çây kam ast.", "ornekTr": "Çay az."},
  {"k": "زیاد", "ok": "Ziyâd", "t": "sıfat / zarf", "tr": "çok", "tanim": "چیزی که اندازه یا تعدادش بزرگ است.", "tanimTr": "Miktarı ya da sayısı büyük olan şey.", "ornek": "کتاب زیاد دارم.", "ornekOk": "Ketâb-e ziyâd dârum.", "ornekTr": "Çok kitabım var."},
  {"k": "همسایه", "ok": "Hamsâye", "t": "isim", "tr": "komşu", "tanim": "کسی که خانه‌اش نزدیک خانه‌ی ماست.", "tanimTr": "Evi bizim evimize yakın olan kişi.", "ornek": "همسایه‌ی ما مهربان است.", "ornekOk": "Hamsâye-ye mâ mehrabân ast.", "ornekTr": "Komşumuz nazik."},
  {"k": "پایتخت", "ok": "Pâytaḫt", "t": "isim", "tr": "başkent", "tanim": "شهری که مرکز حکومت یک کشور است.", "tanimTr": "Bir ülkenin yönetim merkezi olan şehir.", "ornek": "تهران پایتخت ایران است.", "ornekOk": "Tehrân pâytaḫt-e Irân ast.", "ornekTr": "Tahran İran'ın başkentidir."}
 ],
 "hikaye": {"baslik": "گفت‌وگو در کلاس", "baslikTr": "Sınıfta Konuşma", "paragraflar": [
  ["امروز در کلاس فارسی، استاد کریمی از دانشجوها می~پرسد: «شما اهل کجا هستید؟» امره می~گوید: «من اهل ترکیه هستم. زبان ما ترکی است.» مریم هم می~گوید: «من اهل ایران هستم و پایتخت ایران تهران است. تهران شهر بزرگی است.» استاد می~گوید: «بله، خیلی خوب! نوبت بعدی است.»",
   "Bugün Farsça sınıfında Kerimî Hoca öğrencilere soruyor: «Nerelisiniz?» Emre diyor ki: «Ben Türkiyeliyim. Dilimiz Türkçe.» Meryem ise: «Ben İranlıyım ve İran'ın başkenti Tahran'dır. Tahran büyük bir şehir.» Hoca: «Evet, çok güzel! Sıra bir sonrakinde.»"],
  ["سارا از لبنان است. او می~گوید: «من اهل آلمان نیستم، اما زبان آلمانی را کم بلدم. کمی آلمانی می~فهمم.» ایوان از روسیه است و زیاد سرد را دوست دارد. او می~گوید: «روسیه کشور بزرگی است و زمستان آنجا زیاد سرد است.» همه می~خندند.",
   "Sara Lübnanlı. Diyor ki: «Ben Almanyalı değilim, ama Almancayı az biliyorum. Biraz Almanca anlıyorum.» İvan Rusyalı ve soğuğu çok seviyor. Diyor ki: «Rusya büyük bir ülke ve oradaki kış çok soğuk.» Herkes gülüyor."],
  ["علی از مشهد است و یک سال در انگلیس درس خوانده است. او می~گوید: «من ایرانی هستم، اما زبان انگلیسی را خوب حرف می~زنم.» کنجی از ژاپن است. او در توکیو زندگی می~کند و می~گوید: «ژاپن کشور زیبایی است، اما شلوغ است.» لی از چین است و یک کتاب آلمانی هم دارد.",
   "Ali Meşhedli ve bir yıl İngiltere'de okudu. Diyor ki: «Ben İranlıyım, ama İngilizceyi iyi konuşuyorum.» Kenji Japon. Tokyo'da yaşıyor ve diyor ki: «Japonya güzel bir ülke ama kalabalık.» Li Çinli ve bir Almanca kitabı da var."],
  ["تام از آمریکا است. او می~پرسد: «آیا شما هم فارسی حرف می~زنید؟» امره می~گوید: «نه، من هنوز فارسی حرف نمی~زنم، اما کم~کم یاد می~گیرم.» علی می~گوید: «اشکالی ندارد! خانه‌ی ما نزدیک خانه‌ی همسایه ما است و ما کمک می~کنیم.»",
   "Tom Amerikalı. Soruyor: «Siz de Farsça konuşuyor musunuz?» Emre diyor ki: «Hayır, henüz Farsça konuşmuyorum ama yavaş yavaş öğreniyorum.» Ali diyor ki: «Sorun değil! Bizim evimiz komşumuzun evine yakın ve yardım ediyoruz.»"],
  ["در آخر کلاس، استاد می~گوید: «امروز کشورهای زیادی را شناختیم. هر کس یک زبان جدید یاد بگیرد، دنیا برایش بزرگ‌تر می~شود.» بعد همه با هم عکس گرفتند. امره در خانه به کتابش نگاه کرد و نوشت: «اهل ترکیه هستم، اما حالا کمی فارسی بلدم.»",
   "Dersin sonunda hoca diyor ki: «Bugün birçok ülke tanıdık. Her kim yeni bir dil öğrenirse dünya onun için daha büyük olur.» Sonra hep birlikte fotoğraf çektirdik. Emre evde kitabına baktı ve yazdı: «Türkiyeliyim, ama artık biraz Farsça biliyorum.»"],
  ["بعد از کلاس، ما به کافه‌ی دانشگاه رفتیم. مریم گفت: «ترکی زبان زیبایی است؛ آن را خیلی دوست دارم.» امره خندید و گفت: «ممنون! فارسی هم زیبا است، اما کمی سخت است.» لی هم گفت: «در شانگهای زبان فارسی کم است، اما من هر روز تمرین می~کنم.»",
   "Dersten sonra üniversitenin kafesine gittik. Meryem dedi ki: «Türkçe güzel bir dil; onu çok seviyorum.» Emre güldü ve dedi ki: «Teşekkürler! Farsça da güzel ama biraz zor.» Li de dedi ki: «Şanghay'da Farsça az, ama ben her gün pratik yapıyorum.»"],
  ["امین از عراق است و در بغداد زندگی می~کرد. او می~گوید: «عراق همسایه‌ی ایران است و ما زبان فارسی را کم‌کم یاد می~گیریم.» امین کمی ترکی هم بلد است و خیلی خوشحال است.",
   "Emin Iraklı ve Bağdat'ta yaşıyordu. Diyor ki: «Irak İran'ın komşusu ve biz Farsçayı yavaş yavaş öğreniyoruz.» Emin biraz da Türkçe biliyor ve çok mutlu."],
  ["امروز ما زیاد یاد گرفتیم. فردا استاد کریمی یک نقشه‌ی بزرگ می~آورد و ما کشورها را روی آن پیدا می~کنیم. من منتظرم! شب به خانه رفتم و با خودم گفتم: زبان یعنی راه رسیدن به دیگران.",
   "Bugün çok şey öğrendik. Yarın Kerimî Hoca büyük bir harita getirecek ve ülkeleri üzerinde bulacağız. Sabırsızlanıyorum! Akşam eve gidince kendi kendime dedim ki: Dil, başkalarına ulaşmanın yoludur."]
 ], "sorular": [
  {"s": "امره اهل کجاست؟", "tr": "Emre nereli?", "c": ["اهل ترکیه است.", "اهل ایران است.", "اهل آلمان است."], "d": 0},
  {"s": "پایتخت ایران کجاست؟", "tr": "İran'ın başkenti neresi?", "c": ["تهران", "مشهد", "شیراز"], "d": 0},
  {"s": "سارا از کدام کشور است؟", "tr": "Sara hangi ülkeden?", "c": ["لبنان", "روسیه", "انگلیس"], "d": 0},
  {"s": "زمستان روسیه چطور است؟", "tr": "Rusya'nın kışı nasıl?", "c": ["زیاد سرد است", "خیلی گرم است", "کوتاه است"], "d": 0},
  {"s": "کنجی در کدام شهر زندگی می‌کند؟", "tr": "Kenji hangi şehirde yaşıyor?", "c": ["توکیو", "شانگهای", "تهران"], "d": 0},
  {"s": "تام از کدام کشور است؟", "tr": "Tom hangi ülkeden?", "c": ["آمریکا", "انگلیس", "چین"], "d": 0},
  {"s": "امره به تام چه می‌گوید؟", "tr": "Emre Tom'a ne diyor?", "c": ["هنوز فارسی حرف نمی‌زنم، اما یاد می‌گیرم.", "خیلی خوب حرف می‌زنم.", "زبان ترکی را نمی‌فهمم."], "d": 0}],
  "ozet": {"tr": "Sınıfta herkes nereli olduğunu söylüyor ve dillerini tanıtıyor.", "parca": ["امره", "اهل ترکیه است", "و کمی", "فارسی می‌فهمد."], "sahte": ["اهل آلمان", "نیستم."]}}
}

if __name__ == "__main__":
    yaz(U)
