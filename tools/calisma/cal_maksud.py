import json
from kloz import kloz
U = []

U.append({"ad": "Mukaddime ve bâblar", "ar": "المقدمة والأبواب", "bolum": 0,
 "hedef": ["Aslî – ziyadeli fiil ayrımını yapmak", "Maksûd’un sülâsî mezîd taksimini (rubâî, humâsî, südâsî) kullanmak", "Basra ve Kûfe görüşünü ayırmak"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Kâideler", "p": [
    "Maksûd fiilleri **aslî** (sülâsî, rubâî) ve **ziyadeli** (mezîd) diye ikiye ayırır. Mezîd bâbları mâzînin harf sayısına göre adlandırır: dört harfli **rubâî**, beş harfli **humâsî**, altı harfli **südâsî**.",
    "Binâ sülâsî mezîdi on iki bâb sayar; Maksûd ise on dört bâb sayar (if‘anlele ve if‘anlâ gibi mülhakları da katar)."],
   "tablo": [["Harf sayısı", "Maksûd’daki adı", "Bâblar"], ["4", "rubâî", "أَفْعَلَ، فَعَّلَ، فَاعَلَ"], ["5", "humâsî", "اِنْفَعَلَ، اِفْتَعَلَ، اِفْعَلَّ، تَفَعَّلَ، تَفَاعَلَ"], ["6", "südâsî", "اِسْتَفْعَلَ، اِفْعَوْعَلَ، اِفْعَوَّلَ، اِفْعَالَّ، اِفْعَنْلَلَ، اِفْعَنْلَى"]],
   "kaide": ["Basralılara göre kelimelerin aslı **masdar**dır; fiil ondan türer. Kûfelilere göre asıl fiildir."],
   "istisna": ["«أَبَى يَأْبَى» boğaz harfi yokken üçüncü bâbdan gelmiştir: şâz."]},
  {"tip": "tablo", "baslik": "Harf sayısı ve grup", "yon": "Grubu «rubâî / humâsî / südâsî» diye yazın.",
   "satirlar": [["Mâzî", "Harf sayısı", "Grup"], ["أَكْرَمَ", "?4|dört", "?rubâî|rubai"], ["اِنْكَسَرَ", "?5|beş", "?humâsî|humasi"], ["اِسْتَخْرَجَ", "?6|altı", "?südâsî|sudasi"], ["تَبَاعَدَ", "?5|beş", "?humâsî|humasi"], ["فَرَّحَ", "?4|dört", "?rubâî|rubai"], ["اِحْمَارَّ", "?6|altı", "?südâsî|sudasi"]]},
  {"tip": "tahlil", "maddeler": [
    {"k": "تَكَلَّمَ", "alan": [["Asıl / mezîd", ["Aslî sülâsî", "Aslî rubâî", "Mezîd"], 2], ["Grup", ["rubâî", "humâsî", "südâsî"], 1], ["Kök", ["ت ك ل", "ك ل م", "ت ك م"], 1]], "a": "Baştaki «ت» ve şedde ziyadedir; kök «ك ل م»."},
    {"k": "دَحْرَجَ", "alan": [["Asıl / mezîd", ["Aslî sülâsî", "Aslî rubâî", "Mezîd"], 1], ["Muzâri‘", ["يَدْحَرِجُ", "يُدَحْرِجُ", "يَتَدَحْرَجُ"], 1]]},
    {"k": "اِسْتَغْفَرَ", "alan": [["Asıl / mezîd", ["Aslî sülâsî", "Aslî rubâî", "Mezîd"], 2], ["Grup", ["rubâî", "humâsî", "südâsî"], 2], ["Kök", ["غ ف ر", "س غ ف", "ت غ ف"], 0]]}]},
  {"tip": "dy", "maddeler": [
    {"s": "Maksûd’da “rubâî” sözü hem dört harfli aslî fiil hem de dört harfli mezîd bâblar için kullanılır.", "d": True, "a": "Bu yüzden bağlama bakmak gerekir: «دَحْرَجَ» aslî rubâî, «أَكْرَمَ» mezîd rubâîdir."},
    {"s": "Maksûd’a göre fiilin aslı masdardır.", "d": True, "a": "Maksûd Basra görüşünü esas alır."}]}
 ]})

