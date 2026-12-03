import json
F = 'fetha|fethalı|üstün'
U = []

U.append({"ad": "Kök, vezin ve Emsile-i muhtelife", "ar": "الأمثلة المختلفة",
 "hedef": ["Kelimenin kökünü ve **fâ – ayn – lâm** harflerini bulmak", "Emsile-i muhtelife satırını ezbere söylemek", "Her kalıbın adını tanımak"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Hatırla", "p": [
    "Arapçada fiillerin çoğu üç aslî harften kurulur. Sarfçılar bu harfleri «ف ع ل» ile ölçer: birinci harf **fâ’ü’l-fiil**, ikincisi **ayn’ül-fiil**, üçüncüsü **lâm’ül-fiil**.",
    "«نَصَرَ» fiilinde «ن» fâ’ü’l-fiil, «ص» ayn’ül-fiil, «ر» lâm’ül-fiildir. Vezni «فَعَلَ»dir.",
    "Emsile-i muhtelife, bir kökten çıkan bütün kalıpların ilk sîgalarını tek satırda sayar. Bu satırı ezberleyen, her sâlim kökü aynı yoldan çekebilir."],
   "tablo": [["Kalıp", "Örnek", "Anlamı"], ["Mâzî", "نَصَرَ", "yardım etti"], ["Muzâri‘", "يَنْصُرُ", "yardım eder"], ["Masdar", "نَصْرًا", "yardım etmek"], ["İsm-i fâil", "نَاصِرٌ", "yardım eden"], ["İsm-i mef‘ûl", "مَنْصُورٌ", "yardım edilen"]]},
  {"tip": "tablo", "baslik": "Harfleri ayırın", "yon": "Her fiilin fâ, ayn ve lâm harfini yazın (harekesiz yazabilirsiniz).",
   "satirlar": [["Fiil", "Fâ’ü’l-fiil", "Ayn’ül-fiil", "Lâm’ül-fiil"], ["كَتَبَ", "?ك", "?ت", "?ب"], ["عَلِمَ", "?ع", "?ل", "?م"], ["جَلَسَ", "?ج", "?ل", "?س"], ["ذَهَبَ", "?ذ", "?ه", "?ب"], ["فَتَحَ", "?ف", "?ت", "?ح"]]},
  {"tip": "bosluk", "baslik": "Emsile-i muhtelife satırını tamamlayın", "yon": "Ezberden yazın; hareke koymasanız da kabul edilir.",
   "maddeler": [
    {"s": "«نَصَرَ يَنْصُرُ» ___", "c": "نَصْرًا", "ipucu": "masdar"},
    {"s": "«فَهُوَ» ___", "c": "نَاصِرٌ", "ipucu": "ism-i fâil"},
    {"s": "«وَذَاكَ» ___", "c": "مَنْصُورٌ", "ipucu": "ism-i mef‘ûl"},
    {"s": "«لَمْ» ___ «لَمْ يُنْصَرْ»", "c": "يَنْصُرْ", "ipucu": "cahd"},
    {"s": "«لَا يَنْصُرُ لَا يُنْصَرُ مَا نَصَرَ مَا نُصِرَ لَنْ يَنْصُرَ لَنْ يُنْصَرَ» — emr-i hâzır: ___", "c": "اُنْصُرْ"},
    {"s": "Nehiy: «لَا» ___", "c": "تَنْصُرْ"},
    {"s": "Ism-i zaman ve mekân: ___", "c": "مَنْصَرٌ"},
    {"s": "Ism-i âlet: ___", "c": "مِنْصَرٌ|مِنْصَرَةٌ|مِنْصَارٌ"},
    {"s": "Ism-i tafdîl: ___", "c": "أَنْصَرُ"},
    {"s": "Fiil-i teaccüb: «مَا» ___", "c": "أَنْصَرَهُ"}]},
  {"tip": "eslestir", "baslik": "Kalıbı adıyla eşleştirin",
   "ciftler": [["يَنْصُرُ", "Muzâri‘"], ["مَا نَصَرَ", "Mâzî menfî"], ["لَمْ يَنْصُرْ", "Cahd"], ["لَنْ يَنْصُرَ", "Nefy-i istikbâl (len)"], ["لَا تَنْصُرْ", "Nehiy"], ["اُنْصُرْ", "Emr-i hâzır"], ["لِيَنْصُرْ", "Emr-i gâib"], ["مَنْصُورٌ", "İsm-i mef‘ûl"], ["مِنْصَرٌ", "İsm-i âlet"], ["أَنْصَرُ", "İsm-i tafdîl"]]},
  {"tip": "dy", "maddeler": [
    {"s": "«نَصَرَ» fiilinde «ص» lâm’ül-fiildir.", "d": False, "a": "«ص» ikinci harftir; ayn’ül-fiildir. Lâm’ül-fiil «ر»dir."},
    {"s": "Emsile-i muhtelife her kalıbın yalnız ilk sîgasını verir.", "d": True, "a": "Bütün sîgalar Emsile-i muttaride’de bölüm bölüm çekilir."},
    {"s": "«مَنْصُورٌ» ism-i fâildir.", "d": False, "a": "«مَفْعُولٌ» vezninde olduğu için ism-i mef‘ûldür; ism-i fâil «نَاصِرٌ»dır."},
    {"s": "«لَنْ» muzâri‘yi nasbeder ve gelecekte olumsuzluk bildirir.", "d": True, "a": "«لَنْ يَنْصُرَ»: asla yardım etmeyecek."}]}
 ]})

