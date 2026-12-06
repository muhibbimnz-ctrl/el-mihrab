# A1 Ünite 17 — Bedenim ve Sağlığım (درد می‌کند · حالم خوب نیست · کردن)
# Çalıştır: python3 tools/farsca/a1_17.py  →  data/farsca-ders/a1-17.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-17",
"giris": {"baslik": "Bedenim ve Sağlığım", "cumleler": [
 ["سرم درد می‌کند.", "Saram dard mi~konad.", "Başım ağrıyor."],
 ["حالم خوب نیست.", "Hâlam ḫub nist.", "Kendimi iyi hissetmiyorum."],
 ["دستم زخم شده است.", "Dastam zaḫm šode ast.", "Elim yaralandı."],
 ["پایم کمی می‌لرزد.", "Pâyam kami mi~larzad.", "Ayağım biraz titriyor."],
 ["دکتر دارو داد.", "Doktor dâru dâd.", "Doktor ilaç verdi."],
 ["چشم‌هایت را باز کن.", "Češm-hâyet-râ bâz kon.", "Gözlerini aç."]]},
"gramer": {
 "baslik": "Şikâyet: درد می‌کند ve حال",
 "aciklama": "Ağrı ve şikâyet, <span class='fa'>درد</span> ve <span class='fa'>کردن</span> ile kurulur: <span class='fa'>سرم درد می‌کند</span> = başım ağrıyor. Ağrıyan yer iyelik ekiyle belirtilir: <span class='fa'>دستم</span> = elim، <span class='fa'>پایم</span> = ayağım. Ağrı fiili <span class='fa'>می‌کند</span> ile çekimlenir.<br><br>Genel durum için <span class='fa'>حال</span> kelimesi kullanılır: <span class='fa'>حالم خوب است</span> = iyiyim، <span class='fa'>حالم خوب نیست</span> = iyi değilim.<br><br><b>Bileşik fiil:</b> <span class='fa'>کردن</span> ile yapılan fiiller çoktur: <span class='fa'>آسایش کردن</span> = dinlenmek، <span class='fa'>بررسی کردن</span> = muayene etmek.",
 "tablolar": [
  {"baslik": "Vücut bölümleri", "satirlar": [
   ["Farsça", "Okunuş", "Türkçe"],
   ["سر", "sar", "baş"],
   ["چشم", "češm", "göz"],
   ["دست", "dast", "el"],
   ["پا", "pâ", "ayak"],
   ["دهان", "dahân", "ağız"],
   ["شکم", "šekam", "karın"]]}
 ],
 "kartlar": [
  ["سرم درد می‌کند", "başım ağrıyor", "سرم درد می‌کند"],
  ["حالم خوب نیست", "iyi değilim", "حالم خوب نیست"],
  ["دکتر دارو داد", "doktor ilaç verdi", "دکتر دارو داد"],
  ["دستم زخم شده", "elim yaralandı", "دستم زخم شده"],
  ["آسایش کردن", "dinlenmek", "آسایش کردن"],
  ["سرگیجه دارم", "başım dönüyor", "سرگیجه دارم"]],
 "notlar": [
  "<b>Ağrı yeri:</b> Vücut bölümü iyelik ekiyle gelir: <span class='fa'>سرم</span>، <span class='fa'>دستم</span>. Ağrı fiili <span class='fa'>درد می‌کند</span> olarak kullanılır.",
  "<b>Sağlık konuşması:</b> <span class='fa'>حالت چطور است؟</span> = nasılsın؟ Cevap: <span class='fa'>خوبم</span> ya da <span class='fa'>خوب نیستم</span>."],
 "ornekler": [
  ["چشمم درد می‌کند.", "Češmam dard mi~konad.", "Gözüm ağrıyor."],
  ["شکمم درد می‌کند.", "Šekamam dard mi~konad.", "Karnım ağrıyor."],
  ["حالت چطور است؟", "Hâlat če-tor ast?", "Nasılsın?"],
  ["من حالم خوب است.", "Man hâlam ḫub ast.", "Ben iyiyim."],
  ["پایت را آسایش بده.", "Pâyat-râ âsâyeš bede.", "Ayağını dinlendir."],
  ["دندانم درد می‌کند.", "Dandânam dard mi~konad.", "Dişim ağrıyor."],
  ["دهانت را باز کن.", "Dahânat-râ bâz kon.", "Ağzını aç."],
  ["گلویم درد دارد.", "Golu-yam dard dârad.", "Boğazım ağrıyor."],
  ["او مریض شد.", "U mariḍ šod.", "O hastalandı."],
  ["دارو را بعد از غذا بخور.", "Dâru-râ bad az ḡazâ bḫor.", "İlacı yemekten sonra iç."]]},
 "bosluk": [
  {"s": "سرم ___ می‌کند.", "c": ["درد", "دارو", "بدن"], "d": 0, "tr": "Başım ağrıyor."},
  {"s": "حالم خوب ___.", "c": ["نیست", "نمی‌کند", "نیستم"], "d": 0, "tr": "İyi değilim."},
  {"s": "دکتر ___ داد.", "c": ["دارو", "درد", "زخم"], "d": 0, "tr": "Doktor ilaç verdi."},
  {"s": "دستم ___ شده است.", "c": ["زخم", "پا", "چشم"], "d": 0, "tr": "Elim yaralandı."},
  {"s": "کمی ___ کن.", "c": ["آسایش", "سرگیجه", "آمپول"], "d": 0, "tr": "Biraz dinlen."},
  {"s": "من ___ هستم.", "c": ["بیمار", "دارو", "زخم"], "d": 0, "tr": "Hastayım."}],
 "secim": [
  {"c": ["سرم درد می‌کند.", "سر من درد است."], "d": 0, "neden": "Ağrı için درد می‌کند"},
  {"c": ["دستم زخم شده است.", "دستم زخم کرده است."], "d": 0, "neden": "Yara için شدن"},
  {"c": ["حالم خوب است.", "حالم خوب هست."], "d": 0, "neden": "İyi durum için است"},
  {"c": ["شکمم درد دارد.", "شکمم درد می‌کند."], "d": 1, "neden": "İki biçim de doğru; ikincisi daha yaygın"},
  {"c": ["دارو را بخور.", "دارو را بخورد."], "d": 0, "neden": "Emir için ikinci tekil"},
  {"c": ["آسایش کردم.", "آسایش دادم."], "d": 0, "neden": "آسایش کردن fiili"}],
 "diyaloglar": [
  {"baslik": "Doktorda (Emre ve Doktor)", "durum": "Emre doktora başının ağrıdığını anlatıyor.",
   "kisiler": {"Emre": 0, "Doktor": 1}, "satirlar": [
   ["Emre", "سلام دکتر. حالم خوب نیست.", "Salâm doktor. Hâlam ḫub nist.", "Merhaba doktor. İyi değilim."],
   ["Doktor", "سلام. کجایت درد می‌کند؟", "Salâm. Kojâyat dard mi~konad?", "Merhaba. Neresi ağrıyor?"],
   ["Emre", "سرم درد می‌کند و کمی سرگیجه دارم.", "Saram dard mi~konad va kami sargije dârâm.", "Başım ağrıyor ve biraz başım dönüyor."],
   ["Doktor", "از کی شروع شد؟", "Az key šoru' šod?", "Ne zamandan beri?"],
   ["Emre", "از دیروز. شب هم خوب نخوابیدم.", "Az diruz. Šab ham ḫub naḫâbidam.", "Dünden beri. Gece de iyi uyuyamadım."],
   ["Doktor", "دهانت را باز کن. گلویت قرمز است.", "Dahânat-râ bâz kon. Golu-yat qermez ast.", "Ağzını aç. Boğazın kızarmış."],
   ["Emre", "آیا سرماخوردگی دارم؟", "Âyâ sarmâḫordegi dârom?", "Soğuk algınlığı mı var?"],
   ["Doktor", "بله، کمی. دارو می‌دهم و آسایش کن.", "Bale, kami. Dâru mi~dehem va âsâyeš kon.", "Evet, biraz. İlaç vereceğim, bir de dinlen."],
   ["Emre", "چند روز باید آسایش کنم؟", "Čand ruz bâyad âsâyeš konam?", "Kaç gün dinlenmeliyim?"],
   ["Doktor", "سه روز. آب زیاد بنوش.", "Se ruz. Âb-e ziyâd benuš.", "Üç gün. Bol su iç."],
   ["Emre", "ممنون دکتر. آمپول هم لازم است؟", "Mamnun doktor. Âmpul ham lâzem ast?", "Teşekkürler doktor. İğne de gerekiyor mu?"],
   ["Doktor", "نه، فقط دارو کافی است.", "Na, faqat dâru kâfi ast.", "Hayır, sadece ilaç yeterli."],
   ["Emre", "پس بروم دواخانه؟", "Pas beravam dvâḫâne?", "O zaman eczaneye gideyim mi?"],
   ["Doktor", "بله، و حالت بهتر می‌شود.", "Bale, va hâlat behtar mi~šavad.", "Evet, ve durumun düzelecek."]]},
  {"baslik": "Spor Yaralanması (Meryem ve Ali)", "durum": "Ali spor sırasında elini yaralıyor, Meryem ona yardım ediyor.",
   "kisiler": {"Meryem": 0, "Ali": 1}, "satirlar": [
   ["Meryem", "علی، دستت چه شده؟", "Ali, dastat če šode?", "Ali, elin ne oldu?"],
   ["Ali", "در فوتبال زمین خوردم و دستم زخم شد.", "Dar futbâl zamin ḫordam va dastam zaḫm šod.", "Futbolda yere düştüm ve elim yaralandı."],
   ["Meryem", "خون می‌آید! بیا بنشین.", "Ḫun mi~âyad! Biyâ bo-neşin.", "Kan geliyor! Gel otur."],
   ["Ali", "درد می‌کند، اما خیلی بد نیست.", "Dard mi~konad, ammâ ḫeyli bad nist.", "Acıyor, ama çok kötü değil."],
   ["Meryem", "دستت را بالا بگیر و آرام باش.", "Dastat-râ bâlâ begir va ârâm bâš.", "Elini yukarı kaldır ve sakin ol."],
   ["Ali", "حالم کمی بد است. سرم هم گیج می‌رود.", "Hâlam kami bad ast. Saram ham gij mi~ravad.", "Biraz kötüyüm. Başım da dönüyor."],
   ["Meryem", "پس آسایش کن. آب هم بخور.", "Pas âsâyeš kon. Âb ham bḫor.", "O zaman dinlen. Su da iç."],
   ["Ali", "باشد. دواخانه کجاست؟", "Bâšad. Dvâḫâne kojâst?", "Tamam. Eczane nerede?"],
   ["Meryem", "نزدیک ایستگاه اتوبوس است.", "Nazdik-e istgâh-e otobus ast.", "Otobüs durağının yakınında."],
   ["Ali", "پس با من بیا، لطفاً.", "Pas bâ man biyâ, lotfan.", "O zaman benimle gel, lütfen."],
   ["Meryem", "حتماً. اما اول دستت را بشوی.", "Hatmân. Ammâ avval dastat-râ bešuy.", "Elbette. Ama önce elini yıka."],
   ["Ali", "باشد، همین حالا.", "Bâšad, hamin hâlâ.", "Olur, hemen şimdi."],
   ["Meryem", "خوب شد. حالا بیا برویم.", "Ḫub šod. Hâlâ biyâ beravim.", "Güzel oldu. Şimdi gidelim."],
   ["Ali", "ممنونم، خیلی مهربانی.", "Mamnunam, ḫeyli mehrabân-i.", "Teşekkür ederim, çok naziksin."]]}
 ],
 "esle": [
  ["سرت درد می‌کند؟", "بله، سرم درد می‌کند."],
  ["حالت چطور است؟", "حالم خوب نیست."],
  ["دکتر چه داد؟", "دکتر دارو داد."],
  ["دستت چه شده؟", "دستم زخم شده است."],
  ["چشمت درد می‌کند؟", "نه، چشمم خوب است."],
  ["آسایش می‌کنی؟", "بله، من آسایش می‌کنم."]],
 "okuma": {"baslik": "Bir Sağlıklı Hafta", "baslikTr": "Sağlıklı Bir Hafta", "paragraflar": [
  ["این هفته حالم خوب نبود. صبح که بیدار شدم، سرم درد می‌کرد و گلویم هم خشک بود. مادرم گفت: «باید آسایش کنی و آب زیاد بنوشی.» من هم قبول کردم و در خانه ماندم.",
   "Bu hafta iyi değildim. Sabah uyandığımda başım ağrıyordu ve boğazım da kuruydu. Annem dedi ki: «Dinlenmeli ve bol su içmelisin.» Ben de kabul edip evde kaldım."],
  ["بعد از ظهر، دکتر آمد و مرا بررسی کرد. او گفت: «دهانت را باز کن.» سپس دارو داد و گفت که آمپول لازم نیست. دکتر گفت: «تا سه روز دیگر بهتر می‌شوی.»",
   "Öğleden sonra doktor geldi ve beni muayene etti. «Ağzını aç» dedi. Sonra ilaç verdi ve iğneye gerek olmadığını söyledi. Doktor, «Üç gün sonra daha iyi olursun» dedi."],
  ["در این مدت، دوستم علی برایم غذای گرم آورد. او پرسید: «چطور هستی؟» و من جواب دادم: «بهترم، اما پایم هنوز درد می‌کند.» علی لبخند زد و گفت که فردا دوباره می‌آید.",
   "Bu süre içinde arkadaşım Ali bana sıcak yemek getirdi. «Nasılsın?» diye sordu ve ben dedim ki: «Daha iyiyim, ama ayağım hâlâ ağrıyor.» Ali gülümsedi ve yarın yeniden geleceğini söyledi."],
  ["پنجشنبه، حالم بهتر شد و توانستم کمی گردش کنم. سرگیجه‌ام رفت و دیگر حرارت نداشتم. مادرم گفت: «خوب شد که به آسایش گوش دادی.» من هم خندیدم و گفتم که بیماری درس خوبی بود.",
   "Perşembe günü kendimi daha iyi hissettim ve biraz gezebildim. Baş dönmem geçti ve artık ateşim yoktu. Annem dedi ki: «İyi oldu, dinlenmeye kulak verdin.» Ben de güldüm ve hastalığın güzel bir ders olduğunu söyledim."],
  ["بیماری گاهی به ما یاد می‌دهد که بدنمان را جدی بگیریم. تمرین، خواب کافی و غذای سالم، همه‌ی این‌ها کمک می‌کنند. اگر حالت خوب نیست، زود به دکتر مراجعه کن.",
   "Hastalık bazen bedenimizi ciddiye almayı öğretir. Spor, yeterli uyku ve sağlıklı yemek, hepsi yardımcı olur. Kendini iyi hissetmiyorsan, hemen doktora git."]
 ], "sorular": [
  {"s": "راوی صبح چه احساسی داشت؟", "tr": "Anlatıcı sabah nasıl hissediyordu?", "c": ["سرش درد می‌کرد", "خیلی شاد بود", "گرسنه نبود"], "d": 0},
  {"s": "دکتر بعد از ظهر چه کار کرد؟", "tr": "Doktor öğleden sonra ne yaptı?", "c": ["راوی را بررسی کرد", "به خانه رفت", "کتاب خواند"], "d": 0},
  {"s": "علی برای راوی چه آورد؟", "tr": "Ali anlatıcıya ne getirdi?", "c": ["غذای گرم", "دارو", "کتاب"], "d": 0},
  {"s": "راوی درباره‌ی بیماری چه گفت؟", "tr": "Anlatıcı hastalık hakkında ne dedi?", "c": ["درس خوبی بود", "خیلی خطرناک بود", "هیچ اثری نداشت"], "d": 0},
  {"s": "به نظر متن، برای سلامتی چه چیزی لازم است؟", "tr": "Metne göre sağlık için neler gerekir?", "c": ["تمرین، خواب کافی و غذای سالم", "فقط دارو", "کار زیاد"], "d": 0},
  {"s": "چه موقع راوی بهتر شد؟", "tr": "Anlatıcı ne zaman daha iyi oldu?", "c": ["پنجشنبه", "دوشنبه", "شنبه صبح"], "d": 0}]},

