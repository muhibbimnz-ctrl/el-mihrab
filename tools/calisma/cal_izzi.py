import json
from kloz import kloz
U = []

U.append({"ad": "Tasrîf, sâlim ve bâblar", "ar": "التصريف وأبواب الفعل", "bolum": 0,
 "hedef": ["Tasrîfin lügat ve ıstılah tarifini söylemek", "Sâlim ile gayr-i sâlimi aslî harflere bakarak ayırmak", "Sülâsî mücerredde muzâri‘ harekesini mâzîden çıkarmak"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Kâideler", "p": [
    "Tasrîf lügatte **değiştirmek** (التَّغْيِيرُ), ıstılahta tek bir aslı, ancak onlarla elde edilen mânâlar için farklı kalıplara çevirmektir.",
    "Fiil sülâsî ya da rubâî; her biri mücerred ya da mezîd; her biri sâlim ya da gayr-i sâlimdir."],
   "kaide": ["**Sâlim**: fâ, ayn ve lâm karşılığındaki **aslî** harflerde illet harfi, hemze ve tad‘îf bulunmaz. Ziyade harfinin hemze ya da illet olması sâlimliği bozmaz: «أَكْرَمَ، قَاتَلَ» sâlimdir.",
             "Mâzî «فَعَلَ» ise muzâri‘ «يَفْعُلُ / يَفْعِلُ»; ayn veya lâm boğaz harfi ise «يَفْعَلُ». Mâzî «فَعِلَ» ise muzâri‘ «يَفْعَلُ». Mâzî «فَعُلَ» ise muzâri‘ «يَفْعُلُ»."],
   "istisna": ["«حَسِبَ يَحْسِبُ» ve kardeşleri, mu‘tellerden «وَرِثَ يَرِثُ، وَمِقَ يَمِقُ» şâzdır.", "«أَبَى يَأْبَى» boğaz harfi olmadan «يَفْعَلُ» gelmiştir: şâz."]},
  {"tip": "tahlil", "baslik": "Sâlim mi?", "maddeler": [
    {"k": "قَاتَلَ", "alan": [["Kök", ["ق ت ل", "ق ا ت", "ا ت ل"], 0], ["Hüküm", ["Sâlim", "Mu‘tel", "Mehmûz", "Muzâ‘af"], 0]], "a": "Elif ziyadedir; aslî harfler sağlam."},
    {"k": "أَخَذَ", "alan": [["Kök", ["أ خ ذ", "خ ذ"], 0], ["Hüküm", ["Sâlim", "Mu‘tel", "Mehmûz", "Muzâ‘af"], 2]], "a": "Hemze fâ’ü’l-fiildir, aslîdir."},
    {"k": "أَكْرَمَ", "alan": [["Kök", ["أ ك ر", "ك ر م"], 1], ["Hüküm", ["Sâlim", "Mu‘tel", "Mehmûz", "Muzâ‘af"], 0]], "a": "Hemze ziyadedir."},
    {"k": "رَدَّ", "alan": [["Kök", ["ر د د", "ر د"], 0], ["Hüküm", ["Sâlim", "Mu‘tel", "Mehmûz", "Muzâ‘af"], 3]]},
    {"k": "اِسْتَخْرَجَ", "alan": [["Kök", ["خ ر ج", "س ت خ"], 0], ["Yapı", ["Sülâsî mücerred", "Sülâsî mezîd", "Rubâî mezîd"], 1], ["Hüküm", ["Sâlim", "Mu‘tel", "Mehmûz", "Muzâ‘af"], 0]]}]},
  {"tip": "tablo", "baslik": "Muzâri‘yi bulun", "satirlar": [["Mâzî", "Muzâri‘", "Neden"], ["سَأَلَ", "?يَسْأَلُ", "ayn boğaz harfi"], ["مَنَعَ", "?يَمْنَعُ", "lâm boğaz harfi"], ["عَلِمَ", "?يَعْلَمُ", "«فَعِلَ» kâidesi"], ["حَسُنَ", "?يَحْسُنُ", "«فَعُلَ» kâidesi"], ["حَسِبَ", "?يَحْسِبُ", "şâz"]]},
  {"tip": "sec", "maddeler": [
    {"s": "İzzî’ye göre lâzımı müteaddî yapmanın sülâsî mücerredde yolları hangisinde doğru verilmiştir?", "k": ["Hemze, ayn şeddesi, cer harfi", "Yalnız hemze", "Sîn ve tâ", "Nûn-ı tekîd"], "d": 0, "a": "«أَذْهَبْتُهُ، فَرَّحْتُهُ، ذَهَبْتُ بِهِ»."},
    {"s": "Müteaddî fiile İzzî’de başka hangi ad verilir?", "k": ["Vâki‘ ve mücâviz", "Gayr-i vâki‘", "Esamm", "Zü’s-selâse"], "d": 0}]}
 ]})

