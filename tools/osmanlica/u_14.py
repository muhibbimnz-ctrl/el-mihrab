# Ünite 14 (Bölüm II, 5) — Zamirler ve İşaret Sözleri. Kaide kaynağı: İÜ AUZEF «Osmanlı Türkçesi» ders kitabı
# (kevserhavuzu.com/documents/1-osmanli-turkcesi-185.pdf: بن، سن، او، بز، سز، اونلر/آنلر; بنی، بكا، بنده، بندن؛ سنی، سكا…؛
# اونی، اوكا (آنی، آكا)…؛ بزی، بزه؛ سزی، سزه؛ اونلری، اونلره؛ بو، شو، او: بونی، بوكا، بونده، بوندن، شونی، شوكا…).
# «bana, sana, ona» bu bölümün usulüyle sağır kef ile (بڭا)؛ baskılardaki بكا yazılışı notta. Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-14",
giris=dict(baslik="Veda Sabahı",cumleler=C("""
بو یورغان كیمڭ؟|Bu yorgan kimin?
بو بنم، شو سنڭ.|Bu benim, şu senin.
ننه بڭا بر یوزوك ویردی.|Nine bana bir yüzük verdi.
دده اوڭا بر ساعت ویردی.|Dede ona bir saat verdi.
بز سزی هیچ اونوتمایز.|Biz sizi hiç unutmayız.""")),
gramer=dict(baslik="Zamirler ve İşaret Sözleri",
aciklama="<p>İsmin yerini tutan kelimelere <b>zamir</b> denir.</p><p><b>Kaide 1 — Şahıs zamirleri:</b> <span class='fa'>بن</span> «ben», <span class='fa'>سن</span> «sen», <span class='fa'>او</span> «o», <span class='fa'>بز</span> «biz», <span class='fa'>سز</span> «siz», <span class='fa'>اونلر</span> «onlar». Eski metinlerde «o» ve «onlar» <span class='fa'>آن</span> kökünden de yazılır: <span class='fa'>آنلر</span>، <span class='fa'>آنی</span>، <span class='fa'>آڭا</span>.</p><p><b>Kaide 2 — Hâl ekleri:</b> Ekler 11. ünitedeki gibi gelir: <span class='fa'>بنی</span>، <span class='fa'>بنده</span>، <span class='fa'>بندن</span>؛ <span class='fa'>بزه</span>، <span class='fa'>سزده</span>. Yalnız «bana, sana, ona» düzensizdir: <span class='fa'>بڭا</span>، <span class='fa'>سڭا</span>، <span class='fa'>اوڭا</span>. Buradaki n eski genizsi sestir, sağır kef ile yazılır; baskılarda düz kef ile <span class='fa'>بكا</span>، <span class='fa'>سكا</span>، <span class='fa'>اوكا</span> görülür.</p><p><b>Kaide 3 — İlgi hâli:</b> <span class='fa'>بنم</span> «benim», <span class='fa'>سنڭ</span> «senin», <span class='fa'>اونڭ</span> «onun», <span class='fa'>بزم</span> «bizim», <span class='fa'>سزڭ</span> «sizin», <span class='fa'>اونلرڭ</span> «onların».</p><p><b>Kaide 4 — İşaret sözleri:</b> <span class='fa'>بو</span> «bu», <span class='fa'>شو</span> «şu», <span class='fa'>او</span> «o». Hâl eki gelince araya <b>n</b> girer: <span class='fa'>بونی</span> «bunu», <span class='fa'>بونده</span> «bunda», <span class='fa'>شوندن</span> «şundan»; yönelmede yine sağır kef: <span class='fa'>بوڭا</span> «buna».</p>",
tablolar=[dict(baslik="Şahıs zamirleri ve hâlleri",satirlar=[["Zamir","-i","-e","-de","-den"],["بن","بنی","بڭا","بنده","بندن"],["سن","سنی","سڭا","سنده","سندن"],["او","اونی","اوڭا","اونده","اوندن"],["بز","بزی","بزه","بزده","بزدن"],["سز","سزی","سزه","سزده","سزدن"],["اونلر","اونلری","اونلره","اونلرده","اونلردن"]]),
 dict(baslik="İlgi hâli",satirlar=[["Zamir","Yazılış","Okunuşu"],["بن","بنم","benim"],["سن","سنڭ","senin"],["او","اونڭ","onun"],["بز","بزم","bizim"],["سز","سزڭ","sizin"],["اونلر","اونلرڭ","onların"]]),
 dict(baslik="İşaret sözleri",satirlar=[["Söz","Okunuşu","-i · -e · -de · -den"],["بو","bu","بونی · بوڭا · بونده · بوندن"],["شو","şu","شونی · شوڭا · شونده · شوندن"],["او","o","اونی · اوڭا · اونده · اوندن"],["بونلر","bunlar","بونلری · بونلره · بونلرده"]])],
kartBaslik="Zamirler (dokun, dinle)",
kartlar=[["بن","ben","ben"],["سن","sen","sen"],["او","o","o"],["بز","biz","biz"],["سز","siz","siz"],["اونلر","onlar","onlar"],["بڭا","bana (düzensiz)","bana"]],
notlar=["<b>«Benim, bizim»de i yazılmaz:</b> <span class='fa'>بنم</span>، <span class='fa'>بزم</span>.","<b>Aynı yazılış, iki iş:</b> <span class='fa'>او</span> hem «o (kişi)» hem «o (işaret)»: <span class='fa'>او كلدی</span> «o geldi», <span class='fa'>او آغاج</span> «o ağaç».","<b>Eski metin için:</b> <span class='fa'>آنلر</span> = «onlar», <span class='fa'>آنی</span> = «onu», <span class='fa'>آڭا</span> = «ona»."],
ornekler=C("""
بنی|beni|
بڭا|bana|
سڭا|sana|
اوڭا|ona|
بنم|benim|
بزم|bizim|
بونده|bunda|
اونلری|onları|
ننه بڭا بر یوزوك ویردی.|Nine bana bir yüzük verdi.
بو بنم، شو سنڭ.|Bu benim, şu senin.""")),
bosluk=bosluk("""
ننه ___ بر یوزوك ویردی.|بڭا|بنه|بنده|Nine bana bir yüzük verdi.
دده ___ بر ساعت ویردی.|اوڭا|اونه|اونده|Dede ona bir saat verdi.
بز ___ هیچ اونوتمایز.|سزی|سزه|سزڭ|Biz sizi hiç unutmayız.
بو یورغان ___؟|كیمڭ|كیمه|كیمی|Bu yorgan kimin?
«بو چوراب ___ دكل.»|بنم|بنی|بنده|«Bu çorap benim değil.»
دده: «___ ایو صاقلا!» دیدی.|بونی|بوڭا|بونده|Dede: «Bunu iyi sakla!» dedi.
«ساعتڭ ___ می؟»|سنده|سڭا|سنی|«Saatin sende mi?»
چوجوقلر ___ صاریلدیلر.|اونلره|اونلری|اونلرڭ|Çocuklar onlara sarıldılar."""),
secim=secim("""
بڭا|بنه|«Bana» düzensizdir: بڭا (baskılarda بكا).|«Bana» hangisi?
سڭا|سنه|«Sana» da düzensizdir: سڭا.|«Sana» hangisi?
بنم|بنیم|«Benim»de i yazılmaz.|«Benim» hangisi?
بزم|بزڭ|«Bizim» ilgi hâli بزم'dir.|«Bizim» hangisi?
اونلری|اونلرنی|Çokluktan sonra belirtme eki doğrudan gelir.|«Onları» hangisi?
بونده|بوده|İşaret sözüne hâl eki gelince n girer.|«Bunda» hangisi?
شوندن|شودن|Ayrılma ekinden önce de n girer.|«Şundan» hangisi?
سزه|سزڭا|«Size» düzenlidir: سزه.|«Size» hangisi?"""),
diyaloglar=[dict(baslik="Eşyalar Toplanıyor",durum="Yaz bitti; aile İstanbul'a dönecek. Nine, Ali ile Ayşe'nin eşyalarını toplamalarına yardım ediyor.",kisiler={"Nine":4,"Ali":1,"Ayşe":2},satirlar=D("""
Nine|یاوروملر، هر شی حاضر می؟|Yavrularım, her şey hazır mı?
Ayşe|بن حاضرم ننه. علی هنوز حاضر دكل.|Ben hazırım nine. Ali henüz hazır değil.
Ali|بنم چورابلرم نره‌ده؟ بولامیورم!|Benim çoraplarım nerede? Bulamıyorum!
Ayşe|اونلر یاصدیغڭ آلتنده.|Onlar yastığın altında.
Nine|بو یورغان سزڭ می؟|Bu yorgan sizin mi?
Ali|خیر، او بزم دكل. سزڭ یورغانڭز.|Hayır, o bizim değil. Sizin yorganınız.
Nine|آیشه، كل. بو یوزوك سڭا یادكار اولسون.|Ayşe, gel. Bu yüzük sana yadigâr olsun.
Ayşe|بڭا می؟ چوق تشكر ایدرم ننه!|Bana mı? Çok teşekkür ederim nine!
Nine|علی، دده‌ڭ سڭا بر ساعت آلمش.|Ali, deden sana bir saat almış.
Ali|بڭا می؟ یاشاسین! دده نره‌ده؟|Bana mı? Yaşasın! Dede nerede?
Nine|او آراباده سزی بكلیور.|O arabada sizi bekliyor.
Ayşe|ننه، بز سزی هیچ اونوتمایز!|Nine, biz sizi hiç unutmayız!"""))],
esle=esle("""
چورابلر نره‌ده؟|یاصدیغڭ آلتنده.
بو یورغان كیمڭ؟|ننه‌نڭ.
یوزوك كیمه ویریلدی؟|آیشه‌یه.
ساعتی كیم آلمش؟|دده.
دده نره‌ده بكلیور؟|آراباده.
كیم هنوز حاضر دكل؟|علی."""),
okuma=dict(baslik="ضمیرلر",baslikTr="Zamirler",paragraflar=P("""
بن، سن، او، بز، سز، اونلر كلمه‌لرینه ضمیر دینیر. اسكی متنلرده «اونلر» یرینه «آنلر» ده یازیلیر.|Ben, sen, o, biz, siz, onlar kelimelerine zamir denir. Eski metinlerde «onlar» yerine «anlar» da yazılır.
«بڭا»، «سڭا»، «اوڭا» صاغر كاف ایله یازیلیر. باصمه كتابلرده «بكا»، «سكا» ده كوریلیر.|«Bana», «sana», «ona» sağır kef ile yazılır. Basma kitaplarda «bana», «sana» da görülür.
بو، شو، او اشارت سوزلریدر. حال اكی كلنجه آرایه «ن» كیریر: بونی، بونده، شوندن.|Bu, şu, o işaret sözleridir. Hâl eki gelince araya «n» girer: bunu, bunda, şundan."""),
sorular=Q("""
«آنلر» نه دیمكدر؟|«Anlar» ne demektir?|اونلر|بونلر|بز
«بڭا» ناصل یازیلیر؟|«Bana» nasıl yazılır?|صاغر كاف ایله|نون ایله|ه ایله
باصمه كتابلرده «بڭا» ناصل كوریلیر؟|Basma kitaplarda «bana» nasıl görülür?|«بكا»|«بنا»|«بانه»
«بو» سوزینه حال اكی كلنجه آرایه نه كیریر؟|«Bu» sözüne hâl eki gelince araya ne girer?|«ن»|«ی»|«م»
«شوندن» هانكی سوزدن یاپیلمش؟|«Şundan» hangi sözden yapılmış?|شو|سن|او""")),
kur=kur("""
Nine bana bir yüzük verdi.|ننه بڭا بر یوزوك ویردی.|بنی بنده
Bu benim, şu senin.|بو بنم، شو سنڭ.|بنده سنی
Dede ona bir saat verdi.|دده اوڭا بر ساعت ویردی.|اونی اونده
Biz sizi hiç unutmayız.|بز سزی هیچ اونوتمایز.|سزه بزم"""),
kelimeler=kelime("""
وداع|veda|veda|isim|Arapça|آیریلیركن یاپیلان سلاملاشمه|ayrılırken yapılan selamlaşma|بو، حزین بر وداع ایدی.|Bu, hazin bir veda idi.||وداع وداعه
خاطره|hatıra|hatıra|isim|Arapça|عقلده قالان اسكی بر شی|akılda kalan eski bir şey|بو كونلر كوزل بر خاطره اولدی.|Bu günler güzel bir hatıra oldu.||خاطره
یادكار|yadigâr|yadigâr|isim|Farsça|خاطره اولسون دیه ویریلن شی|hatıra olsun diye verilen şey|بندن سڭا یادكار.|Benden sana yadigâr.||یادكار
ساعت|saat|saat|isim|Arapça|وقتی كوسترن آلت|vakti gösteren alet|دده علی‌یه اسكی بر ساعت ویردی.|Dede Ali'ye eski bir saat verdi.||ساعت ساعتی ساعتنه
یوزوك|yüzük|yüzük|isim|Türkçe|پارمغه طاقیلان حلقه|parmağa takılan halka|ننه آیشه‌یه كوچك بر یوزوك ویردی.|Nine Ayşe'ye küçük bir yüzük verdi.||یوزوك یوزوكنه
كوملك|gömlek|gömlek|isim|Türkçe|اوسته كییلن اینجه اثواب|üste giyilen ince esvap|آیشه كوملكلرینی طوپلادی.|Ayşe gömleklerini topladı.||كوملك كوملكلرینی
چوراب|çorap|çorap|isim|Farsça|آیاغه كییلن اورمه|ayağa giyilen örme|بنم چورابلرم نره‌ده؟|Benim çoraplarım nerede?||چوراب چورابلرینی چورابلرم
پاپوچ|papuç|papuç|isim|Farsça|آیاق قابی|ayak kabı|علی‌نڭ پاپوچلری یوقدی!|Ali'nin papuçları yoktu!||پاپوچ پاپوچلری پاپوچلرم
یورغان|yorgan|yorgan|isim|Türkçe|یاتاقده اوستمزه اورتدیكمز شی|yatakta üstümüze örttüğümüz şey|بو یورغان كیمڭ؟|Bu yorgan kimin?||یورغان یورغانلری
یاصدیق|yastık|yastık|isim|Türkçe|باش قونیلان یوموشاق شی|baş konulan yumuşak şey|چورابلر یاصدیغڭ آلتنده.|Çoraplar yastığın altında.||یاصدیق یاصدیقلری
دوست|dost|dost|isim|Farsça|سویلن و كوكنیلن كیمسه|sevilen ve güvenilen kimse|دوستلر ده وداعه كلدیلر.|Dostlar da vedaya geldiler.||دوست دوستلر
قومشو|komşu|komşu|isim|Türkçe|یاقین اوده اوطوران كیمسه|yakın evde oturan kimse|قومشولر ده وداعه كلدیلر.|Komşular da vedaya geldiler.||قومشو قومشولر
یول|yol|yol|isim|Türkçe|بر یردن بر یره كیدیلن یر|bir yerden bir yere gidilen yer|یول اوزون ایدی.|Yol uzun idi.||یول
اوزون|uzun|uzun|sıfat|Türkçe|قیصه اولمایان|kısa olmayan|یول اوزون ایدی.|Yol uzun idi.||اوزون
حزین|hazin|hüzünlü|sıfat|Arapça|كدرلی|kederli|بو، حزین بر وداع ایدی.|Bu, hazin bir veda idi.||حزین
صاقلامق|saklamak|saklamak|fiil|Türkçe|بر شیئی قورویوب طوتمق|bir şeyi koruyup tutmak|اونی ایو صاقلا!|Onu iyi sakla!||صاقلامق صاقلادم صاقلا
اونوتمق|unutmak|unutmak|fiil|Türkçe|عقلدن چیقارمق|akıldan çıkarmak|بز سزی هیچ اونوتمایز.|Biz sizi hiç unutmayız.||اونوتمق اونوتمایز اونوتمایه‌سڭ
آغلامق|ağlamak|ağlamak|fiil|Türkçe|كوزدن یاش دوكمك|gözden yaş dökmek|ننه ده آغلادی.|Nine de ağladı.||آغلامق آغلادی
اوپمك|öpmek|öpmek|fiil|Türkçe|سوكی ایله دوداقلری دوقوندیرمق|sevgi ile dudakları dokundurmak|علی دده‌سنڭ النی اوپدی.|Ali dedesinin elini öptü.||اوپمك اوپدی
صاریلمق|sarılmak|sarılmak|fiil|Türkçe|قوللری بر كیمسه‌یه دولامق|kolları bir kimseye dolamak|هپسی بربرینه صاریلدیلر.|Hepsi birbirine sarıldılar.||صاریلمق صاریلدیلر"""),
hikaye=dict(baslik="وداع",baslikTr="Veda",paragraflar=P("""
یاز بیتمشدی. بر صباح بابا: «بز بو كون استانبوله دونیورز» دیدی.|Yaz bitmişti. Bir sabah Baba: «Biz bu gün İstanbul'a dönüyoruz» dedi.
آیشه كوملكلرینی و چورابلرینی طوپلادی. یورغانلری و یاصدیقلری ده ننه‌یه ویردی. علی‌نڭ پاپوچلری یوقدی! «بنم پاپوچلرم كیمده؟» دیه باغیردی.|Ayşe gömleklerini ve çoraplarını topladı. Yorganları ve yastıkları da nineye verdi. Ali'nin papuçları yoktu! «Benim papuçlarım kimde?» diye bağırdı.
ننه كولدی: «اونلر بنده. صاقلادم كه اونوتمایه‌سڭ!» دیدی و پاپوچلری اوڭا ویردی.|Nine güldü: «Onlar bende. Sakladım ki unutmayasın!» dedi ve papuçları ona verdi.
صوكره ننه آیشه‌یه كوچك بر یوزوك ویردی: «بو یوزوك بنم آنامڭ ایدی. شمدی سنڭ اولسون؛ بندن سڭا یادكار.»|Sonra Nine Ayşe'ye küçük bir yüzük verdi: «Bu yüzük benim anamın idi. Şimdi senin olsun; benden sana yadigâr.»
دده ده علی‌یه اسكی بر ساعت ویردی. «بو ساعت بڭا بابامدن قالدی. اونی ایو صاقلا!» دیدی. علی ساعتی آلدی و دده‌سنڭ النی اوپدی.|Dede de Ali'ye eski bir saat verdi. «Bu saat bana babamdan kaldı. Onu iyi sakla!» dedi. Ali saati aldı ve dedesinin elini öptü.
قومشولر و دوستلر ده وداعه كلدیلر. هپسی بربرینه صاریلدیلر. ننه ده آغلادی. بو، حزین بر وداع ایدی.|Komşular ve dostlar da vedaya geldiler. Hepsi birbirine sarıldılar. Nine de ağladı. Bu, hazin bir veda idi.
یول اوزون ایدی. آیشه یوزوكنه، علی ساعتنه باقدی. «بز اونلری هیچ اونوتمایز. بو كونلر بزم ایچون كوزل بر خاطره اولدی» دیدیلر.|Yol uzun idi. Ayşe yüzüğüne, Ali saatine baktı. «Biz onları hiç unutmayız. Bu günler bizim için güzel bir hatıra oldu» dediler."""),
sorular=Q("""
بابا نه دیدی؟|Baba ne dedi?|استانبوله دونیورز|كویده قالیورز|چارشویه كیدیورز
علی‌نڭ نه‌سی یوقدی؟|Ali'nin nesi yoktu?|پاپوچلری|ساعتی|كوملكلری
پاپوچلر كیمده ایدی؟|Papuçlar kimde idi?|ننه‌ده|دده‌ده|آیشه‌ده
یوزوك اول كیمڭ ایدی؟|Yüzük önce kimin idi?|ننه‌نڭ آناسنڭ|قومشونڭ|بابانڭ
دده علی‌یه نه ویردی؟|Dede Ali'ye ne verdi?|اسكی بر ساعت|بر یوزوك|بر یورغان
وداعه كیملر كلدی؟|Vedaya kimler geldi?|قومشولر و دوستلر|مكتبڭ خواجه‌لری|یولجیلر
یولده آیشه نه‌یه باقدی؟|Yolda Ayşe neye baktı?|یوزوكنه|ساعتنه|دڭزه"""),
ozet=dict(tr="Yaz bitince aile İstanbul'a döndü; Nine Ayşe'ye yüzük, Dede Ali'ye saat verdi; hüzünlü bir veda oldu.",parca="ننه آیشه‌یه یوزوك، دده علی‌یه ساعت ویردی.".split(),sahte=["كوملك","آلدی"])))
yaz(U)
