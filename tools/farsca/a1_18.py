# A1 Ünite 18 — Takvim ve Randevu (اول، دوم، سوم · ماه‌های هجری شمسی)
# Çalıştır: python3 tools/farsca/a1_18.py  →  data/farsca-ders/a1-18.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-18",
"giris": {"baslik": "Takvim ve Randevu", "cumleler": [
 ["امروز اول فروردین است.", "Emruz avval-e Farvardin ast.", "Bugün Farvardin'ın birincisi."],
 ["قرار ما سوم اردیبهشت است.", "Qarâr-e mâ sevom-e Ordibehešt ast.", "Randevumuz Ordibehişt'in üçü."],
 ["تولد من در مهر ماه است.", "Tavalod-e man dar Mehr-e mâh ast.", "Doğum günüm Mehr ayında."],
 ["چه روزی برای جلسه‌ی ما خوب است؟", "Če ruzi barây-e jalse-ye mâ ḫub ast?", "Toplantımız için hangi gün iyi?"],
 ["ساعت پنج عصر حاضرم.", "Sâat-e panj-e asr hâżerom.", "Saat beşte hazırım."],
 ["ماه بعد، دوم خرداد می‌رویم.", "Mâh-e ba'd, dovvom-e Ḫordâd miravim.", "Gelecek ay, Ḫordâd'ın ikinci gününde gidelim."]]},