U.append({"ad": "Mâzî, muzâri‘, emir ve te’kîd", "ar": "الماضي والمضارع والأمر", "bolum": 1,
 "hedef": ["Ma‘lûm ve meçhûl muzâri‘nin alâmetini bilmek", "Muzâri‘den emir kurmak", "«اِفْتَعَلَ» ibdâlini uygulamak", "Te’kîd nûnlarıyla emsile-i hamseyi çekmek"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Kâideler", "kaide": [
    "Muzâraat harfleri «أَتَيْنَ / أَنَيْتَ / نَأَيْتُ». Mâzîsi dört harfli fiillerde muzâraat harfi dammelidir ve sondan bir önceki harf kesrelidir: «يُدَحْرِجُ، يُكْرِمُ، يُفَرِّحُ، يُقَاتِلُ».",
    "Meçhûl muzâri‘: muzâraat harfi dammeli, sondan bir önceki fethalı: «يُنْصَرُ، يُسْتَخْرَجُ».",
    "Muzâri‘ hâl ve istikbâle elverişlidir; «سَ / سَوْفَ» gelince yalnız istikbâl olur.",
    "«اِفْتَعَلَ»de fâ «ص ض ط ظ» ise «ت» «ط» olur; «د ذ ز» ise «د» olur; «و ي ث» ise «ت»ye döner ve idgâm edilir."],
   "istisna": ["«تَفَعَّلَ، تَفَاعَلَ، تَفَعْلَلَ» muzâri‘sinde iki tâ birleşince biri atılabilir: «تَنَزَّلُ» (aslı تَتَنَزَّلُ)."]},
  {"tip": "tablo", "baslik": "Ma‘lûmdan meçhûl muzâri‘", "satirlar": [["Ma‘lûm", "Meçhûl"], ["يَنْصُرُ", "?يُنْصَرُ"], ["يُدَحْرِجُ", "?يُدَحْرَجُ"], ["يُكْرِمُ", "?يُكْرَمُ"], ["يُفَرِّحُ", "?يُفَرَّحُ"], ["يُقَاتِلُ", "?يُقَاتَلُ"], ["يَسْتَخْرِجُ", "?يُسْتَخْرَجُ"]]},
  {"tip": "tablo", "baslik": "Muhâtab emri", "yon": "Muzâraat harfinden sonraki harf harekeli ise hemze gelmez; sâkinse vasl hemzesi gelir.", "satirlar": [["Muzâri‘", "Emir"], ["تُدَحْرِجُ", "?دَحْرِجْ"], ["تُفَرِّحُ", "?فَرِّحْ"], ["تُقَاتِلُ", "?قَاتِلْ"], ["تُكْرِمُ", "?أَكْرِمْ"], ["تَنْقَطِعُ", "?اِنْقَطِعْ"], ["تَجْتَمِعُ", "?اِجْتَمِعْ"], ["تَسْتَخْرِجُ", "?اِسْتَخْرِجْ"], ["تَنْصُرُ", "?اُنْصُرْ"]]},
  {"tip": "tablo", "baslik": "«اِفْتَعَلَ» ibdâli", "satirlar": [["Kök", "İfte‘ale", "Kâide"], ["صلح", "?اِصْطَلَحَ", "«ت» yerine «ط»"], ["ضرب", "?اِضْطَرَبَ", "«ت» yerine «ط»"], ["طرد", "?اِطَّرَدَ", "«ط», idgâm"], ["ذكر", "?اِدَّكَرَ", "«د», idgâm"], ["زجر", "?اِزْدَجَرَ", "«ت» yerine «د»"], ["وقي", "?اِتَّقَى", "«و» → «ت», idgâm"], ["يسر", "?اِتَّسَرَ", "«ي» → «ت», idgâm"]]},
  {"tip": "sec", "maddeler": [
    {"s": "«لَا تَخْشَوُنَّ» – cem‘ vâvı neden düşmedi?", "k": ["Öncesi fethalı olduğu için harekelendi", "Hafîfe nûn olduğu için", "Nehiy olduğu için", "Meçhûl olduğu için"], "d": 0, "a": "Öncesi fethalı olan vâv/yâ atılmaz, harekelenir: «لَا تَخْشَوُنَّ، لَا تَخْشَيِنَّ»."},
    {"s": "«اِذْهَبَانِّ» nûnu neden kesrelidir?", "k": ["Tesniye fiilinde sakîle kesrelidir", "Müennes olduğu için", "Hafîfe olduğu için", "Vakf için"], "d": 0},
    {"s": "Kadınlar için te’kîdli emir hangisidir?", "k": ["اِذْهَبْنَ", "اِذْهَبْنَانِّ", "اِذْهَبُنَّ", "اِذْهَبِنَّ"], "d": 1, "a": "Nûnlar arasına elif girer: «اِذْهَبْنَانِّ»."}]}
 ]})

