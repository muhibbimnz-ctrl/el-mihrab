# B2 Ünite 19 — İran Sineması (eleştiri dili: güçlü/zayıf yön, ölçülü övgü ve eleştiri, «گرچه … اما»، «اگر … بهتر می‌شد»، «بیش از آنکه … »، «… را به تصویر می‌کشد»، «از … برخوردار است»، «جای کار دارد»)
# Not: «به نظر من / از دیدگاهِ / به عقیدهٔ» B2+ 1. ünitenin konusu olduğu için burada ana konu yapılmadı.
# Kaynak kontrolü: Mecid Mecidî «Bacheha-ye Âsemân» (Cennetin Çocukları, 1997) Oscar'a aday gösterilen ilk İran filmi, «Hayat Güzeldir»e kaybetti;
#   Asgar Ferhâdî «Codâyi-ye Nâder az Simin» (Bir Ayrılık) 2012'de İran'ın ilk Oscar'ı (en iyi yabancı film), özgün senaryo dalında da aday;
#   «Forušande» (Satıcı) da Oscar kazandı; Abbas Kiyârostamî «Ta'm-e Gilâs» 1997 Cannes Altın Palmiye (Wikipedia, BFI, AP 26.02.2012, Iranica Cinema).
#   Cennetin Çocukları'nın konusu kısaca anlatıldı (alıntı yok). Kiyârostamî filminin konusu verilmedi.
#   Okul dergisi, kişiler ve eleştiri yazısı kurgudur.
# Çalıştır: python3 tools/farsca/b2_19.py  →  data/farsca-ders/b2-19.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "b2-19",
"giris": {"baslik": "Bir Film Nasıl Eleştirilir?", "cumleler": [
 ["نقد فیلم فقط گفتن «خوب بود» یا «بد بود» نیست.", "Naqd-e film faqat goftan-e «ḫub bud» yâ «bad bud» nist.", "Film eleştirisi sadece «iyiydi» ya da «kötüydü» demek değildir."],
 ["منتقد نقطهٔ قوت و نقطهٔ ضعف فیلم را با دلیل نشان می~دهد.", "Montaqed noqte-ye qovvat va noqte-ye za'f-e film râ bâ dalil neşân midahad.", "Eleştirmen filmin güçlü ve zayıf yönünü gerekçeyle gösterir."],
 ["فیلم «بچه~های آسمان» زندگی ساده~ای را صادقانه به تصویر می~کشد.", "Film-e «Baççehâ-ye Âsemân» zendegi-ye sâdei râ sâdeqâne be tasvir mikešad.", "«Cennetin Çocukları» sade bir hayatı içtenlikle resmeder."],
 ["گرچه ریتم فیلم کمی کند است، اما پایان~بندی~اش بسیار قوی است.", "Garçe ritm-e film kami kond ast, ammâ pâyânbandiyaş besyâr qavi ast.", "Filmin ritmi biraz yavaş olsa da sonu çok güçlü."],
 ["اگر موسیقی متن کمتر بود، فیلم بهتر می~شد.", "Agar musiqi-ye matn kamtar bud, film behtar mişod.", "Film müziği daha az olsaydı film daha iyi olurdu."],
 ["این فیلم بیش از آنکه سرگرم کند، آدم را به فکر وامی~دارد.", "In film biş az ânke sargarm konad, âdam râ be fekr vâmidârad.", "Bu film eğlendirmekten çok insanı düşündürür."]]},
