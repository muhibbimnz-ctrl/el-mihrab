# B2+ Ünite 1 — Görüş Bildirme (اظهار نظر: به نظر من/به نظرم، به عقیدهٔ، از دیدگاهِ، از نظرِ، به باورِ، معتقدم که، فکر می‌کنم / فکر نمی‌کنم + istek kipi; katılma-katılmama; kesinlik dereceleri; görüş isteme)
# Not: «با این حال، در عوض، برعکس، از سوی دیگر» B2+ 2 (Karşı Görüş) konusu olduğu için burada ana konu yapılmadı.
# Kaynak kontrolü: Şûrâ 38 «وَأَمْرُهُمْ شُورَىٰ بَيْنَهُمْ», Âl-i İmrân 159 «وَشَاوِرْهُمْ فِي الْأَمْرِ ۖ فَإِذَا عَزَمْتَ فَتَوَكَّلْ عَلَى اللَّهِ»
#   (quran.ksu.edu.sa İbn Kesîr/Kurtubî, surahquran.com, dorar.net); Zümer 18 «الَّذِينَ يَسْتَمِعُونَ الْقَوْلَ فَيَتَّبِعُونَ أَحْسَنَهُ» (quran.com).
#   Uhud öncesi istişare: Peygamber'in ve bir grup sahabenin görüşü Medine'de kalmaktı; çoğunluğun görüşüne uyup şehirden çıktı;
#   yenilgiden sonra «artık istişare edilmesin» diyenlere karşı Âl-i İmrân 159 istişareye devamı emretti (islamonline.net, en.wikishia.net «Verse of Mashwara»).
#   Köy, köy meclisi, ekoturizm teklifi ve kişiler kurgudur. Yeni karakter: Golnesâ Hanım (köy öğretmeni).
# Çalıştır: python3 tools/farsca/b2p_01.py  →  data/farsca-ders/b2p-01.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "b2p-01",
"giris": {"baslik": "Fikrini Söylemek", "cumleler": [
 ["به نظر من، هر نظری که دلیل ندارد فقط یک احساس است.", "Be nazar-e man, har nazari ke dalil nadârad faqat yek ehsâs ast.", "Bana göre gerekçesi olmayan her görüş yalnızca bir duygudur."],
 ["از دیدگاه پزشکان، خواب کافی از هر دارویی مهم~تر است.", "Az didgâh-e pezeşkân, ḫâb-e kâfi az har dâruyi mohemtar ast.", "Doktorların bakış açısından yeterli uyku her ilaçtan önemlidir."],
 ["به عقیدهٔ پدربزرگم، کار جمعی همیشه برکت دارد.", "Be aqide-ye pedarbozorgam, kâr-e cam'i hamişe barakat dârad.", "Dedeme göre ortak işin her zaman bereketi vardır."],
 ["فکر نمی~کنم این طرح به این زودی اجرا شود.", "Fekr nemikonam in tarh be in zudi ecrâ şavad.", "Bu planın bu kadar çabuk uygulanacağını sanmıyorum."],
 ["من با نظر شما موافقم، ولی فقط تا حدی.", "Man bâ nazar-e şomâ movâfeqam, vali faqat tâ haddi.", "Görüşünüze katılıyorum, ama yalnızca bir ölçüde."],
 ["نظر شما دربارهٔ این پیشنهاد چیست؟", "Nazar-e şomâ darbâre-ye in pişnehâd çist?", "Bu öneri hakkında görüşünüz nedir?"]]},
