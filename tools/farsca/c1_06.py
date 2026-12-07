# C1 Ünite 6 — Gülistan Şerhi (şerh yöntemi: لغت → ترکیب/دستور → معنا → نکته; şerh dili: «یعنی»، «مراد از … … است»، «به قرینهٔ …»، «حذف فعل»، «به» = بهتر، «که» kıyas edatı, موازنه / سجع)
# Kaynak kontrolü: Metin — Gülistan, 1. bâb, 1. hikâye (ganjoor.net/saadi/golestan/gbab1/sh1), harekeleri kaldırarak aynen alınan parçalar:
#   «پادشاهی را شنیدم به کشتن اسیری اشارت کرد.» / «وقت ضرورت چو نماند گریز / دست بگیرد سر شمشیر تیز» / «و الکاظمین الغیظ و العافین عن الناس» /
#   «آن دروغ وی پسندیده~تر آمد مرا زین راست که تو گفتی، که روی آن در مصلحتی بود و بنای این بر خبثی» / «دروغی مصلحت~آمیز به که راستی فتنه~انگیز».
#   Âyet: Âl-i İmrân 3/134 (quran.com/3/134): «… والكاظمين الغيظ والعافين عن الناس والله يحب المحسنين».
#   TDV İA «Gülistân» (Tahsin Yazıcı): 656/1258'de Salgurlu Ebû Bekir b. Sa'd b. Zengî adına; sekiz bâb (1. hükümdarların sîreti, 2. dervişlerin ahlakı, 3. kanaat, 4. susmanın faydaları, 5. aşk ve gençlik, 6. güçsüzlük ve ihtiyarlık, 7. terbiyenin etkisi, 8. sohbet âdâbı); seci'li nesir, nazım-nesir karışık, âyet-hadis-atasözü içerir; Farsça ve Arapça şerhleri (Sürûrî vb.), Türkçe tercümeleri (Seyf-i Sarâyî, Şem'î, Sûdî Bosnevî …). Iranica «Golestān»: hâtime 656'daki Bağdat'ın düşüşüne işaret eder.
#   B1-22'de aynı hikâye sade dille anlatılmıştı; burada asıl metnin şerhi yapılıyor. Kişiler kurgudur.
# Çalıştır: python3 tools/farsca/c1_06.py  →  data/farsca-ders/c1-06.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "c1-06",
"giris": {"baslik": "Bir Hikâyeyi Kelime Kelime Açmak", "cumleler": [
 ["پادشاهی را شنیدم به کشتن اسیری اشارت کرد. (گلستان، باب ۱، حکایت ۱)", "Pâdeşâhi râ şenidam be koştan-e asiri eşârat kard.", "Bir padişahın bir esirin öldürülmesini emrettiğini işittim."],
 ["«اشارت کرد» در این جمله یعنی فرمان داد.", "«Eşârat kard» dar in comle ya'ni farmân dâd.", "Bu cümlede «işaret etti», «emretti» demektir."],
 ["وقت ضرورت چو نماند گریز / دست بگیرد سر شمشیر تیز", "Vaqt-e zarurat ço namânad goriz / dast begirad sar-e şamşir-e tiz", "Zor anda kaçış kalmayınca el keskin kılıcın ucunu tutar."],
 ["شارح اول لغت را معنا می~کند، بعد ترکیب را، بعد نکته را.", "Şâreh avval loqat râ ma'nâ mikonad, ba'd tarkib râ, ba'd nokte râ.", "Şârih önce kelimeyi, sonra yapıyı, sonra nükteyi açıklar."],
 ["«به» در اینجا یعنی «بهتر».", "«Beh» dar injâ ya'ni «behtar».", "«Beh» burada «daha iyi» demektir."],
 ["دروغی مصلحت~آمیز به که راستی فتنه~انگیز.", "Doruqi maslahatâmiz beh ke râsti-ye fetneangiz.", "Maslahata dayalı bir yalan, fitne koparan bir doğrudan iyidir."]]},
