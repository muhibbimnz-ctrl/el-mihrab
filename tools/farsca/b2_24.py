# B2 Ünite 24 — Meşhed ve Tûs (B2 tekrarı: karşıtlık, geçmişte gerçek dışı koşul, edilgen ve aktarma, kırık çoğul, izafe zinciri, neden-sonuç, kinaye)
# Kaynak kontrolü:
#  - İmam Ali er-Rıza 818'de (h. 203) Tûs yakınındaki Senâbâd'da vefat etti; Hârûnürreşîd'in (ö. 809) kabrinin yanına defnedildi; "Meşhed" adı
#    buradan gelir (Britannica "History of Mashhad"; Encyclopedia.com "Mashhad"; Wikipedia "Imam Reza shrine"). Me'mûn onu veliaht ilan etmişti (sacredsites; genel tarih).
#    Vefatının sebebi hakkında farklı rivayetler var (İbn Hibbân zehirlendiğini yazar); metinde hüküm verilmedi.
#  - İbn Hibbân, es-Sikât 8/456 (no. 14411): «من سادات أهل البيت وعقلائهم وجلة الهاشميين ونبلائهم»; kabrin Senâbâd'da, Reşîd'in kabrinin yanında ziyaret edildiğini yazar.
#  - Gevherşad Camii 1418'de Şâhruh'un eşi Gevherşad tarafından yaptırıldı (Wikipedia "Imam Reza shrine", Encyclopedia.com).
#  - Firdevsî kendi bahçesine defnedildi; bir yerel âlim mezarlığa defnini engellemişti (Wikipedia "Ferdowsi", visitiran.ir). Bugünkü türbe 1928–1934'te
#    bin yıl kutlaması için yapıldı, 1969'da yeniden düzenlendi (Encyclopaedia Iranica "Ferdowsi iii" ve "Ferdowsi mausoleum"). Bahçede Firdevsî heykeli ve
#    Şehnâme sahnelerinin kabartmaları var (caroun.com). Hâruniye kubbesinin Gazâlî'ye nispeti tartışmalıdır (Wikipedia "Tus, Iran").
#  - «توانا بود هر که دانا بود» b2-21'de ganjoor'dan doğrulandı. Yolculuk ve kişiler kurgudur.
# Çalıştır: python3 tools/farsca/b2_24.py  →  data/farsca-ders/b2-24.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "b2-24",
"giris": {"baslik": "B2'nin Son Durağı", "cumleler": [
 ["امره و علی با کاروانی از دانشجویان به مشهد رفتند.", "Emre va Ali bâ kârvâni az dâneşcuyân be Maşhad raftand.", "Emre ile Ali bir öğrenci kafilesiyle Meşhed'e gittiler."],
 ["مشهد در کنار شهر کهن توس بنا شده است.", "Maşhad dar kenâr-e şahr-e kohan-e Tus banâ şode ast.", "Meşhed kadim Tûs şehrinin yanında kurulmuştur."],
 ["امام علی بن موسی الرضا در سال ۸۱۸ میلادی در سناباد درگذشت و همان~جا دفن شد.", "Emâm Ali ebn-e Musa'r-Rezâ dar sâl-e 818 milâdi dar Sanâbâd dargozaşt va hamâncâ dafn şod.", "İmam Ali b. Musa er-Rıza 818'de Senâbâd'da vefat etti ve oraya defnedildi."],
 ["نام «مشهد» از همین مزار گرفته شده است.", "Nâm-e «Maşhad» az hamin mazâr gerefte şode ast.", "«Meşhed» adı bu kabirden alınmıştır."],
 ["در توس، آرامگاه فردوسی هم دیدنی است.", "Dar Tus, ârâmgâh-e Ferdowsi ham didani ast.", "Tûs'ta Firdevsî'nin türbesi de görülmeye değer."],
 ["این سفر، مروری بر همهٔ درس~های B2 است.", "In safar, morur-i bar hame-ye darshâ-ye B2 ast.", "Bu yolculuk, bütün B2 derslerinin bir tekrarıdır."]]},
