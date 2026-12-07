# B2 Ünite 20 — Mesnevî'den Hikâyeler (Mesnevî dili ve beyitlerin nesre çevrilmesi: devrik söz dizimi, fiile bitişik zamir, همی، شدن=رفتن، şart/istimrar ـی (بُدی، شدی)، را ile iyelik/yönelme, eski kelimeler)
# Kaynak kontrolü: Mesnevî 3. defter, «اختلاف کردن در چگونگی و شکل پیل» bölümü (ganjoor.net bölüm 49; masnavi.net 3/1259 vd., Nicholson; fa.wikisource).
#   Kullanılan beyitler kaynaktaki metinle karşılaştırıldı: «پیل اندر خانهٔ تاریک بود / عرضه را آورده بودندش هنود»، «دیدنش با چشم چون ممکن نبود / اندر آن تاریکیش کف می‌بسود»،
#   «آن یکی را کف به خرطوم اوفتاد / گفت همچون ناودان است این نهاد»، «آن یکی را دست بر گوشش رسید / آن برو چون بادبیزن شد پدید»،
#   «آن یکی را کف چو بر پایش بسود / گفت شکل پیل دیدم چون عمود»، «آن یکی بر پشت او بنهاد دست / گفت خود این پیل چون تختی بُدست»،
#   «همچنین هر یک به جزوی که رسید / فهم آن می‌کرد هر جا می‌شنید»، «در کف هر کس اگر شمعی بُدی / اختلاف از گفتشان بیرون شدی»، «چشم حس همچون کف دستست و بس / نیست کف را بر همهٔ او دسترس».
#   Beyit numarası verilmedi (yalnız defter ve bölüm). Mesnevî'nin ilk beyti B1-20'de geçti. Okuma grubu ve kişiler kurgudur.
# Çalıştır: python3 tools/farsca/b2_20.py  →  data/farsca-ders/b2-20.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "b2-20",
"giris": {"baslik": "Karanlıktaki Fil", "cumleler": [
 ["مولانا در مثنوی حکایت فیلی را می~گوید که در خانه~ای تاریک بود.", "Mowlânâ dar Masnavi hekâyat-e fili râ miguyad ke dar ḫânei târik bud.", "Mevlânâ Mesnevî'de karanlık bir evdeki bir filin hikâyesini anlatır."],
 ["«پیل اندر خانهٔ تاریک بود / عرضه را آورده بودندش هنود»", "«Pil andar ḫâne-ye târik bud / arze râ âvarde budandaş honud»", "«Fil karanlık bir evdeydi / Hintliler onu göstermek için getirmişlerdi»"],
 ["در زبان امروز می~گوییم: هندی~ها فیل را برای نمایش آورده بودند.", "Dar zabân-e emruz miguyim: Hendihâ fil râ barâ-ye nemâyeş âvarde budand.", "Bugünkü dille deriz ki: Hintliler fili göstermek için getirmişlerdi."],
 ["مردم در تاریکی با کف دست به فیل دست می~زدند.", "Mardom dar târiki bâ kaf-e dast be fil dast mizadand.", "İnsanlar karanlıkta avuçlarıyla file dokunuyordu."],
 ["هر کس فقط یک جزء را لمس کرد و گمان کرد کل فیل همان است.", "Har kas faqat yek coz' râ lams kard va gomân kard koll-e fil hamân ast.", "Herkes yalnızca bir parçaya dokundu ve filin bütününün o olduğunu sandı."],
 ["مولانا می~گوید اگر در دست هر کس شمعی بود، اختلافی پیش نمی~آمد.", "Mowlânâ miguyad agar dar dast-e har kas şam'i bud, eḫtelâfi piş nemiâmad.", "Mevlânâ der ki herkesin elinde bir mum olsaydı ihtilaf çıkmazdı."]]},
