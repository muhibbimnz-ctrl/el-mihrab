# Kavramlar ve tarih — kaynak metin. Çalıştır: python3 tools/kk/kavram_veri.py  → data/kk/kavram.json
# Alanlar: id, kat, ad, ar, kisa, tarih[paragraflar], lem[sözlük şekilleri: geçişleri sayılır], ana[başlıca yerler], ayet[ek âyetler, aralık olabilir], ilgili[id]
KAT = [
 ('peygamber', 'Peygamberler'), ('kisi', 'Kur’an’da anılan kişiler'), ('kavim', 'Kavimler ve topluluklar'),
 ('yer', 'Yerler'), ('olay', 'Olaylar'), ('gayb', 'Melekler ve gaybî varlıklar'), ('kitap', 'Kitaplar'),
 ('ahiret', 'Âhiret'), ('ibadet', 'İbadetler ve mübarek vakitler')]
K = []
def k(id, kat, ad, ar, kisa, tarih, lem=(), ana=(), ayet=(), ilgili=(), diger=''):
    K.append(dict(id=id, kat=kat, ad=ad, ar=ar, kisa=kisa, tarih=list(tarih), lem=list(lem), ana=list(ana), ayet=list(ayet), ilgili=list(ilgili), diger=diger))

# ---------------- PEYGAMBERLER ----------------
k('adem','peygamber','Hz. Âdem','آدَم','İlk insan ve ilk peygamber',[
 'Allah Âdem’i topraktan yaratıp ona ruhundan üfledi, bütün isimleri öğretti ve onu yeryüzünde halife kıldı. Meleklere ona secde etmeleri emredildi; hepsi secde etti, yalnız İblis büyüklenip kaçındı.',
 'Âdem ile eşi cennete yerleştirildi, yalnız bir ağaca yaklaşmamaları istendi. Şeytanın vesvesesine kapılıp o ağaçtan yediler; ardından pişman olup tövbe ettiler, Allah tövbelerini kabul etti ve onları yeryüzüne indirdi. Kur’an bu kıssayla insanın değerini, şeytanın düşmanlığını ve tövbenin kapısının açık olduğunu anlatır.'],
 lem=['آدَم'], ana=['2:30-39','7:11-25','20:115-123','38:71-85'], ilgili=['iblis','melek','cennet'])
k('idris','peygamber','Hz. İdrîs','إِدْرِيس','Sıddîk bir peygamber',[
 'Kur’an İdrîs’i “sıddîk bir peygamber” diye anar ve onun “yüce bir mekâna” yükseltildiğini bildirir. Sabredenler arasında İsmâil ve Zülkifl ile birlikte sayılır.',
 'İslâm âlimlerinin çoğu onu Âdem ile Nûh arasında yaşamış bir peygamber olarak kabul eder; yazıyı ve dikişi ilk kullananın o olduğu rivayet edilir.'],
 lem=['إِدْرِيس'], ana=['19:56-57','21:85-86'])
k('nuh','peygamber','Hz. Nûh','نُوح','Kavmini 950 yıl tevhide çağıran peygamber',[
 'Nûh, putlara (Vedd, Suvâ‘, Yeğûs, Ye‘ûk, Nesr) tapan kavmini dokuz yüz elli yıl boyunca gece gündüz, gizli ve açık Allah’a çağırdı. Kavminin ileri gelenleri ona inanan yoksulları küçümsedi, kendisiyle alay etti; pek azı iman etti.',
 'Allah’ın emriyle bir gemi yaptı. Tufan geldiğinde iman edenler ve her canlıdan birer çift gemiye bindi; inanmayan oğlu dahil diğerleri boğuldu. Gemi Cûdî dağına oturdu. Kur’an’da 71. sûre onun adını taşır; ülü’l-azm peygamberlerdendir.'],
 lem=['نُوح'], ana=['7:59-64','11:25-49','23:23-30','26:105-122','54:9-17','71:1-28'], ilgili=['tufan','cudi','vedd'])
k('hud','peygamber','Hz. Hûd','هُود','Âd kavmine gönderilen peygamber',[
 'Hûd, güçlü yapılarıyla övünen ve yüksek tepelere anıtlar diken Âd kavmine gönderildi. Onları putperestlikten, zorbalıktan vazgeçmeye ve kendilerine verilen nimetlere şükre çağırdı.',
 'Kavmi “Bizden daha güçlü kim var?” diyerek onu yalanladı. Allah onları yedi gece sekiz gün süren dondurucu, uğultulu bir rüzgârla helâk etti; Hûd ve iman edenler kurtuldu. 11. sûre onun adını taşır.'],
 lem=['هُود'], ana=['7:65-72','11:50-60','26:123-140','46:21-26'], ilgili=['ad','irem','ahkaf'])
k('salih','peygamber','Hz. Sâlih','صالِح','Semûd kavmine gönderilen peygamber',[
 'Sâlih, dağları oyarak evler yapan Semûd kavmine gönderildi. Kavmi bir mûcize isteyince Allah onlara bir dişi deve (Nâkatullah) gönderdi; suyu deve ile aralarında gün aşırı paylaşmaları ve ona dokunmamaları emredildi.',
 'Kavmin azgınları deveyi kestiler. Üç gün sonra korkunç bir ses ve sarsıntı ile helâk oldular; Sâlih ve iman edenler kurtarıldı. Kalıntıları Hicr bölgesinde (Medâin-i Sâlih) bulunur.'],
 lem=[], ana=['7:73-79','11:61-68','26:141-159','27:45-53','91:11-15'], ayet=['7:73','7:75','7:77','11:61','11:62','11:66','11:89','26:142','27:45'], ilgili=['semud','hicr'])
k('ibrahim','peygamber','Hz. İbrâhîm','إِبْراهِيم','Halîlullah, tevhidin önderi',[
 'İbrâhîm putperest bir toplumda yetişti; babası Âzer put yapıyordu. Yıldızlara, aya ve güneşe bakarak kavmine batan şeylerin ilâh olamayacağını gösterdi; putları kırdı. Kavmi onu ateşe attı, Allah ateşe “İbrâhîm’e serin ve selâmet ol” buyurdu.',
 'Hicret ederek Filistin’e, oradan Mekke’ye gitti; eşi Hâcer ile oğlu İsmâil’i orada bıraktı. Rüyasında oğlunu kurban etmekle denendi, yerine büyük bir kurbanlık verildi. Oğlu İsmâil ile Kâbe’nin temellerini yükseltti. Kur’an onu “hanîf”, “Allah’ın dostu” ve bütün insanlara imam olarak anar; Hz. Muhammed’e “İbrâhîm’in milletine uy” denilmiştir.'],
 lem=['إِبْراهِيم'], ana=['2:124-141','2:258-260','6:74-83','14:35-41','19:41-50','21:51-73','37:83-113'], ilgili=['ismail','ishak','azer','kabe','ibrahim-ates','kurban'])
k('lut','peygamber','Hz. Lût','لُوط','İbrâhîm’in yeğeni; Sodom halkına gönderildi',[
 'Lût, İbrâhîm’e iman edip onunla hicret etti ve Sodom ile çevresindeki şehirlere peygamber olarak gönderildi. Kavmi daha önce hiçbir toplumun yapmadığı bir hayâsızlığı (eşcinsel ilişkiyi) açıkça işliyor, yol kesiyordu.',
 'Uyarılara kulak asmadılar; misafir olarak gelen melekleri de taciz etmek istediler. Melekler Lût’a ailesini alıp geceleyin çıkmasını söyledi; karısı geride kalanlardan oldu. Şehirleri altüst edildi ve üzerlerine pişmiş çamurdan taşlar yağdırıldı.'],
 lem=['لُوط'], ana=['7:80-84','11:77-83','15:57-77','26:160-175','29:28-35'], ilgili=['ibrahim'])
k('ismail','peygamber','Hz. İsmâil','إِسْماعِيل','İbrâhîm’in oğlu, sözüne sadık peygamber',[
 'İsmâil, İbrâhîm’in Hâcer’den olan oğludur. Küçükken annesiyle Mekke vadisine bırakıldı; Zemzem onların susuzluğu üzerine çıktı. Babasının rüyasını öğrenince “Babacığım, emrolunduğun şeyi yap; inşallah beni sabredenlerden bulacaksın” dedi.',
 'Babasıyla birlikte Kâbe’nin temellerini yükseltti ve “Rabbimiz, bizden kabul et” diye dua etti. Kur’an onu “sözüne sadık bir resul ve nebi” diye över; Arapların ve Hz. Muhammed’in soyu ondan gelir.'],
 lem=['إِسْماعِيل'], ana=['2:125-129','19:54-55','37:101-107'], ilgili=['ibrahim','kabe','kurban'])
k('ishak','peygamber','Hz. İshak','إِسْحاق','İbrâhîm’in Sâre’den olan oğlu',[
 'Melekler İbrâhîm’e ve yaşlı eşi Sâre’ye İshak’ı ve ondan sonra Yakup’u müjdelediler; Sâre şaşırıp güldü. İshak sâlih bir peygamber oldu.',
 'İsrâiloğullarının soyu İshak’ın oğlu Yakup’a (İsrâil) dayanır. Kur’an İbrâhîm, İshak ve Yakup’u “güçlü ve basiret sahibi” kullar diye anar.'],
 lem=['إِسْحاق'], ana=['11:69-73','37:112-113','38:45-47'], ilgili=['ibrahim','yakup'])
k('yakup','peygamber','Hz. Yakup','يَعْقُوب','İsrâil; on iki oğlun babası',[
 'Yakup, İshak’ın oğludur; diğer adı İsrâil’dir ve İsrâiloğulları ondan gelir. Ölüm döşeğinde oğullarına “Benden sonra kime kulluk edeceksiniz?” diye sordu; onlar da atalarının ilâhı olan tek Allah’a kulluk edeceklerini söylediler.',
 'Oğlu Yûsuf’un kaybolması üzerine “güzel bir sabır” gösterdi, üzüntüden gözlerine ak düştü; ama Allah’tan ümidini hiç kesmedi. Sonunda Yûsuf’un gömleği yüzüne konunca gözleri açıldı ve ailesiyle Mısır’da kavuştu.'],
 lem=['يَعْقُوب'], ana=['2:132-133','12:4-18','12:83-100'], ilgili=['yusuf','israilogullari','ishak'])
k('yusuf','peygamber','Hz. Yûsuf','يُوسُف','Kıssası “en güzel kıssa” olan peygamber',[
 'Yûsuf’u kıskanan kardeşleri onu kuyuya attılar; bir kervan onu bulup Mısır’da Azîz’e sattı. Azîz’in karısının ayartmasına direnince iftiraya uğrayıp yıllarca zindanda kaldı; orada rüya yorumuyla tanındı.',
 'Hükümdarın yedi semiz ve yedi zayıf inek rüyasını yorumlayınca hazinelerin başına getirildi. Kıtlık yıllarında erzak almak için gelen kardeşleriyle karşılaştı, onları affetti ve ailesini Mısır’a getirdi. Kur’an bu kıssayı tek sûrede bütün olarak anlatır ve “kıssaların en güzeli” diye niteler.'],
 lem=['يُوسُف'], ana=['12:1-111'], ilgili=['yakup','misir'])
k('eyyub','peygamber','Hz. Eyyûb','أَيُّوب','Sabrın sembolü olan peygamber',[
 'Eyyûb malı, çocukları ve sağlığıyla ağır bir imtihana uğradı. Bütün bu sıkıntılara rağmen Rabbine yalnızca “Bana dert dokundu; sen merhametlilerin en merhametlisisin” diye yalvardı.',
 'Allah duasını kabul etti; ayağıyla yere vurmasını emretti, çıkan suyla yıkandı ve şifa buldu. Ailesi ve bir misli daha kendisine verildi. Kur’an onun için “Biz onu sabırlı bulduk; ne güzel kuldu, Allah’a çok yönelirdi” buyurur.'],
 lem=['أَيُّوب'], ana=['21:83-84','38:41-44'])
