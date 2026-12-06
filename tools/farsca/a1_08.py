# A1 Ünite 8 — Eşyalar ve Renkler (sıfat tamlaması: کیفِ آبی؛ çoğul ـها ve ـان)
# Çalıştır: python3 tools/farsca/a1_08.py  →  data/farsca-ders/a1-08.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-08",
"giris": {"baslik": "Renkler ve Eşyalar", "cumleler": [
 ["این کیفِ آبی من است.", "In kif-e âbi-ye man ast.", "Bu benim mavi çantam."],
 ["بشقاب‌ها روی میز هستند.", "Boşqâb-hâ ruy-e miz hastand.", "Tabaklar masanın üstünde."],
 ["لباسِ سفید را دوست دارم.", "Lebâs-e sefid-râ dust dâram.", "Beyaz kıyafeti seviyorum."],
 ["گلدانِ قرمز زیباست.", "Goldân-e qermez zibâst.", "Kırmızı vazo güzel."],
 ["کفش‌های سیاه کجاست؟", "Kafš-hâ-ye siyâh kojâst?", "Siyah ayakkabılar nerede?"],
 ["دوستانِ من کتری‌های زرد دارند.", "Dustân-e man kettari-hâ-ye zard dârand.", "Arkadaşlarımın sarı çaydanlıkları var."]]},
