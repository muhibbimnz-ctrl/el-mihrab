# Ünite 3 — Elif: «a» sesi. Kaide kaynağı: İÜ AUZEF «Osmanlı Türkçesi», 2.2 Ünlülerin yazılışı
# (başta a → آ, uzatılmaz: آچمق; ortada a → ا: بایراق، قار; sonda a → ا ya da hâ-i resmiye: بابا، آرابه)
# ve Ankara Üniv. açık ders (kelimenin ilk harfi a ise آ). Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-03",
giris=dict(baslik="Pazar Yolunda",cumleler=C("""
آت قوشیور.|At koşuyor.
پازار آچیق.|Pazar açık.
بابا پاره آلدی.|Baba para aldı.
صاری آلمه طاتلی.|Sarı elma tatlı.
علی بالق آلدی.|Ali balık aldı.""")),
gramer=dict(baslik="Elif ile «a» Sesinin Yazılışı",
aciklama="<p>Türkçe kelimelerdeki <b>«a»</b> sesi <b>elif</b> ile gösterilir. Elifin kelimedeki yerine göre üç kaidesi vardır.</p><p><b>Kaide 1 — Başta:</b> Kelime «a» ile başlıyorsa <b>medli elif</b> (<span class='fa'>آ</span>) yazılır. Türkçe kelimede bu med <b>uzatma göstermez</b>: <span class='fa'>آت</span> «at», <span class='fa'>آچمق</span> «açmak» diye kısa okunur.</p><p><b>Kaide 2 — Ortada:</b> Kelimenin içindeki «a» çoğunlukla <b>elif</b> (<span class='fa'>ا</span>) ile yazılır: <span class='fa'>قار</span> «kar», <span class='fa'>طاش</span> «taş», <span class='fa'>بایراق</span> «bayrak». Bazı kelimelerde ikinci hecedeki «a» yazılmaz: <span class='fa'>بالق</span> «balık».</p><p><b>Kaide 3 — Sonda:</b> Kelime sonundaki «a» ya <b>elif</b> ile (<span class='fa'>بابا</span> «baba») ya da <b>he</b> (hâ-i resmiye) ile yazılır: <span class='fa'>قره</span> «kara», <span class='fa'>آلمه</span> «elma». Hangisinin yazılacağı kelimeye göre kalıplaşmıştır; kelimeyi okudukça öğrenilir.</p><p><b>Dikkat:</b> Arapça ve Farsça kelimelerde elif çoğu zaman <b>uzun â</b> okunur: <span class='fa'>كتاب</span> «kitâb», <span class='fa'>صاحب</span> «sâhib». Türkçe kelimelerde ise uzun ünlü yoktur.</p>",
tablolar=[dict(baslik="Kaide tablosu: «a» nerede nasıl yazılır?",satirlar=[["Yeri","Harf","Örnek","Okunuşu"],["Başta","آ","آت","at"],["Başta","آ","آچمق","açmak"],["Ortada","ا","قار","kar"],["Ortada","ا","طاش","taş"],["Ortada (yazılmayan)","—","بالق","balık"],["Sonda","ا","بابا","baba"],["Sonda","ه","قره","kara"],["Sonda","ه","آلمه","elma"]]),
 dict(baslik="Türkçe ve Arapça kelimede elif",satirlar=[["Kelime","Dil","Okunuşu","Elif"],["قار","Türkçe","kar","kısa a"],["كتاب","Arapça","kitâb","uzun â"],["آت","Türkçe","at","kısa a (med uzatmaz)"],["آدم","Arapça","âdem","uzun â"]])],
kartBaslik="Elifin üç yeri (dokun, dinle)",
kartlar=[["آ","başta: medli elif","at"],["ـا","ortada: elif","taş"],["ـا / ـه","sonda: elif ya da he","kara"]],
notlar=["<b>Medli elif uzatmaz:</b> <span class='fa'>آت</span> «ât» değil «at» okunur. Med işareti yalnız kelimenin «a» ile başladığını gösterir.","<b>Araba kelimesi</b> eski matbu metinlerde Arapça kelime gibi <span class='fa'>عربه</span> diye yazılır; okunuşu yine «araba»dır. Böyle kalıplaşmış yazılışları 9. ünitede toplu göreceğiz.","Elif hiçbir zaman sonraki harfe bitişmez: <span class='fa'>صاری</span> kelimesinde ye ayrı başlar."],
ornekler=C("""
آت|at|
آچمق|açmak|
قار|kar|
طاش|taş|
بالق|balık|
قره|kara|
آت قوشیور.|At koşuyor.
قار یاغدی.|Kar yağdı.
بو طاش آغیر.|Bu taş ağır.
قره بر قوش.|Kara bir kuş.""")),
bosluk=bosluk("""
___ قوشیور.|آت|ات|اآت|At koşuyor.
___ یاغدی.|قار|قر|كار|Kar yağdı.
بو ___ آغیر.|طاش|طش|تاش|Bu taş ağır.
بابا ___ آلدی.|پاره|پره|پارا|Baba para aldı.
صاری ___ طاتلی.|آلمه|الما|آلم|Sarı elma tatlı.
علی ___ آلدی.|بالق|بلق|بالاق|Ali balık aldı.
___ آچیق.|پازار|پزار|بازار|Pazar açık.
قاپییی ___.|آچ|اچ|آج|Kapıyı aç."""),
secim=secim("""
آت|ات|Kelime başındaki «a» medli elifle (آ) yazılır.|«At» hangisi?
آلمق|المق|Başta «a» sesi آ ile gösterilir.|«Almak» hangisi?
قار|قر|Ortadaki «a» elifle gösterilir.|«Kar» hangisi?
طاش|طش|Ortadaki «a» elifle yazılır.|«Taş» hangisi?
بابا|ببا|Ortadaki ve sondaki «a» elifle gösterilir.|«Baba» hangisi?
قره|قرا|«Kara» kelimesinin sonundaki «a» he ile kalıplaşmıştır.|«Kara» hangisi?
پاره|پار|Sondaki «a» he ile gösterilir; yazılmazsa «par» okunur.|«Para» hangisi?
آیاق|ایاق|Kelime «a» ile başladığı için medli elif yazılır.|«Ayak» hangisi?"""),
diyaloglar=[dict(baslik="Pazarda",durum="Ali babası Ahmed Efendi ile pazara gitmiş. Bir satıcıyla konuşuyorlar.",kisiler={"Ali":1,"Satıcı":3,"Ahmed Efendi":5},satirlar=D("""
Satıcı|بویورڭ افندم، نه آلیرسڭز؟|Buyurun efendim, ne alırsınız?
Ahmed Efendi|آلمه‌لر طاتلی می؟|Elmalar tatlı mı?
Satıcı|پك طاتلی، باقڭ.|Pek tatlı, bakın.|Çok tatlı, bakın.
Ali|بابا، صاری آلمه آلالم!|Baba, sarı elma alalım!
Ahmed Efendi|بر قیه صاری آلمه ویرڭ.|Bir kıyye sarı elma verin.|Bir okka (yaklaşık bir kilo) sarı elma verin.
Satıcı|باشقه بر شی؟|Başka bir şey?
Ahmed Efendi|بالق وار می؟|Balık var mı?
Satıcı|بالق یوق، قارشیده‌كی دكانده وار.|Balık yok, karşıdaki dükkânda var.
Ali|قاشیق ده آله‌جق میز؟|Kaşık da alacak mıyız?
Ahmed Efendi|اوت، آنه‌ڭ ایكی قاشیق ایستدی.|Evet, anan iki kaşık istedi.
Satıcı|بویورڭ، آلمه‌لریڭز.|Buyurun, elmalarınız.
Ali|صاغ اولڭ!|Sağ olun!"""))],
esle=esle("""
نه آلیرسڭز؟|بر قیه آلمه.
آلمه‌لر طاتلی می؟|پك طاتلی.
بالق وار می؟|قارشیده‌كی دكانده وار.
باشقه بر شی؟|ایكی قاشیق.
صاغ اولڭ!|بویورڭ.
پازار آچیق می؟|اوت، آچیق."""),
okuma=dict(baslik="الف و «a» سسی",baslikTr="Elif ve «a» Sesi",paragraflar=P("""
تركجه كلمه‌لرده «a» سسی الف ایله یازیلیر. كلمه «a» ایله باشلارسه باشه مدلی الف قونور: آت، آچمق.|Türkçe kelimelerde «a» sesi elif ile yazılır. Kelime «a» ile başlarsa başa medli elif konur: at, açmak.
كلمه‌نك اورته‌سنده‌كی «a» دخی الف ایله یازیلیر: قار، طاش، صاری.|Kelimenin ortasındaki «a» dahi elif ile yazılır: kar, taş, sarı.|Kelimenin ortasındaki «a» da elif ile yazılır: kar, taş, sarı.
كلمه‌نك صوڭنده «a» یا الف ایله یا ها ایله یازیلیر: بابا، قره، آلمه. بونلر اوقودقجه اوكرنیلیر.|Kelimenin sonunda «a» ya elif ile ya he ile yazılır: baba, kara, elma. Bunlar okudukça öğrenilir."""),
sorular=Q("""
«a» سسی هانكی حرفله یازیلیر؟|«a» sesi hangi harfle yazılır?|الف|واو|یا
كلمه «a» ایله باشلارسه باشه نه قونور؟|Kelime «a» ile başlarsa başa ne konur?|مدلی الف|نقطه|ها
«قار» كلمه‌سنده «a» نره‌ده؟|«Kar» kelimesinde «a» nerede?|اورته‌ده|باشده|یوق
صوڭده «a» نه ایله یازیلیر؟|Sonda «a» ne ile yazılır?|الف یا ها|یالڭز نقطه|واو
بونلر ناصل اوكرنیلیر؟|Bunlar nasıl öğrenilir?|اوقودقجه|اویویارق|یالڭز یازارق""")),
kur=kur("""
At koşuyor.|آت قوشیور.|صاتیور قار
Pazar açık.|پازار آچیق.|قاپالی آلمه
Sarı elma tatlı.|صاری آلمه طاتلی.|قره آغیر
Ali balık aldı.|علی بالق آلدی.|صاتدی پاره"""),
kelimeler=kelime("""
آت|at|at|isim|Türkçe|اوزرینه بینیلن حیوان|üzerine binilen hayvan|آت قوشیور.|At koşuyor.||آت آتی آتلر
آی|ay|ay|isim|Türkçe|كیجه كوكده پارلایان|gece gökte parlayan|كیجه آی دوغدی.|Gece ay doğdu.||آی
طاش|taş|taş|isim|Türkçe|سرت و آغیر بر پارچه|sert ve ağır bir parça|بو طاش آغیر.|Bu taş ağır.||طاش طاشلر طاشك
قار|kar|kar|isim|Türkçe|قیشین یاغان آق شی|kışın yağan ak şey|قار یاغدی.|Kar yağdı.||قار
پازار|pazar|pazar|isim|Farsça|آلیش ویریش یری|alışveriş yeri|پازار آچیق.|Pazar açık.||پازار پازاره پازارده
پاره|para|para|isim|Farsça|شی آلینان آقچه|şey alınan akçe|بابا پاره آلدی.|Baba para aldı.||پاره پاره‌یی
آلمه|elma|elma|isim|Türkçe|آغاجده بیتن بر میوه|ağaçta biten bir meyve|صاری آلمه طاتلی.|Sarı elma tatlı.||آلمه آلمه‌لر آلمه‌لری
قاشیق|kaşık|kaşık|isim|Türkçe|چوربه ییلن آلت|çorba yenilen alet|ایكی قاشیق آلدق.|İki kaşık aldık.||قاشیق قاشیغی
باش|baş|baş|isim|Türkçe|بدنك اڭ اوست طرفی|bedenin en üst tarafı|باشم آغریور.|Başım ağrıyor.||باش باشنده باشنی
آیاق|ayak|ayak|isim|Türkçe|اوزرینه باصیلان عضو|üzerine basılan uzuv|آیاغم یورغون.|Ayağım yorgun.||آیاق آیاقلری
بالق|balık|balık|isim|Türkçe|صوده یاشایان حیوان|suda yaşayan hayvan|علی بالق آلدی.|Ali balık aldı.||بالق بالقلر
عربه|araba|araba|isim|Türkçe|تكرلكلی تاشیت|tekerlekli taşıt|عربه قاپینك اوكنده.|Araba kapının önünde.||عربه عربه‌یه
آچمق|açmak|açmak|fiil|Türkçe|قاپالی شیئی آچیق ایتمك|kapalı şeyi açık etmek|قاپییی آچ.|Kapıyı aç.||آچمق آچدی آچیق
آلمق|almak|almak|fiil|Türkçe|پاره ویروب بر شیئی اله كچیرمك|para verip bir şeyi ele geçirmek|بابا بالق آلدی.|Baba balık aldı.||آلمق آلدی آلدیلر
باقمق|bakmak|bakmak|fiil|Türkçe|كوزله كورمكه چالیشمق|gözle görmeğe çalışmak|علی آلمه‌لره باقدی.|Ali elmalara baktı.||باقمق باقدی
قالمق|kalmak|kalmak|fiil|Türkçe|بر یرده بولونمق|bir yerde bulunmak|پاره قالمادی.|Para kalmadı.||قالمق قالدی قالمادی قالمامشدی
صاری|sarı|sarı|sıfat|Türkçe|آلتون رنكنده|altın renginde|صاری آلمه طاتلی.|Sarı elma tatlı.||صاری
قره|kara|kara, siyah|sıfat|Türkçe|آقك ضدی|akın zıddı|قره بر كدی.|Kara bir kedi.||قره
طاتلی|tatlı|tatlı|sıfat|Türkçe|شكر كبی آغزه خوش كلن|şeker gibi ağza hoş gelen|آلمه‌لر طاتلی.|Elmalar tatlı.||طاتلی
آغیر|ağır|ağır|sıfat|Türkçe|یڭیل اولمایان|yeğni olmayan|بو طاش آغیر.|Bu taş ağır.|Bu taş ağır (hafif olmayan).|آغیر"""),
hikaye=dict(baslik="پازار كونی",baslikTr="Pazar Günü",paragraflar=P("""
پازار كونی صباح احمد افندی علی‌یه: «هایدی اوغلم، پازاره كیده‌لم.» دیدی. علی سویندی، قاپییی آچدی.|Pazar günü sabah Ahmed Efendi Ali'ye: «Haydi oğlum, pazara gidelim.» dedi. Ali sevindi, kapıyı açtı.
دیشاریده قار یاغیوردی. یوللرده بر عربه و بر قره آت واردی. آت آغیر بر یوك چكیوردی.|Dışarıda kar yağıyordu. Yollarda bir araba ve bir kara at vardı. At ağır bir yük çekiyordu.
پازارده هر شی واردی. علی صاری آلمه‌لره باقدی. صاتیجی: «بونلر پك طاتلی.» دیدی.|Pazarda her şey vardı. Ali sarı elmalara baktı. Satıcı: «Bunlar pek tatlı.» dedi.
احمد افندی پاره ویردی، بر قیه آلمه آلدی. صوكره بالقجی‌یه كیتدیلر و ایكی بالق آلدیلر.|Ahmed Efendi para verdi, bir kıyye elma aldı. Sonra balıkçıya gittiler ve iki balık aldılar.
علی بر دكانده ایكی قاشیق كوردی: «بابا، آنه‌م قاشیق ایستدی.» دیدی. اونلری ده آلدیلر.|Ali bir dükkânda iki kaşık gördü: «Baba, annem kaşık istedi.» dedi. Onları da aldılar.
دونوشده علینك آیاقلری یورولدی. یولده بر طاشك اوستنده اوطوردی. باشنی قالدیردی، كوكده آی واردی.|Dönüşte Ali'nin ayakları yoruldu. Yolda bir taşın üstünde oturdu. Başını kaldırdı, gökte ay vardı.
اوه كلدكلرنده پاره قالمامشدی، فقط سپتلری طولی ایدی. علی: «پازار پك كوزل!» دیدی.|Eve geldiklerinde para kalmamıştı, fakat sepetleri dolu idi. Ali: «Pazar pek güzel!» dedi."""),
sorular=Q("""
احمد افندی علی‌یه نه دیدی؟|Ahmed Efendi Ali'ye ne dedi?|پازاره كیده‌لم|مكتبه كیت|اوطور
دیشاریده نه یاغیوردی؟|Dışarıda ne yağıyordu?|قار|یاغمور|طاش
آت نه چكیوردی؟|At ne çekiyordu?|آغیر بر یوك|بر قایق|بر سفره
علی هانكی آلمه‌لره باقدی؟|Ali hangi elmalara baktı?|صاری|قره|قیرمزی
قاچ بالق آلدیلر؟|Kaç balık aldılar?|ایكی|بش|بر
علی یولده نره‌ده اوطوردی؟|Ali yolda nerede oturdu?|بر طاشك اوستنده|عربه‌ده|آتك اوستنده
اوه كلدكلرنده نه قالمامشدی؟|Eve geldiklerinde ne kalmamıştı?|پاره|آلمه|بالق"""),
ozet=dict(tr="Ali babasıyla pazara gitti; elma, balık ve kaşık aldılar.",parca="علی باباسیله پازاره كیتدی و آلمه، بالق، قاشیق آلدیلر.".split(),sahte=["مكتبه","صاتدیلر"])))
yaz(U)