U.append({"ad": "Masdar, mâzî, muzâri‘, emir; fâil ve mef‘ûl", "ar": "المصدر والماضي والمضارع والأمر", "bolum": 1,
 "hedef": ["Mîmî masdar ve zaman-mekân vezinlerini bulmak", "Mâzîden meçhûl yapmak", "Fâil vezninin mâzînin ayn harekesine bağlı olduğunu görmek"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Kâideler", "kaide": [
    "Sülâsînin gayr-i mîmî masdarı **semâî**dir: ezberlenir, kıyas yapılmaz. Sülâsî olmayanın masdarı **kıyâsî**dir.",
    "Mîmî masdar, zaman ve mekân: muzâri‘nin ayn’ı fethalı veya dammeli ise hepsi «مَفْعَلٌ»; kesreli ise masdar «مَفْعَلٌ», zaman-mekân «مَفْعِلٌ».",
    "Sülâsîden fazla fiilde mîmî masdar, zaman, mekân ve mef‘ûl **meçhûl muzâri‘ vezninde**dir; muzâraat harfi dammeli mîme döner: «يُكْرَمُ → مُكْرَمٌ». Fâil ayn kesresiyledir: «مُكْرِمٌ».",
    "Meçhûl mâzî: son harf ma‘lûmdaki gibi kalır, sondan bir önceki kesrelenir, sâkin olan sâkin kalır, geri kalan harekeliler dammelenir."],
   "istisna": ["Muzâri‘ ayn’ı dammeli olduğu hâlde zaman-mekânı kesreyle gelenler şâzdır: «مَطْلِعٌ، مَغْرِبٌ، مَسْجِدٌ، مَشْرِقٌ، مَسْكِنٌ، مَنْبِتٌ».", "«مَرْجِعٌ» ve «مَصِيرٌ» masdar oldukları hâlde kesreyle gelmiştir."]},
  {"tip": "tablo", "baslik": "Mîmî masdar ve zaman-mekân", "satirlar": [["Fiil", "Mîmî masdar", "Zaman-mekân"], ["نَصَرَ يَنْصُرُ", "?مَنْصَرٌ", "?مَنْصَرٌ"], ["فَتَحَ يَفْتَحُ", "مَفْتَحٌ", "?مَفْتَحٌ"], ["جَلَسَ يَجْلِسُ", "?مَجْلَسٌ", "?مَجْلِسٌ"], ["ضَرَبَ يَضْرِبُ", "?مَضْرَبٌ", "مَضْرِبٌ"], ["أَخْرَجَ يُخْرِجُ", "?مُخْرَجٌ", "?مُخْرَجٌ"], ["اِسْتَخْرَجَ يَسْتَخْرِجُ", "مُسْتَخْرَجٌ", "?مُسْتَخْرَجٌ"]]},
  {"tip": "tablo", "baslik": "Ma‘lûmdan meçhûl mâzî", "satirlar": [["Ma‘lûm", "Meçhûl"], ["نَصَرَ", "?نُصِرَ"], ["أَكْرَمَ", "?أُكْرِمَ"], ["فَرَّحَ", "?فُرِّحَ"], ["قَاتَلَ", "?قُوتِلَ"], ["دَحْرَجَ", "?دُحْرِجَ"], ["تَكَلَّمَ", "?تُكُلِّمَ"], ["اِسْتَخْرَجَ", "?اُسْتُخْرِجَ"]]},
  {"tip": "sec", "maddeler": [
    {"s": "Hangisinin hemzesi vasl hemzesi **değildir**?", "k": ["اِبْنٌ", "اِسْمٌ", "اِنْكَسَرَ", "أَكْرَمَ"], "d": 3, "a": "«أَكْرَمَ»nin hemzesi kat‘ hemzesidir; dercde de okunur."},
    {"s": "Mâzîsi «فَعُلَ» olan fiilin fâil vezni nedir?", "k": ["فَاعِلٌ", "فَعِيلٌ / فَعْلٌ", "مُفْعِلٌ", "أَفْعَلُ"], "d": 1, "a": "Maksûd: «عَظِيمٌ» ve «ضَخْمٌ» veznindedir."},
    {"s": "Lâzım «فَعِلَ» fiilinden renk bildiren sıfat hangi vezindedir?", "k": ["فَاعِلٌ", "أَفْعَلُ – فَعْلَاءُ", "مَفْعُولٌ", "فَعَّالٌ"], "d": 1, "a": "«أَحْمَرُ – حَمْرَاءُ»."},
    {"s": "Sülâsî fiillerin ism-i mef‘ûl vezni nedir?", "k": ["مُفْعَلٌ", "مَفْعُولٌ", "فَعِيلٌ", "مَفْعَلٌ"], "d": 1, "a": "«مَجْبُورٌ» gibi; «فَعِيلٌ» (كَثِيرٌ) da mef‘ûl mânâsında gelir."}]},
  {"tip": "eslestir", "baslik": "Mübalağa vezinleri", "ciftler": [["جَهُولٌ", "فَعُولٌ"], ["صِدِّيقٌ", "فِعِّيلٌ"], ["كَذَّابٌ", "فَعَّالٌ"], ["مِدْرَارٌ", "مِفْعَالٌ"], ["مِسْكِيرٌ", "مِفْعِيلٌ"], ["لُعَنَةٌ", "فُعَلَةٌ"]]}
 ]})