"gramer": {
 "baslik": "Mesnevî Dili: Beyitten Nesre",
 "aciklama": "Mesnevî 13. yüzyıl Farsçasıdır; bugünkü okur onu anlamak için beyitleri <b>nesre</b> (<span class='fa'>نثر</span>) çevirir. Bu çeviriye <span class='fa'>برگردان به نثر</span> denir. Dört adımda yapılır:<br><br><b>1. Fiili bul, cümleyi düzelt.</b> Şiirde vezin ve kafiye için sıra bozulur: <span class='fa'>عرضه را آورده بودندش هنود</span> → <span class='fa'>هنود آن را برای عرضه آورده بودند</span>. Özneyi başa, fiili sona al.<br><b>2. Bitişik zamirleri çöz.</b> Eski dilde zamir fiile ya da başka kelimeye yapışır: <span class='fa'>آورده بودندش</span> = <span class='fa'>آن را آورده بودند</span>; <span class='fa'>تاریکیش کف می~بسود</span> = <span class='fa'>در تاریکی او را با کف لمس می~کرد</span>.<br><b>3. Eski biçimleri bugüne çevir:</b><br>• <span class='fa'>همی</span> = <span class='fa'>می</span>: <span class='fa'>همی~شد</span> = <span class='fa'>می~رفت</span> (dikkat: klasik dilde <span class='fa'>شدن</span> çoğu zaman «gitmek» demektir)<br>• <span class='fa'>اوفتاد</span> = <span class='fa'>افتاد</span>; <span class='fa'>بنهاد</span> = <span class='fa'>نهاد، گذاشت</span><br>• <span class='fa'>بُدی، شدی</span>: fiile eklenen <span class='fa'>ـی</span> şart ve sürekliliği gösterir: <span class='fa'>اگر شمعی بُدی، اختلاف بیرون شدی</span> = <span class='fa'>اگر شمعی می~بود، اختلاف از میان می~رفت</span><br>• <span class='fa'>بُدست</span> = <span class='fa'>بوده است</span><br><b>4. <span class='fa'>را</span>'nın eski görevleri:</b> <span class='fa'>آن یکی را کف به خرطوم اوفتاد</span> = <span class='fa'>کفِ دستِ یکی از آنها به خرطوم افتاد</span>. Burada <span class='fa'>را</span> iyelik/yönelme bildirir («birinin eli»), nesne değil.<br><br><b>Eski kelimeler:</b> <span class='fa'>پیل</span> = <span class='fa'>فیل</span>، <span class='fa'>هنود</span> = <span class='fa'>هندی~ها</span>، <span class='fa'>بسودن</span> = <span class='fa'>لمس کردن</span>، <span class='fa'>نهاد</span> = yaratık, öz، <span class='fa'>کف</span> = avuç.",
 "tablolar": [
  {"baslik": "Beyit → bugünkü nesir", "satirlar": [
   ["Beyit (parça)", "Bugünkü Farsça", "Türkçe"],
   ["عرضه را آورده بودندش هنود", "هندی~ها آن را برای نمایش آورده بودند", "Hintliler onu göstermek için getirmişti"],
   ["اندر آن ظلمت همی~شد هر کسی", "هر کسی به آن تاریکی می~رفت", "Herkes o karanlığa giriyordu"],
   ["اندر آن تاریکیش کف می~بسود", "در تاریکی با کف دست لمسش می~کرد", "Karanlıkta avucuyla ona dokunuyordu"],
   ["آن یکی را کف به خرطوم اوفتاد", "دست یکی از آنها به خرطوم خورد", "Birinin eli hortuma değdi"],
   ["در کف هر کس اگر شمعی بُدی", "اگر در دست هر کس شمعی می~بود", "Herkesin elinde bir mum olsaydı"]],
   "renk": ["o", "", ""]},
  {"baslik": "Eski → yeni", "satirlar": [
   ["Eski", "Yeni", "Türkçe"],
   ["همی~شد", "می~رفت", "gidiyordu"],
   ["اوفتاد", "افتاد", "düştü, değdi"],
   ["بُدی", "می~بود", "olsaydı / olurdu"],
   ["شدی", "می~شد / می~رفت", "olurdu / giderdi"],
   ["بُدست", "بوده است", "imiş"],
   ["اندر", "در", "içinde"]],
   "renk": ["o", "", ""]}],
 "kartBaslik": "Mesnevî Kelimeleri (dokun, dinle)",
 "kartlar": [
  ["پیل", "fil", "پیل"],
  ["خرطوم", "hortum", "خرطوم"],
  ["کف دست", "avuç", "کف دست"],
  ["بسودن", "dokunmak (eski)", "بسودن"],
  ["ناودان", "oluk", "ناودان"],
  ["عمود", "sütun", "عمود"],
  ["همی~شد", "gidiyordu (eski)", "همی شد"]],
 "notlar": [
  "<b>Türkçede de var:</b> «Fil karanlıkta» hikâyesi Türkçeye de çevrilmiş ve atasözü gibi kullanılır. Mevlânâ Mesnevî'yi Konya'da Farsça yazdı; Osmanlı'da «Mesnevîhan»lar onu ders olarak okuturdu.",
  "<b>Dikkat — «شدن»:</b> Klasik metinlerde <span class='fa'>شد</span> çoğu zaman «gitti» demektir: <span class='fa'>به بازار شد</span> = çarşıya gitti. Bugünkü «oldu» anlamıyla karıştırmayın.",
  "<b>Hikâyenin dersi:</b> Mevlânâ'ya göre duyular avuç gibidir, bütüne ulaşamaz: <span class='fa'>چشم حس همچون کف دستست و بس / نیست کف را بر همهٔ او دسترس</span>."],
 "ornekler": [
  ["مولانا مثنوی را در قونیه سرود.", "Mowlânâ Masnavi râ dar Qowniye sorud.", "Mevlânâ Mesnevî'yi Konya'da yazdı."],
  ["این حکایت تمثیلی برای محدودیت حس است.", "In hekâyat tamsili barâ-ye mahdudiyat-e hes ast.", "Bu hikâye duyuların sınırlılığı için bir temsildir."],
  ["برگردان این بیت به نثر کار آسانی نیست.", "Bargardân-e in beyt be nasr kâr-e âsâni nist.", "Bu beyti nesre çevirmek kolay bir iş değil."],
  ["شارحان مثنوی دربارهٔ این بیت نظرهای گوناگون دارند.", "Şârehân-e Masnavi darbâre-ye in beyt nazarhâ-ye gunâgun dârand.", "Mesnevî şârihlerinin bu beyit hakkında farklı görüşleri var."],
  ["یکی خرطوم را لمس کرد و گفت فیل مثل ناودان است.", "Yeki ḫortum râ lams kard va goft fil mesl-e nâvdân ast.", "Biri hortuma dokundu ve filin oluk gibi olduğunu söyledi."],
  ["دیگری پای فیل را بسود و گفت مثل عمود است.", "Digari pâ-ye fil râ besud va goft mesl-e amud ast.", "Bir diğeri filin ayağına dokundu ve sütun gibi olduğunu söyledi."],
  ["آن که گوش را لمس کرد، فیل را مثل بادبزن دید.", "Ân ke guş râ lams kard, fil râ mesl-e bâdbezan did.", "Kulağa dokunan, fili yelpaze gibi gördü."],
  ["در ظلمت، هر کس فقط بخشی از حقیقت را می~یابد.", "Dar zolmat, har kas faqat baḫşi az haqiqat râ miyâbad.", "Karanlıkta herkes hakikatin yalnızca bir kısmını bulur."],
  ["فروتنی یعنی بدانی که همهٔ فیل را ندیده~ای.", "Forutani ya'ni bedâni ke hame-ye fil râ nadide-i.", "Alçakgönüllülük, filin hepsini görmediğini bilmektir."],
  ["هر هفته در حلقهٔ مثنوی~خوانی چند بیت را شرح می~دهیم.", "Har hafte dar halqe-ye Masnaviḫâni çand beyt râ şarh midahim.", "Her hafta Mesnevî okuma halkasında birkaç beyti şerh ediyoruz."]]},
"bosluk": [
 {"s": "«همی~شد» در زبان امروز یعنی «___».", "c": ["می~رفت", "شده بود", "خواهد شد"], "d": 0, "tr": "«Hamişod» bugünkü dilde «miraft» demektir."},
 {"s": "«آورده بودندش» یعنی «آن را ___ بودند».", "c": ["آورده", "آورد", "بیاورند"], "d": 0, "tr": "«Âvarde budandaş», «onu getirmişlerdi» demektir."},
 {"s": "«اگر شمعی بُدی» یعنی «اگر شمعی ___».", "c": ["می~بود", "باشد", "بوده است"], "d": 0, "tr": "«Agar şam'i bodi», «bir mum olsaydı» demektir."},
 {"s": "کسی که خرطوم را لمس کرد، فیل را مثل ___ دانست.", "c": ["ناودان", "عمود", "بادبزن"], "d": 0, "tr": "Hortuma dokunan, fili oluk gibi saydı."},
 {"s": "کسی که پای فیل را لمس کرد، گفت فیل مثل ___ است.", "c": ["عمود", "ناودان", "تخت"], "d": 0, "tr": "Filin ayağına dokunan, filin sütun gibi olduğunu söyledi."},
 {"s": "«پیل» همان «___» است.", "c": ["فیل", "پل", "پیر"], "d": 0, "tr": "«Pil», «fil» ile aynıdır."},
 {"s": "مولانا می~گوید چشم ___ مثل کف دست است.", "c": ["حس", "دل", "سر"], "d": 0, "tr": "Mevlânâ duyu gözünün avuç gibi olduğunu söyler."},
 {"s": "گرداندن بیت به زبان ساده را «___ به نثر» می~گویند.", "c": ["برگردان", "شارح", "حلقه"], "d": 0, "tr": "Beyti sade dile çevirmeye «nesre çeviri» denir."}],