"gramer": {
 "baslik": "Eleştiri Dili",
 "aciklama": "İyi bir eleştiri ölçülüdür: övgüyü de kusuru da <b>gerekçeyle</b> ve <b>derecelendirerek</b> söyler.<br><br><b>1. Güçlü ve zayıf yön:</b> <span class='fa'>نقطهٔ قوتِ فیلم … است</span>، <span class='fa'>نقطهٔ ضعفِ آن …</span>، <span class='fa'>فیلم از … برخوردار است</span> (… sahiptir), <span class='fa'>… جای کار دارد</span> (… geliştirilebilir).<br><b>2. Derecelendirme (zarflar):</b> <span class='fa'>بسیار، به~شدت، کاملاً</span> (çok, tamamen) — <span class='fa'>نسبتاً، تا حدی، کمی</span> (oldukça, bir ölçüde, biraz) — <span class='fa'>نه چندان</span> (pek … değil): <span class='fa'>بازی~ها نه چندان باورپذیر است</span>.<br><b>3. Dengeli cümle:</b> <span class='fa'>گرچه / هرچند … ، اما …</span> (B2-01), <span class='fa'>با وجود …</span>; <span class='fa'>از یک سو … از سوی دیگر …</span>.<br><b>4. Gerçek dışı öneri:</b> <span class='fa'>اگر … کوتاه~تر بود، … بهتر می~شد</span> (… olsaydı daha iyi olurdu) — eleştirmenin en kibar kalıbı.<br><b>5. Karşılaştırarak değerlendirme:</b> <span class='fa'>بیش از آنکه … ، …</span> (…-den çok …), <span class='fa'>نه … بلکه …</span>.<br><b>6. Filmi anlatma fiilleri:</b> <span class='fa'>… را به تصویر می~کشد</span> (resmeder), <span class='fa'>روایت می~کند</span> (anlatır), <span class='fa'>با … روبه~رو هستیم</span> (… ile karşı karşıyayız), <span class='fa'>فیلم حول … می~چرخد</span> (film … etrafında döner).<br><b>7. Değerlendirme sıfatları:</b> olumlu <span class='fa'>ستودنی، درخشان، باورپذیر، صادقانه، عمیق</span>; olumsuz <span class='fa'>کلیشه~ای، سطحی، اغراق~آمیز، کُند</span>.",
 "tablolar": [
  {"baslik": "Sert → ölçülü", "satirlar": [
   ["Sert", "Ölçülü", "Türkçe"],
   ["بازی~ها بد بود.", "بازی~ها نه چندان باورپذیر بود.", "Oyunculuklar pek inandırıcı değildi."],
   ["فیلم خسته~کننده است.", "ریتم فیلم تا حدی کند است.", "Filmin ritmi bir ölçüde yavaş."],
   ["پایانش مزخرف بود.", "پایان~بندی جای کار دارد.", "Final geliştirilebilir."],
   ["موسیقی زیادی بود.", "اگر موسیقی کمتر بود، فیلم بهتر می~شد.", "Müzik daha az olsaydı film daha iyi olurdu."]],
   "renk": ["", "o", ""]},
  {"baslik": "Eleştiri sözlüğü", "satirlar": [
   ["Unsur", "Farsça", "Türkçe"],
   ["Senaryo", "فیلمنامه", "senaryo"],
   ["Kamera", "فیلمبرداری", "görüntü yönetimi"],
   ["Kurgu", "تدوین", "kurgu"],
   ["Karakter", "شخصیت~پردازی", "karakter yaratımı"],
   ["Final", "پایان~بندی", "final, son"],
   ["Müzik", "موسیقی متن", "film müziği"]],
   "renk": ["o", "", ""]}],
 "kartBaslik": "Eleştiri Kalıpları (dokun, dinle)",
 "kartlar": [
  ["نقطهٔ قوت", "güçlü yön", "نقطهٔ قوت"],
  ["نقطهٔ ضعف", "zayıf yön", "نقطهٔ ضعف"],
  ["جای کار دارد", "geliştirilebilir", "جای کار دارد"],
  ["به تصویر می~کشد", "resmeder", "به تصویر می~کشد"],
  ["نه چندان", "pek … değil", "نه چندان"],
  ["باورپذیر", "inandırıcı", "باورپذیر"],
  ["کلیشه~ای", "klişe", "کلیشه~ای"]],
 "notlar": [
  "<b>İran sinemasının dünyadaki yeri:</b> Kiyârostamî'nin «Kirazın Tadı» 1997'de Cannes'da Altın Palmiye aldı. Mecidî'nin «Cennetin Çocukları» Oscar'a aday gösterilen ilk İran filmi oldu. Ferhâdî'nin «Bir Ayrılık»ı 2012'de İran'a ilk Oscar'ı kazandırdı; «Satıcı» da ödül aldı.",
  "<b>«به تصویر کشیدن»:</b> Kelime kelime «resme çekmek»; sinemada ve edebiyatta «canlandırmak, resmetmek» anlamında çok kullanılır.",
  "<b>Eleştiri ahlakı:</b> İranlı eleştirmenler sık sık <span class='fa'>نقد منصفانه</span> (insaflı eleştiri) der: önce emeği takdir et, sonra kusuru gerekçesiyle söyle."],
 "ornekler": [
  ["نقطهٔ قوت فیلم بازی طبیعی کودکان است.", "Noqte-ye qovvat-e film bâzi-ye tabi'i-ye kudakân ast.", "Filmin güçlü yönü çocukların doğal oyunculuğudur."],
  ["فیلمبرداری از نوری زیبا برخوردار است.", "Filmbardâri az nur-e zibâyi barḫordâr ast.", "Görüntü yönetimi güzel bir ışığa sahip."],
  ["فیلمنامه در نیمهٔ دوم جای کار دارد.", "Filmnâme dar nime-ye dovvom câ-ye kâr dârad.", "Senaryo ikinci yarıda geliştirilebilir."],
  ["شخصیت پدر نه چندان باورپذیر است.", "Şaḫsiyat-e pedar na çandân bâvarpazir ast.", "Baba karakteri pek inandırıcı değil."],
  ["گرچه داستان ساده است، اما روایت آن عمیق است.", "Garçe dâstân sâde ast, ammâ revâyat-e ân amiq ast.", "Hikâye sade olsa da anlatımı derin."],
  ["اگر تدوین سریع~تر بود، ریتم فیلم بهتر می~شد.", "Agar tadvin sari'tar bud, ritm-e film behtar mişod.", "Kurgu daha hızlı olsaydı filmin ritmi daha iyi olurdu."],
  ["این فیلم بیش از آنکه داستان بگوید، حال و هوا می~سازد.", "In film biş az ânke dâstân beguyad, hâl o havâ misâzad.", "Bu film hikâye anlatmaktan çok atmosfer kurar."],
  ["فیلم فقر را بدون اغراق به تصویر می~کشد.", "Film faqr râ bedun-e eqrâq be tasvir mikešad.", "Film yoksulluğu abartısız resmeder."],
  ["پایان~بندی فیلم کلیشه~ای و قابل پیش~بینی بود.", "Pâyânbandi-ye film kelişeyi va qâbel-e pişbini bud.", "Filmin finali klişe ve tahmin edilebilirdi."],
  ["کفش در این فیلم نماد فقر و محبت است.", "Kafş dar in film namâd-e faqr va mahabbat ast.", "Bu filmde ayakkabı yoksulluğun ve sevginin simgesidir."]]},
"bosluk": [
 {"s": "نقطهٔ ___ فیلم بازی درخشان بازیگر نوجوان است.", "c": ["قوت", "ضعف", "پایان"], "d": 0, "tr": "Filmin güçlü yönü genç oyuncunun parlak oyunculuğudur."},
 {"s": "فیلمنامه در بخش پایانی ___ کار دارد.", "c": ["جای", "جایی", "جا"], "d": 0, "tr": "Senaryo son bölümde geliştirilebilir."},
 {"s": "___ ریتم فیلم کند است، اما تماشاگر خسته نمی~شود.", "c": ["گرچه", "چون", "اگر"], "d": 0, "tr": "Filmin ritmi yavaş olsa da izleyici sıkılmaz."},
 {"s": "اگر فیلم کوتاه~تر ___، تأثیر بیشتری داشت.", "c": ["بود", "باشد", "است"], "d": 0, "tr": "Film daha kısa olsaydı daha etkili olurdu."},
 {"s": "فیلم زندگی یک خانوادهٔ فقیر را به تصویر ___.", "c": ["می~کشد", "می~دهد", "می~زند"], "d": 0, "tr": "Film yoksul bir ailenin hayatını resmeder."},
 {"s": "بازی پدر ___ چندان باورپذیر نیست.", "c": ["نه", "هم", "بلکه"], "d": 0, "tr": "Babanın oyunculuğu pek inandırıcı değil."},
 {"s": "«طعم گیلاس» در سال ۱۹۹۷ ___ کن را برد.", "c": ["نخل طلای", "اسکار", "سیمرغ"], "d": 0, "tr": "«Kirazın Tadı» 1997'de Cannes Altın Palmiyesi'ni kazandı."},
 {"s": "«بچه~های آسمان» اولین فیلم ایرانی بود که ___ اسکار شد.", "c": ["نامزد", "برندهٔ", "منتقد"], "d": 0, "tr": "«Cennetin Çocukları» Oscar'a aday gösterilen ilk İran filmiydi."}],