U.append({"ad": "Mâzî: on dört sîga", "ar": "الفعل الماضي",
 "hedef": ["Mâzînin on dört sîgasını ekleriyle çekmek", "Verilen kelimenin sîgasını tanımak", "Ma‘lûm ile meçhûlü ayırmak"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Hatırla", "p": [
    "Mâzî, geçmiş zamanda olmuş işi bildirir. On dört sîga: üç gâib, üç gâibe, üç muhâtab, üç muhâtaba ve iki mütekellim.",
    "Sîga ekleri: «ـَ ـَا ـُوا ـَتْ ـَتَا ـْنَ ـْتَ ـْتُمَا ـْتُمْ ـْتِ ـْتُمَا ـْتُنَّ ـْتُ ـْنَا».",
    "Meçhûl mâzîde ilk harf dammeli, sondan bir önceki harf kesreli olur: «نَصَرَ → نُصِرَ»."]},
  {"tip": "cekim", "baslik": "«ضَرَبَ» mâzîsini tamamlayın", "kok": "ضرب", "bab": 2, "bolum": "mazi", "bos": [2, 3, 5, 6, 8, 9, 11, 12, 14]},
  {"tip": "cekim", "baslik": "«عَلِمَ» meçhûl mâzîsini tamamlayın", "kok": "علم", "bab": 4, "bolum": "maziM", "bos": [1, 3, 4, 7, 10, 13, 14]},
  {"tip": "sec", "baslik": "Sîgayı bulun", "maddeler": [
    {"s": "«كَتَبْتُمْ»", "k": ["Cem‘-i müzekker muhâtab", "Tesniye muhâtab", "Cem‘-i müzekker gâib", "Cem‘-i müennes muhâtaba"], "d": 0, "a": "«ـْتُمْ» eki «أَنْتُمْ» içindir."},
    {"s": "«نَصَرْنَ»", "k": ["Cem‘-i müennes muhâtaba", "Cem‘-i müennes gâibe", "Mütekellim ma‘a’l-gayr", "Cem‘-i müzekker gâib"], "d": 1, "a": "«ـْنَ» eki «هُنَّ» içindir; «نَصَرْنَا» olsaydı «biz» olurdu."},
    {"s": "«فَتَحَتَا»", "k": ["Tesniye müzekker gâib", "Tesniye muhâtab", "Tesniye müennes gâibe", "Müfred müennes gâibe"], "d": 2, "a": "Müennes «ت» ile tesniye elifi birlikte: «o iki kadın açtı»."},
    {"s": "«عَلِمْتِ»", "k": ["Müfred müzekker muhâtab", "Müfred müennes muhâtaba", "Nefs-i mütekellim", "Müfred müennes gâibe"], "d": 1, "a": "Kesreli «تِ» «أَنْتِ» içindir."},
    {"s": "«ضُرِبُوا»", "k": ["Ma‘lûm cem‘-i müzekker gâib", "Meçhûl cem‘-i müzekker gâib", "Meçhûl tesniye", "Emr-i hâzır"], "d": 1, "a": "İlk harf dammeli, ayn kesreli: meçhûl. «ـُوا» cem‘-i müzekker gâib."}]},
  {"tip": "tablo", "baslik": "Zamirle mâzîyi eşleyin", "yon": "«فَتَحَ» fiilinin istenen sîgasını yazın.",
   "satirlar": [["Zamir", "Mâzî"], ["هُمْ", "?فَتَحُوا"], ["أَنْتُمَا", "?فَتَحْتُمَا"], ["هِيَ", "?فَتَحَتْ"], ["أَنْتُنَّ", "?فَتَحْتُنَّ"], ["أَنَا", "?فَتَحْتُ"], ["نَحْنُ", "?فَتَحْنَا"]]}
 ]})

