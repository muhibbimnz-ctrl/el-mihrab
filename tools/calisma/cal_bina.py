import json
from kloz import kloz
FE = 'fetha|fethalı|üstün|fethali'
DA = 'damme|dammeli|ötre|ötreli'
KE = 'kesre|kesreli|esre|esreli'
U = []

U.append({"ad": "Sülâsî mücerred: altı bâb", "ar": "الثلاثي المجرد", "bolum": 0,
 "hedef": ["Altı bâbı vezin, misal ve alâmetiyle saymak", "Bir fiilin bâbını mâzî ve muzâri‘ harekesinden bulmak", "Müteaddî ile lâzımı ayırmak"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Kâideler", "p": [
    "Binâ’ya göre tasrîf bâbları otuz beştir; altısı sülâsî mücerred içindir. Bir bâbın **alâmeti**, ayn’ül-fiilin mâzîdeki ve muzâri‘deki harekesidir."],
   "tablo": [["Bâb", "Vezin", "Misal", "Mâzîde ayn", "Muzâri‘de ayn"], ["1", "فَعَلَ يَفْعُلُ", "نَصَرَ يَنْصُرُ", "fetha", "damme"], ["2", "فَعَلَ يَفْعِلُ", "ضَرَبَ يَضْرِبُ", "fetha", "kesre"], ["3", "فَعَلَ يَفْعَلُ", "فَتَحَ يَفْتَحُ", "fetha", "fetha"], ["4", "فَعِلَ يَفْعَلُ", "عَلِمَ يَعْلَمُ", "kesre", "fetha"], ["5", "فَعُلَ يَفْعُلُ", "حَسُنَ يَحْسُنُ", "damme", "damme"], ["6", "فَعِلَ يَفْعِلُ", "حَسِبَ يَحْسِبُ", "kesre", "kesre"]],
   "kaide": ["Üçüncü bâbda (فَتَحَ) ayn’ül-fiil ya da lâm’ül-fiil **boğaz harflerinden** biridir: «ح خ ع غ ه ء».",
             "Beşinci bâb (حَسُنَ) yalnız **lâzım** gelir; diğer beş bâb çoğunlukla müteaddî, bazen lâzımdır."],
   "istisna": ["«أَبَى يَأْبَى» boğaz harfi olmadan üçüncü bâbdan gelmiştir; şâzdır (Maksûd)."]},
  {"tip": "ornek", "fiiller": [["خَرَجَ يَخْرُجُ", "çıktı", "1. bâb · lâzım"], ["جَلَسَ يَجْلِسُ", "oturdu", "2. bâb · lâzım"], ["ذَهَبَ يَذْهَبُ", "gitti", "3. bâb · lâzım"], ["خَافَ يَخَافُ", "korktu (aslı خَوِفَ)", "4. bâb · lâzım"], ["شَرُفَ يَشْرُفُ", "şerefli oldu", "5. bâb · lâzım"], ["نَعِمَ يَنْعِمُ", "refaha erdi", "6. bâb · lâzım"]]},
  {"tip": "tablo", "baslik": "Bâb tablosunu doldurun", "yon": "Arapça kutulara kelimeyi, Türkçe kutulara «fetha / kesre / damme» yazın.",
   "satirlar": [["Bâb", "Mâzî", "Muzâri‘", "Mâzîde ayn", "Muzâri‘de ayn"],
     ["1", "نَصَرَ", "?يَنْصُرُ", "fetha", "?" + DA],
     ["2", "ضَرَبَ", "يَضْرِبُ", "?" + FE, "?" + KE],
     ["3", "فَتَحَ", "?يَفْتَحُ", "fetha", "?" + FE],
     ["4", "?عَلِمَ", "يَعْلَمُ", "?" + KE, "fetha"],
     ["5", "حَسُنَ", "?يَحْسُنُ", "damme", "?" + DA],
     ["6", "حَسِبَ", "يَحْسِبُ", "?" + KE, "?" + KE]]},
  {"tip": "eslestir", "baslik": "Fiili bâbıyla eşleştirin",
   "ciftler": [["دَخَلَ يَدْخُلُ", "1. bâb (نَصَرَ)"], ["غَسَلَ يَغْسِلُ", "2. bâb (ضَرَبَ)"], ["قَرَأَ يَقْرَأُ", "3. bâb (فَتَحَ)"], ["فَرِحَ يَفْرَحُ", "4. bâb (عَلِمَ)"], ["قَرُبَ يَقْرُبُ", "5. bâb (حَسُنَ)"], ["وَرِثَ يَرِثُ", "6. bâb (حَسِبَ)"]]},
  {"tip": "sec", "maddeler": [
    {"s": "Hangisi boğaz harflerinden değildir?", "k": ["ح", "ع", "ق", "ه"], "d": 2, "a": "Boğaz harfleri: «ء ه ع ح غ خ». «ق» dil kökünden çıkar."},
    {"s": "«نَصَرَ زَيْدٌ عَمْرًا» cümlesindeki fiil nasıldır?", "k": ["Lâzım", "Müteaddî", "Meçhûl", "Mezîd"], "d": 1, "a": "Fiil mef‘ûlün bihe («عَمْرًا») geçmiştir."},
    {"s": "«خَرَجَ زَيْدٌ» cümlesindeki fiil nasıldır?", "k": ["Müteaddî", "Lâzım", "Rubâî", "Mehmûz"], "d": 1, "a": "Fiil fâilde kalmış, mef‘ûle geçmemiştir."},
    {"s": "«قَرَأَ يَقْرَأُ» hangi şartla üçüncü bâbdandır?", "k": ["Fâ’ü’l-fiil boğaz harfi", "Lâm’ül-fiil boğaz harfi (ء)", "Ayn’ül-fiil illetli", "Mâzîsi kesreli"], "d": 1, "a": "Şart ayn veya lâmda boğaz harfi bulunmasıdır; burada lâm hemzedir."}]},
  {"tip": "dy", "maddeler": [
    {"s": "Beşinci bâb (فَعُلَ يَفْعُلُ) her zaman lâzımdır.", "d": True, "a": "Binâ: “Binâsı ancak lâzım olur.”"},
    {"s": "Fetaha bâbında boğaz harfi mâzînin birinci harfinde bulunmalıdır.", "d": False, "a": "Şart, ayn’ül-fiilde veya lâm’ül-fiilde olmasıdır."},
    {"s": "Altıncı bâb (حَسِبَ يَحْسِبُ) fiilleri azdır.", "d": True, "a": "İzzî bunları şâz sayar: hasibe, varise, vemika…"}]}
 ]})