U.append({"ad": "Sahih fiillerin tasrîfi ve te’kîd nûnu", "ar": "تصريف الأفعال الصحيحة", "bolum": 2,
 "hedef": ["Rubâî, humâsî ve südâsîde altı vechi (mâzî, muzâri‘, emir, nehiy, fâil, mef‘ûl) çekmek", "Te’kîd nûnlarının nereye girip girmediğini bilmek"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Kâideler", "kaide": [
    "Mâzî, müstakbel, emir ve nehiy on dört vecih üzere çekilir; emir ve nehyin ma‘lûmunda mütekellim yoktur.",
    "Sakîle nûn fethalıdır; tesniyede ve cem‘-i müennesde kesrelidir. Hafîfe sâkindir; tesniyeye ve cem‘-i müennese girmez.",
    "«أَكْرَمَ» bâbının muzâri‘sinde hemze atılmıştır: mütekellimde iki hemze birleşmesin diye (أُؤَكْرِمُ), sonra bâbın tamamı buna uydurulmuştur."]},
  {"tip": "tablo", "baslik": "Altı vecih", "yon": "Eksik kalıpları yazın.",
   "satirlar": [["Mâzî", "Muzâri‘", "Fâil", "Mef‘ûl", "Emir", "Nehiy"],
     ["دَحْرَجَ", "يُدَحْرِجُ", "?مُدَحْرِجٌ", "?مُدَحْرَجٌ", "?دَحْرِجْ", "لَا تُدَحْرِجْ"],
     ["أَخْرَجَ", "?يُخْرِجُ", "مُخْرِجٌ", "?مُخْرَجٌ", "?أَخْرِجْ", "?لَا تُخْرِجْ"],
     ["اِكْتَسَبَ", "?يَكْتَسِبُ", "?مُكْتَسِبٌ", "مُكْتَسَبٌ", "?اِكْتَسِبْ", "لَا تَكْتَسِبْ"],
     ["اِسْتَغْفَرَ", "يَسْتَغْفِرُ", "?مُسْتَغْفِرٌ", "?مُسْتَغْفَرٌ", "اِسْتَغْفِرْ", "?لَا تَسْتَغْفِرْ"]]},
  {"tip": "cekim", "baslik": "Gâib emri, sakîle nûnla", "yon": "Maksûd’un örneği: «لَيَنْصُرَنَّ…».", "kok": "نصر", "bab": 1, "bolum": "tekS", "bos": [1, 2, 3, 4, 5, 6]},
  {"tip": "ilal", "baslik": "«اِدَّثَّرَ» nasıl oldu?", "adimlar": [["تَدَثَّرَ", "Asıl: «تَفَعَّلَ» bâbı", "تَدَثَّرَ"], ["تَدَثَّرَ", "«ت» dâle çevrilip sonraki dâle idgâm edildi", "دَّثَّرَ"], ["دَّثَّرَ", "Sâkinle başlanmaz; vasl hemzesi getirildi", "?اِدَّثَّرَ"]]},
  {"tip": "dy", "maddeler": [
    {"s": "Hafîfe nûn «لَيَنْصُرَانِ» gibi tesniyeye girer.", "d": False},
    {"s": "Müfred muhâtabada nûndan önceki harf kesrelidir: «لَتَنْصُرِنَّ».", "d": True},
    {"s": "«اِشْهَابَّ» gibi südâsî fiillerin emri de şeddeli gelir: «اِشْهَابَّ».", "d": True, "a": "Maksûd: emir ve nehiy, masdar dışında mâzî gibidir."}]}
 ]})