U.append({"ad": "İsm-i fâil, mef‘ûl ve muzâ‘af", "ar": "اسم الفاعل والمفعول والمضاعف", "bolum": 2,
 "hedef": ["Mezîd fiillerden fâil ve mef‘ûl kurmak", "İdgâmın vâcib, câiz ve mümteni‘ olduğu yerleri ayırmak"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Kâideler", "kaide": [
    "Üç harften fazla fiilde muzâraat harfi yerine dammeli «م» konur; sondan bir önceki harf fâilde kesreli, mef‘ûlde fethalıdır.",
    "Muzâ‘afa **esamm** da denir. İdgâm: birinci harfi sâkin kılıp ikinciye katmak. Birincisine **müdgam**, ikincisine **müdgamun fîh** denir."]},
  {"tip": "tablo", "baslik": "Fâil ve mef‘ûl", "satirlar": [["Muzâri‘", "İsm-i fâil", "İsm-i mef‘ûl"], ["يُكْرِمُ", "?مُكْرِمٌ", "?مُكْرَمٌ"], ["يُدَحْرِجُ", "?مُدَحْرِجٌ", "?مُدَحْرَجٌ"], ["يَسْتَخْرِجُ", "?مُسْتَخْرِجٌ", "?مُسْتَخْرَجٌ"], ["يُقَاتِلُ", "?مُقَاتِلٌ", "?مُقَاتَلٌ"], ["يَتَكَلَّمُ", "?مُتَكَلِّمٌ", "?مُتَكَلَّمٌ"], ["يَمُدُّ", "?مَادٌّ", "?مَمْدُودٌ"]]},
  {"tip": "tahlil", "baslik": "İdgâmın hükmü", "maddeler": [
    {"k": "مَدَّ", "alan": [["İdgâm", ["Vâcib", "Câiz", "Mümteni‘"], 0]]},
    {"k": "لَمْ يَمُدَّ", "alan": [["İdgâm", ["Vâcib", "Câiz", "Mümteni‘"], 1]], "a": "«لَمْ يَمْدُدْ» de denir."},
    {"k": "مَدَدْتُ", "alan": [["İdgâm", ["Vâcib", "Câiz", "Mümteni‘"], 2]]},
    {"k": "اِسْتَعَدَّ", "alan": [["İdgâm", ["Vâcib", "Câiz", "Mümteni‘"], 0]]}]},
  {"tip": "dy", "maddeler": [
    {"s": "Muzâ‘af mu‘tellere katılmıştır; çünkü ona da ibdâl ve hazf arız olur.", "d": True, "a": "«أَمْلَلْتُ → أَمْلَيْتُ», «ظَلِلْتُ → ظَلْتُ»."},
    {"s": "«مَمْدُودٌ» muzâ‘afın ism-i fâilidir.", "d": False, "a": "Mef‘ûldür; fâil «مَادٌّ»."}]}
 ]})

