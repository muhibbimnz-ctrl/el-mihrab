"""Nasihat bölümüne ikinci ek (28 Aralık 2026): âyet ve hadisler. Depo kökünden: python3 tools/nasihat_ek_2026_12b.py
Hadisin sonundaki (kitap, ibare) çifti, metnin depodaki hadis külliyatında (data/hadis/ara) bulunduğunu yoklar; bulunmayan eklenmez."""
import json, re
P = 'data/nasihat.json'
H = [  # (konu, başlık, metin, kaynak, kısa nasihat, (külliyat, aranan ibare))
 ('tovbe', 'Son nefese kadar', 'Can boğaza gelmedikçe Allah, kulunun tövbesini kabul eder.', 'Tirmizî, Daavât 98', 'Geç kaldım deme; ama yarına da bırakma, son nefesin vakti belli değildir.', ('tirmidhi', 'يقبل توبه العبد ما لم يغرغر')),
 ('tovbe', 'Açık kapı', 'Allah, gündüz günah işleyen tövbe etsin diye geceleyin, gece günah işleyen tövbe etsin diye gündüzün elini açar. Bu, güneş battığı yerden doğuncaya kadar böyledir.', 'Müslim, Tevbe 31', 'Gece yatmadan bir dakika ayır: bugünün hesabını gör, af dile.', ('muslim', 'يبسط يده بالليل ليتوب مسيء النهار')),
 ('tovbe', 'Peygamberin istiğfarı', 'Vallahi ben günde yetmişten fazla Allah’tan bağışlanma diler, O’na tövbe ederim.', 'Buhârî, Daavât 3', 'O böyle yapıyorsa bizim ihtiyacımız çok daha fazladır. Günde yüz istiğfarı âdet edin.', ('bukhari', 'اني لاستغفر الله واتوب اليه في اليوم اكثر من سبعين مره')),
 ('tovbe', 'Günahsız gibi', 'Günahından tövbe eden, hiç günah işlememiş gibidir.', 'İbn Mâce, Zühd 30', 'Geçmişin yükünü sırtında taşıma; samimi tövbe onu siler.', ('ibnmajah', 'التائب من الذنب كمن لا ذنب له')),
 ('tovbe', 'Sevinen Rab', 'Allah, kulunun tövbesine, sizden birinin ıssız çölde kaybettiği devesini buluvermesine sevinmesinden daha çok sevinir.', 'Buhârî, Daavât 4; Müslim, Tevbe 7', 'Rabbinden utanıp uzaklaşma; O, dönüşünü bekliyor.', ('bukhari', 'افرح بتوبه عبده من احدكم سقط علي بعيره')),
 ('tovbe', 'Günahı itiraf', 'Kul günahını itiraf edip tövbe ederse Allah da onun tövbesini kabul eder.', 'Buhârî, Meğâzî 34; Müslim, Tevbe 56', 'Hatanı kimseye değil, Rabbine anlat; bahane aramadan “ben yaptım” de.', ('bukhari', 'اذا اعترف ثم تاب تاب الله عليه')),
 ('mal', 'Temiz kazanç', 'Kim temiz kazancından bir hurma değerinde sadaka verirse —Allah yalnız temiz olanı kabul eder— Allah onu kabul buyurur ve dağ gibi oluncaya kadar büyütür.', 'Buhârî, Zekât 8; Müslim, Zekât 63', 'Verdiğinin azlığından utanma; helal olmasına bak.', ('bukhari', 'من تصدق بعدل تمره من كسب طيب')),
 ('mal', 'Yarım hurma', 'Yarım hurma ile de olsa kendinizi ateşten koruyun; onu da bulamayan güzel bir sözle korunsun.', 'Buhârî, Edeb 34; Müslim, Zekât 68', 'İyilik için zengin olmak gerekmez; tatlı bir söz de sadakadır.', ('bukhari', 'فمن لم يجد فبكلمه طيبه')),
 ('mal', 'Veren el', 'Üstteki (veren) el, alttaki (alan) elden hayırlıdır. Vermeye bakmakla yükümlü olduklarından başla.', 'Buhârî, Zekât 18; Müslim, Zekât 95', 'Önce evine, sonra akrabana, sonra komşuna bak.', ('bukhari', 'اليد العليا خير من اليد السفلي')),
 ('mal', 'El emeği', 'Hiç kimse kendi elinin emeğinden daha hayırlı bir şey yememiştir. Allah’ın peygamberi Dâvûd da kendi elinin emeğini yerdi.', 'Buhârî, Büyû‘ 15', 'Hiçbir helal işten utanma; utanılacak olan başkasına yük olmaktır.', ('bukhari', 'ما اكل احد طعاما قط خيرا من ان ياكل من عمل يده')),
 ('mal', 'Aldatan bizden değildir', 'Bizi aldatan bizden değildir.', 'Müslim, Îmân 164', 'Satarken malın kusurunu söyle; kazancın bereketi doğruluktadır.', ('muslim', 'من غشنا فليس منا')),
 ('mal', 'Kolaylık gösteren', 'Satarken, alırken ve hakkını isterken kolaylık gösteren kimseye Allah merhamet etsin.', 'Buhârî, Büyû‘ 16', 'Alışverişte son kuruşun peşine düşme; gönül almak da kazançtır.', ('bukhari', 'رحم الله رجلا سمحا اذا باع')),
 ('mal', 'Ödemek niyetiyle', 'Kim insanların malını ödemek niyetiyle alırsa Allah onun adına öder; kim de yok etmek niyetiyle alırsa Allah onu yok eder.', 'Buhârî, İstikrâz 2', 'Borcunu bir yere yaz, vaktini geçirme; niyetin sağlam olsun.', ('bukhari', 'من اخذ اموال الناس يريد اداءها')),
 ('mal', 'Gönül zenginliği', 'Zenginlik mal çokluğu değildir; asıl zenginlik gönül zenginliğidir.', 'Buhârî, Rikak 15; Müslim, Zekât 120', 'Elindekine razı olan, dünyanın en zenginidir.', ('bukhari', 'ليس الغني عن كثره العرض')),
 ('mal', 'İki vadi altın', 'Âdemoğlunun iki vadi dolusu malı olsa üçüncüsünü ister. Onun gözünü ancak toprak doyurur. Allah tövbe edenin tövbesini kabul eder.', 'Buhârî, Rikak 10; Müslim, Zekât 116', '“Biraz daha olsun” hiç bitmez; “yeter” demeyi öğren.', ('bukhari', 'لو كان لابن ادم واديان من مال لابتغي ثالثا')),
 ('mal', 'Bugün helalleş', 'Kimin üzerinde kardeşinin namusuna veya malına dair bir hak varsa, altının ve gümüşün geçmeyeceği gün gelmeden bugün onunla helalleşsin.', 'Buhârî, Mezâlim 10', 'Kırdığın ya da hakkını aldığın biri varsa bugün ara; ahirete bırakma.', ('bukhari', 'من عرضه او شيء فليتحلله منه اليوم')),
 ('mal', 'Aileye harcanan', 'Allah yolunda, köle azadında, yoksula sadakada ve ailene harcadığın dinarların sevabı en büyük olanı, ailene harcadığındır.', 'Müslim, Zekât 39', 'Evinin rızkı için çalışırken ibadette olduğunu hatırla.', ('muslim', 'اعظمها اجرا الذي انفقته علي اهلك')),
 ('namaz', 'İki serin vakit', 'İki serinlik namazını (sabah ve ikindiyi) kılan cennete girer.', 'Buhârî, Mevâkît 26; Müslim, Mesâcid 215', 'Uykunun ve işin en ağır geldiği iki vakti koru; gerisi kolaylaşır.', ('bukhari', 'من صلي البردين دخل الجنه')),
 ('namaz', 'Aradaki günahlar', 'Büyük günahlardan sakınıldığı sürece beş vakit namaz, cumadan cumaya ve ramazandan ramazana, aralarındaki günahlara kefarettir.', 'Müslim, Tahâret 16', 'Her namaz yeni bir başlangıçtır; bir öncekinden sonra ne olduysa temizle.', ('muslim', 'الصلوات الخمس والجمعه الي الجمعه')),
 ('namaz', 'Yatsı ve sabah', 'Yatsıyı cemaatle kılan gecenin yarısını, sabahı da cemaatle kılan bütün geceyi namazla geçirmiş gibidir.', 'Müslim, Mesâcid 260', 'Geceyi ihya etmek isteyen önce sabah namazına kalksın.', ('muslim', 'من صلي العشاء في جماعه فكانما قام نصف الليل')),
 ('namaz', 'Gece namazı', 'Farz namazdan sonra en faziletli namaz gece namazıdır.', 'Müslim, Sıyâm 202', 'Sabah ezanından on dakika önce kalk, iki rekât kıl.', ('muslim', 'وافضل الصلاه بعد الفريضه صلاه الليل')),
 ('namaz', 'Namazda acele etme', 'Namaza kalktığında güzelce abdest al, sonra kıbleye dön ve tekbir getir… Rükûda organların yatışıncaya kadar dur… Secdede organların yatışıncaya kadar dur.', 'Buhârî, İsti’zân 18; Müslim, Salât 46', 'Namazdan çalma; her rükünde bir nefes dur.', ('bukhari', 'ثم اركع حتي تطمين راكعا')),
 ('dua', 'Acele etmeyen', 'Biriniz “Dua ettim de kabul edilmedi” diyerek acele etmediği sürece duası kabul olunur.', 'Buhârî, Daavât 22; Müslim, Zikir 90', 'Duanın karşılığı bazen gecikir, bazen başka gelir; istemeyi bırakma.', ('bukhari', 'يستجاب لاحدكم ما لم يعجل')),
 ('dua', 'Gıyabında dua', 'Müslüman bir kul, yanında olmayan kardeşine dua ederse melek “Sana da aynısı verilsin” der.', 'Müslim, Zikir 86', 'Bugün bir arkadaşının adını anarak dua et; haberi olmasın.', ('muslim', 'يدعو لاخيه بظهر الغيب')),
 ('dua', 'Gecenin son üçte biri', 'Rabbimiz her gece, gecenin son üçte biri kalınca (rahmetiyle) dünya semasına iner ve “Bana dua eden yok mu, kabul edeyim? Benden isteyen yok mu, vereyim? Bağışlanma dileyen yok mu, bağışlayayım?” buyurur.', 'Buhârî, Teheccüd 14; Müslim, Müsâfirîn 168', 'Uykun kaçtığında telefona değil, duaya uzan.', ('bukhari', 'من يدعوني فاستجيب له من يسالني فاعطيه')),
 ('dua', 'Allah’tan iste', 'İstediğinde Allah’tan iste, yardım dilediğinde Allah’tan yardım dile.', 'Tirmizî, Kıyâmet 59', 'Kapı kapı dolaşmadan önce bir kere secdeye var.', ('tirmidhi', 'اذا سالت فاسال الله واذا استعنت فاستعن بالله')),
 ('dua', 'Diri ile ölü', 'Rabbini zikreden ile zikretmeyenin misali, diri ile ölü gibidir.', 'Buhârî, Daavât 66', 'Yolda, işte, mutfakta dilin boş kalmasın; kalp zikirle canlanır.', ('bukhari', 'مثل الذي يذكر ربه والذي لا يذكر')),
 ('dua', 'Dile hafif, mizanda ağır', 'İki söz vardır ki dile hafif, mizanda ağır, Rahmân’a sevimlidir: Sübhânallâhi ve bi-hamdihî, sübhânallâhi’l-azîm.', 'Buhârî, Daavât 65; Müslim, Zikir 31', 'Bir yerden bir yere yürürken bunu söylemeyi âdet et.', ('bukhari', 'كلمتان خفيفتان علي اللسان ثقيلتان في الميزان')),
 ('dua', 'Kalbin sebatı', 'Ey kalpleri hâlden hâle çeviren! Kalbimi dinin üzere sabit kıl.', 'Tirmizî, Kader 7', 'Bu, Resûlullah’ın en çok yaptığı dualardandı; ezberle ve sık söyle.', ('tirmidhi', 'يا مقلب القلوب ثبت قلبي علي دينك')),
 ('aile', 'Önce annen', 'Bir adam “Güzel davranmama en lâyık olan kim?” diye sordu. “Annen” buyurdu. “Sonra kim?” “Annen.” “Sonra kim?” “Annen.” “Sonra kim?” “Baban.”', 'Buhârî, Edeb 2; Müslim, Birr 1', 'Annen hayattaysa bugün sesini duy; değilse adına dua et.', ('bukhari', 'من احق بحسن صحابتي')),
 ('aile', 'Hepiniz çobansınız', 'Hepiniz çobansınız ve hepiniz güttüğünüzden sorumlusunuz.', 'Buhârî, Cum‘a 11; Müslim, İmâre 20', 'Evindekilerin rızkı kadar dininden ve ahlakından da sorumlusun.', ('bukhari', 'كلكم راع وكلكم مسيول عن رعيته')),
 ('aile', 'Babanın rızası', 'Rabbin rızası babanın rızasında, Rabbin öfkesi babanın öfkesindedir.', 'Tirmizî, Birr 3', 'Anne babanın gönlü kırıksa önce onu onar.', ('tirmidhi', 'رضا الرب في رضا الوالد')),
 ('aile', 'Burnu yere sürtülsün', 'Ana babasından birine yahut ikisine ihtiyarlıklarında yetişip de cennete giremeyen kimsenin burnu yere sürtülsün.', 'Müslim, Birr 9', 'Yaşlı ana baba evin yükü değil, cennet kapısıdır.', ('muslim', 'رغم انف ثم رغم انف')),
 ('aile', 'Gerçek sıla', 'Akrabalık bağını koruyan, iyiliğe karşılık veren değil; kendisiyle ilgi kesildiğinde bile bağını sürdürendir.', 'Buhârî, Edeb 15', '“O beni aramıyor” deme; ilk arayan sen ol.', ('bukhari', 'ليس الواصل بالمكافي')),
 ('aile', 'İki kız evlat', 'Kim iki kız çocuğunu büyüyünceye kadar yetiştirirse, kıyamet günü o ve ben şöyle (yan yana) geliriz.', 'Müslim, Birr 149', 'Kız evladını sevgiyle büyütmek, Resûlullah’a komşu eden bir ameldir.', ('muslim', 'من عال جاريتين حتي تبلغا')),
 ('aile', 'Bir huyunu beğenmezse', 'Mümin bir erkek mümin bir kadına kin beslemesin; bir huyunu beğenmezse başka bir huyundan hoşnut olur.', 'Müslim, Radâ‘ 61', 'Eşinin güzel yanlarını say; kusur gözünde küçülür.', ('muslim', 'لا يفرك مؤمن مؤمنه')),
 ('aile', 'Emin komşu', 'Kötülüğünden komşusunun emin olmadığı kimse cennete giremez.', 'Müslim, Îmân 73', 'Gürültünle, sözünle, bakışınla komşunu tedirgin etme.', ('muslim', 'لا يدخل الجنه من لا يامن جاره بوايقه')),
 ('niyet', 'Ortak kabul etmem', 'Allah Teâlâ buyurdu: “Ben ortakların ortaklığa en az muhtaç olanıyım. Kim bir amel işler de onda benden başkasını bana ortak ederse, onu da ortağını da terk ederim.”', 'Müslim, Zühd 46', 'İyiliğini paylaşmadan önce sor: bunu kim için yaptım?', ('muslim', 'انا اغني الشركاء عن الشرك')),
 ('niyet', 'Duyurmak için yapan', 'Kim yaptığını duyurmak için yaparsa Allah onun (gizli niyetini) duyurur; kim gösteriş yaparsa Allah onun gösterişini açığa çıkarır.', 'Buhârî, Rikak 36; Müslim, Zühd 47', 'Her hafta kimsenin bilmediği bir iyiliğin olsun.', ('bukhari', 'من سمع سمع الله به')),
 ('niyet', 'Niyetin sevabı', 'Kim bir iyiliğe niyet eder de yapamazsa Allah onu kendi katında tam bir iyilik olarak yazar.', 'Buhârî, Rikak 31; Müslim, Îmân 207', 'Güzel niyetleri çoğalt; gücün yetmese de sevabı kaybolmaz.', ('bukhari', 'فمن هم بحسنه فلم يعملها كتبها الله له عنده حسنه كامله')),
 ('niyet', 'Din kolaylıktır', 'Din kolaylıktır. Kim dinde aşırıya giderse din ona galip gelir. Orta yolu tutun, müjdeleyin.', 'Buhârî, Îmân 29', 'Kendine kaldıramayacağın yük yükleme; doğru yolda yavaş da olsa yürü.', ('bukhari', 'ان الدين يسر ولن يشاد الدين احد الا غلبه')),
 ('sabir', 'Müminin işi', 'Müminin hâline şaşılır! Her işi kendisi için hayırdır; bu yalnız mümine mahsustur. Sevinirse şükreder, hayır olur; darlığa düşerse sabreder, o da hayır olur.', 'Müslim, Zühd 64', 'Bugün başına ne geldiyse iki cevabın var: şükür ya da sabır.', ('muslim', 'عجبا لامر المومن')),
 ('sabir', 'Diken bile', 'Müslümanın başına gelen yorgunluk, hastalık, tasa, keder, eziyet ve gam, hatta ayağına batan diken sebebiyle Allah onun günahlarından bir kısmını bağışlar.', 'Buhârî, Merdâ 1; Müslim, Birr 52', 'Çektiğin hiçbir şey boşa gitmiyor.', ('bukhari', 'ما يصيب المسلم من نصب ولا وصب')),
 ('sabir', 'İlk anda', 'Sabır, ancak musibetin ilk sarsıntısındadır.', 'Buhârî, Cenâiz 31; Müslim, Cenâiz 15', 'Haberi aldığın ilk an dilini tut; “innâ lillâh” de.', ('bukhari', 'انما الصبر عند الصدمه الاولي')),
 ('sabir', 'Sabretmeye çalışan', 'Kim sabretmeye çalışırsa Allah ona sabır verir. Kimseye sabırdan daha hayırlı ve geniş bir şey verilmemiştir.', 'Buhârî, Zekât 50; Müslim, Zekât 124', 'Sabır doğuştan gelmez; her denemede biraz büyür.', ('bukhari', 'ومن يتصبر يصبره الله')),
 ('sabir', 'Sana yarayana sarıl', 'Sana faydası olana sarıl, Allah’tan yardım iste ve âciz kalma. Başına bir şey gelirse “Şöyle yapsaydım böyle olurdu” deme; “Allah’ın takdiridir, dilediğini yapar” de.', 'Müslim, Kader 34', '“Keşke” kapısını kapat; elinden gelene bak.', ('muslim', 'احرص علي ما ينفعك واستعن بالله ولا تعجز')),
 ('sabir', 'Aşağındakine bak', 'Sizden aşağıda olana bakın, üstünüzde olana bakmayın. Allah’ın size verdiği nimeti küçümsememeniz için bu daha uygundur.', 'Müslim, Zühd 9', 'Kıyas nimeti gizler; elindekini gör.', ('muslim', 'انظروا الي من اسفل منكم')),
 ('sabir', 'Allah’ın sevdiği', 'Mükâfatın büyüklüğü belanın büyüklüğüyledir. Allah bir topluluğu severse onları imtihan eder.', 'Tirmizî, Zühd 56', 'Sıkıntı, terk edildiğinin işareti değildir.', ('tirmidhi', 'ان عظم الجزاء مع عظم البلاء')),
 ('nefis', 'Dil ve iffet', 'Kim bana iki çenesi ile iki bacağı arasını (dilini ve iffetini) koruma sözü verirse ben de ona cennete kefil olurum.', 'Buhârî, Rikak 23', 'Dilini ve iffetini koruyanın yolu açıktır.', ('bukhari', 'من يضمن لي ما بين لحييه')),
 ('nefis', 'Perdeler', 'Cehennem nefsin arzularıyla, cennet nefsin hoşlanmadığı şeylerle perdelenmiştir.', 'Buhârî, Rikak 28; Müslim, Cennet 1', 'Ağır gelen iyilik, çoğu zaman doğru kapıdır.', ('bukhari', 'حجبت النار بالشهوات')),
 ('nefis', 'Şüphe vereni bırak', 'Sana şüphe vereni bırak, şüphe vermeyene bak. Doğruluk iç huzurudur, yalan ise huzursuzluktur.', 'Tirmizî, Kıyâmet 60', 'İçin rahat değilse o işte dur, bir daha düşün.', ('tirmidhi', 'دع ما يريبك الي ما لا يريبك')),
 ('nefis', 'İyilik ve günah', 'İyilik güzel ahlaktır. Günah ise içini tırmalayan ve insanların bilmesini istemediğin şeydir.', 'Müslim, Birr 14', 'Gizlemek istediğin işi yapmadan önce kendine sebebini sor.', ('muslim', 'البر حسن الخلق والاثم ما حاك في صدرك')),
 ('nefis', 'Mideyi doldurmak', 'İnsan, midesinden daha kötü bir kap doldurmamıştır. Belini doğrultacak birkaç lokma yeter; mutlaka yiyecekse üçte biri yemeğe, üçte biri suya, üçte biri nefesine.', 'Tirmizî, Zühd 47', 'Sofradan bir lokma eksik kalk.', ('tirmidhi', 'ما ملا ادمي وعاء شرا من بطن')),
 ('nefis', 'Gerçek mücahid', 'Mücahid, nefsiyle mücadele edendir.', 'Tirmizî, Fedâilü’l-cihâd 2', 'Bugün nefsinin bir isteğine “hayır” de; en büyük savaş orada.', ('tirmidhi', 'المجاهد من جاهد نفسه')),
 ('dunya', 'Yolcu ve ağaç', 'Benim dünya ile ne işim var? Ben dünyada, bir ağacın altında gölgelenip sonra onu bırakıp giden yolcu gibiyim.', 'Tirmizî, Zühd 44', 'Gölgeyi mülk sanma; yolun devam ediyor.', ('tirmidhi', 'ما انا في الدنيا الا كراكب استظل تحت شجره')),
 ('dunya', 'Sivrisinek kanadı', 'Dünya Allah katında bir sivrisineğin kanadı kadar değer taşısaydı, kâfire ondan bir yudum su içirmezdi.', 'Tirmizî, Zühd 13', 'Kaybettiğin dünyalık için ağlarken neye ağladığını düşün.', ('tirmidhi', 'لو كانت الدنيا تعدل عند الله جناح بعوضه')),
 ('dunya', 'Malım, malım', 'Âdemoğlu “Malım, malım” der. Ey âdemoğlu! Yiyip tükettiğinden, giyip eskittiğinden, sadaka verip önden gönderdiğinden başka malın mı var?', 'Müslim, Zühd 3', 'Gerçekten senin olan, önden gönderdiğindir.', ('muslim', 'يقول ابن ادم مالي مالي')),
 ('dunya', 'Biri kalır', 'Ölüyü üç şey takip eder; ikisi döner, biri kalır: Ailesi, malı ve ameli. Ailesi ile malı döner, ameli kalır.', 'Buhârî, Rikak 42; Müslim, Zühd 5', 'Seninle kabre girecek arkadaşına bugün yatırım yap.', ('bukhari', 'يتبع الميت ثلاثه')),
 ('dunya', 'Kesilmeyen amel', 'İnsan ölünce ameli kesilir; üç şey bundan müstesnadır: Devam eden sadaka, faydalanılan ilim ve kendisine dua eden hayırlı evlat.', 'Müslim, Vasiyyet 14', 'Senden sonra da sürecek bir iyilik bırak: bir ağaç, bir kitap, bir evlat.', ('muslim', 'اذا مات الانسان انقطع عنه عمله الا من ثلاثه')),
 ('dunya', 'Müminin zindanı', 'Dünya müminin zindanı, kâfirin cennetidir.', 'Müslim, Zühd 1', 'Burada her istediğin olmuyorsa şaşırma; asıl yurt burası değil.', ('muslim', 'الدنيا سجن المومن وجنه الكافر')),
 ('ahlak', 'Doğruluk yolu', 'Doğruluk iyiliğe, iyilik de cennete götürür. Yalan kötülüğe, kötülük de cehenneme götürür.', 'Buhârî, Edeb 69; Müslim, Birr 103', 'Küçük yalan yoktur; şakada bile doğruyu söyle.', ('bukhari', 'ان الصدق يهدي الي البر')),
 ('ahlak', 'Bir beden gibi', 'Müminler birbirini sevmede, birbirine merhamet ve şefkatte bir beden gibidir; bir organ rahatsız olunca bütün beden uykusuzluk ve ateşle ona ortak olur.', 'Buhârî, Edeb 27; Müslim, Birr 66', 'Uzaktaki kardeşinin derdini de duana kat.', ('muslim', 'مثل المومنين في توادهم')),
 ('ahlak', 'Güler yüz', 'Hiçbir iyiliği küçümseme; kardeşini güler yüzle karşılamak bile olsa.', 'Müslim, Birr 144', 'Bugün karşılaştığın ilk kişiye gülümse.', ('muslim', 'لا تحقرن من المعروف شييا')),
 ('ahlak', 'Merhamet edene', 'Merhamet edenlere Rahmân merhamet eder. Yeryüzündekilere merhamet edin ki göktekiler de size merhamet etsin.', 'Tirmizî, Birr 16; Ebû Dâvûd, Edeb 58', 'Bir hayvana su vermek de merhamettir.', ('tirmidhi', 'الراحمون يرحمهم الرحمن')),
 ('ahlak', 'Yumuşaklık', 'Yumuşaklık nerede bulunursa orayı güzelleştirir; nereden çekilip alınırsa orayı çirkinleştirir.', 'Müslim, Birr 78', 'Haklıyken bile sesini alçalt.', ('muslim', 'ان الرفق لا يكون في شيء الا زانه')),
 ('ahlak', 'Üç günden fazla', 'Müslümanın kardeşine üç geceden fazla küs durması helal olmaz. İkisinin hayırlısı, önce selam verendir.', 'Buhârî, Edeb 62; Müslim, Birr 25', 'Küs olduğun biri varsa selamı sen ver.', ('bukhari', 'لا يحل لرجل ان يهجر اخاه فوق ثلاث')),
]
A = [  # (konu, başlık, meal, sure adı, sure, âyetler, kısa nasihat)
 ('tovbe', 'Hemen dönenler', 'Onlar çirkin bir iş yaptıklarında ya da nefislerine zulmettiklerinde Allah’ı hatırlayıp hemen günahlarının bağışlanmasını dilerler. Günahları Allah’tan başka kim bağışlayabilir? Yaptıklarında bile bile ısrar etmezler.', 'Âl-i İmrân', 3, (135,), 'Fark ettiğin an dön; ısrar, günahtan daha ağırdır.'),
 ('tovbe', 'Af dileyen bulur', 'Kim bir kötülük yapar yahut nefsine zulmeder de sonra Allah’tan bağışlanma dilerse, Allah’ı çok bağışlayıcı ve çok merhametli bulur.', 'Nisâ', 4, (110,), 'İstiğfar bir cümledir; ama kapıyı açar.'),
 ('tovbe', 'Tövbeyi kabul eden', 'Kullarının tövbesini kabul eden, kötülükleri affeden ve yaptıklarınızı bilen O’dur.', 'Şûrâ', 42, (25,), 'Seni en iyi bilen, seni en çok affedendir.'),
 ('tovbe', 'İyiliğe çevrilen', 'Ancak tövbe edip inanan ve iyi iş yapanlar başka; Allah onların kötülüklerini iyiliklere çevirir. Allah çok bağışlayandır, çok merhamet edendir.', 'Furkān', 25, (70,), 'Geçmişin silinmekle kalmaz, iyiliğe de dönüşebilir.'),
 ('tovbe', 'Kullarıma haber ver', 'Kullarıma haber ver: Ben çok bağışlayanım, çok merhamet edenim.', 'Hicr', 15, (49,), 'Bu haberi ümidini kesmiş birine ulaştır.'),
 ('mal', 'Yedi başak', 'Mallarını Allah yolunda harcayanların hâli, her başağında yüz dane bulunan yedi başak bitiren bir dane gibidir. Allah dilediğine kat kat verir.', 'Bakara', 2, (261,), 'Verdiğin eksilmez, ekilmiş olur.'),
 ('mal', 'Gece gündüz', 'Mallarını gece gündüz, gizli ve açık verenlerin mükâfatı Rableri katındadır. Onlara korku yoktur, onlar üzülmezler de.', 'Bakara', 2, (274,), 'Az da olsa düzenli bir sadakan olsun.'),
 ('mal', 'Darda kalan borçlu', 'Borçlu darlık içindeyse, eli genişleyinceye kadar beklemek gerekir. Bilirseniz, alacağınızı sadaka olarak bağışlamanız sizin için daha hayırlıdır.', 'Bakara', 2, (280,), 'Alacağın olan darda ise süre ver; mümkünse bağışla.'),
 ('mal', 'Saçıp savurma', 'Akrabaya, yoksula ve yolda kalmışa hakkını ver; ama saçıp savurma.', 'İsrâ', 17, (26,), 'Cömertlik ile israf arasındaki çizgiyi koru.'),
 ('mal', 'Dengeli harcamak', 'Onlar harcadıklarında ne israf ederler ne de cimrilik; ikisi arasında orta bir yol tutarlar.', 'Furkān', 25, (67,), 'Bu ay harcadıklarını yaz; nereye gittiğini gör.'),
 ('mal', 'Doğru terazi', 'Ölçtüğünüzde ölçüyü tam yapın, doğru teraziyle tartın. Bu daha hayırlıdır, sonucu da daha güzeldir.', 'İsrâ', 17, (35,), 'İşinde ne söz verdiysen tam ver.'),
 ('namaz', 'Namazları koruyun', 'Namazları ve orta namazı koruyun; Allah’ın huzurunda gönülden bağlılıkla durun.', 'Bakara', 2, (238,), 'Namaz vakitlerini gününe sığdırma; gününü namazlara göre kur.'),
 ('namaz', 'Huşû içinde', 'Müminler gerçekten kurtuluşa ermiştir. Onlar namazlarında huşû içindedirler.', 'Mü’minûn', 23, (1, 2), 'Namaza durmadan önce bir an dur ve kimin huzurunda olduğunu hatırla.'),
 ('namaz', 'İyilikler giderir', 'Gündüzün iki ucunda ve gecenin gündüze yakın saatlerinde namaz kıl. İyilikler kötülükleri giderir. Bu, öğüt alanlara bir hatırlatmadır.', 'Hûd', 11, (114,), 'Kötü bir günü iyi bir namazla kapat.'),
 ('namaz', 'İbrahim’in duası', 'Rabbim! Beni ve soyumdan gelecekleri namazı devamlı kılanlardan eyle. Rabbimiz! Duamı kabul buyur.', 'İbrâhîm', 14, (40,), 'Çocuğun için namazı sadece emretme, dua da et.'),
 ('namaz', 'Cuma çağrısı', 'Ey iman edenler! Cuma günü namaza çağrıldığınızda Allah’ı anmaya koşun, alışverişi bırakın. Bilirseniz bu sizin için daha hayırlıdır.', 'Cum‘a', 62, (9,), 'Cuma saatini haftanın randevusu yap.'),
 ('dua', 'Bana dua edin', 'Rabbiniz buyurdu: “Bana dua edin, duanızı kabul edeyim. Bana kulluk etmeyi büyüklüğüne yediremeyenler aşağılanmış olarak cehenneme girecekler.”', 'Mü’min', 40, (60,), 'Dua, kulluğun kendisidir; elini açmaktan çekinme.'),
 ('dua', 'Yalvararak ve gizlice', 'Rabbinize yalvararak ve gizlice dua edin. O, haddi aşanları sevmez.', 'A‘râf', 7, (55,), 'Yalnızken edilen dua, gösterişten en uzak olandır.'),
 ('dua', 'Kalbimizi eğriltme', 'Rabbimiz! Bizi doğru yola ilettikten sonra kalplerimizi eğriltme. Bize katından rahmet ver. Şüphesiz sen çok bağışta bulunansın.', 'Âl-i İmrân', 3, (8,), 'Hidayet bir kere bulunup bırakılmaz; her gün istenir.'),
 ('dua', 'En güzel isimler', 'En güzel isimler Allah’ındır; O’na o isimlerle dua edin.', 'A‘râf', 7, (180,), 'Derdine uygun ismiyle çağır: yâ Rezzâk, yâ Şâfî, yâ Gafûr.'),
 ('aile', 'Sevgi ve merhamet', 'Kendileriyle huzur bulasınız diye size kendi cinsinizden eşler yaratması ve aranıza sevgi ve merhamet koyması O’nun âyetlerindendir. Bunda düşünen bir topluluk için ibretler vardır.', 'Rûm', 30, (21,), 'Evin huzuru Allah’ın bir âyetidir; onu tartışmayla bozma.'),
 ('aile', 'Göz aydınlığı', 'Onlar “Rabbimiz! Bize gözümüzü aydınlatacak eşler ve çocuklar ver, bizi takvâ sahiplerine önder kıl” derler.', 'Furkān', 25, (74,), 'Ailen için istediğini her namazın ardından bu duayla iste.'),
 ('aile', 'Ana baba hakkı', 'İnsana ana babasına iyi davranmasını tavsiye ettik. Annesi onu güçsüzlük üstüne güçsüzlükle taşıdı; sütten kesilmesi iki yıl içindedir. “Bana ve ana babana şükret; dönüş banadır.”', 'Lokmân', 31, (14,), 'Seni taşıyana yük olma, yükünü al.'),
 ('aile', 'Ailenizi koruyun', 'Ey iman edenler! Kendinizi ve ailenizi, yakıtı insanlar ve taşlar olan ateşten koruyun.', 'Tahrîm', 66, (6,), 'Evde haftada bir akşam birlikte oku, konuş.'),
 ('niyet', 'Yalnız O’na', 'Oysa onlara, dini yalnız Allah’a has kılarak hanîfler olarak O’na kulluk etmeleri, namazı kılmaları ve zekâtı vermeleri emredilmişti. Dosdoğru din budur.', 'Beyyine', 98, (5,), 'İbadetten önce bir an dur, niyetini tazele.'),
 ('niyet', 'Namazım, hayatım', 'De ki: “Namazım, ibadetim, hayatım ve ölümüm hep âlemlerin Rabbi Allah içindir.”', 'En‘âm', 6, (162,), 'Bugünkü işini de bu niyete kat; hepsi ibadet olsun.'),
 ('niyet', 'O’na ulaşan', 'Onların etleri de kanları da Allah’a ulaşmaz; O’na ulaşan sizin takvânızdır.', 'Hac', 22, (37,), 'Amelin şekli kadar içindeki niyet de önemlidir.'),
 ('sabir', 'Sabredenleri müjdele', 'Sizi biraz korku ve açlıkla; mallardan, canlardan ve ürünlerden eksiltmekle elbette deneriz. Sabredenleri müjdele.', 'Bakara', 2, (155,), 'Deneneceğimiz baştan söylendi; müjde de.'),
 ('sabir', 'Güçlükten sonra', 'Allah kimseye verdiğinden fazlasını yüklemez. Allah, bir güçlükten sonra bir kolaylık yaratacaktır.', 'Talâk', 65, (7,), 'Bugünkü darlık son söz değildir.'),
 ('sabir', 'Sayamazsınız', 'Allah’ın nimetini saymaya kalksanız sayamazsınız. Allah çok bağışlayandır, çok merhamet edendir.', 'Nahl', 16, (18,), 'Yatmadan önce bugünün üç güzelliğini say.'),
 ('nefis', 'Nefsini tutan', 'Rabbinin huzurunda durmaktan korkan ve nefsini kötü arzulardan alıkoyan için varılacak yer cennettir.', 'Nâziât', 79, (40, 41), 'Bir isteği ertele; yarın hâlâ istiyor musun, bak.'),
 ('nefis', 'Nefsini arındıran', 'Nefsini arındıran kurtuluşa ermiştir; onu kirletip gömen de ziyana uğramıştır.', 'Şems', 91, (9, 10), 'Bu hafta tek bir kötü huyunu seç, onunla uğraş.'),
 ('nefis', 'Şah damarından yakın', 'İnsanı biz yarattık; nefsinin ona ne fısıldadığını biliriz. Biz ona şah damarından daha yakınız.', 'Kāf', 50, (16,), 'Yalnız olduğunu sandığın anda da yalnız değilsin.'),
 ('nefis', 'Temize çıkarmam', 'Ben nefsimi temize çıkarmam; çünkü nefis, Rabbimin merhamet ettiği hariç, daima kötülüğü emreder.', 'Yûsuf', 12, (53,), 'Kendini savunmadan önce kendine sor.'),
 ('dunya', 'Oyun ve eğlence', 'Bilin ki dünya hayatı bir oyun, bir eğlence, bir süs, aranızda övünme, mal ve evlat çoğaltma yarışıdır… Dünya hayatı aldatıcı bir faydalanmadan başka bir şey değildir.', 'Hadîd', 57, (20,), 'Yarışa değil, varacağın yere bak.'),
 ('dunya', 'Kalıcı olan', 'Mal ve oğullar dünya hayatının süsüdür. Kalıcı olan iyi işler ise Rabbinin katında hem sevap hem ümit bakımından daha hayırlıdır.', 'Kehf', 18, (46,), 'Süsü sev, ama kalıcı olana çalış.'),
 ('dunya', 'Her can tadacak', 'Her can ölümü tadacaktır; sonra bize döndürüleceksiniz.', 'Ankebût', 29, (57,), 'Bugün son günün olsaydı ilk ne yapardın? Onu yap.'),
 ('dunya', 'Dünyadan nasibin', 'Allah’ın sana verdiğiyle ahiret yurdunu ara, dünyadan da nasibini unutma. Allah sana iyilik ettiği gibi sen de iyilik et.', 'Kasas', 28, (77,), 'İki yurdun da hakkını ver: biri yol, biri menzil.'),
 ('dunya', 'Alıkoymasın', 'Ey iman edenler! Mallarınız ve çocuklarınız sizi Allah’ı anmaktan alıkoymasın. Böyle yapanlar ziyana uğrayanların ta kendileridir.', 'Münâfikūn', 63, (9,), 'Seni namazdan alıkoyan şeyin adını koy.'),
 ('ahlak', 'En güzel söz', 'Kullarıma söyle, en güzel sözü söylesinler; çünkü şeytan aralarını bozar.', 'İsrâ', 17, (53,), 'Aynı şeyi söylemenin daha güzel bir yolu hep vardır.'),
 ('ahlak', 'Zan ve gıybet', 'Ey iman edenler! Zannın çoğundan sakının; çünkü zannın bir kısmı günahtır. Birbirinizin gizlisini araştırmayın, birbirinizi arkadan çekiştirmeyin.', 'Hucurât', 49, (12,), 'Yanında olmayan birinden söz açılınca onu sen savun.'),
 ('ahlak', 'Haberi araştırın', 'Ey iman edenler! Yoldan çıkmış biri size bir haber getirirse doğruluğunu araştırın; yoksa bilmeden bir topluluğa kötülük eder, sonra yaptığınıza pişman olursunuz.', 'Hucurât', 49, (6,), 'Paylaşmadan önce doğru mu diye bak.'),
 ('ahlak', 'Selamın daha güzeli', 'Size bir selam verildiğinde ondan daha güzeliyle yahut aynısıyla karşılık verin.', 'Nisâ', 4, (86,), 'İyiliğe hep bir fazlasıyla cevap ver.'),
 ('ahlak', 'Sözünde durmak', 'Verdiğiniz sözü yerine getirin; çünkü söz sorumluluktur.', 'İsrâ', 17, (34,), 'Tutamayacağın sözü verme; verdiğini tut.'),
 ('ahlak', 'Emanet ve adalet', 'Allah size emanetleri ehline vermenizi ve insanlar arasında hükmettiğinizde adaletle hükmetmenizi emreder.', 'Nisâ', 4, (58,), 'Sana emanet edilen iş, sır ve eşya da emanettir.'),
]
def duz(s):
    s = re.sub('[\u064b-\u065f\u0670\u0640]', '', s)
    for a, b in (('أ', 'ا'), ('إ', 'ا'), ('آ', 'ا'), ('ى', 'ي'), ('ة', 'ه'), ('ؤ', 'و'), ('ئ', 'ي')): s = s.replace(a, b)
    return re.sub(' +', ' ', s)