"gramer": {
 "baslik": "B2 Tekrarı: Bir Yolculukta Bütün Yapılar",
 "aciklama": "Bu ünitede yeni bir kural yok; B2 boyunca öğrendiğiniz yapılar hikâyede bir arada kullanılıyor. Okurken her cümlede hangi yapının geçtiğini bulun.<br><br><b>1. Karşıtlık (B2-01):</b> <span class='fa'>با اینکه خسته بودیم، به زیارت رفتیم.</span><br><b>2. «نه تنها … بلکه» (B2-02):</b> <span class='fa'>نه تنها حرم، بلکه توس را هم دیدیم.</span><br><b>3. Geçmişte gerçek dışı koşul (B2-03):</b> <span class='fa'>اگر زودتر رفته بودیم، صحن خلوت~تر بود.</span><br><b>4. Edilgen ve haber dili (B2-07):</b> <span class='fa'>آرامگاه در سال ۱۹۳۴ ساخته شد.</span><br><b>5. Aktarma fiilleri (B2-08):</b> <span class='fa'>راهنما افزود که …</span>، <span class='fa'>تأکید کرد که …</span><br><b>6. Kırık çoğul (B2-10):</b> <span class='fa'>زائران، علما، آثار، اماکن</span><br><b>7. Uzun izafe zinciri (B2-12):</b> <span class='fa'>کاشی~های فیروزه~ای گلدستهٔ مسجد گوهرشاد</span><br><b>8. Neden-sonuç (B2-18):</b> <span class='fa'>همین مزار باعث شد که روستای کوچک به شهری بزرگ تبدیل شود.</span><br><b>9. Destan dili (B2-21):</b> <span class='fa'>توانا بود هر که دانا بود</span><br><b>10. Kinaye (B2-23):</b> <span class='fa'>سنگ روی یخ شدم</span> (rezil oldum), <span class='fa'>دست~و~دل~باز</span> (cömert).",
 "tablolar": [
  {"baslik": "Hikâyedeki cümle → B2 yapısı", "satirlar": [
   ["Cümle", "Yapı", "Ünite"],
   ["با اینکه شب بود، صحن پر از زائر بود.", "karşıtlık", "B2-01"],
   ["اگر ابن حبان این را ننوشته بود، نمی~دانستیم.", "geçmişte gerçek dışı koşul", "B2-03"],
   ["مسجد به دستور گوهرشاد ساخته شد.", "edilgen", "B2-07"],
   ["راهنما توضیح داد که …", "aktarma", "B2-08"],
   ["علما، آثار، اماکن", "kırık çoğul", "B2-10"],
   ["همین امر موجب شد که …", "neden-sonuç", "B2-18"]],
   "renk": ["", "o", ""]},
  {"baslik": "Meşhed ve Tûs: tarih çizelgesi", "satirlar": [
   ["Yıl", "Olay", "Farsça"],
   ["809", "Hârûnürreşîd Senâbâd'da defnedildi", "دفن هارون الرشید در سناباد"],
   ["818", "İmam Rıza'nın vefatı ve defni", "درگذشت و دفن امام رضا"],
   ["1418", "Gevherşad Camii", "مسجد گوهرشاد"],
   ["1928–1934", "Firdevsî türbesi (bin yıl kutlaması)", "آرامگاه فردوسی، جشن هزاره"],
   ["1969", "Türbe yeniden düzenlendi", "بازسازی آرامگاه"]],
   "renk": ["o", "", ""]}],
 "kartBaslik": "Meşhed sözlüğü (dokun, dinle)",
 "kartlar": [
  ["صحن", "avlu (türbe avlusu)", "صحن"],
  ["رواق", "revak, örtülü dehliz", "رواق"],
  ["ضریح", "türbe şebekesi, kafes", "ضریح"],
  ["گلدسته", "minare", "گلدسته"],
  ["بارگاه", "türbe, dergâh", "بارگاه"],
  ["نبات", "nabat şekeri", "نبات"],
  ["هزاره", "bininci yıl", "هزاره"]],
 "notlar": [
  "<b>Kelime ailesi:</b> <span class='fa'>مَشهد</span> «şahit olunan yer, şehit yeri» anlamındaki Arapça <span class='fa'>شهد</span> kökündendir; <span class='fa'>شهادت، شهید، شاهد، مشاهده</span> aynı ailedendir. Türkçedeki «meşhed», «müşahede» de buradandır.",
  "<b>Ehl-i sünnet kaynaklarında:</b> İbn Hibbân, <i>es-Sikât</i> (8/456) adlı eserinde Ali er-Rıza'yı <span class='fa'>من سادات أهل البيت وعقلائهم</span> (Ehl-i beytin efendilerinden ve akıllılarından) diye anar ve kabrinin Reşîd'in kabrinin yanında olduğunu yazar.",
  "<b>Dikkat:</b> İmam Rıza'nın vefat sebebi hakkında kaynaklarda farklı rivayetler vardır; ünitede bu konuda hüküm verilmemiştir."],
 "ornekler": [
  ["با اینکه هوا سرد بود، صحن حرم پر از زائر بود.", "Bâ inke havâ sard bud, sahn-e haram por az zâ'er bud.", "Hava soğuk olmasına rağmen türbe avlusu ziyaretçiyle doluydu."],
  ["اگر زودتر حرکت کرده بودیم، به نماز صبح می~رسیدیم.", "Agar zudtar harakat karde budim, be namâz-e sobh mirasidim.", "Daha erken yola çıksaydık sabah namazına yetişirdik."],
  ["مسجد گوهرشاد در سال ۱۴۱۸ به دستور همسر شاهرخ ساخته شد.", "Masced-e Gowharşâd dar sâl-e 1418 be dastur-e hamsar-e Şâhroḫ sâḫte şod.", "Gevherşad Camii 1418'de Şâhruh'un eşinin emriyle yapıldı."],
  ["راهنما تأکید کرد که عکاسی در رواق~ها ممنوع است.", "Râhnamâ ta'kid kard ke akkâsi dar ravâqhâ mamnu' ast.", "Rehber revaklarda fotoğraf çekmenin yasak olduğunu vurguladı."],
  ["مأمون او را ولیعهد خود کرده بود.", "Ma'mun u râ valiahd-e ḫod karde bud.", "Me'mûn onu kendi veliahdı yapmıştı."],
  ["فردوسی در باغ خودش دفن شد، نه در گورستان شهر.", "Ferdowsi dar bâq-e ḫodaş dafn şod, na dar gurestân-e şahr.", "Firdevsî şehir mezarlığına değil, kendi bahçesine defnedildi."],
  ["آرامگاه کنونی برای جشن هزارهٔ فردوسی ساخته شد.", "Ârâmgâh-e konuni barâ-ye caşn-e hezâre-ye Ferdowsi sâḫte şod.", "Bugünkü türbe Firdevsî'nin bininci yıl kutlaması için yapıldı."],
  ["بر دیوارهای آرامگاه، نقش~برجسته~هایی از داستان~های شاهنامه هست.", "Bar divârhâ-ye ârâmgâh, naqş-e barcastehâyi az dâstânhâ-ye Şâhnâme hast.", "Türbenin duvarlarında Şehnâme hikâyelerinden kabartmalar var."],
  ["مادر علی نذر کرده بود که در مشهد به نیازمندان غذا بدهد.", "Mâdar-e Ali nazr karde bud ke dar Maşhad be niyâzmandân qazâ bedahad.", "Ali'nin annesi Meşhed'de muhtaçlara yemek vermeyi adamıştı."],
  ["از مشهد برای خانواده~ام نبات و زعفران سوغاتی آوردم.", "Az Maşhad barâ-ye ḫânevâdeam nabât va za'farân sowqâti âvardam.", "Meşhed'den aileme hediye olarak nabat ve safran getirdim."]]},
"bosluk": [
 {"s": "___ اینکه خسته بودیم، به توس هم رفتیم.", "c": ["با", "اگر", "چون"], "d": 0, "tr": "Yorgun olmamıza rağmen Tûs'a da gittik."},
 {"s": "اگر زودتر رفته ___، صحن خلوت~تر بود.", "c": ["بودیم", "هستیم", "باشیم"], "d": 0, "tr": "Daha erken gitseydik avlu daha tenha olurdu."},
 {"s": "آرامگاه فردوسی در سال ۱۹۳۴ ساخته ___.", "c": ["شد", "کرد", "داشت"], "d": 0, "tr": "Firdevsî türbesi 1934'te yapıldı."},
 {"s": "امام رضا در کنار مزار هارون الرشید ___ شد.", "c": ["دفن", "زیارت", "نذر"], "d": 0, "tr": "İmam Rıza Hârûnürreşîd'in kabrinin yanına defnedildi."},
 {"s": "مأمون او را ___ خود کرده بود.", "c": ["ولیعهد", "خادم", "هم~سفر"], "d": 0, "tr": "Me'mûn onu veliahdı yapmıştı."},
 {"s": "در ___ حرم، کبوترها روی سنگ~ها راه می~رفتند.", "c": ["صحن", "ضریح", "نبات"], "d": 0, "tr": "Türbe avlusunda güvercinler taşların üzerinde yürüyordu."},
 {"s": "راهنما ___ که عکاسی ممنوع است.", "c": ["افزود", "افزوده", "افزاید"], "d": 0, "tr": "Rehber fotoğrafın yasak olduğunu ekledi."},
 {"s": "همین مزار ___ شد که روستا به شهری بزرگ تبدیل شود.", "c": ["باعث", "ناشی", "نتیجه"], "d": 0, "tr": "Bu kabir köyün büyük bir şehre dönüşmesine sebep oldu."}],