U.append({"ad": "Muzâri‘, nefy, cahd ve len", "ar": "المضارع والنفي",
 "hedef": ["Muzâraat harflerini (أنيت) yerinde kullanmak", "Merfû‘, mansûb ve meczûm muzâri‘yi ayırmak", "«لَمْ» ve «لَنْ» ile nûnların düşüşünü görmek"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Hatırla", "p": [
    "Muzâri‘nin başında «أ ن ي ت» harflerinden biri bulunur; bunlara **muzâraat harfleri** denir ve «enîte» diye ezberlenir.",
    "Muzâri‘ normalde merfû‘dur. «لَنْ» onu **nasbeder**, «لَمْ» **cezmeder**. Nasb ve cezmde tesniye, cem‘-i müzekker ve müfred muhâtabanın sonundaki nûn (nûn-ı i‘râb) düşer.",
    "Cem‘-i müennesin nûnu (nûn-ı niswe) ise hiç düşmez: «لَمْ يَنْصُرْنَ»."]},
  {"tip": "cekim", "baslik": "«فَتَحَ» muzâri‘sini tamamlayın", "kok": "فتح", "bab": 3, "bolum": "muz", "bos": [2, 3, 6, 9, 10, 12, 13, 14]},
  {"tip": "cekim", "baslik": "«ضَرَبَ» cahdını tamamlayın", "kok": "ضرب", "bab": 2, "bolum": "lam", "bos": [1, 2, 3, 6, 10, 13]},
  {"tip": "cekim", "baslik": "«نَصَرَ» ile «لَنْ»", "kok": "نصر", "bab": 1, "bolum": "lan", "bos": [2, 3, 4, 9, 10, 14]},
  {"tip": "dy", "maddeler": [
    {"s": "«تَنْصُرَانِ» lafzı üç ayrı sîgada kullanılır.", "d": True, "a": "Tesniye müzekker muhâtab, tesniye müennes gâibe ve tesniye müennes muhâtaba."},
    {"s": "«لَمْ يَنْصُرْنَ» sîgasında nûn, cezm yüzünden düşmelidir.", "d": False, "a": "Bu nûn cem‘-i müennes zamiridir (nûn-ı niswe); i‘râb nûnu değildir, düşmez."},
    {"s": "«لَنْ يَضْرِبُوا» sîgasındaki elif, cem‘ vâvından sonra yazılan elif-i fârikadır.", "d": True, "a": "Nûn düşünce vâvdan sonra okunmayan bir elif yazılır."},
    {"s": "«أَنْصُرُ» «biz yardım ederiz» demektir.", "d": False, "a": "Hemze tek başına konuşan içindir: «yardım ederim». «Biz» için «نَنْصُرُ»."}]}
 ]})