"gramer": {
 "baslik": "Şerhin Dili ve Yöntemi",
 "aciklama": "Klasik metinler yüzyıllarca <b>şerh</b> geleneğiyle okundu: Gülistan'a Farsça ve Arapça şerhler yazıldı, Türkçeye defalarca çevrildi (TDV İA). C1'de bir metni kendiniz şerh edebilmelisiniz. Basamaklar:<br><br><b>1. لغت (kelime):</b> Eski ya da farklı anlamlı kelimeyi açın: <span class='fa'>اشارت کرد</span> = <span class='fa'>فرمان داد</span>; <span class='fa'>به</span> = <span class='fa'>بهتر</span>; <span class='fa'>خبث</span> = kötülük, habislik.<br><b>2. ترکیب / دستور (yapı):</b> Cümleyi çözümleyin. <span class='fa'>پادشاهی را شنیدم</span>: <span class='fa'>را</span> burada «hakkında, -in» anlamını taşır (bir padişahın … ettiğini işittim). <span class='fa'>زین</span> = <span class='fa'>از این</span>.<br><b>3. حذف (eksiltme):</b> Klasik nesir tekrarlanan fiili düşürür: <span class='fa'>روی آن در مصلحتی بود و بنای این بر خبثی [بود]</span> — ikinci <span class='fa'>بود</span> <span class='fa'>به قرینهٔ لفظی</span> (söz karinesiyle) düşmüştür. <span class='fa'>دروغی مصلحت~آمیز به [است]</span> — <span class='fa'>است</span> düşmüştür.<br><b>4. Kıyas «که»:</b> <span class='fa'>X به که Y</span> = «X, Y'den iyidir». Bugün: <span class='fa'>X بهتر از Y است</span>.<br><b>5. موازنه و سجع:</b> <span class='fa'>روی آن / بنای این</span>, <span class='fa'>مصلحتی / خبثی</span>; <span class='fa'>مصلحت~آمیز / فتنه~انگیز</span> — kelimeler karşılıklı dizilir, sonları ses verir.<br><b>6. Şerh cümleleri:</b> <span class='fa'>یعنی …</span>, <span class='fa'>مراد از … ، … است</span>, <span class='fa'>اشاره دارد به …</span>, <span class='fa'>به قرینهٔ …</span>.",
 "tablolar": [
  {"baslik": "Dört basamak (bir cümle üzerinde)", "satirlar": [
   ["Basamak", "Soru", "«دروغی مصلحت~آمیز به که راستی فتنه~انگیز»"],
   ["لغت", "Kelime ne demek?", "به = بهتر؛ مصلحت~آمیز = fayda gözeten"],
   ["ترکیب", "Yapı nasıl?", "X به که Y؛ «است» düşmüş"],
   ["معنا", "Ne söylüyor?", "Fitneye yol açan doğru, iyilik amaçlı yalandan kötüdür"],
   ["نکته", "Sanat ne?", "مصلحت~آمیز / فتنه~انگیز: موازنه و سجع"]],
   "renk": ["o", "", ""]},
  {"baslik": "Şerh kalıpları", "satirlar": [
   ["Kalıp", "Türkçe", "Örnek"],
   ["یعنی", "yani", "اشارت کرد یعنی فرمان داد"],
   ["مراد از … است", "…den kasıt …dır", "مراد از شمشیر، دفاع است"],
   ["به قرینهٔ …", "… karinesiyle", "فعل به قرینه حذف شده"],
   ["اشاره دارد به", "…e işaret eder", "به آیهٔ ۱۳۴ آل عمران"]],
   "renk": ["o", "", ""]}],
 "kartBaslik": "Şerh Kalıpları (dokun, dinle)",
 "kartlar": [
  ["اشارت کرد", "emretti (eski)", "اشارت کرد"],
  ["به (= بهتر)", "daha iyi", "به"],
  ["زین (= از این)", "bundan", "زین"],
  ["به قرینهٔ لفظی", "söz karinesiyle", "به قرینه ی لفظی"],
  ["مراد از … است", "…den kasıt", "مراد از"],
  ["حذف فعل", "fiil eksiltmesi", "حذف فعل"],
  ["موازنه", "denk dizim", "موازنه"]],
 "notlar": [
  "<b>Hikâyenin özeti:</b> Padişah bir esirin öldürülmesini emreder; çaresiz esir padişaha söver. Padişah ne dediğini sorunca iyi niyetli bir vezir, esirin «öfkesini yenenler ve insanları affedenler» âyetini okuduğunu söyler; padişah esiri bağışlar. Rakip vezir gerçeği söyler; padişah, iyiliğe yönelik yalanı fitneye yönelik doğrudan üstün tutar.",
  "<b>Âyet:</b> Vezirin okuduğu söz Âl-i İmrân 3/134'ten bir parçadır: <span class='fa'>و الکاظمین الغیظ و العافین عن الناس</span> — «öfkelerini yenenler ve insanları affedenler». Sa'dî Kur'an'dan iktibasla vezirin sözünü güçlendirir.",
  "<b>Dikkat — şerh ve hüküm:</b> Şârih metnin ne dediğini açar; Sa'dî'nin hükmünü genel bir fıkıh kuralı gibi sunmaz. «Yalan ne zaman caizdir?» sorusu fıkıh kitaplarının konusudur; bu ünitede yalnızca metnin edebî ve ahlaki mantığını çözüyoruz."],
 "ornekler": [
  ["«اشارت کرد» یعنی با اشاره فرمان داد.", "«Eşârat kard» ya'ni bâ eşâre farmân dâd.", "«İşaret etti», işaretle emretti demektir."],
  ["«نومید» در شعر و نثر کهن همان «ناامید» است.", "«Nowmid» dar şe'r va nasr-e kohan hamân «nâomid» ast.", "Eski şiir ve nesirde «nevmîd», «nâümîd» ile aynıdır."],
  ["مراد از «سر شمشیر تیز» گرفتن، دست به کار خطرناک زدن از سر ناگزیری است.", "Morâd az «sar-e şamşir-e tiz» gereftan, dast be kâr-e ḫatarnâk zadan az sar-e nâgoziri ast.", "«Keskin kılıcın ucunu tutmak»tan kasıt, çaresizlikten tehlikeli işe el atmaktır."],
  ["«زین» مخفف «از این» است.", "«Zin» moḫaffaf-e «az in» ast.", "«Zîn», «ez în»in kısaltmasıdır."],
  ["در «بنای این بر خبثی»، فعل «بود» به قرینه حذف شده است.", "Dar «banâ-ye in bar ḫobsi», fe'l-e «bud» be qarine hazf şode ast.", "«Bunun temeli bir kötülük üzerineydi»de «idi» fiili karineyle düşmüştür."],
  ["ملک از سخن وزیر نیکخواه خشنود شد.", "Malek az soḫan-e vazir-e nikḫâh ḫoşnud şod.", "Padişah iyiliksever vezirin sözünden hoşnut oldu."],
  ["وزیر بدخواه راستی را برای فتنه می~خواست.", "Vazir-e badḫâh râsti râ barâ-ye fetne miḫâst.", "Kötü niyetli vezir doğruyu fitne için istiyordu."],
  ["عفو در قدرت، نشانهٔ بزرگی است.", "Afv dar qodrat, neşâne-ye bozorgi ast.", "Güçlüyken affetmek büyüklüğün işaretidir."],
  ["حاشیه~نویسی بر گلستان، سنتی چندصدساله است.", "Hâşiyenevisi bar Golestân, sonnati çandsadsâle ast.", "Gülistan'a haşiye yazmak birkaç yüz yıllık bir gelenektir."],
  ["فرومایه کسی است که از ضعف دیگران سود می~برد.", "Forumâye kasi ast ke az za'f-e digarân sud mibarad.", "Alçak, başkalarının zaafından yararlanandır."]]},
"bosluk": [
 {"s": "پادشاهی را شنیدم به کشتن اسیری ___ کرد.", "c": ["اشارت", "ضرورت", "موازنه"], "d": 0, "tr": "Bir padişahın bir esirin öldürülmesini emrettiğini işittim."},
 {"s": "وقت ___ چو نماند گریز", "c": ["ضرورت", "راستی", "عفو"], "d": 0, "tr": "Zor anda kaçış kalmayınca"},
 {"s": "دست بگیرد سر ___ تیز", "c": ["شمشیر", "قلم", "ملک"], "d": 0, "tr": "el keskin kılıcın ucunu tutar"},
 {"s": "دروغی مصلحت~آمیز ___ که راستی فتنه~انگیز.", "c": ["به", "بد", "بی"], "d": 0, "tr": "Maslahata dayalı yalan, fitne koparan doğrudan iyidir."},
 {"s": "روی آن در مصلحتی بود و بنای این بر ___.", "c": ["خبثی", "عفوی", "لغتی"], "d": 0, "tr": "Onun yönü bir maslahata, bunun temeli bir kötülüğe dayanıyordu."},
 {"s": "آن دروغ وی پسندیده~تر آمد مرا ___ راست که تو گفتی", "c": ["زین", "زان~که", "تا"], "d": 0, "tr": "Onun o yalanı bana senin söylediğin bu doğrudan daha hoş geldi"},
 {"s": "«زین» ___ «از این» است.", "c": ["مخفف", "مخالف", "مترادف"], "d": 0, "tr": "«Zîn», «ez în»in kısaltmasıdır."},
 {"s": "در جملهٔ دوم، فعل به ___ حذف شده است.", "c": ["قرینه", "ضرورت", "شمشیر"], "d": 0, "tr": "İkinci cümlede fiil karineyle düşmüştür."}],