"secim": [
 {"c": ["هر کسی به آن تاریکی می~رفت.", "هر کسی به آن تاریکی می~شد. (bugünkü dil)"], "d": 0, "neden": "Bugün «gitmek» = رفتن"},
 {"c": ["آن را آورده بودند.", "آورده بودندش را."], "d": 0, "neden": "Bitişik zamir çözülünce را ile nesne"},
 {"c": ["اگر شمعی می~بود، اختلاف از میان می~رفت.", "اگر شمعی است، اختلاف از میان می~رفت."], "d": 0, "neden": "بُدی … شدی = می~بود … می~رفت"},
 {"c": ["دست یکی از آنها به خرطوم خورد.", "یکی از آنها را دست به خرطوم خورد. (bugünkü dil)"], "d": 0, "neden": "Eski را'lı yapı bugün izafeyle söylenir."},
 {"c": ["این پیل مثل تخت بوده است.", "این پیل مثل تخت بُدست بود."], "d": 0, "neden": "بُدست = بوده است"},
 {"c": ["در تاریکی", "اندر تاریکی (bugünkü düz yazı)"], "d": 0, "neden": "اندر eski; bugün در"},
 {"c": ["مولانا در مثنوی می~گوید …", "مولانا در مثنوی می~گفته~است … (şimdiki anlatım)"], "d": 0, "neden": "Eserden aktarırken geniş zaman"},
 {"c": ["برگردان به نثر", "برگردان به نثری~ها"], "d": 0, "neden": "Kalıp: برگردان به نثر"}],