"secim": [
 {"c": ["با اینکه شب بود، صحن شلوغ بود.", "با اینکه شب بود، پس صحن شلوغ بود."], "d": 0, "neden": "Karşıtlıkta «پس» kullanılmaz."},
 {"c": ["اگر بلیت گرفته بودیم، جا می~ماندیم نه.", "اگر بلیت گرفته بودیم، جا نمی~ماندیم."], "d": 1, "neden": "Olumsuzluk fiile gelir."},
 {"c": ["این بنا در قرن پانزدهم ساخته شد.", "این بنا در قرن پانزدهم ساخت شد."], "d": 0, "neden": "Edilgen: geçmiş ortaç + شدن"},
 {"c": ["راهنما گفت که آرامگاه بازسازی شده است.", "راهنما گفت که آرامگاه بازسازی شده بود است."], "d": 0, "neden": "Aktarmada zaman kaymaz."},
 {"c": ["علمای توس", "عالم~های توس"], "d": 0, "neden": "Yazı dilinde kırık çoğul tercih edilir."},
 {"c": ["کاشی~های فیروزه~ای گلدستهٔ مسجد", "کاشی~های فیروزه~ای گلدسته مسجد"], "d": 0, "neden": "Zincirde her halkada izafe yazılır (ـهٔ)."},
 {"c": ["توانا بود هر که دانا بود.", "دانا بود هر که توانا بود."], "d": 0, "neden": "Firdevsî'nin mısraı: bilgi güç verir."},
 {"c": ["نذر کرد که به نیازمندان غذا بدهد.", "نذر کرد که به نیازمندان غذا داد."], "d": 0, "neden": "«که»den sonra gelecek niyet → دهد (ملتزم)"}],
"diyaloglar": [
 {"baslik": "Türbe Avlusunda (Emre ve Ali)", "durum": "Akşam vakti. Emre ile Ali, Gevherşad Camii'nin avlusunda oturmuş, gün boyunca gördüklerini konuşuyorlar.",
  "kisiler": {"Emre": 1, "Ali": 3}, "satirlar": [
  ["Emre", "علی، با اینکه شب است، صحن هنوز پر از زائر است.", "Ali, bâ inke şab ast, sahn hanuz por az zâ'er ast.", "Ali, gece olmasına rağmen avlu hâlâ ziyaretçiyle dolu."],
  ["Ali", "مشهد هیچ~وقت نمی~خوابد. هر سال میلیون~ها نفر به زیارت می~آیند.", "Maşhad hiçvaqt nemiḫâbad. Har sâl milyonhâ nafar be ziyârat miâyand.", "Meşhed hiç uyumaz. Her yıl milyonlarca kişi ziyarete gelir."],
  ["Emre", "این گلدسته~های فیروزه~ای مال مسجد گوهرشاد است، نه؟", "In goldastehâ-ye firuzei mâl-e masced-e Gowharşâd ast, na?", "Bu turkuaz minareler Gevherşad Camii'nin, değil mi?"],
  ["Ali", "بله. مسجد در سال ۱۴۱۸ به دستور گوهرشاد، همسر شاهرخ تیموری، ساخته شد.", "Bale. Masced dar sâl-e 1418 be dastur-e Gowharşâd, hamsar-e Şâhroḫ-e Teymuri, sâḫte şod.", "Evet. Cami 1418'de Timurlu Şâhruh'un eşi Gevherşad'ın emriyle yapıldı."],
  ["Emre", "پس این بارگاه از قرن نهم میلادی تا امروز بزرگ و بزرگ~تر شده است.", "Pas in bârgâh az qarn-e nohom-e milâdi tâ emruz bozorg va bozorgtar şode ast.", "Demek bu türbe dokuzuncu yüzyıldan bugüne büyüyüp durmuş."],
  ["Ali", "دقیقاً. همین مزار باعث شد که روستای کوچک سناباد به شهری بزرگ تبدیل شود.", "Daqiqan. Hamin mazâr bâ'es şod ke rustâ-ye kuçak-e Sanâbâd be şahri bozorg tabdil şavad.", "Aynen. Bu kabir küçük Senâbâd köyünün büyük bir şehre dönüşmesine sebep oldu."],
  ["Emre", "در کتاب «الثقات» ابن حبان خواندم که امام رضا را «از سادات اهل بیت و عقلای آنان» نامیده است.", "Dar ketâb-e «as-Seqât»-e Ebn-e Hebbân ḫândam ke Emâm Rezâ râ «az sâdât-e ahl-e beyt va oqalâ-ye ânân» nâmide ast.", "İbn Hibbân'ın «es-Sikât» kitabında İmam Rıza'yı «Ehl-i beytin efendilerinden ve akıllılarından» diye andığını okudum."],
  ["Ali", "جالب است! پس علمای اهل سنت هم از او با احترام یاد کرده~اند.", "Câleb ast! Pas olamâ-ye ahl-e sonnat ham az u bâ ehterâm yâd karde-and.", "İlginç! Demek Ehl-i sünnet âlimleri de onu saygıyla anmışlar."],
  ["Emre", "بله. ابن حبان نوشته که قبرش در کنار قبر هارون الرشید است.", "Bale. Ebn-e Hebbân neveşte ke qabraş dar kenâr-e qabr-e Hârun-ar-Raşid ast.", "Evet. İbn Hibbân kabrinin Hârûnürreşîd'in kabrinin yanında olduğunu yazmış."],
  ["Ali", "مادرم نذر کرده بود که اگر من درسم را تمام کنم، اینجا به نیازمندان غذا بدهد.", "Mâdaram nazr karde bud ke agar man darsam râ tamâm konam, incâ be niyâzmandân qazâ bedahad.", "Annem, okulumu bitirirsem burada muhtaçlara yemek dağıtmayı adamıştı."],
  ["Emre", "پس فردا صبح با هم غذا را پخش می~کنیم.", "Pas fardâ sobh bâ ham qazâ râ paḫş mikonim.", "O zaman yarın sabah yemeği birlikte dağıtırız."],
  ["Ali", "یکی از خادم~های حرم قول داده که کمکمان کند.", "Yeki az ḫâdemhâ-ye haram qowl dâde ke komakemân konad.", "Türbe hizmetlilerinden biri bize yardım edeceğine söz verdi."],
  ["Emre", "اگر پارسال آمده بودم، فارسی~ام آن~قدر خوب نبود که این همه را بفهمم.", "Agar pârsâl âmade budam, fârsiam ânqadr ḫub nabud ke in hame râ befahmam.", "Geçen yıl gelseydim, Farsçam bunların hepsini anlayacak kadar iyi olmazdı."],
  ["Ali", "حالا دیگر تو یک هم~سفر واقعی هستی، نه یک توریست!", "Hâlâ digar to yek hamsafar-e vâqe'i hasti, na yek turist!", "Artık sen gerçek bir yol arkadaşısın, turist değil!"]]},
 {"baslik": "Firdevsî'nin Türbesinde (Emre ve Rehber)", "durum": "Ertesi gün Tûs'tayız. Rehber Rızvânî Hanım, öğrenci kafilesine Firdevsî türbesini anlatıyor; Emre soru soruyor.",
  "kisiler": {"Emre": 1, "Rızvânî Hanım": 2}, "satirlar": [
  ["Rızvânî Hanım", "به توس خوش آمدید. اینجا آرامگاه حکیم ابوالقاسم فردوسی است.", "Be Tus ḫoş âmadid. Incâ ârâmgâh-e Hakim Abo'l-Qâsem Ferdowsi ast.", "Tûs'a hoş geldiniz. Burası Hakîm Ebü'l-Kâsım Firdevsî'nin türbesidir."],
  ["Emre", "ببخشید، این ساختمان سفید از چه زمانی اینجاست؟", "Bebaḫşid, in sâḫtemân-e sefid az çe zamâni incâst?", "Affedersiniz, bu beyaz yapı ne zamandan beri burada?"],
  ["Rızvânî Hanım", "بنای کنونی بین ۱۹۲۸ و ۱۹۳۴ برای جشن هزارهٔ فردوسی ساخته شد و در ۱۹۶۹ دوباره بازسازی شد.", "Banâ-ye konuni beyn-e 1928 va 1934 barâ-ye caşn-e hezâre-ye Ferdowsi sâḫte şod va dar 1969 dobâre bâzsâzi şod.", "Bugünkü yapı 1928–1934 arasında Firdevsî'nin bin yıl kutlaması için yapıldı ve 1969'da yeniden düzenlendi."],
  ["Emre", "پیش از آن، مزارش کجا بود؟", "Piş az ân, mazâraş kocâ bud?", "Ondan önce kabri neredeydi?"],
  ["Rızvânî Hanım", "در همین باغ. می~گویند او را در باغ خودش دفن کردند، چون یکی از علمای محلی اجازه نداد در گورستان شهر دفن شود.", "Dar hamin bâq. Miguyand u râ dar bâq-e ḫodaş dafn kardand, çon yeki az olamâ-ye mahalli ecâze nadâd dar gurestân-e şahr dafn şavad.", "Bu bahçede. Bir yerel âlim şehir mezarlığına defnine izin vermediği için onu kendi bahçesine defnettikleri söylenir."],
  ["Emre", "چه غم~انگیز! با اینکه زبان فارسی را زنده نگه داشت، حتی جایی در گورستان نداشت.", "Çe qamangiz! Bâ inke zabân-e fârsi râ zende negah dâşt, hattâ câyi dar gurestân nadâşt.", "Ne hüzünlü! Farsçayı yaşatmasına rağmen mezarlıkta bir yeri bile yoktu."],
  ["Rızvânî Hanım", "اما امروز مزارش یکی از باشکوه~ترین آرامگاه~های ایران است. به سنگ~های مرمر سفیدش نگاه کنید.", "Ammâ emruz mazâraş yeki az bâşokuhtarin ârâmgâhhâ-ye Irân ast. Be sanghâ-ye marmar-e sefidaş negâh konid.", "Ama bugün kabri İran'ın en görkemli türbelerinden biri. Beyaz mermer taşlarına bakın."],
  ["Emre", "و آن تندیس بزرگ در باغ، خود فردوسی است؟", "Va ân tandis-e bozorg dar bâq, ḫod-e Ferdowsi ast?", "Ya bahçedeki o büyük heykel, Firdevsî'nin kendisi mi?"],
  ["Rızvânî Hanım", "بله. و در تالار زیر آرامگاه، نقش~برجسته~هایی از داستان~های شاهنامه هست؛ مثلاً نبرد رستم و سهراب.", "Bale. Va dar tâlâr-e zir-e ârâmgâh, naqş-e barcastehâyi az dâstânhâ-ye Şâhnâme hast; masalan nabard-e Rostam va Sohrâb.", "Evet. Türbenin altındaki salonda Şehnâme hikâyelerinden kabartmalar var; mesela Rüstem ile Sührab'ın savaşı."],
  ["Emre", "آن داستان را در کلاس خواندیم. اگر آن را نخوانده بودم، این نقش~ها را نمی~شناختم.", "Ân dâstân râ dar kelâs ḫândim. Agar ân râ naḫânde budam, in naqşhâ râ nemişenâḫtam.", "O hikâyeyi derste okuduk. Okumamış olsaydım bu kabartmaları tanımazdım."],
  ["Rızvânî Hanım", "آفرین. یک مصراع از شاهنامه هم بلدید؟", "Âfarin. Yek mesrâ' az Şâhnâme ham baladid?", "Aferin. Şehnâme'den bir mısra da biliyor musunuz?"],
  ["Emre", "«توانا بود هر که دانا بود.»", "«Tavânâ bovad har ke dânâ bovad.»", "«Bilen güçlüdür.»"],
  ["Rızvânî Hanım", "عالی! گنبد هارونیه را هم در راه می~بینید؛ بعضی آن را آرامگاه غزالی می~دانند، ولی این نسبت قطعی نیست.", "Âli! Gonbad-e Hâruniye râ ham dar râh mibinid; ba'zi ân râ ârâmgâh-e Qazzâli midânand, vali in nesbat qat'i nist.", "Harika! Yolda Hâruniye kubbesini de göreceksiniz; bazıları onu Gazâlî'nin türbesi sayar, ama bu nispet kesin değildir."],
  ["Emre", "پس توس هم شهر فردوسی است و هم شهر غزالی. چه خاک پربرکتی!", "Pas Tus ham şahr-e Ferdowsi ast va ham şahr-e Qazzâli. Çe ḫâk-e porbarakati!", "Demek Tûs hem Firdevsî'nin hem Gazâlî'nin şehri. Ne bereketli bir toprak!"]]}],
