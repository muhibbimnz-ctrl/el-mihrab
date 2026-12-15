# Ünite 35 (Bölüm IV, 2) — Terkib-i İzâfî ve Terkib-i Vasfî.
# Kaynaklar: İÜ AUZEF «Osmanlı Türkçesi» 7. ünite: Farsça tamlamada önce tamlanan, sonra tamlayan gelir; birinci kelimenin sonu esre ile
#  okunur; okunmayan ه ile bitiyorsa izafet hemzesi, uzun ünlüyle (â, û) bitiyorsa izafet yâsı gelir — دار دنیا dâr-ı dünyâ,
#  چشم عبرت çeşm-i ibret, دنیای دنی dünyâ-yı denî, دریای وحدت deryâ-yı vahdet, ابروی یار ebrû-yı yâr, موی سیاه mûy-ı siyâh.
#  Ankara Üniv. açık ders 40491: ه ile biten — dâne-i gendüm (دانۀ گندم); ا/و ile biten — ârzû-yı visâl (آرزوی وصال), sadâ-yı bülbül
#  (صدای بلبل); sıfat tamlaması — âb-ı revân (آب روان), hâk-i pâk (خاك پاك), mâh-ı nev (ماه نو), bâb-ı âlî (باب عالی).
#  Okunuşta «-ı/-i» kalın/ince ünlüye göre (dâr-ı, çeşm-i). Yazım: gef ك (كندم). Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-35",
giris=dict(baslik="Farsça Tamlama",cumleler=C("""
فارسی تركیبده اول مضاف، صوكره مضاف‌الیه كلیر.|Fârisî terkîbde evvel muzâf, sonra muzâf-ileyh gelir.|Farsça tamlamada önce tamlanan, sonra tamlayan gelir.
آرایه یازیلمایان بر اسره كیرر: چشم عبرت.|Araya yazılmayan bir esre girer: çeşm-i ibret.
آب روان آقان صو دیمكدر.|Âb-ı revân akan su demektir.
صوڭی ه اولان كلمه همزه آلیر: دانۀ كندم.|Sonu he olan kelime hemze alır: dâne-i gendüm.
صوڭی ا اولان كلمه ی آلیر: صدای بلبل.|Sonu elif olan kelime ye alır: sadâ-yı bülbül.
كمال بك بو آقشام فارسی تركیبلری آڭلاتدی.|Kemal Bey bu akşam Fârisî terkîbleri anlattı.|Kemal Bey bu akşam Farsça tamlamaları anlattı.""")),
gramer=dict(baslik="Terkib-i İzâfî ve Terkib-i Vasfî",
aciklama="<p>Osmanlıcadaki tamlamaların çoğu Farsça kurala göredir: <b>önce tamlanan, sonra tamlayan</b> gelir; Türkçenin tersidir. İki kelime arasına yazılmayan bir <b>esre</b> (izafet kesresi) girer ve <b>-ı / -i</b> okunur.</p><p><b>Terkib-i izâfî</b> (isim tamlaması): <span class='fa'>چشم عبرت</span> çeşm-i ibret (ibret gözü), <span class='fa'>دار دنیا</span> dâr-ı dünyâ (dünya evi).</p><p><b>Terkib-i vasfî</b> (sıfat tamlaması): İkinci kelime sıfattır: <span class='fa'>آب روان</span> âb-ı revân (akan su), <span class='fa'>خاك پاك</span> hâk-i pâk (temiz toprak), <span class='fa'>ماه نو</span> mâh-ı nev (yeni ay), <span class='fa'>باب عالی</span> bâb-ı âlî (yüce kapı).</p><p><b>Esrenin yazılışı:</b> Ünsüzle biten kelimede yazılmaz. Okunmayan <span class='fa'>ه</span> ile biten kelimeye <b>hemze</b> konur: <span class='fa'>دانۀ كندم</span> dâne-i gendüm. <span class='fa'>ا</span> ya da <span class='fa'>و</span> ile biten kelimeye <b>ی</b> eklenir ve <b>-yı / -yi</b> okunur: <span class='fa'>صدای بلبل</span> sadâ-yı bülbül, <span class='fa'>آرزوی وصال</span> ârzû-yı visâl, <span class='fa'>دریای وحدت</span> deryâ-yı vahdet.</p>",
tablolar=[dict(baslik="İzafet esresinin yazılışı",satirlar=[["Kelimenin sonu","Yazılış","Örnek"],["ünsüz","yazılmaz","چشم عبرت çeşm-i ibret"],["okunmayan ه","hemze ۀ","دانۀ كندم dâne-i gendüm"],["ا","ی","صدای بلبل sadâ-yı bülbül"],["و","ی","آرزوی وصال ârzû-yı visâl"]]),
 dict(baslik="Türkçe karşılığı",satirlar=[["Farsça","Okunuş","Türkçe"],["آب روان","âb-ı revân","akan su"],["خاك پاك","hâk-i pâk","temiz toprak"],["ماه نو","mâh-ı nev","yeni ay"],["باب عالی","bâb-ı âlî","yüce kapı"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["چشم عبرت","izâfî","çeşm-i ibret"],["آب روان","vasfî","âb-ı revân"],["دانۀ","ه + hemze","dâne-i"],["صدای","ا + ی","sadâ-yı"],["ابروی","و + ی","ebrû-yı"],["-ı / -i","izafet esresi","kalın / ince"]],
notlar=["<b>Okurken:</b> İki kelimeyi tek nefeste, arada <b>-ı/-i</b> ile oku. Kalın ünlülü kelimeden sonra -ı (dâr-ı), ince ünlülüden sonra -i (çeşm-i) gelir.","<b>Arapça kelimeler de</b> Farsça kurala göre tamlanır: <span class='fa'>چشم عبرت</span> (ibret Arapça), <span class='fa'>دریای وحدت</span> (vahdet Arapça)."],
ornekler=C("""
چشم عبرت|çeşm-i ibret|
دار دنیا|dâr-ı dünyâ|
آب روان|âb-ı revân|
خاك پاك|hâk-i pâk|
ماه نو|mâh-ı nev|
باب عالی|bâb-ı âlî|
دانۀ كندم|dâne-i gendüm|
صدای بلبل|sadâ-yı bülbül|
آرزوی وصال|ârzû-yı visâl|
دریای وحدت|deryâ-yı vahdet|""")),
bosluk=bosluk("""
آقان صو: آب ___|روان|روانی|روانه|Akan su: âb-ı revân.
یڭی آی: ماه ___|نو|نوی|نوۀ|Yeni ay: mâh-ı nev.
بلبلڭ سسی: ___ بلبل|صدای|صدا|صداۀ|Bülbülün sesi: sadâ-yı bülbül.
بغدای دانه‌سی: ___ كندم|دانۀ|دانه‌ی|دانا|Buğday tanesi: dâne-i gendüm.
وصال آرزوسی: ___ وصال|آرزوی|آرزو|آرزوۀ|Vuslat arzusu: ârzû-yı visâl.
یوجه قاپی: باب ___|عالی|عالیه|اعلی|Yüce kapı: bâb-ı âlî.
تمیز طوپراق: خاك ___|پاك|پاكی|پاكه|Temiz toprak: hâk-i pâk.
بیرلك دڭزی: ___ وحدت|دریای|دریا|دریاۀ|Birlik denizi: deryâ-yı vahdet."""),
secim=secim("""
صدای بلبل|صدا بلبل|Elifle biten kelimeye izafet yâsı gelir.|«Sadâ-yı bülbül» hangisi?
دانۀ كندم|دانه كندمی|He ile biten kelimeye hemze konur.|«Dâne-i gendüm» hangisi?
آرزوی وصال|آرزو وصالی|Vavla biten kelimeye ی gelir.|«Ârzû-yı visâl» hangisi?
ابروی یار|ابرو یاری|Vavla biten kelimeye ی gelir.|«Ebrû-yı yâr» hangisi?
آب روان|روان آب|Önce tamlanan, sonra sıfat.|«Âb-ı revân» hangisi?
ماه نو|نو ماه|Önce isim, sonra sıfat.|«Mâh-ı nev» hangisi?
چشم عبرت|عبرت چشم|Önce tamlanan, sonra tamlayan.|«Çeşm-i ibret» hangisi?
دار دنیا|دنیا دار|Önce tamlanan, sonra tamlayan.|«Dâr-ı dünyâ» hangisi?"""),
diyaloglar=[dict(baslik="Boğazda Tamlamalar",durum="Kemal Bey ile Ali akşamüstü Boğaz kıyısında yürüyor.",kisiler={"Kemal Bey":3,"Ali":1},satirlar=D("""
Kemal Bey|باق علی، بوغازڭ صوینه آب روان دیرلر.|Bak Ali, Boğazın suyuna âb-ı revân derler.
Ali|آب صو، روان آقان؛ اویله دكل می؟|Âb su, revân akan; öyle değil mi?
Kemal Bey|اوت. اول اسم، صوكره صفت كلیر.|Evet. Evvel isim, sonra sıfat gelir.|Evet. Önce isim, sonra sıfat gelir.
Ali|كوكده‌كی اینجه آیه نه دیرز؟|Gökteki ince aya ne deriz?
Kemal Bey|ماه نو، یعنی یڭی آی.|Mâh-ı nev, yani yeni ay.
Ali|آغاجده بر بلبل اوتیور!|Ağaçta bir bülbül ötüyor!
Kemal Bey|بو صدای بلبلدر. صدا الفله بیتر، ی آلیر.|Bu sadâ-yı bülbüldür. Sadâ elifle biter, ye alır.
Ali|یا ه ایله بیتنلر؟|Ya he ile bitenler?
Kemal Bey|همزه آلیر: دانۀ كندم.|Hemze alır: dâne-i gendüm.
Ali|بو دڭز ده دریای وحدت می؟|Bu deniz de deryâ-yı vahdet mi?
Kemal Bey|او تصوف سوزیدر، امّا تركیب طوغرو!|O tasavvuf sözüdür, ammâ terkîb doğru!|O tasavvuf sözüdür ama tamlama doğru!
Ali|بو آقشامدن بر چشم عبرت آلدم!|Bu akşamdan bir çeşm-i ibret aldım!|Bu akşamdan bir ibret dersi aldım!"""))],
esle=esle("""
آب روان|آقان صو
ماه نو|یڭی آی
خاك پاك|تمیز طوپراق
باب عالی|یوجه قاپی
صدای بلبل|بلبلڭ سسی
دانۀ كندم|بغدای دانه‌سی"""),
okuma=dict(baslik="فارسی تركیب",baslikTr="Farsça Tamlama",paragraflar=P("""
فارسی تركیبده اول مضاف، صوكره مضاف‌الیه كلیر. ایكی كلمه آراسنه یازیلمایان بر اسره كیرر: چشم عبرت، دار دنیا.|Fârisî terkîbde evvel muzâf, sonra muzâf-ileyh gelir. İki kelime arasına yazılmayan bir esre girer: çeşm-i ibret, dâr-ı dünyâ.|Farsça tamlamada önce tamlanan, sonra tamlayan gelir. İki kelime arasına yazılmayan bir esre girer: çeşm-i ibret, dâr-ı dünyâ.
ایكنجی كلمه صفت اولورسه تركیب وصفی اولور: آب روان، خاك پاك، ماه نو، باب عالی.|İkinci kelime sıfat olursa terkîb-i vasfî olur: âb-ı revân, hâk-i pâk, mâh-ı nev, bâb-ı âlî.
صوڭی ه اولان كلمه همزه، صوڭی ا یا و اولان كلمه ی آلیر: دانۀ كندم، صدای بلبل، آرزوی وصال، ابروی یار.|Sonu he olan kelime hemze, sonu elif ya vav olan kelime ye alır: dâne-i gendüm, sadâ-yı bülbül, ârzû-yı visâl, ebrû-yı yâr.|Sonu he olan kelime hemze, sonu elif ya da vav olan kelime ye alır: dâne-i gendüm, sadâ-yı bülbül, ârzû-yı visâl, ebrû-yı yâr."""),
sorular=Q("""
فارسی تركیبده اول هانكیسی كلیر؟|Fârisî terkîbde evvel hangisi gelir?|مضاف|مضاف‌الیه|صفت
ایكی كلمه آراسنه نه كیرر؟|İki kelime arasına ne girer?|اسره|اوستون|اوترو
آب روان نه‌در؟|Âb-ı revân nedir?|تركیب وصفی|تركیب اضافی|جمع
صوڭی ه اولان كلمه نه آلیر؟|Sonu he olan kelime ne alır?|همزه|ی|و
صدای بلبلده ی نیچون كلمش؟|Sadâ-yı bülbülde ye niçin gelmiş?|صدا الفله بیتر|صدا ه ایله بیتر|بلبل جمعدر""")),
kur=kur("""
Âb-ı revân akan sudur.|آب روان آقان صودر.|ماه نو
Sadâ-yı bülbül geldi.|صدای بلبل كلدی.|صدا دانۀ
Önce muzâf gelir.|اول مضاف كلیر.|صوكره مضاف‌الیه
Mâh-ı nev gökte.|ماه نو كوكده.|آب روان"""),
kelimeler=kelime("""
چشم|çeşm|göz|isim|Farsça|كوز|göz|چشم عبرت.|Çeşm-i ibret.|İbret gözü.|چشم
آب|âb|su|isim|Farsça|صو|su|آب روان.|Âb-ı revân.|Akan su.|آب
روان|revân|akan, giden|sıfat|Farsça|آقان|akan|آب روان.|Âb-ı revân.|Akan su.|روان
خاك|hâk|toprak|isim|Farsça|طوپراق|toprak|خاك پاك.|Hâk-i pâk.|Temiz toprak.|خاك
پاك|pâk|temiz|sıfat|Farsça|تمیز|temiz|پاك بر قلب.|Pâk bir kalb.|Temiz bir kalp.|پاك پاكدن
ماه|mâh|ay|isim|Farsça|آی|ay|ماه نو.|Mâh-ı nev.|Yeni ay.|ماه
نو|nev|yeni|sıfat|Farsça|یڭی|yeni|ماه نو.|Mâh-ı nev.|Yeni ay.|نو
باب|bâb|kapı|isim|Arapça|قاپی|kapı|باب عالی.|Bâb-ı âlî.|Babıâli.|باب
عالی|âlî|yüce|sıfat|Arapça|یوجه|yüce|باب عالی.|Bâb-ı âlî.|Babıâli.|عالی عالی‌یه
صدا|sadâ|ses|isim|Arapça|سس|ses|صدای بلبل.|Sadâ-yı bülbül.|Bülbülün sesi.|صدا صدای
بلبل|bülbül|bülbül|isim|Farsça|اوتن بر قوش|öten bir kuş|بلبل اوتدی.|Bülbül öttü.||بلبل بلبلدر
آرزو|ârzû|istek|isim|Farsça|ایستك|istek|آرزوی وصال.|Ârzû-yı visâl.|Kavuşma isteği.|آرزو آرزوی
وصال|visâl|kavuşma|isim|Arapça|قاوشمه|kavuşma|آرزوی وصال.|Ârzû-yı visâl.|Kavuşma isteği.|وصال
قرار|karâr|durma; karar|isim|Arapça|طورمه|durma|بی‌قرار بر كوڭل.|Bî-karâr bir gönül.|Durulmaz bir gönül.|قرار قراری
دل|dil|gönül|isim|Farsça|كوڭل|gönül|دلی شاد.|Dili şâd.|Gönlü sevinçli.|دل دلی
كندم|gendüm|buğday|isim|Farsça|بغدای|buğday|دانۀ كندم.|Dâne-i gendüm.|Buğday tanesi.|كندم
دنیا|dünyâ|dünya|isim|Arapça|عالم|âlem|دار دنیا.|Dâr-ı dünyâ.|Dünya evi.|دنیا
دریا|deryâ|deniz|isim|Farsça|دڭز|deniz|دریای وحدت.|Deryâ-yı vahdet.|Birlik denizi.|دریا دریای
وحدت|vahdet|birlik|isim|Arapça|بیرلك|birlik|دریای وحدت.|Deryâ-yı vahdet.|Birlik denizi.|وحدت
ابرو|ebrû|kaş|isim|Farsça|قاش|kaş|ابروی یار.|Ebrû-yı yâr.|Sevgilinin kaşı.|ابرو ابروی"""),
hikaye=dict(baslik="بوغازده بر آقشام",baslikTr="Boğazda Bir Akşam",paragraflar=P("""
بر آقشام كمال بك علی‌یی بوغازه كوتوردی. «بوكون درسی دیشاریده یاپه‌جغز؛ فارسی تركیبلری كوزلرڭله كوره‌جكسڭ» دیدی.|Bir akşam Kemal Bey Ali'yi Boğaza götürdü. «Bugün dersi dışarıda yapacağız; Fârisî terkîbleri gözlerinle göreceksin» dedi.|Bir akşam Kemal Bey Ali'yi Boğaz'a götürdü. «Bugün dersi dışarıda yapacağız; Farsça tamlamaları gözlerinle göreceksin» dedi.
صو آقیوردی. «بوڭا آب روان دیرز: آب صو، روان آقان. اول اسم كلیر، صوكره صفت» دیدی.|Su akıyordu. «Buna âb-ı revân deriz: âb su, revân akan. Evvel isim gelir, sonra sıfat» dedi.|Su akıyordu. «Buna âb-ı revân deriz: âb su, revân akan. Önce isim gelir, sonra sıfat» dedi.
كوكده اینجه بر آی واردی: ماه نو. یاقینده‌كی باغچه‌دن صدای بلبل كلیوردی. «صدا الفله بیتر، اونڭ ایچون ی آلیر» دیدی كمال بك.|Gökte ince bir ay vardı: mâh-ı nev. Yakındaki bahçeden sadâ-yı bülbül geliyordu. «Sadâ elifle biter, onun için ye alır» dedi Kemal Bey.|Gökte ince bir ay vardı: yeni ay. Yakındaki bahçeden bülbül sesi geliyordu. «Sadâ elifle biter, onun için ye alır» dedi Kemal Bey.
بر كویلی چووالدن بر آووچ بغدای دوكدی. كمال بك: «بو دانۀ كندم؛ دانه ه ایله بیتر، همزه آلیر. بو خاك پاكدن چیقار» دیدی.|Bir köylü çuvaldan bir avuç buğday döktü. Kemal Bey: «Bu dâne-i gendüm; dâne he ile biter, hemze alır. Bu hâk-i pâkten çıkar» dedi.|Bir köylü çuvaldan bir avuç buğday döktü. Kemal Bey: «Bu buğday tanesi; dâne he ile biter, hemze alır. Bu temiz topraktan çıkar» dedi.
علی دڭزه باقدی: «بو دریا ده دریای وحدت می؟» كمال بك كولدی: «او تصوف سوزیدر؛ امّا تركیبی طوغرو قوردڭ.»|Ali denize baktı: «Bu deryâ da deryâ-yı vahdet mi?» Kemal Bey güldü: «O tasavvuf sözüdür; ammâ terkîbi doğru kurdun.»|Ali denize baktı: «Bu deniz de birlik denizi mi?» Kemal Bey güldü: «O tasavvuf sözüdür; ama tamlamayı doğru kurdun.»
«شاعرلر چوق یازار: ابروی یار، آرزوی وصال، دار دنیا، چشم عبرت. بونلر هپ آیری قاعده‌لری كوستریر.»|«Şâirler çok yazar: ebrû-yı yâr, ârzû-yı visâl, dâr-ı dünyâ, çeşm-i ibret. Bunlar hep ayrı kaideleri gösterir.»|«Şairler çok yazar: ebrû-yı yâr, ârzû-yı visâl, dâr-ı dünyâ, çeşm-i ibret. Bunlar hep ayrı kaideleri gösterir.»
دونركن باب عالی‌نڭ اوڭندن كچدیلر. علی: «باب عالی! باب قاپی، عالی یوجه!» دیدی. دلی شاد، قراری یرنده، اوه دوندی.|Dönerken Bâb-ı Âlînin önünden geçtiler. Ali: «Bâb-ı Âlî! Bâb kapı, âlî yüce!» dedi. Dili şâd, karârı yerinde, eve döndü.|Dönerken Babıâli'nin önünden geçtiler. Ali: «Babıâli! Bâb kapı, âlî yüce!» dedi. Gönlü sevinçli, içi rahat, eve döndü."""),
sorular=Q("""
كمال بك علی‌یی نره‌یه كوتوردی؟|Kemal Bey Ali'yi nereye götürdü?|بوغازه|مكتبه|مسجده
آب روان نه دیمكدر؟|Âb-ı revân ne demektir?|آقان صو|یڭی آی|تمیز طوپراق
كوكده نه واردی؟|Gökte ne vardı?|ماه نو|بر بلبل|بر دریا
صدا نیچون ی آلیر؟|Sadâ niçin ye alır?|الفله بیتر|ه ایله بیتر|ی ایله بیتر
كویلی نه دوكدی؟|Köylü ne döktü?|بغدای|صو|طاش
دریای وحدت نه سوزیدر؟|Deryâ-yı vahdet ne sözüdür?|تصوف سوزی|طعام سوزی|عسكر سوزی
دونركن نره‌نڭ اوڭندن كچدیلر؟|Dönerken nerenin önünden geçtiler?|باب عالی‌نڭ|مطبعه‌نڭ|قلعه‌نڭ"""),
ozet=dict(tr="Kemal Bey Ali'ye Boğaz'da âb-ı revân, mâh-ı nev, sadâ-yı bülbül, dâne-i gendüm gibi tamlamalarla Farsça terkibi öğretti.",parca="علی بوغازده فارسی تركیبلری اوكرندی.".split(),sahte=["عربی","مكتبده"])))
yaz(U)
