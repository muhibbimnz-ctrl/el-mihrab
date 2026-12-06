# A1 Ünite 23 — Yarın İçin Planlar (می‌خواهم + بـ + kök · istek kipine ilk adım)
# Çalıştır: python3 tools/farsca/a1_23.py  →  data/farsca-ders/a1-23.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-23",
"giris": {"baslik": "Yarın İçin Planlar", "cumleler": [
 ["فردا می‌خواهم زود بیدار شوم.", "Fardâ mi~ḫâham zud bidâr šavam.", "Yarın erken uyanmak istiyorum."],
 ["می‌خواهم به کتابخانه بروم.", "Mi~ḫâham be ketâbḫâne beravam.", "Kütüphaneye gitmek istiyorum."],
 ["باید امتحان را بخوانم.", "Bâyad emtehân-râ bḫânam.", "Sınavı çalışmalıyım."],
 ["می‌خواهی با من بیایی؟", "Mi~ḫâhi bâ man biyâyi?", "Benimle gelmek ister misin?"],
 ["امیدوارم که هوا خوب باشد.", "Omidvâram ke havâ ḫub bâšad.", "Umarım hava iyi olur."],
 ["می‌خواهم برای مهمان غذا بپزم.", "Mi~ḫâham barây-e mehmân ḡazâ bepazam.", "Misafir için yemek pişirmek istiyorum."]]},