"secim": [
 {"c": ["فیلم از بازی~های خوبی برخوردار است.", "فیلم بازی~های خوبی برخوردار است."], "d": 0, "neden": "از … برخوردار بودن"},
 {"c": ["اگر کوتاه~تر بود، بهتر می~شد.", "اگر کوتاه~تر باشد، بهتر می~شد."], "d": 0, "neden": "Gerçek dışı: بود … می~شد"},
 {"c": ["نه چندان باورپذیر است.", "نه چندان باورپذیر نیست. (pek değil anlamında)"], "d": 0, "neden": "نه چندان + olumlu fiil"},
 {"c": ["گرچه کند است، اما زیباست.", "گرچه کند است، بلکه زیباست."], "d": 0, "neden": "گرچه … اما"},
 {"c": ["زندگی را به تصویر می~کشد.", "زندگی را به تصویر می~دهد."], "d": 0, "neden": "Kalıp: به تصویر کشیدن"},
 {"c": ["بیش از آنکه سرگرم کند، می~آموزد.", "بیش از آنکه سرگرم کرد، می~آموزد."], "d": 0, "neden": "بیش از آنکه + istek kipi"},
 {"c": ["پایان~بندی جای کار دارد.", "پایان~بندی جا کار دارد."], "d": 0, "neden": "Kalıp: جای کار دارد"},
 {"c": ["نقطهٔ قوت فیلم", "نقطه قوت~های فیلم"], "d": 0, "neden": "نقطهٔ + isim (izafe)"}],
"diyaloglar": [
 {"baslik": "Film Gecesi (Zehra ve Ali)", "durum": "Ailece «Cennetin Çocukları»nı izlediler. Zehra okul dergisi için eleştiri yazacak ve ağabeyiyle konuşuyor.",
  "kisiler": {"Zehra": 2, "Ali": 1}, "satirlar": [
  ["Zehra", "علی، می~دانستی اسم بچه~های فیلم هم علی و زهراست؟", "Ali, midânesti esm-e baççehâ-ye film ham Ali va Zahrâst?", "Ali, filmdeki çocukların adlarının da Ali ve Zehra olduğunu biliyor muydun?"],
  ["Ali", "(می~خندد) بله! ولی آن علی کفش خواهرش را گم کرد. من هیچ~وقت کفش تو را گم نکردم.", "(Mi-ḫandad) Bale! Vali ân Ali kafş-e ḫâharaş râ gom kard. Man hiçvaqt kafş-e to râ gom nakardam.", "(Güler) Evet! Ama o Ali kız kardeşinin ayakkabısını kaybetti. Ben senin ayakkabını hiç kaybetmedim."],
  ["Zehra", "باید برای مجلهٔ مدرسه نقد بنویسم. فقط می~خواهم بنویسم «خیلی قشنگ بود».", "Bâyad barâ-ye macalle-ye madrese naqd benevisam. Faqat miḫâham benevisam «ḫeyli qaşang bud».", "Okul dergisi için eleştiri yazmalıyım. Sadece «çok güzeldi» yazmak istiyorum."],
  ["Ali", "این نقد نیست؛ این احساس است. نقطهٔ قوتش چه بود؟", "In naqd nist; in ehsâs ast. Noqte-ye qovvataş çe bud?", "Bu eleştiri değil; bu bir duygu. Güçlü yönü neydi?"],
  ["Zehra", "بازی بچه~ها. اصلاً انگار بازی نمی~کردند؛ کاملاً باورپذیر بودند.", "Bâzi-ye baççehâ. Aslan engâr bâzi nemikardand; kâmelan bâvarpazir budand.", "Çocukların oyunculuğu. Sanki hiç oynamıyorlardı; tamamen inandırıcıydılar."],
  ["Ali", "خوب شد. حالا نقطهٔ ضعف؟", "Ḫub şod. Hâlâ noqte-ye za'f?", "İyi oldu. Şimdi zayıf yön?"],
  ["Zehra", "ضعف ندارد! همه~اش خوب بود.", "Za'f nadârad! Hameaş ḫub bud.", "Zayıf yönü yok! Hepsi iyiydi."],
  ["Ali", "هیچ فیلمی بی~نقص نیست. مثلاً ریتمش چطور بود؟", "Hiç filmi binaqs nist. Masalan ritmaş çetowr bud?", "Hiçbir film kusursuz değildir. Mesela ritmi nasıldı?"],
  ["Zehra", "راستش وسط فیلم، سکانس~های رفت~وآمد با کفش کمی تکراری بود.", "Râstaş vasat-e film, sekânshâ-ye raftoâmad bâ kafş kami tekrâri bud.", "Doğrusu filmin ortasında ayakkabıyla gidip gelme sahneleri biraz tekrardı."],
  ["Ali", "پس بنویس: «گرچه ریتم فیلم در نیمهٔ دوم تا حدی کند می~شود، اما...»", "Pas benevis: «Garçe ritm-e film dar nime-ye dovvom tâ haddi kond mişavad, ammâ...»", "O zaman yaz: «Filmin ritmi ikinci yarıda bir ölçüde yavaşlasa da...»"],
  ["Zehra", "«...اما پایان~بندی~اش آدم را به گریه می~اندازد!»", "«...ammâ pâyânbandiyaş âdam râ be gerye miandâzad!»", "«...ama finali insanı ağlatıyor!»"],
  ["Ali", "عالی! و یک جمله دربارهٔ معنا: کفش در فیلم نماد چیست؟", "Âli! Va yek comle darbâre-ye ma'nâ: kafş dar film namâd-e çist?", "Harika! Bir de anlam hakkında bir cümle: ayakkabı filmde neyin simgesi?"],
  ["Zehra", "نماد فقر... و محبت. چون علی و زهرا با یک جفت کفش همدیگر را بیشتر دوست داشتند.", "Namâd-e faqr... va mahabbat. Çon Ali va Zahrâ bâ yek coft kafş hamdigar râ bištar dust dâştand.", "Yoksulluğun... ve sevginin simgesi. Çünkü Ali ile Zehra tek çift ayakkabıyla birbirlerini daha çok sevdiler."],
  ["Ali", "حالا داری نقد می~نویسی، خانم منتقد!", "Hâlâ dâri naqd minevisi, ḫânom-e montaqed!", "İşte şimdi eleştiri yazıyorsun, eleştirmen hanım!"]]},
 {"baslik": "Editör Masasında (Sara ve Zehra)", "durum": "Zehra yazısının taslağını, gazetede staj yapan Sara'ya gösteriyor. Sara düzeltmeler öneriyor.",
  "kisiler": {"Sara": 2, "Zehra": 4}, "satirlar": [
  ["Sara", "زهرا جان، متنت خوب است. فقط این جمله: «موسیقی فیلم افتضاح بود.» کمی تند نیست؟", "Zahrâ cân, matnat ḫub ast. Faqat in comle: «Musiqi-ye film eftezâh bud.» Kami tond nist?", "Zehra'cığım, metnin iyi. Sadece şu cümle: «Filmin müziği berbattı.» Biraz sert değil mi?"],
  ["Zehra", "ولی واقعاً در بعضی صحنه~ها زیادی بود.", "Vali vâqe'an dar ba'zi sahnehâ ziyâdi bud.", "Ama gerçekten bazı sahnelerde fazlaydı."],
  ["Sara", "پس همین را بنویس: «اگر موسیقی متن در صحنه~های احساسی کمتر بود، تأثیر فیلم بیشتر می~شد.»", "Pas hamin râ benevis: «Agar musiqi-ye matn dar sahnehâ-ye ehsâsi kamtar bud, ta'sir-e film bištar mişod.»", "O zaman tam bunu yaz: «Duygusal sahnelerde film müziği daha az olsaydı filmin etkisi daha fazla olurdu.»"],
  ["Zehra", "این خیلی مؤدبانه~تر است!", "In ḫeyli mo'addabânetar ast!", "Bu çok daha kibar!"],
  ["Sara", "و دقیق~تر. منتقد خوب نمی~گوید «بد»؛ می~گوید چه چیزی و چرا.", "Va daqiqtar. Montaqed-e ḫub nemiguyad «bad»; miguyad çe çizi va çerâ.", "Ve daha kesin. İyi eleştirmen «kötü» demez; neyin ve neden olduğunu söyler."],
  ["Zehra", "یک جمله هم دربارهٔ فیلمبرداری نوشته~ام: «فیلمبرداری از کوچه~های تهران زیبا بود.»", "Yek comle ham darbâre-ye filmbardâri nevešte-am: «Filmbardâri az kuçehâ-ye Tehrân zibâ bud.»", "Görüntü hakkında da bir cümle yazdım: «Tahran sokaklarının görüntüleri güzeldi.»"],
  ["Sara", "بهترش کن: «فیلمبرداری، کوچه~های جنوب تهران را بدون اغراق و با صداقت به تصویر می~کشد.»", "Behtaraş kon: «Filmbardâri, kuçehâ-ye conub-e Tehrân râ bedun-e eqrâq va bâ sedâqat be tasvir mikešad.»", "Daha iyi yap: «Görüntü yönetimi güney Tahran sokaklarını abartısız ve içtenlikle resmediyor.»"],
  ["Zehra", "وای، این جمله مثل منتقدهای واقعی است!", "Vây, in comle mesl-e montaqedhâ-ye vâqe'i ast!", "Vay, bu cümle gerçek eleştirmenler gibi!"],
  ["Sara", "یک چیز دیگر: کمی اطلاعات هم بده. این فیلم اولین فیلم ایرانی بود که نامزد اسکار شد.", "Yek çiz-e digar: kami ettelâ'ât ham bede. In film avvalin film-e Irâni bud ke nâmzad-e oskâr şod.", "Bir şey daha: biraz bilgi de ver. Bu film Oscar'a aday gösterilen ilk İran filmiydi."],
  ["Zehra", "برنده هم شد؟", "Barande ham şod?", "Kazandı da mı?"],
  ["Sara", "نه، به یک فیلم ایتالیایی باخت. اولین اسکار را «جدایی نادر از سیمین» در سال ۲۰۱۲ برد.", "Na, be yek film-e Itâliyâyi bâḫt. Avvalin oskâr râ «Codâyi-ye Nâder az Simin» dar sâl-e 2012 bord.", "Hayır, bir İtalyan filmine kaybetti. İlk Oscar'ı 2012'de «Bir Ayrılık» kazandı."],
  ["Zehra", "پس نامزد شدن هم افتخار بود.", "Pas nâmzad şodan ham efteḫâr bud.", "Demek aday olmak da bir onurdu."],
  ["Sara", "دقیقاً. حالا عنوان مقاله را بگو.", "Daqiqan. Hâlâ onvân-e maqâle râ begu.", "Aynen. Şimdi yazının başlığını söyle."],
  ["Zehra", "«یک جفت کفش، دو قلب»!", "«Yek coft kafş, do qalb»!", "«Bir çift ayakkabı, iki kalp»!"]]}],