"secim": [
 {"c": ["به که = بهتر از", "به که = به کسی که"], "d": 0, "neden": "Kıyas «که»"},
 {"c": ["اشارت کرد = فرمان داد", "اشارت کرد = با انگشت نشان داد و رفت"], "d": 0, "neden": "Bağlamda emir"},
 {"c": ["زین = از این", "زین = زینِ اسب (her bağlamda)"], "d": 0, "neden": "Bağlam: «زین راست»"},
 {"c": ["بنای این بر خبثی [بود]", "بنای این بر خبثی [است و خواهد بود]"], "d": 0, "neden": "Karineyle düşen fiil: بود"},
 {"c": ["آیه از سورهٔ آل عمران است.", "آیه از سورهٔ بقره است."], "d": 0, "neden": "Âl-i İmrân 134"},
 {"c": ["گلستان هشت باب دارد.", "گلستان چهل و چهار باب دارد."], "d": 0, "neden": "8 bâb (44 Kâbûsnâme'dir)"},
 {"c": ["باب اول دربارهٔ سیرت پادشاهان است.", "باب اول دربارهٔ عشق و جوانی است."], "d": 0, "neden": "1. bâb"},
 {"c": ["شارح معنای متن را باز می~کند.", "شارح متن را به سلیقهٔ خود تغییر می~دهد."], "d": 0, "neden": "Şerhte emanet"}],
"diyaloglar": [
 {"baslik": "Şerh Dersi (Emre ve Kâve)", "durum": "Kerimî Hoca, Emre'den lisans öğrencilerine Gülistan'ın ilk hikâyesini şerh etmesini istedi; öğrenci Kâve soru soruyor.",
  "kisiler": {"Emre": 3, "Kâve": 1}, "satirlar": [
  ["Emre", "امروز حکایت اول گلستان را شرح می~کنیم؛ جمله به جمله.", "Emruz hekâyat-e avval-e Golestân râ şarh mikonim; comle be comle.", "Bugün Gülistan'ın ilk hikâyesini şerh ediyoruz; cümle cümle."],
  ["Kâve", "جملهٔ اول را خواندم: «پادشاهی را شنیدم به کشتن اسیری اشارت کرد.» یعنی پادشاه با دستش اشاره کرد؟", "Comle-ye avval râ ḫândam: «Pâdeşâhi râ şenidam be koştan-e asiri eşârat kard.» Ya'ni pâdeşâh bâ dastaş eşâre kard?", "İlk cümleyi okudum. Yani padişah eliyle mi işaret etti?"],
  ["Emre", "اشارت اینجا یعنی فرمان. پادشاه لازم نیست حرف بزند؛ اشاره~اش فرمان است.", "Eşârat injâ ya'ni farmân. Pâdeşâh lâzem nist harf bezanad; eşâre-aş farmân ast.", "İşaret burada emir demek. Padişahın konuşmasına gerek yok; işareti emirdir."],
  ["Kâve", "و «پادشاهی را شنیدم» چرا «را» دارد؟", "Va «pâdeşâhi râ şenidam» çerâ «râ» dârad?", "«Pâdeşâhî râ şenîdem»de neden «râ» var?"],
  ["Emre", "در فارسی کهن، «را» گاهی یعنی «دربارهٔ». یعنی دربارهٔ پادشاهی شنیدم که …", "Dar fârsi-ye kohan, «râ» gâhi ya'ni «darbâre-ye». Ya'ni darbâre-ye pâdeşâhi şenidam ke …", "Eski Farsçada «râ» bazen «hakkında» demektir. Yani bir padişah hakkında işittim ki …"],
  ["Kâve", "بعد اسیر نومید شد و پادشاه را دشنام داد. بیت هم دارد.", "Ba'd asir nowmid şod va pâdeşâh râ doşnâm dâd. Beyt ham dârad.", "Sonra esir ümitsizleşti ve padişaha sövdü. Bir de beyit var."],
  ["Emre", "«وقت ضرورت چو نماند گریز / دست بگیرد سر شمشیر تیز». مراد این است که آدم ناگزیر، از هیچ خطری نمی~ترسد.", "«Vaqt-e zarurat ço namânad goriz / dast begirad sar-e şamşir-e tiz». Morâd in ast ke âdam-e nâgozir, az hiç ḫatari nemitarsad.", "Kasıt şu: Çaresiz insan hiçbir tehlikeden korkmaz."],
  ["Kâve", "«چو» همان «چون» است؟", "«Ço» hamân «çon» ast?", "«Ço», «çon» ile aynı mı?"],
  ["Emre", "بله؛ اینجا یعنی «وقتی که». و «سر شمشیر» یعنی تیغهٔ برنده، نه دستهٔ آن.", "Bale; injâ ya'ni «vaqti ke». Va «sar-e şamşir» ya'ni tiğe-ye borande, na daste-ye ân.", "Evet; burada «-dığında» demek. «Kılıcın ucu» da sapı değil, keskin ağzı demek."],
  ["Kâve", "پس وزیر نیکخواه چه گفت؟", "Pas vazir-e nikḫâh çe goft?", "İyiliksever vezir ne dedi?"],
  ["Emre", "گفت اسیر این آیه را می~خواند: «و الکاظمین الغیظ و العافین عن الناس»؛ از سورهٔ آل عمران، آیهٔ ۱۳۴.", "Goft asir in âye râ miḫând: «val-kâzemin al-qeyz val-âfin an an-nâs»; az sure-ye Âl-e Emrân, âye-ye 134.", "Esirin şu âyeti okuduğunu söyledi; Âl-i İmrân suresi, 134. âyet."],
  ["Kâve", "دروغ گفت تا جان اسیر را نجات دهد!", "Doruq goft tâ jân-e asir râ nejât dahad!", "Esirin canını kurtarmak için yalan söyledi!"],
  ["Emre", "دقیقاً. و پادشاه عفو کرد. اما ماجرا اینجا تمام نمی~شود؛ وزیر دیگری می~آید.", "Daqiqan. Va pâdeşâh afv kard. Ammâ mâjarâ injâ tamâm nemişavad; vazir-e digari miâyad.", "Aynen. Padişah da affetti. Ama olay burada bitmiyor; başka bir vezir geliyor."],
  ["Kâve", "حدس می~زنم آن یکی راستش را گفت و همه چیز خراب شد!", "Hads mizanam ân yeki râstaş râ goft va hame çiz ḫarâb şod!", "Tahmin ediyorum, o doğrusunu söyledi ve her şey bozuldu!"]]},
 {"baslik": "Nükte Üzerine Tartışma (Emre ve Kâve)", "durum": "Ders devam ediyor; Kâve padişahın hükmünü sorguluyor.",
  "kisiler": {"Emre": 3, "Kâve": 1}, "satirlar": [
  ["Kâve", "وزیر دوم که راست گفت. چرا پادشاه از او خوشش نیامد؟", "Vazir-e dovvom ke râst goft. Çerâ pâdeşâh az u ḫoşaş nayâmad?", "İkinci vezir doğruyu söyledi ya. Padişah neden ondan hoşlanmadı?"],
  ["Emre", "جواب در جملهٔ پادشاه است: «روی آن در مصلحتی بود و بنای این بر خبثی».", "Javâb dar comle-ye pâdeşâh ast: «ruy-e ân dar maslahati bud va banâ-ye in bar ḫobsi».", "Cevap padişahın cümlesinde: «Onun yönü bir maslahata, bunun temeli bir kötülüğe dayanıyordu»."],
  ["Kâve", "خبث یعنی چه؟", "Ḫobs ya'ni çe?", "Hubs ne demek?"],
  ["Emre", "یعنی بدجنسی و بدخواهی. وزیر دوم راستی را برای آزار گفت، نه برای حقیقت.", "Ya'ni badjensi va badḫâhi. Vazir-e dovvom râsti râ barâ-ye âzâr goft, na barâ-ye haqiqat.", "Kötülük ve kötü niyet demek. İkinci vezir doğruyu hakikat için değil, eziyet için söyledi."],
  ["Kâve", "یعنی سعدی می~گوید دروغ همیشه رواست؟", "Ya'ni Sa'di miguyad doruq hamişe ravâst?", "Yani Sa'dî yalan her zaman caiz mi diyor?"],
  ["Emre", "نه. ما شارحیم، نه مفتی. سعدی دربارهٔ یک موقعیت خاص حکم می~کند: جان یک انسان و فتنه~ای بی~فایده.", "Na. Mâ şârehim, na mofti. Sa'di darbâre-ye yek mowqe'iyyat-e ḫâs hokm mikonad: jân-e yek ensân va fetne-i bifâyede.", "Hayır. Biz şârihiz, müftü değiliz. Sa'dî belirli bir durum hakkında hüküm veriyor: bir insanın canı ve faydasız bir fitne."],
  ["Kâve", "حکم کلی فقه را باید از کتاب فقه پرسید؟", "Hokm-e kolli-ye feqh râ bâyad az ketâb-e feqh porsid?", "Genel fıkıh hükmünü fıkıh kitabına mı sormalı?"],
  ["Emre", "دقیقاً. وظیفهٔ ما این است که بفهمیم متن چه می~گوید و چگونه می~گوید.", "Daqiqan. Vazife-ye mâ in ast ke befahmim matn çe miguyad va çegune miguyad.", "Aynen. Bizim görevimiz metnin ne dediğini ve nasıl dediğini anlamak."],
  ["Kâve", "و «چگونه» اینجا یعنی سجع و موازنه؟", "Va «çegune» injâ ya'ni saj' va movâzene?", "Buradaki «nasıl» seci ve muvazene mi demek?"],
  ["Emre", "آفرین. «روی آن / بنای این»، «مصلحتی / خبثی». و در پایان: «مصلحت~آمیز / فتنه~انگیز».", "Âfarin. «Ruy-e ân / banâ-ye in», «maslahati / ḫobsi». Va dar pâyân: «maslahatâmiz / fetneangiz».", "Aferin. «Onun yönü / bunun temeli», «maslahat / kötülük». Sonunda da: «maslahat gözeten / fitne koparan»."],
  ["Kâve", "و چرا در جملهٔ دوم «بود» نیامده؟", "Va çerâ dar comle-ye dovvom «bud» nayâmade?", "Peki ikinci cümlede neden «bûd» gelmemiş?"],
  ["Emre", "به قرینهٔ جملهٔ اول حذف شده؛ سعدی تکرار بی~فایده را دوست ندارد.", "Be qarine-ye comle-ye avval hazf şode; Sa'di tekrâr-e bifâyede râ dust nadârad.", "İlk cümlenin karinesiyle düşmüş; Sa'dî gereksiz tekrarı sevmez."],
  ["Kâve", "مثل استاد کریمی که در امتحان هم تکرار را نمی~پسندد!", "Mesl-e ostâd Karimi ke dar emtehân ham tekrâr râ nemipasandad!", "Sınavda da tekrarı beğenmeyen Kerimî Hoca gibi!"],
  ["Emre", "(می~خندد) این نکته را در شرح نمی~نویسیم!", "(Mi-ḫandad) In nokte râ dar şarh nemi-nevisim!", "(Güler) Bu nükteyi şerhe yazmıyoruz!"]]}],
