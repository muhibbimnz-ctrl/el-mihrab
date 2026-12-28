import re
R='''
286|2|g: Görülmeyen mal satın alınabilir mi? Dün görülen mal bugün görülmeden alınsa, yahut malın yalnız bir kısmı görülse yeter mi?
321|2|g: Buğday, kilosu belli bir fiyata satın alındı. Çuvalı tartmadan götürmek teslim almak mıdır?
373|2|g: Bir kişinin aynı alacaklıya iki borcu vardır, biri rehinlidir. Bin lira ödediğinde bu hangi borca sayılır?
382|2|g: Buzdolabı veresiye satıldı, alıcı iflas etti, buzdolabı evinde duruyor. Satıcı öteki alacaklılarla sıraya mı girer, yoksa malını geri mi alır?
385|2|g: Kumaş satıcıdan, boya müflisten yahut başka bir satıcıdandır. Kumaş boyandıktan sonra iflas ilan edilmiştir. Bu mesele hesapla çözülür.
387|2|g: Çocuk bulûğa erince malı hemen eline verilir mi? Önce rüştüne bakılır: Dini ve malı düzgün müdür?
394|2|g: On bin lira alacağı olan kişi “5 bin ver, kapansın” veya “şimdi verirsen 8 binle yetinirim” diyor. İkisi aynı hükümde midir?
397|2|g: Bir ev sahibi sokağa doğru balkon çıkarıyor, kapısının önüne bir basamak yapıyor. Sokak kimsenin mülkü değilse ona kim engel olabilir?
398|2|g: Çıkmaz sokakta on ev vardır. Sokağın kendisi kimindir? Kapısını sokağın dibine doğru taşımak veya arka duvarından bu sokağa kapı açmak isteyen kimden izin alır?
399|2|g: Çatısının kirişini komşunun duvarına koymak isteyen kişi, komşu razı olmazsa bunu yapabilir mi? Bu bir hak mıdır, yoksa izne mi bağlıdır?
400|2|g: Duvarının üstüne yapı yapılmasına izin veren kişinin yapının ölçüsünü de söylemesi gerekir. Duvar ortaksa ortaklardan biri ona izinsiz çivi çakabilir mi?
401|2|g: Ortak duvar yıkıldı; ortaklardan biri yaptırmak istiyor, öteki istemiyor. İsteyen ötekini zorlayabilir mi, kendisi yaparsa duvar kimin olur?
402|33|al: Tartışılan duvarın tuğlaları, iki komşudan birinin duvarına örülürken geçirilmiş. | Duvar onun elinde sayılır, yeminiyle ona verilir.
403|2|g: Bir kişi Ahmet’e 1000 lira borçludur, Mehmet’ten de 1000 lira alacaklıdır. Ahmet’e “paranı Mehmet’ten al” dediğinde ne değişir, kimin razı olması gerekir?
403|51|al: Alacaklısını, kendisine borcu olmayan kardeşine havale etti, kardeşi kabul etti. | Esah olana göre havale değildir; kardeşi öderse borcu bağış olarak ödemiş olur.
404|2|g: Borçlu, alacaklısını kendi borçlusuna havale etti. Ertesi hafta o kişi iflas etti. Alacaklı, havale edene dönebilir mi?
404|37|al: Alacaklı havaleyi aldıktan bir ay sonra ödeyecek olan iflas etti. | Havale edene dönemez.
404|38|al: Alacaklı “o ödemezse sen ödersin” şartıyla havale aldı. | Bu şartla havale sahih değildir.
404|39|al: Alıcı buzdolabının bedeli için satıcıyı kendi borçlusuna havale etti; dolap kusurlu çıktı ve geri verildi. | Havale azhar kavle göre bâtıl olur.
404|40|al: Dükkân sahibi alacaklısını müşterisine havale etmişti, müşteri malı kusur yüzünden geri verdi. | Müşteri alacaklıya öder, sonra dükkân sahibinden alır.
405|43|al: Borçlu “parayı benim için al demiştim” diyor, alacaklı “havale etmiştin, benim oldu” diyor. | Borçlunun sözü yeminle kabul edilir.
405|44|al: Alacaklı parayı teslim aldı, kusuru olmadan çalındı; borçlu da vekâlet olduğuna yemin etti. | Alacaklı parayı ödemez.
406|2|g: Kefil, başkasının borcunu kendi zimmetine de ekleyen kişidir. Böyle bir sözü kimler verebilir?
406|50|al: On yaşındaki çocuk, harçlığından ödeyeceğini söyleyip arkadaşına kefil oldu. | Sahih değildir; çocukta rüşt yoktur, harçlığından da istenemez.
407|2|g: Kefil alacaklıyı hiç görmemiştir, borçlunun da kefâletten haberi yoktur. Bu iki eksikten hangisi kefâleti bozar?
407|38|al: Komşusunun borcu için bir esnafa kefil oldu; esnafı yıllardır görüyor, soyadını bilmiyor. | Sahihtir. Aranan gözle tanımaktır.
407|39|al: Yurt dışındaki, hiç görmediği bir alacaklıya karşı kefil oldu. | Esah veche göre sahih değildir. Alacaklının vekilini tanıyorsa üç şârih ayrılır.
407|40|al: Ölen dayısının borcunu, bıraktığı mal yetmediği hâlde üstlendi. | İttifakla sahihtir.
407|41|al: Kardeşinin borcuna, ona haber vermeden kefil oldu. | Kefâlet geçerlidir. Ama izin bulunmadığı için ödediğini kardeşinden isteyemez.
408|2|g: “Oğlum ne alırsa ben öderim” diyen baba kefil olmuş mudur? Satılan malın başkasının çıkmasına karşı kefil olunabilir mi?
408|41|al: İkinci el telefon satıldı, parası ödendi. Satıcının arkadaşı “çalıntı çıkarsa bedelini ben öderim” dedi. | Mezhebe göre sahihtir. Telefon çalıntı çıkarsa alıcı bedeli ondan da isteyebilir.
408|42|al: Aynı kefil yalnız “bedelin derekini üstlendim” demişti, telefon kusurlu çıktı. | Kusur bu sözün içine girmez; ayrıca söylenmesi gerekirdi.
409|2|g: Seçme süresi dolmamış bir satışın bedeline kefil olunabilir mi? “Borcu ne kadarsa kefilim” demek yeter mi?
409|48|al: Miktarı yazılmamış bir senet “sonra doldurulur” denilerek kefil olarak imzalandı. | Kefil o sırada borcu bilmiyorsa cedîd kavle göre kefâlet sahih değildir.
410|2|g: Alacaklı, miktarını bilmediği bir borç için “ne alacağım varsa düştü” derse borç kalkar mı?
410|46|al: Hacca giden kişi arkadaşına “sende ne hakkım varsa düştü” dedi; alacağının miktarını bilmiyor. | Cedîd kavle göre borç düşmez. Borcun aşmayacağını bildiği bir sayıyı söyleyerek ibrâ eder.
410|47|al: Matkabını ödünç veren kişi, matkap ötekinin elindeyken “seni ondan ibrâ ettim” dedi. | Mal ibrâ edilmez. Vermek istiyorsa bağışlar.
410|48|al: Birine “hakkında kötü konuştum, bağışla” dedi, ne konuştuğunu söylemedi. | Nevevî’nin el-Ezkâr’daki sözüne göre yetmez, Ezraî yettiğini daha doğru bulur.
410|49|al: Alacaklı ibrâ etti, borçlu “istemiyorum, ödeyeceğim” dedi. | Borç düşmüştür; reddetmesi ibrâyı bozmaz.
411|2|g: “Mahkemeye gelmezse ben getiririm” diyen kişi borca değil, borçlunun kendisine kefil olmuştur. Bu söz bağlar mı, kimler için verilebilir?
411|48|al: Arkadaşını borç davasının duruşmasına getirmeye kefil oldu, borcun miktarını bilmiyor. | Sahihtir. Miktarı bilmek gerekmez.
412|2|g: Kefil, kefil olduğu kişiyi alacaklının yanına götürdü ama bir zorba araya girdi. Üzerine düşeni yapmış olur mu? Kişi başka şehre gitmişse ne gerekir?
413|2|g: Getirilmesine kefil olunan borçlu öldü. Alacaklı kefilden borcu isteyebilir mi? Kefil baştan “getiremezsem ben öderim” demişse ne olur?
413|46|al: Komşusunu, onun haberi olmadan getirmeye kefil oldu; komşu gelmiyor. | Kefâlet esah veche göre sahih değildir, komşu gelmeye zorlanmaz.
414|45|al: Alacaklıya “sen rahat ol, ödeyeceğim” dedi. | Bu bir vaattir. Yanında üstlenmeyi gösteren bir hâl ve niyet yoksa bağlamaz.
414|46|al: “Yarın istifa ederse kefil olurum” dedi, ertesi gün o kişi istifa etti. | Kefâlet esah veche göre kurulmamıştır; şarta bağlanmıştır.
414|47|al: Kardeşinin peşin borcuna “üç ay sonra ödemek üzere” kefil oldu, alacaklı hemen istedi. | Üç ay dolmadan kefilden istenmez, asıl borçludan ise şimdi istenebilir.
414|48|al: Altı ay vadeli borcu “hemen ödemek üzere” üstlendi. | Kefâlet sahihtir, ama esah veche göre hemen ödemek zorunda değildir.
415|2|g: Alacaklı kefilden mi ister, asıl borçludan mı? Birini ibrâ ettiğinde ötekinin borcu ne olur?
415|42|al: Alacaklı, borçludan hiç istemeden doğrudan kefile geldi. | Bu hakkı vardır. Önce borçluya gitmek zorunda değildir.
415|43|al: Alacaklı kefile “kefilliğini kaldırdım” dedi. Borçlu “o zaman ben de kurtuldum” diyor. | Kurtulmamıştır; yalnız güvence kalkmıştır.
415|45|al: Borçlu vadeden altı ay önce öldü, terikesinde para var; kefil onun izniyle kefil olmuştu. | Kefil alacaklıdan, alacağını terikeden almasını veya kendisini ibrâ etmesini isteyebilir.
416|2|g: Kefil on bin lira ödedi. Bunu asıl borçludan isteyebilir mi? Borcu daha az bir şeyle kapattıysa ne kadar ister?
416|44|al: Borçlu “bana kefil ol” dedi, ödemeden söz etmedi. Kefil ödedi. | Esah veche göre ödediğini borçludan alır.
416|45|al: Kuzeninin borcuna haberi olmadan kefil oldu ve ödedi. | Geri alamaz, bağışta bulunmuş olur.
416|46|al: On bin liralık borcu, alacaklıya altı bin liralık bir bisiklet vererek sulhla kapattı. | Altı bin ister; borçlunun borcu tamamen kalkmıştır.
416|47|al: Alacaklı henüz istemeden kefil borçluya “hemen öde, beni bu yükten kurtar” dedi. | Esah veche göre bunu henüz isteyemez.
417|2|g: Kardeşinin borcunu ona sormadan ödeyen kişi sonra parayı isteyebilir mi? Kefil ödedi, alacaklı “almadım” diyor: Kefil parasını kimden alır?
417|49|al: Kiracı komşusunun kirasını ona haber vermeden ödedi. | Geri isteyemez. İzin alsaydı isteyebilirdi.
417|50|al: Borçlu, arkadaşına “şu borcumu öde” yazdı; geri vereceğini yazmadı. | Esah veche göre arkadaşı ödediğini ister.
417|51|al: Kefil alacaklıya şahitsiz ödedi. Alacaklı “almadım” diyor, borçlu ödemede bulunmamıştı. | Kefil borçludan geri alamaz; borç yine istenebilir.
417|52|al: Kefil aynı ödemeyi borçlunun gözü önünde yaptı. | Mezhebe göre borçludan geri alır.
418|2|g: İki usta, bundan sonraki kazançlarını yarı yarıya paylaşmak üzere anlaştı. Ortada para yoktur, yalnız emekleri vardır. Bu geçerli bir ortaklık mıdır?
419|2|g: İki kişi paralarını birleştirip “ortak olduk” dedi. Bu söz, birinin ötekinin parasıyla mal almasına yeter mi?
420|2|g: Birinin yüz bin lirası, ötekinin dükkânında kumaşları vardır. Bu ikisinin sermayesi nasıl tek bir ortak mal olur?
421|2|g: Ortaklardan biri malı veresiye sattı, birazını da başka şehre götürdü. Ortağına sormadan bunları yapabilir miydi? Ortaklığı bitirmek için ikisinin de razı olması gerekir mi?
422|2|g: Ortaklardan biri seksen bin, öteki yirmi bin koydu. Yirmi bin koyan, işi kendisi gördüğü için kârın yarısını istiyor. İkisi anlaşsa bile böyle bir şart geçerli olur mu?
'''
D='minhactalib-unite/%s.txt'
for l in R.strip().split('\n'):
    u,n,t=l.split('|',2);n=int(n);L=open(D%u).read().split('\n')
    k=t.split(':')[0]
    if not L[n-1].startswith(k+':'):print('YER',u,n,L[n-1][:60]);continue
    L[n-1]=t;open(D%u,'w').write('\n'.join(L))