U.append({"ad": "Faydalar: ta‘diye, bâb mânâları, ibdâl", "ar": "فصل في الفوائد", "bolum": 3,
 "hedef": ["Lâzımı müteaddî yapan üç yolu bilmek", "«أَفْعَلَ» hemzesinin ve «اِسْتَفْعَلَ» sîninin mânâlarını ayırmak", "Ziyade harflerini (اليوم تنساه) tanımak"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Kâideler", "kaide": [
    "Lâzım fiil üç yolla müteaddî olur: başa **hemze** (أَخْرَجْتُهُ), aynın **şeddesi** (خَرَّجْتُهُ), sona **cer harfi** (خَرَجْتُ بِهِ).",
    "Ziyade harfleri ondur: «اَلْيَوْمَ تَنْسَاهُ». Üç harften uzun bir kelimede bu harflerden biri varsa zâiddir; ancak o harf atılınca mânâ kalmıyorsa zâid değildir («وَسْوَسَ»).",
    "Rubâî bâblarının hepsi müteaddîdir (دَرْبَخَ hariç); humâsînin hepsi lâzımdır (ifte‘ale, tefa‘‘ale, tefâ‘ale hariç); südâsînin hepsi lâzımdır (istef‘ale hariç)."]},
  {"tip": "eslestir", "baslik": "«أَفْعَلَ» hemzesinin mânâları", "ciftler": [["أَكْرَمْتُهُ", "Ta‘diye"], ["أَمْشَى الرَّجُلُ", "Sayrûret (davar sahibi oldu)"], ["أَبْخَلْتُهُ", "Vicdân (cimri buldum)"], ["أَحْصَدَ الزَّرْعُ", "Haynûnet (biçme vakti geldi)"], ["أَشْكَيْتُهُ", "İzâle (şikâyetini giderdim)"]]},
  {"tip": "eslestir", "baslik": "«اِسْتَفْعَلَ» sîninin mânâları", "ciftler": [["أَسْتَغْفِرُ اللّٰهَ", "Talep"], ["اِسْتَخْبَرَ", "Sual (haber sordu)"], ["اِسْتَحْجَرَ الطِّينُ", "Tahavvül (taşlaştı)"], ["اِسْتَكْرَمْتُهُ", "İ‘tikâd (kerîm saydım)"]]},
  {"tip": "tahlil", "baslik": "Müteaddî yapma yolu", "maddeler": [
    {"k": "أَذْهَبْتُهُ", "alan": [["Yol", ["Hemze", "Ayn şeddesi", "Cer harfi"], 0]]},
    {"k": "فَرَّحْتُهُ", "alan": [["Yol", ["Hemze", "Ayn şeddesi", "Cer harfi"], 1]]},
    {"k": "ذَهَبْتُ بِهِ", "alan": [["Yol", ["Hemze", "Ayn şeddesi", "Cer harfi"], 2]]}]},
  {"tip": "sec", "maddeler": [
    {"s": "Hangisi ziyade harflerinden (اليوم تنساه) **değildir**?", "k": ["س", "ت", "ر", "م"], "d": 2},
    {"s": "Hangi humâsî bâb lâzım ile müteaddî arasında müşterektir?", "k": ["اِنْفَعَلَ", "اِفْتَعَلَ", "اِفْعَلَّ", "Hiçbiri"], "d": 1}]}
 ]})