k('suayb','peygamber','Hz. Şuayb','شُعَيْب','Medyen ve Eyke halkına gönderilen peygamber',[
 'Şuayb, ölçü ve tartıda hile yapan, insanların mallarını eksik veren Medyen halkına gönderildi. Onları tevhide, adaletli ticarete ve yeryüzünde bozgunculuk yapmamaya çağırdı.',
 'Kavminin ileri gelenleri onu ve inananları şehirden çıkarmakla tehdit etti. Sonunda bir sarsıntı ve “gölgelik günü” azabıyla helâk oldular. Mûsâ’nın Mısır’dan kaçıp sığındığı ve kızıyla evlendiği yaşlı adamın Şuayb olduğu yaygın bir görüştür.'],
 lem=['شُعَيْب'], ana=['7:85-93','11:84-95','26:176-191','29:36-37'], ilgili=['medyen','eyke'])
k('musa','peygamber','Hz. Mûsâ','مُوسَى','Kelîmullah; adı Kur’an’da en çok geçen peygamber',[
 'Firavun’un İsrâiloğullarının erkek çocuklarını öldürdüğü dönemde doğdu; annesi onu Allah’ın ilhamıyla sandığa koyup Nil’e bıraktı, Firavun’un sarayında büyüdü. Bir Mısırlının ölümüne sebep olunca Medyen’e kaçtı, orada evlendi. Dönüşte Tûr’da Allah onunla konuştu ve onu peygamber yaptı.',
 'Kardeşi Hârûn ile Firavun’a gitti; asa ve beyaz el mûcizelerini gösterdi, sihirbazlar iman etti. Dokuz âyet (mûcize) ve belâya rağmen Firavun inanmadı. Allah İsrâiloğullarını denizi yararak kurtardı, Firavun ve ordusu boğuldu. Tûr’da Tevrat levhalarını aldı; kavminin buzağıya tapması, Sîna çölünde kırk yıl dolaşmaları ve Hızır ile yolculuğu da Kur’an’da anlatılır.'],
 lem=['مُوسَى'], ana=['2:49-74','7:103-162','18:60-82','20:9-98','26:10-68','28:3-46'], ilgili=['harun','firavun','israilogullari','tevrat','deniz','buzagi','tur','hizir-yolculuk'])
k('harun','peygamber','Hz. Hârûn','هارُون','Mûsâ’nın kardeşi ve yardımcısı',[
 'Mûsâ, Allah’tan dili kendisinden daha fasih olan kardeşi Hârûn’u yardımcı (vezir) olarak istedi; duası kabul edildi ve Hârûn da peygamber oldu.',
 'Mûsâ Tûr’a gittiğinde kavmin başında Hârûn kaldı. Sâmirî’nin yaptığı buzağıya tapanları uyardı, ama kavim onu dinlemedi. Dönen Mûsâ’ya “Ey annemin oğlu, kavim beni zayıf gördü, neredeyse beni öldüreceklerdi” dedi.'],
 lem=['هارُون'], ana=['7:142','7:150-151','20:29-36','20:90-94'], ilgili=['musa','buzagi'])
k('zulkifl','peygamber','Hz. Zülkifl','ذُو الْكِفْل','Sabredenlerden ve hayırlılardan',[
 'Zülkifl Kur’an’da iki yerde, İsmâil ve İdrîs ile birlikte “sabredenler” ve “hayırlılar” arasında anılır.',
 'Hakkında Kur’an’da başka ayrıntı yoktur; âlimlerin çoğu onu peygamber sayar, bir kısmı ise sâlih bir kul olduğunu söyler.'],
 ana=['21:85-86','38:48'], ayet=['21:85','38:48'])
k('davud','peygamber','Hz. Dâvûd','داوُد','Zebur verilen hükümdar peygamber',[
 'Dâvûd, Tâlût’un ordusunda genç bir askerken zorba Câlût’u öldürdü; Allah ona hükümdarlık ve hikmet verdi. Dağlar ve kuşlar onunla birlikte Allah’ı tesbih ederdi; demir onun elinde yumuşatıldı ve zırh yapmayı öğrendi.',
 'Ona Zebur verildi. Kendisine gelen iki davacının kıssası ile adaletle hükmetmesi öğütlendi; hatasını anlayınca hemen secdeye kapanıp tövbe etti. Kur’an onu “Allah’a çok yönelen” bir kul olarak anar.'],
 lem=['داوُد'], ana=['2:251','21:78-80','34:10-11','38:17-26'], ilgili=['suleyman','talut','zebur'])
k('suleyman','peygamber','Hz. Süleyman','سُلَيْمان','Kuş dilini bilen, cinlere hükmeden peygamber',[
 'Süleyman, Dâvûd’un oğludur. Allah ona kimseye verilmemiş bir mülk verdi: rüzgâr emrine verildi, cinler onun için çalıştı, kuşların ve karıncaların dilini anladı.',
 'Hüdhüd’ün getirdiği haberle Sebe’ melikesine mektup gönderdi; melike sarayına gelince iman etti. Asasına dayanmış hâlde vefat etti; cinler bunu ancak bir kurt asayı yiyip o yere düşünce anladılar. Kur’an onun bütün bu güce rağmen hep “Bu Rabbimin lütfundandır” diyerek şükrettiğini anlatır.'],
 lem=['سُلَيْمان'], ana=['21:78-82','27:15-44','34:12-14','38:30-40'], ilgili=['davud','sebe','cin'])
k('ilyas','peygamber','Hz. İlyâs','إِلْياس','Ba‘l putuna tapanlara gönderilen peygamber',[
 'İlyâs, Ba‘l adlı puta tapan kavmine gönderildi ve onlara “Yaratanların en güzelini bırakıp Ba‘l’e mi yalvarıyorsunuz?” dedi.',
 'Kavmi onu yalanladı; ihlâslı kullar dışında hepsi azaba hazır edilecektir. Kur’an ona “İlyâsîn’e selâm olsun” diye selâm verir.'],
 lem=['إِلْياس'], ana=['6:85','37:123-132'])
k('elyesa','peygamber','Hz. Elyesa‘','الْيَسَع','Seçkin ve hayırlı kullardan',[
 'Elyesa‘ Kur’an’da iki yerde İsmâil, Yûnus, Lût ve Zülkifl ile birlikte, Allah’ın âlemlere üstün kıldığı hayırlı kullar arasında anılır.',
 'İsrâiloğulları peygamberlerinden olup İlyâs’ın ardından görev yaptığı rivayet edilir.'],
 lem=['الْيَسَع'], ana=['6:86','38:48'])
k('yunus','peygamber','Hz. Yûnus','يُونُس','Zünnûn; balığın karnındaki peygamber',[
 'Yûnus, Ninova halkına gönderildi. Kavmi inanmayınca öfkeyle oradan ayrılıp bir gemiye bindi; atılan kura ona çıktı, denize atıldı ve bir balık onu yuttu.',
 'Karanlıklar içinde “Senden başka ilâh yoktur; seni tenzih ederim, ben zalimlerden oldum” diye dua etti; Allah onu kurtardı ve sahile çıkardı. Kavmi ise azap gelmeden iman etti ve kurtuldu; Kur’an onları iman edip azaptan kurtulan tek kavim olarak anar. 10. sûre onun adını taşır.'],
 lem=['يُونُس'], ana=['10:98','21:87-88','37:139-148','68:48-50'])
k('zekeriyya','peygamber','Hz. Zekeriyyâ','زَكَرِيّا','Meryem’in hâmisi, Yahyâ’nın babası',[
 'Zekeriyyâ, mâbedde yetişen Meryem’in bakımını üstlendi; mihrabına her girişinde yanında rızık bulur, “Bu nereden?” diye sorardı.',
 'Yaşlanmış ve eşi kısır olduğu hâlde gizlice Rabbine bir evlat için yalvardı. Allah ona Yahyâ’yı müjdeledi; işaret olarak üç gün insanlarla konuşamadı.'],
 lem=['زَكَرِيّا'], ana=['3:37-41','19:2-11','21:89-90'], ilgili=['yahya','meryem'])
k('yahya','peygamber','Hz. Yahyâ','يَحْيَى','Çocukken hikmet verilen peygamber',[
 'Allah Yahyâ’ya daha çocukken hikmet verdi. Kur’an onu anne babasına iyilik eden, zorba ve âsi olmayan, nefsine hâkim, temiz bir peygamber olarak anlatır.',
 'Adını Allah koymuştur; daha önce bu adı taşıyan olmadığı bildirilir. Îsâ’yı tasdik eden ilk kişilerden olduğu rivayet edilir.'],
 lem=['يَحْيَى'], ana=['3:39','19:7-15','21:90'], ilgili=['zekeriyya','isa'])
k('isa','peygamber','Hz. Îsâ','عِيسَى','Mesih; babasız doğan, İncil verilen peygamber',[
 'Îsâ, Meryem’den babasız olarak Allah’ın “Ol” emriyle doğdu; beşikteyken konuşarak annesini temize çıkardı. Allah’ın izniyle körleri ve alaca hastalarını iyileştirdi, ölüleri diriltti, çamurdan kuş yapıp üflediğinde kuş oldu. Ona İncil verildi.',
 'İsrâiloğullarının çoğu ona inanmadı; havârîleri ona yardımcı oldu. Kur’an onun öldürülmediğini ve asılmadığını, Allah’ın onu kendi katına yükselttiğini bildirir. Kendisinden sonra “Ahmed” adında bir elçinin geleceğini müjdelemiştir. Kur’an ona ilâhlık yakıştırılmasını kesinlikle reddeder; o, Allah’ın kulu ve elçisidir.'],
 lem=['عِيسَى','مَسِيح'], ana=['3:45-59','4:157-159','5:110-118','19:16-36','61:6'], ilgili=['meryem','incil','yahya','havari'])
k('muhammed','peygamber','Hz. Muhammed','مُحَمَّد','Son peygamber, Kur’an kendisine indirilen',[
 'Mekke’de Kureyş kabilesinde doğdu; kırk yaşında Hira mağarasında ilk vahiy geldi. On üç yıl Mekke’de tevhide çağırdı, ağır baskılara uğradı; 622’de Medine’ye hicret etti. Medine’de İslâm toplumunu kurdu, Bedir, Uhud, Hendek gibi savaşlardan sonra 630’da Mekke’yi fethetti, 632’de vefat etti.',
 'Kur’an onu “peygamberlerin sonuncusu” (hâtemü’n-nebiyyîn), âlemlere rahmet ve “yüce bir ahlâk üzere” olarak anar. Adı Muhammed olarak dört, Ahmed olarak bir yerde geçer; 47. sûre onun adını taşır.'],
 lem=['مُحَمَّد','أَحْمَد'], ana=['3:144','33:40','47:2','48:29','61:6','68:4','21:107'], ilgili=['hicret','isra','bedir','mekke','medine','kuran'])

# ---------------- KİŞİLER ----------------
k('meryem','kisi','Hz. Meryem','مَرْيَم','Îsâ’nın annesi; adı Kur’an’da geçen tek kadın',[
 'Meryem, İmrân ailesinden doğdu; annesi onu doğmadan Allah’a adamıştı. Mâbedde Zekeriyyâ’nın himayesinde yetişti; Allah onu seçip arındırdı ve âlemlerin kadınlarına üstün kıldı.',
 'Melek ona Îsâ’yı müjdeledi. Doğum sancısı onu bir hurma ağacına sığındırdı; ağaçtan taze hurma döküldü. Kavmine dönünce beşikteki Îsâ konuşarak onu temize çıkardı. Kur’an’da adını taşıyan sûre (19.) vardır; mü’minlere örnek gösterilir.'],
 lem=['مَرْيَم'], ana=['3:35-47','19:16-34','66:12'], ilgili=['isa','zekeriyya','imran'])
k('imran','kisi','İmrân ailesi','عِمْران','Meryem’in ailesi',[
 'Allah Âdem’i, Nûh’u, İbrâhîm ailesini ve İmrân ailesini âlemlere üstün kılmıştır. İmrân’ın eşi, karnındaki çocuğu Allah’a adadı; doğan kız Meryem oldu.',
 '3. sûre bu aileden dolayı “Âl-i İmrân” adını taşır.'],
 lem=['عِمْران'], ana=['3:33-37','66:12'], ilgili=['meryem'])
k('lokman','kisi','Lokmân','لُقْمان','Hikmet verilen bilge',[
 'Allah Lokmân’a hikmet verdi. Oğluna yaptığı öğütler Kur’an’da yer alır: Allah’a ortak koşmamak, anne babaya iyilik, Allah’ın her şeyi bildiğini unutmamak, namaz, iyiliği emredip kötülükten sakındırmak, sabır ve tevazu.',
 'Peygamber mi yoksa bilge bir kul mu olduğu tartışılmış, çoğunluk bilge bir kul olduğunu söylemiştir. 31. sûre onun adını taşır.'],
 lem=['لُقْمان'], ana=['31:12-19'])