"diyaloglar": [
 {"baslik": "Mesnevî Halkasında (Üstat Nevâyî ve Emre)", "durum": "Emre'nin ney hocası Üstat Nevâyî her perşembe akşamı bir Mesnevî okuma halkası düzenliyor. Bu hafta fil hikâyesi okunuyor.",
  "kisiler": {"Üstat Nevâyî": 3, "Emre": 1}, "satirlar": [
  ["Üstat Nevâyî", "امشب حکایت پیل را از دفتر سوم می~خوانیم. امره، بیت اول را بخوان.", "Emşab hekâyat-e pil râ az daftar-e sevvom miḫânim. Emre, beyt-e avval râ beḫân.", "Bu gece üçüncü defterden fil hikâyesini okuyacağız. Emre, ilk beyti oku."],
  ["Emre", "«پیل اندر خانهٔ تاریک بود / عرضه را آورده بودندش هنود.»", "«Pil andar ḫâne-ye târik bud / arze râ âvarde budandaş honud.»", "«Fil karanlık bir evdeydi / Hintliler onu göstermek için getirmişti.»"],
  ["Üstat Nevâyî", "آفرین. حالا به نثر برگردان. اول فعل را پیدا کن.", "Âfarin. Hâlâ be nasr bargardân. Avval fe'l râ peydâ kon.", "Aferin. Şimdi nesre çevir. Önce fiili bul."],
  ["Emre", "«آورده بودند». و «ـش» یعنی «آن را». فاعل هم «هنود» است، یعنی هندی~ها.", "«Âvarde budand». Va «-aş» ya'ni «ân râ». Fâ'el ham «honud» ast, ya'ni Hendihâ.", "«Âvarde budand». «-aş» da «onu» demek. Özne de «honud», yani Hintliler."],
  ["Üstat Nevâyî", "پس جمله چه می~شود؟", "Pas comle çe mişavad?", "O zaman cümle ne olur?"],
  ["Emre", "«فیل در خانه~ای تاریک بود؛ هندی~ها آن را برای نمایش آورده بودند.»", "«Fil dar ḫânei târik bud; Hendihâ ân râ barâ-ye nemâyeş âvarde budand.»", "«Fil karanlık bir evdeydi; Hintliler onu göstermek için getirmişti.»"],
  ["Üstat Nevâyî", "عالی. حالا این مصراع: «اندر آن ظلمت همی~شد هر کسی.»", "Âli. Hâlâ in mesrâ': «Andar ân zolmat hamişod har kasi.»", "Harika. Şimdi bu mısra: «Andar ân zolmat hamişod har kasi.»"],
  ["Emre", "«هر کسی در آن ظلمت می~شد»... یعنی هر کس عوض می~شد؟", "«Har kasi dar ân zolmat mişod»... ya'ni har kas avaz mişod?", "«Herkes o karanlıkta oluyordu»... yani herkes değişiyor muydu?"],
  ["Üstat Nevâyî", "نه! این نکتهٔ مهمی است. در زبان کهن، «شدن» یعنی «رفتن». «همی» هم یعنی «می».", "Na! In nokte-ye mohemmi ast. Dar zabân-e kohan, «şodan» ya'ni «raftan». «Hami» ham ya'ni «mi».", "Hayır! Bu önemli bir nokta. Eski dilde «şodan» «gitmek» demektir. «Hami» de «mi» demek."],
  ["Emre", "پس: «هر کسی به آن تاریکی می~رفت.» در ترکی قدیم هم چیزی شبیه این داریم!", "Pas: «Har kasi be ân târiki miraft.» Dar torki-ye qadim ham çizi şabih-e in dârim!", "O zaman: «Herkes o karanlığa giriyordu.» Eski Türkçede de buna benzer bir şey var!"],
  ["Üstat Nevâyî", "زبان~ها خویشاوندند. حالا بیت مهم: «در کف هر کس اگر شمعی بُدی / اختلاف از گفتشان بیرون شدی.»", "Zabânhâ ḫišâvandand. Hâlâ beyt-e mohem: «Dar kaf-e har kas agar şam'i bodi / eḫtelâf az gofteşân birun şodi.»", "Diller akrabadır. Şimdi önemli beyit: «Herkesin avucunda bir mum olsaydı / sözlerinden ihtilaf çıkıp giderdi.»"],
  ["Emre", "«بُدی» یعنی «می~بود» و «شدی» یعنی «می~رفت». پس: اگر در دست هر کس شمعی می~بود، اختلاف از حرفشان بیرون می~رفت.", "«Bodi» ya'ni «mibud» va «şodi» ya'ni «miraft». Pas: agar dar dast-e har kas şam'i mibud, eḫtelâf az harfeşân birun miraft.", "«Bodi» «mibud», «şodi» «miraft» demek. O hâlde: herkesin elinde bir mum olsaydı, ihtilaf sözlerinden çıkıp giderdi."],
  ["Üstat Nevâyî", "آفرین! شمع یعنی نور بیشتر، دید کامل~تر.", "Âfarin! Şam' ya'ni nur-e bištar, did-e kâmeltar.", "Aferin! Mum, daha çok ışık, daha bütün bir görüş demek."],
  ["Emre", "یعنی تا نور نیست، باید فروتن باشیم و فکر نکنیم کل حقیقت در دست ماست.", "Ya'ni tâ nur nist, bâyad forutan bâşim va fekr nakonim koll-e haqiqat dar dast-e mâst.", "Yani ışık yokken alçakgönüllü olmalı, hakikatin bütününün elimizde olduğunu sanmamalıyız."]]},
 {"baslik": "Halkadan Sonra Bir Tartışma (Bâbek ve Sepîde)", "durum": "Halkadan çıkınca Bâbek ve Sepîde bir konuda tartışmaya başlıyor; fil hikâyesi aklına gelen Sepîde gülüyor.",
  "kisiler": {"Bâbek": 1, "Sepîde": 2}, "satirlar": [
  ["Bâbek", "به نظر من مولانا باید به فارسی سره می~نوشت. این همه واژهٔ عربی چرا؟", "Be nazar-e man Mowlânâ bâyad be fârsi-ye sare minevešt. In hame vâje-ye arabi çerâ?", "Bence Mevlânâ öz Farsçayla yazmalıydı. Bunca Arapça kelime neden?"],
  ["Sepîde", "بابک، تو فقط خرطوم فیل را لمس کرده~ای!", "Bâbek, to faqat ḫortum-e fil râ lams karde-i!", "Bâbek, sen filin sadece hortumuna dokundun!"],
  ["Bâbek", "یعنی چه؟", "Ya'ni çe?", "Ne demek istiyorsun?"],
  ["Sepîde", "یعنی فقط یک جزء را دیده~ای. مثنوی بیش از واژه~هایش است؛ معنا و تمثیل و موسیقی دارد.", "Ya'ni faqat yek coz' râ dide-i. Masnavi biş az vâjehâyaş ast; ma'nâ va tamsil va musiqi dârad.", "Yani sadece bir parçayı görmüşsün. Mesnevî kelimelerinden fazlasıdır; anlamı, temsili ve musikisi var."],
  ["Bâbek", "ولی من دربارهٔ زبان حرف می~زنم، نه معنا.", "Vali man darbâre-ye zabân harf mizanam, na ma'nâ.", "Ama ben dil hakkında konuşuyorum, anlam değil."],
  ["Sepîde", "قبول. تو پای فیل را می~بینی و می~گویی عمود است. درست هم هست! ولی فیل فقط پا نیست.", "Qabul. To pâ-ye fil râ mibini va miguyi amud ast. Dorost ham hast! Vali fil faqat pâ nist.", "Kabul. Sen filin ayağını görüp sütun diyorsun. Doğru da! Ama fil sadece ayak değil."],
  ["Bâbek", "(می~خندد) پس تو کجای فیل را لمس کرده~ای؟", "(Mi-ḫandad) Pas to kocâ-ye fil râ lams karde-i?", "(Güler) Peki sen filin neresine dokundun?"],
  ["Sepîde", "شاید گوشش را؛ و فکر می~کنم بادبزن است! هیچ~کدام از ما کل را نمی~بیند.", "Şâyad guşaş râ; va fekr mikonam bâdbezan ast! Hiçkodâm az mâ koll râ nemibinad.", "Belki kulağına; ve yelpaze sanıyorum! Hiçbirimiz bütünü görmüyor."],
  ["Bâbek", "پس شمع کجاست؟", "Pas şam' kocâst?", "Peki mum nerede?"],
  ["Sepîde", "گفت~وگو. وقتی حرف همدیگر را می~شنویم، کمی نور به خانهٔ تاریک می~آید.", "Goftogu. Vaqti harf-e hamdigar râ mişenavim, kami nur be ḫâne-ye târik miâyad.", "Diyalog. Birbirimizi dinleyince karanlık eve biraz ışık girer."],
  ["Bâbek", "این شرح را از کدام شارح یاد گرفتی؟", "In şarh râ az kodâm şâreh yâd gerefti?", "Bu şerhi hangi şârihten öğrendin?"],
  ["Sepîde", "از استاد نوایی، و از دادگاه! در هر پرونده، هر طرف فقط بخشی از فیل را می~بیند.", "Az Ostâd Navâyi, va az dâdgâh! Dar har parvande, har taraf faqat baḫşi az fil râ mibinad.", "Üstat Nevâyî'den, bir de mahkemeden! Her davada her taraf filin sadece bir kısmını görür."],
  ["Bâbek", "قبول دارم. هفتهٔ بعد شمع می~آورم!", "Qabul dâram. Hafte-ye ba'd şam' miâvaram!", "Kabul ediyorum. Gelecek hafta mum getiririm!"],
  ["Sepîde", "و من هم سعی می~کنم بیشتر گوش بدهم. این هم نوعی فروتنی است.", "Va man ham sa'y mikonam bištar guş bedaham. In ham now'i forutani ast.", "Ben de daha çok dinlemeye çalışacağım. Bu da bir tür alçakgönüllülük."]]}],
"esle": [
 ["پیل", "فیل"],
 ["همی~شد", "می~رفت"],
 ["بُدی", "می~بود"],
 ["هنود", "هندی~ها"],
 ["بسودن", "لمس کردن"],
 ["آن که خرطوم را لمس کرد گفت فیل مثل …", "ناودان است."]],