"kur": [
  {"tr": "Başım ağrıyor.", "parca": ["سرم", "درد", "می‌کند."], "sahte": ["دارو", "بخور"]},
  {"tr": "Doktor ilaç verdi.", "parca": ["دکتر", "دارو", "داد."], "sahte": ["درد", "زخم"]},
  {"tr": "Biraz dinlen.", "parca": ["کمی", "آسایش", "کن."], "sahte": ["آمپول", "گیج"]},
  {"tr": "Elim yaralandı.", "parca": ["دستم", "زخم", "شده است."], "sahte": ["پایم", "خون"]}],

"kelimeler": [
  {"k": "بدن", "ok": "beden", "t": "isim", "tr": "vücut", "tanim": "انسان یا حیوان، اندام‌های جسمش.", "tanimTr": "İnsan ya da hayvanın fiziksel gövdesi.", "ornek": "بدن من خسته است.", "ornekOk": "Bedan-e man ḫaste ast.", "ornekTr": "Vücudum yorgun."},
  {"k": "درد", "ok": "dard", "t": "isim", "tr": "ağrı", "tanim": "احساس ناراحت‌کننده‌ی بدنی.", "tanimTr": "Vücutta rahatsız edici his.", "ornek": "درد شدید دارم.", "ornekOk": "Dard-e şadid dârom.", "ornekTr": "Şiddetli ağrım var."},
  {"k": "زخم", "ok": "zaḫm", "t": "isim", "tr": "yara", "tanim": "آسیبی که روی پوست ایجاد می‌شود.", "tanimTr": "Deride oluşan yaralanma.", "ornek": "زخم کوچکی دارم.", "ornekOk": "Zaḫm-e kučeki dârom.", "ornekTr": "Küçük bir yaram var."},
  {"k": "دارو", "ok": "dâru", "t": "isim", "tr": "ilaç", "tanim": "برای درمان بیماری استفاده می‌شود.", "tanimTr": "Hastalığı tedavi etmek için kullanılan madde.", "ornek": "دارو را بخورید.", "ornekOk": "Dâru-râ bḫorid.", "ornekTr": "İlacı için."},
  {"k": "آمپول", "ok": "âmpul", "t": "isim", "tr": "iğne", "tanim": "دارویی که با سوزن در بدن تزریق می‌شود.", "tanimTr": "İğneyle vücuda verilen ilaç.", "ornek": "آمپول درد ندارد.", "ornekOk": "Âmpul dard nadârad.", "ornekTr": "İğne acıtmıyor."},
  {"k": "سرماخوردگی", "ok": "sarmâḫordegi", "t": "isim", "tr": "soğuk algınlığı", "tanim": "بیماری‌ای که با سرفه و آبریزش بینی همراه است.", "tanimTr": "Öksürük ve burun akıntısıyla gelen hastalık.", "ornek": "سرماخوردگی دارم.", "ornekOk": "Sarmâḫordegi dârom.", "ornekTr": "Soğuk algınlığım var."},
  {"k": "گلو", "ok": "golu", "t": "isim", "tr": "boğaz", "tanim": "بخش پشتی دهان و لوله‌ی غذا.", "tanimTr": "Ağzın arka kısmı ve yemek borusunun başı.", "ornek": "گلو خشک است.", "ornekOk": "Golu ḫošk ast.", "ornekTr": "Boğaz kuru."},
  {"k": "دندان", "ok": "dandân", "t": "isim", "tr": "diş", "tanim": "در دهان قرار دارد و غذا را می‌جود.", "tanimTr": "Ağızda bulunan ve yemeği çiğneyen sert organ.", "ornek": "دندان من درد می‌کند.", "ornekOk": "Dandân-e man dard mi~konad.", "ornekTr": "Dişim ağrıyor."},
  {"k": "شکم", "ok": "šekam", "t": "isim", "tr": "karın", "tanim": "بخش پایین تنه، زیر سینه.", "tanimTr": "Göğüs altından başlayan gövde kısmı.", "ornek": "شکم من درد دارد.", "ornekOk": "Šekam-e man dard dârad.", "ornekTr": "Karnım ağrıyor."},
  {"k": "بررسی", "ok": "barresi", "t": "isim", "tr": "muayene", "tanim": "بررسی بدن توسط طبیب.", "tanimTr": "Hekimin bedeni incelemesi.", "ornek": "بررسی‌ی کامل انجام شد.", "ornekOk": "Mo'âyene-ye kâmel ânjâm šod.", "ornekTr": "Tam muayene yapıldı."},
  {"k": "بیمار", "ok": "bimâr", "t": "sıfat", "tr": "hasta", "tanim": "کسی که بدنش سالم نیست.", "tanimTr": "Sağlıklı olmayan kişi.", "ornek": "او بیمار است.", "ornekOk": "U bimâr ast.", "ornekTr": "O hasta."},
  {"k": "آسایش", "ok": "âsâyeš", "t": "isim", "tr": "dinlenme", "tanim": "بعد از کار یا بیماری آرام گرفتن.", "tanimTr": "Yorgunluktan ya da hastalıktan sonra dinlenmek.", "ornek": "آسایش لازم است.", "ornekOk": "Âsâyeš lâzem ast.", "ornekTr": "Dinlenmek gerekli."},
  {"k": "خون", "ok": "ḫun", "t": "isim", "tr": "kan", "tanim": "مایعی سرخ که در رگ‌ها جریان دارد.", "tanimTr": "Damarlarda dolaşan kırmızı sıvı.", "ornek": "خون از دستم آمد.", "ornekOk": "Ḫun az dastam âmad.", "ornekTr": "Elimden kan geldi."},
  {"k": "طبیب", "ok": "tabib", "t": "isim", "tr": "hekim", "tanim": "کسی که بیماری را درمان می‌کند.", "tanimTr": "Hastalıkları tedavi eden kişi.", "ornek": "طبیب آمد.", "ornekOk": "Tabib âmad.", "ornekTr": "Hekim geldi."},
  {"k": "دواخانه", "ok": "dvâḫâne", "t": "isim", "tr": "eczane", "tanim": "مکانی که دارو فروخته می‌شود.", "tanimTr": "İlaçların satıldığı yer.", "ornek": "دواخانه نزدیک است.", "ornekOk": "Dvâḫâne nazdik ast.", "ornekTr": "Eczane yakın."},
  {"k": "آرام", "ok": "ârâm", "t": "sıfat", "tr": "sakin", "tanim": "بی‌سر و صدا و ساکت.", "tanimTr": "Sessiz ve durgun.", "ornek": "آرام باش.", "ornekOk": "Ârâm bâš.", "ornekTr": "Sakin ol."},
  {"k": "گیج", "ok": "gij", "t": "sıfat", "tr": "şaşkın", "tanim": "وقتی فکر و حال روشن نیست.", "tanimTr": "Düşüncenin ve durumun net olmadığı hal.", "ornek": "سرم گیج است.", "ornekOk": "Saram gij ast.", "ornekTr": "Başım dönüyor."},
  {"k": "حرارت", "ok": "harârat", "t": "isim", "tr": "ateş", "tanim": "وقتی بدن گرم می‌شود و بیمار است.", "tanimTr": "Vücut ısındığında ortaya çıkan hastalık belirtisi.", "ornek": "حرارت دارم.", "ornekOk": "Harârat dârom.", "ornekTr": "Ateşim var."},
  {"k": "تجویز", "ok": "tajviz", "t": "isim", "tr": "reçete", "tanim": "برگه‌ای که دارو‌های لازم را نوشته است.", "tanimTr": "Gerekli ilaçları yazan belge.", "ornek": "تجویز را بگیر.", "ornekOk": "Tajviz-râ begir.", "ornekTr": "Reçeteyi al."},
  {"k": "داروساز", "ok": "dârusâz", "t": "isim", "tr": "eczacı", "tanim": "کسی که در دواخانه دارو را می‌دهد.", "tanimTr": "Eczanede ilacı veren kişi.", "ornek": "داروساز مهربان است.", "ornekOk": "Dârusâz mehrabân ast.", "ornekTr": "Eczacı nazik."},
  {"k": "آش", "ok": "âš", "t": "isim", "tr": "çorba", "tanim": "غذای مایع و گرم.", "tanimTr": "Sıcak ve sulu yemek.", "ornek": "آش گرم بخور.", "ornekOk": "Âš-e garm bḫor.", "ornekTr": "Sıcak çorba iç."},
  {"k": "تمرین", "ok": "tamrin", "t": "isim", "tr": "spor", "tanim": "حرکت‌های بدنی برای سلامتی.", "tanimTr": "Sağlık için yapılan bedensel hareketler.", "ornek": "تمرین می‌کنم.", "ornekOk": "Tamrin mi~konam.", "ornekTr": "Spor yapıyorum."},
  {"k": "سرگیجه", "ok": "sargije", "t": "isim", "tr": "baş dönmesi", "tanim": "احساس چرخیدن سر.", "tanimTr": "Başın dönmesi hissi.", "ornek": "سرگیجه دارم.", "ornekOk": "Sargije dârom.", "ornekTr": "Başım dönüyor."}],