"gramer": {
 "baslik": "Sıfat Tamlaması (ـِ) ve Çoğul (ـها، ـان)",
 "aciklama": "Farsçada sıfat, isimden <b>sonra</b> gelir ve aralarına <b>ـِ</b> (izafe) konur: <span class='fa'>کیفِ آبی</span> = mavi çanta. Renk ve nitelik bu şekilde gelir: <span class='fa'>لباسِ سفید</span> = beyaz kıyafet.<br><br><b>Çoğul:</b> Cansız varlıklar için genellikle <span class='fa'>ـها</span>، insanlar ve canlılar için <span class='fa'>ـان</span> gelir: <span class='fa'>کتاب‌ها</span>، <span class='fa'>دوستان</span>. Çoğulda sıfat da çoğul olabilir ya da tekil kalabilir; <span class='fa'>کیفِ آبی‌ها</span> de kullanılabilir, ama genelde <span class='fa'>کیف‌های آبی</span> denir.",
 "tablolar": [
  {"baslik": "Tekil ve çoğul", "satirlar": [
   ["Tekil", "Çoğul", "Türkçe", "Okunuş", "Not"],
   ["کیف", "کیف‌ها", "çanta(lar)", "kîf-hâ", "cansız: ـها"],
   ["بشقاب", "بشقاب‌ها", "tabak(lar)", "boşqâb-hâ", "cansız: ـها"],
   ["دوست", "دوستان", "arkadaş(lar)", "dustân", "insan: ـان"],
   ["کتری", "کتری‌ها", "çaydanlık(lar)", "kettari-hâ", "cansız: ـها"]]}
 ],
 "kartlar": [
  ["کیفِ آبی", "mavi çanta", "کیفِ آبی"],
  ["لباسِ سفید", "beyaz kıyafet", "لباسِ سفید"],
  ["بشقاب‌ها", "tabaklar", "بشقاب‌ها"],
  ["دوستان", "arkadaşlar", "دوستان"],
  ["رنگ قرمز", "kırmızı renk", "رنگ قرمز"],
  ["کفش‌های سیاه", "siyah ayakkabılar", "کفش‌های سیاه"]],
 "notlar": [
  "<b>Sıfat yeri:</b> Farsçada sıfat isimden sonra gelir: <span class='fa'>خانهٔ بزرگ</span> = büyük ev. Aralarında <span class='fa'>ـِ</span> bulunur.",
  "<b>Renk:</b> Renk adları sıfat gibi çalışır: <span class='fa'>رنگ آبی</span> = mavi renk. Renk sorusu: <span class='fa'>رنگش چیست؟</span> = Rengi ne?"],
 "ornekler": [
  ["این گلدانِ زرد است.", "In goldân-e zard ast.", "Bu sarı vazo."],
  ["بشقاب‌های آبی روی میز هستند.", "Boşqâb-hâ-ye âbi ruy-e miz hastand.", "Mavi tabaklar masanın üstünde."],
  ["دوستانِ او مهربان هستند.", "Dustân-e u mehrabân hastand.", "Onun arkadaşları nazik."],
  ["کتابِ جدیدِ من سبز است.", "Ketâb-e jadid-e man sabz ast.", "Yeni kitabım yeşil."],
  ["چاقوها کجا هستند؟", "Çâqu-hâ kojâ hastand?", "Bıçaklar nerede?"],
  ["کاسه‌ی سفید روی میز است.", "Kâse-ye sefid ruy-e miz ast.", "Beyaz kâse masanın üstünde."],
  ["قاشق و چنگال‌ها کنار بشقاب هستند.", "Qâşoq va çangâl-hâ kenâr-e boşqâb hastand.", "Kaşıklar ve çatallar tabağın yanında."],
  ["فنجان‌های صورتی را ببین.", "Fenjân-hâ-ye surati râ bebin.", "Pembe fincanlara bak."],
  ["ساک‌های قهوه‌ای زیر میز هستند.", "Sâk-hâ-ye qahvei zir-e miz hastand.", "Kahverengi çantalar masanın altında."],
  ["قاب‌عکسِ سیاه روی دیوار است.", "Qâb-e 'aks-e siyâh ruy-e divâr ast.", "Siyah çerçeveli fotoğraf duvarda."]]},
 "bosluk": [
  {"s": "کیف ___ من است.", "c": ["آبی", "آبی‌ها", "آبیان"], "d": 0, "tr": "Benim mavi çantam."},
  {"s": "بشقاب___ روی میز هستند.", "c": ["ها", "ان", "های"], "d": 0, "tr": "Tabaklar masanın üstünde."},
  {"s": "دوست___ من مهربان هستند.", "c": ["ان", "ها", "های"], "d": 0, "tr": "Arkadaşlarım nazik."},
  {"s": "لباسِ ___ را دوست دارم.", "c": ["سفید", "سفیدها", "سفیدان"], "d": 0, "tr": "Beyaz kıyafeti seviyorum."},
  {"s": "رنگ ___ زیباست.", "c": ["قرمز", "قرمزان", "قرمزها"], "d": 0, "tr": "Kırmızı renk güzel."},
  {"s": "کفش‌های ___ کجاست؟", "c": ["سیاه", "سیاهان", "سیاه‌ها"], "d": 0, "tr": "Siyah ayakkabılar nerede?"}],
 "secim": [
  {"c": ["کیفِ آبی من است.", "کیف آبی من است."], "d": 0, "neden": "Sıfat izafe ile bağlanır"},
  {"c": ["بشقاب‌ها روی میز.", "بشقاب‌ان روی میز."], "d": 0, "neden": "Cansız isimler ـها alır"},
  {"c": ["دوستان من هستند.", "دوست‌ها من هستند."], "d": 0, "neden": "İnsanlar için ـان"},
  {"c": ["گلدانِ قرمز زیباست.", "گلدان قرمزان زیباست."], "d": 0, "neden": "Sıfat sıfat gibi kalır; ـان eklenmez"},
  {"c": ["رنگ سفید زیبا است.", "رنگ سفیدها زیبا است."], "d": 0, "neden": "Renk sıfatı tekil kalır"},
  {"c": ["کتاب‌های سبز اینجاست.", "کتاب سبزان اینجاست."], "d": 0, "neden": "Cansız çoğulu ـها"}],
 "diyaloglar": [
  {"baslik": "Bu Kimin Çantası? (Emre ve Sara)", "durum": "Sınıfta Emre ve Sara bir çanta arıyor.",
   "kisiler": {"Emre": 0, "Sara": 1}, "satirlar": [
   ["Emre", "این کیف چه رنگی است؟", "In kif çe rangi ast?", "Bu çantanın rengi ne?"],
   ["Sara", "کیفِ آبی است. مال من نیست.", "Kif-e âbi ast. Mâl-e man nist.", "Mavi çanta. Benim değil."],
   ["Emre", "پس مال کیست؟", "Pas mâl-e kist?", "O zaman kimin?"],
   ["Sara", "شاید مال دوستان‌ات باشد. آنها کیف‌های آبی دارند.", "Šâyad mâl-e dustân-at bâšad. Ânhâ kif-hâ-ye âbi dârand.", "Belki arkadaşlarının olabilir. Onların mavi çantaları var."],
   ["Emre", "نه، آنها کیف‌های سفید دارند. این کیف زرد است.", "Na, ânhâ kif-hâ-ye sefid dârand. In kif zard ast.", "Hayır, onların beyaz çantaları var. Bu çanta sarı."],
   ["Sara", "آه، پس مال کیست؟", "Âh, pas mâl-e kist?", "Ah, o zaman kimin?"],
   ["Emre", "بیا ببینیم. اسمش روی آن نوشته شده.", "Biyâ bebinim. Esmaš ruy-e ân neveşte šode.", "Gel bakalım. Adı üstüne yazılmış."],
   ["Sara", "مریم! این کیف مریم است.", "Maryam! In kif-e Maryam ast.", "Meryem! Bu çanta Meryem'in."],
   ["Emre", "پس دوستانِ ما کیف‌های زیادی دارند!", "Pas dustân-e mâ kif-hâ-ye ziyâdi dârand!", "O zaman arkadaşlarımızın çok çantası var!"],
   ["Sara", "بله، کیف‌های رنگی و قشنگ دارند.", "Bale, kif-hâ-ye rangi va qašang dârand.", "Evet, renkli ve güzel çantaları var."],
   ["Emre", "این کفش‌های سیاه هم مال کیست؟", "In kafš-hâ-ye siyâh ham mâl-e kist?", "Bu siyah ayakkabılar da kimin?"],
   ["Sara", "نمی‌دانم. شاید مال آقای کریمی باشد.", "Nemi-dânam. Šâyad mâl-e âqây-e Kerimi bâšad.", "Bilmiyorum. Belki Bay Kerimi'nindir."],
   ["Emre", "بیا برای آنها یک یادداشت بگذاریم.", "Biyâ barây-e ânhâ yek yâddâšt beguzârim.", "Onlar için bir not bırakalım."],
   ["Sara", "خوب است! روی بشقاب‌ها بنویسیم؟", "Ḫub ast! Ruy-e boşqâb-hâ benevisim?", "Güzel! Tabakların üstüne yazalım mı?"],
   ["Emre", "نه، روی کاغذ سفید بنویسیم.", "Na, ruy-e kâğaz-e sefid benevisim.", "Hayır, beyaz kâğıda yazalım."],
   ["Sara", "باشد! من می‌نویسم و تو بگذار.", "Bâşad! Man mi~nevisam va to beguzâr.", "Olur! Ben yazarım, sen bırak."]]},
  {"baslik": "Yeni Alışveriş (Meryem ve Ali)", "durum": "Meryem ve Ali pazarda eşya ve renkleri konuşuyor.",
   "kisiler": {"Meryem": 0, "Ali": 1}, "satirlar": [
   ["Meryem", "علی، این لیوان‌ها چه رنگی هستند؟", "'Ali, in livân-hâ çe rangi hastand?", "Ali, bu bardaklar ne renk?"],
   ["Ali", "آبی و سبز. آنها خیلی قشنگ‌اند.", "Âbi va sabz. Ânhâ ḫeyli qašang-and.", "Mavi ve yeşil. Çok güzeller."],
   ["Meryem", "من لیوان‌های سفید را ترجیح می‌دهم.", "Man livân-hâ-ye sefid-râ tarjiḥ mi~dahâm.", "Ben beyaz bardakları tercih ederim."],
   ["Ali", "پس این فنجان‌های صورتی را بخر.", "Pas in fenjân-hâ-ye surati-râ bḫar.", "O zaman şu pembe fincanları al."],
   ["Meryem", "صورتی برای خانه‌ی ما خیلی شاد است!", "Surati barây-e ḫâne-ye mâ ḫeyli šâd ast!", "Pembe evimiz için çok neşeli olur!"],
   ["Ali", "و آن کتری زرد را هم ببین.", "Va ân kettari-ye zard-râ ham bebin.", "Bir de şu sarı çaydanlığa bak."],
   ["Meryem", "عالی است! کتری زرد برای چای خیلی خوب است.", "Âli ast! Kettari-ye zard barây-e çây ḫeyli ḫub ast.", "Harika! Sarı çaydanlık çay için çok uygun."],
   ["Ali", "قاشق‌ها و چاقوها کجا هستند؟", "Qâşoq-hâ va çâqu-hâ kojâ hastand?", "Kaşıklar ve bıçaklar nerede?"],
   ["Meryem", "آن‌ها روی میز کنار کاسه‌های آبی هستند.", "Ânhâ ruy-e miz kenâr-e kâse-hâ-ye âbi hastand.", "Onlar mavi kâselerin yanındaki masada."],
   ["Ali", "این ساک قهوه‌ای را هم بخریم؟", "In sâk-e qahvei-râ ham bḫarim?", "Bu kahverengi çantayı da alalım mı?"],
   ["Meryem", "بله، برای کتاب‌های من خوب است.", "Bale, barây-e ketâb-hâ-ye man ḫub ast.", "Evet, kitaplarım için iyi olur."],
   ["Ali", "پس همه را حساب کنیم.", "Pas hame-râ ḥesâb konim.", "O zaman hepsini hesaplayalım."],
   ["Meryem", "صبر کن! دوستانم هم منتظرند.", "Sabr kon! Dustânam ham montazerand.", "Bekle! Arkadaşlarım da bekliyor."],
   ["Ali", "خوب است. بیا به آن‌ها هم زنگ بزنیم.", "Ḫub ast. Biyâ be ânhâ ham zang bezanim.", "Güzel. Onları da arayalım."],
   ["Meryem", "باشد! زود بیایند.", "Bâşad! Zud biyâyand.", "Tamam! Erken gelsinler."]]}
 ],
 "esle": [
  ["این کیف چه رنگی است؟", "کیف آبی است."],
  ["بشقاب‌ها کجا هستند؟", "روی میز هستند."],
  ["دوستانت کجا هستند؟", "دوستانم در خانه هستند."],
  ["این کفش مال کیست؟", "مال من است."],
  ["قاشق کجاست؟", "قاشق کنار کاسه است."],
  ["رنگِ فنجان چیست؟", "فنجان صورتی است."]],
 "okuma": {"baslik": "بازار رنگ‌ها", "baslikTr": "Renkler Çarşısı", "paragraflar": [
  ["در بازار شهر یک مغازه‌ی کوچک هست که همه‌ی رنگ‌ها را دارد. روی دیوار مغازه بشقاب‌های رنگی چیده شده‌اند؛ قرمز، آبی، سبز، زرد و سفید. صاحب مغازه، خانم رضایی، هر روز صبح آن‌ها را تمیز می‌کند.",
   "Şehrin çarşısında her renge sahip küçük bir dükkân var. Duvarda renkli tabaklar dizili: kırmızı, mavi, yeşil, sarı ve beyaz. Dükkânın sahibi Hanım Rızâyî her sabah onları temizler."],
  ["کنار مغازه، یک فروشگاه لباس است. لباس‌های سیاه و سفید در یک قفسه، و لباس‌های صورتی و نارنجی در قفسه‌ی دیگر هستند. کفش‌های قهوه‌ای هم زیر پنجره گذاشته شده‌اند تا مشتری‌ها آن‌ها را ببینند.",
   "Dükkânın yanında bir giyim mağazası var. Siyah ve beyaz kıyafetler bir rafta, pembe ve turuncu olanlar başka bir rafta. Kahverengi ayakkabılar da müşteriler görsün diye pencerenin altına konmuş."],
  ["امره و سارا برای خرید ساک و کاسه آمده‌اند. سارا یک کاسه‌ی آبی انتخاب کرد و گفت: «این کاسه برای سالاد عالی است.» امره یک ساک زرد برای کتاب‌هایش برداشت و گفت: «این ساک هم به کتاب‌های من می‌خورد.»",
   "Emre ve Sara çanta ve kase almaya geldi. Sara mavi bir kase seçti ve dedi ki: «Bu kase salata için harika.» Emre kitapları için sarı bir çanta aldı ve dedi ki: «Bu çanta da kitaplarıma yakışır.»"],
  ["فروشنده گفت: «رنگ‌ها را دوست دارید؟ دوستان شما هم زیاد می‌آیند؛ آن‌ها همیشه کیف‌های رنگی می‌خرند.» امره لبخند زد و گفت: «بله، دوستانم رنگ‌ها را دوست دارند و هر کدام رنگ خودشان را دارند.»",
   "Satıcı dedi ki: «Renkleri seviyor musunuz? Arkadaşlarınız da çok gelir; onlar her zaman renkli çantalar alır.» Emre güldü ve dedi ki: «Evet, arkadaşlarım renkleri sever ve herkesin kendi rengi vardır.»"]
 ], "sorular": [
  {"s": "صاحب مغازه‌ی کوچک کیست؟", "tr": "Küçük dükkânın sahibi kim?", "c": ["خانم رضایی", "امره", "سارا"], "d": 0},
  {"s": "کاسه‌ای که سارا انتخاب کرد چه رنگی بود؟", "tr": "Sara'nın seçtiği kase ne renkti?", "c": ["آبی", "سفید", "زرد"], "d": 0},
  {"s": "کفش‌های قهوه‌ای کجا گذاشته شده‌اند؟", "tr": "Kahverengi ayakkabılar nerede?", "c": ["زیر پنجره", "روی سقف", "در انبار"], "d": 0},
  {"s": "امره برای کتاب‌هایش چه برداشت؟", "tr": "Emre kitapları için ne aldı?", "c": ["یک ساک زرد", "یک کیف سیاه", "یک قاب سبز"], "d": 0},
  {"s": "کدام رنگ‌ها روی دیوار مغازه بودند؟", "tr": "Dükkânın duvarında hangi renkler vardı?", "c": ["قرمز، آبی، سبز، زرد و سفید", "صورتی و نارنجی", "سیاه و قهوه‌ای"], "d": 0}]},
 "kur": [
  {"tr": "Bu benim mavi çantam.", "parca": ["این", "کیفِ آبی", "من است."], "sahte": ["کیف‌ها", "هستم."]},
  {"tr": "Tabaklar masanın üstünde.", "parca": ["بشقاب‌ها", "روی میز", "هستند."], "sahte": ["بشقاب‌ان", "هستیم."]},
  {"tr": "Beyaz kıyafeti seviyorum.", "parca": ["لباسِ سفید", "را", "دوست دارم."], "sahte": ["لباسان", "دارم؟"]},
  {"tr": "Arkadaşlarım nazik.", "parca": ["دوستانِ من", "مهربان", "هستند."], "sahte": ["دوست‌هایِ", "هستم."]}],
 "kelimeler": [
  {"k": "رنگ", "ok": "rang", "t": "isim", "tr": "renk", "tanim": "چیزی که ما با چشم می‌بینیم و آن را قرمز یا آبی می‌نامیم.", "tanimTr": "Gözle gördüğümüz ve kırmızı ya da mavi dediğimiz özellik.", "ornek": "رنگ این کیف زیباست.", "ornekOk": "Rang-e in kif zibâst.", "ornekTr": "Bu çantanın rengi güzel."},
  {"k": "قرمز", "ok": "qermez", "t": "sıfat", "tr": "kırmızı", "tanim": "رنگ خون و گل سرخ.", "tanimTr": "Kan ve kırmızı gül rengi.", "ornek": "گل قرمز دارم.", "ornekOk": "Gol-e qermez dârom.", "ornekTr": "Kırmızı bir çiçeğim var."},
  {"k": "آبی", "ok": "âbi", "t": "sıfat", "tr": "mavi", "tanim": "رنگ آسمان صاف و دریا.", "tanimTr": "Açık gökyüzü ve deniz rengi.", "ornek": "آسمان آبی است.", "ornekOk": "Âsemân âbi ast.", "ornekTr": "Gökyüzü mavi."},
  {"k": "سبز", "ok": "sabz", "t": "sıfat", "tr": "yeşil", "tanim": "رنگ برگ درخت.", "tanimTr": "Yaprak rengi.", "ornek": "برگ سبز است.", "ornekOk": "Barg sabz ast.", "ornekTr": "Yaprak yeşil."},
  {"k": "زرد", "ok": "zard", "t": "sıfat", "tr": "sarı", "tanim": "رنگ خورشید و لیمو.", "tanimTr": "Güneş ve limon rengi.", "ornek": "لیمو زرد است.", "ornekOk": "Limu zard ast.", "ornekTr": "Limon sarı."},
  {"k": "سیاه", "ok": "siyâh", "t": "sıfat", "tr": "siyah", "tanim": "رنگی که اصلاً روشنایی ندارد.", "tanimTr": "Hiç ışık içermeyen renk.", "ornek": "شب سیاه است.", "ornekOk": "Şab siyâh ast.", "ornekTr": "Gece siyah."},
  {"k": "سفید", "ok": "sefid", "t": "sıfat", "tr": "beyaz", "tanim": "رنگ برف و شیر.", "tanimTr": "Kar ve süt rengi.", "ornek": "برف سفید است.", "ornekOk": "Barf sefid ast.", "ornekTr": "Kar beyaz."},
  {"k": "صورتی", "ok": "surati", "t": "sıfat", "tr": "pembe", "tanim": "رنگی روشن که از قرمز و سفید ساخته می‌شود.", "tanimTr": "Kırmızı ve beyazdan oluşan açık renk.", "ornek": "گل صورتی زیباست.", "ornekOk": "Gol-e surati zibâst.", "ornekTr": "Pembe çiçek güzel."},
  {"k": "بشقاب", "ok": "boşqâb", "t": "isim", "tr": "tabak", "tanim": "ظرف کم‌عمق که روی آن غذا می‌گذاریم.", "tanimTr": "Üzerine yemek koyduğumuz sığ kap.", "ornek": "بشقاب را بشوی.", "ornekOk": "Boşqâb-râ bešuy.", "ornekTr": "Tabağı yıka."},
  {"k": "قاشق", "ok": "qâşoq", "t": "isim", "tr": "kaşık", "tanim": "وسیله‌ای برای خوردن سوپ و غذای آبکی.", "tanimTr": "Çorba ve sulu yemek yemeye yarayan alet.", "ornek": "قاشق را بیاور.", "ornekOk": "Qâşoq-râ biyâr.", "ornekTr": "Kaşığı getir."},
  {"k": "چنگال", "ok": "çangâl", "t": "isim", "tr": "çatal", "tanim": "وسیله‌ای با چند دندانه برای برداشتن غذا.", "tanimTr": "Yemek almaya yarayan dişli alet.", "ornek": "چنگال کنار بشقاب است.", "ornekOk": "Çangâl kenâr-e boşqâb ast.", "ornekTr": "Çatal tabağın yanında."},
  {"k": "چاقو", "ok": "çâqu", "t": "isim", "tr": "bıçak", "tanim": "وسیله‌ای تیز برای بریدن.", "tanimTr": "Kesmek için keskin alet.", "ornek": "چاقو تیز است.", "ornekOk": "Çâqu tiz ast.", "ornekTr": "Bıçak keskin."},
  {"k": "کاسه", "ok": "kâse", "t": "isim", "tr": "kâse", "tanim": "ظرف گرد و عمیق برای خوردن سوپ یا سالاد.", "tanimTr": "Çorba ya da salata için yuvarlak, derin kap.", "ornek": "کاسه‌ی سوپ را بیاور.", "ornekOk": "Kâse-ye sup-râ biyâr.", "ornekTr": "Çorba kâsesini getir."},
  {"k": "لباس", "ok": "lebâs", "t": "isim", "tr": "kıyafet", "tanim": "چیزی که انسان روی بدن می‌پوشد.", "tanimTr": "İnsanın vücuduna giydiği şey.", "ornek": "لباس جدید خریدم.", "ornekOk": "Lebâs-e jadid ḫaridam.", "ornekTr": "Yeni kıyafet aldım."},
  {"k": "کفش", "ok": "kafš", "t": "isim", "tr": "ayakkabı", "tanim": "چیزی که برای پا می‌پوشیم.", "tanimTr": "Ayağa giydiğimiz şey.", "ornek": "کفش‌هایم کوچک است.", "ornekOk": "Kafš-hâyam kučak ast.", "ornekTr": "Ayakkabılarım küçük."},
  {"k": "ساک", "ok": "sâk", "t": "isim", "tr": "çanta, torba", "tanim": "کیف دستی یا کیسه‌ای برای حمل وسایل.", "tanimTr": "Eşya taşımak için el çantası ya da torba.", "ornek": "ساک را روی میز گذاشتم.", "ornekOk": "Sâk-râ ruy-e miz gozâštam.", "ornekTr": "Torbayı masanın üstüne koydum."},
  {"k": "قاب", "ok": "qâb", "t": "isim", "tr": "çerçeve", "tanim": "چارچوبی که عکس یا تابلو را در آن می‌گذارند.", "tanimTr": "Fotoğraf ya da tablo konan çerçeve.", "ornek": "قاب عکس را روی دیوار زدم.", "ornekOk": "Qâb-e 'aks-râ ruy-e divâr zadam.", "ornekTr": "Fotoğraf çerçevesini duvara astım."},
  {"k": "گلدان", "ok": "goldân", "t": "isim", "tr": "saksı, vazo", "tanim": "ظرفی که گل یا گیاه را در آن می‌کاریم.", "tanimTr": "İçine çiçek ya da bitki diktiğimiz kap.", "ornek": "گلدان گل دارد.", "ornekOk": "Goldân gol dârad.", "ornekTr": "Vazoda çiçek var."},
  {"k": "کتری", "ok": "kettari", "t": "isim", "tr": "çaydanlık", "tanim": "ظرفی که آب را برای چای داغ می‌کند.", "tanimTr": "Çay için suyu ısıtan kap.", "ornek": "کتری روی اجاق است.", "ornekOk": "Kettari ruy-e ojâq ast.", "ornekTr": "Çaydanlık ocakta."},
  {"k": "فنجان", "ok": "fenjân", "t": "isim", "tr": "fincan", "tanim": "ظرف کوچکی که با آن قهوه یا چای می‌نوشیم.", "tanimTr": "Kahve ya da çay içtiğimiz küçük kap.", "ornek": "فنجان چای را بیاور.", "ornekOk": "Fenjân-e çây-râ biyâr.", "ornekTr": "Çay fincanını getir."}
 ],
 "hikaye": {"baslik": "بازار رنگ‌ها", "baslikTr": "Renkler Çarşısı", "paragraflar": [
  ["امروز امره و سارا به بازار رفتند تا چند وسیله بخرند. بازار شلوغ بود و رنگ‌های زیادی دیده می‌شد. سارا گفت: «ببین، این لباس‌های رنگی چقدر قشنگ هستند!» امره جواب داد: «بله، این لباس قرمز هم خیلی خوب است.»",
   "Bugün Emre ve Sara birkaç eşya almak için çarşıya gitti. Çarşı kalabalıktı ve bir sürü renk görünüyordu. Sara dedi ki: «Bak, şu renkli kıyafetler ne güzel!» Emre cevap verdi: «Evet, şu kırmızı kıyafet de çok güzel.»"],
  ["در یک مغازه، بشقاب‌های سفید و آبی روی میز چیده شده بودند. فروشنده گفت: «این بشقاب‌ها را از ترکیه آورده‌ام.» سارا یک بشقاب آبی برداشت و آن را به امره نشان داد. امره گفت: «این رنگ آسمان صاف را دارد.»",
   "Bir dükkânda beyaz ve mavi tabaklar masaya dizilmişti. Satıcı dedi ki: «Bu tabakları Türkiye'den getirdim.» Sara mavi bir tabak aldı ve Emre'ye gösterdi. Emre dedi ki: «Bu açık gökyüzü rengine benziyor.»"],
  ["بعد از آن، آن‌ها به بخش کیف‌ها رفتند. یک ساک سیاه و یک ساک قهوه‌ای روی قفسه بود. سارا گفت: «من ساک قهوه‌ای را دوست دارم.» امره گفت: «من هم ساک زرد را می‌خواهم؛ برای کتاب‌هایم خوب است.»",
   "Sonra çanta bölümüne gittiler. Rafta bir siyah ve bir kahverengi çanta vardı. Sara dedi ki: «Ben kahverengi çantayı seviyorum.» Emre dedi ki: «Ben de sarı çantayı istiyorum; kitaplarım için iyi olur.»"],
  ["در بخش لباس، دوستانشان را دیدند: مریم، علی و کنجی. مریم یک لباس صورتی پوشیده بود و علی یک کفش سیاه. کنجی یک قاب عکس سفید را در دست داشت و با لبخند گفت: «این قاب برای عکس خانواده‌ی من است.»",
   "Giyim bölümünde arkadaşlarını gördüler: Meryem, Ali ve Kenji. Meryem pembe bir kıyafet giymişti, Ali siyah bir ayakkabı. Kenji beyaz bir çerçeve tutuyordu ve gülerek dedi ki: «Bu çerçeve ailemin fotoğrafı için.»"],
  ["آن‌ها قاشق و چنگال و چاقوهای نقره‌ای را هم دیدند. بعد به سمت فنجان‌ها رفتند. یک فنجان زرد و یک کتری سبز روی میز بود. سارا گفت: «این کتری سبز را برای خانه‌ی مادربزرگ می‌خرم.»",
   "Ayrıca gümüş kaşıkları, çatalları ve bıçakları da gördüler. Sonra fincanlara yöneldiler. Masada sarı bir fincan ve yeşil bir çaydanlık vardı. Sara dedi ki: «Bu yeşil çaydanlığı büyükannemin evi için alacağım.»"],
  ["در راه خانه، از کنار یک مغازه‌ی آشپزخانه رد شدند. روی میز آن‌جا یک چاقو و یک کاسه‌ی بزرگ آبی بود. صاحب مغازه گفت که آن چاقو خیلی تیز است و آن کاسه هم از سفال ساخته شده، و هر دو را می‌شود با هم خرید. سارا چاقو را در دست گرفت، اما امره گفت که بهتر است مراقب باشد. امره گفت: «این کاسه برای سالاد عالی است.» سارا با خنده گفت: «و این گلدان سفید هم کنار پنجره‌ی خانه‌ی ما خیلی خوب می‌شود.» آن‌ها تصمیم گرفتند فردا برگردند و آن گلدان را بخرند.",
   "Eve dönerken bir mutfak dükkânının yanından geçtiler. Masada keskin bir bıçak ve büyük mavi bir kâse vardı. Dükkân sahibi, bıçağın çok keskin, kâsenin ise seramikten yapıldığını ve ikisinin birlikte alınabileceğini söyledi. Sara bıçağı eline aldı, ama Emre dikkatli olmasını önerdi. Emre dedi ki: «Bu kâse salata için harika.» Sara gülerek dedi ki: «Bu beyaz saksı da evimizin pencere kenarına çok yakışır.» Yarın dönüp o saksıyı almaya karar verdiler."],
  ["وقتی از بازار برگشتند، هوا تاریک شده بود. امره گفت: «امروز خیلی رنگ دیدیم!» سارا خندید و گفت: «بله، و فردا هم رنگ‌های بیشتری می‌بینیم.» هر دو خسته، اما خوشحال، به خانه رفتند. در خانه، سارا بشقاب‌های آبی را روی میز چید و امره کتاب‌هایش را داخل ساک زرد گذاشت.",
   "Çarşıdan döndüklerinde hava kararmıştı. Emre dedi ki: «Bugün çok renk gördük!» Sara güldü ve dedi ki: «Evet, yarın da daha çok renk göreceğiz.» İkisi de yorgun ama mutlu eve gittiler. Evde Sara mavi tabakları masaya dizdi, Emre de kitaplarını sarı çantaya koydu."]
 ], "sorular": [
  {"s": "امره و سارا به کجا رفتند؟", "tr": "Emre ve Sara nereye gitti?", "c": ["بازار", "مدرسه", "خانه‌ی مادربزرگ"], "d": 0},
  {"s": "سارا کدام بشقاب را برداشت؟", "tr": "Sara hangi tabağı aldı?", "c": ["آبی", "سفید", "قرمز"], "d": 0},
  {"s": "امره چه ساکی را می‌خواست؟", "tr": "Emre hangi çantayı istiyordu?", "c": ["زرد", "سیاه", "صورتی"], "d": 0},
  {"s": "مریم چه لباسی پوشیده بود؟", "tr": "Meryem ne giymişti?", "c": ["صورتی", "سیاه", "سبز"], "d": 0},
  {"s": "کنجی چه چیزی در دست داشت؟", "tr": "Kenji elinde ne tutuyordu?", "c": ["قاب عکس سفید", "کتری زرد", "کفش سیاه"], "d": 0},
  {"s": "سارا کتری سبز را برای کجا می‌خرید؟", "tr": "Sara yeşil çaydanlığı nereye alıyordu?", "c": ["خانه‌ی مادربزرگ", "مدرسه", "بیمارستان"], "d": 0},
  {"s": "امره درباره‌ی بشقاب آبی چه گفت؟", "tr": "Emre mavi tabak için ne dedi?", "c": ["رنگ آسمان صاف را دارد", "خیلی گران است", "شکسته است"], "d": 0}],
  "ozet": {"tr": "Emre ve Sara çarşıda renkli eşyalar görüp arkadaşlarını buluyor.", "parca": ["امره و سارا", "به بازار رفتند", "و رنگ‌ها را دیدند."], "sahte": ["بازارها", "هستیم."]}}
}

if __name__ == "__main__":
    yaz(U)