"esle": [
 ["güçlü yön", "نقطهٔ قوت"],
 ["geliştirilebilir", "جای کار دارد"],
 ["resmeder", "به تصویر می~کشد"],
 ["klişe", "کلیشه~ای"],
 ["نخستین فیلم ایرانیِ نامزد اسکار", "بچه~های آسمان"],
 ["نخل طلای ۱۹۹۷", "طعم گیلاس"]],
"okuma": {"baslik": "سینمای ایران در جهان", "baslikTr": "Dünyada İran Sineması", "paragraflar": [
 ["سینمای ایران از دههٔ ۱۹۹۰ در جشنواره~های جهانی شناخته شد. عباس کیارستمی با فیلم~هایی که زندگی مردم عادی را ساده و شاعرانه روایت می~کردند، توجه منتقدان را جلب کرد و در سال ۱۹۹۷ با فیلم «طعم گیلاس» نخل طلای جشنوارهٔ کن را برد. منتقدان سبک او را به خاطر نماهای بلند، بازیگران غیرحرفه~ای و پایان~بندی~های باز ستودند. بسیاری از فیلم~سازان جوان ایرانی بعدها از همین شیوه الهام گرفتند و زندگی روزمره را بدون جلوه~های پرهزینه روایت کردند.",
  "İran sineması 1990'lardan itibaren dünya festivallerinde tanındı. Abbas Kiyârostamî, sıradan insanların hayatını sade ve şiirsel biçimde anlatan filmleriyle eleştirmenlerin dikkatini çekti ve 1997'de «Kirazın Tadı» ile Cannes Film Festivali'nin Altın Palmiyesi'ni kazandı. Eleştirmenler onun üslubunu uzun çekimleri, profesyonel olmayan oyuncuları ve açık uçlu finalleri nedeniyle övdü. Pek çok genç İranlı yönetmen sonradan bu yoldan ilham aldı ve gündelik hayatı pahalı efektler olmadan anlattı."],
 ["در همان سال~ها مجید مجیدی «بچه~های آسمان» را ساخت. داستان فیلم حول برادر و خواهری می~چرخد که کفش خواهر را گم کرده~اند و ناچارند با یک جفت کفش به نوبت به مدرسه بروند. این فیلم اولین فیلم ایرانی بود که نامزد جایزهٔ اسکار بهترین فیلم خارجی شد، هرچند جایزه را به یک فیلم ایتالیایی باخت. نقطهٔ قوت فیلم بازی طبیعی کودکان و نگاه صادقانهٔ آن به فقر و محبت است.",
  "Aynı yıllarda Mecid Mecidî «Cennetin Çocukları»nı çekti. Filmin hikâyesi, kız kardeşin ayakkabısını kaybeden ve tek çift ayakkabıyla sırayla okula gitmek zorunda kalan bir ağabey ile kız kardeşin etrafında döner. Bu film, en iyi yabancı film dalında Oscar'a aday gösterilen ilk İran filmiydi, ama ödülü bir İtalyan filmine kaybetti. Filmin güçlü yönü çocukların doğal oyunculuğu ve yoksulluğa ve sevgiye içten bakışıdır."],
 ["سرانجام در سال ۲۰۱۲، اصغر فرهادی با «جدایی نادر از سیمین» اولین اسکار سینمای ایران را به دست آورد. این فیلم دربارهٔ زن و شوهری است که میان ماندن و رفتن مانده~اند، و فیلمنامهٔ آن هم نامزد اسکار شد. منتقدان می~گویند قدرت فرهادی در شخصیت~پردازی است: در فیلم~های او هیچ~کس کاملاً خوب یا کاملاً بد نیست و تماشاگر خودش باید داوری کند. فرهادی بعدها با فیلم «فروشنده» بار دیگر این جایزه را برد.",
  "Nihayet 2012'de Asgar Ferhâdî «Bir Ayrılık» ile İran sinemasının ilk Oscar'ını kazandı. Bu film kalmak ile gitmek arasında kalmış bir karı koca hakkındadır ve senaryosu da Oscar'a aday gösterildi. Eleştirmenler Ferhâdî'nin gücünün karakter yaratımında olduğunu söyler: Onun filmlerinde kimse tamamen iyi ya da tamamen kötü değildir ve izleyici kendisi hüküm vermelidir. Ferhâdî sonradan «Satıcı» ile bu ödülü bir kez daha kazandı."]],
 "sorular": [
  {"s": "کیارستمی با کدام فیلم نخل طلا را برد؟", "tr": "Kiyârostamî hangi filmle Altın Palmiye'yi kazandı?", "c": ["طعم گیلاس", "بچه~های آسمان", "فروشنده"], "d": 0},
  {"s": "منتقدان کدام ویژگی سبک کیارستمی را ستودند؟", "tr": "Eleştirmenler Kiyârostamî üslubunun hangi özelliğini övdü?", "c": ["نماهای بلند و بازیگران غیرحرفه~ای", "جلوه~های ویژهٔ گران", "موسیقی پرسروصدا"], "d": 0},
  {"s": "داستان «بچه~های آسمان» حول چه می~چرخد؟", "tr": "«Cennetin Çocukları»nın hikâyesi ne etrafında döner?", "c": ["کفش گم~شدهٔ خواهر", "یک سفر دریایی", "یک جنگ"], "d": 0},
  {"s": "اولین اسکار سینمای ایران کی به دست آمد؟", "tr": "İran sinemasının ilk Oscar'ı ne zaman kazanıldı?", "c": ["۲۰۱۲", "۱۹۹۷", "۱۹۹۹"], "d": 0},
  {"s": "به گفتهٔ منتقدان، قدرت فرهادی در چیست؟", "tr": "Eleştirmenlere göre Ferhâdî'nin gücü nerede?", "c": ["شخصیت~پردازی", "صحنه~های جنگی", "موسیقی متن"], "d": 0}]},