"esle": [
 ["صحن", "türbe avlusu"],
 ["ضریح", "kabir şebekesi"],
 ["گلدسته", "minare"],
 ["ولیعهد", "veliaht"],
 ["هزاره", "bininci yıl"],
 ["نقش~برجسته", "kabartma"]],
"okuma": {"baslik": "مشهد و توس: دو شهر، یک تاریخ", "baslikTr": "Meşhed ve Tûs: İki Şehir, Tek Tarih", "paragraflar": [
 ["توس یکی از شهرهای کهن خراسان است. فردوسی، غزالی و بسیاری از علما و شاعران از این شهر برخاستند. در نزدیکی توس روستای کوچکی به نام سناباد بود. هارون الرشید، خلیفهٔ عباسی، در سال ۸۰۹ در همین جا دفن شد. چند سال بعد، مأمون، پسر هارون، امام علی بن موسی الرضا را ولیعهد خود کرد. امام در سال ۸۱۸ در سناباد درگذشت و در کنار قبر هارون به خاک سپرده شد. دربارهٔ علت درگذشت او روایت~های مختلفی در منابع آمده است.",
  "Tûs, Horasan'ın kadim şehirlerinden biridir. Firdevsî, Gazâlî ve pek çok âlim ve şair bu şehirden çıkmıştır. Tûs'un yakınında Senâbâd adında küçük bir köy vardı. Abbâsî halifesi Hârûnürreşîd 809'da buraya defnedildi. Birkaç yıl sonra Hârûn'un oğlu Me'mûn, İmam Ali b. Musa er-Rıza'yı veliahdı yaptı. İmam 818'de Senâbâd'da vefat etti ve Hârûn'un kabrinin yanına defnedildi. Vefatının sebebi hakkında kaynaklarda farklı rivayetler vardır."],
 ["این مزار کم~کم زیارتگاه مردم شد و نام «مشهد» از آن گرفته شد. در دورهٔ تیموریان، گوهرشاد، همسر شاهرخ، در سال ۱۴۱۸ مسجد باشکوهی در کنار بارگاه ساخت. امروز مجموعهٔ حرم صحن~ها، رواق~ها، کتابخانه و موزهٔ بزرگی دارد. بسیاری از علمای اهل سنت نیز از امام رضا با احترام یاد کرده~اند؛ ابن حبان او را از سادات و عقلای اهل بیت شمرده است. همین مزار باعث شد که روستای کوچک به یکی از بزرگ~ترین شهرهای ایران تبدیل شود.",
  "Bu kabir yavaş yavaş halkın ziyaretgâhı oldu ve «Meşhed» adı ondan alındı. Timurlular döneminde Şâhruh'un eşi Gevherşad, 1418'de türbenin yanına görkemli bir cami yaptırdı. Bugün türbe külliyesinin avluları, revakları, büyük bir kütüphanesi ve müzesi vardır. Ehl-i sünnet âlimlerinin çoğu da İmam Rıza'yı saygıyla anmıştır; İbn Hibbân onu Ehl-i beytin efendilerinden ve akıllılarından saymıştır. Bu kabir, küçük köyün İran'ın en büyük şehirlerinden birine dönüşmesine sebep oldu."],
 ["فردوسی پس از مرگ در باغ خودش دفن شد. آرامگاه کنونی او بین سال~های ۱۹۲۸ و ۱۹۳۴ برای جشن هزارهٔ او ساخته شد و در سال ۱۹۶۹ از نو بازسازی شد. امروز در باغ بزرگ آرامگاه، تندیس فردوسی دیده می~شود و در تالار زیر آن نقش~برجسته~هایی از داستان~های شاهنامه هست. زبان~آموزی که این دو شهر را می~بیند، در واقع تاریخ دین و ادب ایران را در یک سفر مرور می~کند.",
  "Firdevsî ölümünden sonra kendi bahçesine defnedildi. Bugünkü türbesi 1928–1934 yılları arasında bininci yılı kutlaması için yapıldı ve 1969'da yeniden düzenlendi. Bugün türbenin büyük bahçesinde Firdevsî'nin heykeli görülür, altındaki salonda ise Şehnâme hikâyelerinden kabartmalar vardır. Bu iki şehri gören dil öğrencisi, aslında İran'ın din ve edebiyat tarihini tek bir yolculukta tekrar etmiş olur."]],
 "sorular": [
  {"s": "هارون الرشید در کجا دفن شد؟", "tr": "Hârûnürreşîd nereye defnedildi?", "c": ["در سناباد، نزدیک توس", "در بغداد", "در اصفهان"], "d": 0},
  {"s": "چه کسی امام رضا را ولیعهد کرد؟", "tr": "İmam Rıza'yı kim veliaht yaptı?", "c": ["مأمون", "هارون", "شاهرخ"], "d": 0},
  {"s": "مسجد گوهرشاد در چه سالی ساخته شد؟", "tr": "Gevherşad Camii hangi yıl yapıldı?", "c": ["۱۴۱۸", "۸۱۸", "۱۹۳۴"], "d": 0},
  {"s": "ابن حبان امام رضا را چگونه توصیف کرده است؟", "tr": "İbn Hibbân İmam Rıza'yı nasıl nitelemiştir?", "c": ["از سادات و عقلای اهل بیت", "یک شاعر بزرگ", "یک پادشاه تیموری"], "d": 0},
  {"s": "آرامگاه کنونی فردوسی برای چه ساخته شد؟", "tr": "Firdevsî'nin bugünkü türbesi ne için yapıldı?", "c": ["برای جشن هزارهٔ فردوسی", "برای جشن نوروز", "برای مسجد گوهرشاد"], "d": 0}]},
