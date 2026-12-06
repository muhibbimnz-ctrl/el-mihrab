# A1 Ünite 6 — Sayılar ve Yaş (sayılar ۱–۱۰۰، چند، «… سال دارم»، نفر، تا)
# Çalıştır: python3 tools/farsca/a1_06.py  →  data/farsca-ders/a1-06.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-06",
"giris": {"baslik": "Kaç Yaşındasın?", "cumleler": [
 ["من بیست سال دارم.", "Man bist sâl dâram.", "Ben yirmi yaşındayım."],
 ["سن تو چند است؟", "Seno to çand ast?", "Yaşın kaç?"],
 ["پدربزرگم هفتاد و پنج سال دارد.", "Pedarbozorgam haftâd-o panj sâl dârad.", "Büyükbabam yetmiş beş yaşında."],
 ["خانواده‌ی ما پنج نفر است.", "Ḫânevâde-ye mâ panj nafar ast.", "Ailemiz beş kişi."],
 ["از یک تا ده را بشمار.", "Az yek tâ dah-râ bešomâr.", "Birden ona kadar say."],
 ["برادرم هشت سال دارد.", "Berâdaram haşt sâl dârad.", "Erkek kardeşim sekiz yaşında."]]},
"gramer": {
 "baslik": "Sayılar, چند ve «… سال دارم»",
 "aciklama": "Yaş söylemek için sayıdan sonra <b>سال دارم</b> (yılım var = ... yaşındayım) kullanılır: <span class='fa'>من بیست سال دارم</span>. Yaş soran kalıp <b>سن ... چند است؟</b> ya da <b>... چند سال دارد؟</b>. <b>چند</b> = kaç، <b>چند نفر</b> = kaç kişi. Kişi sayarken sayının yanına <b>نفر</b> gelir: <span class='fa'>سه نفر</span>. «Birden ... ye kadar» için <b>از ... تا ...</b> kalıbı kullanılır: <span class='fa'>از یک تا ده</span>. Onluklar ve yüzlükler: <span class='fa'>بیست، سی، چهل، پنجاه، شصت، هفتاد، هشتاد، نود، صد</span>.",
 "tablolar": [
  {"baslik": "Sayılar", "satirlar": [
   ["Sayı", "Farsça", "Okunuş", "Sayı", "Farsça", "Okunuş"],
   ["1", "یک", "yek", "10", "ده", "dah"],
   ["2", "دو", "do", "20", "بیست", "bist"],
   ["3", "سه", "se", "30", "سی", "si"],
   ["4", "چهار", "çehâr", "40", "چهل", "çehel"],
   ["5", "پنج", "panj", "50", "پنجاه", "panjâh"],
   ["6", "شش", "şeš", "60", "شصت", "şast"],
   ["7", "هفت", "haft", "70", "هفتاد", "haftâd"],
   ["8", "هشت", "haşt", "80", "هشتاد", "haştâd"],
   ["9", "نه", "noh", "100", "صد", "sad"]]}
 ],
 "kartlar": [
  ["من بیست سال دارم", "Yirmi yaşındayım", "من بیست سال دارم"],
  ["چند نفر؟", "kaç kişi?", "چند نفر"],
  ["سه نفر", "üç kişi", "سه نفر"],
  ["از یک تا ده", "birden ona kadar", "از یک تا ده"],
  ["سن تو چند است؟", "Yaşın kaç?", "سن تو چند است"],
  ["هزار", "bin", "هزار"]],
 "notlar": [
  "<b>Yaş:</b> Farsçada yaş «sahip olmak» fiiliyle söylenir: <span class='fa'>من بیست سال دارم</span> = Yirmi yaşındayım (yıl sahibiyim). Türkçedeki «... yaşında» karşılığı budur.",
  "<b>چند</b> soru sayısıdır: <span class='fa'>چند کتاب داری؟</span> = Kaç kitabın var? Cevabı sayı ile verilir."],
 "ornekler": [
  ["خواهرم دوازده سال دارد.", "Ḫâharam davâzdah sâl dârad.", "Kız kardeşim on iki yaşında."],
  ["چند سال داری؟", "Çand sâl dâri?", "Kaç yaşındasın?"],
  ["ما ده نفر در کلاس هستیم.", "Mâ dah nafar dar kelâs hastim.", "Sınıfta on kişiyiz."],
  ["از یک تا صد بشمار.", "Az yek tâ sad bešomâr.", "Birden yüze kadar say."],
  ["پدرم چهل و پنج سال دارد.", "Pedaram çehel-o panj sâl dârad.", "Babam kırk beş yaşında."],
  ["سه نفر آمدند.", "Se nafar âmadand.", "Üç kişi geldi."],
  ["پنجاه سال پیش، شهر کوچک بود.", "Panjâh sâl piš, şahr kučak bud.", "Elli yıl önce şehir küçüktü."],
  ["هزار کتاب در کتابخانه است.", "Hezâr ketâb dar ketâbḫâne ast.", "Kütüphanede bin kitap var."],
  ["یک، دو، سه، چهار!", "Yek, do, se, çehâr!", "Bir, iki, üç, dört!"],
  ["هشتاد سال پیش، خانه‌ی ما کوچک بود.", "Haştâd sâl piš, ḫâne-ye mâ kučak bud.", "Seksen yıl önce evimiz küçüktü."]]},
 "bosluk": [
  {"s": "من ___ سال دارم.", "c": ["بیست", "بیست و", "بیستم"], "d": 0, "tr": "Yirmi yaşındayım."},
  {"s": "___ نفر آمدند.", "c": ["سه", "سوم", "سه‌تا"], "d": 0, "tr": "Üç kişi geldi."},
  {"s": "سن تو ___ است؟", "c": ["چند", "کجا", "کی"], "d": 0, "tr": "Yaşın kaç?"},
  {"s": "از یک ___ ده بشمار.", "c": ["تا", "با", "از"], "d": 0, "tr": "Birden ona kadar say."},
  {"s": "برادرم هشت ___ دارد.", "c": ["سال", "نفر", "ساعت"], "d": 0, "tr": "Erkek kardeşim sekiz yaşında."},
  {"s": "پدربزرگم هفتاد و ___ سال دارد.", "c": ["پنج", "پنجاه", "پنجم"], "d": 0, "tr": "Büyükbabam yetmiş beş yaşında."}],
 "secim": [
  {"c": ["من بیست سال دارم.", "من بیست سال هستم."], "d": 0, "neden": "Yaş için «دارم» kullanılır"},
  {"c": ["سه نفر آمدند.", "سه کتاب آمدند."], "d": 0, "neden": "Kişi sayarken نفر gelir"},
  {"c": ["چند نفر هستید؟", "چند سال هستید؟"], "d": 0, "neden": "Kişi sayısı için نفر"},
  {"c": ["از یک تا ده.", "از یک با ده."], "d": 0, "neden": "Aralık için از ... تا"},
  {"c": ["پدرم چهل و پنج سال دارد.", "پدرم چهل پنج سال دارد."], "d": 0, "neden": "Bileşik sayıda «و» kullanılır"},
  {"c": ["دوستم بیست و دو سال دارد.", "دوستم بیست دو سال دارد."], "d": 0, "neden": "Onlar ile birler arasında «و»"}],
 "diyaloglar": [
  {"baslik": "Kaç Yaşındasın? (Emre ve Sara)", "durum": "Sınıfta yeni arkadaşlar birbirine yaşını soruyor.",
   "kisiler": {"Sara": 0, "Emre": 1}, "satirlar": [
   ["Sara", "امره، سن تو چند است؟", "Emre, seno to çand ast?", "Emre, kaç yaşındasın?"],
   ["Emre", "من بیست سال دارم. تو چند سال داری؟", "Man bist sâl dâram. To çand sâl dâri?", "Yirmi yaşındayım. Sen kaç yaşındasın?"],
   ["Sara", "من هم بیست سال دارم!", "Man ham bist sâl dâram!", "Ben de yirmi yaşındayım!"],
   ["Emre", "عالی است! خانواده‌ات چند نفر است؟", "Âli ast! Ḫânevâde-at çand nafar ast?", "Harika! Ailen kaç kişi?"],
   ["Sara", "ما پنج نفر هستیم: پدر، مادر، دو خواهر و من.", "Mâ panj nafar hastim: pedar, mâdar, do ḫâhar va man.", "Biz beş kişiyiz: baba, anne, iki kız kardeş ve ben."],
   ["Emre", "پس دو خواهر داری! کوچک‌ترین آنها چند ساله است؟", "Pas do ḫâhar dâri! Kučak-tarinešân çand sâle ast?", "O zaman iki kız kardeşin var! En küçükleri kaç yaşında?"],
   ["Sara", "او هفت سال دارد. اسمش نازنین است.", "U haft sâl dârad. Esmaš Nâzanin ast.", "Yedi yaşında. Adı Nazanin."],
   ["Emre", "پدرت چند سال دارد؟", "Pedarat çand sâl dârad?", "Baban kaç yaşında?"],
   ["Sara", "پدرم چهل و پنج سال دارد. او هنوز جوان است.", "Pedaram çehel-o panj sâl dârad. U hanuz javân ast.", "Babam kırk beş yaşında. Hâlâ genç."],
   ["Emre", "و مادرت؟", "Va mâdarat?", "Ya annen?"],
   ["Sara", "مادرم سی و هشت سال دارد.", "Mâdaram si-o haşt sâl dârad.", "Annem otuz sekiz yaşında."],
   ["Emre", "پس شما خانواده‌ی بزرگی هستید!", "Pas šomâ ḫânevâde-ye bozorgi hastid!", "O zaman siz büyük bir ailesiniz!"],
   ["Sara", "بله، روزهای جمعه همه‌مان دور هم هستیم.", "Bale, ruzhâ-ye jom'e hame-mân dur-e ham hastim.", "Evet, cuma günleri hepimiz bir aradayız."],
   ["Emre", "چه خوب! من هم یک برادر دارم که ده سال دارد.", "Çe ḫub! Man ham yek berâdar dâram ke dah sâl dârad.", "Ne güzel! Benim de on yaşında bir erkek kardeşim var."],
   ["Sara", "پس شما هم خانواده‌ی شادی دارید!", "Pas šomâ ham ḫânevâde-ye şâdi dârid!", "O zaman sizin de mutlu bir aileniz var!"]]},
  {"baslik": "Sayıları Sayalım (Meryem ve Ali)", "durum": "Ali, Meryem'e sınıftaki kişileri sayıyor.",
   "kisiler": {"Meryem": 0, "Ali": 1}, "satirlar": [
   ["Meryem", "علی، امروز چند نفر در کلاس هستیم؟", "'Ali, emruz çand nafar dar kelâs hastim?", "Ali, bugün sınıfta kaç kişiyiz?"],
   ["Ali", "یک، دو، سه... شاید ده نفر.", "Yek, do, se... šâyad dah nafar.", "Bir, iki, üç... belki on kişi."],
   ["Meryem", "نه، باید بشماریم. از یک تا ده.", "Na, bâyad bešomârim. Az yek tâ dah.", "Hayır, sayalım. Birden ona kadar."],
   ["Ali", "باشد. یک، دو، سه، چهار، پنج، شش، هفت، هشت، نه، ده!", "Bâşad. Yek, do, se, çehâr, panj, şeš, haft, haşt, noh, dah!", "Tamam. Bir, iki, üç, dört, beş, altı, yedi, sekiz, dokuz, on!"],
   ["Meryem", "ده نفر! پس همه حاضر هستند.", "Dah nafar! Pas hame hâḍer hastand.", "On kişi! O zaman herkes burada."],
   ["Ali", "نه، یک نفر هنوز نیامده است.", "Na, yek nafar hanuz nayâmade ast.", "Hayır, bir kişi henüz gelmedi."],
   ["Meryem", "پس نه نفر هستیم. چه کسی نیامده؟", "Pas noh nafar hastim. Če kasi nayâmade?", "O zaman dokuz kişiyiz. Kim gelmedi?"],
   ["Ali", "سارا. او امروز صبح تب دارد.", "Sârâ. U emruz sobḫ tab dârad.", "Sara. Bu sabah ateşi var."],
   ["Meryem", "متأسفم! او چند سال دارد؟", "Motaʼassefam! U çand sâl dârad?", "Üzüldüm! Kaç yaşında?"],
   ["Ali", "او بیست سال دارد.", "U bist sâl dârad.", "Yirmi yaşında."],
   ["Meryem", "پس ما باید به او زنگ بزنیم.", "Pas mâ bâyad be u zang bezanim.", "O zaman onu aramalıyız."],
   ["Ali", "خوب است! یک پیام هم برایش بنویسیم.", "Ḫub ast! Yek payâm ham barâyaš benevisim.", "Güzel! Ona bir mesaj da yazalım."],
   ["Meryem", "بنویس: «سلام سارا، ما نه نفر هستیم و تو را دوست داریم.»", "Benevis: «Salâm Sârâ, mâ noh nafar hastim va to-râ dust dârim.»", "Yaz: «Merhaba Sara, dokuz kişiyiz ve seni seviyoruz.»"],
   ["Ali", "خوب شد! امیدوارم زود خوب شود.", "Ḫub šod! Omidvâram zud ḫub šavad.", "Çok iyi oldu! Umarım çabuk iyileşir."],
   ["Meryem", "بله، ما منتظرش هستیم.", "Bale, mâ montazeraš hastim.", "Evet, onu bekliyoruz."]]}
 ],
 "esle": [
  ["چند سال داری؟", "بیست و دو سال دارم."],
  ["چند نفر آمدند؟", "پنج نفر آمدند."],
  ["پدربزرگ چند سال دارد؟", "هفتاد و پنج سال دارد."],
  ["از یک تا ده را بشمار.", "یک، دو، سه، ...، ده."],
  ["این کتاب چند است؟", "صد تومان است."],
  ["خواهرت چند ساله است؟", "او دوازده سال دارد."]],
 "okuma": {"baslik": "جشن تولد", "baslikTr": "Doğum Günü", "paragraflar": [
  ["امروز تولد نازنین است. او امسال دوازده ساله می‌شود. خانواده‌اش یک کیک بزرگ خریده‌اند که روی آن دوازده شمع دارد. مادرش گفت: «شمع‌ها را بشمار، نازنین!» و نازنین از یک تا دوازده شمرد. مادرش گفت: «امسال خیلی زود گذشت!» مادرش گفت: «امسال خیلی زود گذشت!»",
   "Bugün Nazanin'in doğum günü. Bu yıl on ikisine basıyor. Ailesi üzerinde on iki mum olan büyük bir pasta aldı. Annesi dedi ki: «Mumları say, Nazanin!» Nazanin birden on ikiye kadar saydı. Annesi dedi ki: «Bu yıl çok çabuk geçti!»"],
  ["مهمان‌ها هم آمدند: عمو، خاله، دو دوست نازنین و پدربزرگش. پدربزرگ هفتاد و پنج سال دارد، اما هنوز با نوه‌هایش می‌رقصد. عمو هم گفت که پنجاه سال پیش در همین شهر زندگی می‌کرد.",
   "Konuklar da geldi: amca, teyze, Nazanin'in iki arkadaşı ve büyükbabası. Büyükbaba yetmiş beş yaşında ama hâlâ torunlarıyla dans ediyor. Amca da elli yıl önce bu şehirde yaşadığını söyledi."],
  ["نازنین از خانواده‌اش پرسید: «این کیک چند نفر را سیر می‌کند؟» پدرش فکر کرد و گفت: «اگر هر نفر یک تکه بخورد، ده نفر سیر می‌شوند.» همه خندیدند، چون آنجا بیشتر از ده نفر بودند.",
   "Nazanin ailesine sordu: «Bu pasta kaç kişiyi doyurur?» Babası düşündü ve dedi ki: «Herkes bir dilim yerse on kişi doyar.» Herkes güldü, çünkü orada on kişiden fazla kişi vardı."],
  ["شب، وقتی مهمانان رفتند، نازنین گفت: «من امسال بیست کتاب خوانده‌ام.» مادرش گفت: «خیلی خوب است! سال بعد صد کتاب می‌خوانی.» نازنین خندید و گفت: «شاید هم هزار کتاب!»",
   "Gece konuklar gidince Nazanin dedi ki: «Bu yıl yirmi kitap okudum.» Annesi dedi ki: «Çok iyi! Gelecek yıl yüz kitap okursun.» Nazanin güldü ve dedi ki: «Belki bin kitap bile!»"]
 ], "sorular": [
  {"s": "نازنین امسال چند ساله می‌شود؟", "tr": "Nazanin bu yıl kaç yaşına basıyor?", "c": ["دوازده", "ده", "هفده"], "d": 0},
  {"s": "روی کیک چند شمع است؟", "tr": "Pastanın üstünde kaç mum var?", "c": ["دوازده", "هشت", "پنج"], "d": 0},
  {"s": "پدربزرگ چند سال دارد؟", "tr": "Büyükbaba kaç yaşında?", "c": ["هفتاد و پنج", "پنجاه", "هشتاد"], "d": 0},
  {"s": "پدر نازنین فکر کرد که کیک چند نفر را سیر می‌کند؟", "tr": "Nazanin'in babası pasta kaç kişiyi doyurur diye düşündü?", "c": ["ده نفر", "پنج نفر", "صد نفر"], "d": 0},
  {"s": "نازنین امسال چند کتاب خوانده است؟", "tr": "Nazanin bu yıl kaç kitap okudu?", "c": ["بیست", "صد", "هزار"], "d": 0}]},
 "kur": [
  {"tr": "Ben yirmi yaşındayım.", "parca": ["من", "بیست سال", "دارم."], "sahte": ["بیستم", "هستم."]},
  {"tr": "Üç kişi geldi.", "parca": ["سه نفر", "آمدند."], "sahte": ["سه سال", "آمدم."]},
  {"tr": "Birden ona kadar say.", "parca": ["از یک", "تا ده", "بشمار."], "sahte": ["با ده", "بشمارم."]},
  {"tr": "Babam kırk beş yaşında.", "parca": ["پدرم", "چهل و پنج سال", "دارد."], "sahte": ["چهل پنج", "دارم."]}],
 "kelimeler": [
  {"k": "دو", "ok": "do", "t": "sayı", "tr": "iki", "tanim": "عدد بعد از یک.", "tanimTr": "Birden sonra gelen sayı.", "ornek": "دو کتاب دارم.", "ornekOk": "Do ketâb dârom.", "ornekTr": "İki kitabım var."},
  {"k": "سه", "ok": "se", "t": "sayı", "tr": "üç", "tanim": "عدد بعد از دو.", "tanimTr": "İkiden sonra gelen sayı.", "ornek": "سه برادر دارم.", "ornekOk": "Se berâdar dârom.", "ornekTr": "Üç erkek kardeşim var."},
  {"k": "چهار", "ok": "çehâr", "t": "sayı", "tr": "dört", "tanim": "عدد بعد از سه.", "tanimTr": "Üçten sonra gelen sayı.", "ornek": "چهار فصل داریم.", "ornekOk": "Çehâr fasl dârim.", "ornekTr": "Dört mevsimimiz var."},
  {"k": "پنج", "ok": "panj", "t": "sayı", "tr": "beş", "tanim": "عدد بعد از چهار.", "tanimTr": "Dörtten sonra gelen sayı.", "ornek": "پنج انگشت دارم.", "ornekOk": "Panj angoşt dârom.", "ornekTr": "Beş parmağım var."},
  {"k": "شش", "ok": "şeş", "t": "sayı", "tr": "altı", "tanim": "عدد بعد از پنج.", "tanimTr": "Beşten sonra gelen sayı.", "ornek": "شش نفر آمدند.", "ornekOk": "Şeş nafar âmadand.", "ornekTr": "Altı kişi geldi."},
  {"k": "هفت", "ok": "haft", "t": "sayı", "tr": "yedi", "tanim": "عدد بعد از شش.", "tanimTr": "Altıdan sonra gelen sayı.", "ornek": "هفت روز هفته.", "ornekOk": "Haft ruz-e hafte.", "ornekTr": "Haftanın yedi günü."},
  {"k": "هشت", "ok": "haşt", "t": "sayı", "tr": "sekiz", "tanim": "عدد بعد از هفت.", "tanimTr": "Yedinin ardından gelen sayı.", "ornek": "هشت ساعت می‌خوابم.", "ornekOk": "Haşt sâ'at mi~ḫâbam.", "ornekTr": "Sekiz saat uyuyorum."},
  {"k": "ده", "ok": "dah", "t": "sayı", "tr": "on", "tanim": "عدد بعد از نه.", "tanimTr": "Dokuzdan sonra gelen sayı.", "ornek": "ده نفر آمدند.", "ornekOk": "Dah nafar âmadand.", "ornekTr": "On kişi geldi."},
  {"k": "بیست", "ok": "bist", "t": "sayı", "tr": "yirmi", "tanim": "عددی که ده دو برابر است.", "tanimTr": "On ile iki katı olan sayı.", "ornek": "بیست سال دارم.", "ornekOk": "Bist sâl dârom.", "ornekTr": "Yirmi yaşındayım."},
  {"k": "صد", "ok": "sad", "t": "sayı", "tr": "yüz", "tanim": "عددی که ده ده برابر است.", "tanimTr": "On tane on eden sayı.", "ornek": "صد تومان است.", "ornekOk": "Sad tumân ast.", "ornekTr": "Yüz tümen."},
  {"k": "هزار", "ok": "hezâr", "t": "sayı", "tr": "bin", "tanim": "عددی که صد ده برابر است.", "tanimTr": "On yüz eden sayı.", "ornek": "هزار کتاب دارم.", "ornekOk": "Hezâr ketâb dârom.", "ornekTr": "Bin kitabım var."},
  {"k": "سال", "ok": "sâl", "t": "isim", "tr": "yıl, yaş", "tanim": "دوازده ماه که یک دور کامل است.", "tanimTr": "On iki aydan oluşan tam bir devir.", "ornek": "امسال خوب است.", "ornekOk": "Emsâl ḫub ast.", "ornekTr": "Bu yıl iyi."},
  {"k": "نفر", "ok": "nafar", "t": "isim", "tr": "kişi", "tanim": "برای شمارش آدم‌ها به کار می‌رود.", "tanimTr": "İnsanları saymak için kullanılır.", "ornek": "چهار نفر آمدند.", "ornekOk": "Çehâr nafar âmadand.", "ornekTr": "Dört kişi geldi."},
  {"k": "چند", "ok": "çand", "t": "soru sözcüğü", "tr": "kaç", "tanim": "برای پرسیدن تعداد یا عدد به کار می‌رود.", "tanimTr": "Sayı ya da miktar sormak için kullanılır.", "ornek": "چند کتاب داری؟", "ornekOk": "Çand ketâb dâri?", "ornekTr": "Kaç kitabın var?"},
  {"k": "سن", "ok": "sen", "t": "isim", "tr": "yaş", "tanim": "مدتی که کسی از تولدش گذشته است.", "tanimTr": "Birinin doğumundan bu yana geçen süre.", "ornek": "سن من بیست است.", "ornekOk": "Sen-e man bist ast.", "ornekTr": "Yaşım yirmi."},
  {"k": "جوان", "ok": "javân", "t": "sıfat", "tr": "genç", "tanim": "کسی که کم سن است و تازه از کودکی گذشته است.", "tanimTr": "Yaşı küçük, çocukluktan yeni çıkmış olan.", "ornek": "پدرم هنوز جوان است.", "ornekOk": "Pedaram hanuz javân ast.", "ornekTr": "Babam hâlâ genç."},
  {"k": "پیر", "ok": "pir", "t": "sıfat", "tr": "yaşlı", "tanim": "کسی که سن زیادی دارد.", "tanimTr": "Yaşı çok olan.", "ornek": "پدربزرگ پیر است.", "ornekOk": "Pedarbozorg pir ast.", "ornekTr": "Büyükbaba yaşlı."},
  {"k": "بزرگ", "ok": "bozorg", "t": "sıfat", "tr": "büyük", "tanim": "چیزی که اندازه یا سن آن زیاد است.", "tanimTr": "Boyutu ya da yaşı fazla olan.", "ornek": "خانه‌ی بزرگی دارم.", "ornekOk": "Ḫâne-ye bozorgi dârom.", "ornekTr": "Büyük bir evim var."},
  {"k": "کوچک", "ok": "kučak", "t": "sıfat", "tr": "küçük", "tanim": "چیزی که اندازه یا سن آن کم است.", "tanimTr": "Boyutu ya da yaşı az olan.", "ornek": "برادر کوچکم هفت ساله است.", "ornekOk": "Berâdar-e kučakam haft sâle ast.", "ornekTr": "Küçük erkek kardeşim yedi yaşında."},
  {"k": "تا", "ok": "tâ", "t": "edat", "tr": "-e kadar", "tanim": "برای نشان دادن پایان یک بازه به کار می‌رود.", "tanimTr": "Bir aralığın sonunu göstermek için kullanılır.", "ornek": "از یک تا ده.", "ornekOk": "Az yek tâ dah.", "ornekTr": "Birden ona kadar."}
 ],
 "hikaye": {"baslik": "کلاس ما ده نفر است", "baslikTr": "Sınıfımızda On Kişi Var", "paragraflar": [
  ["امروز در کلاس استاد کریمی پرسید: «چند نفر امروز آمده‌اند؟» ما شمردیم و دیدیم که ده نفر هستیم. ولی یک نفر هنوز نیامده بود. استاد گفت: «پس نه نفر حاضر هستند.» همه با خوشحالی خندیدند و امره گفت: «مریم هم امروز در خانه مانده است.»",
   "Bugün Kerimî Hoca sordu: «Bugün kaç kişi geldi?» Sayıp baktık, on kişiyiz. Ama bir kişi henüz gelmemişti. Hoca dedi ki: «O zaman dokuz kişi hazır.» Herkes güldü ve Emre dedi ki: «Meryem bugün evde kaldı.»"],
  ["سارا گفت: «من بیست سال دارم. سن برادرم هفت است و او کوچک‌ترین عضو خانواده‌ی ما است.» امره گفت: «پدرم چهل و پنج سال دارد، اما هنوز جوان است!» استاد پرسید: «و پدربزرگ شما چند سال دارد؟» امره گفت: «او هفتاد و پنج سال دارد. پیر است، اما خیلی سرحال است.»",
   "Sara dedi ki: «Ben yirmi yaşındayım. Erkek kardeşimin yaşı yedi ve ailemizin en küçük üyesi.» Emre dedi ki: «Babam kırk beş yaşında ama hâlâ genç!» Hoca sordu: «Peki büyükbabanız kaç yaşında?» Emre dedi ki: «Yetmiş beş yaşında. Yaşlı ama çok neşeli.»"],
  ["در کلاس ما سه نفر از کشورهای دیگر هستند: سارا از لبنان، ایوان از روسیه و کنجی از ژاپن. آن‌ها از یک تا صد را به فارسی می‌شمارند. امره گفت: «من بلد نیستم هزار را بشمارم.» استاد لبخند زد و گفت: «تمرین کن؛ هزار را هم کم‌کم یاد می‌گیری.»",
   "Sınıfımızda üç kişi başka ülkelerden: Sara Lübnan'dan, İvan Rusya'dan ve Kenji Japonya'dan. Onlar birden yüze kadar Farsça sayıyor. Emre dedi ki: «Bin saymayı bilmiyorum.» Hoca gülümsedi ve dedi ki: «Pratik yap; bini de yavaş yavaş öğrenirsin.»"],
  ["بعد از زنگ، امره و سارا به حیاط رفتند. یک بچه‌ی کوچک با مادرش از کنارشان گذشت. بچه گفت: «من پنج سال دارم!» سارا گفت: «تو هنوز بزرگ نیستی، اما همه‌ی ما تو را دوست داریم.» امره به یک پیرمرد سلام کرد که روی نیمکت نشسته بود.",
   "Zil çalınca Emre ve Sara bahçeye çıktı. Yanlarından küçük bir çocuk annesiyle geçti. Çocuk dedi ki: «Ben beş yaşındayım!» Sara dedi ki: «Sen henüz büyük değilsin ama hepimiz seni seviyoruz.» Emre, bankta oturan yaşlı bir adama selam verdi."],
  ["عصر، امره به خانه آمد و با مادرش حساب کرد: «خانواده‌ی ما هشت نفر است: پدر، مادر، من، برادرم، خواهرم، عمو، خاله و پدربزرگ.» مادرش گفت: «شش نفر در خانه زندگی می‌کنند و دو نفر در شهر دیگر هستند. چهار نفر از ما در باغ کار می‌کنیم.» امره خندید.",
   "Akşamüstü Emre eve geldi ve annesiyle hesap yaptı: «Ailemiz sekiz kişi: baba, anne, ben, erkek kardeşim, kız kardeşim, amca, teyze ve büyükbaba.» Annesi dedi ki: «Altı kişi evde yaşıyor, iki kişi başka şehirde. Dört kişimiz de bahçede çalışıyoruz.» Emre güldü."],
  ["فردا صبح، استاد کریمی تابلوی بزرگی آورد که روی آن عددها نوشته شده بود. امره و سارا با هم از یک تا صد را خواندند. استاد گفت: «می‌بینید؟ از یک تا صد راه زیادی نیست، اما با تمرین هر روز آسان‌تر می‌شود.» همه با صدای بلند شمردند و کلاس پر از خنده شد.",
   "Ertesi sabah Kerimî Hoca üzerinde sayılar yazılı büyük bir tablo getirdi. Emre ve Sara birlikte birden yüze kadar okudu. Hoca dedi ki: «Görüyor musunuz? Birden yüze kadar uzun bir yol değil, ama her gün pratikle kolaylaşır.» Herkes yüksek sesle saydı ve sınıf kahkahalarla doldu."],
  ["شب، امره روی کاغذ نوشت: «من بیست سال دارم، سارا بیست سال، برادرم هفت سال و پدرم چهل و پنج سال. پدربزرگ پیرترین ما است و برادرم جوان‌ترین ما.» بعد چراغ را خاموش کرد و آرام خوابید.",
   "Gece Emre kâğıda yazdı: «Ben yirmi yaşındayım, Sara yirmi, erkek kardeşim yedi, babam kırk beş. Büyükbabam en yaşlımız, erkek kardeşim en gencimiz.» Sonra lambayı söndürüp sessizce uyudu."]
 ], "sorular": [
  {"s": "امروز چند نفر در کلاس هستند؟", "tr": "Bugün sınıfta kaç kişi var?", "c": ["نه نفر", "ده نفر", "پنج نفر"], "d": 0},
  {"s": "برادر سارا چند ساله است؟", "tr": "Sara'nın erkek kardeşi kaç yaşında?", "c": ["هفت", "پنج", "بیست"], "d": 0},
  {"s": "پدربزرگ امره چند سال دارد؟", "tr": "Emre'nin büyükbabası kaç yaşında?", "c": ["هفتاد و پنج", "پنجاه", "شصت"], "d": 0},
  {"s": "چند نفر در کلاس از کشورهای دیگر هستند؟", "tr": "Sınıfta başka ülkelerden kaç kişi var?", "c": ["سه نفر", "دو نفر", "شش نفر"], "d": 0},
  {"s": "خانواده‌ی امره چند نفر است؟", "tr": "Emre'nin ailesi kaç kişi?", "c": ["هشت نفر", "شش نفر", "ده نفر"], "d": 0},
  {"s": "کوچک‌ترین عضو خانواده‌ی سارا کیست؟", "tr": "Sara'nın ailesinin en küçük üyesi kim?", "c": ["برادرش", "پدرش", "مادرش"], "d": 0},
  {"s": "امره بیشتر کدام عدد را بلد نیست؟", "tr": "Emre hangi sayıyı bilmiyor?", "c": ["هزار", "صد", "ده"], "d": 0}],
  "ozet": {"tr": "Sınıfta kaç kişi olduğunu sayıyorlar ve herkes yaşını söylüyor.", "parca": ["کلاس", "ده نفر", "است"], "sahte": ["ده سال", "هستم."]}}
}

if __name__ == "__main__":
    yaz(U)