U.append({"ad": "Emir, nehiy ve te’kîd nûnu", "ar": "الأمر والنهي ونون التوكيد",
 "hedef": ["Muzâri‘den emr-i hâzır yapmak", "Vasl hemzesinin harekesini bilmek", "Sakîle ve hafîfe nûnlarını yerinde kullanmak"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Hatırla", "p": [
    "Emr-i hâzır muhâtab muzâri‘den yapılır: muzâraat harfi atılır, son harf cezmlenir. Kalan kelime sâkinle başlarsa başına **vasl hemzesi** gelir.",
    "Muzâri‘nin ayn’ül-fiili dammeli ise hemze dammeli olur: «تَنْصُرُ → اُنْصُرْ». Fethalı veya kesreli ise hemze kesrelidir: «تَضْرِبُ → اِضْرِبْ», «تَفْتَحُ → اِفْتَحْ».",
    "Te’kîd nûnu **sakîle** (şeddeli) ve **hafîfe** (sâkin) diye ikidir. Hafîfe tesniyeye ve cem‘-i müennese girmez."]},
  {"tip": "tablo", "baslik": "Emr-i hâzır yapın", "yon": "Muhâtab muzâri‘den emir yapın.",
   "satirlar": [["Muzâri‘", "Emr-i hâzır"], ["تَنْصُرُ", "?اُنْصُرْ"], ["تَضْرِبُ", "?اِضْرِبْ"], ["تَفْتَحُ", "?اِفْتَحْ"], ["تَعْلَمُ", "?اِعْلَمْ"], ["تَخْرُجُ", "?اُخْرُجْ"], ["تَجْلِسُ", "?اِجْلِسْ"]]},
  {"tip": "cekim", "baslik": "«نَصَرَ» emr-i hâzırı", "kok": "نصر", "bab": 1, "bolum": "emr", "bos": "hepsi"},
  {"tip": "cekim", "baslik": "«عَلِمَ» nehyi", "kok": "علم", "bab": 4, "bolum": "nehy", "bos": [7, 8, 9, 10, 12]},
  {"tip": "cekim", "baslik": "«فَتَحَ» sakîle nûnla", "kok": "فتح", "bab": 3, "bolum": "tekS", "bos": [1, 2, 3, 6, 10]},
  {"tip": "sec", "maddeler": [
    {"s": "«لَتَنْصُرِنَّ» hangi sîgadır?", "k": ["Müfred müzekker muhâtab", "Müfred müennes muhâtaba", "Cem‘-i müennes muhâtaba", "Nefs-i mütekellim"], "d": 1, "a": "Nûndan önceki kesre, düşen «ي»nin yerini tutar: «أَنْتِ»."},
    {"s": "Hafîfe nûn hangisine girmez?", "k": ["«لَيَنْصُرَنْ»", "«لَتَنْصُرُنْ»", "Tesniye «يَنْصُرَانِ»", "«لَأَنْصُرَنْ»"], "d": 2, "a": "Tesniyede iki sâkin (elif + sâkin nûn) yan yana gelir; bu yüzden yalnız sakîle girer: «لَيَنْصُرَانِّ»."},
    {"s": "«اُكْتُبْ» emrinin hemzesi neden dammelidir?", "k": ["Mâzîsi dammeli olduğu için", "Muzâri‘sinde ayn’ül-fiil dammeli olduğu için", "Kat‘ hemzesi olduğu için", "Kelime dört harfli olduğu için"], "d": 1, "a": "«يَكْتُبُ» – ayn dammeli; vasl hemzesi ona uyar."}]}
 ]})