"gramer": {
 "baslik": "Görüş Bildirme Kalıpları",
 "aciklama": "Farsçada görüş bildirirken önce <b>kimin görüşü olduğunu</b>, sonra <b>ne kadar emin olunduğunu</b> söylemek ölçülü bir üsluptur.<br><br><b>1. Kendi görüşün:</b> <span class='fa'>به نظر من / به نظرم</span> (bana göre), <span class='fa'>به عقیدهٔ من</span> (kanaatimce), <span class='fa'>از نظر من</span>, <span class='fa'>به گمانم</span> (sanırım), <span class='fa'>فکر می~کنم (که) …</span>, <span class='fa'>معتقدم (که) …</span> (inanıyorum ki), <span class='fa'>تا آنجا که من می~دانم</span> (bildiğim kadarıyla).<br><b>2. Başkasının görüşü:</b> <span class='fa'>از دیدگاهِ …</span> (… açısından), <span class='fa'>از نظرِ …</span>, <span class='fa'>به عقیدهٔ …</span>, <span class='fa'>به باورِ …</span> (… inancına göre), <span class='fa'>… معتقد است که …</span>. İzafe unutulmaz: <span class='fa'>از دیدگاهِ پزشکان</span>.<br><b>3. Olumsuz düşünce + istek kipi:</b> <span class='fa'>فکر می~کنم می~آید</span> (geleceğini düşünüyorum) ama <span class='fa'>فکر نمی~کنم بیاید</span> (geleceğini sanmıyorum). Olumsuz düşünce ve şüphe fiillerinden sonra yan cümle çoğunlukla <b>istek kipine</b> geçer: <span class='fa'>بعید می~دانم درست باشد</span>.<br><b>4. Katılma / katılmama:</b> <span class='fa'>(کاملاً) موافقم</span>، <span class='fa'>با … موافقم</span>، <span class='fa'>تا حدی موافقم</span>، <span class='fa'>حق با شماست</span>، <span class='fa'>من هم همین نظر را دارم</span> — <span class='fa'>مخالفم</span>، <span class='fa'>با اجازه، من نظر دیگری دارم</span>، <span class='fa'>متأسفانه نمی~توانم موافق باشم</span>.<br><b>5. Kesinlik derecesi:</b> güçlü <span class='fa'>قطعاً، بی~تردید، بدون شک، مطمئنم که</span> — orta <span class='fa'>احتمالاً، به احتمال زیاد</span> — zayıf <span class='fa'>شاید، مطمئن نیستم، بعید می~دانم</span>.<br><b>6. Görüş isteme:</b> <span class='fa'>نظر شما چیست؟</span>، <span class='fa'>شما چه فکر می~کنید؟</span>، <span class='fa'>دیدگاه شما دربارهٔ … چیست؟</span>، <span class='fa'>موضع شما چیست؟</span>.<br><b>7. Görüş + gerekçe:</b> <span class='fa'>دلیلم این است که …</span>، <span class='fa'>اول اینکه … ، دوم اینکه …</span>، <span class='fa'>چون / زیرا …</span> (B1-13).",
 "tablolar": [
  {"baslik": "Kimin görüşü?", "satirlar": [
   ["Kalıp", "Farsça", "Türkçe"],
   ["kendi", "به نظر من این راه بهتر است.", "Bana göre bu yol daha iyi."],
   ["kendi (güçlü)", "معتقدم که باید صبر کنیم.", "Sabretmemiz gerektiğine inanıyorum."],
   ["başkası", "از دیدگاه کشاورزان، آب مهم~ترین مسئله است.", "Çiftçiler açısından su en önemli meseledir."],
   ["başkası", "به عقیدهٔ معلم، این کتاب ساده است.", "Öğretmene göre bu kitap kolay."],
   ["başkası (fiil)", "پدرم معتقد است که شهر شلوغ شده.", "Babam şehrin kalabalıklaştığına inanıyor."]],
   "renk": ["o", "", ""]},
  {"baslik": "Kesinlik derecesi", "satirlar": [
   ["Derece", "Farsça", "Türkçe"],
   ["kesin", "بی~تردید این تصمیم درست است.", "Şüphesiz bu karar doğru."],
   ["kuvvetli", "به احتمال زیاد فردا باران می~آید.", "Büyük ihtimalle yarın yağmur yağar."],
   ["zayıf", "شاید حق با تو باشد.", "Belki haklısındır."],
   ["olumsuz", "فکر نمی~کنم کسی مخالف باشد.", "Kimsenin karşı olduğunu sanmıyorum."],
   ["olumsuz", "بعید می~دانم امروز بیاید.", "Bugün geleceğini pek sanmıyorum."]],
   "renk": ["o", "", ""]}],
 "kartBaslik": "Görüş Kalıpları (dokun, dinle)",
 "kartlar": [
  ["به نظر من", "bana göre", "به نظر من"],
  ["به عقیدهٔ من", "kanaatimce", "به عقیدهٔ من"],
  ["از دیدگاهِ", "… açısından", "از دیدگاهِ"],
  ["معتقدم که", "inanıyorum ki", "معتقدم که"],
  ["حق با شماست", "haklısınız", "حق با شماست"],
  ["تا حدی موافقم", "bir ölçüde katılıyorum", "تا حدی موافقم"],
  ["بعید می~دانم", "pek sanmıyorum", "بعید می~دانم"]],
 "notlar": [
  "<b>«به نظر من» ile «به نظر می~رسد»:</b> <span class='fa'>به نظر من</span> görüş bildirir (bana göre); <span class='fa'>به نظر می~رسد که …</span> ise «… gibi görünüyor» demektir ve kişisel değil, gözleme dayalıdır.",
  "<b>«به زعمِ»</b> de «… iddiasına göre» anlamındadır, ama çoğunlukla <b>katılmadığımız</b> bir görüş için kullanılır: <span class='fa'>به زعم او همه چیز خوب است</span> (onun sanısına göre her şey yolunda). Kibar konuşmada «به نظرِ» tercih edilir.",
  "<b>Gerçek ve görüş:</b> «Pınarın suyu azaldı» bir <b>gerçektir</b>; «Turizm köye zararlıdır» bir <b>görüştür</b> ve gerekçe ister. Görüşü «به نظر من» ile başlatmak, onu gerçek gibi sunmamaktır."],
 "ornekler": [
  ["به نظر من، این تصمیم کمی عجولانه است.", "Be nazar-e man, in tasmim kami aculâne ast.", "Bana göre bu karar biraz aceleci."],
  ["از دیدگاه اقتصاددانان، قیمت~ها باز هم بالا می~رود.", "Az didgâh-e eqtesâddânân, qeymathâ bâz ham bâlâ miravad.", "Ekonomistler açısından fiyatlar yine yükselecek."],
  ["به عقیدهٔ مادرم، مهمان حبیب خداست.", "Be aqide-ye mâdaram, mehmân habib-e Ḫodâst.", "Anneme göre misafir Allah'ın sevgilisidir."],
  ["معتقدم که هر کس باید اول به حرف دیگران گوش بدهد.", "Mo'taqedam ke har kas bâyad avval be harf-e digarân guş bedahad.", "Herkesin önce başkalarının sözünü dinlemesi gerektiğine inanıyorum."],
  ["فکر نمی~کنم امشب وقت کافی داشته باشیم.", "Fekr nemikonam emşab vaqt-e kâfi dâşte bâşim.", "Bu akşam yeterli vaktimiz olacağını sanmıyorum."],
  ["حق با شماست؛ من به این نکته فکر نکرده بودم.", "Haqq bâ şomâst; man be in nokte fekr nakarde budam.", "Haklısınız; bu noktayı düşünmemiştim."],
  ["با اجازه، من در این مورد نظر دیگری دارم.", "Bâ ecâze, man dar in mowred nazar-e digari dâram.", "İzninizle, bu konuda başka bir görüşüm var."],
  ["تا آنجا که من می~دانم، جلسه فردا ساعت ده است.", "Tâ ânjâ ke man midânam, calase fardâ sâ'at-e dah ast.", "Bildiğim kadarıyla toplantı yarın saat onda."],
  ["بعید می~دانم کسی با این پیشنهاد مخالفت کند.", "Ba'id midânam kasi bâ in pişnehâd moḫâlefat konad.", "Bu öneriye kimsenin karşı çıkacağını pek sanmıyorum."],
  ["دیدگاه شما دربارهٔ آموزش آنلاین چیست؟", "Didgâh-e şomâ darbâre-ye âmuzeş-e onlâyn çist?", "Çevrim içi eğitim hakkındaki bakış açınız nedir?"]]},
"bosluk": [
 {"s": "به ___ من، این کتاب برای مبتدی~ها سخت است.", "c": ["نظر", "دیدن", "فکر"], "d": 0, "tr": "Bana göre bu kitap yeni başlayanlar için zor."},
 {"s": "از ___ پزشکان، ورزش روزانه لازم است.", "c": ["دیدگاه", "دیدگاهم", "دیدن"], "d": 0, "tr": "Doktorlar açısından günlük spor gereklidir."},
 {"s": "فکر نمی~کنم او امروز ___.", "c": ["بیاید", "می~آید", "آمد"], "d": 0, "tr": "Onun bugün geleceğini sanmıyorum."},
 {"s": "من کاملاً با شما ___ هستم.", "c": ["موافق", "موافقت", "موافقم"], "d": 0, "tr": "Size tamamen katılıyorum."},
 {"s": "حق ___ شماست؛ باید زودتر حرکت کنیم.", "c": ["با", "از", "به"], "d": 0, "tr": "Haklısınız; daha erken yola çıkmalıyız."},
 {"s": "___ که باید به آب بیشتر اهمیت بدهیم.", "c": ["معتقدم", "عقیده~ام", "معتقد"], "d": 0, "tr": "Suya daha çok önem vermemiz gerektiğine inanıyorum."},
 {"s": "بعید می~دانم این طرح موفق ___.", "c": ["شود", "می~شود", "شد"], "d": 0, "tr": "Bu planın başarılı olacağını pek sanmıyorum."},
 {"s": "قرآن می~فرماید: «وَأَمْرُهُمْ ___ بَیْنَهُمْ».", "c": ["شُورَى", "سَلَامٌ", "رَحْمَةٌ"], "d": 0, "tr": "Kur'an buyurur: «Onların işleri aralarında danışma iledir.» (Şûrâ 38)"}],