"okuma": {"baslik": "فیل در تاریکی", "baslikTr": "Karanlıkta Fil", "paragraflar": [
 ["مولانا جلال~الدین در دفتر سوم مثنوی حکایتی کوتاه و مشهور آورده است. چند هندی فیلی را برای نمایش به شهری آورده بودند و آن را در خانه~ای تاریک نگه داشته بودند. مردم که فیل ندیده بودند، برای دیدنش یکی~یکی به آن خانه می~رفتند. اما دیدن با چشم ممکن نبود؛ پس هر کس در تاریکی با کف دست فیل را لمس می~کرد تا بفهمد چه شکلی دارد.",
  "Mevlânâ Celâleddin, Mesnevî'nin üçüncü defterinde kısa ve meşhur bir hikâye anlatır. Birkaç Hintli bir fili göstermek için bir şehre getirmiş ve onu karanlık bir evde tutuyordu. Fil görmemiş olan insanlar onu görmek için birer birer o eve giriyordu. Ama gözle görmek mümkün değildi; bu yüzden herkes nasıl bir şey olduğunu anlamak için karanlıkta avucuyla file dokunuyordu."],
 ["دست یکی به خرطوم فیل خورد و گفت: «این موجود مثل ناودان است.» دست دیگری به گوش آن رسید و فیل برایش مثل بادبزن جلوه کرد. سومی پای فیل را لمس کرد و گفت: «شکل فیل را دیدم؛ مثل عمود است.» چهارمی دستش را بر پشت آن گذاشت و گفت: «این فیل مثل تخت است.» مولانا می~گوید هر کس به هر جزئی که رسید، فهمش از فیل همان شد و هر جا که سخنی شنید، بر پایهٔ همان داوری کرد.",
  "Birinin eli filin hortumuna değdi ve «Bu yaratık oluk gibi» dedi. Bir başkasının eli kulağına ulaştı ve fil ona yelpaze gibi göründü. Üçüncüsü filin ayağına dokundu ve «Filin şeklini gördüm; sütun gibi» dedi. Dördüncüsü elini sırtına koydu ve «Bu fil taht gibi» dedi. Mevlânâ der ki herkes hangi parçaya ulaştıysa filden anladığı o oldu ve nerede bir söz duyduysa ona göre hüküm verdi."],
 ["سپس مولانا نتیجه می~گیرد: «در کف هر کس اگر شمعی بُدی / اختلاف از گفتشان بیرون شدی.» یعنی اگر در دست هر کدام شمعی بود، اختلاف از میان می~رفت. او چشم حس را به کف دست تشبیه می~کند که به همهٔ فیل دسترس ندارد. شارحان مثنوی این تمثیل را نشانهٔ محدودیت دانش انسان دانسته~اند. درس این حکایت فروتنی است: پیش از آنکه دیگران را نادان بخوانیم، بپرسیم که آیا ما خود کل فیل را دیده~ایم.",
  "Sonra Mevlânâ sonuca varır: «Herkesin avucunda bir mum olsaydı / sözlerinden ihtilaf çıkıp giderdi.» Yani her birinin elinde bir mum olsaydı ihtilaf ortadan kalkardı. Duyu gözünü filin bütününe ulaşamayan avuca benzetir. Mesnevî şârihleri bu temsili insan bilgisinin sınırlılığının işareti saymıştır. Hikâyenin dersi alçakgönüllülüktür: Başkalarına cahil demeden önce, filin bütününü kendimiz görüp görmediğimizi soralım."]],
 "sorular": [
  {"s": "این حکایت در کدام دفتر مثنوی است؟", "tr": "Bu hikâye Mesnevî'nin hangi defterinde?", "c": ["دفتر سوم", "دفتر اول", "دفتر ششم"], "d": 0},
  {"s": "چرا مردم فیل را با دست لمس می~کردند؟", "tr": "İnsanlar fili neden elleriyle yokluyordu?", "c": ["چون خانه تاریک بود و دیدن با چشم ممکن نبود.", "چون فیل کوچک بود.", "چون کور بودند."], "d": 0},
  {"s": "کسی که گوش فیل را لمس کرد، فیل را مثل چه دید؟", "tr": "Filin kulağına dokunan fili neye benzetti?", "c": ["بادبزن", "ناودان", "عمود"], "d": 0},
  {"s": "مولانا چشم حس را به چه تشبیه می~کند؟", "tr": "Mevlânâ duyu gözünü neye benzetir?", "c": ["کف دست", "شمع", "دریا"], "d": 0},
  {"s": "درس این حکایت چیست؟", "tr": "Bu hikâyenin dersi nedir?", "c": ["فروتنی و دانستن محدودیت دانش خود", "شجاعت در جنگ", "تجارت با هندی~ها"], "d": 0}]},
"kur": [
 {"tr": "Hintliler onu göstermek için getirmişti.", "parca": ["هندی~ها", "آن را", "برای نمایش", "آورده بودند."], "sahte": ["آورده بودندش را", "بیاورند."]},
 {"tr": "Herkes o karanlığa giriyordu.", "parca": ["هر کسی", "به آن", "تاریکی", "می~رفت."], "sahte": ["می~شد.", "همی~رفتند"]},
 {"tr": "Birinin eli hortuma değdi.", "parca": ["دست", "یکی از آنها", "به خرطوم", "خورد."], "sahte": ["را دست", "اوفتادند"]},
 {"tr": "Herkesin elinde bir mum olsaydı ihtilaf kalkardı.", "parca": ["اگر در دست هر کس", "شمعی می~بود،", "اختلاف", "از میان می~رفت."], "sahte": ["شمعی است،", "می~رود."]}],