U.append({"ad": "Fiilden türeyen isimler", "ar": "الأسماء المشتقة",
 "hedef": ["İsm-i fâil, mef‘ûl, zaman-mekân, âlet ve tafdîli kurmak", "Vezne bakıp kalıbı tanımak", "Zaman-mekân isminde «مَفْعَل / مَفْعِل» ayrımı"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Hatırla", "p": [
    "İsm-i fâil «فَاعِلٌ», ism-i mef‘ûl «مَفْعُولٌ» veznindedir.",
    "İsm-i zaman ve mekân: muzâri‘nin ayn’ül-fiili kesreli ise «مَفْعِلٌ» (مَجْلِسٌ), değilse «مَفْعَلٌ» (مَنْصَرٌ، مَفْتَحٌ).",
    "İsm-i âlet «مِفْعَلٌ، مِفْعَلَةٌ، مِفْعَالٌ»; ism-i tafdîl «أَفْعَلُ», müennesi «فُعْلَى»."]},
  {"tip": "tablo", "baslik": "Türetin", "yon": "Her kökten istenen ismi yazın.",
   "satirlar": [["Kök", "İsm-i fâil", "İsm-i mef‘ûl", "Zaman-mekân", "Tafdîl"],
     ["نَصَرَ يَنْصُرُ", "نَاصِرٌ", "?مَنْصُورٌ", "?مَنْصَرٌ", "?أَنْصَرُ"],
     ["ضَرَبَ يَضْرِبُ", "?ضَارِبٌ", "?مَضْرُوبٌ", "?مَضْرِبٌ", "أَضْرَبُ"],
     ["فَتَحَ يَفْتَحُ", "?فَاتِحٌ", "مَفْتُوحٌ", "?مَفْتَحٌ", "?أَفْتَحُ"],
     ["عَلِمَ يَعْلَمُ", "?عَالِمٌ", "?مَعْلُومٌ", "مَعْلَمٌ", "?أَعْلَمُ"]]},
  {"tip": "cekim", "baslik": "«كَتَبَ» ism-i fâili", "yon": "«نَصَرَ» bâbından «كَتَبَ يَكْتُبُ»; altı şekli yazın.", "kok": "كتب", "bab": 1, "bolum": "fail", "bos": "hepsi"},
  {"tip": "sec", "baslik": "Vezinden kalıbı bulun", "maddeler": [
    {"s": "«مَجْلِسٌ»", "k": ["İsm-i âlet", "İsm-i zaman-mekân", "İsm-i mef‘ûl", "Masdar"], "d": 1, "a": "«يَجْلِسُ» – ayn kesreli, bu yüzden «مَفْعِلٌ»."},
    {"s": "«مِفْتَاحٌ»", "k": ["İsm-i âlet", "İsm-i tafdîl", "İsm-i zaman-mekân", "İsm-i fâil"], "d": 0, "a": "«مِفْعَالٌ» – açmaya yarayan alet."},
    {"s": "«أَكْبَرُ»", "k": ["Fiil-i teaccüb", "İsm-i tafdîl", "Mâzî (if‘âl)", "İsm-i âlet"], "d": 1, "a": "«أَفْعَلُ» – daha/en büyük."},
    {"s": "«مَكْتُوبٌ»", "k": ["İsm-i fâil", "İsm-i mef‘ûl", "Zaman-mekân", "Mübalağa"], "d": 1, "a": "«مَفْعُولٌ» – yazılmış."}]},
  {"tip": "acik", "baslik": "Kendiniz çekin", "maddeler": [
    {"s": "«جَلَسَ يَجْلِسُ» (ضَرَبَ bâbı) kökünden Emsile-i muhtelife satırını yazın.", "ar": True, "c": "«جَلَسَ يَجْلِسُ جُلُوسًا فَهُوَ جَالِسٌ … لَمْ يَجْلِسْ لَا يَجْلِسُ مَا جَلَسَ لَنْ يَجْلِسَ اِجْلِسْ لَا تَجْلِسْ مَجْلِسٌ مِجْلَسٌ أَجْلَسُ مَا أَجْلَسَهُ» (lâzım olduğu için mef‘ûl ve meçhûl kalıpları kullanılmaz)."}]}
 ]})

