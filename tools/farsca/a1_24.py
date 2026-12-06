# A1 Ünite 24 — Tahran'da Bir Gün (A1 tekrarı: است · izafe · را · şimdiki zaman · emir · geçmiş zaman)
# Çalıştır: python3 tools/farsca/a1_24.py  →  data/farsca-ders/a1-24.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-24",
"giris": {"baslik": "Tahran'da Bir Gün", "cumleler": [
 ["تهران شهر بزرگی است.", "Tehrân šahr-e bozorgi ast.", "Tahran büyük bir şehir."],
 ["من به میدان آزادی می‌روم.", "Man be meydân-e âzâdi mi~ravam.", "Azadi Meydanı'na gidiyorum."],
 ["کتاب را روی میز گذاشتم.", "Ketâb-râ ruy-e miz gozâštam.", "Kitabı masanın üstüne koydum."],
 ["برو، بیا، بخور، بنشین!", "Beru, biyâ, bḫor, beneşin!", "Git, gel, ye, otur!"],
 ["دیروز به موزه رفتم.", "Diruz be muze raftam.", "Dün müzeye gittim."],
 ["این خانه‌ی بزرگ مال کیست؟", "In ḫâne-ye bozorg mâl-e kist?", "Bu büyük ev kimin?"]]},
"gramer": {
 "baslik": "A1 Tekrarı: است · izafe · را · şimdiki zaman · emir · geçmiş zaman",
 "aciklama": "<b>است</b> (-dir/-dır): <span class='fa'>تهران شهر بزرگی است</span> = Tahran büyük bir şehirdir. Olumsuzu <span class='fa'>نیست</span>.<br><br><b>İzafe (-e):</b> İki isim arasında <span class='fa'>ـ</span> / <span class='fa'>ـه</span> / <span class='fa'>ـی</span> eki: <span class='fa'>خانه‌ی بزرگ</span> = büyük ev.<br><br><b>را:</b> Belirli nesnenin ardından gelir: <span class='fa'>کتاب را خواندم</span> = kitabı okudum.<br><br><b>Şimdiki zaman:</b> <span class='fa'>می‌</span> + şimdiki kök + şahıs eki: <span class='fa'>می‌روم</span>.<br><br><b>Emir:</b> İkinci tekil için kökün kendisi (<span class='fa'>برو، بیا، بخور</span>)، çoğul için kökün sonuna <span class='fa'>ـید</span> eklenir.<br><br><b>Geçmiş zaman:</b> Geçmiş kök + şahıs eki: <span class='fa'>رفتم، رفتی، رفت</span>. Olumsuzu <span class='fa'>ن</span> ile yapılır.",
 "tablolar": [
  {"baslik": "A1 kalıp özeti", "satirlar": [
   ["Konu", "Kalıp", "Örnek"],
   ["است", "isim + است", "تهران شهر بزرگی است"],
   ["izafe", "isim + ـی + isim", "خانه‌ی بزرگ"],
   ["را", "isim + را + fiil", "کتاب را خواندم"],
   ["Şimdiki", "می‌ + kök + ek", "می‌روم"],
   ["Emir", "kök (tekil) / kök + ـید", "برو / بروید"],
   ["Geçmiş", "geçmiş kök + ek", "رفتم"]]}
 ],
 "kartlar": [
  ["تهران شهر بزرگی است", "Tahran büyük bir şehir", "تهران شهر بزرگی است"],
  ["خانه‌ی بزرگ", "büyük ev", "خانه‌ی بزرگ"],
  ["کتاب را خواندم", "kitabı okudum", "کتاب را خواندم"],
  ["برو، بیا، بخور", "git, gel, ye", "برو، بیا، بخور"],
  ["دیروز رفتم", "dün gittim", "دیروز رفتم"],
  ["می‌روم", "gidiyorum", "می‌روم"]],
 "notlar": [
  "<b>Tekrar:</b> İzafe, <span class='fa'>را</span> ve <span class='fa'>است</span> bu ünitede birlikte kullanılır: <span class='fa'>این خانه‌ی بزرگ را دیدم</span>.",
  "<b>Emir ve olumsuz:</b> <span class='fa'>نرو</span> = gitme، <span class='fa'>نیا</span> = gelme."],
 "ornekler": [
  ["این کتاب خوب است.", "In ketâb ḫub ast.", "Bu kitap iyi."],
  ["مادر من آشپز خوبی است.", "Mâdar-e man āšpaz-e ḫubi ast.", "Annem iyi bir aşçı."],
  ["امروز به بازار می‌روم.", "Emruz be bâzâr mi~ravam.", "Bugün çarşıya gidiyorum."],
  ["بخور، غذا سرد می‌شود.", "Bḫor, ḡazâ sard mi~šavad.", "Ye, yemek soğuyor."],
  ["دیشب فیلم را دیدم.", "Dišab film-râ didam.", "Dün gece filmi izledim."],
  ["کتابم را گم نکن.", "Ketâbam-râ gom nakon.", "Kitabımı kaybetme."],
  ["شما کجا زندگی می‌کنید؟", "Šomâ kojâ zendegi mi~konid?", "Siz nerede yaşıyorsunuz?"],
  ["او دیروز به دانشگاه نرفت.", "U diruz be dânešgâh narraft.", "O dün üniversiteye gitmedi."],
  ["پدر این خانه کیست؟", "Pedar-e in ḫâne kist?", "Bu evin babası kim?"],
  ["بیا، با هم برویم.", "Biyâ, bâ ham beravim.", "Gel, birlikte gidelim."]]},
 "bosluk": [
  {"s": "تهران شهر بزرگی ___.", "c": ["است", "می‌روم", "رفتم"], "d": 0, "tr": "Tahran büyük bir şehirdir."},
  {"s": "من کتاب ___ خواندم.", "c": ["را", "است", "می‌روم"], "d": 0, "tr": "Kitabı okudum."},
  {"s": "امروز به بازار ___.", "c": ["می‌روم", "رفتم", "بروید"], "d": 0, "tr": "Bugün çarşıya gidiyorum."},
  {"s": "___، غذا را بخور!", "c": ["بیا", "رفتم", "کتاب"], "d": 0, "tr": "Gel, yemeği ye!"},
  {"s": "دیروز به موزه ___.", "c": ["رفتم", "می‌روم", "برو"], "d": 0, "tr": "Dün müzeye gittim."},
  {"s": "خانه‌ی ___ مال من است.", "c": ["بزرگ", "بزرگی", "بزرگم"], "d": 0, "tr": "Büyük ev benim."}],
 "secim": [
  {"c": ["تهران شهر بزرگی است.", "تهران شهر بزرگ است."], "d": 0, "neden": "است ile isim tamlaması: بزرگی"},
  {"c": ["کتاب را خواندم.", "کتاب خواندم را."], "d": 0, "neden": "را belirli nesneden sonra gelir"},
  {"c": ["برو!", "رو!"], "d": 0, "neden": "Emir: برو"},
  {"c": ["می‌روم", "می‌رفتم"], "d": 0, "neden": "Şimdiki zaman"},
  {"c": ["دیروز رفتم.", "دیروز می‌روم."], "d": 0, "neden": "Dün için geçmiş zaman"},
  {"c": ["نرو", "نروید"], "d": 0, "neden": "Tekil emir olumsuz: نرو"}],
 "diyaloglar": [
  {"baslik": "Tahran Gezisi (Zahra ve Ali)", "durum": "Zahra, Ali'ye Tahran'da yaptığı gezinin planını anlatıyor.",
   "kisiler": {"Zahra": 0, "Ali": 1}, "satirlar": [
   ["Zahra", "علی، تهران شهر بزرگی است. امروز کجا می‌روی؟", "Ali, Tehrân šahr-e bozorgi ast. Emruz kojâ mi~ravi?", "Ali, Tahran büyük bir şehir. Bugün nereye gidiyorsun?"],
   ["Ali", "به میدان آزادی می‌روم و بعد به برج آزادی.", "Be meydân-e âzâdi mi~ravam va ba'd be borj-e âzâdi.", "Azadi Meydanı'na gidip sonra Azadi Kulesi'ne gideceğim."],
   ["Zahra", "عالی است! دیروز من هم به بوستان رفتم.", "Âlî ast! Diruz man ham be bustân raftam.", "Harika! Dün ben de bahçeye gittim."],
   ["Ali", "کدام بوستان؟", "Kodâm bustân?", "Hangi bahçe?"],
   ["Zahra", "بوستان ملت. هوا خیلی خوب بود.", "Bustân-e mellat. Havâ ḫeyli ḫub bud.", "Millet Bahçesi. Hava çok güzeldi."],
   ["Ali", "آیا پرنده‌ها را هم دیدی؟", "Âyâ parande-hâ-râ ham didi?", "Kuşları da gördün mü?"],
   ["Zahra", "بله، یک پرنده‌ی زیبا روی درخت نشسته بود.", "Bale, yek parande-ye zibâ ruy-e deraḫt neşaste bud.", "Evet, ağacın üstünde güzel bir kuş oturuyordu."],
   ["Ali", "بیا، امروز با هم به کاخ گلستان برویم.", "Biyâ, emruz bâ ham be kâḫ-e golestân beravim.", "Gel, bugün birlikte Golestan Sarayı'na gidelim."],
   ["Zahra", "باشد. اما اول ناهار بخوریم.", "Bâšad. Ammâ avval nâhâr bḫorim.", "Tamam. Ama önce öğle yemeği yiyelim."],
   ["Ali", "یک کبابی خوب می‌شناسم. آنجا بخوریم.", "Yek kabâbi-ye ḫub mi~šenâsam. Ânjâ bḫorim.", "İyi bir kebapçı biliyorum. Orada yiyelim."],
   ["Zahra", "عالی است. کبابش را دوست دارم.", "Âlî ast. Kabâbaš-râ dust dâram.", "Harika. Kebabını seviyorum."],
   ["Ali", "پس نرو جای دیگر. همین‌جا بمان.", "Pas naro jâ-ye digar. Hamin-jâ bemân.", "O zaman başka yere gitme. Burada kal."],
   ["Zahra", "باشد، منتظرم.", "Bâšad, montazeram.", "Tamam, bekliyorum."],
   ["Ali", "ده دقیقه‌ی دیگر می‌آیم.", "Dah daqiqe-ye digar mi~âyam.", "On dakika sonra geliyorum."],
   ["Zahra", "خوب است. بیا تا با هم برویم.", "Ḫub ast. Biyâ tâ bâ ham beravim.", "Güzel. Gel de birlikte gidelim."]]},
  {"baslik": "Pasajda (Müşteri ve Satıcı)", "durum": "Bir müşteri pasajdaki dükkândan hediye alıyor.",
   "kisiler": {"Müşteri": 0, "Satıcı": 1}, "satirlar": [
   ["Müşteri", "سلام. این کتاب را دیدم. چند است؟", "Salâm. In ketâb-râ didam. Čand ast?", "Merhaba. Bu kitabı gördüm. Kaç para?"],
   ["Satıcı", "سلام. این کتاب خوب است و قیمتش صد هزار تومان است.", "Salâm. In ketâb ḫub ast va qeymatash sad hezâr toman ast.", "Merhaba. Bu kitap iyi, fiyatı yüz bin tümen."],
   ["Müşteri", "آن قلم را هم نشان بده.", "Ân qalam-râ ham nešân bede.", "Şu kalemi de göster."],
   ["Satıcı", "بفرمایید. این قلم از آن ارزان‌تر است.", "Befarmâyid. In qalam az ân arzân-tar ast.", "Buyurun. Bu kalem ondan daha ucuz."],
   ["Müşteri", "دیروز همین قلم را دیدم، اما گران بود.", "Diruz hamin qalam-râ didam, ammâ gerân bud.", "Dün bu kalemi gördüm, ama pahalıydı."],
   ["Satıcı", "امروز تخفیف داریم. بیا بگیر.", "Emruz tanfif dârim. Biyâ begir.", "Bugün indirimimiz var. Gel al."],
   ["Müşteri", "عالی است. کتاب و قلم را با هم می‌خرم.", "Âlî ast. Ketâb va qalam-râ bâ ham mi~ḫaram.", "Harika. Kitabı ve kalemi birlikte alıyorum."],
   ["Satıcı", "حتماً. آیا کارت می‌دهید؟", "Hatmân. Âyâ kârt mi~dehid?", "Tabii. Kartla mı ödeyeceksiniz?"],
   ["Müşteri", "نه، نقد می‌دهم.", "Na, naqd mi~dehem.", "Hayır, nakit vereceğim."],
   ["Satıcı", "خوب است. این هم رسید شما.", "Ḫub ast. In ham rasid-e šomâ.", "Güzel. İşte fişiniz."],
   ["Müşteri", "ممنون. آیا این فروشگاه تا ساعت ده باز است؟", "Mamnun. Âyâ in foruškâh tâ sâat-e dah bâz ast?", "Teşekkürler. Bu mağaza saat ona kadar açık mı?"],
   ["Satıcı", "بله، تا ده شب باز است.", "Bale, tâ dah-e šab bâz ast.", "Evet, gece on'a kadar açığız."],
   ["Müşteri", "پس فردا دوباره می‌آیم.", "Pas fardâ dobâre mi~âyam.", "O zaman yarın yeniden geleceğim."],
   ["Satıcı", "خوش آمدید. منتظرتان هستیم.", "Ḫoš âmadid. Montazeretân hastim.", "Hoş geldiniz. Sizi bekleriz."]]}
 ],
 "esle": [
  ["تهران چگونه شهری است؟", "تهران شهر بزرگی است."],
  ["دیروز کجا رفتی؟", "دیروز به موزه رفتم."],
  ["امروز کجا می‌روی؟", "امروز به بازار می‌روم."],
  ["کتاب را کجا گذاشتی؟", "کتاب را روی میز گذاشتم."],
  ["چه کار کنم؟", "بیا، با هم برویم!"],
  ["این خانه مال کیست؟", "این خانه‌ی بزرگ مال ما است."]],
 "okuma": {"baslik": "Tahran'da Bir Hafta", "baslikTr": "Tahran'da Bir Hafta", "paragraflar": [
  ["این هفته به تهران رفتم. تهران شهر بزرگی است و جمعیت زیادی دارد. اولین روز، به میدان آزادی رفتم و از آنجا عکس گرفتم. هوا هم خوب بود و مردم مهربان.",
   "Bu hafta Tahran'a gittim. Tahran büyük bir şehir ve çok kalabalık. İlk gün Azadi Meydanı'na gittim ve oradan fotoğraf çektim. Hava da güzeldi ve insanlar nazikti."],
  ["روز دوم، برج آزادی را دیدم. از بالای برج، شهر را تماشا کردم. هوا روشن بود و آسمان آبی به نظر می‌رسید. دوستم گفت: «این برج را بیشتر دوست داشته باش!»",
   "İkinci gün Azadi Kulesi'ni gördüm. Kulenin tepesinden şehri seyrettim. Hava açıktı ve gökyüzü mavi görünüyordu. Arkadaşım, «Bu kuleyi daha çok sev!» dedi."],
  ["روز سوم به کاخ گلستان رفتم. کاخ قدیمی بود و باغ بزرگی داشت. آنجا عکس‌های زیادی گرفتم. زیباترین قسمت، تالار آینه‌کاری بود.",
   "Üçüncü gün Golestan Sarayı'na gittim. Saray eskiydi ve büyük bir bahçesi vardı. Orada çok fotoğraf çektim. En güzel kısım, ayna işlemeli salondu."],
  ["شب، با دوستم به یک کبابی رفتیم. او گفت: «بیا، امشب کباب بخوریم!» ما غذا خوردیم و درباره‌ی سفرهای آینده صحبت کردیم.",
   "Akşam arkadaşımla bir kebapçıya gittik. Dedi ki: «Gel, bu gece kebap yiyelim!» Yemek yedik ve gelecek seyahatler hakkında konuştuk."],
  ["در پایان سفر، یاد گرفتم که تهران پر از تجربه است. اگر فرصتی داشته باشی، یک بار به آنجا برو. تو هم از دیدن آن خوشحال می‌شوی. امیدوارم سفر بعدی‌ات هم همین‌قدر خوب باشد.",
   "Seyahatin sonunda Tahran'ın deneyimlerle dolu olduğunu öğrendim. Fırsatın olursa bir kez oraya git. Sen de görünce mutlu olursun. Bir sonraki yolculuğunun da bu kadar güzel olmasını umuyorum."]
 ], "sorular": [
  {"s": "تهران چگونه شهری است؟", "tr": "Tahran nasıl bir şehir?", "c": ["شهر بزرگی است", "شهر کوچکی است", "روستایی است"], "d": 0},
  {"s": "راوی اولین روز کجا رفت؟", "tr": "Anlatıcı ilk gün nereye gitti?", "c": ["میدان آزادی", "موزه", "کاخ"], "d": 0},
  {"s": "راوی روز دوم از بالای برج چه دید؟", "tr": "Anlatıcı ikinci gün kulenin tepesinden ne gördü?", "c": ["شهر را تماشا کرد", "دریا را دید", "کوه را دید"], "d": 0},
  {"s": "کاخ گلستان چگونه بود؟", "tr": "Golestan Sarayı nasıldı?", "c": ["قدیمی و با باغ بزرگ", "جدید و کوچک", "تازه ساخته‌شده"], "d": 0},
  {"s": "شب راوی کجا رفت؟", "tr": "Anlatıcı akşam nereye gitti?", "c": ["به یک کبابی", "به سینما", "به بازار"], "d": 0},
  {"s": "راوی چه چیزی را یاد گرفت؟", "tr": "Anlatıcı neyi öğrendi?", "c": ["تهران پر از تجربه است", "سفر خسته‌کننده است", "شهرها یکسان هستند"], "d": 0}]},

 "kur": [
  {"tr": "Tahran büyük bir şehirdir.", "parca": ["تهران", "شهر", "بزرگی", "است."], "sahte": ["رفتم", "بزرگ‌ترین"]},
  {"tr": "Kitabı masanın üstüne koydum.", "parca": ["کتاب", "را", "روی", "میز", "گذاشتم."], "sahte": ["گذاشتن", "میزم"]},
  {"tr": "Git, gel, ye.", "parca": ["برو", "بیا", "بخور."], "sahte": ["رفتم", "خوردم"]},
  {"tr": "Bu büyük ev kimin?", "parca": ["این", "خانه‌ی", "بزرگ", "مال", "کیست؟"], "sahte": ["بزرگی", "مالم"]}],

 "kelimeler": [
  {"k": "تهران", "ok": "tehrân", "t": "isim", "tr": "Tahran", "tanim": "پایتخت ایران.", "tanimTr": "İran'ın başkenti.", "ornek": "تهران بزرگ است.", "ornekOk": "Tehrân bozorg ast.", "ornekTr": "Tahran büyük."},
  {"k": "برج", "ok": "borj", "t": "isim", "tr": "kule", "tanim": "ساختمان بلند و باریک.", "tanimTr": "Yüksek ve ince yapı.", "ornek": "برج بلند است.", "ornekOk": "Borj boland ast.", "ornekTr": "Kule yüksek."},
  {"k": "بوستان", "ok": "bustân", "t": "isim", "tr": "park bahçe", "tanim": "باغ عمومی بزرگ.", "tanimTr": "Büyük kamusal bahçe.", "ornek": "بوستان سبز است.", "ornekOk": "Bustân sabz ast.", "ornekTr": "Bahçe yeşil."},
  {"k": "آثار", "ok": "âsâr", "t": "isim", "tr": "eserler", "tanim": "چیزهای ساخته‌شده‌ی گذشته.", "tanimTr": "Geçmişten kalan yapılar ve eserler.", "ornek": "آثار تاریخی دیدیم.", "ornekOk": "Âsâr-e târiḫi didim.", "ornekTr": "Tarihi eserler gördük."},
  {"k": "قصر", "ok": "qasr", "t": "isim", "tr": "saray", "tanim": "خانه‌ی بزرگ و زیبای شاه.", "tanimTr": "Büyük ve güzel kral evi.", "ornek": "قصر زیباست.", "ornekOk": "Qasr zibâst.", "ornekTr": "Saray güzel."},
  {"k": "کاخ", "ok": "kâḫ", "t": "isim", "tr": "saray", "tanim": "ساختمان بزرگ و باشکوه.", "tanimTr": "Büyük ve görkemli bina.", "ornek": "کاخ قدیمی است.", "ornekOk": "Kâḫ-e qadimi ast.", "ornekTr": "Saray eski."},
  {"k": "گلستان", "ok": "golestân", "t": "isim", "tr": "gülistan", "tanim": "جای پر از گل.", "tanimTr": "Çiçeklerle dolu yer.", "ornek": "گلستان زیباست.", "ornekOk": "Golestân zibâst.", "ornekTr": "Gülistan güzel."},
  {"k": "چایخانه", "ok": "čâyḫâne", "t": "isim", "tr": "çayhane", "tanim": "جایی که چای می‌نوشند.", "tanimTr": "Çay içilen yer.", "ornek": "چایخانه شلوغ است.", "ornekOk": "Čâyḫâne šolug ast.", "ornekTr": "Çayhane kalabalık."},
  {"k": "کبابی", "ok": "kabâbi", "t": "isim", "tr": "kebapçı", "tanim": "جایی که کباب می‌فروشند.", "tanimTr": "Kebap satılan yer.", "ornek": "کبابی خوب است.", "ornekOk": "Kabâbi ḫub ast.", "ornekTr": "Kebapçı iyi."},
  {"k": "پاساژ", "ok": "pâsâj", "t": "isim", "tr": "pasaj", "tanim": "مجموعه‌ای از مغازه‌ها در یک ساختمان.", "tanimTr": "Bir binada toplanmış dükkânlar.", "ornek": "پاساژ بزرگ است.", "ornekOk": "Pâsâj bozorg ast.", "ornekTr": "Pasaj büyük."},
  {"k": "پرنده", "ok": "parande", "t": "isim", "tr": "kuş", "tanim": "جانوری که بال دارد و پرواز می‌کند.", "tanimTr": "Kanatlı ve uçabilen hayvan.", "ornek": "پرنده آواز می‌خواند.", "ornekOk": "Parande âvâz mi~ḫânad.", "ornekTr": "Kuş şarkı söylüyor."},
  {"k": "میلیون", "ok": "milyon", "t": "sayı", "tr": "milyon", "tanim": "هزار هزار.", "tanimTr": "Bin bin.", "ornek": "میلیون نفر.", "ornekOk": "Milyon nafar.", "ornekTr": "Milyon kişi."},
  {"k": "رستوران", "ok": "resturân", "t": "isim", "tr": "restoran", "tanim": "جایی که غذا می‌فروشند.", "tanimTr": "Yemek satılan yer.", "ornek": "رستوران نزدیک است.", "ornekOk": "Resturân nazdik ast.", "ornekTr": "Restoran yakın."},
  {"k": "جمعیت", "ok": "jam'iyat", "t": "isim", "tr": "nüfus", "tanim": "تعداد مردم یک جا.", "tanimTr": "Bir yerdeki insan sayısı.", "ornek": "جمعیت شهر زیاد است.", "ornekOk": "Jam'iyat-e šahr ziyâd ast.", "ornekTr": "Şehrin nüfusu fazla."},
  {"k": "بلندی", "ok": "bolandi", "t": "isim", "tr": "yükseklik", "tanim": "فاصله‌ی بالای چیزی از زمین.", "tanimTr": "Bir şeyin yerden yüksekliği.", "ornek": "بلندی برج زیاد است.", "ornekOk": "Bolandi-ye borj ziyâd ast.", "ornekTr": "Kulenin yüksekliği fazla."},
  {"k": "سنگ", "ok": "sang", "t": "isim", "tr": "taş", "tanim": "ماده‌ی سخت طبیعی.", "tanimTr": "Doğal sert madde.", "ornek": "سنگ بزرگ است.", "ornekOk": "Sang bozorg ast.", "ornekTr": "Taş büyük."},
  {"k": "ساختمان", "ok": "sâḫtemân", "t": "isim", "tr": "bina", "tanim": "خانه‌ای بزرگ که برای کار یا زندگی ساخته می‌شود.", "tanimTr": "İş ya da yaşam için yapılmış büyük yapı.", "ornek": "ساختمان بلند است.", "ornekOk": "Sâḫtemân boland ast.", "ornekTr": "Bina yüksek."},
  {"k": "معماری", "ok": "me'mâri", "t": "isim", "tr": "mimari", "tanim": "هنر و علم ساختن بناها.", "tanimTr": "Yapı yapma sanatı ve bilimi.", "ornek": "معماری زیباست.", "ornekOk": "Me'mâri zibâst.", "ornekTr": "Mimari güzel."},
  {"k": "بام", "ok": "bâm", "t": "isim", "tr": "çatı", "tanim": "سقف بالای ساختمان.", "tanimTr": "Binanın üst kısmındaki düz üst yüzey.", "ornek": "روی بام رفتم.", "ornekOk": "Ruy-e bâm raftam.", "ornekTr": "Çatıya çıktım."},
  {"k": "آبشار", "ok": "âbšâr", "t": "isim", "tr": "şelale", "tanim": "آبی که از بلندی به پایین می‌ریزد.", "tanimTr": "Yüksekten aşağıya dökülen su.", "ornek": "آبشار زیباست.", "ornekOk": "Âbšâr zibâst.", "ornekTr": "Şelale güzel."}],

 "hikaye": {"baslik": "Tahran'da Bir Gün", "baslikTr": "Tahran'da Bir Gün", "paragraflar": [
  ["امروز صبح زود به تهران رسیدم. این شهر بزرگ است و جمعیت آن بیش از ده میلیون نفر است. از پنجره‌ی قطار، یک ساختمان بلند را دیدم و دلم می‌خواست همه‌ی شهر را ببینم.",
   "Bugün sabah erken Tahran'a vardım. Bu şehir büyük ve nüfusu on milyonun üzerinde. Trenin penceresinden yüksek bir bina gördüm ve tüm şehri görmek istedim."],
  ["اول به میدان آزادی رفتم. آنجا یک برج بلند بود و از بلندی آن، شهر را دیدم. من از بام برج عکس گرفتم و از معماری آن خیلی خوشم آمد.",
   "Önce Azadi Meydanı'na gittim. Orada yüksek bir kule vardı ve yüksekliğinden şehri gördüm. Kulenin çatısından fotoğraf çektim ve mimarisinden çok hoşlandım."],
  ["ظهر به بوستان رفتم. بوستان سبز و آرام بود و یک پرنده روی درخت نشسته بود. کنار آبشار کوچکی نشستم و کمی استراحت کردم. آرامش آن‌جا عالی بود و باغبان‌ها هم با لبخند به ما سلام کردند.",
   "Öğlen bir parka gittim. Park yeşil ve sakindi, ağacın üstünde bir kuş oturuyordu. Küçük bir şelalenin yanına oturup biraz dinlendim. Orada huzur harikaydı ve bahçıvanlar bize gülümseyerek selam verdi."],
  ["عصر به کاخ گلستان رفتم. این قصر قدیمی، باغ بزرگی دارد و آثار تاریخی زیادی در آن است. یک سنگ بزرگ هم جلوی ورودی بود که با دقت به آن نگاه کردم.",
   "Akşam Golestan Sarayı'na gittim. Bu eski saray büyük bir bahçeye sahip ve içinde çok sayıda tarihi eser var. Girişin önünde de büyük bir taş vardı; ona dikkatle baktım."],
  ["شب، به چایخانه کنار پاساژ رفتیم. دوستم گفت: «بیا، یک چای بنوشیم و بعد به کبابی برویم!» ما در رستوران کوچکی غذا خوردیم و درباره‌ی فردا حرف زدیم.",
   "Gece pasajın yanındaki çayhaneye gittik. Arkadaşım, «Gel, bir çay içelim, sonra da kebapçıya gidelim!» dedi. Küçük bir restoranda yemek yedik ve yarın hakkında konuştuk."],
  ["این روز برایم یادگار خوبی شد و از دیدن هر گوشه‌ی شهر لذت بردم. هر جا می‌رفتم، مردم با مهربانی راهنمایی‌ام می‌کردند. دیروز تهران را ندیده بودم، اما امروز شهری پر از تجربه را دیدم. بعضی شهرها با یک روز هم دلت را می‌برند.",
   "Bu gün benim için güzel bir anı oldu ve şehrin her köşesini görmekten zevk aldım. Gittiğim her yerde insanlar nazikçe bana yol gösterdi. Dün Tahran'ı görmemiştim, ama bugün deneyimlerle dolu bir şehir gördüm. Bazı şehirler bir günde bile insanın kalbini çalar."],
  ["امشب در خانه نشستم و روزم را مرور کردم. صبح به میدان رفته بودم، ظهر در بوستان بودم، عصر در کاخ و شب در شهر. این یک روز کامل بود و من از آن راضی هستم.",
   "Bu gece evde oturup gününü gözden geçirdim. Sabah meydandaydım, öğlen parkta, akşam sarayda ve gece şehirdeydim. Bu tam bir gündü ve bundan memnunum."],
  ["فردا هم می‌خواهم به بازار بروم و چیزهای کوچکی بخرم. بعد از آن برمی‌گردم و کمی درس می‌خوانم، چون امتحان دارم. زندگی همین است: کار، سفر و امید.",
   "Yarın da çarşıya gitmek ve küçük şeyler almak istiyorum. Sonra dönüp biraz ders çalışacağım, çünkü sınavım var. Hayat işte böyle: iş, seyahat ve umut."],
  ["در راه برگشت به هتل، یک پیرمرد مهربان از من پرسید: «آیا تهران را دوست داری؟» من گفتم: «بله، خیلی زیباست و مردمش مهربان هستند.» او لبخند زد و گفت که شهرش را همیشه دوست داشته است. آن شب فکر کردم که سفرهای کوچک هم می‌توانند بزرگ باشند. این گفتگوی کوتاه، روز مرا زیباتر کرد و آن را هرگز فراموش نمی‌کنم.",
   "Otele dönerken yaşlı nazik bir adam bana sordu: «Tahran'ı seviyor musun?» Ben, «Evet, çok güzel ve insanları nazik» dedim. Gülümsedi ve şehrini her zaman sevdiğini söyledi. O gece küçük seyahatlerin de büyük olabileceğini düşündüm. Bu kısa konuşma günümü güzelleştirdi ve onu asla unutmayacağım."]
 ], "sorular": [
  {"s": "راوی صبح کجا رسید؟", "tr": "Anlatıcı sabah nereye vardı?", "c": ["تهران", "کاخ", "بوستان"], "d": 0},
  {"s": "راوی از بام برج چه کرد؟", "tr": "Anlatıcı kulenin çatısında ne yaptı?", "c": ["عکس گرفت", "خوابید", "کتاب نوشت"], "d": 0},
  {"s": "راوی در بوستان کجا نشست؟", "tr": "Anlatıcı parkta nerede oturdu?", "c": ["کنار آبشار کوچک", "روی پل", "داخل کافه"], "d": 0},
  {"s": "کاخ گلستان چه ویژگی‌هایی داشت؟", "tr": "Golestan Sarayı'nın özellikleri neydi?", "c": ["باغ بزرگ و آثار تاریخی", "ساختمان جدید", "بدون باغ"], "d": 0},
  {"s": "شب دوستش چه گفت؟", "tr": "Gece arkadaşı ne dedi?", "c": ["بیا، یک چای بنوشیم", "برو خانه", "تنها بمان"], "d": 0},
  {"s": "راوی درباره‌ی فردا چه می‌خواهد بکند؟", "tr": "Anlatıcı yarın için ne yapmak istiyor?", "c": ["به بازار برود و کمی درس بخواند", "به کوه برود", "خانه را بفروشد"], "d": 0},
  {"s": "راوی زندگی را چگونه توصیف می‌کند؟", "tr": "Anlatıcı hayatı nasıl tarif ediyor?", "c": ["کار، سفر و امید", "فقط استراحت", "تنهایی"], "d": 0}],
  "ozet": {"tr": "Anlatıcı Tahran'da bir gün boyunca meydan, bahçe, saray ve çayhane gezisini anlatıyor; yarın için planlarını sıralıyor.", "parca": ["امروز صبح زود به تهران رسیدم", "و دلم می‌خواست همه‌اش را ببینم."], "sahte": ["دیروز شب", "بودم."]}}
}

if __name__ == "__main__":
    yaz(U)
