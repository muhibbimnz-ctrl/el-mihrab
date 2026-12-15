# Ünite 34 (Bölüm IV, 1) — Farsça Çokluk.
# Kaynaklar: İÜ AUZEF «Osmanlı Türkçesi» 7. ünite: Farsça çokluk — canlılar için ـان, cansızlar için ـها: مرغان mürgân, مردان merdân,
#  طالبان tâlibân; سنگها senghâ, درها derhâ, كتابها kitâbhâ.
#  Ankara Üniv. açık ders 40491 (AÖF Osmanlı Türkçesi, Farsça unsurlar): -ân: merd → merdân, zen → zenân, şâh → şâhân, murg → murgân;
#  -hâ: dârû → dârûhâ, seng → senghâ; ه ile biten isimde ه düşer ve -gân gelir: bende → bendegân, hâce → hâcegân;
#  elif/vav ile biten isimde araya ی girer: dânâ → dânâyân, dânişcû → dânişcûyân.
#  Yazım: bu derslerin usulüyle gef (گ) ك yazılır: بندكان، سنكها. Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-34",
giris=dict(baslik="Farsçaya Giriş",cumleler=C("""
عثمانلیجه‌ده عربیدن صوكره اڭ چوق فارسی كلمه واردر.|Osmanlıcada Arabîden sonra en çok Fârisî kelime vardır.|Osmanlıcada Arapçadan sonra en çok Farsça kelime vardır.
فارسیده چوقلق ایچون ایكی اك واردر: ان و ها.|Fârisîde çokluk için iki ek vardır: ân ve hâ.|Farsçada çokluk için iki ek vardır: -ân ve -hâ.
جانلیلر ان آلیر: مرد، مردان.|Canlılar ân alır: merd, merdân.|Canlılar -ân alır: merd, merdân.
جانسزلر ها آلیر: سنك، سنكها.|Cansızlar hâ alır: seng, senghâ.|Cansızlar -hâ alır: seng, senghâ.
عربی كلمه‌لر ده بو اكلری آلابیلیر: طالبان.|Arabî kelimeler de bu ekleri alabilir: tâlibân.|Arapça kelimeler de bu ekleri alabilir: tâlibân.
بو آقشام كمال بك علی‌یه فارسی اوكرتمكه باشلادی.|Bu akşam Kemal Bey Ali'ye Fârisî öğretmeye başladı.|Bu akşam Kemal Bey Ali'ye Farsça öğretmeye başladı.""")),
gramer=dict(baslik="Farsça Çokluk: ـان ve ـها",
aciklama="<p>Bölüm IV'te Osmanlıcadaki <b>Farsça unsurlara</b> geçiyorsun. İlk konu çokluk.</p><p><b>ـان (-ân):</b> Canlılar için kullanılır: <span class='fa'>مرد</span> merd (adam) → <span class='fa'>مردان</span> merdân, <span class='fa'>زن</span> zen (kadın) → <span class='fa'>زنان</span> zenân, <span class='fa'>شاه</span> şâh → <span class='fa'>شاهان</span> şâhân, <span class='fa'>مرغ</span> murg (kuş) → <span class='fa'>مرغان</span> murgân.</p><p><b>ـها (-hâ):</b> Cansızlar için kullanılır: <span class='fa'>سنك</span> seng (taş) → <span class='fa'>سنكها</span> senghâ, <span class='fa'>دارو</span> dârû (ilaç) → <span class='fa'>داروها</span> dârûhâ.</p><p><b>Ses değişmeleri:</b> Sonu okunmayan <span class='fa'>ه</span> ile biten kelimede <span class='fa'>ه</span> düşer, <span class='fa'>كان</span> (-gân) gelir: <span class='fa'>بنده</span> → <span class='fa'>بندكان</span> bendegân, <span class='fa'>خواجه</span> → <span class='fa'>خواجكان</span> hâcegân. Sonu <span class='fa'>ا</span> ya da <span class='fa'>و</span> olan kelimede araya <span class='fa'>ی</span> girer: <span class='fa'>دانا</span> → <span class='fa'>دانایان</span> dânâyân.</p>",
tablolar=[dict(baslik="Farsça çokluk",satirlar=[["Ek","Nerede","Örnek"],["ـان","canlılar","مردان merdân · زنان zenân"],["ـها","cansızlar","سنكها senghâ · داروها dârûhâ"],["ـكان","ه ile biten","بندكان bendegân · خواجكان hâcegân"],["ـیان","ا / و ile biten","دانایان dânâyân"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["ـان","canlı çokluğu","merdân"],["ـها","cansız çokluğu","senghâ"],["ـكان","ه düşer","bendegân"],["ـیان","araya ی","dânâyân"],["مرد","adam","merd"],["زن","kadın","zen"]],
notlar=["<b>Arapça kelimeye Farsça ek:</b> Osmanlıcada Arapça kelimeler de Farsça çokluk alabilir: <span class='fa'>طالبان</span> tâlibân, <span class='fa'>عاشقان</span> âşıkân.","<b>Türkçe ekle karşılaştır:</b> Aynı kelime Türkçe <span class='fa'>ـلر</span> da alabilir: <span class='fa'>دوستلر</span>، <span class='fa'>دوستان</span>. Farsça ek daha edebî bir söyleyiştir."],
ornekler=C("""
مردان|merdân|
زنان|zenân|
شاهان|şâhân|
مرغان|murgân|
بندكان|bendegân|
خواجكان|hâcegân|
دانایان|dânâyân|
دوستان|dostân|
سنكها|senghâ|
داروها|dârûhâ|""")),
bosluk=bosluk("""
مردڭ چوقلغی ___ در.|مردان|مردها|مردكان|Merdin çokluğu merdândır.
سنكڭ چوقلغی ___ در.|سنكها|سنكان|سنكیان|Sengin çokluğu senghâdır.
بنده‌نڭ چوقلغی ___ در.|بندكان|بنده‌ها|بنده‌ان|Bendenin çokluğu bendegândır.
دانانڭ چوقلغی ___ در.|دانایان|داناها|دانان|Dânânın çokluğu dânâyândır.
جانلیلر ایچون ___ كلیر.|ان|ها|ات|Canlılar için ân gelir.
جانسزلر ایچون ___ كلیر.|ها|ان|ین|Cansızlar için hâ gelir.
داروڭ چوقلغی ___ در.|داروها|داروان|دارویان|Dârûnun çokluğu dârûhâdır.
دوستڭ فارسی چوقلغی ___ در.|دوستان|دوستها|دوستكان|Dostun Fârisî çokluğu dostândır."""),
secim=secim("""
زنان|زنها|Kadın canlıdır: ـان.|«Zenân» (kadınlar) hangisi?
شاهان|شاهها|Şah canlıdır: ـان.|«Şâhân» hangisi?
مرغان|مرغها|Kuş canlıdır: ـان.|«Murgân» (kuşlar) hangisi?
خواجكان|خواجه‌ها|ه düşer, -gân gelir.|«Hâcegân» hangisi?
یاران|یارها|Yâr canlıdır: ـان.|«Yârân» (dostlar) hangisi?
عاشقان|عاشقها|Âşık canlıdır: ـان.|«Âşıkân» hangisi?
سنكها|سنكان|Taş cansızdır: ـها.|«Senghâ» (taşlar) hangisi?
داروها|داروان|İlaç cansızdır: ـها.|«Dârûhâ» (ilaçlar) hangisi?"""),
diyaloglar=[dict(baslik="İlk Farsça Dersi",durum="Kemal Bey akşam sahafta Ali'ye Farsçaya başlatıyor.",kisiler={"Kemal Bey":3,"Ali":1},satirlar=D("""
Kemal Bey|علی، عربی بیتدی؛ بو آقشام فارسی‌یه باشلایورز.|Ali, Arabî bitti; bu akşam Fârisîye başlıyoruz.|Ali, Arapça bitti; bu akşam Farsçaya başlıyoruz.
Ali|فارسی ده عربی كبی می؟|Fârisî de Arabî gibi mi?|Farsça da Arapça gibi mi?
Kemal Bey|خیر، فارسیده اكلر واردر، تركجه كبی.|Hayır, Fârisîde ekler vardır, Türkçe gibi.|Hayır, Farsçada ekler vardır, Türkçe gibi.
Ali|چوقلق ناصل یاپیلیر؟|Çokluk nasıl yapılır?
Kemal Bey|جانلیلر ان آلیر: مرد، مردان؛ زن، زنان.|Canlılar ân alır: merd, merdân; zen, zenân.|Canlılar -ân alır: merd, merdân; zen, zenân.
Ali|یا جانسزلر؟|Ya cansızlar?
Kemal Bey|ها آلیر: سنك، سنكها.|Hâ alır: seng, senghâ.|-hâ alır: seng, senghâ.
Ali|بنده‌نڭ چوقلغی بنده‌ان می؟|Bendenin çokluğu bende-ân mı?
Kemal Bey|خیر، ه دوشر: بندكان.|Hayır, he düşer: bendegân.
Ali|خواجه ده خواجكان اولور اویله ایسه!|Hâce de hâcegân olur öyle ise!|Hoca da hâcegân olur öyleyse!
Kemal Bey|آفرین. دانا ایسه دانایان اولور، آرایه ی كیرر.|Aferin. Dânâ ise dânâyân olur, araya ye girer.
Ali|یاران و دوستان، سزه تشكر ایدرم!|Yârân ve dostân, size teşekkür ederim!|Dostlar, size teşekkür ederim!"""))],
esle=esle("""
مردان|آدملر
زنان|قادینلر
مرغان|قوشلر
سنكها|طاشلر
داروها|ایلاجلر
دانایان|بیلكیلر"""),
okuma=dict(baslik="فارسی چوقلق",baslikTr="Farsça Çokluk",paragraflar=P("""
فارسیده چوقلق ایچون ایكی اك واردر. جانلیلر ان آلیر: مرد، مردان؛ زن، زنان؛ شاه، شاهان؛ مرغ، مرغان.|Fârisîde çokluk için iki ek vardır. Canlılar ân alır: merd, merdân; zen, zenân; şâh, şâhân; murg, murgân.|Farsçada çokluk için iki ek vardır. Canlılar -ân alır: merd, merdân; zen, zenân; şâh, şâhân; murg, murgân.
جانسزلر ها آلیر: سنك، سنكها؛ دارو، داروها. صوڭی ه اولان كلمه‌ده ه دوشر و كان كلیر: بنده، بندكان؛ خواجه، خواجكان.|Cansızlar hâ alır: seng, senghâ; dârû, dârûhâ. Sonu he olan kelimede he düşer ve gân gelir: bende, bendegân; hâce, hâcegân.|Cansızlar -hâ alır: seng, senghâ; dârû, dârûhâ. Sonu he olan kelimede he düşer ve -gân gelir: bende, bendegân; hâce, hâcegân.
صوڭی ا اولان كلمه‌ده آرایه ی كیرر: دانا، دانایان. عربی كلمه‌لر ده بو اكلری آلیر: طالبان، عاشقان.|Sonu elif olan kelimede araya ye girer: dânâ, dânâyân. Arabî kelimeler de bu ekleri alır: tâlibân, âşıkân.|Sonu elif olan kelimede araya ye girer: dânâ, dânâyân. Arapça kelimeler de bu ekleri alır: tâlibân, âşıkân."""),
sorular=Q("""
فارسیده چوقلق ایچون قاچ اك وار؟|Fârisîde çokluk için kaç ek var?|ایكی|بر|اوچ
جانلیلر هانكی اكی آلیر؟|Canlılar hangi eki alır?|ان|ها|ات
سنكڭ چوقلغی نه‌در؟|Sengin çokluğu nedir?|سنكها|سنكان|سنكات
بنده‌نڭ چوقلغنده نه دوشر؟|Bendenin çokluğunda ne düşer?|ه|ن|د
دانایانده آرایه نه كیرر؟|Dânâyânda araya ne girer?|ی|و|ه""")),
kur=kur("""
Canlılar ân alır.|جانلیلر ان آلیر.|ها جانسزلر
Merdân ve zenân geldi.|مردان و زنان كلدی.|مرغان كیتدی
Bendenin çokluğu bendegândır.|بنده‌نڭ چوقلغی بندكاندر.|خواجكان دانایان
Senghâ yolda kaldı.|سنكها یولده قالدی.|داروها اوده"""),
kelimeler=kelime("""
مرد|merd|adam, er|isim|Farsça|ار كیشی|er kişi|مرد بر آدم.|Merd bir adam.|Mert bir adam.|مرد
زن|zen|kadın|isim|Farsça|قادین|kadın|زن و مرد.|Zen ve merd.|Kadın ve erkek.|زن
شاه|şâh|hükümdar|isim|Farsça|پادشاه|pâdişâh|شاه كلدی.|Şâh geldi.|Hükümdar geldi.|شاه
مرغ|murg|kuş|isim|Farsça|قوش|kuş|مرغ اوچدی.|Murg uçtu.|Kuş uçtu.|مرغ
بنده|bende|kul|isim|Farsça|قول|kul|بنده‌ڭز.|Bendeniz.|Kulunuz, ben.|بنده بنده‌نڭ
دانا|dânâ|bilgin|sıfat|Farsça|بیلن|bilen|دانا بر آدم.|Dânâ bir adam.|Bilgin bir adam.|دانا
سنك|seng|taş|isim|Farsça|طاش|taş|سنك قلبلی.|Seng kalbli.|Taş kalpli.|سنك سنكڭ
دارو|dârû|ilaç|isim|Farsça|ایلاج|ilaç|دارو ایچدی.|Dârû içti.|İlaç içti.|دارو داروڭ
مردان|merdân|adamlar, yiğitler|isim|Farsça|مردلر|merdler|مردان كلدی.|Merdân geldi.|Yiğitler geldi.|مردان
زنان|zenân|kadınlar|isim|Farsça|قادینلر|kadınlar|زنان و مردان.|Zenân ve merdân.|Kadınlar ve erkekler.|زنان
شاهان|şâhân|hükümdarlar|isim|Farsça|پادشاهلر|pâdişâhlar|شاهانڭ حكایه‌سی.|Şâhânın hikâyesi.|Hükümdarların hikâyesi.|شاهان شاهانڭ
مرغان|murgân|kuşlar|isim|Farsça|قوشلر|kuşlar|مرغان اوچدی.|Murgân uçtu.|Kuşlar uçtu.|مرغان
بندكان|bendegân|kullar|isim|Farsça|قوللر|kullar|الله‌ڭ بندكانی.|Allah'ın bendegânı.|Allah'ın kulları.|بندكان بندكانی
خواجكان|hâcegân|hocalar, efendiler|isim|Farsça|خواجه‌لر|hâceler|خواجكان مجلسی.|Hâcegân meclisi.|Hocalar meclisi.|خواجكان
دانایان|dânâyân|bilginler|isim|Farsça|دانالر|dânâlar|دانایان سوزی.|Dânâyân sözü.|Bilginlerin sözü.|دانایان
دوستان|dostân|dostlar|isim|Farsça|دوستلر|dostlar|یاران و دوستان.|Yârân ve dostân.|Dostlar.|دوستان
یاران|yârân|dostlar|isim|Farsça|یارلر|yârler|یاران كلدی.|Yârân geldi.|Dostlar geldi.|یاران
عاشقان|âşıkân|âşıklar|isim|Farsça|عاشقلر|âşıklar|عاشقان یولی.|Âşıkân yolu.|Âşıkların yolu.|عاشقان
سنكها|senghâ|taşlar|isim|Farsça|طاشلر|taşlar|سنكها یولده.|Senghâ yolda.|Taşlar yolda.|سنكها
داروها|dârûhâ|ilaçlar|isim|Farsça|ایلاجلر|ilaçlar|داروها دولابده.|Dârûhâ dolapta.|İlaçlar dolapta.|داروها"""),
hikaye=dict(baslik="ایلك فارسی درسی",baslikTr="İlk Farsça Dersi",paragraflar=P("""
بر آقشام كمال بك دكانه فارسی بر كتاب كتیردی. «علی، عربی‌یی بیتیردك؛ شیمدی فارسی‌یه باشلایه‌لم» دیدی.|Bir akşam Kemal Bey dükkâna Fârisî bir kitap getirdi. «Ali, Arabîyi bitirdik; şimdi Fârisîye başlayalım» dedi.|Bir akşam Kemal Bey dükkâna Farsça bir kitap getirdi. «Ali, Arapçayı bitirdik; şimdi Farsçaya başlayalım» dedi.
«فارسیده چوقلق قولایدر. جانلیلر ان آلیر: مرد مردان، زن زنان، شاه شاهان، مرغ مرغان اولور.»|«Fârisîde çokluk kolaydır. Canlılar ân alır: merd merdân, zen zenân, şâh şâhân, murg murgân olur.»|«Farsçada çokluk kolaydır. Canlılar -ân alır: merd merdân, zen zenân, şâh şâhân, murg murgân olur.»
«جانسزلر ها آلیر: سنك سنكها، دارو داروها.» علی صوردی: «یا بنده؟» كمال بك: «ه دوشر، بندكان اولور؛ خواجه ده خواجكان» دیدی.|«Cansızlar hâ alır: seng senghâ, dârû dârûhâ.» Ali sordu: «Ya bende?» Kemal Bey: «He düşer, bendegân olur; hâce de hâcegân» dedi.|«Cansızlar -hâ alır: seng senghâ, dârû dârûhâ.» Ali sordu: «Ya bende?» Kemal Bey: «He düşer, bendegân olur; hâce de hâcegân» dedi.
«دانا ایسه دانایان اولور. عربی كلمه‌لر ده بو اكی آلیر: عاشق، عاشقان.» علی دفترینه هپسنی یازدی.|«Dânâ ise dânâyân olur. Arabî kelimeler de bu eki alır: âşık, âşıkân.» Ali defterine hepsini yazdı.|«Dânâ ise dânâyân olur. Arapça kelimeler de bu eki alır: âşık, âşıkân.» Ali defterine hepsini yazdı.
صوكره كمال بك كتابدن بر حكایه اوقودی: بر شاه یولده فقیر بر مرده راست كلیر. مرد اوڭا: «شاهانڭ ده، بندكانڭ ده صاحبی بردر» دیر.|Sonra Kemal Bey kitaptan bir hikâye okudu: Bir şâh yolda fakîr bir merde rast gelir. Merd ona: «Şâhânın da, bendegânın da sâhibi birdir» der.|Sonra Kemal Bey kitaptan bir hikâye okudu: Bir şah yolda yoksul bir adama rastlar. Adam ona: «Hükümdarların da, kulların da sahibi birdir» der.
احمد افندی دیڭله‌یوردی: «بو حكایه‌یی دانایان چوق سور. زنان و مردان هپ اوقور.»|Ahmed Efendi dinliyordu: «Bu hikâyeyi dânâyân çok sever. Zenân ve merdân hep okur.»|Ahmed Efendi dinliyordu: «Bu hikâyeyi bilginler çok sever. Kadınlar ve erkekler hep okur.»
كیدركن علی كولدی: «یاران و دوستان، الوداع!» كمال بك ده كولدی: «آفرین، ایلك درسده فارسی چوقلغی اوكرندڭ.»|Giderken Ali güldü: «Yârân ve dostân, elvedâ!» Kemal Bey de güldü: «Aferin, ilk derste Fârisî çokluğu öğrendin.»|Giderken Ali güldü: «Dostlar, elveda!» Kemal Bey de güldü: «Aferin, ilk derste Farsça çokluğu öğrendin.»"""),
sorular=Q("""
كمال بك نه كتیردی؟|Kemal Bey ne getirdi?|فارسی بر كتاب|عربی بر كتاب|بر مكتوب
جانلیلر هانكی اكی آلیر؟|Canlılar hangi eki alır?|ان|ها|لر
دارونڭ چوقلغی نه‌در؟|Dârûnun çokluğu nedir?|داروها|داروان|دارویان
خواجه‌نڭ چوقلغی نه‌در؟|Hâcenin çokluğu nedir?|خواجكان|خواجه‌ها|خواجان
حكایه‌ده شاه كیمه راست كلیر؟|Hikâyede şâh kime rast gelir?|فقیر بر مرده|بر مرغه|بر زنه
مرده كوره شاهانڭ صاحبی ناصل؟|Merde göre şâhânın sâhibi nasıl?|بردر|ایكیدر|یوقدر
علی كیدركن نه دیدی؟|Ali giderken ne dedi?|یاران و دوستان، الوداع|مرغان اوچدی|بندكان"""),
ozet=dict(tr="Kemal Bey Ali'ye Farsçaya başlattı; -ân ve -hâ ekleriyle çokluğu, -gân ve -yân değişmelerini öğretti, bir şah hikâyesi okudu.",parca="علی فارسی چوقلغی كمال بكدن اوكرندی.".split(),sahte=["عربی","مرغان"])))
yaz(U)