SG = ["Müfred müzekker gâib", "Cem‘-i müzekker gâib", "Tesniye muhâtab", "Müfred müennes muhâtaba", "Cem‘-i müzekker muhâtab", "Cem‘-i müennes gâibe"]
U[1]["etkinlik"].insert(4, {"tip": "tahlil", "maddeler": [
  {"k": "نَصَرْتُمَا", "alan": [["Kip", ["Mâzî", "Muzâri‘", "Emir"], 0], ["Ma‘lûm/meçhûl", ["Ma‘lûm", "Meçhûl"], 0], ["Sîga", SG, 2]]},
  {"k": "فُتِحَتْ", "alan": [["Kip", ["Mâzî", "Muzâri‘", "Emir"], 0], ["Ma‘lûm/meçhûl", ["Ma‘lûm", "Meçhûl"], 1], ["Sîga", ["Müfred müennes gâibe", "Müfred müzekker muhâtab", "Nefs-i mütekellim", "Tesniye müennes gâibe"], 0]]}]})
U[2]["etkinlik"].insert(4, {"tip": "tahlil", "yon": "Kip, i‘râb ve sîgayı seçin.", "maddeler": [
  {"k": "لَمْ يَضْرِبُوا", "alan": [["Kip", ["Cahd", "Nefy-i istikbâl", "Nehiy", "Muzâri‘ menfî"], 0], ["İ‘râb", ["Merfû‘", "Mansûb", "Meczûm", "Mebnî"], 2], ["Sîga", SG, 1]], "a": "«لَمْ» cezmeder; cem‘ nûnu düşer."},
  {"k": "لَنْ تَفْتَحِي", "alan": [["Kip", ["Cahd", "Nefy-i istikbâl", "Nehiy", "Muzâri‘ menfî"], 1], ["İ‘râb", ["Merfû‘", "Mansûb", "Meczûm", "Mebnî"], 1], ["Sîga", SG, 3]]},
  {"k": "يُنْصَرُونَ", "alan": [["Kip", ["Muzâri‘ ma‘lûm", "Muzâri‘ meçhûl", "Mâzî meçhûl"], 1], ["İ‘râb", ["Merfû‘", "Mansûb", "Meczûm", "Mebnî"], 0], ["Sîga", SG, 1]]},
  {"k": "لَا يَعْلَمُ", "alan": [["Kip", ["Cahd", "Nefy-i istikbâl", "Nehiy", "Muzâri‘ menfî"], 3], ["İ‘râb", ["Merfû‘", "Mansûb", "Meczûm", "Mebnî"], 0]], "a": "Nefiy «لَا»sı amel etmez; nehiy olsaydı «لَا يَعْلَمْ» olurdu."}]})
U[3]["etkinlik"].insert(5, {"tip": "tahlil", "maddeler": [
  {"k": "لَا تَعْلَمُوا", "alan": [["Kip", ["Nehiy", "Muzâri‘ menfî", "Cahd"], 0], ["Sîga", SG, 4]]},
  {"k": "لَيَنْصُرَنَّ", "alan": [["Kip", ["Sakîle nûnlu muzâri‘", "Hafîfe nûnlu muzâri‘", "Emir"], 0], ["İ‘râb", ["Merfû‘", "Mansûb", "Meczûm", "Mebnî"], 3], ["Sîga", SG, 0]]},
  {"k": "اِفْتَحْنَ", "alan": [["Kip", ["Emr-i hâzır", "Mâzî", "Nehiy"], 0], ["Sîga", ["Cem‘-i müennes muhâtaba", "Cem‘-i müennes gâibe", "Tesniye muhâtab"], 0]]}]})