k('zulkarneyn','kisi','Zülkarneyn','ذُو الْقَرْنَيْن','Doğuya ve batıya ulaşan hükümdar',[
 'Allah Zülkarneyn’e yeryüzünde iktidar ve her şeyin yolunu verdi. Batıda güneşin battığı yere, doğuda güneşin doğduğu yere ulaştı; zalimleri cezalandırıp iyileri ödüllendirdi.',
 'İki dağ arasında Ye’cûc ve Me’cûc’un saldırılarından korkan bir kavme demir ve erimiş bakırla bir set yaptı ve “Bu Rabbimden bir rahmettir” dedi. Kimliği hakkında farklı görüşler vardır.'],
 ana=['18:83-98'], ayet=['18:83','18:86','18:94'], ilgili=['yecuc'])
k('uzeyr','kisi','Üzeyr','عُزَيْر','Bazı yahudilerin “Allah’ın oğlu” dediği kişi',[
 'Kur’an, bazı yahudilerin “Üzeyr Allah’ın oğludur” dediğini bildirerek bu sözü reddeder.',
 'Yahudi geleneğinde Tevrat’ı yeniden derleyen din âlimi Ezra ile özdeşleştirilir. Bakara 259’daki yüz yıl ölü kalıp diriltilen kişinin Üzeyr olduğu da rivayet edilir.'],
 lem=['عُزَيْر'], ana=['9:30','2:259'])
k('azer','kisi','Âzer','آزَر','İbrâhîm’in babası',[
 'Âzer, put yapan ve putlara tapan bir kişiydi. İbrâhîm onu nazikçe tevhide çağırdı: “Babacığım, işitmeyen, görmeyen ve sana hiçbir faydası olmayan şeylere neden tapıyorsun?”',
 'Âzer onu taşlamakla tehdit edip evden kovdu. İbrâhîm onun için af diledi; ama onun Allah düşmanı olduğu belli olunca ondan uzaklaştı.'],
 lem=['آزَر'], ana=['6:74','19:42-48','9:114'], ilgili=['ibrahim'])
k('firavun','kisi','Firavun','فِرْعَوْن','Mûsâ’nın karşısındaki zorba hükümdar',[
 'Firavun Mısır’ın zorba hükümdarıydı; İsrâiloğullarını köleleştirip erkek çocuklarını öldürttü ve “Ben sizin en yüce rabbinizim” dedi. Mûsâ’nın gösterdiği mûcizelere sihir dedi; sihirbazlar iman edince onları ağır cezalarla tehdit etti.',
 'Dokuz belâya rağmen inanmadı. İsrâiloğullarının peşine düşünce denizde boğuldu; son anda “inandım” demesi kabul edilmedi. Allah onun bedenini sonrakilere ibret olsun diye kurtardığını bildirir. Adı Kur’an’da yetmişten fazla yerde geçer.'],
 lem=['فِرْعَوْن'], ana=['7:103-137','10:75-92','20:24-79','28:3-42','40:23-46','79:15-26'], ilgili=['musa','haman','deniz','misir'])
k('haman','kisi','Hâmân','هامان','Firavun’un veziri',[
 'Hâmân, Firavun’un yakın adamı ve ordularının başındaki kişiydi. Firavun ona “Bana yüksek bir kule yap, belki göklerin yollarına ulaşıp Mûsâ’nın ilâhına bakarım” dedi.',
 'Kur’an onu Firavun ve Kârûn ile birlikte Mûsâ’ya karşı büyüklenen ve sonunda helâk edilenler arasında anar.'],
 lem=['هامان'], ana=['28:6-8','28:38','40:24','40:36-37'], ilgili=['firavun','karun'])
k('karun','kisi','Kârûn','قارُون','Servetiyle şımaran zengin',[
 'Kârûn, Mûsâ’nın kavmindendi; hazinelerinin anahtarlarını güçlü bir topluluk ancak taşıyabiliyordu. Kavmi ona “Şımarma, Allah’ın sana verdiği ile âhireti iste, dünyadan nasibini de unutma” diye öğüt verdi.',
 '“Bu bana bilgim sayesinde verildi” diyerek büyüklendi, süslenip kavminin karşısına çıktı. Allah onu da evini de yerin dibine geçirdi; dün onun yerinde olmak isteyenler “Vay, demek Allah rızkı dilediğine bol veriyormuş” dediler.'],
 lem=['قارُون'], ana=['28:76-82','29:39','40:24'], ilgili=['musa','haman'])
k('talut','kisi','Tâlût ve Câlût','طالُوت','İsrâiloğullarının hükümdarı ve düşmanı',[
 'Mûsâ’dan sonra İsrâiloğulları bir peygamberlerinden kendilerine bir hükümdar istediler; Allah Tâlût’u seçti. Zenginliği olmadığı için itiraz ettiler; ama ona ilim ve güç verildiği, alâmet olarak da içinde sükûnet bulunan sandığın (Tâbût) geleceği bildirildi.',
 'Tâlût ordusunu bir nehirle sınadı; çoğu sabredemedi. Az bir topluluk Câlût’un ordusuna karşı “Nice az topluluk, Allah’ın izniyle çok topluluğu yenmiştir” diyerek savaştı. Dâvûd Câlût’u öldürdü.'],
 lem=['طالُوت','جالُوت'], ana=['2:246-251'], ilgili=['davud'])
k('samiri','kisi','Sâmirî','سامِرِيّ','Buzağı heykelini yapan kişi',[
 'Mûsâ Tûr’dayken Sâmirî, kavmin süs eşyalarını eritip böğüren bir buzağı heykeli yaptı ve “İşte sizin de Mûsâ’nın da ilâhı budur” dedi.',
 'Mûsâ dönünce onu kınadı; cezası, ömür boyu “Bana dokunmayın” diyerek insanlardan uzak yaşamak oldu. Buzağı yakılıp denize savruldu.'],
 lem=['سامِرِيّ'], ana=['20:85-97'], ilgili=['buzagi','musa','harun'])
k('zeyd','kisi','Zeyd b. Hârise','زَيْد','Adı Kur’an’da geçen tek sahâbî',[
 'Zeyd, Hz. Peygamber’in âzatlı kölesi ve evlatlığıydı. Kur’an onun eşi Zeynep’ten ayrılmasından sonra Zeynep’in Hz. Peygamber ile evlendirildiğini bildirir.',
 'Bu olayla evlatlıkların öz evlat gibi sayılmadığı hükmü pekiştirildi. Zeyd, Mûte savaşında şehit düştü.'],
 lem=['زَيْد'], ana=['33:37','33:4-5'])
k('ebuleheb','kisi','Ebû Leheb','أَبُو لَهَب','Hz. Peygamber’in amcası ve düşmanı',[
 'Ebû Leheb, Hz. Peygamber’in amcası olduğu hâlde ona en çok düşmanlık edenlerdendi. Hz. Peygamber yakın akrabasını Safâ tepesinde uyarınca “Bunun için mi bizi topladın?” dedi.',
 'Tebbet sûresi onu ve dikenleri Peygamber’in yoluna seren karısını kınar; malının ve kazancının ona fayda vermeyeceğini bildirir. Bedir’den kısa süre sonra öldü.'],
 ana=['111:1-5'], ayet=['111:1'])

# ---------------- KAVİMLER ----------------
k('ad','kavim','Âd kavmi','عاد','Hûd’un kavmi; İrem’in sahipleri',[
 'Âd, Nûh’tan sonra yeryüzüne hâkim olan güçlü ve iri yapılı bir kavimdi. Güney Arabistan’da Ahkâf (kum tepeleri) bölgesinde yaşadılar; “direkleri yüksek İrem” şehirleriyle övünüyorlardı.',
 'Hûd’u yalanladılar. Uzun bir kuraklıktan sonra gelen bulutu yağmur sandılar; oysa o yedi gece sekiz gün süren dondurucu bir rüzgârdı ve onları hurma kütükleri gibi yere serdi.'],
 lem=['عاد'], ana=['7:65-72','26:123-140','41:15-16','46:21-26','69:6-8','89:6-8'], ilgili=['hud','irem','ahkaf'])
k('semud','kavim','Semûd kavmi','ثَمُود','Sâlih’in kavmi; kayaları oyan topluluk',[
 'Semûd, Âd’dan sonra gelen ve Hicr bölgesinde kayaları oyarak evler yapan bir kavimdi; düzlüklerde köşkler kurdular.',
 'Kendilerine mûcize olarak gönderilen dişi deveyi kestiler. Korkunç bir ses (sayha) ve sarsıntı ile evlerinde diz üstü çökmüş olarak helâk oldular.'],
 lem=['ثَمُود'], ana=['7:73-79','11:61-68','26:141-159','54:23-31','91:11-15'], ilgili=['salih','hicr'])
k('israilogullari','kavim','İsrâiloğulları','بَنُو إِسْرائِيل','Yakup’un soyu; Kur’an’da en çok anlatılan topluluk',[
 'Yakup’un (İsrâil) on iki oğlunun soyundan gelirler. Yûsuf zamanında Mısır’a yerleştiler, sonra Firavun’un baskısı altında köleleştirildiler. Mûsâ önderliğinde denizi geçerek kurtuldular; kudret helvası ve bıldırcınla beslendiler.',
 'Kur’an onlara verilen nimetleri, kendilerinden alınan sağlam sözü (mîsâk), buzağıya tapmalarını, cumartesi yasağını çiğneyenleri, peygamberlere karşı tutumlarını uzun uzun anlatır; bu anlatımlar bütün ümmetler için ibrettir. 17. sûrenin bir adı da “Benî İsrâîl”dir.'],
 lem=['إِسْرائِيل'], ana=['2:40-123','5:12-26','7:138-171','17:2-8'], ilgili=['musa','yakup','buzagi','yahudi','tur'])
k('kehf','kavim','Ashâb-ı Kehf','أَصْحاب الْكَهْف','Mağara arkadaşları',[
 'İnançları yüzünden zulme uğrayan birkaç genç, imanlarını korumak için bir mağaraya sığındı. Allah onları mağarada üç yüz dokuz yıl uyuttu; köpekleri de mağaranın girişinde ön ayaklarını uzatmış yatıyordu.',
 'Uyandıklarında birini gümüş parayla şehre yiyecek almaya gönderdiler; böylece durumları ortaya çıktı. Kur’an bu kıssayı ölümden sonra dirilişin delili olarak anlatır ve sayıları hakkındaki tartışmaya girmemeyi öğütler.'],
 lem=['كَهْف'], ana=['18:9-26'])
k('fil','kavim','Ashâb-ı Fîl','أَصْحاب الْفِيل','Kâbe’yi yıkmaya gelen fil ordusu',[
 'Yemen valisi Ebrehe, Kâbe’yi yıkmak için fillerle desteklenen bir orduyla Mekke’ye yürüdü. Hz. Peygamber’in doğduğu yıl (570, “Fil yılı”) yaşandı.',
 'Allah üzerlerine sürü sürü kuşlar (ebâbîl) gönderdi; kuşlar onlara pişmiş çamurdan taşlar attı ve ordu yenmiş ekin yaprağı gibi oldu.'],
 lem=['فِيل'], ana=['105:1-5'], ilgili=['kabe','mekke'])
k('uhdud','kavim','Ashâb-ı Uhdûd','أَصْحاب الْأُخْدُود','Mü’minleri ateş hendeklerine atanlar',[
 'Uhdûd ashâbı, Allah’a iman eden insanları içi ateşle dolu hendeklere atan zalimlerdir; kendileri de kenarda oturup yaptıklarını seyrediyorlardı.',
 'Mü’minlere bunu sadece Allah’a iman ettikleri için yaptılar. Rivayetlere göre olay Yemen’de, Necrân’da yaşanmıştır.'],
 lem=['أُخْدُود'], ana=['85:4-10'])
k('yecuc','kavim','Ye’cûc ve Me’cûc','يَأْجُوج وَمَأْجُوج','Zülkarneyn’in setle durdurduğu kavimler',[
 'Ye’cûc ve Me’cûc yeryüzünde bozgunculuk yapan iki topluluktur. Zülkarneyn, onlardan korkan bir kavim için demir ve erimiş bakırla bir set yaptı.',
 'Kur’an, vakit gelince setin dümdüz edileceğini ve onların her tepeden akın edeceklerini bildirir; bu kıyametin büyük alâmetlerinden sayılır.'],
 lem=['يَأْجُوج','مَأْجُوج'], ana=['18:94-99','21:96-97'], ilgili=['zulkarneyn','kiyamet'])