U.append({"ad": "Sülâsî mezîd: on iki bâb", "ar": "الثلاثي المزيد فيه", "bolum": 1,
 "hedef": ["On iki bâbı üç nevi hâlinde (bir, iki, üç harf ziyade) saymak", "Mâzî – muzâri‘ – masdar üçlüsünü kurmak", "Her bâbın ağırlıklı mânâsını bilmek"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Kâideler", "p": [
    "Sülâsî mezîd üç nevidir: **bir harf** ziyade (3 bâb), **iki harf** ziyade (5 bâb), **üç harf** ziyade (4 bâb)."],
   "tablo": [["Nevi", "Bâb", "Misal", "Mânâsı"], ["1 harf", "إِفْعَال", "أَكْرَمَ", "ta‘diye"], ["", "تَفْعِيل", "فَرَّحَ", "teksîr (çokluk)"], ["", "مُفَاعَلَة", "قَاتَلَ", "müşâreket (iki kişi)"], ["2 harf", "اِنْفِعَال", "اِنْكَسَرَ", "mutâvaat"], ["", "اِفْتِعَال", "اِجْتَمَعَ", "mutâvaat"], ["", "اِفْعِلَال", "اِحْمَرَّ", "renk-ayıpta mübalağa"], ["", "تَفَعُّل", "تَكَلَّمَ", "tekellüf"], ["", "تَفَاعُل", "تَبَاعَدَ", "müşâreket (iki ve daha çok)"], ["3 harf", "اِسْتِفْعَال", "اِسْتَخْرَجَ", "ta‘diye, talep"], ["", "اِفْعِيعَال", "اِعْشَوْشَبَ", "mübalağa"], ["", "اِفْعِوَّال", "اِجْلَوَّذَ", "mübalağa"], ["", "اِفْعِيلَال", "اِحْمَارَّ", "daha ileri mübalağa"]],
   "kaide": ["**Mutâvaat**: müteaddî fiilin eseri, onun mef‘ûlünde meydana gelir: «كَسَرْتُ الزُّجَاجَ فَانْكَسَرَ» – camı kırdım, o da kırıldı."]},
  {"tip": "tablo", "baslik": "Mâzî – muzâri‘ – masdar", "yon": "Eksik kalıpları yazın. Hareke koymasanız da kabul edilir.",
   "satirlar": [["Mâzî", "Muzâri‘", "Masdar"],
     ["أَكْرَمَ", "?يُكْرِمُ", "?إِكْرَامًا"], ["فَرَّحَ", "يُفَرِّحُ", "?تَفْرِيحًا"], ["قَاتَلَ", "?يُقَاتِلُ", "مُقَاتَلَةً"],
     ["اِنْكَسَرَ", "?يَنْكَسِرُ", "?اِنْكِسَارًا"], ["اِجْتَمَعَ", "يَجْتَمِعُ", "?اِجْتِمَاعًا"], ["اِحْمَرَّ", "?يَحْمَرُّ", "اِحْمِرَارًا"],
     ["تَكَلَّمَ", "?يَتَكَلَّمُ", "?تَكَلُّمًا"], ["تَبَاعَدَ", "يَتَبَاعَدُ", "?تَبَاعُدًا"], ["اِسْتَخْرَجَ", "?يَسْتَخْرِجُ", "?اِسْتِخْرَاجًا"]]},
  {"tip": "tahlil", "baslik": "Fiilin bâbını ve mânâsını bulun", "maddeler": [
    {"k": "اِسْتَغْفَرَ", "alan": [["Bâb", ["if‘âl", "ifti‘âl", "istif‘âl", "tefa‘‘ul"], 2], ["Ziyade", ["1 harf", "2 harf", "3 harf"], 2], ["Mânâ", ["talep", "mutâvaat", "müşâreket", "teksîr"], 0]], "a": "«ا س ت» ziyadesi: istif‘âl; “mağfiret diledi” – talep."},
    {"k": "اِنْقَطَعَ", "alan": [["Bâb", ["infi‘âl", "ifti‘âl", "if‘ilâl", "if‘âl"], 0], ["Ziyade", ["1 harf", "2 harf", "3 harf"], 1], ["Mânâ", ["talep", "mutâvaat", "müşâreket", "teksîr"], 1]], "a": "«قَطَعْتُهُ فَانْقَطَعَ» – kestim, kesildi."},
    {"k": "تَصَالَحَ", "alan": [["Bâb", ["tefa‘‘ul", "tefâ‘ul", "mufâ‘ale", "ifti‘âl"], 1], ["Ziyade", ["1 harf", "2 harf", "3 harf"], 1], ["Mânâ", ["talep", "mutâvaat", "müşâreket", "tekellüf"], 2]], "a": "Başta «ت», fâ ile ayn arasında elif: tefâ‘ul; karşılıklı barıştılar."},
    {"k": "طَوَّفَ", "alan": [["Bâb", ["tef‘îl", "if‘âl", "mufâ‘ale", "tefa‘‘ul"], 0], ["Ziyade", ["1 harf", "2 harf", "3 harf"], 0], ["Mânâ", ["teksîr", "mutâvaat", "müşâreket", "talep"], 0]], "a": "Binâ’nın örneği: «طَوَّفَ زَيْدٌ الْكَعْبَةَ» – çokça tavaf etti."},
    {"k": "جَاهَدَ", "alan": [["Bâb", ["tef‘îl", "if‘âl", "mufâ‘ale", "tefâ‘ul"], 2], ["Ziyade", ["1 harf", "2 harf", "3 harf"], 0], ["Mânâ", ["teksîr", "mutâvaat", "müşâreket", "talep"], 2]], "a": "Fâ ile ayn arasına elif: mufâ‘ale."}]},
  {"tip": "bosluk", "maddeler": [
    {"s": "Bir harf ziyadeli bâblar ___ tanedir.", "c": "3|üç"},
    {"s": "İki harf ziyadeli bâblar ___ tanedir.", "c": "5|beş"},
    {"s": "Üç harf ziyadeli bâblar ___ tanedir.", "c": "4|dört"},
    {"s": "«اِحْمَرَّ»dan daha mübalağalı kızarma için ___ denir.", "c": "اِحْمَارَّ"}]},
  {"tip": "acik", "maddeler": [
    {"s": "«جَمَعْتُ الْإِبِلَ فَاجْتَمَعَتْ» cümlesinde mutâvaatı kendi cümlenizle açıklayın.", "c": "Develeri toplamak müteaddî bir iştir; onun eseri develerde görülür: “toplandılar”. İfti‘âl bâbı bu eseri bildirir."}]}
 ]})