"esle": [
 ["emretti (eski)", "اشارت کرد"],
 ["çaresizlik, zaruret", "ضرورت"],
 ["kaçış", "گریز"],
 ["kötülük, habislik", "خبث"],
 ["af", "عفو"],
 ["ümitsiz (eski)", "نومید"]],
"okuma": {"baslik": "گلستان و سنت شرح", "baslikTr": "Gülistan ve Şerh Geleneği", "paragraflar": [
 ["سعدی گلستان را در سال ۶۵۶ هجری به نام اتابک ابوبکر پسر سعد زنگی نوشت؛ همان سالی که بغداد به دست مغولان افتاد. کتاب هشت باب دارد: سیرت پادشاهان، اخلاق درویشان، فضیلت قناعت، فواید خاموشی، عشق و جوانی، ضعف و پیری، تأثیر تربیت، و آداب صحبت. نثر آن آهنگین و مسجع است، اما سعدی آن را از تکلف نویسندگان پیش از خود سبک~تر کرد و میان نثر، بیت~های فارسی و عربی، آیه و حدیث و مثل آورد.",
  "Sa'dî Gülistan'ı 656 yılında Atabek Ebû Bekir b. Sa'd-i Zengî adına yazdı; Bağdat'ın Moğolların eline düştüğü yıl. Kitap sekiz bâbdır: padişahların sîreti, dervişlerin ahlakı, kanaatin fazileti, susmanın faydaları, aşk ve gençlik, zaaf ve ihtiyarlık, terbiyenin etkisi ve sohbet âdâbı. Nesri ahenkli ve secilidir; ama Sa'dî onu kendisinden önceki yazarların zorlamasından arındırıp hafifletti ve nesrin arasına Farsça ve Arapça beyitler, âyet, hadis ve atasözü yerleştirdi."],
 ["چون گلستان قرن~ها کتاب درسی ادب بود، شرح و حاشیه~نویسی بر آن هم سنتی دراز دارد. شرح~هایی به فارسی و عربی بر آن نوشته شد و بارها به ترکی ترجمه شد؛ از جمله ترجمه~های سیف سرایی، شمعی و سودی بوسنوی. شارح کهن، معمولاً جمله به جمله پیش می~رفت: اول لغت را معنا می~کرد، سپس ترکیب و دستور جمله را باز می~کرد، بعد معنای کلی را می~گفت و در پایان، نکته~های بلاغی را نشان می~داد. این روش هنوز هم بهترین راه برای خواندن دقیق متن کهن است.",
  "Gülistan yüzyıllarca edebiyatın ders kitabı olduğu için ona şerh ve haşiye yazma geleneği de uzundur. Ona Farsça ve Arapça şerhler yazıldı ve defalarca Türkçeye çevrildi; Seyf-i Sarâyî, Şem'î ve Sûdî Bosnevî'nin tercümeleri bunlar arasındadır. Eski şârih genellikle cümle cümle ilerlerdi: Önce kelimeyi açıklar, sonra cümlenin terkibini ve dilbilgisini çözer, ardından genel anlamı söyler ve sonunda belâgat nüktelerini gösterirdi. Bu yöntem bugün de eski bir metni titizlikle okumanın en iyi yoludur."],
 ["بیایید این روش را روی پایان حکایت اول آزمایش کنیم: «دروغی مصلحت~آمیز به که راستی فتنه~انگیز». در لغت، «به» یعنی «بهتر». در ترکیب، فعل «است» حذف شده و «که» حرف مقایسه است. در معنا، سعدی می~گوید سخنی که برای نجات جان گفته شود، از راستی~ای که فقط آتش فتنه را تیز کند، بهتر است. و در نکته، «مصلحت~آمیز» و «فتنه~انگیز» با هم موازنه و سجع دارند. اما شارح امین، حکم این جمله را از موقعیت حکایت جدا نمی~کند و آن را قاعده~ای کلی برای همهٔ زندگی نمی~سازد. شرح خوب، خواننده را به متن نزدیک~تر می~کند، نه اینکه صدای شارح را جای صدای نویسنده بنشاند.",
  "Bu yöntemi ilk hikâyenin sonunda deneyelim: «Maslahata dayalı bir yalan, fitne koparan bir doğrudan iyidir.» Kelime olarak «beh», «daha iyi» demektir. Terkip olarak «est» fiili düşmüştür ve «ke» kıyas edatıdır. Anlam olarak Sa'dî, bir canı kurtarmak için söylenen sözün yalnızca fitne ateşini harlayan bir doğrudan iyi olduğunu söyler. Nükte olarak «maslahat-âmîz» ve «fitne-engîz» birbiriyle muvazene ve seci oluşturur. Ama emin bir şârih bu cümlenin hükmünü hikâyenin durumundan koparmaz ve onu bütün hayat için genel bir kural hâline getirmez. İyi şerh okuru metne yaklaştırır; şârihin sesini yazarın sesinin yerine koymaz."]],
 "sorular": [
  {"s": "گلستان در چه سالی نوشته شد؟", "tr": "Gülistan hangi yılda yazıldı?", "c": ["۶۵۶ هجری", "۴۷۵ هجری", "۸۰۰ هجری"], "d": 0},
  {"s": "باب چهارم گلستان دربارهٔ چیست؟", "tr": "Gülistan'ın dördüncü bâbı ne hakkındadır?", "c": ["فواید خاموشی", "عشق و جوانی", "سیرت پادشاهان"], "d": 0},
  {"s": "شارح کهن معمولاً از کجا شروع می~کرد؟", "tr": "Eski şârih genellikle nereden başlardı?", "c": ["از معنای لغت", "از نتیجه~گیری", "از زندگی~نامهٔ نویسنده"], "d": 0},
  {"s": "در «دروغی مصلحت~آمیز به که …» کدام فعل حذف شده؟", "tr": "«… beh ke …» cümlesinde hangi fiil düşmüştür?", "c": ["است", "بود", "کرد"], "d": 0},
  {"s": "شارح امین با حکم این جمله چه نمی~کند؟", "tr": "Emin şârih bu cümlenin hükmüyle ne yapmaz?", "c": ["آن را قاعده~ای کلی برای همهٔ زندگی نمی~سازد", "آن را معنا نمی~کند", "آن را نمی~خواند"], "d": 0}]},