k('kureys','kavim','Kureyş','قُرَيْش','Mekke’nin hâkim kabilesi',[
 'Kureyş, Kâbe’nin hizmetini yürüten ve Mekke’ye hâkim olan kabiledir; Hz. Peygamber bu kabilenin Hâşimoğulları kolundandır.',
 'Kur’an, kış ve yaz ticaret yolculuklarını güven içinde yapabilmelerini Allah’ın onlara bir nimeti olarak hatırlatır ve onları açlıktan doyurup korkudan emin kılan bu Evin Rabbine kulluğa çağırır.'],
 lem=['قُرَيْش'], ana=['106:1-4'], ilgili=['mekke','kabe'])
k('sebe','kavim','Sebe’','سَبَإ','Yemen’de bolluk içindeki kavim',[
 'Sebe’ halkı Yemen’de, sağlı sollu bahçeler arasında bolluk içinde yaşıyordu. Hüdhüd, Süleyman’a onların bir kadın tarafından yönetildiğini ve güneşe secde ettiklerini haber verdi; melike sonunda Süleyman ile birlikte Allah’a teslim oldu.',
 'Sonraki nesiller nimetlere nankörlük edince Allah üzerlerine Arim selini (Me’rib barajının yıkılması) gönderdi; bahçeleri acı meyveli ağaçlara dönüştü ve dağıldılar. 34. sûre onların adını taşır.'],
 lem=['سَبَإ'], ana=['27:22-44','34:15-21'], ilgili=['suleyman'])
k('tubba','kavim','Tübba‘ kavmi','قَوْم تُبَّع','Yemen’in Himyerî hükümdarlarının kavmi',[
 'Tübba‘, Yemen’deki Himyerî hükümdarlarının unvanıdır. Kur’an Tübba‘ kavmini, peygamberleri yalanladıkları için helâk edilen kavimler arasında sayar.',
 'Mekkelilere “Onlar mı daha hayırlı, yoksa Tübba‘ kavmi mi?” denilerek ibret alınması istenir.'],
 lem=['تُبَّع'], ana=['44:37','50:14'])
k('ress','kavim','Ress ashâbı','أَصْحاب الرَّسّ','Kuyu halkı',[
 'Ress ashâbı, Âd ve Semûd ile birlikte anılan ve peygamberlerini yalanladığı için helâk edilen bir kavimdir. “Ress” kuyu anlamına gelir.',
 'Kimlikleri hakkında farklı görüşler vardır; bir kısmı onları peygamberlerini kuyuya atan bir topluluk olarak tanıtır.'],
 lem=['رَسّ'], ana=['25:38','50:12'])
k('eyke','kavim','Eyke ashâbı','أَصْحاب الْأَيْكَة','Sık ağaçlık halkı',[
 'Eyke (sık ağaçlık) halkına Şuayb gönderildi; ölçü ve tartıda hile yapıyorlardı. Çoğu müfessir onları Medyen halkıyla aynı ya da komşu bir topluluk sayar.',
 'Şuayb’ı yalanladılar ve “gölgelik gününün azabı” ile helâk oldular.'],
 lem=['أَيْكَة'], ana=['15:78-79','26:176-191','38:13','50:14'], ilgili=['suayb','medyen'])
k('rum','kavim','Rumlar','الرُّوم','Bizanslılar',[
 'Rûm sûresi Bizanslıların İranlılara yenildiğini, ama birkaç yıl (bid‘ sinîn) içinde galip geleceklerini bildirdi; o gün mü’minlerin de sevineceği haber verildi.',
 'Bu haber, Bizans imparatoru Herakleios’un 620’lerde İranlıları yenmesiyle gerçekleşti ve Kur’an’ın gaybdan haber veren mûcizelerinden sayıldı.'],
 lem=['رُوم'], ana=['30:2-6'])
k('yahudi','kavim','Yahudiler','الْيَهُود','Ehl-i kitap',[
 'Kur’an, Tevrat’ın kendilerine verildiği Yahudileri ehl-i kitap olarak anar; aralarındaki dürüst ve âdil insanları över, sözlerini bozanları ve kitabı tahrif edenleri kınar.',
 'Medine döneminde Hz. Peygamber ile Medine yahudi kabileleri (Kaynukâ, Nadîr, Kurayza) arasında yaşanan olaylar Kur’an’da yer alır.'],
 lem=['يَهُود'], ana=['2:113','5:18','5:64','5:82','9:30'], ilgili=['israilogullari','tevrat','nasrani'])
k('nasrani','kavim','Hristiyanlar','النَّصارَى','Ehl-i kitap; Îsâ’ya uyduklarını söyleyenler',[
 'Kur’an, İncil verilen Hristiyanları ehl-i kitap olarak anar. İman edenlere sevgi bakımından en yakın olanların “Biz Hristiyanız” diyenler olduğunu, çünkü aralarında kibirlenmeyen keşişler bulunduğunu bildirir.',
 'Teslîs (üçleme) inancını ve Îsâ’ya ilâhlık yakıştırılmasını ise kesin bir dille reddeder.'],
 lem=['نَصْرانِيّ'], ana=['2:62','5:14','5:72-77','5:82-85','9:30'], ilgili=['isa','incil','yahudi'])
k('sabii','kavim','Sâbiîler','الصّابِئُون','Ehl-i kitaba yakın tutulan bir topluluk',[
 'Sâbiîler Kur’an’da üç yerde yahudiler ve hristiyanlarla birlikte anılır. Allah’a ve âhiret gününe inanıp sâlih amel işleyenlerin mükâfatlarının Rableri katında olduğu bildirilir.',
 'Kim oldukları tartışmalıdır: Mezopotamya’daki Mandeîler ya da yıldızlara saygı gösteren Harranlılar gibi farklı görüşler vardır.'],
 lem=['صابِئ'], ana=['2:62','5:69','22:17'])
k('mecusi','kavim','Mecûsîler','الْمَجُوس','Ateşe saygı gösteren İran dini',[
 'Mecûsîler (Zerdüştîler) Kur’an’da bir kez, kıyamet günü Allah’ın aralarında hüküm vereceği topluluklar arasında anılır.',
 'Fakihler onlara cizye ödeyen ehl-i kitap gibi muamele edilmesi hükmünü hadislere dayandırmıştır.'],
 lem=['مَجُوس'], ana=['22:17'])
k('munafik','kavim','Münafıklar','الْمُنافِقُون','İnanmış görünüp inanmayanlar',[
 'Münafıklar, Medine döneminde dilleriyle iman ettiklerini söyleyip kalpleriyle inanmayan kimselerdir. Kur’an onları ikiyüzlülükleri, namaza üşenerek kalkmaları, savaştan kaçmaları ve fitne çıkarmalarıyla tanıtır.',
 'Önderleri Abdullah b. Übey idi. Kur’an onların cehennemin en alt tabakasında olacağını bildirir; 63. sûre onların adını taşır.'],
 lem=['مُنافِق','مُنافِقَة','نِفاق','نافَقُ'], ana=['2:8-20','4:138-145','9:64-68','63:1-8'], ilgili=['medine'])
k('arab','kavim','Bedevîler (A‘râb)','الْأَعْراب','Çöl Arapları',[
 'Kur’an “a‘râb” diye çölde yaşayan Arapları anar. Aralarında küfür ve nifakta daha katı olanlar bulunduğunu, bazılarının yaptıkları harcamayı ziyan saydığını bildirir.',
 'Öte yandan Allah’a ve âhirete inanıp harcadıklarını Allah’a yakınlık vesilesi sayan bedevîleri över. “İman ettik” diyenlere “İslâm olduk deyin, iman henüz kalplerinize girmedi” denmiştir.'],
 lem=['أَعْراب'], ana=['9:90-101','48:11-16','49:14'])

# ---------------- YERLER ----------------
k('mekke','yer','Mekke (Bekke)','مَكَّة','Kâbe’nin bulunduğu şehir',[
 'Mekke, İbrâhîm’in duasıyla güvenli kılınan ve Kâbe’nin bulunduğu şehirdir; Kur’an ona “Ümmü’l-kurâ” (şehirlerin anası) ve “el-Beledü’l-emîn” (güvenli şehir) der. Bir yerde “Bekke” adıyla anılır.',
 'Hz. Peygamber burada doğdu, ilk vahyi burada aldı ve on üç yıl burada tebliğ etti. 630’da fethedildi.'],
 lem=['مَكَّة','بَكَّة'], ana=['3:96-97','48:24','14:35-37','95:3'], ilgili=['kabe','mescidharam','fetih','kureys'])
k('kabe','yer','Kâbe (Beytullah)','الْكَعْبَة','İnsanlar için kurulan ilk ev',[
 'Kâbe, insanlar için kurulan ilk mâbettir; temellerini İbrâhîm ile İsmâil yükseltti. Kur’an ona “Beytullah”, “el-Beytü’l-atîk” (kadim ev) ve “el-Beytü’l-harâm” der.',
 'Mü’minlerin kıblesidir ve hac ile umrenin merkezidir. İçinde apaçık âyetler ve Makâm-ı İbrâhîm vardır; oraya giren güvende olur.'],
 lem=['كَعْبَة'], ana=['2:125-127','3:96-97','5:97','22:26-29'], ayet=['2:125','2:127','2:158','3:97','5:97','22:26','22:29','22:33','106:3'], ilgili=['mekke','ibrahim','ismail','hac','kible'])
k('mescidharam','yer','Mescid-i Harâm','الْمَسْجِد الْحَرام','Kâbe’yi çevreleyen mescit',[
 'Mescid-i Harâm Kâbe’yi çevreleyen mesciddir. Kıble 2. hicrî yılda Kudüs’ten buraya çevrildi; mü’minlere nerede olurlarsa olsunlar yüzlerini ona doğru çevirmeleri emredildi.',
 'İsrâ yolculuğu buradan başladı. Müşriklerin müslümanları buradan alıkoyması ve Hudeybiye antlaşması Kur’an’da anlatılır.'],
 ana=['2:144-150','2:191','2:196','5:2','8:34','9:7','9:19','9:28','17:1','22:25','48:25-27'], ayet=['2:144','2:149','2:150','2:191','2:196','2:217','5:2','8:34','9:7','9:19','9:28','17:1','22:25','48:25','48:27'], ilgili=['kabe','isra','kible'])
k('aksa','yer','Mescid-i Aksâ','الْمَسْجِد الْأَقْصَى','Kudüs’teki mübarek mescit',[
 'Mescid-i Aksâ (en uzak mescit), Kudüs’teki mâbettir. Hz. Peygamber İsrâ gecesi Mescid-i Harâm’dan buraya götürüldü; Kur’an “çevresini mübarek kıldığımız” diye niteler.',
 'Hicretten sonra on altı-on yedi ay müslümanların kıblesi Kudüs yönüydü.'],
 ana=['17:1'], ayet=['17:1'], ilgili=['isra','kible'])
k('medine','yer','Medine (Yesrib)','الْمَدِينَة','Hicret yurdu',[
 'Medine’nin hicretten önceki adı Yesrib’dir; Kur’an bu adı münafıkların ağzından bir kez anar. Hz. Peygamber 622’de buraya hicret etti; şehir “Medînetü’n-nebî” olarak anılmaya başlandı.',
 'Ensâr (Medineli yardımcılar) muhacirleri kardeş bildi; Kur’an onları kendileri ihtiyaç içinde olsa bile başkalarını kendilerine tercih edenler olarak över.'],
 lem=['يَثْرِب'], ana=['9:101','9:120','33:13','33:60','59:8-9','63:8'], ayet=['9:101','9:120','33:60','63:8'], ilgili=['hicret','munafik'])
k('misir','yer','Mısır','مِصْر','Yûsuf’un ve Firavun’un ülkesi',[
 'Mısır, Yûsuf’un satıldığı ve sonra hazinelere başkan olduğu, Yakup ailesinin yerleştiği ülkedir.',
 'Mûsâ zamanında Firavun “Mısır’ın mülkü benim değil mi, şu ırmaklar altımdan akmıyor mu?” diye övündü. Kur’an Mısır’ı beş yerde adıyla anar.'],
 lem=['مِصْر'], ana=['10:87','12:21','12:99','43:51'], ilgili=['yusuf','firavun','musa'])
