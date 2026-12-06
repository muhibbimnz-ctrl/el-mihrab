# Elifbâ Ünite 2 — Cim Ailesi ve Dal (ج چ ح خ د ذ)
# Çalıştır: python3 tools/farsca/e_02.py  →  data/farsca-ders/e-02.json
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "e-02",
"giris": {"baslik": "Cim Ailesini Dinle", "cumleler": [
 ["جان!", "Cân!", "Canım!"],
 ["چای.", "Çây.", "Çay."],
 ["خواب.", "Ḫâb.", "Uyku."],
 ["داد.", "Dâd.", "Feryat / bağırış."],
 ["خانه ما بزرگ است.", "Ḫâne-ye mâ bozorg ast.", "Evimiz büyük."],
 ["حال تو خوب است؟", "Hâl-e to ḫub ast?", "Nasılsın?"]]},
"gramer": {
 "baslik": "Cim Ailesi: Nokta Farkı ve Ayırt Etme",
 "aciklama": "Bu ünitede altı harf öğrenilir: <span class='fa'>ج چ ح خ د ذ</span>. <span class='fa'>ج</span>, <span class='fa'>چ</span> ve <span class='fa'>ح</span> aynı iskeleti paylaşır; yalnız noktaları farklıdır. <span class='fa'>ج</span> altta bir nokta, <span class='fa'>چ</span> altta üç nokta alır, <span class='fa'>ح</span> nokta almaz. <span class='fa'>خ</span> üstte bir nokta alır. <span class='fa'>د</span> ve <span class='fa'>ذ</span> ise sola bağlanmaz; yalnız sağdan gelen harfe bağlanır. Yani <span class='fa'>د</span> ve <span class='fa'>ذ</span> kendinden sonra gelen harfe bağlanmaz.",
 "tablolar": [
  {"baslik": "Cim ailesinin biçimleri", "satirlar": [
   ["Harf", "Adı", "Okunuşu", "Nokta", "Başta", "Ortada", "Sonda"],
   ["ج", "cim", "c", "1 alt", "جـ", "ـجـ", "ـج"],
   ["چ", "çe", "ç", "3 alt", "چـ", "ـچـ", "ـچ"],
   ["ح", "he-ye cimî", "ḥ (h)", "yok", "حـ", "ـحـ", "ـح"],
   ["خ", "ḫe", "ḫ", "1 üst", "خـ", "ـخـ", "ـخ"],
   ["د", "dâl", "d", "yok", "د", "—", "ـد"],
   ["ذ", "zâl", "z", "1 üst", "ذ", "—", "ـذ"]],
   "renk": ["s", "", "", "", "", "", ""]}],
 "kartBaslik": "Cim Ailesi İlk Kelimeler (dokun, dinle)",
 "kartlar": [
  ["جان", "can, canım", "جان"],
  ["چای", "çay", "چای"],
  ["خواب", "uyku", "خواب"],
  ["ذهن", "zihin", "ذهن"],
  ["داد", "feryat, bağırış", "داد"],
  ["حال", "hâl, durum", "حال"]],
 "notlar": [
  "<b>Nokta sayısı:</b> <span class='fa'>ج</span> ile <span class='fa'>چ</span> arasındaki fark yalnız noktalardadır: biri tek, biri üç noktalıdır. Okumadan önce noktayı kontrol edin.",
  "<b>Birleşmeyen harfler:</b> <span class='fa'>د</span> ve <span class='fa'>ذ</span> kendinden sonraki harfe bağlanmaz. Bu yüzden <span class='fa'>داد</span> kelimesinde iki <span class='fa'>د</span> ayrı durur ve ikincisinden sonra boşluk gibi bir ara vardır."],
 "ornekler": [
  ["جان", "Cân", "Can"],
  ["جا", "Câ", "Yer"],
  ["چای", "Çây", "Çay"],
  ["چاه", "Çâh", "Kuyu"],
  ["خواب", "Ḫâb", "Uyku"],
  ["خاک", "Ḫâk", "Toprak"],
  ["داد", "Dâd", "Feryat"],
  ["ذهن", "Zehn", "Zihin"],
  ["ذهن", "Zehn", "Zihin"],
  ["حال", "Hâl", "Durum"]]},