U.append({"ad": "Rubâî mücerred ve mülhakları", "ar": "الرباعي المجرد وملحقاته", "bolum": 2,
 "hedef": ["«دَحْرَجَ» bâbını çekmek", "Altı mülhak bâbı ziyade harfinin yeriyle tanımak", "İlhâkın ne demek olduğunu söylemek"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Kâideler", "p": ["Rubâî mücerredin tek bâbı vardır: «فَعْلَلَ يُفَعْلِلُ فَعْلَلَةً وَفِعْلَالًا» – «دَحْرَجَ يُدَحْرِجُ دَحْرَجَةً وَدِحْرَاجًا». Bütün harfleri asıldır."],
   "kaide": ["Rubâî fiillerde muzâraat harfi **dammeli** olur: «يُدَحْرِجُ».", "**İlhâk**: bir harf ziyade edilerek sülâsî kök rubâî vezne sokulur; mülhakın masdarı mülhakun bihin masdarıyla aynı vezindedir."]},
  {"tip": "ornek", "fiiller": [["حَوْقَلَ", "ihtiyarlayıp zayıfladı", "lâzım"], ["بَيْطَرَ", "yardı (baytarlık etti)", "müteaddî"], ["جَهْوَرَ", "sesini yükseltti", "müteaddî"], ["عَثْيَرَ", "toz kaldırdı", "lâzım"], ["جَلْبَبَ", "cilbâb giydirdi", "müteaddî"], ["سَلْقَى", "sırtüstü yatırdı", "müteaddî"]]},
  {"tip": "eslestir", "baslik": "Ziyade harfinin yeri", "ciftler": [["حَوْقَلَ", "Fâ ile ayn arasında vâv"], ["بَيْطَرَ", "Fâ ile ayn arasında yâ"], ["جَهْوَرَ", "Ayn ile lâm arasında vâv"], ["عَثْيَرَ", "Ayn ile lâm arasında yâ"], ["جَلْبَبَ", "Sonda lâm’ül-fiilin tekrarı"], ["سَلْقَى", "Sonda yâ"]]},
  {"tip": "tablo", "baslik": "Çekim üçlüsü", "satirlar": [["Mâzî", "Muzâri‘", "Masdar"], ["دَحْرَجَ", "?يُدَحْرِجُ", "?دَحْرَجَةً|دِحْرَاجًا"], ["حَوْقَلَ", "?يُحَوْقِلُ", "حَوْقَلَةً"], ["بَيْطَرَ", "يُبَيْطِرُ", "?بَيْطَرَةً|بِيطَارًا"], ["جَلْبَبَ", "?يُجَلْبِبُ", "جَلْبَبَةً"]]},
  {"tip": "dy", "maddeler": [
    {"s": "Rubâî mücerredin bütün harfleri asıldır.", "d": True},
    {"s": "«يُدَحْرِجُ» kelimesinde muzâraat harfi fethalıdır.", "d": False, "a": "Rubâîde muzâraat harfi dammelidir."},
    {"s": "Mülhak ile mülhakun bihin masdarları aynı vezindedir.", "d": True, "a": "«حَوْقَلَةً» – «دَحْرَجَةً»."}]}
 ]})