k('babil','yer','Bâbil','بابِل','Hârût ve Mârût’un sınandığı şehir',[
 'Bâbil, Mezopotamya’da Fırat kıyısında kurulmuş eski bir şehirdir. Kur’an, Bâbil’de Hârût ve Mârût adlı iki meleğe indirilen şeyden ve insanlara sihir öğreten şeytanlardan söz eder.',
 'İki melek, kimseye bir şey öğretmeden önce “Biz yalnızca bir imtihanız, sakın küfre girme” derlerdi.'],
 lem=['بابِل'], ana=['2:102'], ilgili=['harut'])
k('tur','yer','Tûr dağı (Sînâ)','الطُّور','Allah’ın Mûsâ ile konuştuğu dağ',[
 'Tûr, Sînâ yarımadasındaki dağdır; Allah Mûsâ ile burada konuştu ve ona Tevrat levhalarını verdi. Kur’an bu dağa “Tûr-i Sînîn” ve “Tûr-i Sînâ” der ve üzerine yemin eder.',
 'İsrâiloğullarından söz alınırken Tûr dağının üzerlerine kaldırıldığı da anlatılır. 52. sûre onun adını taşır.'],
 lem=['طُور','سَيْناء','سِينِين'], ana=['2:63','7:143','19:52','20:80','52:1','95:2'], ilgili=['musa','tevrat'])
k('cudi','yer','Cûdî dağı','الْجُودِيّ','Nûh’un gemisinin oturduğu dağ',[
 'Tufandan sonra “Ey yer, suyunu yut; ey gök, tut” denildi, su çekildi ve gemi Cûdî dağına oturdu.',
 'Geleneksel olarak Cûdî, Güneydoğu Anadolu’da Cizre yakınlarındaki dağ ile özdeşleştirilir.'],
 lem=['جُودِيّ'], ana=['11:44'], ilgili=['nuh','tufan'])
k('safamerve','yer','Safâ ve Merve','الصَّفا وَالْمَرْوَة','Hac ve umrede say edilen tepeler',[
 'Safâ ve Merve, Kâbe’nin yakınındaki iki tepedir. Hâcer’in oğlu İsmâil için su ararken bu iki tepe arasında koştuğu rivayet edilir.',
 'Kur’an bu iki tepeyi “Allah’ın nişanelerinden” sayar; hac ve umrede aralarında yedi kez gidip gelinir (say).'],
 lem=['صَفا','مَرْوَة'], ana=['2:158'], ilgili=['hac','kabe'])
k('arafat','yer','Arafat','عَرَفات','Haccın vakfe yeri',[
 'Arafat, Mekke’nin doğusunda haccın en önemli rüknü olan vakfenin yapıldığı düzlüktür. Zilhiccenin dokuzuncu günü hacılar burada vakfe yapar.',
 'Kur’an “Arafat’tan akın ettiğinizde Meş‘ar-i Harâm’da Allah’ı anın” buyurur.'],
 lem=['عَرَفات'], ana=['2:198-199'], ilgili=['hac'])
k('irem','yer','İrem','إِرَم','Âd kavminin direkli şehri',[
 'İrem, Âd kavminin “benzeri ülkelerde yaratılmamış, yüksek direkli” şehridir.',
 'Kur’an onu Semûd ve Firavun ile birlikte, haddi aşıp bozgunculuk yaptığı için helâk edilen toplulukların örneği olarak anar.'],
 lem=['إِرَم'], ana=['89:6-8'], ilgili=['ad'])
k('ahkaf','yer','Ahkâf','الْأَحْقاف','Âd kavminin kum tepeleri',[
 'Ahkâf, Hûd’un kavmini uyardığı yerdir; “kum tepeleri” anlamına gelir. Genellikle Yemen ile Umman arasındaki çöl bölgesi kabul edilir.',
 '46. sûre bu adı taşır.'],
 lem=['أَحْقاف'], ana=['46:21'], ilgili=['ad','hud'])
k('hicr','yer','Hicr','الْحِجْر','Semûd’un kayalardan oyulmuş evleri',[
 'Hicr, Semûd kavminin yaşadığı ve dağları oyarak evler yaptığı bölgedir; bugünkü Medâin-i Sâlih’tir.',
 'Hz. Peygamber Tebük seferinde buradan geçerken sahabilere ağlayarak ve ibretle geçmelerini tavsiye etmiştir. 15. sûre bu adı taşır.'],
 ana=['15:80-84'], ayet=['15:80'], ilgili=['semud','salih'])
k('medyen','yer','Medyen','مَدْيَن','Şuayb’ın şehri; Mûsâ’nın sığınağı',[
 'Medyen, Akabe körfezinin doğusunda Şuayb’ın gönderildiği şehirdir.',
 'Mûsâ Mısır’dan kaçınca Medyen suyuna geldi, iki kıza yardım etti; babaları onu yanına aldı ve kızlarından biriyle evlendirdi. Mûsâ burada yıllarca kaldı.'],
 lem=['مَدْيَن'], ana=['7:85','11:84-95','20:40','28:22-28'], ilgili=['suayb','musa','eyke'])

# ---------------- OLAYLAR ----------------
k('tufan','olay','Tufan','الطُّوفان','Nûh kavminin helâkı',[
 'Nûh kavmi inkârda direnince Allah gökten bardaktan boşanırcasına su indirdi, yeri de pınarlar hâlinde fışkırttı. Sular Allah’ın emriyle buluştu.',
 'Dağlar gibi dalgalar arasında gemi yüzdü; Nûh’un oğlu “Beni sudan koruyacak bir dağa sığınırım” dedi ve boğulanlardan oldu. Kur’an tufanı âlemlere ibret olarak anar.'],
 lem=['طُوفان'], ana=['11:36-48','23:27-29','29:14-15','54:9-15','71:25'], ilgili=['nuh','cudi'])
k('ibrahim-ates','olay','İbrâhîm’in ateşe atılması','نار إِبْراهِيم','“Ey ateş, serin ve selâmet ol”',[
 'İbrâhîm putları kırıp baltayı büyük putun boynuna asınca kavmi “Bunu ilâhlarımıza kim yaptı?” dedi. İbrâhîm onlara putlara sormalarını söyledi; onlar susup kaldılar.',
 'Büyük bir ateş yakıp onu içine attılar. Allah “Ey ateş, İbrâhîm’e serin ve selâmet ol” buyurdu; tuzakları boşa çıktı.'],
 ana=['21:51-70','29:24','37:83-98'], ayet=['21:68','21:69','29:24','37:97'], ilgili=['ibrahim'])
k('kurban','olay','İsmâil’in kurban edilmesi','الذِّبْح الْعَظِيم','Büyük teslimiyet',[
 'İbrâhîm rüyasında oğlunu boğazladığını gördü ve bunu oğluna anlattı. Oğlu “Babacığım, emrolunduğun şeyi yap” dedi. İkisi de teslim olup İbrâhîm oğlunu alnı üzerine yatırınca Allah “Ey İbrâhîm, rüyayı doğruladın” diye seslendi.',
 'Yerine büyük bir kurbanlık (zibh-i azîm) verildi. Kurban ibadeti bu hatırayı yaşatır.'],
 ana=['37:99-111'], ayet=['37:102','37:107'], ilgili=['ibrahim','ismail','hac'])
k('deniz','olay','Denizin yarılması','فَلْق الْبَحْر','İsrâiloğullarının kurtuluşu',[
 'Mûsâ İsrâiloğullarıyla geceleyin Mısır’dan çıktı; Firavun ve ordusu peşlerine düştü. Kavim “Yakalandık!” deyince Mûsâ “Asla, Rabbim benimledir, bana yol gösterecek” dedi.',
 'Allah’ın emriyle asasını denize vurdu; deniz yarıldı ve her parçası büyük bir dağ gibi oldu. İsrâiloğulları geçti, Firavun ve ordusu suda boğuldu.'],
 ana=['2:50','10:90-92','20:77-79','26:52-67'], ayet=['2:50','20:77','26:63'], ilgili=['musa','firavun','israilogullari'])
k('buzagi','olay','Buzağıya tapma','عِجْل','İsrâiloğullarının büyük sınavı',[
 'Mûsâ Rabbiyle buluşmak için Tûr’a gittiğinde İsrâiloğulları Sâmirî’nin yaptığı böğüren buzağı heykeline taptılar; Hârûn’un uyarılarını dinlemediler.',
 'Mûsâ öfkeyle döndü, levhaları attı. Kavme tövbe emredildi; buzağı yakılıp denize savruldu.'],
 lem=['عِجْل'], ana=['2:51-54','2:92-93','7:148-153','20:83-97'], ilgili=['samiri','musa','harun'])
k('bakara','olay','Sarı inek (Bakara) kıssası','الْبَقَرَة','Kur’an’ın en uzun sûresine adını veren olay',[
 'İsrâiloğulları arasında bir cinayet işlendi ve katil bulunamadı. Allah bir inek kesmelerini emretti; onlar ise ineğin yaşını, rengini, özelliklerini sorup durdular ve işi zorlaştırdılar.',
 'Sonunda ineği kestiler; bir parçasıyla ölüye vurulunca ölü dirilip katilini söyledi. Kur’an bunu Allah’ın ölüleri diriltmesinin delili olarak anlatır.'],
 lem=['بَقَرَة'], ana=['2:67-73'], ilgili=['israilogullari','musa'])
k('hizir-yolculuk','olay','Mûsâ ile Hızır','مُوسَى وَالْخَضِر','İlim yolculuğu',[
 'Mûsâ, “iki denizin birleştiği yer”de Allah’ın katından ilim verilmiş bir kul ile buluştu (rivayetlerde adı Hızır’dır). Ona uymak için sabredeceğine söz verdi.',
 'Kul bir gemiyi deldi, bir çocuğu öldürdü, yıkılmak üzere olan bir duvarı ücretsiz düzeltti; Mûsâ her defasında sabredemeyip sordu. Ayrılırken kul hepsinin gizli hikmetini açıkladı: zalim bir hükümdardan gemiyi korumak, anne babayı korumak, yetimlerin hazinesini saklamak.'],
 ana=['18:60-82'], ayet=['18:60','18:65','18:71','18:74','18:77','18:82'], ilgili=['musa'])
k('isra','olay','İsrâ ve Mi‘rac','الْإِسْراء وَالْمِعْراج','Gece yolculuğu',[
 'Hicretten önce bir gece Hz. Peygamber Mescid-i Harâm’dan Mescid-i Aksâ’ya götürüldü (İsrâ), oradan göklere yükseltildi (Mi‘rac).',
 'Necm sûresi bu yolculukta Sidretü’l-müntehâ’da Rabbinin büyük âyetlerinden bazılarını gördüğünü anlatır. Beş vakit namaz bu gece farz kılındı.'],
 ana=['17:1','53:1-18'], ayet=['17:1','17:60','53:13','53:14','53:18'], ilgili=['aksa','mescidharam','namaz','muhammed'])
k('hicret','olay','Hicret','الْهِجْرَة','Mekke’den Medine’ye göç (622)',[
 'Mekke müşrikleri Hz. Peygamber’i öldürmeye karar verince o, Ebû Bekir ile birlikte Sevr mağarasına sığındı ve oradan Medine’ye gitti. Kur’an mağaradaki ânı “İkinin ikincisi… arkadaşına: Üzülme, Allah bizimle beraberdir diyordu” diye anlatır.',
 'Hicret İslâm tarihinin dönüm noktasıdır; hicrî takvim bununla başlar. Kur’an Allah yolunda yurtlarını terk eden muhacirleri ve onlara kucak açan ensarı över.'],
 lem=['هاجَرَ','مُهاجِر'], ana=['8:30','9:40','59:8-9','4:97-100'], ilgili=['muhammed','medine','mekke'])
k('kible','olay','Kıblenin değişmesi','تَحْوِيل الْقِبْلَة','Kudüs’ten Kâbe’ye',[
 'Hicretten sonra müslümanlar on altı-on yedi ay Kudüs’e (Mescid-i Aksâ) doğru namaz kıldılar. Hz. Peygamber yüzünü sık sık göğe çevirip Kâbe’ye yönelmeyi arzu ediyordu.',
 'Allah “Yüzünü Mescid-i Harâm tarafına çevir” buyurdu. Beyinsizlerin “Onları kıblelerinden ne döndürdü?” sözüne cevap olarak doğu da batı da Allah’ındır denildi.'],
 lem=['قِبْلَة'], ana=['2:142-150'], ilgili=['mescidharam','aksa','kabe'])
