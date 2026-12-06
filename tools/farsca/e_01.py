# Elifbâ Ünite 1 — Uzun Ünlüler ve İlk Harfler (آ ا ب پ ت ث)
# Çalıştır: python3 tools/farsca/e_01.py  →  data/farsca-ders/e-01.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "e-01",
"giris": {"baslik": "Altı Harfi Dinle ve Oku", "cumleler": [
 ["بابا!", "Bâbâ!", "Baba!"],
 ["آب.", "Âb.", "Su."],
 ["پا.", "Pâ.", "Ayak."],
 ["تب دارم.", "Tab dâram.", "Ateşim var."],
 ["ثابت باش!", "Sâbet bâş!", "Sabit ol!"],
 ["با آب و تاب", "bâ âb-o-tâb", "Coşkuyla, büyük bir hevesle."]]},
"gramer": {
 "baslik": "Uzun Ünlü «ا» ve Altı Harf",
 "aciklama": "Farsça sağdan sola yazılır. Bu ünitede altı harf öğrenilir: <span class='fa'>آ ا ب پ ت ث</span>. <span class='fa'>ا</span> ve <span class='fa'>آ</span> ünlüdür: <span class='fa'>ا</span> uzun <i>â</i> sesi verir (<span class='fa'>بابا</span> = Bâbâ), <span class='fa'>آ</span> ise başta uzun <i>â</i> ile gelen harftir (<span class='fa'>آب</span> = Âb). <span class='fa'>ا</span> ve <span class='fa'>آ</span> sağındaki harfe bağlanmaz; bu yüzden kelimenin ortasında ve sonunda bitişik durur, ama soluna bağlanmaz. <span class='fa'>ب</span> (b), <span class='fa'>پ</span> (p), <span class='fa'>ت</span> (t) ve <span class='fa'>ث</span> (s) harfleri noktalarının sayısıyla ayrılır: ب bir nokta altta, پ üç nokta altta, ت iki nokta üstte, ث üç nokta üstte.",
 "tablolar": [
  {"baslik": "Harflerin biçimleri", "satirlar": [
   ["Harf", "Adı", "Okunuşu", "Tek", "Başta", "Ortada", "Sonda"],
   ["ا", "elif", "â", "ا", "—", "—", "ـا"],
   ["آ", "elif-i med", "â", "آ", "—", "—", "ـآ"],
   ["ب", "be", "b", "ب", "بـ", "ـبـ", "ـب"],
   ["پ", "pe", "p", "پ", "پـ", "ـپـ", "ـپ"],
   ["ت", "te", "t", "ت", "تـ", "ـتـ", "ـت"],
   ["ث", "se", "s", "ث", "ثـ", "ـثـ", "ـث"]],
   "renk": ["s", "", "", "", "", "", ""]}],
 "kartBaslik": "Altı Harfle İlk Kelimeler (dokun, dinle)",
 "kartlar": [
  ["آب", "su", "آب"],
  ["بابا", "baba", "بابا"],
  ["پا", "ayak", "پا"],
  ["تب", "ateş", "تب"],
  ["ثابت", "sabit", "ثابت"],
  ["تاب", "ışık, ısı, dayanma", "تاب"]],
 "notlar": [
  "<b>Nokta sayısı:</b> <span class='fa'>ب</span> ve <span class='fa'>ت</span> farklı harflerdir, yalnız noktaları farklıdır. Okurken noktayı kaçırmamak için her harfi nokta sayısıyla birlikte söyleyin.",
  "<b>Ünlü yazımı:</b> Kelimenin başındaki <span class='fa'>آ</span> her zaman uzun <i>â</i> okutur; kelime ortasındaki <span class='fa'>ا</span> de uzun <i>â</i> okutur. Kısa ünlüler (zeber, zîr, pîş) sonraki ünitede gelir."],
 "ornekler": [
  ["آب", "Âb", "Su"],
  ["بابا", "Bâbâ", "Baba"],
  ["پا", "Pâ", "Ayak"],
  ["تب", "Tab", "Ateş"],
  ["ثابت", "Sâbet", "Sabit"],
  ["تاب", "Tâb", "Işık, ısı"],
  ["با", "Bâ", "İle, birlikte"],
  ["تا", "Tâ", "-e kadar"],
  ["آبا", "Âbâ", "Atalar"],
  ["بات", "Bât", "Tanınmış bir ad (ünlü ile)"]]},