"secim": [
 {"c": ["فکر نمی~کنم درست باشد.", "فکر نمی~کنم درست است."], "d": 0, "neden": "Olumsuz düşünce fiilinden sonra istek kipi"},
 {"c": ["از دیدگاه پزشکان", "از دیدگاه از پزشکان"], "d": 0, "neden": "از دیدگاهِ + isim (izafe)"},
 {"c": ["با شما موافقم.", "به شما موافقم."], "d": 0, "neden": "موافق بودن «با» alır"},
 {"c": ["به عقیدهٔ من", "در عقیدهٔ من"], "d": 0, "neden": "Kalıp: به عقیدهٔ …"},
 {"c": ["پدرم معتقد است که …", "پدرم معتقد می~کند که …"], "d": 0, "neden": "معتقد بودن (sıfat + بودن)"},
 {"c": ["حق با شماست.", "حق از شماست."], "d": 0, "neden": "Kalıp: حق با … است"},
 {"c": ["به نظر من این راه بهتر است.", "به نظرِ من این راه بهتر است که من فکر می~کنم."], "d": 0, "neden": "Görüş kalıbı bir kez yeter"},
 {"c": ["نظر شما چیست؟", "نظر شما کجاست؟"], "d": 0, "neden": "Görüş sorusu: چیست؟"}],
"diyaloglar": [
 {"baslik": "Minibüste (Emre ve Ali)", "durum": "Emre ile Ali, Hacı İbrahim'in köyündeki meclis toplantısına gidiyor. Köyde eski evin ekoturizm pansiyonuna dönüştürülmesi tartışılacak.",
  "kisiler": {"Emre": 1, "Ali": 3}, "satirlar": [
  ["Emre", "علی، به نظر تو این طرح اقامتگاه خوب است؟", "Ali, be nazar-e to in tarh-e eqâmatgâh ḫub ast?", "Ali, sence bu pansiyon planı iyi mi?"],
  ["Ali", "به نظرم فکر بدی نیست، ولی هنوز مطمئن نیستم.", "Be nazaram fekr-e badi nist, vali hanuz motma'en nistam.", "Bence kötü bir fikir değil, ama hâlâ emin değilim."],
  ["Emre", "چرا؟ دلیلت چیست؟", "Çerâ? Dalilat çist?", "Neden? Gerekçen ne?"],
  ["Ali", "گردشگر یعنی کار برای جوان~ها، ولی یعنی مصرف آب بیشتر هم.", "Gardeşgar ya'ni kâr barâ-ye cavânhâ, vali ya'ni masraf-e âb-e bištar ham.", "Turist gençlere iş demek, ama daha fazla su tüketimi de demek."],
  ["Emre", "حق با توست. پارسال چشمه تقریباً خشک شد.", "Haqq bâ tost. Pârsâl çeşme taqriban ḫošk şod.", "Haklısın. Geçen yıl pınar neredeyse kurudu."],
  ["Ali", "دقیقاً. از دیدگاه کریم آقا، این مهم~ترین مسئله است.", "Daqiqan. Az didgâh-e Karim Âqâ, in mohemtarin mas'ale ast.", "Aynen. Kerim Ağa açısından bu en önemli mesele."],
  ["Emre", "ولی من معتقدم که بهترین راه شناختن ایران همین روستاهاست.", "Vali man mo'taqedam ke behtarin râh-e şenâḫtan-e Irân hamin rustâhâst.", "Ama ben İran'ı tanımanın en iyi yolunun tam da bu köyler olduğuna inanıyorum."],
  ["Ali", "(می~خندد) تو که خودت گردشگری! نظرت چندان بی~طرف نیست.", "(Mi-ḫandad) To ke ḫodat gardeşgari! Nazarat çandân bitaraf nist.", "(Güler) Sen zaten turistsin! Görüşün pek tarafsız değil."],
  ["Emre", "قبول دارم. ولی فکر نمی~کنم گردشگر بد باشد؛ مهم این است که چطور بیاید.", "Qabul dâram. Vali fekr nemikonam gardeşgar bad bâşad; mohem in ast ke çetowr biyâyad.", "Kabul ediyorum. Ama turistin kötü olduğunu sanmıyorum; önemli olan nasıl geldiği."],
  ["Ali", "این حرف منطقی است. شاید با قانون~های ساده بشود مشکل آب را حل کرد.", "In harf manteqi ast. Şâyad bâ qânunhâ-ye sâde beşavad moşkel-e âb râ hal kard.", "Bu söz mantıklı. Belki basit kurallarla su sorunu çözülebilir."],
  ["Emre", "تو فکر می~کنی پدربزرگت موافق است؟", "To fekr mikoni pedarbozorgat movâfeq ast?", "Sence deden taraftar mı?"],
  ["Ali", "بعید می~دانم زود نظر بدهد. او همیشه اول گوش می~دهد.", "Ba'id midânam zud nazar bedahad. U hamişe avval guş midahad.", "Hemen görüş bildireceğini pek sanmıyorum. O hep önce dinler."],
  ["Emre", "پس امروز من هم بیشتر گوش می~دهم.", "Pas emruz man ham bištar guş midaham.", "O zaman bugün ben de daha çok dinleyeceğim."],
  ["Ali", "عالی است. ولی اگر نظرت را پرسیدند، با دلیل بگو.", "Âli ast. Vali agar nazarat râ porsidand, bâ dalil begu.", "Harika. Ama görüşünü sorarlarsa gerekçesiyle söyle."]]},
 {"baslik": "Toplantıdan Sonra Çay (Golnesâ Hanım, Kerim Ağa, Hacı İbrahim)", "durum": "Toplantıdan sonra Hacı İbrahim'in evinde çay içiliyor. Köy öğretmeni Golnesâ Hanım ile Kerim Ağa görüşlerini nazikçe tartışıyor.",
  "kisiler": {"Golnesâ Hanım": 2, "Kerim Ağa": 3, "Hacı İbrahim": 1}, "satirlar": [
  ["Hacı İbrahim", "بفرمایید چای. کریم آقا، شما امروز کم حرف زدید. نظرتان چیست؟", "Befarmâyid çây. Karim Âqâ, şomâ emruz kam harf zadid. Nazaretân çist?", "Buyurun çay. Kerim Ağa, bugün az konuştunuz. Görüşünüz nedir?"],
  ["Kerim Ağa", "حاج آقا، به عقیدهٔ من این اقامتگاه آرامش روستا را به هم می~زند.", "Hâc Âqâ, be aqide-ye man in eqâmatgâh ârâmeş-e rustâ râ be ham mizanad.", "Hacı Ağa, kanaatimce bu pansiyon köyün huzurunu bozar."],
  ["Golnesâ Hanım", "با اجازه، من نظر دیگری دارم. فکر نمی~کنم مهمان~ها آرامش ما را بگیرند.", "Bâ ecâze, man nazar-e digari dâram. Fekr nemikonam mehmânhâ ârâmeş-e mâ râ begirand.", "İzninizle, başka bir görüşüm var. Misafirlerin huzurumuzu bozacağını sanmıyorum."],
  ["Kerim Ağa", "چرا خانم معلم؟ دلیلتان چیست؟", "Çerâ ḫânom-e mo'allem? Dalilatân çist?", "Neden öğretmen hanım? Gerekçeniz ne?"],
  ["Golnesâ Hanım", "دلیلم این است که بوم~گردها برای دیدن زندگی ما می~آیند، نه برای عوض کردن آن.", "Dalilam in ast ke bumgardhâ barâ-ye didan-e zendegi-ye mâ miâyand, na barâ-ye avaz kardan-e ân.", "Gerekçem şu: ekoturistler hayatımızı görmeye gelir, onu değiştirmeye değil."],
  ["Kerim Ağa", "شاید حق با شما باشد، ولی جوان~های ما چه؟ سلیقه~شان شهری می~شود.", "Şâyad haqq bâ şomâ bâşad, vali cavânhâ-ye mâ çe? Saliqeşân şahri mişavad.", "Belki haklısınız, ama ya gençlerimiz? Zevkleri şehirli olur."],
  ["Golnesâ Hanım", "تا حدی موافقم. ولی آنها همین حالا هم با تلفن همهٔ شهر را می~بینند!", "Tâ haddi movâfeqam. Vali ânhâ hamin hâlâ ham bâ telefon hame-ye şahr râ mibinand!", "Bir ölçüde katılıyorum. Ama onlar şimdiden telefonla bütün şehri görüyorlar!"],
  ["Kerim Ağa", "(می~خندد) این را دیگر نمی~توانم رد کنم.", "(Mi-ḫandad) In râ digar nemitavânam rad konam.", "(Güler) Bunu artık reddedemem."],
  ["Hacı İbrahim", "از نظر من، مسئله گردشگر نیست؛ مسئله این است که ما به رسم~هایمان افتخار کنیم یا نه.", "Az nazar-e man, mas'ale gardeşgar nist; mas'ale in ast ke mâ be rasmhâyemân efteḫâr konim yâ na.", "Bana göre mesele turist değil; mesele geleneklerimizle övünüp övünmediğimiz."],
  ["Golnesâ Hanım", "من هم دقیقاً همین نظر را دارم، حاج آقا.", "Man ham daqiqan hamin nazar râ dâram, Hâc Âqâ.", "Ben de tam olarak aynı görüşteyim, Hacı Ağa."],
  ["Kerim Ağa", "ولی آب؟ تا آنجا که من می~دانم، چشمه امسال هم کم~آب است.", "Vali âb? Tâ ânjâ ke man midânam, çeşme emsâl ham kamâb ast.", "Ama ya su? Bildiğim kadarıyla pınarın suyu bu yıl da az."],
  ["Hacı İbrahim", "این نگرانی کاملاً بجاست. بهروز قول داده برای مصرف آب قانون بگذارد.", "In negarâni kâmelan becâst. Behruz qowl dâde barâ-ye masraf-e âb qânun begozârad.", "Bu endişe tamamen yerinde. Behruz su tüketimi için kural koymaya söz verdi."],
  ["Kerim Ağa", "اگر این طور باشد، من هم کمک می~کنم. ولی چشمم به آب است!", "Agar in towr bâşad, man ham komak mikonam. Vali çeşmam be âb ast!", "Eğer öyleyse ben de yardım ederim. Ama gözüm suda!"],
  ["Golnesâ Hanım", "و ما همه چشممان به شما، کریم آقا!", "Va mâ hame çeşmemân be şomâ, Karim Âqâ!", "Biz de hepimiz size güveniyoruz, Kerim Ağa!"]]}],