"kur": [
 {"tr": "Yorgun olmamıza rağmen Tûs'a gittik.", "parca": ["با اینکه", "خسته بودیم،", "به توس", "رفتیم."], "sahte": ["چون", "می~رویم."]},
 {"tr": "Cami 1418'de yapıldı.", "parca": ["مسجد", "در سال ۱۴۱۸", "ساخته", "شد."], "sahte": ["ساخت", "کرد."]},
 {"tr": "Daha erken gelseydik avlu tenha olurdu.", "parca": ["اگر زودتر", "آمده بودیم،", "صحن", "خلوت بود."], "sahte": ["بیاییم،", "خلوت است."]},
 {"tr": "Rehber fotoğrafın yasak olduğunu vurguladı.", "parca": ["راهنما", "تأکید کرد", "که عکاسی", "ممنوع است."], "sahte": ["ممنوع بود بود.", "افزوده"]}],
"kelimeler": [
 {"k": "زیارت", "ok": "ziyârat", "t": "isim", "tr": "ziyaret (kutsal yer, kabir)", "tanim": "رفتن به مکانی مقدس یا مزار بزرگان برای احترام و دعا.", "tanimTr": "Saygı ve dua için kutsal bir yere ya da büyüklerin kabrine gitmek.", "ornek": "هر سال میلیون~ها نفر برای زیارت به مشهد می~آیند.", "ornekOk": "Har sâl milyonhâ nafar barâ-ye ziyârat be Maşhad miâyand.", "ornekTr": "Her yıl milyonlarca kişi ziyaret için Meşhed'e gelir."},
 {"k": "ضریح", "ok": "zarih", "t": "isim", "tr": "türbe şebekesi, kabir kafesi", "tanim": "حصار فلزی یا چوبی که روی قبر بزرگان می~گذارند.", "tanimTr": "Büyüklerin kabri üzerine konan metal ya da ahşap kafes.", "ornek": "ضریح نقره~ای زیر نور چراغ~ها می~درخشید.", "ornekOk": "Zarih-e noqrei zir-e nur-e çerâqhâ midaraḫşid.", "ornekTr": "Gümüş şebeke lambaların ışığında parlıyordu."},
 {"k": "صحن", "ok": "sahn", "t": "isim", "tr": "avlu (cami ve türbe avlusu)", "tanim": "حیاط بزرگ و سنگ~فرش مسجد یا حرم.", "tanimTr": "Cami ya da türbenin büyük, taş döşeli avlusu.", "ornek": "صحن حرم پر از زائر بود.", "ornekOk": "Sahn-e haram por az zâ'er bud.", "ornekTr": "Türbe avlusu ziyaretçiyle doluydu.", "bicim": ["صحن", "صحن~ها"]},
 {"k": "رواق", "ok": "ravâq", "t": "isim", "tr": "revak, örtülü dehliz", "tanim": "راهروی سقف~دار در اطراف صحن یا داخل حرم.", "tanimTr": "Avlunun çevresinde ya da türbe içinde üstü örtülü geçit.", "ornek": "در رواق~ها آینه~کاری زیبایی دیده می~شود.", "ornekOk": "Dar ravâqhâ âynekâri-ye zibâyi dide mişavad.", "ornekTr": "Revaklarda güzel ayna işçiliği görülür.", "bicim": ["رواق", "رواق~ها"]},
 {"k": "نبات", "ok": "nabât", "t": "isim", "tr": "nabat şekeri", "tanim": "شکر بلوری و شفاف که با چای می~خورند؛ سوغات معروف مشهد.", "tanimTr": "Çayla yenen şeffaf kristal şeker; Meşhed'in meşhur hediyeliği.", "ornek": "مادربزرگ همیشه با چایش نبات می~خورد.", "ornekOk": "Mâdarbozorg hamişe bâ çâyaş nabât miḫorad.", "ornekTr": "Büyükannem çayını hep nabatla içer."},
 {"k": "مرمر", "ok": "marmar", "t": "isim", "tr": "mermer", "tanim": "سنگ سخت و صیقلی که در ساختمان~ها و آرامگاه~ها به کار می~رود.", "tanimTr": "Binalarda ve türbelerde kullanılan sert, cilalı taş.", "ornek": "پله~های آرامگاه از مرمر سفید است.", "ornekOk": "Pellehâ-ye ârâmgâh az marmar-e sefid ast.", "ornekTr": "Türbenin basamakları beyaz mermerdendir."},
 {"k": "خادم", "ok": "ḫâdem", "t": "isim", "tr": "hizmetli, hâdim", "tanim": "کسی که در مسجد یا حرم خدمت می~کند.", "tanimTr": "Camide ya da türbede hizmet eden kişi.", "ornek": "خادم پیر با پر رنگی زائران را راهنمایی می~کرد.", "ornekOk": "Ḫâdem-e pir bâ par-e rangi zâ'erân râ râhnamâyi mikard.", "ornekTr": "Yaşlı hizmetli renkli bir tüyle ziyaretçilere yol gösteriyordu.", "bicim": ["خادم", "خادم~های", "خادم~ها"]},
 {"k": "هزاره", "ok": "hezâre", "t": "isim", "tr": "bin yıl; bininci yıl dönümü", "tanim": "دورهٔ هزار ساله، یا جشن هزارمین سال یک رویداد.", "tanimTr": "Bin yıllık dönem ya da bir olayın bininci yılının kutlaması.", "ornek": "جشن هزارهٔ فردوسی در سال ۱۹۳۴ برگزار شد.", "ornekOk": "Caşn-e hezâre-ye Ferdowsi dar sâl-e 1934 bargozâr şod.", "ornekTr": "Firdevsî'nin bininci yıl kutlaması 1934'te yapıldı.", "bicim": ["هزاره", "هزارهٔ"]},
 {"k": "نقش~برجسته", "ok": "naqş-e barcaste", "t": "isim", "tr": "kabartma (rölyef)", "tanim": "تصویری که روی سنگ یا دیوار برجسته تراشیده شده است.", "tanimTr": "Taş ya da duvar üzerine kabarık oyulmuş resim.", "ornek": "نقش~برجسته~های تخت جمشید معروف~اند.", "ornekOk": "Naqş-e barcastehâ-ye Taḫt-e Camşid ma'rufand.", "ornekTr": "Persepolis kabartmaları meşhurdur.", "bicim": ["نقش~برجسته", "نقش~برجسته~هایی", "نقش~برجسته~ها", "نقش~برجسته~های"]},
 {"k": "بقعه", "ok": "boq'e", "t": "isim", "tr": "türbe, kutsal mekân", "tanim": "ساختمانی که روی قبر یکی از بزرگان ساخته شده است.", "tanimTr": "Büyüklerden birinin kabri üzerine yapılmış bina.", "ornek": "در هر شهر ایران چند بقعهٔ قدیمی هست.", "ornekOk": "Dar har şahr-e Irân çand boq'e-ye qadimi hast.", "ornekTr": "İran'ın her şehrinde birkaç eski türbe vardır.", "bicim": ["بقعه", "بقعهٔ", "بقعه~ای"]},
 {"k": "نذر", "ok": "nazr", "t": "isim", "tr": "adak, nezir", "tanim": "پیمانی با خدا برای انجام کار خیری، اگر حاجتی برآورده شود.", "tanimTr": "Bir dilek gerçekleşirse bir hayır işi yapmak üzere Allah'a verilen söz.", "ornek": "او نذر کرد که اگر بیمارش شفا یابد، به فقرا غذا بدهد.", "ornekOk": "U nazr kard ke agar bimâraş şefâ yâbad, be foqarâ qazâ bedahad.", "ornekTr": "Hastası şifa bulursa fakirlere yemek vermeyi adadı."},
 {"k": "بارگاه", "ok": "bârgâh", "t": "isim", "tr": "türbe, dergâh; saray", "tanim": "مکان باشکوه، به~ویژه آرامگاه بزرگان دین.", "tanimTr": "Görkemli mekân, özellikle din büyüklerinin türbesi.", "ornek": "گنبد طلایی بارگاه از دور پیدا بود.", "ornekOk": "Gonbad-e talâyi-ye bârgâh az dur peydâ bud.", "ornekTr": "Türbenin altın kubbesi uzaktan görünüyordu."},
 {"k": "مزار", "ok": "mazâr", "t": "isim", "tr": "mezar, kabir (ziyaret edilen)", "tanim": "جایی که کسی در آن دفن شده و مردم به دیدنش می~روند.", "tanimTr": "Birinin defnedildiği ve insanların ziyaret ettiği yer.", "ornek": "مزار شاعر در باغی آرام است.", "ornekOk": "Mazâr-e şâ'er dar bâqi ârâm ast.", "ornekTr": "Şairin kabri sakin bir bahçededir.", "bicim": ["مزار", "مزارش"]},
 {"k": "دفن", "ok": "dafn", "t": "isim", "tr": "defin, gömme (دفن کردن/شدن)", "tanim": "گذاشتن جسد مرده در خاک.", "tanimTr": "Ölünün bedenini toprağa koymak.", "ornek": "او در زادگاهش دفن شد.", "ornekOk": "U dar zâdgâhaş dafn şod.", "ornekTr": "Doğduğu yere defnedildi."},
 {"k": "ولیعهد", "ok": "valiahd", "t": "isim", "tr": "veliaht", "tanim": "کسی که پس از پادشاه یا خلیفه جای او را می~گیرد.", "tanimTr": "Hükümdardan ya da halifeden sonra onun yerine geçecek kişi.", "ornek": "شاه پسر بزرگش را ولیعهد کرد.", "ornekOk": "Şâh pesar-e bozorgaş râ valiahd kard.", "ornekTr": "Şah büyük oğlunu veliaht yaptı."},
 {"k": "گورستان", "ok": "gurestân", "t": "isim", "tr": "mezarlık", "tanim": "جایی که مردگان را در آن دفن می~کنند.", "tanimTr": "Ölülerin defnedildiği yer.", "ornek": "گورستان قدیمی شهر پر از سنگ~قبرهای کهنه است.", "ornekOk": "Gurestân-e qadimi-ye şahr por az sangqabrhâ-ye kohne ast.", "ornekTr": "Şehrin eski mezarlığı eski mezar taşlarıyla dolu."},
 {"k": "تندیس", "ok": "tandis", "t": "isim", "tr": "heykel", "tanim": "پیکره~ای از سنگ یا فلز به شکل انسان یا حیوان.", "tanimTr": "Taştan ya da metalden insan veya hayvan biçiminde yapılmış figür.", "ornek": "در میدان شهر تندیس یک شاعر هست.", "ornekOk": "Dar meydân-e şahr tandis-e yek şâ'er hast.", "ornekTr": "Şehir meydanında bir şairin heykeli var."},
 {"k": "گلدسته", "ok": "goldaste", "t": "isim", "tr": "minare", "tanim": "برج بلند و باریک کنار مسجد.", "tanimTr": "Caminin yanındaki uzun, ince kule.", "ornek": "گلدسته~های فیروزه~ای مسجد زیر آفتاب برق می~زدند.", "ornekOk": "Goldastehâ-ye firuzei-ye masced zir-e âftâb barq mizadand.", "ornekTr": "Caminin turkuaz minareleri güneşte parlıyordu.", "bicim": ["گلدسته", "گلدسته~های", "گلدسته~ها"]},
 {"k": "کاروان", "ok": "kârvân", "t": "isim", "tr": "kervan, kafile", "tanim": "گروهی از مسافران که با هم سفر می~کنند.", "tanimTr": "Birlikte yolculuk eden yolcu topluluğu.", "ornek": "کاروان دانشجویان صبح زود به راه افتاد.", "ornekOk": "Kârvân-e dâneşcuyân sobh-e zud be râh oftâd.", "ornekTr": "Öğrenci kafilesi sabah erkenden yola çıktı.", "bicim": ["کاروان", "کاروانی", "کاروان~ها"]},
 {"k": "هم~سفر", "ok": "hamsafar", "t": "isim", "tr": "yol arkadaşı", "tanim": "کسی که با ما در یک سفر است.", "tanimTr": "Bir yolculukta bizimle birlikte olan kişi.", "ornek": "هم~سفر خوب، راه طولانی را کوتاه می~کند.", "ornekOk": "Hamsafar-e ḫub, râh-e tulâni râ kutâh mikonad.", "ornekTr": "İyi yol arkadaşı uzun yolu kısaltır.", "bicim": ["هم~سفر", "هم~سفرها"]},
 {"k": "مرور", "ok": "morur", "t": "isim", "tr": "gözden geçirme, tekrar (مرور کردن)", "tanim": "دوباره خواندن و دیدن چیزی برای یادآوری.", "tanimTr": "Hatırlamak için bir şeyi yeniden okuyup gözden geçirme.", "ornek": "شب پیش از امتحان درس~ها را مرور کردم.", "ornekOk": "Şab-e piş az emtehân darshâ râ morur kardam.", "ornekTr": "Sınavdan önceki gece dersleri tekrar ettim.", "bicim": ["مرور", "مروری"]}],