k('bedir','olay','Bedir savaşı','غَزْوَة بَدْر','Furkan günü (2/624)',[
 'Bedir, müslümanlarla Mekke müşrikleri arasındaki ilk büyük savaştır. Sayıca az ve donanımsız olan müslümanlar Allah’ın meleklerle yardımıyla zafer kazandı.',
 'Kur’an bu günü “Furkan günü, iki topluluğun karşılaştığı gün” diye anar; Enfâl sûresi savaşın ganimet ve diğer hükümlerini anlatır.'],
 lem=['بَدْر'], ana=['3:123-127','8:5-19','8:41-48'], ilgili=['muhammed','uhud'])
k('uhud','olay','Uhud savaşı','غَزْوَة أُحُد','Sabır ve itaatin dersi (3/625)',[
 'Uhud’da müslümanlar önce üstün geldi; ama tepeye yerleştirilen okçuların ganimet için yerlerini bırakması üzerine müşrikler arkadan saldırdı. Hz. Hamza dahil yetmiş sahâbî şehit oldu, Hz. Peygamber yaralandı.',
 'Âl-i İmrân sûresi bu olayı uzun uzun değerlendirir: “Muhammed ancak bir elçidir…” uyarısı, gevşememe, ümitsizliğe düşmeme ve şehitlerin Rableri katında diri oldukları müjdesi bu âyetlerdedir.'],
 ana=['3:121-175'], ayet=['3:121','3:140','3:144','3:152','3:153','3:155','3:166','3:169'], ilgili=['bedir'])
k('hendek','olay','Hendek (Ahzâb) savaşı','غَزْوَة الْأَحْزاب','Medine kuşatması (5/627)',[
 'Kureyş ve müttefik kabileler (ahzâb) on bin kişilik bir orduyla Medine’yi kuşattı; müslümanlar şehrin önüne hendek kazarak savundular. Benî Kurayza antlaşmayı bozdu.',
 'Kur’an o günlerin dehşetini “gözler kaymış, yürekler gırtlaklara dayanmıştı” diye anlatır. Allah bir rüzgâr ve görünmeyen ordular göndererek düşmanı dağıttı. 33. sûre bu olaydan adını alır.'],
 ana=['33:9-27'], ayet=['33:9','33:10','33:20','33:22','33:25'], ilgili=['medine','munafik'])
k('fetih','olay','Hudeybiye ve Mekke’nin fethi','الْفَتْح','“Apaçık fetih” (6–8/628–630)',[
 'Hz. Peygamber umre için Mekke’ye giderken Hudeybiye’de durduruldu; ağaç altında Rıdvan biati yapıldı ve on yıllık bir barış antlaşması imzalandı. Fetih sûresi dönüşte bu antlaşmayı “apaçık bir fetih” olarak müjdeledi.',
 'Kureyş antlaşmayı bozunca 630’da Mekke kansız fethedildi, Kâbe putlardan temizlendi. Nasr sûresi insanların bölük bölük Allah’ın dinine girdiği bu günleri anlatır.'],
 ana=['48:1-29','110:1-3'], ayet=['48:1','48:10','48:18','48:24','48:27','110:1'], ilgili=['mekke','kabe','muhammed'])
k('huneyn','olay','Huneyn savaşı','غَزْوَة حُنَيْن','Çokluğa aldanma (8/630)',[
 'Mekke’nin fethinden sonra Hevâzin ve Sakîf kabileleriyle Huneyn’de savaşıldı. Müslümanlar sayılarının çokluğuna güvendi; pusuya düşünce ilk anda dağıldılar.',
 'Allah Resûlüne ve mü’minlere sekînet indirdi, görmedikleri ordular gönderdi ve zafer verdi. Kur’an “Çokluğunuz sizi böbürlendirmişti, ama hiçbir işinize yaramamıştı” diye uyarır.'],
 lem=['حُنَيْن'], ana=['9:25-27'], ilgili=['fetih'])
k('tebuk','olay','Tebük seferi','غَزْوَة تَبُوك','Zorluk ordusu (9/630)',[
 'Bizans tehdidine karşı yazın en sıcak ve kıtlık zamanında Tebük’e sefer düzenlendi; bu orduya “ceyşü’l-usre” (zorluk ordusu) denildi.',
 'Tevbe sûresi seferden geri kalan münafıkları, mazereti olanları ve sonradan tövbeleri kabul edilen üç sahâbîyi (Ka‘b b. Mâlik ve arkadaşları) anlatır.'],
 ana=['9:38-57','9:81-96','9:117-118'], ayet=['9:38','9:41','9:42','9:81','9:117','9:118'], ilgili=['munafik'])
k('ifk','olay','İfk hadisesi','حَدِيث الْإِفْك','Hz. Âişe’ye iftira',[
 'Benî Mustalik dönüşünde Hz. Âişe’ye münafıklar tarafından iftira atıldı ve bu söz bir ay kadar Medine’de dolaştı.',
 'Nûr sûresi onun temiz olduğunu bildirdi; iftirayı yayanları kınadı ve mü’minlere “Bunu duyduğunuzda hakkınızda iyi zan besleyip ‘Bu apaçık bir iftiradır’ demeniz gerekmez miydi?” diye öğüt verdi.'],
 ana=['24:11-26'], ayet=['24:11','24:12','24:15','24:16','24:19'], ilgili=['munafik'])
# ---------------- GAYB ----------------
k('melek','gayb','Melekler','الْمَلائِكَة','Allah’ın emrine isyan etmeyen kulları',[
 'Melekler nurdan yaratılmış, Allah’ın emirlerine asla karşı gelmeyen ve emredileni yapan kullardır. İkişer, üçer, dörder kanatlı oldukları bildirilir.',
 'Vahyi getiren, insanların amellerini yazan, canları alan, arşı taşıyan, cennet ve cehennemde görevli melekler vardır. Meleklere iman, imanın şartlarındandır.'],
 lem=['مَلَك'], ana=['2:30-34','2:285','35:1','66:6','82:10-12'], ilgili=['cebrail','mikail','adem'])
k('cebrail','gayb','Cebrâil','جِبْرِيل','Vahiy meleği; Rûhu’l-emîn',[
 'Cebrâil vahyi peygamberlere getiren melektir. Kur’an ona “Rûhu’l-emîn” (güvenilir ruh) ve “Rûhu’l-kudüs” de der; Kur’an’ı Hz. Peygamber’in kalbine o indirmiştir.',
 'Yahudilerin bir kısmı Cebrâil’e düşman olduklarını söyleyince Kur’an Cebrâil’e düşman olanın Allah’a da düşman olduğunu bildirdi.'],
 lem=['جِبْرِيل'], ana=['2:97-98','26:192-195','66:4','81:19-21'], ilgili=['melek','kuran','kadir'])
k('mikail','gayb','Mîkâil','مِيكال','Büyük meleklerden',[
 'Mîkâil Kur’an’da bir kez, Cebrâil ile birlikte anılır: “Kim Allah’a, meleklerine, elçilerine, Cebrâil’e ve Mîkâil’e düşman olursa…”',
 'İslâm geleneğinde yağmur, rızık ve tabiat olaylarıyla görevli olduğu kabul edilir.'],
 lem=['مِيكال'], ana=['2:98'], ilgili=['melek','cebrail'])
k('harut','gayb','Hârût ve Mârût','هارُوت وَمارُوت','Bâbil’deki iki melek',[
 'Bâbil’de Hârût ve Mârût adlı iki meleğe bir bilgi indirildi; insanlar onlardan karı koca arasını ayıracak şeyler öğreniyordu.',
 'İki melek kimseye bir şey öğretmeden önce “Biz yalnızca bir imtihanız, sakın küfre girme” derlerdi. Ama Allah’ın izni olmadan hiç kimseye zarar veremezlerdi.'],
 lem=['هارُوت','مارُوت'], ana=['2:102'], ilgili=['babil'])
k('malik','gayb','Mâlik','مالِك','Cehennem bekçisi',[
 'Mâlik cehennemin bekçisi olan melektir. Cehennemlikler “Ey Mâlik, Rabbin bizim işimizi bitirsin” diye seslenirler.',
 'O da “Siz burada kalacaksınız” diye cevap verir.'],
 ana=['43:77'], ayet=['43:77'], ilgili=['cehennem'])
k('cin','gayb','Cinler','الْجِنّ','Ateşten yaratılan görünmez varlıklar',[
 'Cinler dumansız ateşten yaratılmış, insanlar gibi sorumlu tutulan varlıklardır; aralarında mü’minler de kâfirler de vardır.',
 'Bir grup cin Kur’an’ı dinleyip iman etti ve kavmine dönüp onları uyardı. Süleyman’ın emrinde çalışan cinler de Kur’an’da anlatılır. 72. sûre onların adını taşır.'],
 lem=['جِنّ','جانّ','جِنَّة'], ana=['46:29-32','55:15','72:1-15','51:56'], ilgili=['iblis','suleyman'])
k('iblis','gayb','İblis ve şeytan','إِبْلِيس','İnsanın apaçık düşmanı',[
 'İblis cinlerdendir. Allah meleklere Âdem’e secde etmelerini emredince “Ben ondan hayırlıyım; beni ateşten, onu çamurdan yarattın” diyerek büyüklendi ve kovuldu.',
 'Kıyamete kadar mühlet istedi ve insanları sağdan, soldan, önden, arkadan saptıracağına yemin etti. Kur’an şeytanı “apaçık düşman” olarak tanıtır; onun ihlâslı kullar üzerinde gücü yoktur.'],
 lem=['إِبْلِيس','شَيْطان'], ana=['2:34-36','7:11-27','15:28-44','17:61-65','38:71-85'], ilgili=['adem','cin'])
k('ruh','gayb','Rûh','الرُّوح','Allah’ın emrinden',[
 'Kur’an “Sana rûhtan soruyorlar; de ki: Rûh Rabbimin emrindendir; size ancak az bir ilim verilmiştir” buyurur.',
 'Kur’an’da “rûh” bazen Cebrâil, bazen vahiy, bazen de Âdem’e üflenen hayat için kullanılır; Kadir gecesi meleklerle birlikte “Rûh”un indiği bildirilir.'],
 lem=['رُوح'], ana=['17:85','97:4','70:4','15:29'], ilgili=['cebrail','adem'])

# ---------------- KİTAPLAR ----------------
k('kuran','kitap','Kur’ân-ı Kerîm','الْقُرْآن','Son ilâhî kitap',[
 'Kur’an, Hz. Muhammed’e Cebrâil vasıtasıyla yirmi üç yılda indirilen son ilâhî kitaptır. Ramazan ayında, Kadir gecesinde inmeye başladı.',
 'Kendisini “hidayet”, “furkan” (hak ile bâtılı ayıran), “zikir”, “nur” ve “şifa” olarak tanıtır; Allah onu koruyacağını taahhüt etmiştir. 114 sûre ve 6236 âyettir.'],
 lem=['قُرْءان'], ana=['2:2','2:185','15:9','17:9','17:88','97:1'], ilgili=['cebrail','kadir','muhammed'])
k('tevrat','kitap','Tevrat','التَّوْراة','Mûsâ’ya verilen kitap',[
 'Tevrat, Mûsâ’ya verilen ve içinde hidayet ve nur bulunan kitaptır; peygamberler, rabbânîler ve âlimler onunla hükmederdi.',
 'Kur’an Tevrat’ı tasdik eder; ama ehl-i kitaptan bazılarının kelimeleri yerlerinden değiştirdiğini de bildirir.'],
 lem=['تَوْراة'], ana=['3:3','3:93','5:43-46','7:157','62:5'], ilgili=['musa','israilogullari'])
k('incil','kitap','İncil','الْإِنْجِيل','Îsâ’ya verilen kitap',[
 'İncil, Îsâ’ya verilen; içinde hidayet ve nur bulunan, kendinden önceki Tevrat’ı tasdik eden kitaptır.',
 'Kur’an, Hz. Muhammed’in Tevrat ve İncil’de anlatıldığını bildirir.'],
 lem=['إِنجِيل'], ana=['3:3','5:46-47','7:157','48:29','57:27'], ilgili=['isa','nasrani'])