U.append({"ad": "Rubâî mezîd ve mülhakları", "ar": "الرباعي المزيد فيه", "bolum": 3,
 "hedef": ["Üç rubâî mezîd bâbını saymak", "Mülhakları ait oldukları bâba bağlamak", "İlhâkın kelime başında olmadığını göstermek"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Kâideler", "tablo": [["Bâb", "Misal", "Ziyade", "Mânâ"], ["تَفَعْلُل", "تَدَحْرَجَ", "başta «ت»", "mutâvaat"], ["اِفْعِنْلَال", "اِحْرَنْجَمَ", "hemze + «ن»", "mutâvaat"], ["اِفْعِلَّال", "اِقْشَعَرَّ", "hemze + son lâmın tekrarı", "mübalağa"]],
   "kaide": ["İlhâk kelimenin başında olmaz; ortasında veya sonunda olur. «تَجَلْبَبَ»de ilhâkı sağlayan «ب»nin tekrarıdır; «ت» mutâvaat içindir."]},
  {"tip": "tablo", "baslik": "Çekim üçlüsü", "satirlar": [["Mâzî", "Muzâri‘", "Masdar"], ["تَدَحْرَجَ", "?يَتَدَحْرَجُ", "?تَدَحْرُجًا"], ["اِحْرَنْجَمَ", "يَحْرَنْجِمُ", "?اِحْرِنْجَامًا"], ["اِقْشَعَرَّ", "?يَقْشَعِرُّ", "اِقْشِعْرَارًا"], ["تَشَيْطَنَ", "?يَتَشَيْطَنُ", "?تَشَيْطُنًا"]]},
  {"tip": "eslestir", "baslik": "Mülhakı bâbına bağlayın", "ciftler": [["تَجَلْبَبَ", "تَدَحْرَجَ"], ["تَجَوْرَبَ", "تَدَحْرَجَ"], ["تَرَهْوَكَ", "تَدَحْرَجَ"], ["اِقْعَنْسَسَ", "اِحْرَنْجَمَ"], ["اِسْلَنْقَى", "اِحْرَنْجَمَ"], ["جَلْبَبَ", "دَحْرَجَ"]]},
  {"tip": "sec", "maddeler": [
    {"s": "«دَحْرَجْتُ الْحَجَرَ فَتَدَحْرَجَ» cümlesinde «تَدَحْرَجَ» hangi mânâdadır?", "k": ["Mübalağa", "Mutâvaat", "Talep", "Müşâreket"], "d": 1},
    {"s": "«اِقْشَعَرَّ جِلْدُهُ» ne bildirir?", "k": ["Hafif ürperme", "Çok ürperme (mübalağa)", "Ürpertme (ta‘diye)", "Karşılıklı ürperme"], "d": 1, "a": "Biraz ürperince «قَشْعَرَ», çok ürperince «اِقْشَعَرَّ»."}]}
 ]})