"bosluk": [
 {"s": "___ من، کجا هستی؟", "c": ["جان", "چای", "داد"], "d": 0, "tr": "Canım, neredesin?"},
 {"s": "صبح یک فنجان ___ خوردم.", "c": ["چای", "جان", "خواب"], "d": 0, "tr": "Sabah bir fincan çay içtim."},
 {"s": "شب زود به ___ رفتم.", "c": ["خواب", "خانه", "جا"], "d": 0, "tr": "Gece erkenden uyudum."},
 {"s": "این ___ من است.", "c": ["خانه", "چای", "داد"], "d": 0, "tr": "Bu benim evim."},
 {"s": "او با صدای بلند ___ زد.", "c": ["داد", "خواب", "حال"], "d": 0, "tr": "O yüksek sesle bağırdı."},
 {"s": "___ تو خوب است؟", "c": ["حال", "جان", "چای"], "d": 0, "tr": "Nasılsın?"},
 {"s": "روی میز یک ___ آب هست.", "c": ["جا", "خاک", "چاه"], "d": 0, "tr": "Masada bir yer var."},
 {"s": "حیاط ___ زیاد داشت.", "c": ["خاک", "داد", "جان"], "d": 0, "tr": "Bahçenin çok toprağı vardı."}],
"secim": [
 {"c": ["جان", "چان"], "d": 0, "neden": "جان'ın ilk harfi ج'dir, altında tek nokta vardır", "tr": "Hangisi «can»?"},
 {"c": ["چای", "جای"], "d": 0, "neden": "چای'ın ilk harfi altında üç noktalı چ'dir", "tr": "Hangisi «çay»?"},
 {"c": ["خواب", "حواب"], "d": 0, "neden": "خ üstte bir nokta alır", "tr": "Hangisi «uyku»?"},
 {"c": ["داد", "ذاد"], "d": 0, "neden": "د nokta almaz; ذ üstte nokta alır", "tr": "Hangisi «feryat»?"},
 {"c": ["خانه", "حانه"], "d": 0, "neden": "خانه'nin başında üstte nokta vardır", "tr": "Hangisi «ev»?"},
 {"c": ["حال", "خال"], "d": 0, "neden": "حال nokta almaz", "tr": "Hangisi «durum»?"},
 {"c": ["چاه", "جاه"], "d": 0, "neden": "چاه'da altta üç nokta vardır", "tr": "Hangisi «kuyu»?"},
 {"c": ["خاک", "حاک"], "d": 0, "neden": "خاک'ın başında üstte nokta vardır", "tr": "Hangisi «toprak»?"}],
"esle": [
 ["جان", "ج"],
 ["چای", "چ"],
 ["حال", "ح"],
 ["خواب", "خ"],
 ["داد", "د"],
 ["ذهن", "ذ"]],
"okuma": {"baslik": "Cim Ailesinde Bir Sabah", "baslikTr": "Cim ailesinde bir sabah", "paragraflar": [
 ["صبح که شد، حال من خوب بود. روی میز یک فنجان چای بود. خواب از سرم پرید.", "Sabah olunca halim iyiydi. Masada bir fincan çay vardı. Uyku gözümden uçtu."],
 ["خانه ما کوچک است، اما جای خوبی دارد. در حیاط خاک هست و یک چاه قدیمی. مادرم می‌گوید: «جان من، آرام باش.»", "Evimiz küçük ama güzel bir yeri var. Bahçede toprak ve eski bir kuyu var. Annem diyor ki: «Canım, sakin ol.»"],
 ["ظهر دوستم داد زد: «بیا بیرون!» ما از خانه رفتیم و کنار چاه نشستیم. ذهن من آرام شد.", "Öğlen arkadaşım bağırdı: «Dışarı gel!» Evden çıkıp kuyunun yanına oturduk. Zihnim sakinleşti."]],
 "sorular": [
  {"s": "صبح چه بود روی میز؟", "tr": "Sabah masada ne vardı?", "c": ["چای", "خواب", "خاک"], "d": 0},
  {"s": "خانه ما چگونه است؟", "tr": "Evimiz nasıl?", "c": ["کوچک اما جای خوبی دارد", "بزرگ و سرد", "در شهر دیگر"], "d": 0},
  {"s": "مادر چه گفت؟", "tr": "Anne ne dedi?", "c": ["آرام باش", "بدو", "بخواب"], "d": 0},
  {"s": "دوست کجا داد زد؟", "tr": "Arkadaş nerede bağırdı?", "c": ["بیا بیرون", "در آشپزخانه", "زیر تخت"], "d": 0},
  {"s": "ذهن من چه شد؟", "tr": "Zihnim ne oldu?", "c": ["آرام شد", "خراب شد", "گم شد"], "d": 0}]},