U.append({"ad": "Mu‘teller, muzâ‘af ve mehmûz", "ar": "المعتلات والمضاعف والمهموز", "bolum": 4,
 "hedef": ["İ‘lâl kaidelerini adım adım uygulamak", "Kelimenin aslını bulmak", "Mu‘tel, muzâ‘af ve mehmûzdan emir yapmak"],
 "etkinlik": [
  {"tip": "bilgi", "baslik": "Kâideler", "kaide": [
    "Harekeli vâv/yâ, öncesi fethalı ise elife döner: «قَوَلَ → قَالَ», «رَمَيَ → رَمَى».",
    "Öncesi sâkin sahih harf olan harekeli vâv/yânın harekesi o harfe nakledilir: «يَقْوُلُ → يَقُولُ».",
    "Lâm’ül-fiildeki harekeli vâv/yâ, öncesi harekeli ise sâkin kılınır (mansûb değilse): «يَغْزُوُ → يَغْزُو».",
    "Sâkin vâv öncesi kesreli ise yâya döner; sâkin yâ öncesi dammeli ise vâva döner: «يُيْسِرُ → يُوسِرُ».",
    "Misâl-i vâvînin «يَفْعِلُ» muzâri‘sinde vâv düşer: «وَعَدَ يَعِدُ – عِدْ»."],
   "istisna": ["«خُذْ، كُلْ، مُرْ» emirleri kıyas dışıdır; çok kullanıldıkları için hemze düşmüştür."]},
  {"tip": "ilal", "baslik": "Adım adım: «قِيلَ»", "adimlar": [["قُوِلَ", "Meçhûl asıl", "قُوِلَ"], ["قُوِلَ", "Vâvın kesresinden önce damme ağır geldi; kâf sâkin kılındı, kesre ona nakledildi", "قِوْلَ"], ["قِوْلَ", "Öncesi kesreli sâkin vâv yâya döner", "?قِيلَ"]]},
  {"tip": "ilal", "baslik": "Adım adım: «غَزَوْا»", "adimlar": [["غَزَوُوا", "Asıl", "غَزَوُوا"], ["غَزَوُوا", "Harekeli vâv, öncesi fethalı: elife döndü", "غَزَاوْا"], ["غَزَاوْا", "İki sâkin birleşti; dönen elif atıldı", "?غَزَوْا"]]},
  {"tip": "tablo", "baslik": "Aslından son hâline", "rtl": True, "satirlar": [["Aslı", "Son hâli"], ["قَوَلَ", "?قَالَ"], ["بَيَعَ", "?بَاعَ"], ["يَقْوُلُ", "?يَقُولُ"], ["يَخْوَفُ", "?يَخَافُ"], ["يَرْمِيُ", "?يَرْمِي"], ["مَقْوُولٌ", "?مَقُولٌ"], ["مَكْيُولٌ", "?مَكِيلٌ"], ["قَاوِلٌ", "?قَائِلٌ"], ["غَازِيٌ", "?غَازٍ"], ["مَغْزُووٌ", "?مَغْزُوٌّ"]]},
  {"tip": "tablo", "baslik": "Emr-i hâzır yapın", "satirlar": [["Fiil", "Emir"], ["قَالَ يَقُولُ", "?قُلْ"], ["وَعَدَ يَعِدُ", "?عِدْ"], ["وَهَبَ يَهَبُ", "?هَبْ"], ["غَزَا يَغْزُو", "?اُغْزُ"], ["رَمَى يَرْمِي", "?اِرْمِ"], ["وَقَى يَقِي", "?قِ"], ["رَوَى يَرْوِي", "?اِرْوِ"], ["مَدَّ يَمُدُّ", "?مُدَّ|مُدُّ|مُدِّ|اُمْدُدْ"], ["أَخَذَ يَأْخُذُ", "?خُذْ"], ["أَمَرَ يَأْمُرُ", "?مُرْ"]]},
  {"tip": "sec", "maddeler": [
    {"s": "«قُلْنَ» kelimesinin aslı nedir?", "k": ["قَوَلْنَ", "قَالْنَ", "قُوِلْنَ", "قَيَلْنَ"], "d": 0, "a": "«قَوَلْنَ → قَالْنَ → قَلْنَ → قُلْنَ»: vâvî olduğu için kâf dammelenir."},
    {"s": "«هَذَا غَازٍ» – yâ neden düştü?", "k": ["Cezm yüzünden", "Yâ ile tenvîn iki sâkin olarak birleştiği için", "Vakf yüzünden", "Muzâ‘af olduğu için"], "d": 1, "a": "Elif-lâm gelince tenvîn düşer, yâ geri gelir: «الْغَازِي»."},
    {"s": "Sâkin hemze öncesi fethalı ise ne olabilir?", "k": ["Mutlaka kalır", "Elife çevrilebilir: «يَأْكُلُ → يَاكُلُ»", "Vâva çevrilir", "Düşer"], "d": 1}]}
 ]})

KL = {0: [('الحلق',)], 1: [('المصدر',), ('سماعي',), ('مفعل',)], 2: [('الخفيفه',)], 3: [('متعديا',), ('اليوم',)], 4: [('الفا',), ('اجوف',)]}
for i, u in enumerate(U):
    u["etkinlik"].append({"tip": "bosluk", "ar": True, "baslik": "Metinden boşluk doldurma", "yon": "Maksûd’un kendi ibaresi. Eksik kelimeyi yazın.", "kay": "Maksûd, " + u["ar"], "maddeler": [kloz('maksud', i, *a) for a in KL[i]]})

json.dump({"id": "maksud", "baslik": "Maksûd Çalışma Kitabı", "giris": "Maksûd’un beş bölümüne göre: kâideler ve istisnalar, adım adım i‘lâl cetvelleri, tahlil, tablo ve metinden boşluk doldurma. Arapça kutulara harekesiz yazsanız da kabul edilir.", "uniteler": U},
          open('../../data/kitap/calisma/maksud.json', 'w'), ensure_ascii=False, indent=1)
print('ok', len(U))