"kelimeler": [
 {"k": "مثنوی", "ok": "masnavi", "t": "isim", "tr": "mesnevî", "tanim": "شعری که هر بیتش قافیهٔ جداگانه دارد؛ نیز کتاب مشهور مولانا.", "tanimTr": "Her beyti ayrı kafiyeli şiir; ayrıca Mevlânâ'nın meşhur kitabı.", "ornek": "مثنوی مولانا شش دفتر دارد.", "ornekOk": "Masnavi-ye Mowlânâ şeş daftar dârad.", "ornekTr": "Mevlânâ'nın Mesnevî'si altı defterdir.", "bicim": ["مثنوی", "مثنوی~خوانی"]},
 {"k": "مولانا", "ok": "Mowlânâ", "t": "özel isim", "tr": "Mevlânâ", "tanim": "لقب جلال~الدین محمد بلخی، شاعر و عارف بزرگ سدهٔ هفتم هجری.", "tanimTr": "Hicrî 7. asrın büyük şairi ve arifi Celâleddin Muhammed Belhî'nin lakabı.", "ornek": "آرامگاه مولانا در قونیه است.", "ornekOk": "Ârâmgâh-e Mowlânâ dar Qowniye ast.", "ornekTr": "Mevlânâ'nın türbesi Konya'dadır."},
 {"k": "شارح", "ok": "şâreh", "t": "isim", "tr": "şârih, yorumcu", "tanim": "کسی که یک متن دشوار را شرح و توضیح می~دهد.", "tanimTr": "Zor bir metni şerh edip açıklayan kişi.", "ornek": "شارحان مثنوی کتاب~های زیادی نوشته~اند.", "ornekOk": "Şârehân-e Masnavi ketâbhâ-ye ziyâdi nevešte-and.", "ornekTr": "Mesnevî şârihleri pek çok kitap yazmış.", "bicim": ["شارح", "شارحان"]},
 {"k": "تمثیل", "ok": "tamsil", "t": "isim", "tr": "temsil, alegori", "tanim": "بیان یک معنای عمیق با یک داستان یا مثال ساده.", "tanimTr": "Derin bir anlamı basit bir hikâye ya da örnekle anlatma.", "ornek": "مولانا از تمثیل برای آموزش استفاده می~کند.", "ornekOk": "Mowlânâ az tamsil barâ-ye âmuzeş estefâde mikonad.", "ornekTr": "Mevlânâ öğretmek için temsilden yararlanır.", "bicim": ["تمثیل", "تمثیلی"]},
 {"k": "پیل", "ok": "pil", "t": "isim", "tr": "fil (eski)", "tanim": "همان فیل؛ واژهٔ کهن فارسی.", "tanimTr": "Fil ile aynı; eski Farsça kelime.", "ornek": "در شعر کهن «پیل» بیشتر از «فیل» آمده است.", "ornekOk": "Dar şe'r-e kohan «pil» bištar az «fil» âmade ast.", "ornekTr": "Eski şiirde «pil» «fil»den daha çok geçer."},
 {"k": "خرطوم", "ok": "ḫortum", "t": "isim", "tr": "hortum", "tanim": "بینی دراز فیل که با آن آب و غذا برمی~دارد.", "tanimTr": "Filin su ve yiyecek aldığı uzun burnu.", "ornek": "فیل با خرطومش آب پاشید.", "ornekOk": "Fil bâ ḫortumaş âb pâşid.", "ornekTr": "Fil hortumuyla su püskürttü.", "bicim": ["خرطوم", "خرطومش"]},
 {"k": "کف", "ok": "kaf", "t": "isim", "tr": "avuç; taban; köpük", "tanim": "میانهٔ دست یا پا؛ همچنین سطح زمین یا حباب~های روی آب.", "tanimTr": "Elin ya da ayağın içi; ayrıca yerin yüzeyi ya da su üstündeki kabarcıklar.", "ornek": "پول را در کف دستش گذاشت.", "ornekOk": "Pul râ dar kaf-e dastaş gozâşt.", "ornekTr": "Parayı avucuna koydu."},
 {"k": "بسودن", "ok": "besudan", "t": "fiil (eski)", "tr": "dokunmak, sürtmek", "tanim": "لمس کردن؛ واژهٔ کهن.", "tanimTr": "Dokunmak; eski kelime.", "ornek": "در شعر آمده: «کف می~بسود»، یعنی با دست لمس می~کرد.", "ornekOk": "Dar şe'r âmade: «kaf mibesud», ya'ni bâ dast lams mikard.", "ornekTr": "Şiirde «avucuyla dokunuyordu» diye geçer.", "bicim": ["بسودن", "بسود", "می~بسود"]},
 {"k": "عمود", "ok": "amud", "t": "isim", "tr": "sütun, direk; dikey", "tanim": "ستون؛ همچنین خطی که راست بالا می~رود.", "tanimTr": "Sütun; ayrıca dik yükselen çizgi.", "ornek": "سقف روی چهار عمود سنگی است.", "ornekOk": "Saqf ru-ye çahâr amud-e sangi ast.", "ornekTr": "Tavan dört taş sütun üzerinde."},
 {"k": "ناودان", "ok": "nâvdân", "t": "isim", "tr": "oluk", "tanim": "لوله~ای که آب باران را از بام پایین می~آورد.", "tanimTr": "Yağmur suyunu damdan aşağı indiren boru.", "ornek": "آب باران از ناودان می~ریخت.", "ornekOk": "Âb-e bârân az nâvdân miriḫt.", "ornekTr": "Yağmur suyu oluktan akıyordu."},
 {"k": "بادبزن", "ok": "bâdbezan", "t": "isim", "tr": "yelpaze", "tanim": "وسیله~ای برای باد زدن و خنک کردن.", "tanimTr": "Yel vermek ve serinlemek için araç.", "ornek": "مادربزرگ در تابستان بادبزن دستی داشت.", "ornekOk": "Mâdarbozorg dar tâbestân bâdbezan-e dasti dâşt.", "ornekTr": "Büyükannenin yazın el yelpazesi vardı."},
 {"k": "ظلمت", "ok": "zolmat", "t": "isim", "tr": "karanlık, zulmet", "tanim": "تاریکی شدید.", "tanimTr": "Koyu karanlık.", "ornek": "در ظلمت شب راه را گم کردیم.", "ornekOk": "Dar zolmat-e şab râh râ gom kardim.", "ornekTr": "Gecenin karanlığında yolu kaybettik."},
 {"k": "حس", "ok": "hes", "t": "isim", "tr": "duyu, his", "tanim": "هر یک از توانایی~های بینایی، شنوایی، بویایی، چشایی و لامسه؛ همچنین احساس.", "tanimTr": "Görme, işitme, koklama, tatma ve dokunma yeteneklerinin her biri; ayrıca duygu.", "ornek": "حس لامسه در تاریکی کمک می~کند.", "ornekOk": "Hes-e lâmese dar târiki komak mikonad.", "ornekTr": "Dokunma duyusu karanlıkta yardım eder.", "bicim": ["حس", "حس~ها"]},
 {"k": "کل", "ok": "koll", "t": "isim", "tr": "bütün, küll", "tanim": "همهٔ یک چیز، در برابر جزء.", "tanimTr": "Parçanın karşıtı olarak bir şeyin tamamı.", "ornek": "کل کتاب را در یک شب خواندم.", "ornekOk": "Koll-e ketâb râ dar yek şab ḫândam.", "ornekTr": "Kitabın tamamını bir gecede okudum."},
 {"k": "حلقه", "ok": "halqe", "t": "isim", "tr": "halka; çevre, grup", "tanim": "شکل دایره~ای؛ همچنین گروهی که دور هم جمع می~شوند.", "tanimTr": "Daire biçimi; ayrıca bir araya toplanan grup.", "ornek": "در حلقهٔ درس ده نفر بودیم.", "ornekOk": "Dar halqe-ye dars dah nafar budim.", "ornekTr": "Ders halkasında on kişiydik.", "bicim": ["حلقه", "حلقهٔ"]},
 {"k": "برگردان", "ok": "bargardân", "t": "isim", "tr": "çeviri, aktarım", "tanim": "گرداندن متنی به زبان یا شکل دیگر.", "tanimTr": "Bir metni başka bir dile ya da biçime çevirme.", "ornek": "برگردان این شعر به ترکی دشوار است.", "ornekOk": "Bargardân-e in şe'r be torki doşvâr ast.", "ornekTr": "Bu şiiri Türkçeye çevirmek zor.", "bicim": ["برگردان", "برگرداند"]},
 {"k": "نکته", "ok": "nokte", "t": "isim", "tr": "nükte, ince nokta", "tanim": "مطلب کوتاه و مهم یا ظریف.", "tanimTr": "Kısa ve önemli ya da ince söz.", "ornek": "استاد به نکتهٔ مهمی اشاره کرد.", "ornekOk": "Ostâd be nokte-ye mohemmi eşâre kard.", "ornekTr": "Hoca önemli bir noktaya değindi.", "bicim": ["نکته", "نکتهٔ"]},
 {"k": "فروتنی", "ok": "forutani", "t": "isim", "tr": "alçakgönüllülük, tevazu", "tanim": "خود را بزرگ ندیدن و به دیگران احترام گذاشتن.", "tanimTr": "Kendini büyük görmeme ve başkalarına saygı gösterme.", "ornek": "فروتنی زینت دانشمند است.", "ornekOk": "Forutani zinat-e dâneşmand ast.", "ornekTr": "Tevazu âlimin süsüdür."},
 {"k": "معنوی", "ok": "ma'navi", "t": "sıfat", "tr": "manevi", "tanim": "مربوط به روح و معنا، نه جسم و ماده.", "tanimTr": "Beden ve maddeyle değil, ruh ve anlamla ilgili.", "ornek": "نام کامل کتاب «مثنوی معنوی» است.", "ornekOk": "Nâm-e kâmel-e ketâb «Masnavi-ye Ma'navi» ast.", "ornekTr": "Kitabın tam adı «Mesnevî-i Ma'nevî»dir."},
 {"k": "جزئی~نگر", "ok": "cozinegar", "t": "sıfat", "tr": "parçacı, yalnız ayrıntıya bakan", "tanim": "کسی که فقط بخشی از موضوع را می~بیند و از کل غافل است.", "tanimTr": "Konunun yalnızca bir kısmını görüp bütünü gözden kaçıran kişi.", "ornek": "آدم جزئی~نگر زود قضاوت می~کند.", "ornekOk": "Âdam-e cozinegar zud qezâvat mikonad.", "ornekTr": "Parçacı insan çabuk hüküm verir.", "bicim": ["جزئی~نگر", "جزئی~نگری"]}],