"kur": [
 {"tr": "Canım, sakin ol.", "parca": ["جان", "من،", "آرام باش."], "sahte": ["خانه"]},
 {"tr": "Bir fincan çay.", "parca": ["یک", "فنجان", "چای."], "sahte": ["داد"]},
 {"tr": "Evimiz küçük.", "parca": ["خانه", "ما", "کوچک است."], "sahte": ["چاه"]},
 {"tr": "Uyku ve ev.", "parca": ["خواب", "و", "خانه."], "sahte": ["حال"]}],
"kelimeler": [
 {"k": "جان", "ok": "cân", "t": "isim", "tr": "can", "tanim": "آنچه زنده بودن به آن است", "tanimTr": "Yaşamı sağlayan öz.", "ornek": "جان من، صبر کن.", "ornekOk": "Cân-e man, sabr kon.", "ornekTr": "Canım, sabret."},
 {"k": "چاه", "ok": "çâh", "t": "isim", "tr": "kuyu", "tanim": "گودالی عمیق برای رسیدن به آب", "tanimTr": "Su çıkarmak için açılan derin çukur.", "ornek": "چاه آب دارد.", "ornekOk": "Çâh âb dârad.", "ornekTr": "Kuyunun suyu var."},
 {"k": "خواب", "ok": "ḫâb", "t": "isim", "tr": "uyku", "tanim": "حالتی که انسان در آن می‌خوابد", "tanimTr": "İnsanın uyuduğu durum.", "ornek": "خواب خوبی داشتم.", "ornekOk": "Ḫâb-e ḫubi dâštam.", "ornekTr": "İyi bir uyku uyudum."},
 {"k": "ذهن", "ok": "zehn", "t": "isim", "tr": "zihin", "tanim": "قوهٔ اندیشیدن و فهمیدن", "tanimTr": "Düşünme ve anlama gücü.", "ornek": "ذهن من آرام است.", "ornekOk": "Zehn-e man ârâm ast.", "ornekTr": "Zihnim sakin."},
 {"k": "داد", "ok": "dâd", "t": "isim", "tr": "feryat", "tanim": "صدای بلند از روی ناراحتی", "tanimTr": "Acı ya da öfkeden çıkan yüksek ses.", "ornek": "او داد زد.", "ornekOk": "U dâd zad.", "ornekTr": "O bağırdı."},
 {"k": "خاک", "ok": "ḫâk", "t": "isim", "tr": "toprak", "tanim": "لایهٔ بالایی زمین", "tanimTr": "Yerin üst tabakası.", "ornek": "خاک باغ نرم است.", "ornekOk": "Ḫâk-e bâḡ narm ast.", "ornekTr": "Bahçenin toprağı yumuşak."},
 {"k": "حال", "ok": "hâl", "t": "isim", "tr": "durum, hâl", "tanim": "وضعیتی که انسان در آن است", "tanimTr": "İnsanın içinde bulunduğu durum.", "ornek": "حالم خوب است.", "ornekOk": "Hâlam ḫub ast.", "ornekTr": "Halim iyi."},
 {"k": "جا", "ok": "câ", "t": "isim", "tr": "yer", "tanim": "مکان یا محلی", "tanimTr": "Bir mekân ya bölge.", "ornek": "جای خوبی است.", "ornekOk": "Câ-ye ḫubi ast.", "ornekTr": "İyi bir yer."}],
