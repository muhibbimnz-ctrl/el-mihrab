# Ünite 38 (Bölüm IV, 5) — Fiil Kökleri ve Sayılar.
# Kaynaklar: İÜ AUZEF «Osmanlı Türkçesi» 7. ünite: Farsça mastar ـدن/ـتن (دادن dâden, دانستن dânisten, گفتن güften, آفریدن âferîden);
#  fiil isimleri emir/geniş zaman köküne -e, -iş, -âr: خنده hande, گریه girye, بخشش bahşiş, نمایش nümâyiş, رفتار reftâr, دیدار dîdâr;
#  ism-i fâil -ende, -ân, -â: گوینده gûyende, جوینده cûyende, شتابان şitâbân, نازان nâzân, گویا gûyâ, بینا bînâ;
#  ism-i mef'ûl -e (geçmiş köke): آورده âverde, دیده dîde, گزیده güzîde, مرده mürde.
#  Sayılar (AUZEF ve Ankara açık ders 40491): یك yek, دو dü, سه se, چهار çehâr/çâr, پنج penc, شش şeş, هفت heft, هشت heşt, نه nüh, ده deh;
#  بیست bîst, سی sî, چهل çihil, پنجاه pencâh; صد sad, هزار hezâr. Yazım: gef ك (كوینده، كریه، كزیده). Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-38",
giris=dict(baslik="Farsça Fiilden Kelimeler",cumleler=C("""
فارسی مصدرلر دن یا تن ایله بیتر: دیدن، كفتن.|Fârisî masdarlar den ya ten ile biter: dîden, güften.|Farsça mastarlar -den ya da -ten ile biter: dîden, güften.
فعل كوكندن یڭی كلمه‌لر یاپیلیر: خنده، رفتار، بخشش.|Fiil kökünden yeni kelimeler yapılır: hande, reftâr, bahşiş.
ینده ایله یاپانی كوستریر: كوینده، جوینده.|Ende ile yapanı gösterir: gûyende, cûyende.|-ende yapanı gösterir: gûyende, cûyende.
ده ایله یاپیلانی كوستریر: دیده، كزیده.|De ile yapılanı gösterir: dîde, güzîde.|-de yapılanı gösterir: dîde, güzîde.
فارسی صایی‌لر: یك، دو، سه، چهار، پنج.|Fârisî sayılar: yek, dü, se, çehâr, penc.|Farsça sayılar: yek, dü, se, çehâr, penc.
كمال بك بو آقشام فارسی‌نڭ صوڭ درسنی ویردی.|Kemal Bey bu akşam Fârisînin son dersini verdi.|Kemal Bey bu akşam Farsçanın son dersini verdi.""")),
gramer=dict(baslik="Farsça Fiil Kökleri ve Sayılar",
aciklama="<p><b>Mastar:</b> Farsça mastar <span class='fa'>ـدن</span> ya da <span class='fa'>ـتن</span> ile biter: <span class='fa'>دیدن</span> dîden (görmek), <span class='fa'>كفتن</span> güften (söylemek), <span class='fa'>دادن</span> dâden (vermek). Mastarın sonundaki <span class='fa'>ن</span> atılınca <b>geçmiş kökü</b> kalır: <span class='fa'>دید</span> dîd. Ayrıca bir <b>emir kökü</b> vardır: <span class='fa'>بین</span> bîn (gör), <span class='fa'>كوی</span> gûy (söyle).</p><p><b>Fiil isimleri:</b> Köke <span class='fa'>ـه</span> (-e), <span class='fa'>ـش</span> (-iş) ya da <span class='fa'>ـار</span> (-âr) gelir: <span class='fa'>خنده</span> hande (gülüş), <span class='fa'>كریه</span> girye (ağlayış), <span class='fa'>بخشش</span> bahşiş (bağış), <span class='fa'>نمایش</span> nümâyiş (gösteriş), <span class='fa'>رفتار</span> reftâr (gidiş, davranış), <span class='fa'>دیدار</span> dîdâr (görüşme, yüz).</p><p><b>İsm-i fâil:</b> Emir köküne <span class='fa'>ـنده</span> (-ende), <span class='fa'>ـان</span> (-ân) ya da <span class='fa'>ـا</span> (-â): <span class='fa'>كوینده</span> gûyende (söyleyen), <span class='fa'>جوینده</span> cûyende (arayan), <span class='fa'>شتابان</span> şitâbân (koşan), <span class='fa'>بینا</span> bînâ (gören).</p><p><b>İsm-i mef'ûl:</b> Geçmiş köke <span class='fa'>ـه</span>: <span class='fa'>دیده</span> dîde (görülmüş; göz), <span class='fa'>كزیده</span> güzîde (seçilmiş).</p><p><b>Sayılar:</b> 1–10 <span class='fa'>یك دو سه چهار پنج شش هفت هشت نه ده</span>; 100 <span class='fa'>صد</span>, 1000 <span class='fa'>هزار</span>.</p>",
tablolar=[dict(baslik="Kökten kelimeler",satirlar=[["Ek","Ne yapar","Örnek"],["ـه / ـش / ـار","fiil ismi","خنده · بخشش · رفتار"],["ـنده","yapan","كوینده · جوینده"],["ـان","yapan (hâl)","شتابان"],["ـا","yapan (sıfat)","بینا"],["ـه (geçmiş kök)","yapılan","دیده · كزیده"]]),
 dict(baslik="Farsça sayılar",satirlar=[["Sayı","Farsça","Okunuş"],["1","یك","yek"],["2","دو","dü"],["3","سه","se"],["4","چهار","çehâr"],["5","پنج","penc"],["6","شش","şeş"],["7","هفت","heft"],["8","هشت","heşt"],["9","نه","nüh"],["10","ده","deh"],["20","بیست","bîst"],["100","صد","sad"],["1000","هزار","hezâr"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["ـدن / ـتن","mastar","dîden"],["ـنده","yapan","gûyende"],["ـه","yapılan","güzîde"],["خنده","gülüş","hande"],["هفت","yedi","heft"],["هزار","bin","hezâr"]],
notlar=["<b>Türkçede yaşayanlar:</b> bahşiş, nümâyiş, reftâr, dîdâr, çehâr-şenbe (çarşamba), penc-şenbe (perşembe), hezâr (bin; bülbül). Sayılar en çok bu birleşiklerde görülür: <span class='fa'>چهارشنبه</span>.","<b>Gef:</b> Bu derslerde gef (<span class='fa'>گ</span>) gösterilmez: <span class='fa'>كوینده</span> gûyende, <span class='fa'>كزیده</span> güzîde."],
ornekler=C("""
خنده|hande|
كریه|girye|
بخشش|bahşiş|
رفتار|reftâr|
دیدار|dîdâr|
كوینده|gûyende|
جوینده|cûyende|
شتابان|şitâbân|
بینا|bînâ|
كزیده|güzîde|""")),
bosluk=bosluk("""
كولمك: ___|خنده|كوینده|كزیده|Gülmek: hande.
آغلامق: ___|كریه|خنده|بینا|Ağlamak: girye.
سویلین: ___|كوینده|كفتار|كزیده|Söyleyen: gûyende.
آرایان: ___|جوینده|جویا|جسته|Arayan: cûyende.
قوشان، آجله ایدن: ___|شتابان|شتاب|شتافته|Koşan, acele eden: şitâbân.
كورن: ___|بینا|بیننده‌لك|دیده|Gören: bînâ.
سچیلمش: ___|كزیده|كزینده|كزین|Seçilmiş: güzîde.
بش: ___|پنج|پنجاه|هفت|Beş: penc."""),
secim=secim("""
بخشش|بخشنده|Fiil ismi: -iş.|«Bahşiş» (bağış) hangisi?
نمایش|نماینده|Fiil ismi: -iş.|«Nümâyiş» (gösteriş) hangisi?
رفتار|رونده|Fiil ismi: -âr.|«Reftâr» (davranış) hangisi?
دیدار|دیده|Fiil ismi: -âr.|«Dîdâr» (görüşme) hangisi?
یك|دو|1 = yek.|«Bir» hangisi?
سه|شش|3 = se.|«Üç» hangisi?
هفت|هشت|7 = heft.|«Yedi» hangisi?
هزار|صد|1000 = hezâr.|«Bin» hangisi?"""),
diyaloglar=[dict(baslik="Farsça Saymak",durum="Kemal Bey Farsça derslerin sonunda Ali ile sayı sayıyor.",kisiler={"Kemal Bey":3,"Ali":1},satirlar=D("""
Kemal Bey|علی، فارسی صای باقه‌لم.|Ali, Fârisî say bakalım.|Ali, Farsça say bakalım.
Ali|یك، دو، سه، چهار، پنج!|Yek, dü, se, çehâr, penc!
Kemal Bey|آفرین. یا ده؟|Aferin. Ya deh?
Ali|ده اون دیمك. صد یوز، هزار بیڭ.|Deh on demek. Sad yüz, hezâr bin.
Kemal Bey|هزار بلبل ده دیمكدر.|Hezâr bülbül de demektir.
Ali|بیڭ سسلی اولدیغی ایچون می؟|Bin sesli olduğu için mi?
Kemal Bey|بلكه. شیمدی بو كلمه: خنده.|Belki. Şimdi bu kelime: hande.
Ali|كولمك فعلندن؛ یعنی كولوش.|Gülmek fiilinden; yani gülüş.
Kemal Bey|یا كوینده؟|Ya gûyende?
Ali|سویلین. ینده یاپانی كوستریر.|Söyleyen. Ende yapanı gösterir.|Söyleyen. -ende yapanı gösterir.
Kemal Bey|كزیده؟|Güzîde?
Ali|سچیلمش؛ ده ایله یاپیلانی كوستریر!|Seçilmiş; de ile yapılanı gösterir!|Seçilmiş; -de ile yapılanı gösterir!"""))],
esle=esle("""
خنده|كولوش
كریه|آغلاییش
كوینده|سویلین
بینا|كورن
كزیده|سچیلمش
هزار|بیڭ"""),
okuma=dict(baslik="فارسی فعل كوكلری",baslikTr="Farsça Fiil Kökleri",paragraflar=P("""
فارسی مصدرلر دن یا تن ایله بیتر: دیدن، كفتن، دادن. بو مصدرلرڭ كوكلرندن عثمانلیجه‌ده چوق كلمه یاپیلمشدر.|Fârisî masdarlar den ya ten ile biter: dîden, güften, dâden. Bu masdarların köklerinden Osmanlıcada çok kelime yapılmıştır.|Farsça mastarlar -den ya da -ten ile biter: dîden, güften, dâden. Bu mastarların köklerinden Osmanlıcada çok kelime yapılmıştır.
كوكه ه، ش یا ار كلیرسه فعل اسمی اولور: خنده، كریه، بخشش، نمایش، رفتار، دیدار.|Köke he, şın ya âr gelirse fiil ismi olur: hande, girye, bahşiş, nümâyiş, reftâr, dîdâr.|Köke -e, -iş ya da -âr gelirse fiil ismi olur: hande, girye, bahşiş, nümâyiş, reftâr, dîdâr.
ینده، ان، ا یاپانی كوستریر: كوینده، جوینده، شتابان، بینا. ده ایسه یاپیلانی كوستریر: دیده، كزیده.|Ende, ân, â yapanı gösterir: gûyende, cûyende, şitâbân, bînâ. De ise yapılanı gösterir: dîde, güzîde.|-ende, -ân, -â yapanı gösterir: gûyende, cûyende, şitâbân, bînâ. -de ise yapılanı gösterir: dîde, güzîde."""),
sorular=Q("""
فارسی مصدرلر نه ایله بیتر؟|Fârisî masdarlar ne ile biter?|دن یا تن|مك یا مق|ان یا ین
خنده نه‌در؟|Hande nedir?|فعل اسمی|اسم فاعل|صایی
كوینده نه دیمكدر؟|Gûyende ne demektir?|سویلین|سویلنمش|سوز
كزیده نه دیمكدر؟|Güzîde ne demektir?|سچیلمش|سچن|سچمك
هزار قاچدر؟|Hezâr kaçtır?|بیڭ|یوز|اون""")),
kur=kur("""
Hande gülüş demektir.|خنده كولوش دیمكدر.|كریه آغلاییش
Gûyende söyleyendir.|كوینده سویلیندر.|جوینده آرایان
Yek, dü, se.|یك، دو، سه.|پنج ده
Güzîde bir kitap.|كزیده بر كتاب.|بینا شو"""),
kelimeler=kelime("""
خنده|hande|gülüş|isim|Farsça|كولوش|gülüş|یوزنده بر خنده.|Yüzünde bir hande.|Yüzünde bir gülüş.|خنده
كریه|girye|ağlayış|isim|Farsça|آغلاییش|ağlayış|كریه و خنده.|Girye ve hande.|Ağlayış ve gülüş.|كریه
بخشش|bahşiş|bağış|isim|Farsça|ویریلن هدیه|verilen hediye|بخشش ویردی.|Bahşiş verdi.||بخشش بخششدر
نمایش|nümâyiş|gösteriş|isim|Farsça|كوسترمه|gösterme|بر نمایش ایچون دكل.|Bir nümâyiş için değil.|Gösteriş için değil.|نمایش
رفتار|reftâr|davranış|isim|Farsça|طاورانیش|davranış|كوزل رفتار.|Güzel reftâr.|Güzel davranış.|رفتار رفتاری
دیدار|dîdâr|görüşme, yüz|isim|Farsça|كوروشمه|görüşme|دیدار كونی.|Dîdâr günü.|Görüşme günü.|دیدار
كوینده|gûyende|söyleyen|sıfat|Farsça|سویلین|söyleyen|سوزی كوینده‌سی.|Sözü gûyendesi.|Sözün söyleyeni.|كوینده كوینده‌سی
جوینده|cûyende|arayan|sıfat|Farsça|آرایان|arayan|علم جوینده‌سی.|İlim cûyendesi.|İlim arayan.|جوینده جوینده‌سی‌سڭ
شتابان|şitâbân|koşan, acele eden|sıfat|Farsça|قوشان|koşan|شتابان كلدی.|Şitâbân geldi.|Koşarak geldi.|شتابان
بینا|bînâ|gören|sıfat|Farsça|كورن|gören|كوزی بینا.|Gözü bînâ.|Gözü görür.|بینا
كزیده|güzîde|seçkin|sıfat|Farsça|سچیلمش|seçilmiş|كزیده بر كتاب.|Güzîde bir kitap.|Seçkin bir kitap.|كزیده
یك|yek|bir|sayı|Farsça|بر|bir|یك، دو، سه.|Yek, dü, se.|Bir, iki, üç.|یك
دو|dü|iki|sayı|Farsça|ایكی|iki|دو كون.|Dü gün.|İki gün.|دو
سه|se|üç|sayı|Farsça|اوچ|üç|سه كیجه.|Se gece.|Üç gece.|سه
چهار|çehâr|dört|sayı|Farsça|درت|dört|چهار یول.|Çehâr yol.|Dört yol.|چهار
پنج|penc|beş|sayı|Farsça|بش|beş|پنج وقت.|Penc vakit.|Beş vakit.|پنج
هفت|heft|yedi|sayı|Farsça|یدی|yedi|هفت قات.|Heft kat.|Yedi kat.|هفت
ده|deh|on|sayı|Farsça|اون|on|ده كون.|Deh gün.|On gün.|ده
صد|sad|yüz|sayı|Farsça|یوز|yüz|صد ییل.|Sad yıl.|Yüz yıl.|صد
هزار|hezâr|bin; bülbül|sayı|Farsça|بیڭ|bin|هزار شكر.|Hezâr şükür.|Bin şükür.|هزار"""),
hikaye=dict(baslik="هزار",baslikTr="Hezâr",paragraflar=P("""
فارسی درسلرینڭ صوڭ آقشامی ایدی. كمال بك علی‌یه كزیده بر كتاب كتیردی: اسكی بر فارسی شعر مجموعه‌سی.|Fârisî derslerinin son akşamı idi. Kemal Bey Ali'ye güzîde bir kitap getirdi: eski bir Fârisî şiir mecmuası.|Farsça derslerinin son akşamıydı. Kemal Bey Ali'ye seçkin bir kitap getirdi: eski bir Farsça şiir mecmuası.
«بو كتابڭ كوینده‌سی بر شاعردر. سن ده علم جوینده‌سی‌سڭ؛ اونڭ ایچون بو سڭا بر بخششدر» دیدی.|«Bu kitabın gûyendesi bir şâirdir. Sen de ilim cûyendesisin; onun için bu sana bir bahşiştir» dedi.|«Bu kitabın söyleyeni bir şairdir. Sen de ilim arayansın; onun için bu sana bir bağıştır» dedi.
علی كتابی آچدی. ایلك صحیفه‌ده صایی‌لر واردی: یك، دو، سه، چهار، پنج، هفت، ده، صد، هزار.|Ali kitabı açtı. İlk sahîfede sayılar vardı: yek, dü, se, çehâr, penc, heft, deh, sad, hezâr.|Ali kitabı açtı. İlk sayfada sayılar vardı: yek, dü, se, çehâr, penc, heft, deh, sad, hezâr.
«هزار بیڭ دیمك، دكل می؟» كمال بك كولدی: «اوت، امّا بلبل ده دیمكدر. شاعرلر هزار ایچون چوق یازار.»|«Hezâr bin demek, değil mi?» Kemal Bey güldü: «Evet, ammâ bülbül de demektir. Şâirler hezâr için çok yazar.»
صوكره خنده و كریه كلمه‌لرینی كوستردی: «بری كولوش، بری آغلاییش. بو كتابده هر ایكیسی ده وار.»|Sonra hande ve girye kelimelerini gösterdi: «Biri gülüş, biri ağlayış. Bu kitapta her ikisi de var.»
«بر شاعرڭ رفتاری صاف اولمالی؛ شعرینی نمایش ایچون دكل، دیدار ایچون یازار. كوزی بینا اولان آڭلار.»|«Bir şâirin reftârı sâf olmalı; şiirini nümâyiş için değil, dîdâr için yazar. Gözü bînâ olan anlar.»|«Bir şairin davranışı saf olmalı; şiirini gösteriş için değil, görüşmek için yazar. Gözü gören anlar.»
تام او صیراده حسن شتابان كلدی: «علی، چابوق، آنه‌ڭ سنی بكله‌یور!» علی كتابی قوجاقلادی و «هزار شكر» دیدی.|Tam o sırada Hasan şitâbân geldi: «Ali, çabuk, annen seni bekliyor!» Ali kitabı kucakladı ve «Hezâr şükür» dedi.|Tam o sırada Hasan koşarak geldi: «Ali, çabuk, annen seni bekliyor!» Ali kitabı kucakladı ve «Bin şükür» dedi."""),
sorular=Q("""
كمال بك نه كتیردی؟|Kemal Bey ne getirdi?|كزیده بر كتاب|بر بلبل|بر مكتوب
كمال بكه كوره علی نه‌در؟|Kemal Beye göre Ali nedir?|علم جوینده‌سی|كوینده|شاعر
ایلك صحیفه‌ده نه واردی؟|İlk sahîfede ne vardı?|صایی‌لر|بر رسم|بر مكتوب
هزار نه دیمكدر؟|Hezâr ne demektir?|بیڭ و بلبل|یوز|اون
خنده نه دیمكدر؟|Hande ne demektir?|كولوش|آغلاییش|سوز
شاعر شعرینی نه ایچون یازماز؟|Şâir şiirini ne için yazmaz?|نمایش ایچون|دیدار ایچون|دوستلری ایچون
حسن ناصل كلدی؟|Hasan nasıl geldi?|شتابان|یاواش|آغلایه‌رق"""),
ozet=dict(tr="Farsça derslerin son akşamında Kemal Bey Ali'ye bir şiir mecmuası hediye etti; Ali Farsça sayıları ve fiilden yapılan kelimeleri öğrendi.",parca="كمال بك علی‌یه كزیده بر كتاب ویردی.".split(),sahte=["هزار","آلدی"])))
yaz(U)