"hikaye": {"baslik": "سفر آخر", "baslikTr": "Son Yolculuk", "paragraflar": [
 ["پایان ترم بود. استاد کریمی گفت: «برای مرور درس~های این ترم، به مشهد و توس می~رویم.» کاروانی از بیست دانشجو با قطار شبانه حرکت کرد. امره و علی هم~سفر بودند. با اینکه قطار تا صبح در راه بود، کسی نخوابید؛ همه از تاریخ خراسان و شعرهای شاهنامه حرف می~زدند. امره پشت پنجره به دشت~های تاریک نگاه می~کرد و درس~های این ترم را در ذهنش یکی~یکی مرور می~کرد.",
  "Dönem sonuydu. Kerimî Hoca: «Bu dönemin derslerini tekrar etmek için Meşhed ve Tûs'a gidiyoruz» dedi. Yirmi öğrencilik bir kafile gece treniyle yola çıktı. Emre ile Ali yol arkadaşıydı. Tren sabaha kadar yolda olmasına rağmen kimse uyumadı; herkes Horasan tarihinden ve Şehnâme şiirlerinden konuşuyordu. Emre pencereden karanlık ovalara bakıyor, bu dönemin derslerini zihninde tek tek tekrar ediyordu."],
 ["صبح به مشهد رسیدند. اولین جایی که برای زیارت رفتند، حرم بود. صحن~ها پر از زائر بود و کبوترها روی سنگ~ها راه می~رفتند. گنبد طلایی بارگاه زیر آفتاب می~درخشید و گلدسته~های فیروزه~ای مسجد گوهرشاد در کنارش بودند. یکی از خادم~های حرم با مهربانی آن~ها را از رواق~ها گذراند و توضیح داد که مسجد در سال ۱۴۱۸ به دستور همسر شاهرخ ساخته شده است.",
  "Sabah Meşhed'e vardılar. Ziyaret için ilk gittikleri yer türbeydi. Avlular ziyaretçiyle doluydu, güvercinler taşların üzerinde yürüyordu. Türbenin altın kubbesi güneşte parlıyor, yanında Gevherşad Camii'nin turkuaz minareleri duruyordu. Türbe hizmetlilerinden biri onları güler yüzle revaklardan geçirdi ve caminin 1418'de Şâhruh'un eşinin emriyle yapıldığını anlattı."],
 ["امره کنار ضریح ایستاد و فاتحه خواند. بعد در صحن برای علی تعریف کرد که در کتاب ابن حبان خوانده است: امام رضا «از سادات اهل بیت و عقلای آنان» بود و در سناباد، کنار قبر هارون الرشید، دفن شد. مأمون او را ولیعهد خود کرده بود. علی هم توضیح داد که نام «مشهد» از همین مزار گرفته شده و همین مزار باعث شد که روستای کوچک سناباد به یکی از بزرگ~ترین شهرهای ایران تبدیل شود. بعد گفت: «اگر این را نگفته بودی، نمی~دانستم که علمای اهل سنت هم این~قدر با احترام از او یاد کرده~اند.»",
  "Emre şebekenin yanında durup Fatiha okudu. Sonra avluda Ali'ye İbn Hibbân'ın kitabında okuduğunu anlattı: İmam Rıza «Ehl-i beytin efendilerinden ve akıllılarından» idi ve Senâbâd'da, Hârûnürreşîd'in kabrinin yanına defnedilmişti. Me'mûn onu veliahdı yapmıştı. Ali de «Meşhed» adının bu kabirden alındığını ve bu kabrin küçük Senâbâd köyünün İran'ın en büyük şehirlerinden birine dönüşmesine sebep olduğunu anlattı. Sonra: «Bunu söylemeseydin, Ehl-i sünnet âlimlerinin de onu bu kadar saygıyla andığını bilmeyecektim» dedi."],
 ["فردای آن روز، مادر علی که نذر کرده بود، با آن~ها غذا پخت و همه با هم به نیازمندان پخش کردند. امره گفت: «این کار شیرین~تر از هر سوغاتی است.» با این حال، عصر برای خانواده~اش در بورسا نبات و زعفران خرید. فروشنده با دیدن لهجهٔ امره خندید و گفت: «ترک~ها هم که فارسی را مثل بلبل حرف می~زنند!»",
  "Ertesi gün, adağı olan Ali'nin annesi onlarla yemek pişirdi ve hep birlikte muhtaçlara dağıttılar. Emre: «Bu iş her hediyelikten daha tatlı» dedi. Yine de akşamüstü Bursa'daki ailesi için nabat ve safran aldı. Satıcı Emre'nin aksanını duyunca güldü: «Türkler de Farsçayı bülbül gibi konuşuyormuş!» dedi."],
 ["روز سوم به توس رفتند. راهنما، خانم رضوانی، در باغ آرامگاه فردوسی گفت که شاعر را در باغ خودش دفن کردند، چون یکی از علمای محلی اجازه نداده بود در گورستان شهر دفن شود. امره آهسته گفت: «با اینکه زبان فارسی را زنده کرد، جایی در گورستان نداشت!» راهنما افزود که بنای کنونی برای جشن هزارهٔ فردوسی بین ۱۹۲۸ و ۱۹۳۴ ساخته شد و در ۱۹۶۹ بازسازی شد.",
  "Üçüncü gün Tûs'a gittiler. Rehber Rızvânî Hanım, Firdevsî türbesinin bahçesinde, bir yerel âlim şehir mezarlığına defnine izin vermediği için şairi kendi bahçesine defnettiklerini söyledi. Emre alçak sesle: «Farsçayı yaşatmasına rağmen mezarlıkta bir yeri yoktu!» dedi. Rehber, bugünkü yapının Firdevsî'nin bin yıl kutlaması için 1928–1934 arasında yapıldığını ve 1969'da yenilendiğini ekledi."],
 ["پله~های مرمر سفید را بالا رفتند. در باغ، تندیس بزرگ فردوسی ایستاده بود. در تالار زیر آرامگاه، نقش~برجسته~های شاهنامه بود: رستم، سهراب، سیمرغ. امره جلوی نقش رستم و سهراب ایستاد و گفت: «اگر آن داستان را در کلاس نخوانده بودم، این تصویر برایم فقط یک سنگ بود.» استاد کریمی لبخند زد: «توانا بود هر که دانا بود.»",
  "Beyaz mermer basamakları çıktılar. Bahçede Firdevsî'nin büyük heykeli duruyordu. Türbenin altındaki salonda Şehnâme kabartmaları vardı: Rüstem, Sührab, Simurg. Emre Rüstem ile Sührab kabartmasının önünde durdu: «O hikâyeyi derste okumamış olsaydım, bu resim benim için sadece bir taş olurdu» dedi. Kerimî Hoca gülümsedi: «Bilen güçlüdür.»"],
 ["در راه برگشت، از کنار گنبد هارونیه گذشتند و راهنما گفت که بعضی آن را بقعهٔ غزالی می~دانند، ولی این نسبت قطعی نیست. در قطار، امره دفترش را باز کرد و نوشت: «دو سال پیش فقط می~توانستم بگویم سلام. امروز در مشهد فاتحه خواندم، در توس شاهنامه شنیدم و کنایه~ها را فهمیدم. این سفر مروری بر همهٔ آن چیزی بود که یاد گرفتم.» علی از روی شانه~اش خواند و گفت: «و حالا نوبت B2+ است، هم~سفر!»",
  "Dönüş yolunda Hâruniye kubbesinin yanından geçtiler; rehber bazılarının onu Gazâlî'nin türbesi saydığını, ama bu nispetin kesin olmadığını söyledi. Trende Emre defterini açıp yazdı: «İki yıl önce sadece selam diyebiliyordum. Bugün Meşhed'de Fatiha okudum, Tûs'ta Şehnâme dinledim ve kinayeleri anladım. Bu yolculuk öğrendiğim her şeyin bir tekrarıydı.» Ali omzunun üzerinden okudu: «Şimdi sıra B2+'ta, yol arkadaşım!» dedi."]],
 "sorular": [
  {"s": "کاروان دانشجویان با چه وسیله~ای به مشهد رفت؟", "tr": "Öğrenci kafilesi Meşhed'e neyle gitti?", "c": ["با قطار شبانه", "با هواپیما", "با اتوبوس"], "d": 0},
  {"s": "خادم حرم دربارهٔ مسجد گوهرشاد چه گفت؟", "tr": "Türbe hizmetlisi Gevherşad Camii hakkında ne söyledi?", "c": ["در سال ۱۴۱۸ به دستور همسر شاهرخ ساخته شده است.", "در سال ۸۱۸ ساخته شده است.", "مأمون آن را ساخته است."], "d": 0},
  {"s": "امره از کتاب چه کسی دربارهٔ امام رضا نقل کرد؟", "tr": "Emre İmam Rıza hakkında kimin kitabından aktardı?", "c": ["ابن حبان", "فردوسی", "غزالی"], "d": 0},
  {"s": "مادر علی چه کرد؟", "tr": "Ali'nin annesi ne yaptı?", "c": ["به نذرش عمل کرد و به نیازمندان غذا داد.", "نبات خرید.", "به توس رفت."], "d": 0},
  {"s": "چرا فردوسی در باغ خودش دفن شد؟", "tr": "Firdevsî neden kendi bahçesine defnedildi?", "c": ["چون یکی از علمای محلی اجازهٔ دفن در گورستان را نداد.", "چون وصیت کرده بود.", "چون گورستان پر بود."], "d": 0},
  {"s": "آرامگاه کنونی فردوسی برای چه ساخته شد؟", "tr": "Firdevsî'nin bugünkü türbesi ne için yapıldı?", "c": ["برای جشن هزارهٔ فردوسی", "برای مسجد گوهرشاد", "برای سفر دانشجویان"], "d": 0},
  {"s": "راهنما دربارهٔ گنبد هارونیه چه گفت؟", "tr": "Rehber Hâruniye kubbesi hakkında ne dedi?", "c": ["نسبت آن به غزالی قطعی نیست.", "آرامگاه فردوسی است.", "در سال ۱۹۳۴ ساخته شد."], "d": 0}],
 "ozet": {"tr": "Emre öğrenci kafilesiyle Meşhed'de İmam Rıza türbesini, Tûs'ta Firdevsî'nin kabrini gördü ve bu yolculukla B2'yi tekrar edip bitirdi.", "parca": ["امره با کاروان دانشجویان", "در مشهد حرم امام رضا را", "و در توس آرامگاه فردوسی را دید", "و با این سفر", "درس~های B2 را مرور کرد."], "sahte": ["به اصفهان رفت", "شاهنامه را نوشت"]}}
}

if __name__ == "__main__":
    yaz(U)