"hikaye": {"baslik": "Sabah Dağ Yolu", "baslikTr": "Sabah yolculuğu", "paragraflar": [
 ["امروز صبح، من از خواب بیدار شدم و به آشپزخانه رفتم. روی میز یک فنجان چای بود. جان مادرم، حال تو خوب است؟ من گفتم: «بله، خوبم.» مادرم خندید و گفت: «پس امروز با من به بازار بیا.»", "Bugün sabah uykudan uyandım ve mutfağa gittim. Masada bir fincan çay vardı. Canım anneciğim, sen iyi misin? Ben dedim ki: «Evet, iyiyim.» Annem güldü ve dedi ki: «O zaman bugün benimle pazara gel.»"],
 ["بعد از چای، به حیاط رفتم. همه جا خاک بود و باد خنکی می‌آمد. خانه ما بزرگ است، اما حیاط کوچک است. در گوشه‌ی حیاط یک چاه قدیمی بود که کسی دیگر از آن آب نمی‌کشید.", "Çaydan sonra bahçeye çıktım. Her yer toprak doluydu ve serin bir rüzgâr esiyordu. Evimiz büyük ama bahçe küçük. Bahçenin bir köşesinde artık kimsenin su çekmediği eski bir kuyu vardı."],
 ["عصر، دوستم با صدای بلند داد زد: «بیا بیرون!» ما با هم به بازار رفتیم و جا برای نشستن پیدا کردیم. در آنجا چای خوردیم و از روزهای خوب گفتیم. او حرف می‌زد و من گوش می‌دادم.", "Akşam arkadaşım yüksek sesle bağırdı: «Dışarı gel!» Birlikte çarşıya gittik ve oturacak bir yer bulduk. Orada çay içtik ve güzel günlerden konuştuk. O konuşuyordu, ben dinliyordum."],
 ["شب، زود به خانه برگشتم و روی تخت دراز کشیدم. خواب خوبی داشتم. فکر کردم که امروز یک روز ساده و خوب بود و ذهن من آرام شد.", "Gece erkenden eve döndüm ve yatağa uzandım. İyi bir uyku uyudum. Bugünün sade ve güzel bir gün olduğunu düşündüm ve zihnim sakinleşti."]],
 "sorular": [
  {"s": "صبح روی میز چه بود؟", "tr": "Sabah masada ne vardı?", "c": ["یک فنجان چای", "نان", "میوه"], "d": 0},
  {"s": "مادر چه پیشنهادی داد؟", "tr": "Anne ne önerdi?", "c": ["به بازار بیا", "بخواب", "برو مدرسه"], "d": 0},
  {"s": "حیاط چگونه بود؟", "tr": "Bahçe nasıldı?", "c": ["پر از خاک", "پر از برف", "پر از گل"], "d": 0},
  {"s": "دوست کجا داد زد؟", "tr": "Arkadaş nerede bağırdı?", "c": ["بیا بیرون", "در آشپزخانه", "زیر تخت"], "d": 0},
  {"s": "شب چه کردم؟", "tr": "Gece ne yaptım?", "c": ["روی تخت دراز کشیدم", "به بازار رفتم", "نقاشی کردم"], "d": 0},
  {"s": "ذهن من چه شد؟", "tr": "Zihnim ne oldu?", "c": ["آرام شد", "خراب شد", "گرم شد"], "d": 0}],
 "ozet": {"tr": "Sabah çayla başlayan gün, dostla çarşıda ve güzel bir uykuyla biter.", "parca": ["صبح", "با چای", "شروع شد", "و شب", "با خواب خوب", "تمام شد."], "sahte": ["داد", "چاه"]}},
"diyaloglar": [
 {"baslik": "Pazarda Çay (Anne ve Kız)", "durum": "Anne ve kızı pazarda bir çay dükkânının önünde buluşurlar.", "kisiler": {"Mâdar": 0, "Sâra": 2}, "satirlar": [
  ["Mâdar", "جان من، بیا اینجا.", "Cân-e man, biyâ incâ.", "Canım, buraya gel."],
  ["Sâra", "مادر، چای می‌خواهم.", "Mâdar, çây mi-ḫâham.", "Anne, çay istiyorum."],
  ["Mâdar", "چای داغ است، صبر کن.", "Çây dâḡ ast, sabr kon.", "Çay sıcak, bekle."],
  ["Sâra", "باشد. حال تو خوب است؟", "Bâşad. Hâl-e to ḫub ast?", "Tamam. Sen iyi misin?"],
  ["Mâdar", "بله، خوبم. امروز خانه بمان.", "Bale, ḫubam. Emruz ḫâne bemân.", "Evet, iyiyim. Bugün evde kal."],
  ["Sâra", "نه، من به بازار می‌روم.", "Na, man be bâzâr mi-ravam.", "Hayır, ben çarşıya gidiyorum."],
  ["Mâdar", "پس زیاد داد نزن.", "Pas ziyâd dâd nazan.", "O zaman çok bağırma."],
  ["Sâra", "باشد، آرام حرف می‌زنم.", "Bâşad, ârâm ḥarf mi-zanam.", "Tamam, sakin konuşurum."]]}],
"tekrar": None,
}
U.pop("tekrar")

if __name__ == "__main__":
    yaz(U)