"gramer": {
 "baslik": "می‌خواهم + بـ + kök (istek kipine ilk adım)",
 "aciklama": "Gelecek plan ve istek, <span class='fa'>می‌خواهم</span> (istiyorum) fiilinden sonra gelen <b>bi-eki</b> + <b>şimdiki zaman kökü</b> ile kurulur: <span class='fa'>می‌خواهم بروم</span> = gitmek istiyorum. Bu yapıya <b>istek (subjonktif) kipi</b> denir ve <span class='fa'>بـ</span> eki fiilin başına gelir.<br><br>Kökün şahıs ekleri: <span class='fa'>بروم، بروی، برود، برویم، بروید، بروند</span>. Örnek <span class='fa'>خواندن</span> için <span class='fa'>بخوانم</span>.<br><br><b>Not:</b> <span class='fa'>باید</span> (gerekir) de aynı kipi alır: <span class='fa'>باید بروم</span> = gitmeliyim. <span class='fa'>امیدوارم که</span> (umarım) ile cümle tamamlanır: <span class='fa'>امیدوارم که هوا خوب باشد</span>.",
 "tablolar": [
  {"baslik": "رفتن — istek kipi", "satirlar": [
   ["Şahıs", "Kök (istek)", "Örnek"],
   ["من", "بروم", "می‌خواهم بروم"],
   ["تو", "بروی", "می‌خواهی بروی"],
   ["او", "برود", "می‌خواهد برود"],
   ["ما", "برویم", "می‌خواهیم برویم"],
   ["شما", "بروید", "می‌خواهید بروید"],
   ["آن‌ها", "بروند", "می‌خواهند بروند"]]}
 ],
 "kartlar": [
  ["می‌خواهم بروم", "gitmek istiyorum", "می‌خواهم بروم"],
  ["باید بخوانم", "okumalıyım", "باید بخوانم"],
  ["امیدوارم که باشد", "umarım olur", "امیدوارم که باشد"],
  ["می‌خواهی بیایی؟", "gelmek ister misin?", "می‌خواهی بیایی؟"],
  ["زود بخوابم", "erken uyuyayım", "زود بخوابم"],
  ["آرزو دارم", "dileğim var", "آرزو دارم"]],
 "notlar": [
  "<b>Olumsuz:</b> <span class='fa'>ن</span> kökün başına gelir: <span class='fa'>نروم</span> = gitmeyeyim.",
  "<b>Dikkat:</b> İstek kipinde <span class='fa'>می‌خواهم</span> ile <span class='fa'>خواستن</span> fiili aynı anlamdadır; konuşma dilinde <span class='fa'>می‌خواهم</span> daha yaygındır."],
 "ornekler": [
  ["فردا می‌خواهم به بازار بروم.", "Fardâ mi~ḫâham be bâzâr beravam.", "Yarın çarşıya gitmek istiyorum."],
  ["می‌خواهم یک کتاب تازه بخوانم.", "Mi~ḫâham yek ketâb-e tâze bḫânam.", "Yeni bir kitap okumak istiyorum."],
  ["باید زود بخوابی.", "Bâyad zud bḫâbi.", "Erken yatmalısın."],
  ["امیدوارم که بتوانم بیایم.", "Omidvâram ke betavânam biyâyam.", "Gelebileceğimi umuyorum."],
  ["شما می‌خواهید چه بخورید؟", "Šomâ mi~ḫâhid če bḫorid?", "Ne yemek istersiniz?"],
  ["او می‌خواهد به خانه برگردد.", "U mi~ḫâhad be ḫâne bar-gardad.", "O eve dönmek istiyor."],
  ["باید نامه را بنویسم.", "Bâyad nâme-râ benevisam.", "Mektubu yazmalıyım."],
  ["می‌خواهیم فردا سفر کنیم.", "Mi~ḫâhim fardâ safar konim.", "Yarın seyahat etmek istiyoruz."],
  ["امیدوارم بتوانی بیایی.", "Omidvâram betavâni biyâyi.", "Gelebileceğini umuyorum."],
  ["می‌خواهم زودتر بیدار شوم.", "Mi~ḫâham zudtar bidâr šavam.", "Daha erken uyanmak istiyorum."]]},
 "bosluk": [
  {"s": "فردا می‌خواهم به کتابخانه ___.", "c": ["بروم", "رفتم", "رفته‌ام"], "d": 0, "tr": "Yarın kütüphaneye gitmek istiyorum."},
  {"s": "باید امتحان را ___.", "c": ["بخوانم", "خواندم", "خوانده‌ام"], "d": 0, "tr": "Sınavı çalışmalıyım."},
  {"s": "می‌خواهی با من ___؟", "c": ["بیایی", "آمدی", "آمدن"], "d": 0, "tr": "Benimle gelmek ister misin?"},
  {"s": "امیدوارم که هوا ___ باشد.", "c": ["خوب", "خوبی", "خوب‌تر"], "d": 0, "tr": "Umarım hava iyi olur."},
  {"s": "می‌خواهم برای مهمان غذا ___.", "c": ["بپزم", "پختم", "پخته‌ام"], "d": 0, "tr": "Misafir için yemek pişirmek istiyorum."},
  {"s": "او می‌خواهد به خانه ___.", "c": ["برگردد", "برگشت", "برگشته"], "d": 0, "tr": "O eve dönmek istiyor."}],
 "secim": [
  {"c": ["می‌خواهم بروم.", "می‌خواهم رفتم."], "d": 0, "neden": "İstek kipi: کök + شخص eki"},
  {"c": ["باید بخوانم.", "باید خواندم."], "d": 0, "neden": "باید ile istek kipi"},
  {"c": ["امیدوارم که بیایی.", "امیدوارم که آمدی."], "d": 0, "neden": "امیدوارم که ile istek kipi"},
  {"c": ["می‌خواهیم بپزیم.", "می‌خواهیم پختیم."], "d": 0, "neden": "Gelecek istek için istek kipi"},
  {"c": ["نروم", "نرفتم"], "d": 0, "neden": "Olumsuz istek: ن + kök"},
  {"c": ["می‌خواهد برود.", "می‌خواهد رفت."], "d": 0, "neden": "Üçüncü tekil: برود"}],
 "diyaloglar": [
  {"baslik": "Yarın Ne Yapalım? (Sara ve Ali)", "durum": "Sara ile Ali yarın için plan yapıyorlar.",
   "kisiler": {"Sara": 0, "Ali": 1}, "satirlar": [
   ["Sara", "علی، فردا می‌خواهی چه کار کنی؟", "Ali, fardâ mi~ḫâhi če kâr koni?", "Ali, yarın ne yapmak istiyorsun?"],
   ["Ali", "می‌خواهم به کتابخانه بروم و درس بخوانم.", "Mi~ḫâham be ketâbḫâne beravam va dars bḫânam.", "Kütüphaneye gidip ders çalışmak istiyorum."],
   ["Sara", "پس با من بیایی؟ امتحان داریم.", "Pas bâ man biyâyi? Emtehân dârim.", "O zaman benimle gelir misin? Sınavımız var."],
   ["Ali", "باشد. اما باید زود بیدار شوم.", "Bâšad. Ammâ bâyad zud bidâr šavam.", "Tamam. Ama erken uyanmalıyım."],
   ["Sara", "امیدوارم که هوا خوب باشد.", "Omidvâram ke havâ ḫub bâšad.", "Umarım hava iyi olur."],
   ["Ali", "من هم امیدوارم. کجا می‌خواهی بنشینی؟", "Man ham omidvâram. Kojâ mi~ḫâhi beneši?", "Ben de umuyorum. Nerede oturmak istersin?"],
   ["Sara", "کنار پنجره. آنجا آفتاب است.", "Kenâr-e panjare. Ânjâ âftâb ast.", "Pencerenin yanında. Orada güneş var."],
   ["Ali", "خوب است. بعد از درس، ناهار بخوریم؟", "Ḫub ast. Bad az dars, nâhâr bḫorim?", "Güzel. Dersten sonra öğle yemeği yiyelim mi?"],
   ["Sara", "بله، می‌خواهم یک ساندویچ بخورم.", "Bale, mi~ḫâham yek sândvič bḫoram.", "Evet, bir sandviç yemek istiyorum."],
   ["Ali", "من هم می‌خواهم برای تو یک آبمیوه بگیرم.", "Man ham mi~ḫâham barây-e to yek âb-mive bgiram.", "Ben de sana bir meyve suyu almak istiyorum."],
   ["Sara", "عالی است! بعدش به خانه برگردیم؟", "Âlî ast! Ba'dash be ḫâne bargardim?", "Harika! Sonra eve dönelim mi?"],
   ["Ali", "باشد. اما می‌خواهم امشب هم کمی درس بخوانم.", "Bâšad. Ammâ mi~ḫâham emšab ham kami dars bḫânam.", "Tamam. Ama bu gece de biraz ders çalışmak istiyorum."],
   ["Sara", "بسیار خوب. شب زود بخواب.", "Basiyâr ḫub. Šab zud bḫâb.", "Pekâlâ. Gece erken uyu."],
   ["Ali", "حتماً. امیدوارم که امتحان خوب باشد.", "Ḩatmân. Omidvâram ke emtehân ḫub bâšad.", "Elbette. Umarım sınav iyi geçer."]]},
  {"baslik": "Misafir Hazırlığı (Anne ve Kız)", "durum": "Anne ile kız, akşam gelecek misafir için neler yapacaklarını konuşuyorlar.",
   "kisiler": {"Anne": 0, "Kız": 1}, "satirlar": [
   ["Anne", "دخترم، امشب مهمان داریم. چه می‌خواهی بکنی؟", "Doḫtaram, emšab mehmân dârim. Če mi~ḫâhi bekoni?", "Kızım, bu akşam misafirimiz var. Ne yapmak istersin?"],
   ["Kız", "می‌خواهم کیک بپزم.", "Mi~ḫâham keyk bepazam.", "Kek pişirmek istiyorum."],
   ["Anne", "عالی است! آیا می‌توانی کمک کنی؟", "Âlî ast! Âyâ mi~tavâni komak koni?", "Harika! Yardım edebilir misin?"],
   ["Kız", "بله، می‌خواهم شیر و تخم‌مرغ را هم بگیرم.", "Bale, mi~ḫâham šir va toḫm-morḡ-râ ham bgiram.", "Evet, süt ve yumurtayı da almak istiyorum."],
   ["Anne", "باید از بقال هم چیزی بگیریم.", "Bâyad az baqqâl ham čizi bgirim.", "Bakkaldan da bir şeyler almalıyız."],
   ["Kız", "می‌خواهی من بروم؟", "Mi~ḫâhi man beravam?", "Ben gideyim mi?"],
   ["Anne", "بله، اما زود برگرد.", "Bale, ammâ zud bargard.", "Evet, ama çabuk dön."],
   ["Kız", "امیدوارم که بقال باز باشد.", "Omidvâram ke baqqâl bâz bâšad.", "Umarım bakkal açıktır."],
   ["Anne", "باید باز باشد. ساعت هفت شب است.", "Bâyad bâz bâšad. Sâat-e haft-e šab ast.", "Açık olmalı. Saat yedi."],
   ["Kız", "بعد از خرید، می‌خواهم میز را بچینم.", "Ba'd az ḫarid, mi~ḫâham miz-râ bečinam.", "Alışverişten sonra masayı kurmak istiyorum."],
   ["Anne", "خیلی خوب. من غذا را آماده می‌کنم.", "Ḫeyli ḫub. Man ḡazâ-râ âmâde mi~konam.", "Çok güzel. Ben yemeği hazırlarım."],
   ["Kız", "مهمانان کی می‌آیند؟", "Mehmânân key mi~âyand?", "Misafirler ne zaman gelecek?"],
   ["Anne", "ساعت هشت، امیدوارم به موقع برسند.", "Sâat-e haşt, omidvâram be moqe' beresand.", "Saat sekizde, umarım vaktinde gelirler."],
   ["Kız", "پس زود بروم و برگردم.", "Pas zud beravam va bargaram.", "O zaman çabuk gidip döneyim."],
   ["Anne", "آفرین دخترم!", "Âfarin doḫtaram!", "Aferin kızım!"]]}
 ],
 "esle": [
  ["فردا می‌خواهی چه کنی؟", "می‌خواهم به کتابخانه بروم."],
  ["باید چه کار کنی؟", "باید امتحان را بخوانم."],
  ["امیدواری هوا خوب باشد؟", "بله، امیدوارم که هوا خوب باشد."],
  ["می‌خواهی با من بیایی؟", "بله، می‌خواهم بیایم."],
  ["چه غذایی می‌خواهی بپزی؟", "می‌خواهم خورش سبزی بپزم."],
  ["کی به خانه برمی‌گردی؟", "می‌خواهم ساعت هفت برگردم."]],
 "okuma": {"baslik": "Yarın Planım", "baslikTr": "Yarın Planım", "paragraflar": [
  ["فردا می‌خواهم زود بیدار شوم. اول دندان‌هایم را بشویم و بعد صبحانه بخورم. آرزو دارم که هوا آفتابی باشد تا بتوانم بیرون بروم.",
   "Yarın erken kalkmak istiyorum. Önce dişlerimi fırçalayıp sonra kahvaltı etmek istiyorum. Dışarı çıkabilmek için havanın güneşli olmasını diliyorum."],
  ["صبح، به کتابخانه می‌روم تا کتاب تازه‌ای بگیرم. می‌خواهم یک کتاب درباره‌ی تاریخ بخوانم. ساعت ده با دوستم قرار دارم و از او کمک می‌خواهم. بعد از آن هم می‌خواهم کمی قدم بزنم. این برنامه را دوست دارم.",
   "Sabah kütüphaneye gidip yeni bir kitap almak istiyorum. Tarih hakkında bir kitap okumak istiyorum. Saat on'da arkadaşımla buluşacağım ve ondan yardım isteyeceğim. Ardından biraz yürümek istiyorum."],
  ["ظهر می‌خواهم برای خانواده غذا بپزم. می‌خواهم یک خورش سبزی بپزم، اما هنوز مطمئن نیستم که مادرم بیاید یا نه. او گفت: «اگر بخواهی، کمکت می‌کنم.»",
   "Öğlen aile için yemek pişirmek istiyorum. Bir sebzeli yemek pişirmek istiyorum, ama annemin gelip gelmeyeceğinden hâlâ emin değilim. Annem, «İstersen sana yardım ederim» dedi."],
  ["عصر، باید درس‌هایم را مرور کنم، چون امتحان دارم. امیدوارم که امتحان خوب باشد. بعد از درس، می‌خواهم یک فیلم کوتاه ببینم و کمی استراحت کنم.",
   "Akşam, sınavım olduğu için derslerimi tekrar etmeliyim. Sınavın iyi geçmesini umuyorum. Dersten sonra kısa bir film izleyip biraz dinlenmek istiyorum."],
  ["در آینده هم آرزوهای زیادی دارم. می‌خواهم سفر کنم، زبان فارسی را خوب یاد بگیرم و شغل خوبی پیدا کنم. می‌دانم که باید تلاش کنم و هر روز قدمی بردارم.",
   "Gelecekte de birçok dileğim var. Seyahat etmek, Farsçayı iyi öğrenmek ve iyi bir iş bulmak istiyorum. Bunun için çaba göstermem ve her gün adım atmam gerektiğini biliyorum."]
 ], "sorular": [
  {"s": "راوی فردا اول چه می‌خواهد بکند؟", "tr": "Anlatıcı yarın önce ne yapmak istiyor?", "c": ["دندان‌هایش را بشوید", "به سفر برود", "کتاب بنویسد"], "d": 0},
  {"s": "راوی ساعت ده با چه کسی قرار دارد؟", "tr": "Anlatıcı saat on'da kiminle buluşacak?", "c": ["با دوستش", "با معلمش", "با مادرش"], "d": 0},
  {"s": "مادر چه گفت؟", "tr": "Anne ne dedi?", "c": ["اگر بخواهی کمکت می‌کنم", "غذا نپز", "تنها بمان"], "d": 0},
  {"s": "راوی عصر باید چه کار کند؟", "tr": "Anlatıcı akşam ne yapmalı?", "c": ["درس‌ها را مرور کند", "خرید کند", "به مهمانی برود"], "d": 0},
  {"s": "راوی چه آرزویی دارد؟", "tr": "Anlatıcının dileği nedir?", "c": ["سفر کند و زبان فارسی را یاد بگیرد", "خانه بخرد", "خواننده شود"], "d": 0},
  {"s": "راوی درباره‌ی آینده چه می‌داند؟", "tr": "Anlatıcı gelecek hakkında ne biliyor?", "c": ["باید تلاش کند", "هیچ کاری نباید بکند", "همه چیز آسان است"], "d": 0}]},

 "kur": [
  {"tr": "Yarın kütüphaneye gitmek istiyorum.", "parca": ["فردا", "می‌خواهم", "به", "کتابخانه", "بروم."], "sahte": ["رفتم", "بروید"]},
  {"tr": "Sınavı çalışmalıyım.", "parca": ["باید", "امتحان", "را", "بخوانم."], "sahte": ["خواندم", "بخوانند"]},
  {"tr": "Umarım hava iyi olur.", "parca": ["امیدوارم", "که", "هوا", "خوب", "باشد."], "sahte": ["بودم", "خوبی"]},
  {"tr": "Benimle gelmek ister misin?", "parca": ["می‌خواهی", "با", "من", "بیایی؟"], "sahte": ["آمدی", "بیاید"]}],

 "kelimeler": [
  {"k": "بخرم", "ok": "bexaram", "t": "fiil", "tr": "alayım", "tanim": "خریدن در شکل istek kipi.", "tanimTr": "Satın almanın istek kipi.", "ornek": "می‌خواهم کتاب بخرم.", "ornekOk": "Mi~ḫâham ketâb bexaram.", "ornekTr": "Kitap almak istiyorum."},
  {"k": "بروم", "ok": "beravam", "t": "fiil", "tr": "gideyim", "tanim": "رفتن در شکل istek kipi.", "tanimTr": "Gitmenin istek kipi.", "ornek": "باید بروم.", "ornekOk": "Bâyad beravam.", "ornekTr": "Gitmeliyim."},
  {"k": "بنویسم", "ok": "benevisam", "t": "fiil", "tr": "yazayım", "tanim": "نوشتن در شکل istek kipi.", "tanimTr": "Yazmanın istek kipi.", "ornek": "نامه را بنویسم.", "ornekOk": "Nâme-râ benevisam.", "ornekTr": "Mektubu yazayım."},
  {"k": "بخوابم", "ok": "bḫâbam", "t": "fiil", "tr": "uyuyayım", "tanim": "خوابیدن در شکل istek kipi.", "tanimTr": "Uyumanın istek kipi.", "ornek": "زود بخوابم.", "ornekOk": "Zud bḫâbam.", "ornekTr": "Erken uyuyayım."},
  {"k": "بپزم", "ok": "bepazam", "t": "fiil", "tr": "pişireyim", "tanim": "پختن در شکل istek kipi.", "tanimTr": "Pişirmenin istek kipi.", "ornek": "غذا بپزم.", "ornekOk": "Ḡazâ bepazam.", "ornekTr": "Yemek pişireyim."},
  {"k": "ببینم", "ok": "bebinam", "t": "fiil", "tr": "göreyim", "tanim": "دیدن در شکل istek kipi.", "tanimTr": "Görmenin istek kipi.", "ornek": "او را ببینم.", "ornekOk": "U-râ bebinam.", "ornekTr": "Onu göreyim."},
  {"k": "بگیرم", "ok": "begiram", "t": "fiil", "tr": "alayım", "tanim": "گرفتن در شکل istek kipi.", "tanimTr": "Almanın istek kipi.", "ornek": "یک آبمیوه بگیرم.", "ornekOk": "Yek âb-mive begiram.", "ornekTr": "Bir meyve suyu alayım."},
  {"k": "بشویم", "ok": "bešuyam", "t": "fiil", "tr": "yıkayayım", "tanim": "شستن در شکل istek kipi.", "tanimTr": "Yıkamanın istek kipi.", "ornek": "دست‌هایم را بشویم.", "ornekOk": "Dastehâyam-râ bešuyam.", "ornekTr": "Ellerimi yıkayayım."},
  {"k": "بخوانم", "ok": "bexânam", "t": "fiil", "tr": "okuyayım", "tanim": "خواندن در شکل istek kipi.", "tanimTr": "Okumanın istek kipi.", "ornek": "کتاب بخوانم.", "ornekOk": "Ketâb bexânam.", "ornekTr": "Kitap okuyayım."},
  {"k": "بیایم", "ok": "biyâyam", "t": "fiil", "tr": "geleyim", "tanim": "آمدن در شکل istek kipi.", "tanimTr": "Gelmenin istek kipi.", "ornek": "امیدوارم بیایم.", "ornekOk": "Omidvâram biyâyam.", "ornekTr": "Gelebileyim diye umuyorum."},
  {"k": "کتاب‌فروشی", "ok": "ketâb-foruši", "t": "isim", "tr": "kitapçı", "tanim": "جایی که کتاب می‌فروشند.", "tanimTr": "Kitap satılan yer.", "ornek": "کتاب‌فروشی بزرگ است.", "ornekOk": "Ketâb-foruši bozorg ast.", "ornekTr": "Kitapçı büyük."},
  {"k": "مهمان", "ok": "mehmân", "t": "isim", "tr": "misafir", "tanim": "کسی که به خانه‌ی دیگری می‌آید.", "tanimTr": "Başkasının evine gelen kişi.", "ornek": "مهمان داریم.", "ornekOk": "Mehmân dârim.", "ornekTr": "Misafirimiz var."},
  {"k": "خیال", "ok": "ḫiyâl", "t": "isim", "tr": "niyet", "tanim": "تصمیمی که آدم برای انجام کاری دارد.", "tanimTr": "Bir işi yapma niyeti.", "ornek": "خیال دارم سفر کنم.", "ornekOk": "Ḫiyâl dârom safar konam.", "ornekTr": "Seyahat etmeyi düşünüyorum."},
  {"k": "آرزو", "ok": "ârezû", "t": "isim", "tr": "dilek", "tanim": "چیزی که آدم دوست دارد به دست آورد.", "tanimTr": "İnsanın elde etmek istediği şey.", "ornek": "آرزو دارم.", "ornekOk": "Ârezû dârom.", "ornekTr": "Bir dileğim var."},
  {"k": "سفارش", "ok": "sefâreš", "t": "isim", "tr": "sipariş", "tanim": "درخواست خرید یا خدمت از فروشنده.", "tanimTr": "Satıcıdan mal ya da hizmet isteme.", "ornek": "سفارش دادم.", "ornekOk": "Sefâreš dâdam.", "ornekTr": "Sipariş verdim."},
  {"k": "کمک", "ok": "komak", "t": "isim", "tr": "yardım", "tanim": "کاری که برای کمک به دیگری انجام می‌شود.", "tanimTr": "Başkasına yardım etmek için yapılan iş.", "ornek": "کمک می‌خواهم.", "ornekOk": "Komak mi~ḫâham.", "ornekTr": "Yardım istiyorum."},
  {"k": "پیام", "ok": "payâm", "t": "isim", "tr": "mesaj", "tanim": "خبری که برای کسی فرستاده می‌شود.", "tanimTr": "Birine gönderilen haber.", "ornek": "پیام فرستادم.", "ornekOk": "Payâm ferestâdam.", "ornekTr": "Mesaj gönderdim."},
  {"k": "امتحان", "ok": "emtehân", "t": "isim", "tr": "sınav", "tanim": "آزمونی که دانش آدم را می‌سنجد.", "tanimTr": "Bilgiyi ölçen sınav.", "ornek": "امتحان دارم.", "ornekOk": "Emtehân dârom.", "ornekTr": "Sınavım var."},
  {"k": "تلاش", "ok": "talâš", "t": "isim", "tr": "çaba", "tanim": "کوشش برای رسیدن به هدف.", "tanimTr": "Bir hedefe ulaşmak için gösterilen gayret.", "ornek": "تلاش کن.", "ornekOk": "Talâš kon.", "ornekTr": "Çaba göster."},
  {"k": "آینده", "ok": "âyande", "t": "isim", "tr": "gelecek", "tanim": "زمانی که هنوز نیامده است.", "tanimTr": "Henüz gelmemiş zaman.", "ornek": "آینده روشن است.", "ornekOk": "Âyande rowšan ast.", "ornekTr": "Gelecek parlak."}],

 "hikaye": {"baslik": "Yarın Bir Gün", "baslikTr": "Yarın Bir Gün", "paragraflar": [
  ["فردا صبح زود بیدار می‌شوم، چون امتحان دارم. باید دست‌هایم را بشویم و بعد صبحانه بخورم. آرزو دارم که امتحانم خوب باشد و هوا هم آفتابی شود تا بتوانم کمی بیرون بروم.",
   "Yarın sabah erken kalkacağım, çünkü sınavım var. Ellerimi yıkamalı ve sonra kahvaltı etmeliyim. Sınavımın iyi geçmesini ve havanın güneşli olmasını diliyorum ki biraz dışarı çıkabileyim."],
  ["می‌خواهم به کتاب‌فروشی بروم تا کتاب تازه‌ای بخرم. اگر کتاب خوب باشد، آن را بگیرم. خیال دارم بعدش یک کتاب درباره‌ی تاریخ بخوانم و کمی آرام بمانم.",
   "Kitapçıya gidip yeni bir kitap almak istiyorum. Kitap güzelse onu alayım. Ardından tarih hakkında bir kitap okumayı ve biraz sakin kalmayı düşünüyorum."],
  ["با دوستم قرار دارم و می‌خواهم از او کمک بگیرم. او گفت که باید برای دوستش پیام بدهد و از من خواست که نامه‌ای هم بنویسم. من گفتم: «نامه را بنویسم، اما امتحان مهم‌تر است.»",
   "Arkadaşımla buluşacağım ve ondan yardım almak istiyorum. Bir arkadaşına mesaj atması gerektiğini söyledi ve benden de bir mektup yazmamı istedi. Ben, «Mektubu yazayım, ama sınav daha önemli» dedim."],
  ["ظهر می‌خواهم برای مهمان غذا بپزم. می‌خواهم یک خورش سبزی بپزم، اما هنوز مطمئن نیستم که به کمک مادرم بیایم یا نه. مادرم گفت: «اگر بخواهی، کمکت می‌کنم.» این حرف او مرا خوشحال کرد.",
   "Öğlen misafir için yemek pişirmek istiyorum. Bir sebzeli yemek pişireyim, ama annemin yardımına gelip gelmeyeceğimden hâlâ emin değilim. Annem, «İstersen sana yardım ederim» dedi. Bu sözü beni sevindirdi."],
  ["عصر باید درس‌هایم را مرور کنم، چون امتحان دارم. امیدوارم که امتحان خوب باشد. بعد از درس، می‌خواهم یک فیلم کوتاه ببینم و کمی استراحت کنم. شب زود بخوابم تا فردا تازه باشم. برای ناهار هم یک سفارش ساندویچ می‌دهم.",
   "Akşam, sınavım olduğu için derslerimi tekrar etmeliyim. Sınavın iyi geçmesini umuyorum. Dersten sonra kısa bir film izleyip biraz dinlenmek istiyorum. Yarın dinç olmak için gece erken yatayım. Öğle yemeği için bir sandviç siparişi vereceğim."],
  ["امروز صبح کمی ورزش کردم و بعد به کارهای خانه رسیدم. مادرم هم کمک کرد و ما با هم خانه را مرتب کردیم. من فکر می‌کنم که خانواده همیشه بزرگ‌ترین پشتیبان ماست.",
   "Bu sabah biraz spor yaptım ve sonra ev işlerine geçtim. Annem de yardım etti ve birlikte evi düzenledik. Bence aile her zaman en büyük destekçimizdir."],
  ["شب، کیفم را آماده می‌کنم. امیدوارم که فردا هم مثل امروز خوب پیش برود. آینده من به تلاش امروزم بستگی دارد و این را خوب می‌دانم. آرزو دارم روزی سفر کنم و زبان فارسی را خوب یاد بگیرم.",
   "Gece çantamı hazırlıyorum. Yarının da bugünkü gibi iyi geçmesini umuyorum. Geleceğim bugünkü çabama bağlı ve bunu iyi biliyorum. Bir gün seyahat edip Farsçayı iyi öğrenmeyi diliyorum."],
  ["بعد از شام، با خانواده درباره‌ی برنامه‌های هفته‌ی آینده حرف زدیم. پدرم گفت که می‌خواهد به شمال برود و من گفتم که دوست دارم همراهش بیایم. مادرم خندید و گفت: «اول امتحانت را بده، بعد سفر!» همه‌ی ما با هم خندیدیم. بعد از آن کمی موسیقی گوش دادم و آرام به تخت رفتم.",
   "Akşam yemeğinden sonra ailecek gelecek haftanın planları hakkında konuştuk. Babam kuzeye gitmek istediğini, ben de ona eşlik etmek istediğimi söyledi. Annem güldü ve, «Önce sınavını ver, sonra seyahat!» dedi. Hepimiz birlikte güldük. Ardından biraz müzik dinledim ve sakince yatağa uzandım."],
  ["این هفته هر روز کمی بهتر از روز قبل بوده است. من یاد گرفتم که با برنامه‌ریزی، زمان بیشتری برای کارهای دوست‌داشتنی دارم و کمتر نگران می‌شوم. این برای من بسیار مهم است و امیدم را بیشتر می‌کند. من مطمئنم که این عادت خوب را ادامه خواهم داد.",
   "Bu hafta her gün bir önceki günden biraz daha iyi geçti. Planlamayla sevdiğim işlere daha çok zaman ayırabildiğimi ve daha az endişelendiğimi öğrendim. Bu benim için çok önemli ve umudumu artırıyor. Bu iyi alışkanlığı sürdüreceğimden eminim."]
 ], "sorular": [
  {"s": "راوی فردا چرا زود بیدار می‌شود؟", "tr": "Anlatıcı yarın neden erken kalkıyor?", "c": ["چون امتحان دارد", "چون سفر دارد", "چون مهمان دارد"], "d": 0},
  {"s": "راوی به کتاب‌فروشی چه می‌خواهد بکند؟", "tr": "Anlatıcı kitapçıda ne yapmak istiyor?", "c": ["کتاب تازه بخرد", "کتاب بفروشد", "خانه را تمیز کند"], "d": 0},
  {"s": "ظهر راوی برای چه کسی غذا می‌پزد؟", "tr": "Anlatıcı öğlen kim için yemek pişirecek?", "c": ["مهمان", "معلم", "همسایه"], "d": 0},
  {"s": "مادر چه گفت؟", "tr": "Anne ne dedi?", "c": ["اگر بخواهی کمکت می‌کنم", "غذا نپز", "کتاب نخوان"], "d": 0},
  {"s": "راوی شب چه می‌کند؟", "tr": "Anlatıcı gece ne yapıyor?", "c": ["کیفش را آماده می‌کند", "به بازار می‌رود", "سفر می‌کند"], "d": 0},
  {"s": "به نظر راوی آینده به چه چیزی بستگی دارد؟", "tr": "Anlatıcıya göre gelecek neye bağlı?", "c": ["تلاش امروز", "شانس", "پول"], "d": 0},
  {"s": "راوی چه امیدی دارد؟", "tr": "Anlatıcının umudu nedir?", "c": ["امتحان خوب باشد", "هوا بارانی باشد", "امتحان لغو شود"], "d": 0}],
  "ozet": {"tr": "Anlatıcı yarın için kitapçı, misafir, sınav ve gelecek planlarını sıralıyor ve bugünkü çabasının önemini anlatıyor.", "parca": ["فردا صبح زود بیدار می‌شوم", "چون امتحان دارم."], "sahte": ["دیروز شب", "بودم."]}}
}

if __name__ == "__main__":
    yaz(U)