"esle": [
 ["bana göre", "به نظر من"],
 ["… açısından", "از دیدگاهِ"],
 ["haklısınız", "حق با شماست"],
 ["pek sanmıyorum", "بعید می~دانم"],
 ["وَأَمْرُهُمْ شُورَى بَیْنَهُمْ", "شوری، ۳۸"],
 ["وَشَاوِرْهُمْ فِی الْأَمْرِ", "آل عمران، ۱۵۹"]],
"okuma": {"baslik": "فرهنگ مشورت", "baslikTr": "Danışma Kültürü", "paragraflar": [
 ["در فرهنگ اسلامی، گفتن نظر و شنیدن نظر دیگران جایگاه مهمی دارد. قرآن یکی از ویژگی~های مؤمنان را این می~داند که کارشان با مشورت میان خودشان انجام می~شود: «وَأَمْرُهُمْ شُورَى بَیْنَهُمْ» (شوری، ۳۸). یکی از سوره~های قرآن هم «شوری» نام دارد. خداوند به پیامبر نیز فرمان می~دهد: «وَشَاوِرْهُمْ فِی الْأَمْرِ»، یعنی در کارها با آنان مشورت کن، و وقتی تصمیم گرفتی، بر خدا توکل کن (آل عمران، ۱۵۹). به این ترتیب، مشورت پیش از تصمیم است و توکل پس از آن.",
  "İslam kültüründe görüş söylemek ve başkalarının görüşünü dinlemek önemli bir yere sahiptir. Kur'an müminlerin özelliklerinden birini işlerinin aralarında danışma ile yürümesi olarak sayar: «Onların işleri aralarında danışma iledir» (Şûrâ 38). Kur'an'ın surelerinden birinin adı da «Şûrâ»dır. Allah Peygamber'e de «İşlerde onlarla danış» diye emreder ve karar verince Allah'a tevekkül etmesini söyler (Âl-i İmrân 159). Böylece danışma karardan önce, tevekkül de karardan sonradır."],
 ["داستان جنگ احد نمونهٔ روشنی از این ادب است. پیش از جنگ، پیامبر با یارانش مشورت کرد. نظر خود او و گروهی از یاران این بود که در مدینه بمانند و از درون شهر دفاع کنند، اما بسیاری از یاران، به~ویژه جوان~ها، می~خواستند از شهر بیرون بروند و با دشمن روبه~رو شوند. پیامبر به نظر بیشتر یاران احترام گذاشت و از شهر بیرون رفت. مسلمانان در این جنگ آسیب دیدند و بعضی گفتند که دیگر نباید مشورت کرد. اما آیهٔ مشورت در همین زمینه نازل شد و دستور داد که مشورت ادامه پیدا کند.",
  "Uhud Savaşı'nın hikâyesi bu edebin açık bir örneğidir. Savaştan önce Peygamber ashabıyla danıştı. Kendisinin ve bir grup sahabenin görüşü Medine'de kalıp şehri içeriden savunmaktı; ama sahabenin çoğu, özellikle gençler, şehirden çıkıp düşmanla yüz yüze gelmek istiyordu. Peygamber çoğunluğun görüşüne saygı gösterip şehirden çıktı. Müslümanlar bu savaşta zarar gördü ve bazıları artık danışılmaması gerektiğini söyledi. Ama danışma ayeti tam bu bağlamda indi ve danışmanın sürmesini emretti."],
 ["قرآن کسانی را می~ستاید که «سخن را می~شنوند و از بهترینش پیروی می~کنند» (زمر، ۱۸). بنابراین ادب گفت~وگو فقط در خوب حرف زدن نیست، بلکه در خوب شنیدن هم هست. کسی که نظر می~دهد باید میان واقعیت و نظر فرق بگذارد: «آب چشمه کم شده» یک واقعیت است، ولی «گردشگری برای روستا بد است» یک نظر است و دلیل می~خواهد. عبارت~هایی مانند «به نظر من» و «به عقیدهٔ من» نشان می~دهند که گوینده نظر خودش را می~گوید، نه حقیقتی قطعی را. چنین گوینده~ای راه را برای شنیدن نظر دیگران باز می~گذارد.",
  "Kur'an «sözü dinleyip en güzeline uyanları» över (Zümer 18). Dolayısıyla konuşma edebi yalnızca iyi konuşmakta değil, iyi dinlemekte de yatar. Görüş bildiren kişi gerçek ile görüşü ayırmalıdır: «Pınarın suyu azaldı» bir gerçektir, ama «Turizm köye zararlıdır» bir görüştür ve gerekçe ister. «Bana göre» ve «kanaatimce» gibi ifadeler, konuşanın kesin bir hakikati değil kendi görüşünü söylediğini gösterir. Böyle bir konuşmacı başkalarının görüşünü dinlemeye kapıyı açık bırakır."]],
 "sorular": [
  {"s": "کدام آیه مشورت را از ویژگی~های مؤمنان می~داند؟", "tr": "Hangi ayet danışmayı müminlerin özelliklerinden sayar?", "c": ["شوری، ۳۸", "زمر، ۱۸", "بقره، ۲۵۵"], "d": 0},
  {"s": "طبق آیهٔ ۱۵۹ آل عمران، پس از تصمیم چه باید کرد؟", "tr": "Âl-i İmrân 159'a göre karardan sonra ne yapılmalı?", "c": ["بر خدا توکل کرد", "دوباره رأی گرفت", "تصمیم را پنهان کرد"], "d": 0},
  {"s": "نظر خود پیامبر پیش از جنگ احد چه بود؟", "tr": "Uhud'dan önce Peygamber'in kendi görüşü neydi?", "c": ["ماندن در مدینه و دفاع از درون شهر", "رفتن به مکه", "صلح فوری"], "d": 0},
  {"s": "چرا پیامبر از شهر بیرون رفت؟", "tr": "Peygamber neden şehirden çıktı?", "c": ["به نظر بیشتر یاران احترام گذاشت", "دشمن وارد شهر شده بود", "آب شهر تمام شده بود"], "d": 0},
  {"s": "کدام جمله یک «نظر» است، نه «واقعیت»؟", "tr": "Hangi cümle «gerçek» değil, bir «görüş»tür?", "c": ["گردشگری برای روستا بد است.", "آب چشمه کم شده.", "جلسه زیر درخت برگزار شد."], "d": 0}]},