"gramer": {
 "baslik": "Sıra sayıları ve Hicrî Şemsî aylar",
 "aciklama": "Sıra sayıları <span class='fa'>اول</span> (birinci), <span class='fa'>دوم</span> (ikinci), <span class='fa'>سوم</span> (üçüncü) gibi kullanılır. Tarih yazılırken gün sayısı doğrudan yazılır: <span class='fa'>سوم اردیبهشت</span> = Ordibehişt'in üçü. Ayın adı gün sayısından sonra gelir.<br><br>Farsça iki takvim kullanılır: <b>Hicrî Şemsî</b> (güneş takvimi, İran resmî takvimi) ve <b>Hicrî Kamerî</b> (ay takvimi). Hicrî Şemsî'de 12 ay vardır ve ilk altı ay 31 gündür. Son altı ay 30 gündür, yalnızca <span class='fa'>اسفند</span> ayı yılın sonunda 29 ya da 30 gün olabilir.<br><br><b>Sıra sayısı için -ین:</b> <span class='fa'>دومین</span> = ikinci، <span class='fa'>نخستین</span> = ilk.",
 "tablolar": [
  {"baslik": "Hicrî Şemsî aylar", "satirlar": [
   ["Farsça", "Okunuş", "Türkçe"],
   ["فروردین", "Farvardîn", "Farvardin (Mart-Nisan)"],
   ["اردیبهشت", "Ordîbehešt", "Ordibehişt (Nisan-Mayıs)"],
   ["خرداد", "Ḫordâd", "Hordad (Mayıs-Haziran)"],
   ["تیر", "Tîr", "Tir (Haziran-Temmuz)"],
   ["مرداد", "Mordâd", "Mordad (Temmuz-Ağustos)"],
   ["شهریور", "Šahrîvar", "Şehrivar (Ağustos-Eylül)"],
   ["مهر", "Mehr", "Mehr (Eylül-Ekim)"],
   ["آبان", "Âbân", "Aban (Ekim-Kasım)"],
   ["آذر", "Âẕar", "Azer (Kasım-Aralık)"],
   ["دی", "Dey", "Dey (Aralık-Ocak)"],
   ["بهمن", "Bahman", "Bahman (Ocak-Şubat)"],
   ["اسفند", "Esfand", "Esfend (Şubat-Mart)"]]}
 ],
 "kartlar": [
  ["اول فروردین", "Farvardin'ın birincisi", "اول فروردین"],
  ["سوم اردیبهشت", "Ordibehişt'in üçü", "سوم اردیبهشت"],
  ["دوم خرداد", "Ḫordâd'ın ikincisi", "دوم خرداد"],
  ["قرار داریم", "randevumuz var", "قرار داریم"],
  ["حاضرم", "hazırım", "حاضرم"],
  ["سالروز تولد", "doğum günü yıl dönümü", "سالروز تولد"]],
 "notlar": [
  "<b>Tarih yazımı:</b> Önce gün, sonra ay: <span class='fa'>پنجم مهر</span> = 5 Mehr. Yıl en sona gelir: <span class='fa'>پنجم مهر ۱۴۰۵</span>.",
  "<b>Gün-ay ayrımı:</b> Ay adları büyük harfle yazılmaz ve günler <span class='fa'>روز</span> ile de söylenebilir: <span class='fa'>روز اول</span> = birinci gün."],
 "ornekler": [
  ["امروز دوم مهر است.", "Emruz dovvom-e Mehr ast.", "Bugün Mehr'in ikisi."],
  ["سالروز ازدواج ما در بهمن است.", "Sâlruz-e ezdevâj-e mâ dar Bahman ast.", "Evlilik yıl dönümümüz Bahman'da."],
  ["قرار ما اول آذر است.", "Qarâr-e mâ avval-e Âẕar ast.", "Randevumuz Azer'in birinci günü."],
  ["ساعت چند حاضر هستی؟", "Sâat-e čand ḩâżer hasti?", "Saat kaçta hazırsın?"],
  ["دیروز سوم دی بود.", "Diruz sevom-e Dey bud.", "Dün Dey'in üçüydü."],
  ["ماه اسفند سرد است.", "Mâh-e Esfand sard ast.", "Esfend ayı soğuktur."],
  ["مهر ماه، پاییز شروع می‌شود.", "Mehr-e mâh, pâyiz šoru' mi~šavad.", "Mehr ayında sonbahar başlar."],
  ["تقویم را از کجا خریدی؟", "Taqvîm-râ az kojâ ḫaridi?", "Takvimi nereden aldın?"],
  ["دومین قرار ما آبان است.", "Dovvomin qarâr-e mâ Âbân ast.", "İkinci randevumuz Aban'da."],
  ["اولین روز مرداد را یادداشت کن.", "Avvalin ruz-e Mordâd-râ yâddâšt kon.", "Mordad'ın ilk gününü not al."]]},
 "bosluk": [
  {"s": "امروز ___ فروردین است.", "c": ["اول", "سوم", "دوم"], "d": 0, "tr": "Bugün Farvardin'ın birincisi."},
  {"s": "قرار ما ___ اردیبهشت است.", "c": ["سوم", "اول", "هجری"], "d": 0, "tr": "Randevumuz Ordibehişt'in üçü."},
  {"s": "تولد من در ___ ماه است.", "c": ["مهر", "تقویم", "قرار"], "d": 0, "tr": "Doğum günüm Mehr ayında."},
  {"s": "سال ___ شمسی است.", "c": ["هجری", "حاضر", "آبان"], "d": 0, "tr": "Yıl Hicrî Şemsî."},
  {"s": "ساعت پنج، من ___ هستم.", "c": ["حاضر", "شمسی", "اسفند"], "d": 0, "tr": "Beşte hazırım."},
  {"s": "این ___ کاغذی است.", "c": ["تقویم", "قرار", "سالروز"], "d": 0, "tr": "Bu bir kâğıt takvimdir."}],
 "secim": [
  {"c": ["اول فروردین", "یکم فروردین", "فروردین اول"], "d": 0, "neden": "Ayın birinci günü için اول veya یکم; ikisi de doğru ama اول daha yaygın"},
  {"c": ["سومین شنبه", "سوم شنبه"], "d": 0, "neden": "Sıra sayısı için -ین ekli biçim"},
  {"c": ["قرار دارم", "قرار دارد"], "d": 0, "neden": "Birinci tekil: قرار دارم"},
  {"c": ["دوم خرداد", "خرداد دوم"], "d": 0, "neden": "Farsçada gün önce gelir"},
  {"c": ["در آذر ماه", "آذر در ماه"], "d": 0, "neden": "Ay adı doğrudan kullanılır"},
  {"c": ["حاضرم", "حاضرهستم"], "d": 0, "neden": "Yazım: حاضرم"}],
 "diyaloglar": [
  {"baslik": "Randevu Ayarlamak (Zahra ve Ali)", "durum": "Zahra ve Ali bir toplantı için uygun günü seçiyorlar.",
   "kisiler": {"Zahra": 0, "Ali": 1}, "satirlar": [
   ["Zahra", "سلام علی. قرار ما برای جلسه کی باشد؟", "Salâm Ali. Qarâr-e mâ barây-e jalse key bâšad?", "Merhaba Ali. Toplantımız için ne zaman olsun?"],
   ["Ali", "سلام زهرا. اول فروردین تعطیل است.", "Salâm Zahrâ. Avval-e Farvardin ta'tîl ast.", "Merhaba Zahra. Farvardin'ın birincisi tatil."],
   ["Zahra", "پس سوم فروردین چطور است؟", "Pas sevom-e Farvardin če-tor ast?", "O zaman Farvardin'ın üçü nasıl?"],
   ["Ali", "سوم فروردین من کار دارم. دوم اردیبهشت چطور؟", "Sevom-e Farvardin man kâr dâram. Dovvom-e Ordibehešt če-tor?", "Üçünde işim var. İkinci Ordibehişt nasıl?"],
   ["Zahra", "دوم اردیبهشت خوب است. ساعت چند؟", "Dovvom-e Ordibehešt ḫub ast. Sâat čand?", "İkinci Ordibehişt iyi. Saat kaçta?"],
   ["Ali", "ساعت چهار بعد از ظهر. آیا حاضری؟", "Sâat-e čahâr-e ba'd az ẓohr. Âyâ hâżeri?", "Öğleden sonra dörtte. Hazır mısın?"],
   ["Zahra", "بله، حاضرم. تقویم من را علامت زدم.", "Bale, hâżeram. Taqvîm-e man-râ alâmat zadam.", "Evet, hazırım. Takvimimi işaretledim."],
   ["Ali", "خوب است. اول اردیبهشت را هم یادداشت کن.", "Ḫub ast. Avval-e Ordibehešt-râ ham yâddâšt kon.", "Güzel. Ordibehişt'in birincisini de not al."],
   ["Zahra", "چرا؟ آن روز هم قرار داری؟", "Čerâ? Ân ruz ham qarâr dâri?", "Neden? O gün de randevun mu var?"],
   ["Ali", "بله، با دوستم سالروز تولدش را می‌گیریم.", "Bale, bâ dustam sâlruz-e tavalodaš-râ mi~girim.", "Evet, arkadaşımın doğum günü yıl dönümünü kutlayacağız."],
   ["Zahra", "پس دوم اردیبهشت را بیشتر نگه می‌داریم.", "Pas dovvom-e Ordibehešt-râ bištar negah mi~dârim.", "O zaman ikinci Ordibehişt'i daha çok koruyalım."],
   ["Ali", "درست است. تا آن موقع خداحافظ.", "Dorost ast. Tâ ân mowqe' ḫodâḩâfez.", "Doğru. O zamana kadar hoşça kal."],
   ["Zahra", "خداحافظ علی. به امید دیدار.", "Ḫodâḩâfez Ali. Be omid-e dîdâr.", "Hoşça kal Ali. Görüşmek üzere."],
   ["Ali", "منتظر تو هستم.", "Montazer-e to hastam.", "Seni bekliyorum."]]},
  {"baslik": "Klinikte Randevu (Resepsiyon ve Hasta)", "durum": "Bir hasta kliniğe telefonla randevu almak istiyor.",
   "kisiler": {"Hasta": 0, "Resepsiyon": 1}, "satirlar": [
   ["Hasta", "سلام. می‌خواهم برای یک معاینه قرار بگذارم.", "Salâm. Mi~ḫâham barây-e yek mo'âyene qarâr bogzârom.", "Merhaba. Bir muayene için randevu almak istiyorum."],
   ["Resepsiyon", "سلام. کدام روز را می‌خواهید؟", "Salâm. Kodâm ruz-râ mi~ḫâhid?", "Merhaba. Hangi günü istersiniz?"],
   ["Hasta", "روز دهم مهر، اگر ممکن باشد.", "Ruz-e dahom-e Mehr, agar momken bâšad.", "Mehr'in onuncu günü, mümkünse."],
   ["Resepsiyon", "دهم مهر پر است. یازدهم مهر چطور است؟", "Dahom-e Mehr por ast. Yâzdahom-e Mehr če-tor ast?", "On Mehr dolu. On bir Mehr nasıl?"],
   ["Hasta", "یازدهم خوب است. ساعت چند است؟", "Yâzdahom ḫub ast. Sâat čand ast?", "On birinci güzel. Saat kaçta?"],
   ["Resepsiyon", "ساعت ده صبح. لطفاً نام خود را بگویید.", "Sâat-e dah-e sobḩ. Lotfan nâm-e ḫod-râ begûyid.", "Sabah on. Lütfen adınızı söyleyin."],
   ["Hasta", "نام من نیلوفر است.", "Nâm-e man Nilufar ast.", "Adım Nilüfer."],
   ["Resepsiyon", "باشد. این قرار را برای شما ثبت کردم.", "Bâšad. In qarâr-râ barây-e šomâ sabt kardam.", "Tamam. Bu randevuyu sizin için kaydettim."],
   ["Hasta", "ممنون. اگر دیر رسیدم چه کنم؟", "Mamnun. Agar dir residam če konam?", "Teşekkürler. Geç kalırsam ne yapayım?"],
   ["Resepsiyon", "به ما زنگ بزنید. تا ساعت ده و ربع منتظر هستیم.", "Be mâ zang bezanid. Tâ sâat-e dah o rob' montazer hastim.", "Bizi arayın. Saat on bir çeyrek kadar bekleriz."],
   ["Hasta", "خیلی خوب است. روز یازدهم می‌بینمتان.", "Ḫeyli ḫub ast. Ruz-e yâzdahom mi~bînamatân.", "Çok iyi. On birinci günü görüşürüz."],
   ["Resepsiyon", "حتماً. روز خوبی داشته باشید.", "Hatmân. Ruz-e ḫubi dâšte bâšid.", "Elbette. İyi bir gün geçirin."],
   ["Hasta", "شما هم همین‌طور. خداحافظ.", "Šomâ ham hamin-tor. Ḫodâḩâfez.", "Siz de öyle. Hoşça kalın."],
   ["Resepsiyon", "خداحافظ.", "Ḫodâḩâfez.", "Hoşça kalın."]]}
 ],
 "esle": [
  ["امروز چند تاریخ است؟", "امروز سوم اردیبهشت است."],
  ["تولد تو کدام ماه است؟", "تولد من در مهر ماه است."],
  ["قرار ما کی باشد؟", "قرار ما اول آذر باشد."],
  ["حاضری؟", "بله، حاضرم."],
  ["سال چه نوع تقویمی است؟", "سال هجری شمسی است."],
  ["کدام ماه اول سال است؟", "فروردین اولین ماه سال است."]],
 "okuma": {"baslik": "Tarih ve Doğum Günü", "baslikTr": "Tarih ve Doğum Günü", "paragraflar": [
  ["امسال تولد مادربزرگم در اول تیر ماه است. ما می‌خواهیم برای او جشن بگیریم. برادرم گفت: «قرار ما ساعت پنج عصر در خانه باشد.» من تقویم را نگاه کردم و دیدم که آن روز تعطیل است.",
   "Bu yıl büyükannemin doğum günü Tir ayının birincisinde. Onun için kutlama yapmak istiyoruz. Kardeşim, «Randevumuz öğleden sonra beşte evde olsun» dedi. Ben takvime baktım ve o günün tatil olduğunu gördüm."],
  ["از من خواستند که کیک را سفارش بدهم. من به قنادی رفتم و از فروشنده پرسیدم: «این کیک برای چند نفر است؟» او گفت: «برای ده نفر کافی است.» من تشکر کردم و تاریخ را برای روز دوم تیر دادم.",
   "Benden pastayı sipariş etmemi istediler. Pastaneye gidip satıcıya, «Bu pasta kaç kişilik?» diye sordum. «On kişiye yeter» dedi. Teşekkür ettim ve tarihi Tir'in ikinci gününe verdim."],
  ["شب قبل، همه‌ی خانواده دور هم جمع شدند. پدرم گفت که سال هجری شمسی ما از فروردین شروع می‌شود و تابستان بهترین فصل برای جشن است. مادرم خندید و گفت که اسفند ماه هم یک جشن دیگر داریم.",
   "Öncesi gece bütün aile bir araya geldi. Babam, Hicrî Şemsî yılımızın Farvardin'de başladığını ve kutlama için en güzel mevsimin yaz olduğunu söyledi. Annem güldü ve Esfend ayında da bir kutlamamız olduğunu hatırlattı."],
  ["روز بعد، مادربزرگ با لبخند آمد و گفت: «این اولین تولدی است که شما برایم گرفته‌اید.» همه کف زدند و آواز خواندند. او آرزو کرد که سال آینده هم همه‌ی ما در کنار هم باشیم.",
   "Ertesi gün büyükannem gülümseyerek geldi ve «Benim için yaptığınız ilk doğum günü bu» dedi. Herkes alkışladı ve şarkı söyledi. Gelecek yıl da hepimizin birlikte olmasını diledi."],
  ["وقتی جشن تمام شد، من به تقویم نگاه کردم و یادداشت کردم که مرداد ماه برای سفر آماده شویم. تقویم کاغذی را در کشوی میز گذاشتم تا سال آینده هم از آن استفاده کنیم.",
   "Kutlama bitince takvime baktım ve Mordad ayında yolculuğa hazırlanmak üzere not aldım. Kâğıt takvimi masanın çekmecesine koydum; gelecek yıl da kullanabilmek için."]
 ], "sorular": [
  {"s": "مادربزرگ کی متولد شد؟", "tr": "Büyükanne ne zaman doğdu?", "c": ["اول تیر ماه", "اول فروردین", "اول آذر"], "d": 0},
  {"s": "کیک برای چند نفر کافی بود؟", "tr": "Pasta kaç kişiye yetti?", "c": ["ده نفر", "پنج نفر", "سی نفر"], "d": 0},
  {"s": "پدر چه گفت؟", "tr": "Baba ne söyledi?", "c": ["سال هجری شمسی از فروردین شروع می‌شود", "سال از دی شروع می‌شود", "سال نو در مهر است"], "d": 0},
  {"s": "مادربزرگ چه آرزو کرد؟", "tr": "Büyükanne ne diledi?", "c": ["سال آینده هم همه کنار هم باشند", "سفر به شمال", "خرید کیک"], "d": 0},
  {"s": "راوی تقویم کاغذی را کجا گذاشت؟", "tr": "Anlatıcı kâğıt takvimi nereye koydu?", "c": ["در کشوی میز", "روی دیوار", "در کیف"], "d": 0},
  {"s": "راوی برای چه ماهی برنامه سفر داشت؟", "tr": "Anlatıcı hangi ay için seyahat planı yaptı?", "c": ["مرداد ماه", "بهمن ماه", "آبان ماه"], "d": 0}]},

 "kur": [
  {"tr": "Bugün Farvardin'ın birincisi.", "parca": ["امروز", "اول", "فروردین", "است."], "sahte": ["سوم", "آذر"]},
  {"tr": "Randevumuz Ordibehişt'in üçü.", "parca": ["قرار", "ما", "سوم", "اردیبهشت", "است."], "sahte": ["اول", "دی", "حاضر"]},
  {"tr": "Doğum günüm Mehr ayında.", "parca": ["تولد", "من", "در", "مهر", "ماه", "است."], "sahte": ["تیر", "اسفند"]},
  {"tr": "Saat beşte hazırım.", "parca": ["ساعت", "پنج", "حاضرم."], "sahte": ["دوم", "بهمن"]}],

 "kelimeler": [
  {"k": "تقویم", "ok": "taqvîm", "t": "isim", "tr": "takvim", "tanim": "جدولی که روزها و ماه‌های سال را نشان می‌دهد.", "tanimTr": "Yılın günlerini ve aylarını gösteren çizelge.", "ornek": "این تقویم تازه است.", "ornekOk": "In taqvîm-e tâze ast.", "ornekTr": "Bu takvim yeni."},
  {"k": "قرار", "ok": "qarâr", "t": "isim", "tr": "randevu", "tanim": "زمانی که دو نفر برای دیدار تعیین می‌کنند.", "tanimTr": "İki kişinin görüşmek için belirlediği zaman.", "ornek": "قرار ما فردا است.", "ornekOk": "Qarâr-e mâ fardâ ast.", "ornekTr": "Randevumuz yarın."},
  {"k": "هجری", "ok": "hejrî", "t": "sıfat", "tr": "hicri", "tanim": "مربوط به تقویمی که از هجرت آغاز می‌شود.", "tanimTr": "Hicret'ten başlayan takvime ilişkin.", "ornek": "سال هجری را بدانید.", "ornekOk": "Sâl-e hejrî-râ bedânid.", "ornekTr": "Hicri yılı bilin."},
  {"k": "شمسی", "ok": "šamsî", "t": "sıfat", "tr": "şemsi (güneş)", "tanim": "مربوط به تقویم خورشیدی.", "tanimTr": "Güneş takvimine ilişkin.", "ornek": "تقویم شمسی ایران.", "ornekOk": "Taqvîm-e šamsî-ye Irân.", "ornekTr": "İran'ın güneş takvimi."},
  {"k": "فروردین", "ok": "farvardîn", "t": "isim", "tr": "Farvardin", "tanim": "نخستین ماه سال شمسی ایران.", "tanimTr": "İran güneş takvimine göre yılın ilk ayı.", "ornek": "فروردین بهار است.", "ornekOk": "Farvardîn bahâr ast.", "ornekTr": "Farvardin bahar."},
  {"k": "اردیبهشت", "ok": "ordîbehešt", "t": "isim", "tr": "Ordibehişt", "tanim": "دومین ماه سال شمسی.", "tanimTr": "Yılın ikinci ayı.", "ornek": "اردیبهشت گرم است.", "ornekOk": "Ordîbehešt garm ast.", "ornekTr": "Ordibehişt sıcak."},
  {"k": "خرداد", "ok": "ḫordâd", "t": "isim", "tr": "Hordad", "tanim": "سومین ماه سال شمسی.", "tanimTr": "Yılın üçüncü ayı.", "ornek": "خرداد روز بلند است.", "ornekOk": "Ḫordâd ruz-e boland ast.", "ornekTr": "Hordad'da gündüz uzun."},
  {"k": "تیر", "ok": "tîr", "t": "isim", "tr": "Tir", "tanim": "چهارمین ماه سال شمسی.", "tanimTr": "Yılın dördüncü ayı.", "ornek": "تیر ماه گرم است.", "ornekOk": "Tîr-e mâh garm ast.", "ornekTr": "Tir ayı sıcak."},
  {"k": "مرداد", "ok": "mordâd", "t": "isim", "tr": "Mordad", "tanim": "پنجمین ماه سال شمسی.", "tanimTr": "Yılın beşinci ayı.", "ornek": "مرداد ماه تعطیل است.", "ornekOk": "Mordâd-e mâh ta'tîl ast.", "ornekTr": "Mordad'da tatil var."},
  {"k": "شهریور", "ok": "šahrîvar", "t": "isim", "tr": "Şehrivar", "tanim": "ششمین ماه سال شمسی.", "tanimTr": "Yılın altıncı ayı.", "ornek": "شهریور، پایان تابستان.", "ornekOk": "Šahrîvar, pâyân-e tâbestân.", "ornekTr": "Şehrivar, yazın sonu."},
  {"k": "آبان", "ok": "âbân", "t": "isim", "tr": "Aban", "tanim": "هشتمین ماه سال شمسی.", "tanimTr": "Yılın sekizinci ayı.", "ornek": "آبان ماه باران دارد.", "ornekOk": "Âbân-e mâh bârân dârad.", "ornekTr": "Aban'da yağmur var."},
  {"k": "آذر", "ok": "âẕar", "t": "isim", "tr": "Azer", "tanim": "نهمین ماه سال شمسی.", "tanimTr": "Yılın dokuzuncu ayı.", "ornek": "آذر ماه سرد است.", "ornekOk": "Âẕar-e mâh sard ast.", "ornekTr": "Azer ayı soğuk."},
  {"k": "دی", "ok": "dey", "t": "isim", "tr": "Dey", "tanim": "دهمین ماه سال شمسی.", "tanimTr": "Yılın onuncu ayı.", "ornek": "دی ماه برف دارد.", "ornekOk": "Dey-e mâh barf dârad.", "ornekTr": "Dey ayında kar var."},
  {"k": "بهمن", "ok": "bahman", "t": "isim", "tr": "Bahman", "tanim": "یازدهمین ماه سال شمسی.", "tanimTr": "Yılın on birinci ayı.", "ornek": "بهمن ماه زمستان است.", "ornekOk": "Bahman-e mâh zemestân ast.", "ornekTr": "Bahman ayı kış."},
  {"k": "اسفند", "ok": "esfand", "t": "isim", "tr": "Esfend", "tanim": "دوازدهمین و آخرین ماه سال شمسی.", "tanimTr": "Yılın on ikinci ve son ayı.", "ornek": "اسفند ماه تمام شد.", "ornekOk": "Esfand-e mâh tamâm šod.", "ornekTr": "Esfend ayı bitti."},
  {"k": "مهر", "ok": "mehr", "t": "isim", "tr": "Mehr", "tanim": "هفتمین ماه سال شمسی.", "tanimTr": "Yılın yedinci ayı.", "ornek": "مهر ماه پاییز است.", "ornekOk": "Mehr-e mâh pâyiz ast.", "ornekTr": "Mehr ayı sonbahar."},
  {"k": "اول", "ok": "avval", "t": "sıfat", "tr": "birinci", "tanim": "شماره‌ی یک در ترتیب.", "tanimTr": "Sıralamada bir numara.", "ornek": "روز اول سال.", "ornekOk": "Ruz-e avval-e sâl.", "ornekTr": "Yılın ilk günü."},
  {"k": "سوم", "ok": "sevom", "t": "sıfat", "tr": "üçüncü", "tanim": "شماره‌ی سه در ترتیب.", "tanimTr": "Sıralamada üç numara.", "ornek": "سوم خرداد.", "ornekOk": "Sevom-e Ḫordâd.", "ornekTr": "Hordad'ın üçü."},
  {"k": "حاضر", "ok": "ḩâżer", "t": "sıfat", "tr": "hazır", "tanim": "آماده و در محل.", "tanimTr": "Hazır ve yerinde olan.", "ornek": "من حاضر هستم.", "ornekOk": "Man ḩâżer hastam.", "ornekTr": "Ben hazırım."},
  {"k": "سالروز", "ok": "sâlruz", "t": "isim", "tr": "yıl dönümü", "tanim": "روز تکرار یک رویداد در هر سال.", "tanimTr": "Bir olayın her yıl tekrarlanan günü.", "ornek": "سالروز ازدواج ما.", "ornekOk": "Sâlruz-e ezdevâj-e mâ.", "ornekTr": "Evlilik yıl dönümümüz."}],

 "hikaye": {"baslik": "Yeni Takvim", "baslikTr": "Yeni Takvim", "paragraflar": [
  ["امروز اول فروردین است و تقویم تازه‌ای روی دیوار آویزان کرده‌ام. این تقویم هم هجری است و هم شمسی. مادرم گفت: «سال نو مبارک! امسال می‌خواهیم خانه را تمیز کنیم.» من خندیدم و گفتم که اول سال، کمی کار و کمی آرامش خوب است.",
   "Bugün Farvardin'ın birincisi ve duvara yeni bir takvim astım. Bu takvim hem Hicrî hem Şemsî. Annem, «Yeni yılınız kutlu olsun! Bu yıl evi temizleyeceğiz» dedi. Güldüm ve yılın başında biraz iş, biraz huzur iyi olur dedim."],
  ["قرار ما برای دیدن یک فیلم، سوم اردیبهشت بود. دوستم گفت: «آن روز را حتماً یادداشت کن.» من حاضر شدم و روز را در تقویم علامت زدم. روز موعد، ساعت هفت شب، جلوی سینما منتظر او ماندم و دلم برای فیلم لحظه‌شماری می‌کرد.",
   "Bir film izlemek için randevumuz üçüncü Ordibehişt'ti. Arkadaşım, «O günü mutlaka not al» dedi. Ben hazır oldum ve günü takvimde işaretledim. Randevu günü, saat yedide sinemanın önünde onu bekledim ve film için içim içime sığmıyordu."],
  ["او کمی دیرتر آمد و گفت که ترافیک سنگین بوده. ما با هم بلیت خریدیم و وارد سالن شدیم. فیلم درباره‌ی یک خانواده‌ی ایرانی بود که در خرداد ماه به شهری کوچک نقل مکان می‌کردند و از همان روز، زندگی تازه‌ای را شروع می‌کردند.",
   "Biraz geç geldi ve trafiğin çok yoğun olduğunu söyledi. Birlikte bilet alıp salona girdik. Film, Hordad ayında küçük bir kente taşınan bir İran ailesini anlatıyordu ve aile o günden itibaren yeni bir hayata başlıyordu."],
  ["بعد از فیلم، به کافه‌ای رفتیم و درباره‌ی تیر ماه و تعطیلات تابستان حرف زدیم. دوستم گفت که مرداد ماه به شمال می‌رود و شهریور ماه دوباره به دانشگاه برمی‌گردد. من هم گفتم که آبان ماه، برای تولد مادرم، به خانه‌ی ما بیاید.",
   "Filmden sonra bir kafeye gittik ve Tir ayı ile yaz tatili hakkında konuştuk. Arkadaşım Mordad'da kuzeye gideceğini, Şehrivar'da da yeniden üniversiteye döneceğini söyledi. Ben de Aban ayında annemin doğum günü için evimize gelmesini istedim."],
  ["چند روز بعد، در تقویم آذر ماه را پیدا کردم و یادم آمد که بهمن ماه هم سالروز ازدواج پدر و مادرم است. این‌ها تاریخ‌هایی هستند که برای خانواده مهم‌اند. دی ماه هم هوا خیلی سرد می‌شود، پس باید لباس گرم بخریم.",
   "Birkaç gün sonra takvimde Azer ayını buldum ve Bahman'ın annemle babamın evlilik yıl dönümü olduğunu hatırladım. Bunlar ailemiz için önemli tarihler. Dey ayında hava çok soğuk oluyor, bu yüzden sıcak giysi almalıyız."],
  ["در پایان سال، اسفند ماه را با شادی گذراندیم. ما تقویم سال را دوباره نگاه کردیم و دیدیم که هر ماه یک قرار یا یک خاطره داشته‌ایم. مهر ماه، اولین ماه پاییز، هم بهترین زمان برای شروع کار جدید است. این‌گونه، یک سال کامل را با برنامه و امید زندگی کردم.",
   "Yılın sonunda Esfend ayını sevinçle geçirdik. Yılın takvimine yeniden baktık ve her ayda bir randevumuz ya da bir anımız olduğunu gördük. Sonbaharın ilk ayı olan Mehr, yeni bir işe başlamak için de en güzel zaman. Böylece bir yılı planla ve umutla yaşadım."],
  ["در بهار، وقتی روزها بلندتر شد، با دوستم به پارک رفتیم و درباره‌ی برنامه‌های سال بعد حرف زدیم. او گفت که خرداد ماه می‌خواهد کلاس زبان ثبت‌نام کند. من هم گفتم که تیر ماه با هم به کوه می‌رویم. ما هر دو خندیدیم و تقویم کوچکی را در کیفم گذاشتم. هر ماه برای من یک داستان کوچک است و هر داستان، روزی خاص را در ذهنم زنده می‌کند.",
   "İlkbaharda günler uzayınca arkadaşımla parka gidip gelecek yılın planları hakkında konuştuk. Hordad ayında bir dil kursuna yazılmak istediğini söyledi. Ben de Tir ayında birlikte dağa çıkacağımızı ekledim. İkimiz de güldük ve küçük takvimi çantama koydum. Her ay benim için küçük bir hikâyedir ve her hikâye zihnimde belirli bir günü canlandırır."]
 ], "sorular": [
  {"s": "راوی تقویم را کجا آویزان کرد؟", "tr": "Anlatıcı takvimi nereye astı?", "c": ["روی دیوار", "روی میز", "در کیف"], "d": 0},
  {"s": "قرار فیلم در کدام تاریخ بود؟", "tr": "Film randevusu hangi tarihteydi?", "c": ["سوم اردیبهشت", "اول فروردین", "اول آذر"], "d": 0},
  {"s": "دوستش گفت که آبان ماه چه کند؟", "tr": "Arkadaşı Aban ayında ne yapmasını istedi?", "c": ["به خانه‌ی ما بیاید", "به شمال برود", "به دانشگاه برگردد"], "d": 0},
  {"s": "بهمن ماه برای خانواده چه روزی است؟", "tr": "Bahman ayı aile için hangi gün?", "c": ["سالروز ازدواج پدر و مادر", "روز تولد برادر", "روز سفر"], "d": 0},
  {"s": "چه ماهی برای شروع کار جدید بهترین است؟", "tr": "Yeni bir işe başlamak için hangi ay en iyisi?", "c": ["مهر ماه", "تیر ماه", "دی ماه"], "d": 0},
  {"s": "راوی درباره‌ی دی ماه چه گفت؟", "tr": "Anlatıcı Dey ayı hakkında ne dedi?", "c": ["هوا خیلی سرد است", "هوا خیلی گرم است", "برف نمی‌بارد"], "d": 0},
  {"s": "راوی کدام فیلم را دید؟", "tr": "Anlatıcı hangi filmi izledi?", "c": ["فیلم یک خانواده‌ی ایرانی", "فیلم کودکان", "فیلم ورزشی"], "d": 0}],
  "ozet": {"tr": "Anlatıcı yeni takvimi asıyor, arkadaşıyla randevu yapıp film izliyor ve yılın aylarını, aile tarihlerini not alıyor.", "parca": ["امروز اول فروردین است", "و تقویم تازه‌ای روی دیوار آویزان کرده‌ام."], "sahte": ["سوم آذر", "هستم."]}}
}

if __name__ == "__main__":
    yaz(U)