"hikaye": {"baslik": "شمع در خانهٔ تاریک", "baslikTr": "Karanlık Evde Mum", "paragraflar": [
 ["استاد نوایی، معلم نی امره، هر پنجشنبه شب در خانه~اش حلقهٔ مثنوی~خوانی داشت. آن شب امره، بابک، سپیده و چند نفر دیگر دور سفرهٔ چای نشسته بودند. استاد گفت: «امشب حکایت پیل را از دفتر سوم مثنوی معنوی می~خوانیم؛ حکایتی کوتاه، ولی پر از نکته.» امره از شوق دلش لرزید؛ مادرش همان هفته از بورسا به قونیه، شهر مولانا، سفر کرده بود.",
  "Emre'nin ney hocası Üstat Nevâyî her perşembe akşamı evinde bir Mesnevî okuma halkası düzenlerdi. O gece Emre, Bâbek, Sepîde ve birkaç kişi daha çay sofrasının etrafında oturuyordu. Hoca dedi ki: «Bu gece Mesnevî-i Ma'nevî'nin üçüncü defterinden fil hikâyesini okuyacağız; kısa ama nüktelerle dolu bir hikâye.» Emre'nin kalbi heyecandan titredi; annesi o hafta Bursa'dan Mevlânâ'nın şehri Konya'ya gitmişti."],
 ["امره بیت اول را خواند: «پیل اندر خانهٔ تاریک بود / عرضه را آورده بودندش هنود.» استاد خواست آن را به نثر برگرداند. امره اول فعل را پیدا کرد و ضمیر چسبیده را باز کرد: «هندی~ها فیل را برای نمایش آورده بودند و در خانه~ای تاریک بود.» استاد گفت: «این برگردان درست است. شارحان هم همین را گفته~اند.» بعد توضیح داد که مولانا این حکایت را بیش از هفتصد سال پیش در قونیه سروده و در آن، از یک ماجرای ساده، معنایی بزرگ و تازه بیرون کشیده است. «مولانا قصه را برای خود قصه نمی~گوید؛ قصه برای او پنجره~ای به معناست.»",
  "Emre ilk beyti okudu: «Fil karanlık bir evdeydi / Hintliler onu göstermek için getirmişti.» Hoca onu nesre çevirmesini istedi. Emre önce fiili buldu, bitişik zamiri çözdü: «Hintliler fili göstermek için getirmişlerdi ve fil karanlık bir evdeydi.» Hoca: «Bu çeviri doğru. Şârihler de bunu söylemiş» dedi. Sonra Mevlânâ'nın bu hikâyeyi yedi yüz yıldan fazla önce Konya'da yazdığını ve basit bir olaydan büyük ve yeni bir anlam çıkardığını açıkladı. «Mevlânâ hikâyeyi hikâye için anlatmaz; hikâye onun için anlama açılan bir penceredir.»"],
 ["بعد نوبت سپیده شد. او بیت~های خرطوم و گوش و پا را خواند: یکی در ظلمت کف به خرطوم بسود و گفت فیل مثل ناودان است؛ دیگری گوشش را لمس کرد و آن را بادبزن پنداشت؛ سومی پایش را گرفت و گفت مثل عمود است. سپیده خندید: «همهٔ ما در دادگاه همین~طوریم! هر طرف فقط یک جزء را می~بیند و فکر می~کند کل همان است.»",
  "Sonra sıra Sepîde'ye geldi. Hortum, kulak ve ayak beyitlerini okudu: biri karanlıkta avucuyla hortuma dokunup filin oluk gibi olduğunu söyledi; bir diğeri kulağına dokunup onu yelpaze sandı; üçüncüsü ayağını tutup sütun gibi olduğunu söyledi. Sepîde güldü: «Mahkemede hepimiz böyleyiz! Her taraf yalnızca bir parçayı görüp bütünün o olduğunu sanıyor.»"],
 ["بابک مصراع «اندر آن ظلمت همی~شد هر کسی» را خواند و پرسید: «یعنی همه عوض می~شدند؟» استاد گفت: «نه. در زبان کهن «شدن» یعنی «رفتن» و «همی» یعنی «می». هر کس به آن تاریکی می~رفت.» بابک که طرفدار فارسی سره بود، با تعجب گفت: «پس فارسی کهن خودش برای ما مثل زبان دیگری است!»",
  "Bâbek «Andar ân zolmat hamişod har kasi» mısraını okuyup sordu: «Yani herkes değişiyor muydu?» Hoca: «Hayır. Eski dilde «şodan» «gitmek», «hami» de «mi» demek. Herkes o karanlığa giriyordu» dedi. Öz Farsça taraftarı Bâbek şaşkınlıkla: «Demek eski Farsça bize başka bir dil gibi geliyor!» dedi."],
 ["آخر حلقه، استاد بیت مهم را خواند: «در کف هر کس اگر شمعی بُدی / اختلاف از گفتشان بیرون شدی.» امره برگرداند: «اگر در دست هر کس شمعی می~بود، اختلاف از حرفشان بیرون می~رفت.» استاد گفت: «مولانا می~گوید چشم حس مثل کف دست است و به همهٔ فیل نمی~رسد. حس~های ما محدودند. این تمثیل ما را به فروتنی می~خواند.»",
  "Halkanın sonunda hoca önemli beyti okudu: «Herkesin avucunda bir mum olsaydı / sözlerinden ihtilaf çıkıp giderdi.» Emre çevirdi: «Herkesin elinde bir mum olsaydı, ihtilaf sözlerinden çıkıp giderdi.» Hoca dedi ki: «Mevlânâ duyu gözünün avuç gibi olduğunu, filin bütününe ulaşamadığını söyler. Duyularımız sınırlı. Bu temsil bizi alçakgönüllülüğe çağırıyor.»"],
 ["در راه برگشت، بابک و سپیده دربارهٔ واژه~های عربی مثنوی بحث کردند. سپیده گفت: «بابک، تو فقط خرطوم فیل را لمس کرده~ای.» بابک اول اخم کرد، بعد خندید: «و تو گوشش را!» امره که پشت سرشان می~آمد، گفت: «پس شمع کجاست؟» سپیده جواب داد: «گفت~وگو. وقتی حرف همدیگر را می~شنویم، کمی نور به خانهٔ تاریک می~آید.» بابک قول داد که هفتهٔ بعد جزئی~نگر نباشد و بیشتر گوش بدهد.",
  "Dönüş yolunda Bâbek ile Sepîde Mesnevî'deki Arapça kelimeler hakkında tartıştı. Sepîde: «Bâbek, sen filin sadece hortumuna dokundun» dedi. Bâbek önce kaşlarını çattı, sonra güldü: «Sen de kulağına!» Arkalarından gelen Emre: «Peki mum nerede?» dedi. Sepîde cevap verdi: «Diyalog. Birbirimizi dinleyince karanlık eve biraz ışık girer.» Bâbek gelecek hafta parçacı olmayacağına ve daha çok dinleyeceğine söz verdi."],
 ["آن شب امره به مادرش، که هنوز در قونیه بود، پیام داد: «امشب حکایت پیل را خواندیم.» مادرش عکسی از آرامگاه مولانا فرستاد و نوشت: «پسرم، تو در تهران مثنوی می~خوانی و ما این~جا کنار آرامگاهش. یک کتاب، دو شهر، یک نور.» امره عکس را نگاه کرد و فکر کرد شاید شمعی که مولانا می~گفت همین باشد: کتابی که آدم~ها را از دو سوی جهان در یک حلقه جمع می~کند.",
  "O gece Emre hâlâ Konya'da olan annesine mesaj attı: «Bu gece fil hikâyesini okuduk.» Annesi Mevlânâ'nın türbesinin bir fotoğrafını gönderdi ve yazdı: «Oğlum, sen Tahran'da Mesnevî okuyorsun, biz burada türbesinin yanında. Bir kitap, iki şehir, bir ışık.» Emre fotoğrafa baktı ve belki Mevlânâ'nın sözünü ettiği mumun bu olduğunu düşündü: insanları dünyanın iki ucundan bir halkada toplayan bir kitap."]],
 "sorular": [
  {"s": "حلقهٔ مثنوی~خوانی کجا برگزار می~شد؟", "tr": "Mesnevî halkası nerede yapılıyordu?", "c": ["در خانهٔ استاد نوایی", "در دانشگاه", "در قونیه"], "d": 0},
  {"s": "امره برای برگرداندن بیت اول، اول چه کرد؟", "tr": "Emre ilk beyti çevirmek için önce ne yaptı?", "c": ["فعل را پیدا کرد و ضمیر چسبیده را باز کرد.", "واژه~ها را حفظ کرد.", "بیت را به ترکی خواند."], "d": 0},
  {"s": "سپیده حکایت را با چه چیزی مقایسه کرد؟", "tr": "Sepîde hikâyeyi neyle karşılaştırdı?", "c": ["دادگاه", "بازار", "مدرسه"], "d": 0},
  {"s": "«همی~شد» در زبان امروز یعنی چه؟", "tr": "«Hamişod» bugünkü dilde ne demek?", "c": ["می~رفت", "عوض می~شد", "می~خوابید"], "d": 0},
  {"s": "به گفتهٔ استاد، این تمثیل ما را به چه می~خواند؟", "tr": "Hocaya göre bu temsil bizi neye çağırıyor?", "c": ["فروتنی", "جنگ", "تجارت"], "d": 0},
  {"s": "سپیده «شمع» را چه می~داند؟", "tr": "Sepîde «mum»u ne sayıyor?", "c": ["گفت~وگو", "پول", "سکوت"], "d": 0},
  {"s": "مادر امره چه فرستاد؟", "tr": "Emre'nin annesi ne gönderdi?", "c": ["عکسی از آرامگاه مولانا", "یک نی", "یک کتاب"], "d": 0}],
 "ozet": {"tr": "Mesnevî halkasında fil hikâyesini nesre çevirdiler; herkes duyuların sınırlı olduğunu ve diyaloğun karanlık eve mum gibi ışık getirdiğini öğrendi.", "parca": ["در حلقهٔ مثنوی~خوانی", "حکایت پیل را به نثر برگرداندند", "و آموختند که حس~ها محدودند", "و گفت~وگو", "مثل شمعی در خانهٔ تاریک است."], "sahte": ["فیل را خریدند", "مثنوی را کنار گذاشتند"]}}
}

if __name__ == "__main__":
    yaz(U)
