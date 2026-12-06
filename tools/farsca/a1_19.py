# A1 Ünite 19 — Kıyafet Alışverişi (karşılaştırma: ـتر … از · گران‌تر از)
# Çalıştır: python3 tools/farsca/a1_19.py  →  data/farsca-ders/a1-19.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-19",
"giris": {"baslik": "Kıyafet Alışverişi", "cumleler": [
 ["این پیراهن از آن بزرگ‌تر است.", "In pirâhan az ân bozorg-tar ast.", "Bu gömlek ondan daha büyük."],
 ["این کت گران‌تر از آن است.", "In kot gerân-tar az ân ast.", "Bu ceket ondan daha pahalı."],
 ["شلوار جین کمی تنگ است.", "Šalvâr-e jin kami tang ast.", "Kot pantolon biraz dar."],
 ["اندازه‌ی شما چند است؟", "Andâze-ye šomâ čand ast?", "Bedeniniz kaç?"],
 ["می‌توانم پرو کنم؟", "Mi~tavânam pro konam?", "Deneyebilir miyim?"],
 ["این رنگ روشن‌تر است.", "In reng rowšan-tar ast.", "Bu renk daha açık."]]},
"gramer": {
 "baslik": "Karşılaştırma: ـتر … از",
 "aciklama": "Sıfatın sonuna <span class='fa'>-تر</span> eklenir ve karşılaştırılan nesne <span class='fa'>از</span> ile gelir: <span class='fa'>این کت گران‌تر از آن است</span> = bu ceket ondan pahalı. Karşılaştırmada <span class='fa'>از</span> ile bağlanan ikinci nesne, ilkinden sonra gelir. Sıfat son hece kısa ise ek doğrudan eklenir: <span class='fa'>ارزان‌تر</span>، <span class='fa'>بزرگ‌تر</span>. Sıfat zaten <span class='fa'>ـه</span> ile bitiyorsa ek <span class='fa'>ـتر</span> olarak yazılır: <span class='fa'>ساده‌تر</span>.<br><br>Karşılaştırmada <span class='fa'>خیلی</span> ya da <span class='fa'>بسیار</span> kullanılmaz; yalnızca <span class='fa'>-تر</span> yeter. Eşitlik için <span class='fa'>مثل</span> kullanılır: <span class='fa'>این مثل آن است</span> = bu ona benziyor.<br><br>Yarım boşluk: <span class='fa'>بزرگ‌تر</span> = <span class='fa'>بزرگ~تر</span>.",
 "tablolar": [
  {"baslik": "Karşılaştırma örnekleri", "satirlar": [
   ["Sıfat", "Karşılaştırmalı", "Türkçe"],
   ["ارزان", "ارزان‌تر", "daha ucuz"],
   ["گران", "گران‌تر", "daha pahalı"],
   ["بزرگ", "بزرگ‌تر", "daha büyük"],
   ["کوچک", "کوچک‌تر", "daha küçük"],
   ["روشن", "روشن‌تر", "daha açık"],
   ["ساده", "ساده‌تر", "daha sade"]]}
 ],
 "kartlar": [
  ["این بزرگ‌تر است", "bu daha büyük", "این بزرگ‌تر است"],
  ["آن ارزان‌تر است", "o daha ucuz", "آن ارزان‌تر است"],
  ["گران‌تر از آن", "ondan daha pahalı", "گران‌تر از آن"],
  ["اندازه‌ی من", "benim bedenim", "اندازه‌ی من"],
  ["تنگ است", "dar", "تنگ است"],
  ["گشاد است", "bol", "گشاد است"]],
 "notlar": [
  "<b>Eşitlik:</b> <span class='fa'>مثل</span> ile kurulur: <span class='fa'>این پیراهن مثل آن است</span>.",
  "<b>Fiyat:</b> <span class='fa'>چند است؟</span> ya da <span class='fa'>قیمتش چند است؟</span> sorularıyla fiyat sorulur."],
 "ornekler": [
  ["این کفش از آن ارزان‌تر است.", "In kafš az ân arzân-tar ast.", "Bu ayakkabı ondan daha ucuz."],
  ["شهر ما از شهر شما بزرگ‌تر است.", "Šahr-e mâ az šahr-e šomâ bozorg-tar ast.", "Bizim şehir sizinkinden daha büyük."],
  ["رنگ آبی روشن‌تر از سبز است.", "Reng-e âbi rowšan-tar az sabz ast.", "Mavi renk yeşilden daha açık."],
  ["این پیراهن برای من تنگ است.", "In pirâhan barây-e man tang ast.", "Bu gömlek bana dar."],
  ["اندازه‌ی بزرگ‌تر دارید؟", "Andâze-ye bozorg-tar dârid?", "Daha büyük bedeni var mı?"],
  ["این مدل ساده‌تر است.", "In model sâde-tar ast.", "Bu model daha sade."],
  ["کت چرم گران‌تر از کت پشمی است.", "Kot-e čarm gerân-tar az kot-e pašmi ast.", "Deri ceket yün ceketten daha pahalı."],
  ["جوراب نخی گرم‌تر است.", "Javrâb-e naḫi garm-tar ast.", "Pamuklu çorap daha sıcak."],
  ["این دامن گشاد است.", "In dâman gošâd ast.", "Bu etek bol."],
  ["فروشگاه روبه‌روی بانک است.", "Foruškâh rube-ruye bânk ast.", "Mağaza bankanın karşısında."]]},
 "bosluk": [
  {"s": "این پیراهن از آن ___ است.", "c": ["بزرگ‌تر", "بزرگ", "بزرگ‌ترین"], "d": 0, "tr": "Bu gömlek ondan daha büyük."},
  {"s": "این کت ___ از آن است.", "c": ["گران‌تر", "گران", "گران‌ترین"], "d": 0, "tr": "Bu ceket ondan daha pahalı."},
  {"s": "شلوار جین ___ است.", "c": ["تنگ", "پشمی", "جیب"], "d": 0, "tr": "Kot pantolon dar."},
  {"s": "اندازه‌ی ___ چند است؟", "c": ["شما", "رنگ", "کت"], "d": 0, "tr": "Bedeniniz kaç?"},
  {"s": "این رنگ ___ است.", "c": ["روشن‌تر", "روشنایی", "روشن‌ترین"], "d": 0, "tr": "Bu renk daha açık."},
  {"s": "من ___ پرو کنم.", "c": ["می‌توانم", "گشاد", "جیب"], "d": 0, "tr": "Deneyebilirim."}],
 "secim": [
  {"c": ["این کت گران‌تر از آن است.", "این کت گران‌تر آن است."], "d": 0, "neden": "Karşılaştırmada از gerekir"},
  {"c": ["پیراهن ساده‌تر است.", "پیراهن ساده‌ترین است."], "d": 0, "neden": "İki nesne arasında -تر; -ترین üç ya da daha fazla için"},
  {"c": ["این کفش ارزان‌تر از آن است.", "این کفش ارزان‌تر است از آن."], "d": 0, "neden": "از sıfatın hemen ardından gelir"},
  {"c": ["اندازه‌ی من بزرگ‌تر است.", "اندازه من بزرگ‌تر است."], "d": 0, "neden": "İyelik ekini izafe ile yazmak daha doğru"},
  {"c": ["این مدل مثل آن است.", "این مدل از آن است."], "d": 0, "neden": "Eşitlik için مثل"},
  {"c": ["جوراب نخی گرم‌تر است.", "جوراب نخی گرم‌ترند."], "d": 0, "neden": "Tekil nesne için tekil fiil"}],
 "diyaloglar": [
  {"baslik": "Mağazada Gömlek (Müşteri ve Satıcı)", "durum": "Bir müşteri bayram için gömlek bakıyor ve bedenini deniyor.",
   "kisiler": {"Müşteri": 0, "Satıcı": 1}, "satirlar": [
   ["Müşteri", "سلام. این پیراهن چند است؟", "Salâm. In pirâhan čand ast?", "Merhaba. Bu gömlek kaç lira?"],
   ["Satıcı", "سلام. این پیراهن نخی است و قیمتش صد هزار تومان است.", "Salâm. In pirâhan naḫi ast va qeymatash sad hezâr toman ast.", "Merhaba. Bu pamuklu bir gömlek, fiyatı yüz bin tümen."],
   ["Müşteri", "آیا ارزان‌تر هم دارید؟", "Âyâ arzân-tar ham dârid?", "Daha ucuzu var mı?"],
   ["Satıcı", "بله، این مدل ساده‌تر است و کمی ارزان‌تر.", "Bale, in model sâde-tar ast va kami arzân-tar.", "Evet, bu model daha sade ve biraz daha ucuz."],
   ["Müşteri", "اندازه‌ی من ال است. می‌توانم پرو کنم؟", "Andâze-ye man el ast. Mi~tavânam pro konam?", "Bedenim L. Deneyebilir miyim?"],
   ["Satıcı", "البته، اتاق پرو آن طرف است.", "Albatte, otâq-e pro ân taraf ast.", "Tabii, deneme odası şurada."],
   ["Müşteri", "این پیراهن کمی تنگ است. اندازه‌ی بزرگ‌تر دارید؟", "In pirâhan kami tang ast. Andâze-ye bozorg-tar dârid?", "Bu gömlek biraz dar. Daha büyük bedeni var mı?"],
   ["Satıcı", "بله، این یکی بزرگ‌تر است. امتحان کنید.", "Bale, in yeki bozorg-tar ast. Emtehân konid.", "Evet, bu daha büyük. Deneyin."],
   ["Müşteri", "خیلی بهتر شد. رنگش از آن یکی روشن‌تر است.", "Ḫeyli behtar šod. Rangaš az ân yeki rowšan-tar ast.", "Çok daha iyi oldu. Rengi diğerinden daha açık."],
   ["Satıcı", "بله، این رنگ زیباتر است و برای عید مناسب‌تر.", "Bale, in reng zibâ-tar ast va barây-e 'id monâseb-tar.", "Evet, bu renk daha güzel ve bayram için daha uygun."],
   ["Müşteri", "پس قیمتش از پیراهن قبلی گران‌تر است؟", "Pas qeymatash az pirâhan-e qabli gerân-tar ast?", "Yani fiyatı öncekinden daha pahalı mı?"],
   ["Satıcı", "نه، فقط ده هزار تومان گران‌تر است.", "Na, faqat dah hezâr toman gerân-tar ast.", "Hayır, sadece on bin tümen daha pahalı."],
   ["Müşteri", "باشد. آن را می‌خرم.", "Bâšad. Ân-râ mi~ḫaram.", "Tamam. Onu alıyorum."],
   ["Satıcı", "ممنون. کارت یا نقد؟", "Mamnun. Kârt yâ naqd?", "Teşekkürler. Kartla mı nakit mi?"],
   ["Müşteri", "نقد. ممنون.", "Naqd. Mamnun.", "Nakit. Teşekkürler."]]},
  {"baslik": "Hediye Seçmek (Zahra ve Nima)", "durum": "Zahra ve Nima babaları için bir kıyafet seçiyorlar.",
   "kisiler": {"Zahra": 0, "Nima": 1}, "satirlar": [
   ["Zahra", "این کت را ببین. کدام بهتر است، این یا آن؟", "In kot-râ bebin. Kodâm behtar ast, in yâ ân?", "Şu ceketlere bak. Hangisi daha iyi, bu mu o mu?"],
   ["Nima", "این کت چرمی گران‌تر است، اما جنسش بهتر است.", "In kot-e čarmi gerân-tar ast, ammâ jensaš behtar ast.", "Bu deri ceket daha pahalı, ama kumaşı daha iyi."],
   ["Zahra", "آن کت پشمی ارزان‌تر است، اما گرم‌تر به نظر می‌رسد.", "Ân kot-e pašmi arzân-tar ast, ammâ garm-tar be nazar mi~resad.", "O yün ceket daha ucuz, ama daha sıcak görünüyor."],
   ["Nima", "به نظر من این کت از آن گرم‌تر است.", "Be nazar-e man in kot az ân garm-tar ast.", "Bence bu ceket ondan daha sıcak."],
   ["Zahra", "پس کدام را برای پدرت بگیریم؟", "Pas kodâm-râ barây-e pedaret bgirim?", "O zaman babana hangisini alalım?"],
   ["Nima", "برای پدرم کت پشمی بهتر است. او از چرم خوشش نمی‌آید.", "Barây-e pedaram kot-e pašmi behtar ast. U az čarm ḫoššaš nemi~âyad.", "Babam için yün ceket daha iyi. Deriden hoşlanmaz."],
   ["Zahra", "خوب شد. حالا جوراب را هم نگاه کنیم؟", "Ḫub šod. Hâlâ javrâb-râ ham negâh konim?", "İyi oldu. Şimdi çoraplara da bakalım mı?"],
   ["Nima", "جوراب نخی از جوراب پشمی سبک‌تر است.", "Javrâb-e naḫi az javrâb-e pašmi sabk-tar ast.", "Pamuklu çorap yün çoraptan daha hafiftir."],
   ["Zahra", "پدرم جوراب پشمی را دوست دارد. آن را بگیریم.", "Pedaram javrâb-e pašmi-râ dust dârad. Ân-râ bgirim.", "Babam yün çorabı sever. Onu alalım."],
   ["Nima", "باشد. این کت هم برای پدرم اندازه است؟", "Bâšad. In kot-ham barây-e pedaram andâze ast?", "Tamam. Bu ceket de babam için uygun mu?"],
   ["Zahra", "اندازه‌اش بزرگ‌تر از معمول است، اما برای او خوب است.", "Andâzeaš bozorg-tar az ma'mul ast, ammâ barây-e u ḫub ast.", "Bedeni normalden biraz büyük, ama ona uyar."],
   ["Nima", "پس کت پشمی را بگیریم و از فروشنده تشکر کنیم.", "Pas kot-e pašmi-râ bgirim va az foruše tašakkor konim.", "O zaman yün ceketi alalım ve satıcıya teşekkür edelim."],
   ["Zahra", "موافقم. بیا برویم.", "Muvâfeqam. Biyâ beravim.", "Katılıyorum. Gel gidelim."],
   ["Nima", "بیا، فروشگاه روبه‌روی است.", "Biyâ, foruškâh rube-ruye ast.", "Gel, mağaza tam karşıda."]]}
 ],
 "esle": [
  ["این پیراهن از آن بزرگ‌تر است؟", "بله، آن کوچک‌تر است."],
  ["کدام ارزان‌تر است؟", "این کت ارزان‌تر است."],
  ["اندازه‌ی شما چند است؟", "اندازه‌ی من ال است."],
  ["این شلوار تنگ است؟", "بله، کمی تنگ است."],
  ["رنگ آبی را دوست داری؟", "بله، از سبز روشن‌تر است."],
  ["کجا می‌توانم پرو کنم؟", "اتاق پرو آن طرف است."]],
 "okuma": {"baslik": "Bayram Alışverişi", "baslikTr": "Bayram Alışverişi", "paragraflar": [
  ["این هفته به فروشگاه لباس رفتم تا برای عید چیزی بخرم. فروشنده گفت: «این پیراهن نخی گرم‌تر از پیراهن پشمی است.» من هم قبول کردم و طرح راه‌راه را انتخاب کردم، چون گلدار کمی شلوغ بود.",
   "Bu hafta bayram için bir şeyler almak üzere giyim mağazasına gittim. Satıcı, «Bu pamuklu gömlek yün gömlekten daha sıcak» dedi. Ben de kabul ettim ve kalabalık olduğu için çizgili desenli olanı seçtim."],
  ["بعد، به بخش شلوار رفتم. شلوار جین کمی تنگ بود، اما شلوار پارچه‌ای گشاد بود و خیلی بزرگ‌تر به نظر می‌رسید. من آن را پرو کردم و از آینه نگاه کردم. اندازه‌ام درست بود.",
   "Sonra pantolon bölümüne geçtim. Kot pantolon biraz darydı, kumaş pantolon ise bol ve çok daha büyük görünüyordu. Onu denedim ve aynaya baktım. Bedenim tam uygundu."],
  ["در بخش کت، یک کت چرمی دیدم که از کت پشمی گران‌تر بود. فروشنده گفت که کیفیتش بهتر است. اما من کت ساده‌ی پشمی را ترجیح دادم، چون برای خانواده‌ام مناسب‌تر بود و قیمتش هم کمی ارزان‌تر بود.",
   "Ceket bölümünde yün ceketten daha pahalı bir deri ceket gördüm. Satıcı kalitesinin daha iyi olduğunu söyledi. Ama ben sade yün ceketi tercih ettim; ailem için daha uygundu ve fiyatı da biraz daha ucuzdu."],
  ["در پایان، یک پیراهن نخی و یک شلوار پارچه‌ای خریدم. هر دو از خرید قبلی‌ام ارزان‌تر بودند و راحت‌تر به نظر می‌رسیدند. فروشنده لبخند زد و گفت: «این مدل برای عید بسیار زیباست.» من هم خوشحال شدم که خوب خریدم.",
   "Sonunda bir pamuklu gömlek ve bir kumaş pantolon aldım. İkisi de önceki alışverişimden daha ucuzdu ve daha rahat görünüyordu. Satıcı gülümseyip, «Bu model bayram için çok güzel» dedi. Ben de iyi bir alışveriş yaptığım için mutlu oldum."],
  ["بعدها با دوستم به کافه رفتیم و درباره‌ی خریدهایمان حرف زدیم. او گفت که بهار امسال رنگ‌های روشن‌تر مد است و من موافق بودم. ما هر دو گفتیم که خرید لباس از خرید کفش آسان‌تر است، چون اندازه‌ها بهتر جور درمی‌آیند.",
   "Sonra arkadaşımla bir kafeye gittik ve alışverişlerimiz hakkında konuştuk. Bu bahar daha açık renklerin moda olduğunu söyledi ve ben de katıldım. İkimiz de kıyafet almanın ayakkabı almaktan daha kolay olduğunu söyledik, çünkü bedenler daha iyi oturuyor."]
 ], "sorular": [
  {"s": "فروشنده درباره‌ی پیراهن نخی چه گفت؟", "tr": "Satıcı pamuklu gömlek hakkında ne dedi?", "c": ["از پشمی گرم‌تر است", "از پشمی سبک‌تر است", "از پشمی ارزان‌تر نیست"], "d": 0},
  {"s": "شلوار پارچه‌ای چگونه بود؟", "tr": "Kumaş pantolon nasıldı?", "c": ["گشاد و بزرگ‌تر به نظر می‌رسید", "خیلی تنگ بود", "کوتاه بود"], "d": 0},
  {"s": "راوی کدام کت را انتخاب کرد؟", "tr": "Anlatıcı hangi ceketi seçti?", "c": ["کت پشمی ساده", "کت چرمی", "کت گلدار"], "d": 0},
  {"s": "چرا راوی کت پشمی را ترجیح داد؟", "tr": "Anlatıcı neden yün ceketi tercih etti?", "c": ["برای خانواده مناسب‌تر بود و ارزان‌تر بود", "کت چرمی تنگ بود", "کت چرمی زشت بود"], "d": 0},
  {"s": "دوستش درباره‌ی بهار چه گفت؟", "tr": "Arkadaşı bahar hakkında ne dedi?", "c": ["رنگ‌های روشن‌تر مد است", "رنگ‌های تیره مد است", "کفش‌ها گران‌تر است"], "d": 0},
  {"s": "راوی چه چیزهایی خرید؟", "tr": "Anlatıcı ne aldı?", "c": ["یک پیراهن نخی و یک شلوار پارچه‌ای", "یک کت چرمی و یک کلاه", "یک جوراب و یک دامن"], "d": 0}]},

 "kur": [
  {"tr": "Bu gömlek ondan daha büyük.", "parca": ["این", "پیراهن", "از", "آن", "بزرگ‌تر", "است."], "sahte": ["کوچک‌ترین", "بزرگ‌ترین"]},
  {"tr": "Bu ceket ondan daha pahalı.", "parca": ["این", "کت", "گران‌تر", "از", "آن", "است."], "sahte": ["گران‌ترین", "گرمی"]},
  {"tr": "Kot pantolon biraz dar.", "parca": ["شلوار", "جین", "کمی", "تنگ", "است."], "sahte": ["گشادتر", "جیب"]},
  {"tr": "Bu renk daha açık.", "parca": ["این", "رنگ", "روشن‌تر", "است."], "sahte": ["روشنایی", "تنگ"]}],

 "kelimeler": [
  {"k": "پیراهن", "ok": "pirâhan", "t": "isim", "tr": "gömlek", "tanim": "لباسی که روی تنه و بازوها می‌پوشند.", "tanimTr": "Gövdeye ve kollara giyilen üst giysi.", "ornek": "پیراهن نو خریدم.", "ornekOk": "Pirâhan-e no ḫaridam.", "ornekTr": "Yeni bir gömlek aldım."},
  {"k": "شلوار", "ok": "šalvâr", "t": "isim", "tr": "pantolon", "tanim": "لباسی که پاها را می‌پوشاند.", "tanimTr": "Bacakları örten giysi.", "ornek": "شلوار سیاه دارم.", "ornekOk": "Šalvâr-e siyâh dârem.", "ornekTr": "Siyah pantolonum var."},
  {"k": "کت", "ok": "kot", "t": "isim", "tr": "ceket", "tanim": "لباس روی که روی پیراهن پوشیده می‌شود.", "tanimTr": "Gömleğin üzerine giyilen dış giysi.", "ornek": "کت من نو است.", "ornekOk": "Kot-e man no ast.", "ornekTr": "Ceketim yeni."},
  {"k": "کلاه", "ok": "kolâh", "t": "isim", "tr": "şapka", "tanim": "چیزی که روی سر می‌گذارند.", "tanimTr": "Başa takılan şey.", "ornek": "کلاه قرمز داری؟", "ornekOk": "Kolâh-e qermez dâri?", "ornekTr": "Kırmızı şapkan var mı?"},
  {"k": "جوراب", "ok": "javrâb", "t": "isim", "tr": "çorap", "tanim": "لباسی که روی پا می‌پوشند.", "tanimTr": "Ayağa giyilen ince giysi.", "ornek": "جوراب نخی بخر.", "ornekOk": "Javrâb-e naḫi bḫar.", "ornekTr": "Pamuklu çorap al."},
  {"k": "دامن", "ok": "dâman", "t": "isim", "tr": "etek", "tanim": "لباس زنانه‌ای که از کمر تا پایین می‌آید.", "tanimTr": "Beldan aşağı uzanan giysi.", "ornek": "دامن بلند زیباست.", "ornekOk": "Dâman-e boland zibâst.", "ornekTr": "Uzun etek güzel."},
  {"k": "اندازه", "ok": "andâze", "t": "isim", "tr": "beden", "tanim": "میزان بزرگی یا کوچکی یک لباس.", "tanimTr": "Bir giysinin büyüklük ya da küçüklük ölçüsü.", "ornek": "اندازه‌ی من کوچک است.", "ornekOk": "Andâze-ye man kučak ast.", "ornekTr": "Benim bedenim küçük."},
  {"k": "چرم", "ok": "čarm", "t": "isim", "tr": "deri", "tanim": "پوست دباغی‌شده‌ی حیوان.", "tanimTr": "İşlenmiş hayvan derisi.", "ornek": "کیف چرم دارم.", "ornekOk": "Kif-e čarm dârem.", "ornekTr": "Deri çantam var."},
  {"k": "پشمی", "ok": "pašmi", "t": "sıfat", "tr": "yünlü", "tanim": "ساخته‌شده از پشم.", "tanimTr": "Yünden yapılmış.", "ornek": "کت پشمی گرم است.", "ornekOk": "Kot-e pašmi garm ast.", "ornekTr": "Yün ceket sıcak."},
  {"k": "نخی", "ok": "naḫi", "t": "sıfat", "tr": "pamuklu", "tanim": "ساخته‌شده از نخ یا پنبه.", "tanimTr": "İplik ya da pamuktan yapılmış.", "ornek": "پیراهن نخی راحت است.", "ornekOk": "Pirâhan-e naḫi râḩat ast.", "ornekTr": "Pamuklu gömlek rahat."},
  {"k": "ساده", "ok": "sâde", "t": "sıfat", "tr": "sade", "tanim": "بدون نقش و تزئین.", "tanimTr": "Süssüz, desensiz.", "ornek": "رنگ ساده را دوست دارم.", "ornekOk": "Reng-e sâde-râ dust dâram.", "ornekTr": "Sade rengi severim."},
  {"k": "راه‌راه", "ok": "râh-râh", "t": "sıfat", "tr": "çizgili", "tanim": "دارای خط‌های موازی.", "tanimTr": "Paralel çizgileri olan.", "ornek": "پیراهن راه‌راه دارم.", "ornekOk": "Pirâhan-e râh-râh dârem.", "ornekTr": "Çizgili gömleğim var."},
  {"k": "جیب", "ok": "jeyb", "t": "isim", "tr": "cep", "tanim": "بخشی از لباس برای گذاشتن چیزها.", "tanimTr": "Giysiye eklenmiş, eşya koymaya yarayan kısım.", "ornek": "جیب کت پر است.", "ornekOk": "Jeyb-e kot por ast.", "ornekTr": "Ceketin cebi dolu."},
  {"k": "پرو", "ok": "pro", "t": "isim", "tr": "deneme", "tanim": "امتحان کردن لباس روی بدن.", "tanimTr": "Giysiyi üzerine denemek.", "ornek": "پرو کردن لازم است.", "ornekOk": "Pro kardan lâzem ast.", "ornekTr": "Denemek gerekli."},
  {"k": "تنگ", "ok": "tang", "t": "sıfat", "tr": "dar", "tanim": "کم‌جا و باریک‌تر از اندازه‌ی بدن.", "tanimTr": "Bedene göre çok küçük, sıkı.", "ornek": "کفش تنگ است.", "ornekOk": "Kafš tang ast.", "ornekTr": "Ayakkabı dar."},
  {"k": "گشاد", "ok": "gošâd", "t": "sıfat", "tr": "bol", "tanim": "بزرگ‌تر از اندازه‌ی بدن.", "tanimTr": "Bedene göre çok geniş.", "ornek": "دامن گشاد است.", "ornekOk": "Dâman gošâd ast.", "ornekTr": "Etek bol."},
  {"k": "فروشگاه", "ok": "foruškâh", "t": "isim", "tr": "mağaza", "tanim": "مکانی که کالا فروخته می‌شود.", "tanimTr": "Ürünlerin satıldığı yer.", "ornek": "فروشگاه باز است.", "ornekOk": "Foruškâh bâz ast.", "ornekTr": "Mağaza açık."},
  {"k": "پارچه", "ok": "pârče", "t": "isim", "tr": "kumaş", "tanim": "ماده‌ای بافته‌شده برای دوختن لباس.", "tanimTr": "Giysi dikmek için dokunmuş madde.", "ornek": "پارچه نرم است.", "ornekOk": "Pârče narm ast.", "ornekTr": "Kumaş yumuşak."},
  {"k": "مدل", "ok": "model", "t": "isim", "tr": "model", "tanim": "شکل و طرح یک لباس.", "tanimTr": "Giysinin biçimi ve tasarımı.", "ornek": "این مدل جدید است.", "ornekOk": "In model-e jadid ast.", "ornekTr": "Bu model yeni."},
  {"k": "گلدار", "ok": "goldâr", "t": "sıfat", "tr": "çiçekli", "tanim": "دارای نقش گل.", "tanimTr": "Çiçek desenli.", "ornek": "پارچه‌ی گلدار زیباست.", "ornekOk": "Pârče-ye goldâr zibâst.", "ornekTr": "Çiçekli kumaş güzel."},
  {"k": "طرح", "ok": "ṭarḩ", "t": "isim", "tr": "desen", "tanim": "نقش یا شکلی که روی پارچه است.", "tanimTr": "Kumaşın üzerindeki şekil ya da desen.", "ornek": "طرح این پیراهن زیباست.", "ornekOk": "Ṭarḩ-e in pirâhan zibâst.", "ornekTr": "Bu gömleğin deseni güzel."}],

 "hikaye": {"baslik": "Bayram İçin Alışveriş", "baslikTr": "Bayram İçin Alışveriş", "paragraflar": [
  ["امروز به فروشگاه لباس رفتم تا یک پیراهن برای عید بخرم. فروشنده گفت: «این پیراهن نخی است و از آن پشمی گرم‌تر است.» من طرح گلدار را دوست داشتم، اما رنگش برای من کمی روشن بود. یک تی‌شرت ساده هم دیدم که قیمتش از آن بیشتر بود.",
   "Bugün bayram için bir gömlek almak üzere giyim mağazasına gittim. Satıcı, «Bu gömlek pamuklu ve yün olandan daha sıcak» dedi. Çiçekli deseni sevmiştim, ama rengi benim için biraz açıktı. Sade bir tişört de gördüm, fiyatı ondan daha yüksekti."],
  ["بعد، به بخش شلوار رفتم. شلوار جین کمی تنگ بود و شلوار پارچه‌ای گشاد به نظر می‌رسید. فروشنده گفت: «اندازه‌ی شما M است.» من پرو کردم و دیدم که این مدل خیلی بهتر است. کمی بزرگ‌تر به نظر می‌رسید، اما پارچه خوبی داشت.",
   "Sonra pantolon bölümüne gittim. Kot pantolon biraz dardı, kumaş pantolon ise bol görünüyordu. Satıcı, «Bedeniniz M» dedi. Denedim ve bu modelin çok daha iyi olduğunu gördüm. Biraz daha büyük görünüyordu, ama kumaşı iyiydi."],
  ["در بخش کت، یک کت چرم دیدم که جیب بزرگی داشت. قیمتش از کت پشمی بیشتر بود، اما کیفیتش خیلی بهتر به نظر می‌رسید. فروشنده گفت: «این کت گران‌ترین مدل مغازه است.» من کمی فکر کردم و به کت ساده‌ی پشمی نگاه کردم.",
   "Ceket bölümünde büyük bir cebi olan deri bir ceket gördüm. Fiyatı yün ceketten yüksekti, ama kalitesi çok daha iyi görünüyordu. Satıcı, «Bu ceket mağazanın en pahalı modeli» dedi. Biraz düşündüm ve sade yün ceketlere baktım."],
  ["در بخش جوراب و کلاه، یک کلاه قرمز دیدم و به خواهرم فکر کردم. او همیشه کلاه‌های بلند را دوست دارد. یک جوراب نخی هم برداشتم، چون سبک بود. فروشنده گفت که امروز جوراب‌ها تخفیف دارند و من خوشحال شدم.",
   "Çorap ve şapka bölümünde kırmızı bir şapka gördüm ve kız kardeşimi düşündüm. O her zaman uzun şapkaları sever. Hafif olduğu için bir pamuklu çorap da aldım. Satıcı, bugün çoraplarda indirim olduğunu söyledi ve ben sevindim."],
  ["در بخش دامن، یک دامن راه‌راه بود که زیبا به نظر می‌رسید. مدل آن از دامن گلدار ساده‌تر بود. من هنوز تصمیم نگرفته بودم، پس با دوستم تماس گرفتم. او گفت: «دامن راه‌راه برای تو بهتر است؛ این مدل ساده‌ترین و شیک‌ترین است.»",
   "Etek bölümünde çizgili bir etek vardı ve çok güzel görünüyordu. Modeli çiçekli eteğe göre daha sadeydi. Henüz karar vermemiştim, bu yüzden arkadaşımı aradım. «Çizgili etek sana daha iyi olur; bu model en sade ve en şık olanı» dedi."],
  ["در پایان، یک پیراهن نخی و یک شلوار پارچه‌ای خریدم. قیمت آن‌ها از کت چرمی ارزان‌تر بود، اما راحت‌تر بودند. فروشنده گفت: «هر چه بیشتر بپوشید، این پارچه‌ها نرم‌تر می‌شوند.» پیراهن برای عید زیباست و من خوشحال بودم که خوب خریدم.",
   "Sonunda bir pamuklu gömlek ve bir kumaş pantolon aldım. Fiyatları deri ceketten daha ucuzdu, ama daha rahatlardı. Satıcı, «Ne kadar çok giyerseniz, bu kumaşlar o kadar yumuşar» dedi. Gömlek bayram için çok güzel ve iyi bir alışveriş yaptığım için mutluydum."],
  ["وقتی از پرو بیرون آمدم، فروشنده گفت که اندازه این شلوار برای من دقیقاً درست است. کیفم را باز کردم و قیمت‌ها را حساب کردم. هزینه‌ام کمتر از آنچه فکر می‌کردم شد و همین باعث شد با خیال راحت خرید کنم. آن روز هم لباس خوب خریدم و هم وقت خوبی داشتم. من از خرید امروز راضی بودم، زیرا هم قیمت مناسب بود و هم کیفیت خوبی داشت. آن شلوار و آن پیراهن برای عید بسیار مناسب بودند.",
   "Denemeden çıktığımda satıcı, bu pantolonun bedeninin bana tam uyduğunu söyledi. Çantamı açtım ve fiyatları hesapladım. Harcamam düşündüğümden az oldu ve bu sayede rahat rahat alışveriş yaptım. O gün hem güzel bir kıyafet aldım hem de güzel vakit geçirdim. Bugünkü alışverişten memnundum, çünkü hem fiyat uygundu hem de kalite iyiydi. O pantolon ve o gömlek bayram için çok uygundu."]
 ], "sorular": [
  {"s": "راوی برای چه چیزی به فروشگاه رفت؟", "tr": "Anlatıcı mağazaya neden gitti?", "c": ["برای یک پیراهن عید", "برای کتاب", "برای کیف"], "d": 0},
  {"s": "شلوار پارچه‌ای چگونه به نظر می‌رسید؟", "tr": "Kumaş pantolon nasıl görünüyordu?", "c": ["گشاد و کمی بزرگ‌تر", "خیلی تنگ", "کوتاه"], "d": 0},
  {"s": "کت چرم درباره‌ی کیفیت چه بود؟", "tr": "Deri ceketin kalitesi nasıldı?", "c": ["بهتر به نظر می‌رسید", "بدتر بود", "کهنه بود"], "d": 0},
  {"s": "راوی برای خواهرش چه چیزی را به یاد آورد؟", "tr": "Anlatıcı kız kardeşi için neyi düşündü?", "c": ["کلاه‌های بلند", "کفش‌های سیاه", "کیف چرم"], "d": 0},
  {"s": "دامن راه‌راه چگونه بود؟", "tr": "Çizgili etek nasıldı?", "c": ["ساده‌تر از دامن گلدار", "گران‌تر از کت", "گشادتر از شلوار"], "d": 0},
  {"s": "راوی در پایان چه خرید؟", "tr": "Anlatıcı sonunda ne aldı?", "c": ["پیراهن نخی و شلوار پارچه‌ای", "کت چرمی و کلاه", "دامن و جوراب"], "d": 0},
  {"s": "فروشنده درباره‌ی پارچه‌ها چه گفت؟", "tr": "Satıcı kumaşlar hakkında ne dedi?", "c": ["هر چه بیشتر بپوشید نرم‌تر می‌شوند", "زود پاره می‌شوند", "رنگشان پاک می‌شود"], "d": 0}],
  "ozet": {"tr": "Anlatıcı bayram için gömlek, pantolon ve çorap bakıyor; kumaşları, bedenleri ve fiyatları karşılaştırıp iki parça alıyor.", "parca": ["امروز به فروشگاه لباس رفتم", "و یک پیراهن برای عید بخرم."], "sahte": ["دو هفته دیگر", "هستم."]}}
}

if __name__ == "__main__":
    yaz(U)