U.append({"ad": "Sekiz kısım ve yedi kısım", "ar": "الأقسام الثمانية والسبعة", "bolum": 4,
 "hedef": ["Fiili sâlim / gayr-i sâlim ve mücerred / mezîd olarak sınıflamak", "Yedi kısmı (sahih, misâl, ecvef, nâkıs, lefîf, muzâ‘af, mehmûz) tanımak", "İdgâmın üç hâlini ayırmak"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Kâideler", "tablo": [["Kısım", "Tanım", "Misal"], ["Sahih", "İllet harfi, hemze ve tad‘îf yok", "نَصَرَ"], ["Misâl", "Fâ’ü’l-fiil illetli", "وَعَدَ، يَسَرَ"], ["Ecvef", "Ayn’ül-fiil illetli", "قَالَ، بَاعَ"], ["Nâkıs", "Lâm’ül-fiil illetli", "غَزَا، رَمَى"], ["Lefîf-i makrûn", "Ayn ve lâm illetli", "طَوَى"], ["Lefîf-i mefrûk", "Fâ ve lâm illetli", "وَقَى"], ["Muzâ‘af", "Ayn ve lâm aynı cins", "مَدَّ"], ["Mehmûz", "Aslî harflerden biri hemze", "أَخَذَ، سَأَلَ، قَرَأَ"]],
   "kaide": ["İdgâm **vâcib**: iki harf harekeli ya da birincisi sâkin ikincisi harekeli – «مَدَّ يَمُدُّ». **Câiz**: birincisi harekeli, ikincisi cezmle sâkin – «لَمْ يَمُدَّ / لَمْ يَمْدُدْ». **Mümteni‘**: ikincisi aslen sâkin – «مَدَدْتُ»."]},
  {"tip": "tahlil", "baslik": "Fiilin kısmını bulun", "maddeler": [
    {"k": "وَعَدَ", "alan": [["Kısım", ["Sahih", "Misâl", "Ecvef", "Nâkıs"], 1], ["İllet nerede", ["Fâ", "Ayn", "Lâm", "Yok"], 0]]},
    {"k": "قَالَ", "alan": [["Kısım", ["Misâl", "Ecvef", "Nâkıs", "Muzâ‘af"], 1], ["İllet nerede", ["Fâ", "Ayn", "Lâm", "Yok"], 1]], "a": "Aslı «قَوَلَ»."},
    {"k": "رَمَى", "alan": [["Kısım", ["Misâl", "Ecvef", "Nâkıs", "Lefîf"], 2], ["İllet nerede", ["Fâ", "Ayn", "Lâm", "Yok"], 2]], "a": "Aslı «رَمَيَ»."},
    {"k": "وَقَى", "alan": [["Kısım", ["Lefîf-i makrûn", "Lefîf-i mefrûk", "Nâkıs", "Misâl"], 1], ["İllet nerede", ["Fâ ve lâm", "Ayn ve lâm", "Fâ ve ayn", "Lâm"], 0]]},
    {"k": "طَوَى", "alan": [["Kısım", ["Lefîf-i makrûn", "Lefîf-i mefrûk", "Ecvef", "Misâl"], 0], ["İllet nerede", ["Fâ ve lâm", "Ayn ve lâm", "Fâ ve ayn", "Lâm"], 1]]},
    {"k": "سَأَلَ", "alan": [["Kısım", ["Sahih", "Mehmûz", "Muzâ‘af", "Ecvef"], 1], ["Hemze nerede", ["Fâ", "Ayn", "Lâm"], 1]]}]},
  {"tip": "eslestir", "baslik": "Sekiz kısım", "ciftler": [["كَرُمَ", "Sülâsî mücerred sâlim"], ["وَعَدَ", "Sülâsî mücerred gayr-i sâlim"], ["دَحْرَجَ", "Rubâî mücerred sâlim"], ["وَسْوَسَ", "Rubâî mücerred gayr-i sâlim"], ["أَكْرَمَ", "Sülâsî mezîd sâlim"], ["أَوْعَدَ", "Sülâsî mezîd gayr-i sâlim"], ["تَدَحْرَجَ", "Rubâî mezîd sâlim"], ["تَوَسْوَسَ", "Rubâî mezîd gayr-i sâlim"]]},
  {"tip": "ilal", "baslik": "«مَدَّ» nasıl oldu?", "adimlar": [["مَدَدَ", "Asıl vezin «فَعَلَ»", "مَدَدَ"], ["مَدَدَ", "Birinci dâlin harekesi atıldı", "مَدْدَ"], ["مَدْدَ", "Sâkin dâl ikincisine idgâm edildi", "?مَدَّ"]]},
  {"tip": "sec", "maddeler": [
    {"s": "Hangisinde idgâm mümteni‘dir?", "k": ["مَدَّ", "يَمُدُّ", "مَدَدْتُ", "مُدَّ"], "d": 2, "a": "İkinci dâl, zamir eki yüzünden aslen sâkindir; idgâm olmaz."}]}
 ]})

KL = {0: [('الحلق',), ('لازما',)], 1: [('المطاوعه',), ('للتكثير',), ('التكلف',)], 2: [('اتحاد',)], 3: [('الالحاق',)], 4: [('مثال',), ('اجوف',), ('ناقص',), ('مضاعف',), ('مهموز',)]}
for i, u in enumerate(U):
    u["etkinlik"].append({"tip": "bosluk", "ar": True, "baslik": "Metinden boşluk doldurma", "yon": "Binâ’nın kendi ibaresi. Eksik kelimeyi yazın.", "kay": "Binâ, " + u["ar"], "maddeler": [kloz('bina', i, *a) for a in KL[i]]})

json.dump({"id": "bina", "baslik": "Binâ Çalışma Kitabı", "giris": "Her ünite Binâ’nın bir bölümüne karşılık gelir: önce kâideler ve örnek fiiller, sonra tablo, eşleştirme, tahlil ve i‘lâl alıştırmaları. Arapça kutulara harekesiz yazsanız da kabul edilir.", "uniteler": U},
          open('../../data/kitap/calisma/bina.json', 'w'), ensure_ascii=False, indent=1)
print('ok', len(U))