"kur": [
 {"tr": "Filmin güçlü yönü çocukların oyunculuğudur.", "parca": ["نقطهٔ قوت", "فیلم", "بازی کودکان", "است."], "sahte": ["نقطه قوت~های", "ضعف"]},
 {"tr": "Film daha kısa olsaydı daha iyi olurdu.", "parca": ["اگر فیلم", "کوتاه~تر بود،", "بهتر", "می~شد."], "sahte": ["باشد،", "شود."]},
 {"tr": "Film yoksulluğu abartısız resmeder.", "parca": ["فیلم", "فقر را", "بدون اغراق", "به تصویر می~کشد."], "sahte": ["به تصویر می~دهد.", "با اغراق"]},
 {"tr": "Final geliştirilebilir.", "parca": ["پایان~بندی", "جای", "کار دارد."], "sahte": ["جایی", "کار ندارد."]}],
"kelimeler": [
 {"k": "فیلمبرداری", "ok": "filmbardâri", "t": "isim", "tr": "görüntü yönetimi, çekim", "tanim": "گرفتن تصویرهای فیلم با دوربین.", "tanimTr": "Filmin görüntülerini kamerayla çekme.", "ornek": "فیلمبرداری در کویر انجام شد.", "ornekOk": "Filmbardâri dar kavir ancâm şod.", "ornekTr": "Çekim çölde yapıldı."},
 {"k": "تدوین", "ok": "tadvin", "t": "isim", "tr": "kurgu, montaj; derleme", "tanim": "کنار هم گذاشتن و مرتب کردن صحنه~های فیلم.", "tanimTr": "Filmin sahnelerini bir araya getirip düzenleme.", "ornek": "تدوین فیلم شش ماه طول کشید.", "ornekOk": "Tadvin-e film şeş mâh tul kešid.", "ornekTr": "Filmin kurgusu altı ay sürdü."},
 {"k": "جشنواره", "ok": "caşnvâre", "t": "isim", "tr": "festival", "tanim": "رویدادی که در آن فیلم~ها یا آثار هنری نمایش داده می~شوند و جایزه می~گیرند.", "tanimTr": "Filmlerin ya da sanat eserlerinin gösterilip ödül aldığı etkinlik.", "ornek": "فیلم در جشنوارهٔ کن نمایش داده شد.", "ornekOk": "Film dar caşnvâre-ye Kan nemâyeş dâde şod.", "ornekTr": "Film Cannes festivalinde gösterildi.", "bicim": ["جشنواره", "جشنوارهٔ", "جشنواره~های"]},
 {"k": "اکران", "ok": "ekrân", "t": "isim", "tr": "vizyon, gösterim", "tanim": "نمایش عمومی یک فیلم در سینماها.", "tanimTr": "Bir filmin sinemalarda halka gösterilmesi.", "ornek": "فیلم از هفتهٔ بعد اکران می~شود.", "ornekOk": "Film az hafte-ye ba'd ekrân mişavad.", "ornekTr": "Film gelecek haftadan itibaren vizyona giriyor."},
 {"k": "پایان~بندی", "ok": "pâyânbandi", "t": "isim", "tr": "final, son", "tanim": "شیوه~ای که داستان یا فیلم به پایان می~رسد.", "tanimTr": "Bir hikâyenin ya da filmin bitiş biçimi.", "ornek": "پایان~بندی باز، تماشاگر را به فکر وامی~دارد.", "ornekOk": "Pâyânbandi-ye bâz, tamâşâgar râ be fekr vâmidârad.", "ornekTr": "Açık final izleyiciyi düşündürür.", "bicim": ["پایان~بندی", "پایان~بندی~اش", "پایان~بندی~های"]},
 {"k": "شخصیت~پردازی", "ok": "şaḫsiyatpardâzi", "t": "isim", "tr": "karakter yaratımı", "tanim": "ساختن و نشان دادن ویژگی~های شخصیت~های داستان.", "tanimTr": "Hikâyedeki karakterlerin özelliklerini kurma ve gösterme.", "ornek": "شخصیت~پردازی این رمان بسیار قوی است.", "ornekOk": "Şaḫsiyatpardâzi-ye in român besyâr qavi ast.", "ornekTr": "Bu romanın karakter yaratımı çok güçlü."},
 {"k": "باورپذیر", "ok": "bâvarpazir", "t": "sıfat", "tr": "inandırıcı", "tanim": "چیزی که می~توان آن را باور کرد.", "tanimTr": "İnanılabilir olan şey.", "ornek": "بازی او کاملاً باورپذیر بود.", "ornekOk": "Bâzi-ye u kâmelan bâvarpazir bud.", "ornekTr": "Oyunculuğu tamamen inandırıcıydı."},
 {"k": "کلیشه~ای", "ok": "kelişeyi", "t": "sıfat", "tr": "klişe, basmakalıp", "tanim": "تکراری و بدون تازگی.", "tanimTr": "Tekrar eden ve yeniliği olmayan.", "ornek": "دیالوگ~های فیلم کلیشه~ای بود.", "ornekOk": "Diyâloghâ-ye film kelişeyi bud.", "ornekTr": "Filmin diyalogları klişeydi."},
 {"k": "ریتم", "ok": "ritm", "t": "isim", "tr": "ritim, tempo", "tanim": "سرعت و نظم پیش رفتن موسیقی یا داستان.", "tanimTr": "Müziğin ya da hikâyenin ilerleme hızı ve düzeni.", "ornek": "ریتم فیلم در پایان تند می~شود.", "ornekOk": "Ritm-e film dar pâyân tond mişavad.", "ornekTr": "Filmin ritmi sonunda hızlanıyor.", "bicim": ["ریتم", "ریتمش"]},
 {"k": "نقطهٔ قوت", "ok": "noqte-ye qovvat", "t": "isim", "tr": "güçlü yön", "tanim": "ویژگی خوب و برجستهٔ چیزی یا کسی.", "tanimTr": "Bir şeyin ya da birinin iyi ve öne çıkan özelliği.", "ornek": "نقطهٔ قوت تیم دفاع آن است.", "ornekOk": "Noqte-ye qovvat-e tim defâ'-e ân ast.", "ornekTr": "Takımın güçlü yönü savunması.", "bicim": ["نقطهٔ قوت", "نقطهٔ قوتش"]},
 {"k": "نقطهٔ ضعف", "ok": "noqte-ye za'f", "t": "isim", "tr": "zayıf yön", "tanim": "کمبود یا عیبی که در چیزی یا کسی هست.", "tanimTr": "Bir şeyde ya da birinde bulunan eksiklik veya kusur.", "ornek": "نقطهٔ ضعف من بی~حوصلگی است.", "ornekOk": "Noqte-ye za'f-e man bihowselegi ast.", "ornekTr": "Zayıf yönüm sabırsızlık."},
 {"k": "روایت", "ok": "revâyat", "t": "isim", "tr": "anlatı, anlatım; rivayet", "tanim": "شیوهٔ تعریف کردن یک داستان؛ همچنین نقل یک خبر یا حدیث.", "tanimTr": "Bir hikâyeyi anlatma biçimi; ayrıca bir haberin ya da hadisin nakli.", "ornek": "روایت فیلم از زبان یک کودک است.", "ornekOk": "Revâyat-e film az zabân-e yek kudak ast.", "ornekTr": "Filmin anlatısı bir çocuğun ağzındandır."},
 {"k": "نماد", "ok": "namâd", "t": "isim", "tr": "simge, sembol", "tanim": "چیزی که معنای دیگری را نشان می~دهد.", "tanimTr": "Başka bir anlamı gösteren şey.", "ornek": "کبوتر نماد صلح است.", "ornekOk": "Kabutar namâd-e solh ast.", "ornekTr": "Güvercin barışın simgesidir."},
 {"k": "اقتباس", "ok": "eqtebâs", "t": "isim", "tr": "uyarlama, iktibas", "tanim": "ساختن اثری تازه بر پایهٔ یک اثر دیگر، مثلاً فیلم از روی رمان.", "tanimTr": "Başka bir eserden yeni bir eser yapma; örneğin romandan film.", "ornek": "این فیلم اقتباسی از یک داستان کوتاه است.", "ornekOk": "In film eqtebâsi az yek dâstân-e kutâh ast.", "ornekTr": "Bu film bir kısa öyküden uyarlamadır.", "bicim": ["اقتباس", "اقتباسی"]},
 {"k": "سکانس", "ok": "sekâns", "t": "isim", "tr": "sekans, sahne dizisi", "tanim": "بخشی از فیلم که چند نمای پیوسته دربارهٔ یک رویداد دارد.", "tanimTr": "Filmin bir olay hakkında birkaç ardışık çekim içeren bölümü.", "ornek": "سکانس مسابقهٔ دو هیجان~انگیز بود.", "ornekOk": "Sekâns-e mosâbeqe-ye dow hayacânangiz bud.", "ornekTr": "Koşu yarışı sekansı heyecanlıydı.", "bicim": ["سکانس", "سکانس~های"]},
 {"k": "نخل طلا", "ok": "naḫl-e talâ", "t": "isim", "tr": "Altın Palmiye", "tanim": "بالاترین جایزهٔ جشنوارهٔ فیلم کن.", "tanimTr": "Cannes Film Festivali'nin en büyük ödülü.", "ornek": "او نخل طلای کن را برد.", "ornekOk": "U naḫl-e talâ-ye Kan râ bord.", "ornekTr": "Cannes Altın Palmiyesi'ni kazandı.", "bicim": ["نخل طلا", "نخل طلای"]},
 {"k": "ستودنی", "ok": "sotudani", "t": "sıfat", "tr": "övgüye değer", "tanim": "شایستهٔ ستایش و تعریف.", "tanimTr": "Övülmeye ve takdire layık.", "ornek": "تلاش این گروه جوان ستودنی است.", "ornekOk": "Talâş-e in goruh-e cavân sotudani ast.", "ornekTr": "Bu genç ekibin çabası övgüye değer."},
 {"k": "اغراق", "ok": "eqrâq", "t": "isim", "tr": "abartı, mübalağa", "tanim": "بزرگ~تر نشان دادن چیزی از آنچه واقعاً هست.", "tanimTr": "Bir şeyi gerçekte olduğundan büyük gösterme.", "ornek": "او بدون اغراق بهترین معلم من بود.", "ornekOk": "U bedun-e eqrâq behtarin mo'allem-e man bud.", "ornekTr": "Abartısız en iyi öğretmenimdi.", "bicim": ["اغراق", "اغراق~آمیز"]},
 {"k": "سطحی", "ok": "sathi", "t": "sıfat", "tr": "yüzeysel", "tanim": "بدون عمق و دقت.", "tanimTr": "Derinliği ve dikkati olmayan.", "ornek": "نگاه فیلم به مشکل خیلی سطحی است.", "ornekOk": "Negâh-e film be moşkel ḫeyli sathi ast.", "ornekTr": "Filmin soruna bakışı çok yüzeysel."},
 {"k": "نامزد", "ok": "nâmzad", "t": "isim", "tr": "aday; nişanlı", "tanim": "کسی یا چیزی که برای جایزه یا مقامی معرفی شده است؛ همچنین کسی که قرار ازدواج گذاشته.", "tanimTr": "Bir ödül ya da makam için gösterilen kişi veya şey; ayrıca nişanlı kişi.", "ornek": "سه فیلم نامزد جایزه شدند.", "ornekOk": "Se film nâmzad-e câyeze şodand.", "ornekTr": "Üç film ödüle aday gösterildi."},
 {"k": "موسیقی متن", "ok": "musiqi-ye matn", "t": "isim", "tr": "film müziği", "tanim": "موسیقی~ای که برای یک فیلم ساخته می~شود.", "tanimTr": "Bir film için bestelenen müzik.", "ornek": "موسیقی متن این فیلم جایزه گرفت.", "ornekOk": "Musiqi-ye matn-e in film câyeze gereft.", "ornekTr": "Bu filmin müziği ödül aldı."}],