U.append({"ad": "Mu‘tel: misâl, ecvef, nâkıs, lefîf", "ar": "المعتل", "bolum": 3,
 "hedef": ["Mu‘telin yedi nev‘ini tanımak", "Misâlde vâvın düştüğü ve kaldığı yerleri ayırmak", "Ecvef ve nâkısın cezm ve meçhûl hâllerini çekmek"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Kâideler", "kaide": [
    "**Misâl**: vâv, «يَفْعِلُ» muzâri‘sinden ve «فِعْلَةٌ» masdarından düşer: «وَعَدَ يَعِدُ عِدَةً». Fethalı ve dammeli muzâri‘de kalır: «وَجِلَ يَوْجَلُ». Yâ her hâlde kalır: «يَسَرَ يَيْسِرُ».",
    "**Ecvef** (zü’s-selâse): mâzîde ayn elife döner: «صَانَ، بَاعَ». Meçhûlde «صِينَ، بِيعَ». Cezmde sonrası sâkin olursa ayn düşer: «لَمْ يَصُنْ»; harekeli olursa kalır: «لَمْ يَصُونَا».",
    "Sülâsî mezîdde yalnız dört binâ i‘lâl edilir: «أَجَابَ، اِسْتَقَامَ، اِخْتَارَ، اِنْقَادَ». «قَوَّلَ، قَاوَلَ، تَقَوَّلَ» gibileri sahih kalır."],
   "istisna": ["«يَطَأُ، يَسَعُ، يَدَعُ، يَقَعُ» aslında kesreli olduğu için vâv düşmüş, sonra boğaz harfi yüzünden fethalanmıştır."]},
  {"tip": "ornek", "fiiller": [["وَعَدَ يَعِدُ", "söz verdi", "misâl"], ["صَانَ يَصُونُ", "korudu", "ecvef-vâvî"], ["بَاعَ يَبِيعُ", "sattı", "ecvef-yâî"], ["دَعَا يَدْعُو", "çağırdı", "nâkıs-vâvî"], ["رَمَى يَرْمِي", "attı", "nâkıs-yâî"], ["وَقَى يَقِي", "korudu", "lefîf-i mefrûk"], ["طَوَى يَطْوِي", "dürdü", "lefîf-i makrûn"]]},
  {"tip": "tablo", "baslik": "Cezm hâlinde ecvef", "satirlar": [["Sîga", "«لَمْ» ile"], ["هُوَ", "?لَمْ يَصُنْ"], ["هُمَا", "?لَمْ يَصُونَا"], ["هُمْ", "?لَمْ يَصُونُوا"], ["هُنَّ", "?لَمْ يَصُنَّ"], ["أَنْتِ", "?لَمْ تَصُونِي"], ["أَنَا", "?لَمْ أَصُنْ"]]},
  {"tip": "tablo", "baslik": "Mezîdde i‘lâl", "satirlar": [["Mâzî", "Muzâri‘", "Masdar"], ["أَجَابَ", "?يُجِيبُ", "?إِجَابَةً"], ["اِسْتَقَامَ", "?يَسْتَقِيمُ", "?اِسْتِقَامَةً"], ["اِخْتَارَ", "?يَخْتَارُ", "?اِخْتِيَارًا"], ["اِنْقَادَ", "?يَنْقَادُ", "?اِنْقِيَادًا"]]},
  {"tip": "ilal", "baslik": "Adım adım: «إِجَابَةً»", "adimlar": [["إِجْوَابًا", "Asıl masdar", "إِجْوَابًا"], ["إِجْوَابًا", "Vâvın harekesi cîme nakledildi (nakl)", "إِجَوْابًا"], ["إِجَوْابًا", "Vâv elife döndü (kalb); iki elif birleşti, biri atıldı", "إِجَابًا"], ["إِجَابًا", "Atılan harfin yerine sona «ة» getirildi", "?إِجَابَةً"]]},
  {"tip": "sec", "maddeler": [
    {"s": "«صِينَ» kelimesinin i‘lâli nasıldır?", "k": ["Yalnız nakl", "Nakl ve kalb", "Yalnız hazf", "İdgâm"], "d": 1, "a": "«صُوِنَ»: kesre nakledildi, sâkin vâv yâya döndü."},
    {"s": "«بِيعَ» kelimesinin i‘lâli nasıldır?", "k": ["Yalnız nakl", "Nakl ve kalb", "Kalb ve hazf", "İbdâl"], "d": 0, "a": "«بُيِعَ»: kesre nakledildi; yâ zaten yâdır."},
    {"s": "«يَوْجَلُ»den emir nedir?", "k": ["جَلْ", "اِيجَلْ", "اُوجَلْ", "أَوْجِلْ"], "d": 1, "a": "Sâkin vâv öncesi kesreli olunca yâya döner."}]}
 ]})