"bosluk": [
 {"s": "___ من دوست دارد.", "c": ["بابا", "پا", "تب"], "d": 0, "tr": "Baba beni sever."},
 {"s": "من ___ دارم.", "c": ["تب", "آب", "تاب"], "d": 0, "tr": "Ateşim var."},
 {"s": "___ خنک است.", "c": ["آب", "پا", "بابا"], "d": 0, "tr": "Su serin."},
 {"s": "با ___ و تاب", "c": ["آب", "پا", "تب"], "d": 0, "tr": "Coşkuyla."},
 {"s": "این کار ___ است.", "c": ["ثابت", "تاب", "آبا"], "d": 0, "tr": "Bu iş sabittir."},
 {"s": "___ من بیا.", "c": ["با", "آب", "پا"], "d": 0, "tr": "Benimle gel."},
 {"s": "___ من درد می‌کند.", "c": ["پای", "آب", "تب"], "d": 0, "tr": "Ayağım ağrıyor."},
 {"s": "آقای ___ آمد.", "c": ["بابا", "تاب", "ثابت"], "d": 0, "tr": "Baba geldi."}],
"secim": [
 {"c": ["آب", "آیا"], "d": 0, "neden": "آب آ ile başlar ve uzun â okutur", "tr": "Hangisi «su»?"},
 {"c": ["بابا", "پاپا"], "d": 0, "neden": "بابا'nın ilk harfi ب (be) ve nokta bir altta", "tr": "Hangisi «baba»?"},
 {"c": ["تب", "پت"], "d": 0, "neden": "تب ت (te) ile başlar: iki nokta üstte", "tr": "Hangisi «ateş»?"},
 {"c": ["ثابت", "تابت"], "d": 0, "neden": "ثابت ث (se) ile başlar: üç nokta üstte", "tr": "Hangisi «sabit»?"},
 {"c": ["پا", "با"], "d": 0, "neden": "پا'da üç nokta altta (pe)", "tr": "Hangisi «ayak»?"},
 {"c": ["تاب", "ثاب"], "d": 0, "neden": "تاب'ın ilk harfi ت (te)", "tr": "Hangisi «ışık, ısı»?"},
 {"c": ["آبا", "اپا"], "d": 0, "neden": "آبا'nın başında uzun â vardır", "tr": "Hangisi «atalar»?"},
 {"c": ["بابا", "یابا"], "d": 0, "neden": "بابا ب (be) ile başlar", "tr": "Hangisi «baba»?"}],
"esle": [
 ["آب", "آ"],
 ["بابا", "ب"],
 ["پا", "پ"],
 ["تب", "ت"],
 ["ثابت", "ث"],
 ["تاب", "ت"]],
"okuma": {"baslik": "Harflerle İlk Okuma", "baslikTr": "Harflerle ilk okuma", "paragraflar": [
 ["آ، ب، پ، ت، ث. این شش حرف است. آ و ا ساده‌اند. ب را یک نقطه‌اش پایین است. پ سه نقطه‌اش پایین است.", "A, be, pe, te, se. Bu altı harftir. Elif ve elif-i med kolaydır. Be'nin noktası altta bir tanedir. Pe'nin altında üç nokta vardır."],
 ["بابا آب می‌خواهد. بابا پا درد دارد. او تب ندارد، اما خسته است.", "Baba su istiyor. Babanın ayağı ağrıyor. Ateşi yok, ama yorgun."],
 ["ثابت باش و با آرامش بخوان. کلمهٔ آب را دو بار بگو. بابا و پسرش هر روز این شش حرف را تکرار می‌کنند تا خوب یاد بگیرند.", "Sabit ol ve sakin sakin oku. Su kelimesini iki kez söyle."]],
 "sorular": [
  {"s": "کدام حرف پ است؟", "tr": "Hangisi pe harfidir?", "c": ["پ", "ب", "ت"], "d": 0},
  {"s": "بابا چه می‌خواهد؟", "tr": "Baba ne istiyor?", "c": ["آب", "تب", "پا"], "d": 0},
  {"s": "کدام کلمه «ayak» است؟", "tr": "Hangisi «ayak» kelimesi?", "c": ["پا", "تا", "با"], "d": 0},
  {"s": "ثابت یعنی چه؟", "tr": "Sabit ne demek?", "c": ["sabit, değişmeyen", "hızlı", "yeşil"], "d": 0},
  {"s": "چند حرف یاد گرفتیم؟", "tr": "Kaç harf öğrendik?", "c": ["شش", "هفت", "پنج"], "d": 0}]},