"kur": [
 {"tr": "Bir padişahın bir esirin öldürülmesini emrettiğini işittim.", "parca": ["پادشاهی را", "شنیدم", "به کشتن اسیری", "اشارت کرد."], "sahte": ["عفو", "گفتم"]},
 {"tr": "Maslahata dayalı bir yalan, fitne koparan bir doğrudan iyidir.", "parca": ["دروغی", "مصلحت~آمیز", "به که", "راستی فتنه~انگیز."], "sahte": ["بد که", "راستی مصلحت~آمیز."]},
 {"tr": "«Zîn», «ez în»in kısaltmasıdır.", "parca": ["«زین»", "مخفف", "«از این»", "است."], "sahte": ["مخالف", "«از آن»"]},
 {"tr": "Güçlüyken affetmek büyüklüğün işaretidir.", "parca": ["عفو", "در قدرت،", "نشانهٔ بزرگی", "است."], "sahte": ["در ضعف،", "خبث"]}],
"kelimeler": [
 {"k": "خبث", "ok": "ḫobs", "t": "isim", "tr": "habislik, kötülük, kötü niyet", "tanim": "پلیدی و بدجنسی؛ نیت بد.", "tanimTr": "Kötülük ve hainlik; kötü niyet.", "ornek": "از خبث نیتش همه آگاه بودند.", "ornekOk": "Az ḫobs-e niyyataş hame âgâh budand.", "ornekTr": "Niyetinin kötülüğünden herkes haberdardı.", "bicim": ["خبث", "خبثی"]},
 {"k": "ضرورت", "ok": "zarurat", "t": "isim", "tr": "zaruret, zorunluluk", "tanim": "حالت ناچاری؛ چیزی که از آن گزیری نیست.", "tanimTr": "Çaresizlik hâli; kaçınılmaz olan şey.", "ornek": "در صورت ضرورت با من تماس بگیرید.", "ornekOk": "Dar surat-e zarurat bâ man tamâs begirid.", "ornekTr": "Zorunlu bir durumda benimle iletişime geçin."},
 {"k": "گریز", "ok": "goriz", "t": "isim", "tr": "kaçış", "tanim": "فرار؛ راه نجات.", "tanimTr": "Kaçma; kurtuluş yolu.", "ornek": "از سرنوشت گریزی نیست.", "ornekOk": "Az sarneveşt gorizi nist.", "ornekTr": "Kaderden kaçış yok.", "bicim": ["گریز", "گریزی"]},
 {"k": "پسندیده", "ok": "pasandide", "t": "sıfat", "tr": "beğenilen, makbul", "tanim": "مورد پسند؛ خوب و درست در نظر مردم.", "tanimTr": "Beğenilen; insanların gözünde iyi ve doğru.", "ornek": "فروتنی صفتی پسندیده است.", "ornekOk": "Forutani sefati pasandide ast.", "ornekTr": "Alçakgönüllülük makbul bir sıfattır.", "bicim": ["پسندیده", "پسندیده~تر"]},
 {"k": "عفو", "ok": "afv", "t": "isim", "tr": "af, bağışlama", "tanim": "گذشتن از گناه یا خطای کسی.", "tanimTr": "Birinin günahından ya da hatasından vazgeçme.", "ornek": "پادشاه عفو عمومی اعلام کرد.", "ornekOk": "Pâdeşâh afv-e omumi e'lâm kard.", "ornekTr": "Padişah genel af ilan etti."},
 {"k": "لغت", "ok": "loqat", "t": "isim", "tr": "kelime; sözlük", "tanim": "واژه؛ همچنین کتاب واژه~ها و معنای آن~ها.", "tanimTr": "Kelime; ayrıca kelimeleri ve anlamlarını veren kitap.", "ornek": "معنای این لغت را در فرهنگ پیدا کن.", "ornekOk": "Ma'nâ-ye in loqat râ dar farhang peydâ kon.", "ornekTr": "Bu kelimenin anlamını sözlükte bul."},
 {"k": "راستی", "ok": "râsti", "t": "isim", "tr": "doğruluk; gerçekten (zarf)", "tanim": "درستی و صداقت؛ همچنین به معنای «راستش، به~راستی».", "tanimTr": "Doğruluk ve dürüstlük; ayrıca «doğrusu, gerçekten» anlamında.", "ornek": "راستی، دیروز کجا بودی؟", "ornekOk": "Râsti, diruz kocâ budi?", "ornekTr": "Sahi, dün neredeydin?", "bicim": ["راستی", "راستی~ای"]},
 {"k": "فرومایه", "ok": "forumâye", "t": "sıfat", "tr": "alçak, soysuz", "tanim": "پست و بی~ارزش در رفتار و منش.", "tanimTr": "Davranış ve karakterde aşağılık.", "ornek": "فرومایه از رنج ضعیفان شاد می~شود.", "ornekOk": "Forumâye az ranj-e za'ifân şâd mişavad.", "ornekTr": "Alçak, zayıfların acısına sevinir."},
 {"k": "موازنه", "ok": "movâzene", "t": "isim", "tr": "denge; (belâgat) muvazene", "tanim": "برابر بودن دو چیز؛ در بلاغت، آوردن کلمه~های هم~وزن در دو جملهٔ قرینه.", "tanimTr": "İki şeyin denk olması; belâgatte iki karşılıklı cümlede denk vezinli kelimeler getirme.", "ornek": "موازنهٔ قدرت در منطقه به هم خورد.", "ornekOk": "Movâzene-ye qodrat dar mantaqe be ham ḫord.", "ornekTr": "Bölgedeki güç dengesi bozuldu.", "bicim": ["موازنه", "موازنهٔ"]},
 {"k": "حاشیه~نویسی", "ok": "hâşiyenevisi", "t": "isim", "tr": "haşiye yazma", "tanim": "نوشتن توضیح و یادداشت در کنار متن یک کتاب.", "tanimTr": "Bir kitabın metninin kenarına açıklama ve not yazma.", "ornek": "پدربزرگم عادت به حاشیه~نویسی در کتاب~هایش داشت.", "ornekOk": "Pedarbozorgam âdat be hâşiyenevisi dar ketâbhâyaş dâşt.", "ornekTr": "Dedemin kitaplarına haşiye yazma alışkanlığı vardı."},
 {"k": "تفسیر", "ok": "tafsir", "t": "isim", "tr": "tefsir; yorum", "tanim": "روشن کردن معنای متن، به~ویژه قرآن؛ همچنین برداشت و تعبیر.", "tanimTr": "Bir metnin, özellikle Kur'an'ın anlamını açma; ayrıca yorum.", "ornek": "هر کس تفسیر خودش را از این حادثه دارد.", "ornekOk": "Har kas tafsir-e ḫodaş râ az in hâdese dârad.", "ornekTr": "Herkesin bu olaya dair kendi yorumu var."},
 {"k": "مصلحت~آمیز", "ok": "maslahatâmiz", "t": "sıfat", "tr": "maslahat gözeten, iyiliğe yönelik", "tanim": "آمیخته با مصلحت؛ گفته~شده یا کرده~شده برای خیر و صلاح.", "tanimTr": "Maslahatla karışık; hayır ve iyilik için söylenmiş ya da yapılmış.", "ornek": "سکوت او مصلحت~آمیز بود.", "ornekOk": "Sokut-e u maslahatâmiz bud.", "ornekTr": "Onun sessizliği maslahat gereğiydi."},
 {"k": "فتنه~انگیز", "ok": "fetneangiz", "t": "sıfat", "tr": "fitne koparan, kışkırtıcı", "tanim": "آنچه آشوب و دشمنی میان مردم برمی~انگیزد.", "tanimTr": "İnsanlar arasında karışıklık ve düşmanlık uyandıran.", "ornek": "انتشار این شایعهٔ فتنه~انگیز را متوقف کنید.", "ornekOk": "Enteşâr-e in şâye'e-ye fetneangiz râ motevaqqef konid.", "ornekTr": "Bu kışkırtıcı söylentinin yayılmasını durdurun."},
 {"k": "شمشیر", "ok": "şamşir", "t": "isim", "tr": "kılıç", "tanim": "سلاح فلزی بلند و تیز برای جنگ.", "tanimTr": "Savaş için uzun ve keskin metal silah.", "ornek": "شمشیر قدیمی را در موزه دیدیم.", "ornekOk": "Şamşir-e qadimi râ dar muze didim.", "ornekTr": "Eski kılıcı müzede gördük."},
 {"k": "اشارت", "ok": "eşârat", "t": "isim", "tr": "işaret; (eski) emir, buyruk", "tanim": "شکل کهن «اشاره»؛ در متن~های کهن گاهی به معنای فرمان.", "tanimTr": "«İşâre»nin eski biçimi; eski metinlerde bazen emir anlamında.", "ornek": "به اشارت امیر، در را گشودند.", "ornekOk": "Be eşârat-e amir, dar râ goşudand.", "ornekTr": "Emîrin emriyle kapıyı açtılar."},
 {"k": "نومید", "ok": "nowmid", "t": "sıfat", "tr": "ümitsiz (edebî)", "tanim": "ناامید؛ شکل ادبی و کهن.", "tanimTr": "Ümitsiz; edebî ve eski biçim.", "ornek": "هرگز از رحمت خدا نومید مشو.", "ornekOk": "Hargez az rahmat-e Ḫodâ nowmid maşow.", "ornekTr": "Allah'ın rahmetinden asla ümit kesme."},
 {"k": "ملک", "ok": "malek", "t": "isim", "tr": "melik, padişah", "tanim": "پادشاه؛ فرمانروا.", "tanimTr": "Padişah; hükümdar.", "ornek": "ملک فرمان داد که زندانیان را آزاد کنند.", "ornekOk": "Malek farmân dâd ke zendâniyân râ âzâd konand.", "ornekTr": "Melik mahpusların serbest bırakılmasını emretti."},
 {"k": "بدخواه", "ok": "badḫâh", "t": "sıfat/isim", "tr": "kötü niyetli, bedhah", "tanim": "کسی که بدی دیگران را می~خواهد.", "tanimTr": "Başkalarının kötülüğünü isteyen kişi.", "ornek": "سخن بدخواهان را باور نکن.", "ornekOk": "Soḫan-e badḫâhân râ bâvar nakon.", "ornekTr": "Kötü niyetlilerin sözüne inanma.", "bicim": ["بدخواه", "بدخواهی", "بدخواهان"]},
 {"k": "ضمیر", "ok": "zamir", "t": "isim", "tr": "zamir; vicdan, iç", "tanim": "در دستور، کلمه~ای که جای اسم می~نشیند؛ همچنین درون و دل آدمی.", "tanimTr": "Dilbilgisinde ismin yerini tutan kelime; ayrıca insanın içi ve gönlü.", "ornek": "ضمیر «او» در این جمله به کیست؟", "ornekOk": "Zamir-e «u» dar in comle be kist?", "ornekTr": "Bu cümlede «o» zamiri kime dönüyor?", "bicim": ["ضمیر", "ضمیرِ"]},
 {"k": "ناگزیر", "ok": "nâgozir", "t": "sıfat/zarf", "tr": "kaçınılmaz; çaresiz", "tanim": "بدون راه دیگر؛ چیزی که از آن نمی~توان گریخت.", "tanimTr": "Başka yolu olmayan; kaçınılamayan.", "ornek": "ناگزیر شدیم شب را در راه بمانیم.", "ornekOk": "Nâgozir şodim şab râ dar râh bemânim.", "ornekTr": "Geceyi yolda geçirmek zorunda kaldık.", "bicim": ["ناگزیر", "ناگزیری"]}],