U.append({"ad": "Mehmûz; zaman, mekân, âlet; merre ve nev‘", "ar": "المهموز وأسماء الزمان والمكان والآلة", "bolum": 4,
 "hedef": ["Mehmûzda hemzenin tahfîfini bilmek", "Zaman-mekân ve âlet isimlerini kurmak", "Merre ve nev‘ masdarlarını ayırmak"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Kâideler", "kaide": [
    "Sâkin hemze öncesinin harekesine göre harfe çevrilebilir: «رَأْسٌ → رَاسٌ، بِئْرٌ → بِيرٌ، لُؤْمٌ → لُومٌ».",
    "İsm-i âlet «مِفْعَلٌ، مِفْعَلَةٌ، مِفْعَالٌ»: «مِحْلَبٌ، مِكْسَحَةٌ، مِفْتَاحٌ».",
    "**Merre** (bir kere) «فَعْلَةٌ»: «ضَرَبْتُ ضَرْبَةً». **Nev‘** (nasıl yapıldığı) «فِعْلَةٌ»: «هُوَ حَسَنُ الْجِلْسَةِ». Mezîdde merre masdara «ة» eklenerek yapılır: «إِكْرَامَةً»."],
   "istisna": ["«خُذْ، كُلْ، مُرْ» kıyas dışıdır; «سَلْ» ve «اِسْأَلْ» ikisi de kullanılır."]},
  {"tip": "tablo", "baslik": "Merre ve nev‘", "satirlar": [["Fiil", "Merre", "Nev‘"], ["جَلَسَ", "?جَلْسَةٌ", "?جِلْسَةٌ"], ["ضَرَبَ", "?ضَرْبَةٌ", "?ضِرْبَةٌ"], ["قَتَلَ", "?قَتْلَةٌ", "?قِتْلَةٌ"], ["مَشَى", "?مَشْيَةٌ", "?مِشْيَةٌ"]]},
  {"tip": "eslestir", "baslik": "Kalıbı bulun", "ciftler": [["مِفْتَاحٌ", "İsm-i âlet"], ["مَجْلِسٌ", "İsm-i mekân"], ["ضَرْبَةٌ", "Merre"], ["جِلْسَةٌ", "Nev‘"], ["مُسْتَخْرَجٌ", "Mezîdden mef‘ûl / mekân"], ["مَقْتَلٌ", "Mîmî masdar / mekân"]]},
  {"tip": "tablo", "baslik": "Mehmûzdan emir", "satirlar": [["Fiil", "Emir"], ["أَخَذَ", "?خُذْ"], ["أَكَلَ", "?كُلْ"], ["سَأَلَ", "?سَلْ|اِسْأَلْ"], ["قَرَأَ", "?اِقْرَأْ"]]},
  {"tip": "acik", "maddeler": [
    {"s": "«مَسْجِدٌ» kelimesi kıyasa göre nasıl olmalıydı? Neden?", "c": "«سَجَدَ يَسْجُدُ»nün ayn’ı dammeli olduğu için kıyas «مَسْجَدٌ»dır; «مَسْجِدٌ» şâz olarak kesreyle gelmiştir."}]}
 ]})

KL = {0: [('التغيير',)], 1: [('اتين',), ('السين',)], 2: [('الاصم',)], 3: [('الاجوف',)], 4: [('الاله',), ('المره',)]}
for i, u in enumerate(U):
    u["etkinlik"].append({"tip": "bosluk", "ar": True, "baslik": "Metinden boşluk doldurma", "yon": "İzzî’nin kendi ibaresi. Eksik kelimeyi yazın.", "kay": "İzzî, " + u["ar"], "maddeler": [kloz('izzi', i, *a) for a in KL[i]]})

json.dump({"id": "izzi", "baslik": "İzzî Çalışma Kitabı", "giris": "İzzî’nin beş bölümüne göre: kâide ve istisna kutuları, örnek fiiller, adım adım i‘lâl, tahlil, tablolar ve metinden boşluk doldurma. Arapça kutulara harekesiz yazsanız da kabul edilir.", "uniteler": U},
          open('../../data/kitap/calisma/izzi.json', 'w'), ensure_ascii=False, indent=1)
print('ok', len(U))