"kur": [
 {"tr": "Bana göre bu karar biraz aceleci.", "parca": ["به نظر من،", "این تصمیم", "کمی", "عجولانه است."], "sahte": ["از نظرم من،", "عجولانه بود است."]},
 {"tr": "Bu akşam vaktimiz olacağını sanmıyorum.", "parca": ["فکر نمی~کنم", "امشب", "وقت", "داشته باشیم."], "sahte": ["داریم.", "فکر می~نکنم"]},
 {"tr": "Doktorlar açısından uyku çok önemlidir.", "parca": ["از دیدگاه", "پزشکان،", "خواب", "خیلی مهم است."], "sahte": ["از دیدگاهِ از", "پزشکانم،"]},
 {"tr": "Size bir ölçüde katılıyorum.", "parca": ["من", "تا حدی", "با شما", "موافقم."], "sahte": ["به شما", "موافقت."]}],
"kelimeler": [
 {"k": "عقیده", "ok": "aqide", "t": "isim", "tr": "kanaat, inanç, görüş", "tanim": "فکری که کسی آن را درست می~داند و به آن باور دارد.", "tanimTr": "Birinin doğru saydığı ve inandığı düşünce.", "ornek": "به عقیدهٔ من، صداقت از هر چیزی مهم~تر است.", "ornekOk": "Be aqide-ye man, sedâqat az har çizi mohemtar ast.", "ornekTr": "Kanaatimce dürüstlük her şeyden önemlidir.", "bicim": ["عقیده", "عقیدهٔ", "عقیده~اش"]},
 {"k": "موافق", "ok": "movâfeq", "t": "sıfat", "tr": "katılan, taraftar, uygun bulan", "tanim": "کسی که نظر یا پیشنهادی را قبول دارد.", "tanimTr": "Bir görüşü ya da öneriyi kabul eden kişi.", "ornek": "همهٔ اعضا با برنامه موافق بودند.", "ornekOk": "Hame-ye a'zâ bâ barnâme movâfeq budand.", "ornekTr": "Bütün üyeler programa katılıyordu.", "bicim": ["موافق", "موافقم", "موافقان"]},
 {"k": "مخالف", "ok": "moḫâlef", "t": "sıfat", "tr": "karşı, muhalif", "tanim": "کسی که نظر یا کاری را قبول ندارد و در برابر آن است.", "tanimTr": "Bir görüşü ya da işi kabul etmeyen ve ona karşı olan kişi.", "ornek": "او با سفر در زمستان مخالف است.", "ornekOk": "U bâ safar dar zemestân moḫâlef ast.", "ornekTr": "Kışın yolculuğa karşı.", "bicim": ["مخالف", "مخالفم", "مخالفان"]},
 {"k": "مناظره", "ok": "monâzere", "t": "isim", "tr": "münazara, tartışma", "tanim": "گفت~وگوی دو یا چند نفر با نظرهای مختلف که هر کدام با دلیل از نظر خود دفاع می~کند.", "tanimTr": "Farklı görüşteki iki ya da daha çok kişinin, her birinin görüşünü gerekçeyle savunduğu konuşma.", "ornek": "دانشجوها دربارهٔ آلودگی هوا مناظره کردند.", "ornekOk": "Dâneşcuhâ darbâre-ye âludegi-ye havâ monâzere kardand.", "ornekTr": "Öğrenciler hava kirliliği hakkında münazara yaptı."},
 {"k": "منطقی", "ok": "manteqi", "t": "sıfat", "tr": "mantıklı", "tanim": "مطابق عقل و دلیل درست.", "tanimTr": "Akla ve doğru gerekçeye uygun.", "ornek": "پیشنهاد او کاملاً منطقی بود.", "ornekOk": "Pişnehâd-e u kâmelan manteqi bud.", "ornekTr": "Onun önerisi tamamen mantıklıydı."},
 {"k": "قضاوت", "ok": "qezâvat", "t": "isim", "tr": "yargı, hüküm verme", "tanim": "نظر دادن دربارهٔ درستی یا نادرستی کار یا کسی.", "tanimTr": "Bir işin ya da birinin doğruluğu veya yanlışlığı hakkında hüküm verme.", "ornek": "زود دربارهٔ مردم قضاوت نکن.", "ornekOk": "Zud darbâre-ye mardom qezâvat nakon.", "ornekTr": "İnsanlar hakkında çabuk hüküm verme."},
 {"k": "تردید", "ok": "tardid", "t": "isim", "tr": "tereddüt, şüphe", "tanim": "حالت کسی که مطمئن نیست و نمی~تواند تصمیم بگیرد.", "tanimTr": "Emin olmayan ve karar veremeyen kişinin hâli.", "ornek": "بی~تردید او بهترین دانشجوی کلاس است.", "ornekOk": "Bitardid u behtarin dâneşcu-ye kelâs ast.", "ornekTr": "Şüphesiz o sınıfın en iyi öğrencisi.", "bicim": ["تردید", "بی~تردید"]},
 {"k": "اکثریت", "ok": "aksariyat", "t": "isim", "tr": "çoğunluk", "tanim": "بیشترِ افراد یک گروه.", "tanimTr": "Bir grubun kişilerinin çoğu.", "ornek": "اکثریت دانشجوها کلاس صبح را انتخاب کردند.", "ornekOk": "Aksariyat-e dâneşcuhâ kelâs-e sobh râ enteḫâb kardand.", "ornekTr": "Öğrencilerin çoğunluğu sabah dersini seçti."},
 {"k": "رأی", "ok": "ra'y", "t": "isim", "tr": "oy; görüş", "tanim": "نظری که هر کس در انتخاب یا تصمیم جمعی اعلام می~کند.", "tanimTr": "Herkesin bir seçimde ya da ortak kararda bildirdiği görüş.", "ornek": "پیشنهاد با ده رأی تصویب شد.", "ornekOk": "Pişnehâd bâ dah ra'y tasvib şod.", "ornekTr": "Öneri on oyla kabul edildi.", "bicim": ["رأی", "رأی~ها"]},
 {"k": "شورا", "ok": "şurâ", "t": "isim", "tr": "meclis, şûra; danışma", "tanim": "گروهی از افراد که با مشورت دربارهٔ کارهای جمعی تصمیم می~گیرند.", "tanimTr": "Ortak işler hakkında danışarak karar veren kişiler topluluğu.", "ornek": "شورای مدرسه دربارهٔ اردو تصمیم گرفت.", "ornekOk": "Şurâ-ye madrese darbâre-ye ordu tasmim gereft.", "ornekTr": "Okul meclisi kamp hakkında karar verdi.", "bicim": ["شورا", "شورای"]},
 {"k": "بوم~گردی", "ok": "bumgardi", "t": "isim", "tr": "ekoturizm", "tanim": "سفری که در آن گردشگر با طبیعت و زندگی مردم محلی از نزدیک آشنا می~شود.", "tanimTr": "Turistin doğayı ve yerel halkın hayatını yakından tanıdığı yolculuk.", "ornek": "بوم~گردی در روستاهای ایران رو به رشد است.", "ornekOk": "Bumgardi dar rustâhâ-ye Irân ru be roşd ast.", "ornekTr": "İran köylerinde ekoturizm gelişiyor.", "bicim": ["بوم~گردی", "بوم~گردها"]},
 {"k": "اقامتگاه", "ok": "eqâmatgâh", "t": "isim", "tr": "konaklama yeri, pansiyon", "tanim": "جایی که مسافر چند روز در آن می~ماند و می~خوابد.", "tanimTr": "Yolcunun birkaç gün kalıp uyuduğu yer.", "ornek": "اقامتگاه ما یک خانهٔ قدیمی با حیاط بود.", "ornekOk": "Eqâmatgâh-e mâ yek ḫâne-ye qadimi bâ hayât bud.", "ornekTr": "Kaldığımız yer avlulu eski bir evdi."},
 {"k": "تعصب", "ok": "ta'assob", "t": "isim", "tr": "taassup, bağnazlık", "tanim": "پافشاری بی~دلیل بر نظر یا گروه خود و نپذیرفتن حرف دیگران.", "tanimTr": "Kendi görüşünde ya da grubunda gerekçesiz direnme ve başkalarının sözünü kabul etmeme.", "ornek": "تعصب چشم انسان را بر حقیقت می~بندد.", "ornekOk": "Ta'assob çeşm-e ensân râ bar haqiqat mibandad.", "ornekTr": "Taassup insanın gözünü hakikate kapatır."},
 {"k": "بی~طرف", "ok": "bitaraf", "t": "sıfat", "tr": "tarafsız", "tanim": "کسی که به هیچ یک از دو طرف تمایل ندارد.", "tanimTr": "İki taraftan hiçbirine eğilimi olmayan kişi.", "ornek": "داور باید کاملاً بی~طرف باشد.", "ornekOk": "Dâvar bâyad kâmelan bitaraf bâşad.", "ornekTr": "Hakem tamamen tarafsız olmalı."},
 {"k": "سلیقه", "ok": "saliqe", "t": "isim", "tr": "zevk, beğeni", "tanim": "آنچه هر کس از نظر زیبایی و انتخاب می~پسندد.", "tanimTr": "Herkesin güzellik ve seçim bakımından beğendiği şey.", "ornek": "سلیقهٔ او در انتخاب رنگ عالی است.", "ornekOk": "Saliqe-ye u dar enteḫâb-e rang âli ast.", "ornekTr": "Renk seçimindeki zevki harika.", "bicim": ["سلیقه", "سلیقهٔ", "سلیقه~شان"]},
 {"k": "صاحب~نظر", "ok": "sâhebnazar", "t": "isim", "tr": "uzman, söz sahibi", "tanim": "کسی که در یک موضوع دانش و تجربهٔ کافی دارد و نظرش ارزش دارد.", "tanimTr": "Bir konuda yeterli bilgi ve tecrübesi olan ve görüşü değerli kişi.", "ornek": "از صاحب~نظران اقتصاد دعوت شد.", "ornekOk": "Az sâhebnazarân-e eqtesâd da'vat şod.", "ornekTr": "Ekonomi uzmanları davet edildi.", "bicim": ["صاحب~نظر", "صاحب~نظران"]},
 {"k": "مستدل", "ok": "mostadal", "t": "sıfat", "tr": "gerekçeli, delilli", "tanim": "همراه با دلیل و برهان.", "tanimTr": "Delil ve kanıtla birlikte olan.", "ornek": "مقالهٔ او کوتاه ولی مستدل بود.", "ornekOk": "Maqâle-ye u kutâh vali mostadal bud.", "ornekTr": "Makalesi kısa ama gerekçeliydi."},
 {"k": "همفکری", "ok": "hamfekri", "t": "isim", "tr": "birlikte düşünme, fikir alışverişi", "tanim": "با هم فکر کردن برای پیدا کردن بهترین راه.", "tanimTr": "En iyi yolu bulmak için birlikte düşünme.", "ornek": "با همفکری دوستان، مشکل حل شد.", "ornekOk": "Bâ hamfekri-ye dustân, moşkel hal şod.", "ornekTr": "Arkadaşların fikir alışverişiyle sorun çözüldü.", "bicim": ["همفکری"]},
 {"k": "متقاعد", "ok": "moteqâ'ed", "t": "sıfat", "tr": "ikna olmuş", "tanim": "کسی که با دلیل، نظری را پذیرفته است.", "tanimTr": "Gerekçeyle bir görüşü kabul etmiş kişi.", "ornek": "بالاخره پدرم را متقاعد کردم.", "ornekOk": "Bâlâḫare pedaram râ moteqâ'ed kardam.", "ornekTr": "Sonunda babamı ikna ettim."},
 {"k": "موضع", "ok": "mowze'", "t": "isim", "tr": "tutum, pozisyon", "tanim": "نظر روشن و آشکار کسی دربارهٔ یک مسئله.", "tanimTr": "Birinin bir mesele hakkındaki açık ve belirgin görüşü.", "ornek": "وزیر موضع خود را دربارهٔ قیمت~ها اعلام کرد.", "ornekOk": "Vazir mowze'-e ḫod râ darbâre-ye qeymathâ e'lâm kard.", "ornekTr": "Bakan fiyatlar hakkındaki tutumunu açıkladı.", "bicim": ["موضع", "موضعش"]}],