"kur": [
 {"tr": "Baba su istiyor.", "parca": ["بابا", "آب", "می‌خواهد."], "sahte": ["تاب"]},
 {"tr": "Ayağım sabit.", "parca": ["پا", "ام", "ثابت است."], "sahte": ["آب"]},
 {"tr": "Ateşim var.", "parca": ["من", "تب", "دارم."], "sahte": ["بابا"]},
 {"tr": "Su ve baba.", "parca": ["آب", "و", "بابا."], "sahte": ["ثابت"]},
 {"tr": "Atalarımız.", "parca": ["آبای ما."], "sahte": ["ثبت"]}],
"kelimeler": [
 {"k": "آب", "ok": "âb", "t": "isim", "tr": "su", "tanim": "آشامیدنی بی‌رنگ و بی‌بو", "tanimTr": "Renksiz ve kokusuz içilen sıvı.", "ornek": "آب خنک است.", "ornekOk": "Âb ḫonak ast.", "ornekTr": "Su serin."},
 {"k": "بابا", "ok": "bâbâ", "t": "isim", "tr": "baba", "tanim": "پدر، پدرِ خانواده", "tanimTr": "Baba, aile reisi.", "ornek": "بابا آمد.", "ornekOk": "Bâbâ âmad.", "ornekTr": "Baba geldi."},
 {"k": "پا", "ok": "pâ", "t": "isim", "tr": "ayak", "tanim": "عضوی که با آن راه می‌رویم", "tanimTr": "Yürümek için kullanılan vücut uzvu.", "ornek": "پای من درد دارد.", "ornekOk": "Pây-e man dard dârad.", "ornekTr": "Ayağım ağrıyor."},
{"k": "آبا", "ok": "âbâ", "t": "isim", "tr": "atalar", "tanim": "پدران و نیاکان", "tanimTr": "Atalar, soydaşlar.", "ornek": "آبای ما ایرانی بودند.", "ornekOk": "Âbâ-ye mâ irâni budand.", "ornekTr": "Atalarımız İranlıydı."},
 {"k": "ثبت", "ok": "sabt", "t": "isim", "tr": "kayıt", "tanim": "نوشتن چیزی در دفتر برای نگه داشتن", "tanimTr": "Bir şeyi kayda geçirme.", "ornek": "نام من ثبت شد.", "ornekOk": "Nâm-e man sabt şod.", "ornekTr": "Adım kaydedildi."},
  {"k": "ثابت", "ok": "sâbet", "t": "sıfat", "tr": "sabit", "tanim": "آنچه تغییر نمی‌کند", "tanimTr": "Değişmeyen.", "ornek": "قیمت ثابت است.", "ornekOk": "Qeymat sâbet ast.", "ornekTr": "Fiyat sabittir."},
 {"k": "تاب", "ok": "tâb", "t": "isim", "tr": "ışık, ısı", "tanim": "گرمی و روشنی آفتاب", "tanimTr": "Güneşin ısısı ve ışığı.", "ornek": "آفتاب تابان است.", "ornekOk": "Âftâb tâbân ast.", "ornekTr": "Güneş parlıyor."},
 {"k": "با", "ok": "bâ", "t": "edat", "tr": "ile, birlikte", "tanim": "همراه با", "tanimTr": "Birlikte olma durumu.", "ornek": "با بابا می‌روم.", "ornekOk": "Bâ bâbâ mi-ravam.", "ornekTr": "Babamla giderim."},
],
"hikaye": {"baslik": "Babanın Ateşi", "baslikTr": "Babanın ateşi", "paragraflar": [
 ["بابا امروز صبح زود از خواب بیدار شد. او یک لیوان آب خورد و گفت: «هوا خیلی گرم است!» آفتاب تابان بود، اما باد خنکی هم می‌آمد.", "Baba bugün sabah erkenden uykudan uyandı. Bir bardak su içti ve dedi ki: «Hava çok sıcak!» Güneş parlıyordu, ama serin bir rüzgâr da esiyordu."],
 ["کنار در، پای من درد می‌کرد. بابا گفت: «پا را صبح تا شب نگه دار و آرام باش.» من کمی گرم شده بودم، اما حالم خوب شد. پایم دیگر درد نکرد.", "Kapının yanında ayağım ağrıyordu. Baba dedi ki: «Ayağını sabaha kadar dinlendir ve sakin ol.» Biraz ateşim vardı, ama iyileştim. Ateşim düştü ve ayağım artık ağrımadı."],
 ["شب، بابا کنار تخت من نشست. ما با هم کتاب خواندیم و به آرامی خندیدیم. این روز در یادم ثابت ماند. آن روز را با آب و تاب برای مادرم تعریف کردم و نام آن را در دفترم ثبت کردم. آبا و اجدادم هم چنین می‌کردند.", "Gece Baba yatağımın kenarına oturdu. Birlikte kitap okuduk ve yavaşça güldük. Bu gün aklımda sabit kaldı. O günü coşkuyla anneme anlattım."],
 ["صبح روز بعد، آفتاب دوباره تابید و همه چیز آرام شد. بابا با لبخند گفت: «حالا کار ما ثابت شد.» من آب خوردم، پا را روی زمین گذاشتم و به بابا گفتم: «حالم ثابت و خوب است.»", "Ertesi sabah güneş yeniden doğdu ve her şey sakinleşti. Su içtim, ayağımı yere bastım ve Babaya dedim ki: «Halim sabit ve iyi.»"]],
 "sorular": [
  {"s": "بابا صبح چه خورد؟", "tr": "Baba sabah ne içti?", "c": ["آب", "تب", "چای"], "d": 0},
  {"s": "کدام عضو درد می‌کرد؟", "tr": "Hangi uzuv ağrıyordu?", "c": ["پا", "آب", "تاب"], "d": 0},
  {"s": "بابا چه گفت؟", "tr": "Baba ne dedi?", "c": ["پا را نگه دار", "بیا بیرون", "دویدن"], "d": 0},
  {"s": "شب چه کردند؟", "tr": "Gece ne yaptılar?", "c": ["کتاب خواندند", "دویدند", "آب خوردند"], "d": 0},
  {"s": "پای من چه شد؟", "tr": "Ayağıma ne oldu?", "c": ["درد نکرد", "زیاد شد", "شکست"], "d": 0},
  {"s": "آفتاب چگونه بود؟", "tr": "Güneş nasıldı?", "c": ["تابان", "سیاه", "بارانی"], "d": 0}],
 "ozet": {"tr": "Baba ve çocuk bir gün içinde suyla, ateşle ve kitapla ilgilenirler.", "parca": ["بابا", "آب", "خورد", "و", "تب", "کم شد."], "sahte": ["پاپا", "یابا"]}},