U[4]["etkinlik"].insert(4, {"tip": "tahlil", "maddeler": [
  {"k": "مَنْصُورَاتٌ", "alan": [["Kalıp", ["İsm-i fâil", "İsm-i mef‘ûl", "Zaman-mekân", "Âlet"], 1], ["Sayı/cins", ["Cem‘-i müennes sâlim", "Cem‘-i müzekker sâlim", "Tesniye müennes"], 0]]},
  {"k": "ضَارِبَانِ", "alan": [["Kalıp", ["İsm-i fâil", "İsm-i mef‘ûl", "Zaman-mekân", "Âlet"], 0], ["Sayı/cins", ["Tesniye müzekker", "Tesniye müennes", "Müfred"], 0]]},
  {"k": "مَنَاصِرُ", "alan": [["Kalıp", ["İsm-i fâil", "İsm-i mef‘ûl", "Zaman-mekân", "Âlet"], 2], ["Sayı", ["Müfred", "Tesniye", "Cem‘-i mükesser"], 2]]},
  {"k": "نُصْرَى", "alan": [["Kalıp", ["İsm-i tafdîl müennesi", "Masdar", "İsm-i âlet"], 0]], "a": "«أَفْعَلُ»un müennesi «فُعْلَى»."}]})
PROG = [
 {"ad": "Emsile-i muhtelife", "is": [["Emsile-i muhtelife’yi sesli olarak beş kez okuyun", "#/emsile"], ["Ünite 1’i doldurun", "#/calisma/emsile/0"]]},
 {"ad": "Mâzî", "is": [["Mâzî bölümlerini (ma‘lûm, menfî, meçhûl) okuyun", "#/emsile"], ["Ünite 2", "#/calisma/emsile/1"]]},
 {"ad": "Kök değiştirme", "is": [["Kök seçiciden «ضرب» ve «علم» ile mâzîyi kendiniz çekin", "#/emsile"], ["Bâb bul oyunu", "#/oyun"]]},
 {"ad": "Muzâri‘, nefy, cahd, len", "is": [["Muzâri‘ bölümlerini okuyun", "#/emsile"], ["Ünite 3", "#/calisma/emsile/2"]]},
 {"ad": "Emir, nehiy, te’kîd", "is": [["Emir, nehiy ve te’kîd bölümlerini okuyun", "#/emsile"], ["Ünite 4", "#/calisma/emsile/3"]]},
 {"ad": "Ara tekrar", "is": [["Bugünün tekrarı", "#/tekrar"], ["Emsile alıştırması (karışık)", "#/emsile/alistirma"]]},
 {"ad": "Türeyen isimler", "is": [["İsim bölümlerini okuyun", "#/emsile"], ["Ünite 5", "#/calisma/emsile/4"]]},
 {"ad": "Vezin günü", "is": [["Vezin bul oyunu", "#/oyun/vezin"], ["Ünite 5’teki “Kendiniz çekin” sorusunu «فتح» ile tekrar yazın", "#/calisma/emsile/4"]]},
 {"ad": "Yanlışlar", "is": [["Yanlışlarım", "#/yanlislar"], ["Zayıf konularım", "#/rapor"]]},
 {"ad": "Bitiriş", "is": [["Emsile-i muhtelife’yi ezberden yazın (Ünite 1, 2. etkinlik)", "#/calisma/emsile/0"], ["Emsile alıştırması: %80 üstü hedef", "#/emsile/alistirma"]]}]

json.dump({"id": "emsile", "baslik": "Emsile Çalışma Kitabı", "giris": "Emsile’yi okuduktan sonra her üniteyi kâğıt kalem gibi doldurun. Çekim tabloları Emsile motorundan gelir; boş kutulara harekesiz yazsanız da kabul edilir, doğru harekeli şekil altta gösterilir.", "uniteler": U, "program": PROG},
          open('../../data/kitap/calisma/emsile.json', 'w'), ensure_ascii=False, indent=1)
print('ok', len(U))