def deg(u,a,b):
    p=D%u;s=open(p).read()
    if s.count(a)!=1:print('DEG',u,a[:50],s.count(a));return
    open(p,'w').write(s.replace(a,b))
deg(410,'“Bin liraya kadar olandan ibrâ ettim” gibi borçtan','gibi borçtan') if 0 else None
deg(419,'mudârebeden evlâ olarak câizdir; mudârebede','mudârebeden daha açık olarak câizdir; mudârebede')
deg(419,'Fâiz gibi şeylerden sakınmayan','Ribâdan sakınmayan')
al421='''al: Ortak izinsiz altı ay vadeli mal sattı. | Satış yalnız kendi payında geçerlidir, ortağının payında geçersizdir.
al: Ortak malı izinsiz fuara götürdü, dönüşte mal yolda yandı. | Ortağının payını öder. Fuarda sattıkları ise geçerlidir.
al: Tartışmada ortağına “benim payımda tasarruf etme” dedi. | Karşıdakinin yetkisi kalktı. Söyleyenin yetkisi, öteki de onu azledinceye kadar sürer.
al: Ortaklardan biri öldü, geride borcu ve iki yetişkin oğlu var; oğulları ortaklığı sürdürmek istiyor. | Borç ödenmeden yenileyemezler. Ödendikten sonra kalan ortakla yeniden akit yaparlar.'''.split('\n')
p=D%421;L=open(p).read().split('\n');i=[k for k,x in enumerate(L) if x.startswith('al:')];L[i[0]:i[-1]+1]=al421;open(p,'w').write('\n'.join(L))
deg(422,'al: Ortağın kârlı çıkan','al: Ortak, kârlı çıkan')
deg(422,'al: Ortağın “paylaştık, bu mal benim payımdı” diyor, sen paylaşmadığınızı söylüyorsun. | Senin sözün yeminle kabul edilir;','al: Ortaklardan biri “paylaştık, bu mal benim payımdı” diyor, öteki paylaşmadıklarını söylüyor. | Paylaşmayı inkâr edenin sözü yeminle kabul edilir;')