k('zebur','kitap','Zebur','الزَّبُور','Dâvûd’a verilen kitap',[
 'Zebur Dâvûd’a verilmiştir: “Dâvûd’a Zebur’u verdik.”',
 'Kur’an, Zebur’da “Yeryüzüne sâlih kullarım vâris olacaktır” diye yazıldığını bildirir.'],
 lem=['زَبُور'], ana=['4:163','17:55','21:105'], ilgili=['davud'])
k('suhuf','kitap','Sahifeler (Suhuf)','الصُّحُف','İbrâhîm ve Mûsâ’nın sahifeleri',[
 'Kur’an, İbrâhîm’e ve Mûsâ’ya verilen sahifelerden söz eder; bunlarda kimsenin başkasının günah yükünü taşımayacağı ve insan için ancak çalıştığının olduğu yazılıdır.',
 'A‘lâ sûresi “Bu, önceki sahifelerde, İbrâhîm’in ve Mûsâ’nın sahifelerinde de vardır” diye biter.'],
 lem=['صُحُف'], ana=['53:36-41','87:18-19'], ilgili=['ibrahim','musa'])

# ---------------- ÂHİRET ----------------
k('kiyamet','ahiret','Kıyamet','الْقِيامَة','Dünyanın sonu ve büyük diriliş',[
 'Kıyamet, dünya düzeninin son bulduğu ve bütün insanların diriltildiği gündür. Kur’an o günü güneşin dürüleceği, yıldızların döküleceği, dağların atılmış yün gibi olacağı, denizlerin kaynatılacağı bir gün olarak anlatır.',
 'Vaktini yalnız Allah bilir; ansızın gelir. Kur’an onu “es-Sâ‘a”, “el-Kâria”, “el-Hâkka”, “et-Tâmme”, “es-Sâhhe”, “el-Gâşiye” gibi pek çok adla anar.'],
 lem=['قِيامَة'], ana=['75:1-15','81:1-14','82:1-5','99:1-8','101:1-11'], ilgili=['sur','hesap','cennet','cehennem'])
k('sur','ahiret','Sûr','الصُّور','Kıyamet borusu',[
 'Sûra üflenince göklerde ve yerde olanlar Allah’ın dilediği dışında düşüp ölür; sonra bir daha üflenince hepsi ayağa kalkıp bakışırlar.',
 'İslâm geleneğinde sûra üflemekle görevli meleğin İsrâfil olduğu kabul edilir.'],
 lem=['صُور'], ana=['18:99','39:68','69:13','78:18'], ilgili=['kiyamet'])
k('hesap','ahiret','Hesap ve mîzan','الْحِساب وَالْمِيزان','Amellerin tartılması',[
 'Kıyamet günü herkesin amel defteri verilir; kitabı sağından verilen kolay bir hesapla sevinçle ailesine döner, arkasından verilen ise “Keşke yok olsaydım” der.',
 'Allah kıyamet günü için adalet terazileri kuracak, hiç kimseye zerre kadar haksızlık edilmeyecektir; kimin tartıları ağır gelirse kurtuluşa erer.'],
 lem=['حِساب','مِيزان'], ana=['21:47','69:19-37','84:7-15','99:7-8','101:6-11'], ilgili=['kiyamet'])
k('cennet','ahiret','Cennet','الْجَنَّة','Mü’minlerin ebedî yurdu',[
 'Cennet, iman edip sâlih amel işleyenlerin ebedî yurdudur; altından ırmaklar akar, içinde gözlerin görmediği, kulakların işitmediği nimetler vardır. En büyük nimet Allah’ın rızasıdır.',
 'Kur’an cennetin Firdevs, Adn, Me’vâ, Naîm, Dârü’s-selâm, Dârü’l-huld gibi adlarını anar. Sütten, baldan, şaraptan ve bozulmayan sudan ırmakları vardır.'],
 lem=['جَنَّة'], ana=['47:15','55:46-78','56:10-40','76:5-22','9:72'], ilgili=['firdevs','adn','kevser','selsebil'])
k('firdevs','ahiret','Firdevs','الْفِرْدَوْس','Cennetin en yüce derecesi',[
 'Firdevs cennetlerinin, iman edip sâlih amel işleyenlere konak olacağı bildirilir.',
 'Mü’minûn sûresinin başında sayılan vasıfları taşıyan mü’minler Firdevs’e vâris olacaklardır. Hadiste cennetin en yüksek ve en ortadaki yeri olduğu bildirilir.'],
 lem=['فِرْدَوْس'], ana=['18:107','23:1-11'], ilgili=['cennet'])
k('adn','ahiret','Adn cennetleri','جَنّات عَدْن','Ebedî kalış cennetleri',[
 '“Adn” ikamet ve kalış demektir. Adn cennetlerine mü’minler, sâlih olan ataları, eşleri ve çocuklarıyla birlikte gireceklerdir; melekler her kapıdan onlara “Selâm size, sabrettiğiniz için” diyerek gireceklerdir.',
 'Kur’an’da on bir yerde anılır.'],
 lem=['عَدْن'], ana=['9:72','13:22-24','18:31','98:8'], ilgili=['cennet'])
k('kevser','ahiret','Kevser','الْكَوْثَر','Peygambere verilen bol hayır',[
 '“Şüphesiz biz sana Kevser’i verdik.” Kevser çok hayır demektir; hadislerde cennette Hz. Peygamber’e verilen bir ırmak ve havuz olduğu anlatılır.',
 'Kur’an’ın en kısa sûresi bu adı taşır.'],
 lem=['كَوْثَر'], ana=['108:1-3'], ilgili=['cennet','muhammed'])
k('selsebil','ahiret','Selsebîl','سَلْسَبِيل','Cennetteki pınar',[
 'Cennette zencefil katkılı içeceklerin sunulduğu ve “Selsebîl” diye adlandırılan bir pınar vardır.',
 'İnsan sûresi cennet ehlinin gümüş kaplar ve billur kadehlerle ağırlanmasını anlatır.'],
 lem=['سَلْسَبِيل'], ana=['76:17-18'], ilgili=['cennet'])
k('cehennem','ahiret','Cehennem','جَهَنَّم','İnkârcıların azap yurdu',[
 'Cehennem, inkâr edenlerin ve zalimlerin azap yurdudur; yakıtı insanlar ve taşlardır, başında katı ve sert melekler vardır.',
 'Kur’an cehennemin Sekar, Lezâ, Hutame, Saîr, Cahîm, Hâviye gibi adlarını anar; yedi kapısı vardır. İçindekiler kaynar su ve zakkum ile cezalandırılır.'],
 lem=['جَهَنَّم'], ana=['15:43-44','66:6','67:6-11','74:26-31','78:21-30'], ilgili=['sekar','leza','hutame','haviye','zakkum','malik'])
k('sekar','ahiret','Sekar','سَقَر','Cehennemin adlarından',[
 'Sekar, “ne olduğunu sen nereden bileceksin” denilen; ne bırakan ne de terk eden, derileri kavuran bir ateştir. Üzerinde on dokuz bekçi vardır.',
 'Mü’minler suçlulara “Sizi Sekar’a sokan nedir?” diye sorar; onlar namaz kılmadıklarını, yoksulu doyurmadıklarını ve hesap gününü yalanladıklarını söylerler.'],
 lem=['سَقَر'], ana=['54:48','74:26-48'], ilgili=['cehennem'])
k('leza','ahiret','Lezâ','لَظَى','Alevli ateş',[
 'Lezâ, deriyi kafa derisine kadar soyan, yüz çevirip malı biriktirenleri kendine çağıran alevli ateştir.',
 'Me‘âric sûresinde kıyamet gününün dehşetiyle birlikte anlatılır.'],
 lem=['لَظَى'], ana=['70:15-18','92:14'], ilgili=['cehennem'])
k('hutame','ahiret','Hutame','الْحُطَمَة','Parçalayan ateş',[
 'Hutame, arkadan çekiştirip yüze karşı ayıplayan ve mal biriktirip sayan kimsenin atılacağı, kalplere kadar işleyen, tutuşturulmuş ateştir.',
 'Hümeze sûresinde anlatılır.'],
 lem=['حُطَمَة'], ana=['104:1-9'], ilgili=['cehennem'])
k('haviye','ahiret','Hâviye','الْهاوِيَة','Uçurum ateş',[
 'Tartıları hafif gelenin yeri Hâviye’dir; “O nedir bilir misin? Kızgın bir ateştir.”',
 'Kâria sûresinde geçer.'],
 lem=['هاوِيَة'], ana=['101:8-11'], ilgili=['cehennem','hesap'])
k('zakkum','ahiret','Zakkum ağacı','شَجَرَة الزَّقُّوم','Cehennemin dibinden çıkan ağaç',[
 'Zakkum, cehennemin dibinden çıkan, tomurcukları şeytanların başları gibi olan bir ağaçtır; günahkârlar ondan yiyip karınlarını dolduracaklar.',
 'Yediklerinin karınlarda kaynar su gibi kaynayacağı bildirilir.'],
 lem=['زَقُّوم'], ana=['37:62-68','44:43-46','56:51-56'], ilgili=['cehennem'])
k('araf','ahiret','A‘râf','الْأَعْراف','Cennet ile cehennem arasındaki yüksek yer',[
 'Cennet ile cehennem arasında bir perde ve A‘râf denilen yükseltiler vardır; üzerlerinde herkesi simalarından tanıyan adamlar bulunur.',
 'Bunlar cennet ehline selâm verir, henüz girmemiş ama girmeyi umarlar. Çoğu müfessir onları iyilikleri ile kötülükleri eşit gelenler olarak açıklar. 7. sûre bu adı taşır.'],
 ana=['7:46-49'], ayet=['7:46','7:48'], ilgili=['cennet','cehennem'])
k('berzah','ahiret','Berzah','الْبَرْزَخ','Ölümle diriliş arası',[
 'Ölen inkârcı “Rabbim, beni geri gönder” der; “Hayır… önlerinde diriltilecekleri güne kadar bir berzah vardır.”',
 'Berzah iki şey arasındaki engel demektir; Kur’an’da ayrıca tatlı ve tuzlu iki deniz arasındaki engel için de kullanılır.'],
 lem=['بَرْزَخ'], ana=['23:99-100','25:53','55:19-20'], ilgili=['kiyamet'])

# ---------------- İBADETLER ----------------
k('namaz','ibadet','Namaz (salât)','الصَّلاة','Dinin direği',[
 'Namaz, mü’minler üzerine belirli vakitlerde farz kılınmış ibadettir; hayâsızlıktan ve kötülükten alıkoyar. Kur’an yaklaşık yüz yerde namazı emreder ve “ikame etmeyi” (dosdoğru, devamlı kılmayı) ister.',
 'Beş vakit namaz Mi‘rac gecesi farz kılındı. Kur’an vakitlere de işaret eder: güneşin batıya kaymasından gecenin karanlığına kadar ve sabah namazı.'],
 lem=['صَلاة'], ana=['2:43','2:238','4:103','11:114','17:78','29:45'], ilgili=['isra','cuma'])
k('zekat','ibadet','Zekât','الزَّكاة','Malın arınması',[
 'Zekât, zengin müslümanların mallarının belirli bir kısmını ihtiyaç sahiplerine vermesidir; Kur’an onu çoğunlukla namazla birlikte anar.',
 'Zekâtın verileceği sekiz sınıf Tevbe sûresinde sayılır: fakirler, yoksullar, zekât görevlileri, kalpleri ısındırılacaklar, köleler, borçlular, Allah yolundakiler ve yolcular.'],
 lem=['زَكاة'], ana=['2:43','9:60','9:103'], ilgili=['namaz'])
k('oruc','ibadet','Oruç ve Ramazan','الصِّيام','Takva için farz kılınan ibadet',[
 'Oruç, takvaya eresiniz diye sizden öncekilere farz kılındığı gibi size de farz kılındı. Ramazan, Kur’an’ın indirildiği aydır; o aya erişen oruç tutar.',
 'Hasta ve yolcu tutamadığı günleri sonra kaza eder. Fecirden geceye kadar oruç tutulur; Ramazan’ın adı Kur’an’da bir kez geçer.'],
 lem=['صِيام','صَوْم','رَمَضان'], ana=['2:183-187'], ilgili=['kadir','kuran'])