"diyaloglar": [
 {"baslik": "Kapıda Ağrı (Baba ve Emre)", "durum": "Emre ayağını inciterek eve gelir, babası ona su verir.", "kisiler": {"Bâbâ": 1, "Emre": 3}, "satirlar": [
  ["Bâbâ", "سلام، چه شده؟", "Salâm, çe şode?", "Selam, ne oldu?"],
  ["Emre", "پایم درد می‌کند.", "Pâyam dard mi-konad.", "Ayağım ağrıyor."],
  ["Bâbâ", "آب بخور و بنشین.", "Âb bo-ḫor va beneşin.", "Su iç ve otur."],
  ["Emre", "ممنون، بابا. آب خنک است.", "Mamnun, Bâbâ. Âb ḫonak ast.", "Teşekkürler baba. Su serin."],
  ["Bâbâ", "تب داری؟", "Tab dâri?", "Ateşin var mı?"],
  ["Emre", "نه، تب ندارم، فقط خسته‌ام.", "Na, tab nadâram, faqat ḫaste-am.", "Hayır, ateşim yok, sadece yorgunum."],
  ["Bâbâ", "پس امشب زود بخواب.", "Pas emşab zud bekhâb.", "O zaman bu gece erken yat."],
  ["Emre", "چشم بابا. تا فردا خوب می‌شوم.", "Češm Bâbâ. Tâ fardâ ḫub mi-şavam.", "Tamam baba. Yarına kadar iyileşirim."]]}],
"tekrar": None,
}
U.pop("tekrar")

if __name__ == "__main__":
    yaz(U)