def ayet(s, L):
    q = {x['n']: x['t'] for x in json.loads(open(f'data/q/quran-simple/{s}.json', encoding='utf-8-sig').read())['a']}
    return ' '.join(' '.join(q[n].replace('\ufeff', '').split(' ')[4:]) if n == 1 and s not in (1, 9) else q[n].replace('\ufeff', '') for n in L).strip()
if __name__ == '__main__':
    D = json.load(open(P, encoding='utf8')); M = {}; ek = []; yok = []
    for ko, b, n, k, s, (kt, ib) in H:
        if kt not in M: M[kt] = [(x[0], duz(x[1])) for x in json.load(open(f'data/hadis/ara/{kt}.json', encoding='utf8'))]
        r = [i for i, t in M[kt] if duz(ib) in t]
        if not r: yok.append((k, ib)); continue
        ek.append({'b': b, 'n': n, 'k': k, 's': s, 't': 'h', 'ko': ko, '_': (kt, r[:4])})
    for ko, b, n, ad, su, L, s in A:
        ek.append({'b': b, 'n': n, 'k': f'{ad}, {su}/{"-".join(map(str, L))}', 's': s, 't': 'h', 'ko': ko, 'ar': ayet(su, L)})
    var = {(x['k'], x['b']) for x in D['n']}; mt = {x['n'] for x in D['n']}; ks = {x['k'].split(';')[0]: x['n'] for x in D['n']}
    print('bulunamadı:', yok)
    for e in ek:
        if e['k'].split(';')[0] in ks: print('AYNI KAYNAK', e['k'], '|', e['n'][:70], '||', ks[e['k'].split(';')[0]][:70])
    import sys
    if '--yaz' in sys.argv:
        ek = [{a: v for a, v in e.items() if a != '_'} for e in ek if (e['k'], e['b']) not in var and e['n'] not in mt]
        D['n'] += ek; json.dump(D, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=0)
        print('eklendi:', len(ek), '→ toplam', len(D['n']))
    else:
        K = {x['k']: x['b'] for x in json.load(open('data/hadis/kutub.json', encoding='utf8'))}
        for e in ek:
            if '_' in e:
                kt, r = e['_']; print(e['k'], '→', [(i, next((b[1] for b in K[kt] if b[2] <= i <= b[3] and b[3]-b[2] < 900), '?')) for i in r])