"hikaye": {"baslik": "یک جفت کفش، دو قلب", "baslikTr": "Bir Çift Ayakkabı, İki Kalp", "paragraflar": [
 ["معلم ادبیات از زهرا خواسته بود برای مجلهٔ مدرسه نقد یک فیلم ایرانی را بنویسد. خانواده جمعه شب «بچه~های آسمان» را تماشا کردند. وقتی فیلم شروع شد، زهرا و علی به هم نگاه کردند و خندیدند: اسم بچه~های فیلم هم علی و زهرا بود! داستان فیلم حول برادری می~چرخد که کفش خواهرش را گم می~کند و آن دو مجبور می~شوند با یک جفت کفش به نوبت به مدرسه بروند.",
  "Edebiyat öğretmeni Zehra'dan okul dergisi için bir İran filmi eleştirisi yazmasını istemişti. Aile cuma akşamı «Cennetin Çocukları»nı izledi. Film başlayınca Zehra ve Ali birbirine bakıp güldü: Filmdeki çocukların adları da Ali ve Zehra'ydı! Filmin hikâyesi kız kardeşinin ayakkabısını kaybeden bir ağabeyin etrafında döner; ikisi tek çift ayakkabıyla sırayla okula gitmek zorunda kalır."],
 ["در پایان فیلم، مادر اشک~هایش را پاک کرد و پدر گفت: «فقر را بدون اغراق نشان داده.» زهرا اولین جمله~اش را نوشت: «فیلم خیلی قشنگ بود.» علی خواند و گفت: «این نقد نیست؛ احساس است. منتقد باید نقطهٔ قوت و نقطهٔ ضعف را با دلیل بگوید.» زهرا کمی فکر کرد و نوشت: «نقطهٔ قوت فیلم بازی کاملاً باورپذیر کودکان است؛ گویی اصلاً جلوی دوربین نیستند.»",
  "Film bitince annesi gözyaşlarını sildi, babası da «Yoksulluğu abartısız göstermiş» dedi. Zehra ilk cümlesini yazdı: «Film çok güzeldi.» Ali okuyup dedi ki: «Bu eleştiri değil; duygu. Eleştirmen güçlü yönü ve zayıf yönü gerekçesiyle söylemeli.» Zehra biraz düşünüp yazdı: «Filmin güçlü yönü çocukların tamamen inandırıcı oyunculuğudur; sanki kameranın önünde değiller.»"],
 ["نقطهٔ ضعف سخت~تر بود. زهرا اول گفت: «ضعف ندارد!» ولی علی پرسید ریتم فیلم چطور بود. زهرا قبول کرد که سکانس~های رفت~وآمد با کفش در نیمهٔ دوم کمی تکراری است. نوشت: «گرچه ریتم فیلم در نیمهٔ دوم تا حدی کند می~شود، اما پایان~بندی~اش، با مسابقهٔ دویدن، آدم را به گریه می~اندازد.» علی دست زد: «حالا شد نقد!»",
  "Zayıf yön daha zordu. Zehra önce «Zayıf yönü yok!» dedi. Ama Ali filmin ritminin nasıl olduğunu sordu. Zehra ayakkabıyla gidip gelme sekanslarının ikinci yarıda biraz tekrar ettiğini kabul etti. Şöyle yazdı: «Filmin ritmi ikinci yarıda bir ölçüde yavaşlasa da koşu yarışıyla gelen finali insanı ağlatıyor.» Ali alkışladı: «İşte şimdi eleştiri oldu!»"],
 ["فردای آن روز زهرا متنش را به سارا نشان داد که در روزنامه کارآموز بود. سارا یک جمله را خط زد: «موسیقی فیلم افتضاح بود.» گفت: «تند است و دقیق نیست. بنویس: اگر موسیقی متن در صحنه~های احساسی کمتر بود، تأثیر فیلم بیشتر می~شد.» زهرا خندید: «چه مؤدبانه!» سارا گفت: «نقد منصفانه یعنی اول تلاش ستودنی سازندگان را ببینی، بعد عیب را با دلیل بگویی. منتقد سطحی فقط می~گوید خوب یا بد.»",
  "Ertesi gün Zehra metnini gazetede stajyer olan Sara'ya gösterdi. Sara bir cümleyi çizdi: «Filmin müziği berbattı.» «Sert ve kesin değil» dedi. «Şöyle yaz: Duygusal sahnelerde film müziği daha az olsaydı filmin etkisi daha fazla olurdu.» Zehra güldü: «Ne kibar!» Sara: «İnsaflı eleştiri, önce yapımcıların övgüye değer emeğini görmek, sonra kusuru gerekçesiyle söylemektir. Yüzeysel eleştirmen yalnızca iyi ya da kötü der» dedi."],
 ["سارا اطلاعات هم اضافه کرد: «بچه~های آسمان» اولین فیلم ایرانی بود که نامزد اسکار شد، هرچند جایزه را به یک فیلم ایتالیایی باخت. چند سال پیش از آن هم کیارستمی نخل طلای جشنوارهٔ کن را برده بود و سال~ها بعد، فرهادی اولین اسکار سینمای ایران را گرفت. زهرا پرسید: «پس چرا این فیلم این~قدر در دل مردم ماند؟» سارا گفت: «چون نه با جلوه~های گران، بلکه با صداقت روایت شده؛ هیچ چیز کلیشه~ای در آن نیست. شخصیت~پردازی ساده ولی عمیق است و تدوین آرام به ما فرصت می~دهد با بچه~ها نفس بکشیم. فیلم اقتباس از هیچ رمانی نیست؛ داستانش از دل زندگی مردم آمده.»",
  "Sara bilgi de ekledi: «Cennetin Çocukları» Oscar'a aday gösterilen ilk İran filmiydi, ödülü bir İtalyan filmine kaybetse de. Ondan birkaç yıl önce Kiyârostamî Cannes Altın Palmiyesi'ni kazanmıştı, yıllar sonra da Ferhâdî İran sinemasının ilk Oscar'ını aldı. Zehra sordu: «Peki bu film neden insanların kalbinde bu kadar kaldı?» Sara: «Çünkü pahalı efektlerle değil, içtenlikle anlatılmış; içinde klişe hiçbir şey yok. Karakter yaratımı sade ama derin, sakin kurgu da çocuklarla birlikte nefes almamıza fırsat veriyor. Film hiçbir romandan uyarlama değil; hikâyesi insanların hayatının içinden gelmiş.»"],
 ["زهرا جملهٔ آخرش را دربارهٔ معنا نوشت: «کفش در این فیلم نماد فقر است، اما نماد محبت هم هست؛ علی و زهرا با یک جفت کفش همدیگر را بیشتر دوست دارند.» بعد از فیلمبرداری هم نوشت: «فیلمبرداری، کوچه~های جنوب تهران را با صداقت به تصویر می~کشد.» عنوان مقاله را گذاشت: «یک جفت کفش، دو قلب».",
  "Zehra son cümlesini anlam hakkında yazdı: «Ayakkabı bu filmde yoksulluğun simgesidir, ama sevginin de simgesidir; Ali ile Zehra tek çift ayakkabıyla birbirlerini daha çok severler.» Görüntü yönetimi hakkında da yazdı: «Görüntü yönetimi güney Tahran sokaklarını içtenlikle resmediyor.» Yazının başlığını koydu: «Bir çift ayakkabı, iki kalp»."],
 ["مقاله در مجلهٔ مدرسه چاپ شد و معلم ادبیات زیرش نوشت: «نقدی دقیق، منصفانه و بدون اغراق.» آن شب زهرا کفش~های کهنه~اش را از کمد بیرون آورد و به علی گفت: «این~ها را به خیریه بدهیم؟ شاید یک زهرای دیگر لازمشان داشته باشد.» علی گفت: «این بهترین نقد فیلم بود؛ نقدی که آدم را عوض می~کند.» آنها تصمیم گرفتند هفتهٔ بعد، روز اکران یک فیلم تازه در سینمای محله، همراه دوستانشان کفش~ها را جمع کنند.",
  "Yazı okul dergisinde yayımlandı; edebiyat öğretmeni altına yazdı: «Titiz, insaflı ve abartısız bir eleştiri.» O gece Zehra eski ayakkabılarını dolaptan çıkarıp Ali'ye dedi ki: «Bunları hayır kurumuna verelim mi? Belki başka bir Zehra'nın ihtiyacı vardır.» Ali: «Filmin en iyi eleştirisi buydu; insanı değiştiren eleştiri.» Gelecek hafta, mahalle sinemasında yeni bir filmin vizyon gününde arkadaşlarıyla ayakkabı toplamaya karar verdiler."]],
 "sorular": [
  {"s": "معلم از زهرا چه خواسته بود؟", "tr": "Öğretmen Zehra'dan ne istemişti?", "c": ["نقد یک فیلم ایرانی برای مجلهٔ مدرسه", "خلاصهٔ یک رمان", "یک شعر"], "d": 0},
  {"s": "چرا زهرا و علی هنگام شروع فیلم خندیدند؟", "tr": "Zehra ve Ali film başlarken neden güldü?", "c": ["چون اسم بچه~های فیلم هم علی و زهرا بود.", "چون فیلم کمدی بود.", "چون کفش علی گم شده بود."], "d": 0},
  {"s": "نقطهٔ قوت فیلم از نظر زهرا چه بود؟", "tr": "Zehra'ya göre filmin güçlü yönü neydi?", "c": ["بازی باورپذیر کودکان", "موسیقی متن", "جلوه~های ویژه"], "d": 0},
  {"s": "زهرا چه چیزی را نقطهٔ ضعف دانست؟", "tr": "Zehra neyi zayıf yön saydı?", "c": ["ریتم کند در نیمهٔ دوم", "پایان~بندی", "فیلمبرداری"], "d": 0},
  {"s": "سارا جملهٔ «موسیقی فیلم افتضاح بود» را چطور اصلاح کرد؟", "tr": "Sara «Filmin müziği berbattı» cümlesini nasıl düzeltti?", "c": ["با یک جملهٔ شرطی مؤدبانه و دقیق", "آن را حذف نکرد", "آن را تندتر کرد"], "d": 0},
  {"s": "به گفتهٔ زهرا، کفش در فیلم نماد چیست؟", "tr": "Zehra'ya göre ayakkabı filmde neyin simgesi?", "c": ["فقر و محبت", "ثروت", "جنگ"], "d": 0},
  {"s": "زهرا در پایان چه تصمیمی گرفت؟", "tr": "Zehra sonunda ne karar verdi?", "c": ["کفش~ها را برای خیریه جمع کند", "فیلم دیگری بسازد", "منتقد روزنامه شود"], "d": 0}],
 "ozet": {"tr": "Zehra «Cennetin Çocukları» için ölçülü ve gerekçeli bir eleştiri yazmayı öğrendi; film onu ayakkabı bağışı yapmaya da yöneltti.", "parca": ["زهرا", "نوشتن نقدی منصفانه و مستدل", "دربارهٔ «بچه~های آسمان» را آموخت", "و فیلم او را", "به جمع کردن کفش برای خیریه کشاند."], "sahte": ["از فیلم بدش آمد", "اسکار گرفت"]}}
}

if __name__ == "__main__":
    yaz(U)