"hikaye": {"baslik": "نخستین درس شرح", "baslikTr": "İlk Şerh Dersi", "paragraflar": [
 ["استاد کریمی از امره خواست یک جلسه به جای او با دانشجویان کارشناسی گلستان بخواند. امره شب پیش تا دیروقت بیدار ماند و حکایت اول باب اول را جمله به جمله شرح کرد. روی کاغذی چهار کلمه نوشت و به دیوار چسباند: لغت، ترکیب، معنا، نکته. با خود گفت: «اگر این چهار پله را درست بروم، از هیچ جملهٔ سختی نمی~ترسم.»",
  "Kerimî Hoca, Emre'den bir derste kendi yerine lisans öğrencileriyle Gülistan okumasını istedi. Emre önceki gece geç saate kadar uyanık kaldı ve birinci bâbın ilk hikâyesini cümle cümle şerh etti. Bir kâğıda dört kelime yazıp duvara yapıştırdı: kelime, terkip, anlam, nükte. Kendi kendine şöyle dedi: «Bu dört basamağı doğru çıkarsam hiçbir zor cümleden korkmam.»"],
 ["سر کلاس، کاوه جملهٔ اول را خواند: «پادشاهی را شنیدم به کشتن اسیری اشارت کرد.» و پرسید آیا پادشاه فقط با دست اشاره کرد. امره توضیح داد که اشارت اینجا یعنی فرمان؛ پادشاه لازم نیست حرف بزند. بعد گفت که «را» در «پادشاهی را شنیدم» معنای «دربارهٔ» دارد. دانشجوها تعجب کردند؛ فکر می~کردند «را» همیشه نشانهٔ مفعول است. امره افزود که در متن کهن باید حتی به یک ضمیر یا یک حرف کوچک هم دقت کرد.",
  "Derste Kâve ilk cümleyi okudu ve padişahın sadece eliyle mi işaret ettiğini sordu. Emre, işaretin burada emir anlamına geldiğini, padişahın konuşmasına gerek olmadığını açıkladı. Sonra «pâdeşâhî râ şenîdem»deki «râ»nın «hakkında» anlamı taşıdığını söyledi. Öğrenciler şaşırdı; «râ»nın her zaman nesne işareti olduğunu sanıyorlardı. Emre eski metinde bir zamire ya da küçük bir edata bile dikkat etmek gerektiğini ekledi."],
 ["سپس به بیت رسیدند: «وقت ضرورت چو نماند گریز / دست بگیرد سر شمشیر تیز». امره گفت: «اسیر نومید شده بود. وقتی آدم ناگزیر است، حتی تیغهٔ شمشیر را با دست می~گیرد.» و افزود که «چو» همان «چون» است، به معنای «وقتی که». کاوه گفت: «پس دشنام دادن او از ناامیدی بود؛ او آدمی فرومایه نبود.» امره سر تکان داد: «این همان نکته~ای است که شارح باید ببیند.»",
  "Sonra beyte geldiler. Emre dedi ki: «Esir ümitsizleşmişti. İnsan çaresiz kalınca kılıcın ağzını bile eliyle tutar.» «Ço»nun «çon» ile aynı olduğunu, «-dığında» anlamına geldiğini ekledi. Kâve dedi ki: «Demek onun sövmesi ümitsizliktendi; o alçak bir adam değildi.» Emre başını salladı: «İşte şârihin görmesi gereken nükte bu.»"],
 ["بعد نوبت وزیر نیکخواه شد که به پادشاه گفت اسیر این آیه را می~خواند: «و الکاظمین الغیظ و العافین عن الناس». امره روی تخته نوشت: «آل عمران، آیهٔ ۱۳۴». توضیح داد که سعدی با آوردن آیه، سخن وزیر را محکم~تر می~کند؛ و ملک، که از دشنام بی~خبر است، عفو می~کند. اما وزیر دیگری، که با وزیر اول رقابت داشت، حقیقت را گفت: اسیر دشنام داده بود.",
  "Sonra sıra, padişaha esirin şu âyeti okuduğunu söyleyen iyiliksever vezire geldi. Emre tahtaya «Âl-i İmrân, 134. âyet» yazdı. Sa'dî'nin âyeti getirerek vezirin sözünü güçlendirdiğini açıkladı; sövgüden habersiz padişah da affeder. Ama birinci vezirle rekabet eden başka bir vezir gerçeği söyledi: Esir sövmüştü."],
 ["امره جملهٔ پادشاه را با صدای بلند خواند: «آن دروغ وی پسندیده~تر آمد مرا زین راست که تو گفتی، که روی آن در مصلحتی بود و بنای این بر خبثی». سپس آن را پله به پله شرح کرد: «زین» یعنی «از این»؛ «خبث» یعنی بدخواهی؛ در جملهٔ دوم «بود» به قرینه حذف شده؛ و «روی آن» با «بنای این»، و «مصلحتی» با «خبثی» موازنه دارند. دانشجوها برای اولین بار دیدند که یک جملهٔ کوتاه چقدر لایه دارد.",
  "Emre padişahın cümlesini yüksek sesle okudu. Sonra onu basamak basamak şerh etti: «zîn», «ez în» demektir; «hubs» kötü niyet demektir; ikinci cümlede «bûd» karineyle düşmüştür; «rûy-i ân» ile «binâ-yi în», «maslahatî» ile «hubsî» muvazene oluşturur. Öğrenciler ilk kez kısa bir cümlenin ne kadar katmanlı olduğunu gördü."],
 ["کاوه دستش را بالا برد: «یعنی سعدی می~گوید دروغ رواست؟» کلاس ساکت شد. امره کمی فکر کرد و گفت: «ما شارحیم، نه مفتی. سعدی دربارهٔ یک موقعیت خاص حکم می~کند: جان یک انسان در خطر است و راستی وزیر دوم فقط برای خبث است. حکم کلی را باید از کتاب~های فقه و اخلاق پرسید. وظیفهٔ ما این است که بفهمیم متن چه می~گوید و چگونه، و چیزی بر آن نیفزاییم.»",
  "Kâve elini kaldırdı: «Yani Sa'dî yalan caiz mi diyor?» Sınıf sustu. Emre biraz düşündü ve dedi ki: «Biz şârihiz, müftü değiliz. Sa'dî belirli bir durum hakkında hüküm veriyor: Bir insanın canı tehlikede ve ikinci vezirin doğruluğu yalnızca kötü niyet için. Genel hükmü fıkıh ve ahlak kitaplarına sormak gerekir. Bizim görevimiz metnin ne dediğini ve nasıl dediğini anlamak, ona bir şey eklememek.»"],
 ["در پایان، امره جملهٔ آخر حکایت را روی تخته نوشت: «دروغی مصلحت~آمیز به که راستی فتنه~انگیز» و از دانشجوها خواست خودشان آن را شرح کنند. کاوه گفت: «لغت: به یعنی بهتر. ترکیب: است حذف شده و که حرف مقایسه است. معنا: سخن نجات~بخش از راستی آشوب~ساز بهتر است. نکته: مصلحت~آمیز و فتنه~انگیز سجع دارند.» امره لبخند زد: «شما الان شارح شدید.»",
  "Sonunda Emre hikâyenin son cümlesini tahtaya yazdı ve öğrencilerden onu kendilerinin şerh etmesini istedi. Kâve dedi ki: «Kelime: beh, daha iyi demek. Terkip: est düşmüş ve ke kıyas edatı. Anlam: Kurtarıcı söz, karışıklık çıkaran doğrudan iyidir. Nükte: maslahat-âmîz ile fitne-engîz secilidir.» Emre gülümsedi: «Şimdi şârih oldunuz.»"],
 ["فردای آن روز، استاد کریمی پرسید جلسه چطور گذشت. امره گفت: «بیشتر از آنکه درس بدهم، درس گرفتم. فهمیدم شرح فقط معنا کردن لغت نیست؛ امانت است. شارح باید آنچه را در متن هست بگوید و آنچه را نیست، به متن نبندد.» استاد گفت: «شارحان قدیم گلستان، از سرزمین~های مختلف، همین را می~دانستند؛ چه در حاشیه~نویسی بر کتاب، چه در تفسیر یک بیت. برای همین هنوز کتاب~هایشان را می~خوانیم.»",
  "Ertesi gün Kerimî Hoca dersin nasıl geçtiğini sordu. Emre dedi ki: «Ders vermekten çok ders aldım. Şerhin sadece kelime açıklamak olmadığını, emanet olduğunu anladım. Şârih metinde olanı söylemeli, olmayanı metne bağlamamalı.» Hoca dedi ki: «Farklı diyarlardan Gülistan'ın eski şârihleri de bunu bilirdi; ister kitaba haşiye yazarken ister bir beyti yorumlarken. Bu yüzden kitaplarını hâlâ okuyoruz.»"]],
 "sorular": [
  {"s": "امره روی کاغذ کدام چهار کلمه را نوشت؟", "tr": "Emre kâğıda hangi dört kelimeyi yazdı?", "c": ["لغت، ترکیب، معنا، نکته", "شعر، نثر، سجع، وزن", "باب، حکایت، بیت، آیه"], "d": 0},
  {"s": "«اشارت کرد» در جملهٔ اول یعنی چه؟", "tr": "İlk cümlede «işaret etti» ne demek?", "c": ["فرمان داد", "با انگشت نشان داد", "خندید"], "d": 0},
  {"s": "به گفتهٔ کاوه، دشنام اسیر از چه بود؟", "tr": "Kâve'ye göre esirin sövmesi neydendi?", "c": ["از ناامیدی", "از فرومایگی", "از شادی"], "d": 0},
  {"s": "آیه~ای که وزیر نیکخواه آورد از کدام سوره است؟", "tr": "İyiliksever vezirin getirdiği âyet hangi suredendir?", "c": ["آل عمران", "بقره", "یوسف"], "d": 0},
  {"s": "در «بنای این بر خبثی»، چه چیزی حذف شده؟", "tr": "«Binâ-yi în ber hubsî»de ne düşmüştür?", "c": ["فعل «بود»", "اسم «پادشاه»", "حرف «را»"], "d": 0},
  {"s": "امره به پرسش «دروغ رواست؟» چه پاسخ داد؟", "tr": "Emre «Yalan caiz mi?» sorusuna ne cevap verdi?", "c": ["ما شارحیم نه مفتی؛ حکم کلی را از کتاب فقه بپرسید", "بله، همیشه", "نه، سعدی اشتباه کرده"], "d": 0},
  {"s": "امره از این جلسه چه آموخت؟", "tr": "Emre bu dersten ne öğrendi?", "c": ["شرح، امانت است", "شرح فقط ترجمه است", "دانشجوها چیزی نمی~فهمند"], "d": 0}],
 "ozet": {"tr": "Emre lisans öğrencilerine Gülistan'ın ilk hikâyesini kelime, terkip, anlam ve nükte basamaklarıyla şerh etti; Âl-i İmrân 134'e iktibası, karineyle fiil eksiltmesini ve muvazeneyi gösterdi; «Yalan caiz mi?» sorusuna şârihin müftü olmadığını söyleyerek cevap verdi.", "parca": ["امره حکایت اول گلستان را", "با چهار پلهٔ لغت و ترکیب و معنا و نکته شرح کرد،", "حذف به قرینه و موازنه را نشان داد", "و در پاسخ کاوه گفت", "که شارح، مفتی نیست."], "sahte": ["امره گفت دروغ همیشه رواست", "کلاس را تعطیل کرد"]}}
}

if __name__ == "__main__":
    yaz(U)