"hikaye": {"baslik": "Bir Hafta Hastalık", "baslikTr": "Hastalık Haftası", "paragraflar": [
  ["صبح زود از خواب بیدار شدم، اما بدن من خیلی خسته بود. سرم درد می‌کرد و گلو خشک بود. وقتی آینه را نگاه کردم، رنگم پریده بود. با خودم گفتم که این بیماری ساده نیست و باید به طبیب مراجعه کنم.",
   "Sabah erkenden uyandım ama vücudum çok yorgundu. Başım ağrıyordu ve boğazım kuruydu. Aynaya baktığımda rengim solgundu. Kendi kendime, bunun basit bir hastalık olmadığını ve doktora gitmem gerektiğini düşündüm."],
  ["مطب دکتر در خیابان اصلی بود. وقتی وارد شدم، منشی گفت که نوبت من کمی دیر است. بعد از نیم ساعت، طبیب مرا به اتاق بررسی برد. او برای آزمایش خون نمونه گرفت و گفت: «دهانت را باز کن.» سپس گلویم را با دقت بررسی کرد.",
   "Doktorun muayenehanesi ana caddedeydi. İçeri girdiğimde sekreter randevumun biraz geciktiğini söyledi. Yarım saat sonra hekim beni muayene odasına aldı. Kan tahlili için numune aldı ve «Ağzını aç» dedi. Sonra boğazımı dikkatle inceledi."],
  ["طبیب گفت که گلوی من ملتهب است و حرارت خفیف دارم. من گفتم که دیشب سرماخوردگی شدیدی داشتم و نتوانستم بخوابم. او پرسید: «درد شکم یا دندان هم داری؟» جواب دادم: «نه، فقط سرگیجه دارم و سرم گیج می‌رود.»",
   "Hekim boğazımın iltihaplı olduğunu ve hafif ateşim bulunduğunu söyledi. Ben de dün gece şiddetli bir soğuk algınlığı geçirdiğimi ve uyuyamadığımı anlattım. Hekim sordu: «Karın ağrın ya da diş ağrın var mı?» Cevap verdim: «Hayır, yalnızca başım dönüyor.»"],
  ["طبیب یک دارو برایم نوشت و گفت که آمپول لازم نیست. او گفت که باید سه روز آسایش کنم و آب زیاد بنوشم. من تجویز را گرفتم و به دواخانه رفتم. داروساز با مهربانی توضیح داد که دارو را بعد از غذا مصرف کنم.",
   "Hekim bana bir ilaç yazdı ve iğneye gerek olmadığını söyledi. Üç gün dinlenmem ve bol su içmem gerektiğini ekledi. Reçeteyi aldım ve eczaneye gittim. Eczacı nazikçe, ilacı yemekten sonra kullanmam gerektiğini anlattı."],
  ["در راه برگشت، کمی هوای تازه خوردم و احساس کردم بهتر شده‌ام. دوستم زنگ زد و پرسید: «حالت چطور است؟» گفتم: «هنوز خیلی خوب نیستم، اما امیدوارم زود خوب شوم.» او گفت که شب برایم آش گرم می‌آورد و این حرف مرا آرام کرد.",
   "Dönüşte biraz temiz hava aldım ve kendimi daha iyi hissettim. Arkadaşım aradı ve «Nasılsın?» diye sordu. Dedim ki: «Hâlâ pek iyi değilim, ama yakında iyileşmeyi umuyorum.» O, akşam bana sıcak çorba getireceğini söyledi ve bu söz beni rahatlattı."],
  ["سه روز بعد، زخم دستم بسته شد و حرارت من کاملاً رفت. من فهمیدم که سلامتی بزرگ‌ترین ثروت است. از آن روز، هر صبح تمرین می‌کنم و سعی دارم غذای سالم بخورم. طبیب هم گفت که این عادت‌ها بدن را قوی‌تر می‌کند.",
   "Üç gün sonra elimdeki yara kapandı ve ateşim tamamen geçti. Sağlığın en büyük servet olduğunu anladım. O günden beri her sabah spor yapıyor ve sağlıklı yemeye çalışıyorum. Hekim de bu alışkanlıkların bedeni daha güçlü kıldığını söyledi."],
  ["در این مدت، خانواده‌ام هم کنارم بودند. مادرم هر روز برایم چای تازه می‌آورد و پدرم با آرامش کنار تختم کتاب می‌خواند. برادرم هم با شوخی‌هایش روحیه‌ام را بالا می‌برد و می‌گفت که بیمار بودن هم گاهی فرصتی برای فکر کردن است. من فهمیدم که وقتی بیمار هستیم، محبت دیگران بسیار ارزشمند است. آن هفته، با وجود درد و خستگی، احساس آرامش عجیبی داشتم و امیدم هرگز کم نشد. شب‌ها هم صدای باران را می‌شنیدم و به روزهای خوب فکر می‌کردم.",
   "Bu süre içinde ailem de yanımdaydı. Annem her gün bana taze çay getiriyor, babam da yatağımın yanında sakince kitap okuyordu. Kardeşim şakalarıyla moralimi yükseltiyor ve hasta olmanın bazen düşünmek için bir fırsat da olduğunu söylüyordu. Hasta olduğumuzda başkalarının sevgisinin çok değerli olduğunu anladım. O hafta, acıya ve yorgunluğa rağmen tuhaf bir huzur hissettim ve umudum hiç azalmadı. Geceleri de yağmurun sesini duyuyor ve iyi günleri düşünüyordum."]
 ], "sorular": [
  {"s": "راوی صبح چه احساسی داشت؟", "tr": "Anlatıcı sabah nasıl hissediyordu?", "c": ["سرش درد می‌کرد و گلویش خشک بود", "خیلی شاد بود", "گرسنه نبود"], "d": 0},
  {"s": "مطب دکتر کجا بود؟", "tr": "Doktorun muayenehanesi neredeydi?", "c": ["در خیابان اصلی", "در خانه‌ی دوستش", "در دواخانه"], "d": 0},
  {"s": "طبیب برای آزمایش چه کرد؟", "tr": "Hekim tahlil için ne yaptı?", "c": ["از خون نمونه گرفت", "دارو را خورد", "آسایش داد"], "d": 0},
  {"s": "راوی چه چیزی را نداشت؟", "tr": "Anlatıcının olmayan şey neydi?", "c": ["درد شکم", "حرارت خفیف", "سرگیجه"], "d": 0},
  {"s": "داروساز چه گفت؟", "tr": "Eczacı ne söyledi?", "c": ["دارو را بعد از غذا مصرف کن", "آمپول بزن", "سه روز نخواب"], "d": 0},
  {"s": "راوی بعد از سه روز چه شد؟", "tr": "Anlatıcı üç gün sonra ne oldu?", "c": ["زخمش بسته شد و تبش رفت", "به کار رفت", "به سفر رفت"], "d": 0},
  {"s": "راوی از این بیماری چه آموخت؟", "tr": "Anlatıcı bu hastalıktan ne öğrendi?", "c": ["سلامتی بزرگ‌ترین ثروت است", "طبیب بی‌فایده است", "باید دارو نخورد"], "d": 0}],
  "ozet": {"tr": "Anlatıcı hastalandığında doktora gidiyor, ilaç alıyor ve birkaç gün sonra iyileşip sağlığın değerini anlıyor.", "parca": ["صبح زود از خواب بیدار شدم", "و باید به طبیب مراجعه کنم."], "sahte": ["سه روز دیگر", "هستم."]}}
}

if __name__ == "__main__":
    yaz(U)