"hikaye": {"baslik": "شورای زیر درخت گردو", "baslikTr": "Ceviz Ağacının Altındaki Meclis", "paragraflar": [
 ["پاییز بود که علی و امره دوباره به روستای پدربزرگ رفتند. این بار حاج ابراهیم آنها را برای جلسهٔ شورای روستا دعوت کرده بود. بهروز، دانشجوی سال آخر آب~شناسی، پیشنهاد داده بود خانهٔ قدیمی حاج ابراهیم به یک اقامتگاه بوم~گردی تبدیل شود تا مهمان~ها چند روز در روستا بمانند و با زندگی روستایی آشنا شوند. همهٔ اهالی دربارهٔ این پیشنهاد حرف می~زدند، اما هر کس عقیدهٔ خودش را داشت.",
  "Sonbahardı; Ali ile Emre yine dedenin köyüne gittiler. Bu kez Hacı İbrahim onları köy meclisinin toplantısına davet etmişti. Hidroloji son sınıf öğrencisi Behruz, Hacı İbrahim'in eski evinin bir ekoturizm pansiyonuna dönüştürülmesini önermişti; misafirler birkaç gün köyde kalıp köy hayatını tanıyacaktı. Bütün köylüler bu öneriden söz ediyordu, ama herkesin kendi kanaati vardı."],
 ["در مینی~بوس، امره پرسید: «به نظر تو این طرح خوب است؟» علی گفت: «به نظرم فکر بدی نیست، ولی هنوز تردید دارم. مهمان یعنی کار برای جوان~ها، اما یعنی مصرف آب بیشتر هم. یادت هست پارسال چشمه تقریباً خشک شد؟» امره گفت: «من معتقدم که بهترین راه شناختن ایران همین روستاهاست.» علی خندید: «تو که بی~طرف نیستی؛ خودت هم گردشگری!»",
  "Minibüste Emre sordu: «Sence bu plan iyi mi?» Ali dedi ki: «Bence kötü bir fikir değil, ama hâlâ tereddüdüm var. Misafir gençlere iş demek, ama daha çok su tüketimi de demek. Geçen yıl pınarın neredeyse kuruduğunu hatırlıyor musun?» Emre: «Ben İran'ı tanımanın en iyi yolunun tam da bu köyler olduğuna inanıyorum» dedi. Ali güldü: «Sen tarafsız değilsin ki; sen de turistsin!»"],
 ["جلسه عصر جمعه زیر درخت گردوی بزرگ وسط روستا برگزار شد. حاج ابراهیم جلسه را با این آیه شروع کرد: «وَأَمْرُهُمْ شُورَى بَیْنَهُمْ». بعد گفت: «امروز مناظره نمی~کنیم که یکی ببرد و یکی ببازد؛ همفکری می~کنیم تا بهترین راه را پیدا کنیم. هر کس موضع خودش را بگوید، اما حرف مستدل بزند.»",
  "Toplantı cuma ikindisi köyün ortasındaki büyük ceviz ağacının altında yapıldı. Hacı İbrahim toplantıyı şu ayetle açtı: «Onların işleri aralarında danışma iledir.» Sonra dedi ki: «Bugün biri kazansın biri kaybetsin diye münazara yapmıyoruz; en iyi yolu bulmak için birlikte düşünüyoruz. Herkes tutumunu söylesin, ama gerekçeli konuşsun.»"],
 ["اول کریم آقا بلند شد. او از مخالفان طرح بود: «به عقیدهٔ من، این کار آرامش روستا را به هم می~زند. غریبه~ها رسم~های ما را نمی~دانند و جوان~های ما هم کم~کم سلیقهٔ شهری پیدا می~کنند. تازه، ما آب کافی هم نداریم.» چند نفر سر تکان دادند. بهروز آرام جواب داد: «کریم آقا، نگرانی شما دربارهٔ آب کاملاً منطقی است. اجازه بدهید دلیل~هایم را بگویم. اول اینکه جوان~های ما برای کار به شهر می~روند و برنمی~گردند؛ این اقامتگاه برای چند نفر کار درست می~کند. دوم اینکه می~توانیم قانون بگذاریم: هر مهمان فقط مقدار معینی آب مصرف کند. از دیدگاه صاحب~نظران گردشگری، بوم~گردی وقتی موفق است که خود اهالی آن را اداره کنند.»",
  "Önce Kerim Ağa ayağa kalktı. O planın karşıtlarındandı: «Kanaatimce bu iş köyün huzurunu bozar. Yabancılar âdetlerimizi bilmez, gençlerimiz de yavaş yavaş şehirli zevk edinir. Üstelik yeterli suyumuz da yok.» Birkaç kişi başını salladı. Behruz sakince cevap verdi: «Kerim Ağa, su konusundaki endişeniz tamamen mantıklı. İzin verin gerekçelerimi söyleyeyim. Birincisi, gençlerimiz iş için şehre gidiyor ve dönmüyor; bu pansiyon birkaç kişiye iş açar. İkincisi, kural koyabiliriz: her misafir yalnızca belli miktarda su kullanır. Turizm uzmanları açısından ekoturizm, onu köylüler kendisi yönettiğinde başarılı olur.»"],
 ["گلنسا خانم، معلم مدرسهٔ روستا، گفت: «من با بهروز موافقم، ولی فقط تا حدی. فکر نمی~کنم مهمان~ها رسم~های ما را خراب کنند، به شرط اینکه خودمان به رسم~هایمان افتخار کنیم.» کریم آقا گفت: «شاید حق با شما باشد، اما من هنوز متقاعد نشده~ام.» بعد حاج ابراهیم از امره نظرش را پرسید. امره کمی خجالت کشید: «من مهمانم و نمی~خواهم دربارهٔ روستای شما قضاوت کنم. فقط می~توانم بگویم که من این روستا را به خاطر مردمش دوست دارم، نه به خاطر خانه~های قدیمی~اش.»",
  "Köy okulunun öğretmeni Golnesâ Hanım dedi ki: «Behruz'a katılıyorum, ama yalnızca bir ölçüde. Kendi âdetlerimizle övündükçe misafirlerin âdetlerimizi bozacağını sanmıyorum.» Kerim Ağa: «Belki haklısınız, ama ben hâlâ ikna olmadım» dedi. Sonra Hacı İbrahim Emre'ye görüşünü sordu. Emre biraz utandı: «Ben misafirim ve köyünüz hakkında hüküm vermek istemem. Yalnızca şunu söyleyebilirim: Bu köyü eski evleri için değil, insanları için seviyorum.»"],
 ["در پایان، حاج ابراهیم گفت: «همه نظرشان را گفتند. حالا رأی می~گیریم.» اکثریت اهالی به طرح رأی مثبت دادند، با دو شرط: مصرف آب محدود باشد و اقامتگاه را خود اهالی اداره کنند. کریم آقا رأی منفی داده بود، اما بعد از جلسه پیش بهروز رفت و گفت: «من هنوز نگرانم، ولی تعصب ندارم. حالا که اکثریت تصمیم گرفته، من هم کمک می~کنم. فقط قول بده آب چشمه را مثل چشمت حفظ کنی.» بهروز دست او را فشرد: «بی~تردید، کریم آقا.»",
  "Sonunda Hacı İbrahim dedi ki: «Herkes görüşünü söyledi. Şimdi oylama yapıyoruz.» Köylülerin çoğunluğu iki şartla plana olumlu oy verdi: su tüketimi sınırlı olacak ve pansiyonu köylüler kendisi yönetecek. Kerim Ağa olumsuz oy vermişti, ama toplantıdan sonra Behruz'un yanına gidip dedi ki: «Hâlâ endişeliyim, ama taassubum yok. Madem çoğunluk karar verdi, ben de yardım edeceğim. Yalnızca pınarın suyunu gözün gibi koruyacağına söz ver.» Behruz onun elini sıktı: «Şüphesiz, Kerim Ağa.»"],
 ["آن شب، کنار سماور، امره از حاج ابراهیم پرسید: «حاج آقا، شما خودتان موافق بودید یا مخالف؟ هیچ~وقت نظرتان را نگفتید.» پیرمرد لبخند زد: «پیامبر هم پیش از جنگ احد با یارانش مشورت کرد. نظر خودش ماندن در مدینه بود، اما به نظر اکثریت احترام گذاشت. بزرگ~تر اگر اول نظر بدهد، دیگران دیگر حرفشان را نمی~زنند. کار من این بود که همه حرف بزنند.» امره در دفترش نوشت: «امروز یاد گرفتم که «به نظر من» گفتن آسان است؛ گوش دادن سخت~تر است.»",
  "O gece semaverin başında Emre Hacı İbrahim'e sordu: «Hacı Ağa, siz kendiniz taraftar mıydınız, karşı mı? Görüşünüzü hiç söylemediniz.» Yaşlı adam gülümsedi: «Peygamber de Uhud'dan önce ashabıyla danıştı. Kendi görüşü Medine'de kalmaktı, ama çoğunluğun görüşüne saygı gösterdi. Büyük önce görüşünü söylerse ötekiler artık sözlerini söylemez. Benim işim herkesin konuşmasını sağlamaktı.» Emre defterine yazdı: «Bugün öğrendim ki ‹bana göre› demek kolay; dinlemek daha zor.»"]],
 "sorular": [
  {"s": "بهروز چه پیشنهادی داده بود؟", "tr": "Behruz ne önermişti?", "c": ["تبدیل خانهٔ قدیمی به اقامتگاه بوم~گردی", "ساختن یک هتل بزرگ", "فروختن باغ گردو"], "d": 0},
  {"s": "چرا علی هنوز تردید داشت؟", "tr": "Ali neden hâlâ tereddüt ediyordu?", "c": ["به خاطر مصرف آب بیشتر", "چون از مهمان بدش می~آمد", "چون راه روستا خراب بود"], "d": 0},
  {"s": "حاج ابراهیم جلسه را چطور شروع کرد؟", "tr": "Hacı İbrahim toplantıyı nasıl açtı?", "c": ["با آیهٔ «وَأَمْرُهُمْ شُورَى بَیْنَهُمْ»", "با رأی~گیری", "با یک شعر حافظ"], "d": 0},
  {"s": "کریم آقا چه نگرانی~هایی داشت؟", "tr": "Kerim Ağa'nın endişeleri nelerdi?", "c": ["آرامش روستا، سلیقهٔ جوان~ها و کمبود آب", "قیمت گردو", "مدرسهٔ روستا"], "d": 0},
  {"s": "امره چرا نخواست قضاوت کند؟", "tr": "Emre neden hüküm vermek istemedi?", "c": ["چون مهمان بود", "چون موافق نبود", "چون فارسی نمی~دانست"], "d": 0},
  {"s": "طرح با چه شرط~هایی تصویب شد؟", "tr": "Plan hangi şartlarla kabul edildi?", "c": ["مصرف آب محدود و ادارهٔ اقامتگاه به دست اهالی", "فقط مهمان~های خارجی", "بدون هیچ شرطی"], "d": 0},
  {"s": "چرا حاج ابراهیم نظر خودش را نگفت؟", "tr": "Hacı İbrahim neden kendi görüşünü söylemedi?", "c": ["تا دیگران راحت حرفشان را بزنند", "چون نظری نداشت", "چون مریض بود"], "d": 0}],
 "ozet": {"tr": "Köy meclisi ekoturizm pansiyonunu danışarak tartıştı; çoğunluk şartlı olarak kabul etti ve karşı çıkan Kerim Ağa da karara uydu.", "parca": ["شورای روستا", "با مشورت دربارهٔ اقامتگاه بوم~گردی بحث کرد؛", "اکثریت با شرط~هایی آن را پذیرفت", "و کریم آقا هم", "به تصمیم جمع احترام گذاشت."], "sahte": ["با تعصب آن را رد کرد", "بدون رأی~گیری"]}}
}

if __name__ == "__main__":
    yaz(U)