k('hac','ibadet','Hac ve umre','الْحَجّ','Kâbe’yi ziyaret ibadeti',[
 'Hac, gücü yetenlere Kâbe’yi ziyaret etmesi farz kılınmış ibadettir; İbrâhîm insanları hacca çağırmış, onlar da yaya ve binekli olarak her derin yoldan gelmişlerdir.',
 'Kur’an ihram yasaklarını, Arafat ve Meş‘ar-i Harâm’ı, kurbanı, Safâ ile Merve’yi ve umreyi anlatır. 22. sûre haccın adını taşır.'],
 lem=['حَجّ','حِجّ','عُمْرَة'], ana=['2:158','2:196-203','3:97','22:26-37'], ilgili=['kabe','arafat','safamerve','kurban'])
k('cuma','ibadet','Cuma','الْجُمُعَة','Haftalık toplu namaz',[
 '“Ey iman edenler, cuma günü namaz için çağrıldığınızda alışverişi bırakıp Allah’ı anmaya koşun.” Namaz bitince yeryüzüne dağılıp Allah’ın lütfundan rızık aramaya izin verilir.',
 '62. sûre bu adı taşır.'],
 lem=['جُمُعَة'], ana=['62:9-11'], ilgili=['namaz'])
k('kadir','ibadet','Kadir gecesi','لَيْلَة الْقَدْر','Bin aydan hayırlı gece',[
 'Kur’an Kadir gecesinde indirilmeye başlandı. Bu gece bin aydan hayırlıdır; melekler ve Rûh, Rablerinin izniyle her iş için iner. O gece tan yeri ağarıncaya kadar esenliktir.',
 'Duhân sûresinde “mübarek bir gece” diye anılır; hadislere göre Ramazan’ın son on gecesindedir.'],
 ana=['97:1-5','44:3-4'], ayet=['97:1','97:2','97:3','44:3'], ilgili=['kuran','oruc','ruh'])

# ---- eksik kalan adlar
k('vedd','kisi','Nûh kavminin putları','وَدّ، سُواع، يَغُوث، يَعُوق، نَسْر','Vedd, Suvâ‘, Yeğûs, Ye‘ûk, Nesr',[
 'Nûh kavminin ileri gelenleri “İlâhlarınızı sakın bırakmayın; Vedd’i, Suvâ‘ı, Yeğûs’u, Ye‘ûk’u ve Nesr’i bırakmayın” dediler.',
 'İbn Abbâs’tan gelen rivayete göre bunlar Nûh kavminin sâlih kişilerinin adlarıydı; ölümlerinden sonra heykelleri yapıldı ve zamanla onlara tapılmaya başlandı.'],
 lem=['وَدّ','سُواع','يَغُوث','يَعُوق','نَسْر'], ana=['71:23'], ilgili=['nuh'])
k('lat','kisi','Lât, Uzzâ ve Menât','اللّات وَالْعُزَّى وَمَناة','Mekke müşriklerinin putları',[
 'Necm sûresi Mekke müşriklerinin büyük putlarını anar: “Lât’ı, Uzzâ’yı ve üçüncüleri olan Menât’ı gördünüz mü?”',
 'Müşrikler bunları Allah’ın kızları sayıyordu; Kur’an bunların sadece kendilerinin ve atalarının koyduğu isimler olduğunu bildirir.'],
 lem=['اللّات','الْعُزَّى','مَناة'], ana=['53:19-23'], ilgili=['mekke'])
k('havari','kisi','Havârîler','الْحَوارِيُّون','Îsâ’nın yardımcıları',[
 'Îsâ, kavminin inkârını sezince “Allah yolunda yardımcılarım kim?” dedi; havârîler “Allah’ın yardımcıları biziz” diye cevap verdi.',
 'Gökten bir sofra (Mâide) inmesini istediler; 5. sûre bu adı taşır.'],
 lem=['حَوارِيّ'], ana=['3:52-53','5:111-115','61:14'], ilgili=['isa'])


# ---------------- KAYNAKLAR ----------------
MADDE = {'adem':'ÂDEM','idris':'İDRÎS','nuh':'NÛH','hud':'HÛD','salih':'SÂLİH','ibrahim':'İBRÂHİM','lut':'LÛT','ismail':'İSMÂİL','ishak':'İSHAK','yakup':'YA‘KÛB','yusuf':'YÛSUF','eyyub':'EYYÛB','suayb':'ŞUAYB','musa':'MÛSÂ','harun':'HÂRÛN','zulkifl':'ZÜLKİFL','davud':'DÂVÛD','suleyman':'SÜLEYMAN','ilyas':'İLYAS','elyesa':'ELYESA‘','yunus':'YÛNUS','zekeriyya':'ZEKERİYYÂ','yahya':'YAHYÂ','isa':'ÎSÂ','muhammed':'MUHAMMED',
 'meryem':'MERYEM','imran':'ÂL-i İMRÂN','lokman':'LOKMÂN','zulkarneyn':'ZÜLKARNEYN','uzeyr':'ÜZEYR','azer':'ÂZER','firavun':'FİRAVUN','haman':'HÂMÂN','karun':'KÂRÛN','talut':'TÂLÛT','samiri':'SÂMİRÎ','zeyd':'ZEYD b. HÂRİSE','ebuleheb':'EBÛ LEHEB','vedd':'VED','lat':'LÂT','havari':'HAVÂRÎ',
 'ad':'ÂD','semud':'SEMÛD','israilogullari':'İSRÂİLOĞULLARI','kehf':'ASHÂB-ı KEHF','fil':'ASHÂB-ı FÎL','uhdud':'ASHÂBÜ’l-UHDÛD','yecuc':'YE’CÛC ve ME’CÛC','kureys':'KUREYŞ','sebe':'SEBE’','tubba':'TÜBBA‘','ress':'ASHÂBÜ’r-RES','eyke':'ASHÂBÜ’l-EYKE','rum':'RÛM SÛRESİ','yahudi':'YAHUDİLİK','nasrani':'HIRİSTİYANLIK','sabii':'SÂBİÎLER','mecusi':'MECÛSÎ','munafik':'MÜNÂFIK','arab':'A‘RÂB',
 'mekke':'MEKKE','kabe':'KÂBE','mescidharam':'MESCİD-i HARÂM','aksa':'MESCİD-i AKSÂ','medine':'MEDİNE','misir':'MISIR','babil':'BÂBİL','tur':'TÛR','cudi':'CÛDÎ','safamerve':'SAFÂ ve MERVE','arafat':'ARAFAT','irem':'İREM','ahkaf':'AHKAF','hicr':'HİCR','medyen':'MEDYEN',
 'tufan':'TÛFAN','ibrahim-ates':'İBRÂHİM','kurban':'KURBAN','deniz':'MÛSÂ','buzagi':'İCL','bakara':'BAKARA SÛRESİ','hizir-yolculuk':'HIZIR','isra':'İSRÂ','hicret':'HİCRET','kible':'KIBLE','bedir':'BEDİR GAZVESİ','uhud':'UHUD GAZVESİ','hendek':'HENDEK GAZVESİ','fetih':'HUDEYBİYE ANTLAŞMASI','huneyn':'HUNEYN GAZVESİ','tebuk':'TEBÛK GAZVESİ','ifk':'İFK HADİSESİ',
 'melek':'MELEK','cebrail':'CEBRÂİL','mikail':'MÎKÂİL','harut':'HÂRÛT ve MÂRÛT','malik':'CEHENNEM','cin':'CİN','iblis':'İBLÎS','ruh':'RUH',
 'kuran':'KUR’ÂN-ı KERÎM','tevrat':'TEVRAT','incil':'İNCİL','zebur':'ZEBÛR','suhuf':'SUHUF',
 'kiyamet':'KIYAMET','sur':'SÛR','hesap':'HESAP','cennet':'CENNET','firdevs':'FİRDEVS','adn':'CENNET','kevser':'KEVSER','selsebil':'CENNET','cehennem':'CEHENNEM','sekar':'CEHENNEM','leza':'CEHENNEM','hutame':'CEHENNEM','haviye':'CEHENNEM','zakkum':'ZAKKUM','araf':'A‘RÂF','berzah':'BERZAH',
 'namaz':'NAMAZ','zekat':'ZEKÂT','oruc':'ORUÇ','hac':'HAC','cuma':'CUMA','kadir':'KADİR GECESİ'}
EK = {'isra':['Buhârî, “Salât”, 1 (beş vakit namazın Mi‘rac gecesi farz kılınması)'],
 'ismail':['Buhârî, “Enbiyâ”, 9 (Hâcer, İsmâil ve Zemzem)'],'ibrahim':['Buhârî, “Enbiyâ”, 9 (Hâcer, İsmâil ve Zemzem)'],
 'hizir-yolculuk':['Buhârî, “Tefsîr”, 18 (Kehf sûresi; kulun adının Hızır olduğu)'],
 'vedd':['Buhârî, “Tefsîr”, 71 (İbn Abbâs’ın Vedd, Suvâ‘, Yeğûs, Ye‘ûk ve Nesr hakkındaki sözü)'],
 'kevser':['Müslim, “Salât”, 53 (Kevser’in cennette bir ırmak olduğu)'],'firdevs':['Buhârî, “Cihâd”, 4 (Firdevs’in cennetin en yüksek ve ortası olduğu)'],
 'kadir':['Buhârî, “Leyletü’l-kadr”, 2-3 (Ramazan’ın son on gecesinde aranması)'],'hicr':['Buhârî, “Megâzî”, 81 (Tebük seferinde Hicr’den geçiş)'],
 'kible':['Buhârî, “Îmân”, 30 (Kudüs’e doğru on altı-on yedi ay namaz kılınması)'],'ebuleheb':['Buhârî, “Tefsîr”, 111 (Safâ tepesindeki uyarı)'],
 'mecusi':['Buhârî, “Cizye”, 1 (Mecûsîlerden cizye alınması)'],'fil':['İbn Hişâm, es-Sîretü’n-nebeviyye (Fil vak‘ası ve Fil yılı)']}
SIYER = {'muhammed','hicret','kible','bedir','uhud','hendek','fetih','huneyn','tebuk','ifk','isra','zeyd','ebuleheb','munafik','medine','mekke','kureys','fil','lat','arab','yahudi'}
KISAS = {'peygamber','kisi','kavim'} 
for x in K:
    kk = []
    if x['ana']: kk.append('Kur’ân-ı Kerîm: ' + ', '.join(x['ana']))
    if x['id'] in MADDE: kk.append(f'TDV İslâm Ansiklopedisi, “{MADDE[x["id"]]}” maddesi')
    if x['id'] in SIYER: kk.append('İbn Hişâm, es-Sîretü’n-nebeviyye')
    elif x['kat'] in KISAS or x['kat'] in ('olay', 'yer'): kk.append('İbn Kesîr, Kısasü’l-enbiyâ ve Tefsîrü’l-Kur’âni’l-azîm')
    elif x['kat'] in ('gayb', 'ahiret', 'kitap', 'ibadet'): kk.append('İbn Kesîr, Tefsîrü’l-Kur’âni’l-azîm (ilgili âyetlerin tefsiri)')
    kk += [e for e in EK.get(x['id'], []) if e not in kk]
    x['kaynak'] = kk

import json, os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
NF = lambda x: unicodedata.normalize('NFC', x)
L = json.load(open(os.path.join(HERE, '..', '..', 'data', 'kk', 'lemma.json')))
idx = {NF(x[0]): i for i, x in enumerate(L)}
def aralik(r):
    s, a = r.split(':')
    if '-' in a:
        b, e = map(int, a.split('-')); return [f'{s}:{i}' for i in range(b, e + 1)]
    return [r]
eks = []
for x in K:
    lem = []
    for l in x['lem']:
        i = idx.get(NF(l))
        if i is None: eks.append((x['id'], l))
        else: lem.append(i)
    x['lem'] = lem
    x['ayet'] = sorted({y for r in x['ayet'] for y in aralik(r)}, key=lambda r: tuple(map(int, r.split(':'))))
    if not x['diger']: del x['diger']
ids = {x['id'] for x in K}
for x in K:
    bad = [r for r in x['ilgili'] if r not in ids]
    if bad: eks.append((x['id'], 'ilgili:' + ','.join(bad)))
    x['ilgili'] = [r for r in x['ilgili'] if r in ids]
json.dump({'kat': [{'id': a, 'ad': b} for a, b in KAT], 'k': K}, open(os.path.join(HERE, '..', '..', 'data', 'kk', 'kavram.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(K), 'kavram; çözülemeyen:', eks)
