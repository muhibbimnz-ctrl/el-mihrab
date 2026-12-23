"""Kâfiye çalışma kitabı (Nahiv.unite_ayetli düzeni), kısım kısım: KISIM listesi. Yeni kısım hep SONA eklenir (ünite sıraları değişmesin; banka anahtarı = ünite sırası).
Çalıştır: export HAREKE=1; for n in 1 2 3 4 …; do python3 kisa.py kafiye$n.kisa serh_kafiye$n.txt; done; python3 serh.py kafiye serh_kafiye*.txt
          python3 kisa.py banka_kafiye.kisa banka_kafiye.txt && python3 cal_kafiye.py"""
from ortak import yaz
from cal_nahiv import Nahiv
N = Nahiv('kafiye', 'Kâfiye')
R = lambda b, a, z: [f'{b}.{i}' for i in range(a, z + 1)]
G = ['Mukaddime', 'Gayr-i munsarif', 'Fâil bahisleri', 'Mübtedâ ve haber', 'Merfûâtın kalanı']
S = ['Sayı, cins, cemi', 'Fiile benzeyen isimler']
B = ['Zamir ve işaret', 'Mevsûl, ism-i fiil, zarf']
T = ['Mecrûrât', 'Tâbiler']
M = ['Mef‘ûller', 'Zarf, leh, maah', 'Hâl ve temyîz', 'İstisnâ', 'Mansûbâtın kalanı']
GIRIS = 'Kitabın tamamı yedi kısımdır: merfûât (1–15. üniteler), mansûbât (17–30), mecrûrât ile tâbiler (32–38), mebnî isimler (40–46), sayı, cemi ve türemiş isimler (48–55), fiiller (57–62) ve harfler (64–72). Her kısmın sonunda deneme, en sonda bitiriş denemesi vardır. Her ünitede sıra şöyledir: kâideyi hatırlama, âyetin hangi kâideye delil olduğunu bulma, âyet ve hadis i‘râbı, cümle ve dönüştürme, seçeneksiz kendi i‘râbınız ve metinden boşluk doldurma.'
BIR = [
 ('Kelime ve kelâm', 'الكلمة والكلام', R(0, 0, 3), G[0], ['Tarifin her kaydının neyi çıkardığını söylemek', 'Kelâmı altı ihtimalden ayırmak']),
 ('İsim ve mu‘reb', 'الاسم والمعرب', R(0, 4, 5), G[0], ['İsmin beş hâssasını bilmek', 'Mu‘rebin tarifi ile hükmünü ayırmak']),
 ('İ‘râb ve âmil', 'الإعراب والعامل', R(1, 0, 1), G[0], ['Ref‘, nasb ve cerrin neyi gösterdiğini söylemek', 'Âmil, mânâ, i‘râb zincirini kurmak']),
 ('İ‘râb alâmetleri', 'علامات الإعراب', R(1, 2, 4), G[0], ['Her isim çeşidinin alâmetini bilmek', 'Teazzür ile istiskāli ayırmak']),
 ('Dokuz illet, adl ve vasıf', 'العلل والعدل والوصف', R(2, 0, 3), G[1], ['Dokuz illeti misalleriyle saymak', 'Adl ile vasfın şartlarını uygulamak']),
 ('Te’nîs, ucme, cemi', 'التأنيث والعجمة والجمع', R(2, 4, 6), G[1], ['Her illetin şartını kelimeye uygulamak', '«حَضَاجِر» ve «سَرَاوِيل» itirazlarını cevaplamak']),
 ('Terkîb, elif-nûn, fiil vezni, nekrelik', 'التركيب والألف والنون ووزن الفعل', R(2, 7, 10), G[1], ['«رَحْمَان» ihtilafını açıklamak', 'Alem nekre olunca ne kaldığını hesaplamak']),
 ('Fâil ve sırası', 'الفاعل وتقديمه وتأخيره', R(3, 0, 3), G[2], ['Fâilin öne ve sona gelmesinin vâcib olduğu yerleri saymak', 'Zamirin nereye dönebileceğini bilmek']),
 ('Fiilin hazfi ve tenâzu‘', 'حذف الفعل والتنازع', ['3.4'] + R(4, 0, 2), G[2], ['Mahzûf fiili takdir etmek', 'Tenâzu‘da iki mezhebi uygulamak']),
 ('Nâib-i fâil', 'مفعول ما لم يسم فاعله', R(5, 0, 1), G[2], ['Nâib-i fâil olamayan dört mef‘ûlü sebebiyle bilmek', 'Adaylar arasında sırayı gözetmek']),
 ('Mübtedâ ve haberin tarifi', 'تعريف المبتدأ والخبر', R(6, 0, 2), G[3], ['Mübtedânın iki çeşidini ayırmak', 'Sıfat ile ismin uyumuna göre i‘râb vermek']),
 ('Nekre mübtedâ ve cümle haber', 'الابتداء بالنكرة والخبر الجملة', R(6, 3, 4), G[3], ['Altı tahsîs sebebini bulmak', 'Cümle haberde âidi göstermek']),
 ('Takdîm ve te’hîr', 'تقديم المبتدأ والخبر', R(6, 5, 6), G[3], ['Dört ve dört vâcib yeri karşılaştırmak', 'Sıra değişince ne bozulduğunu söylemek']),
 ('Taaddüd, fâ ve hazif', 'تعدد الخبر ودخول الفاء والحذف', R(6, 7, 8), G[3], ['Habere fâ girmesinin şartını bilmek', 'Haberin vâcib hazfindeki dört yeri saymak']),
 ('«إِنَّ» haberi, «لَا» haberi, «مَا» ismi', 'خبر إن ولا واسم ما', R(7, 0, 2), G[4], ['Üç merfû‘u birbirinden ayırmak', 'İki «لَا»nın farkını söylemek']),
]
# 2. kısım: mansûbât
IKI = [
 ('Mef‘ûl-i mutlak', 'المفعول المطلق', R(8, 0, 2), M[0], ['Te’kîd, nev‘ ve adedi ayırmak', 'Mahzûf fiili takdir etmek']),
 ('Mef‘ûl-i mutlakta vâcib hazif', 'حذف فعل المفعول المطلق وجوبا', R(8, 3, 5), M[0], ['Altı kıyâsî yeri şartlarıyla saymak', 'Kendisini ve başkasını te’kîdi ayırmak']),
 ('Mef‘ûlün bih ve münâdâ', 'المفعول به والمنادى', R(9, 0, 1) + R(10, 0, 1), M[0], ['Vâcib hazfin dört bâbını bilmek', 'Münâdânın dört hâlini i‘râb etmek']),
 ('Münâdânın tâbileri', 'توابع المنادى', R(10, 2, 5), M[0], ['Hangi tâbinin iki vecihli olduğunu bilmek', '«يَا غُلَامِي»nin şekillerini saymak']),
 ('Terhîm, nüdbe, nidâ harfinin hazfi', 'الترخيم والندبة', R(11, 0, 3), M[0], ['Terhîmde ne kadar kesileceğini hesaplamak', 'Nidâ harfinin düşmediği yerleri bilmek']),
 ('İştigāl', 'الاشتغال', R(12, 0, 4), M[0], ['Beş hükmü sebepleriyle ayırmak', 'Kamer 49 ile 52 arasındaki farkı açıklamak']),
 ('Tahzîr ve mef‘ûlün fîh', 'التحذير والمفعول فيه', ['12.5'] + R(13, 0, 1), M[1], ['Tahzîrin câiz kalıplarını kurmak', 'Hangi mekânın nasb edileceğini bilmek']),
 ('Mef‘ûlün leh ve mef‘ûlün maah', 'المفعول له والمفعول معه', R(13, 2, 4), M[1], ['Lâmın düşme şartlarını uygulamak', 'Atıf ile maiyye arasında seçim yapmak']),
 ('Hâl', 'الحال', R(14, 0, 4), M[2], ['Hâlin âmilini bulmak', 'Hâl cümlesinin bağını kurmak']),
 ('Temyîz', 'التمييز', R(15, 0, 5), M[2], ['Müfredden ve nisbetten temyîzi ayırmak', 'Temyîzin kime ait olduğunu bulmak']),
 ('Müstesnâ', 'المستثنى', R(16, 0, 3), M[3], ['Nasb, bedel ve müferrağı ayırmak', 'Munkatı‘ istisnâyı tanımak']),
 ('Mahalle göre bedel, «غَيْر» ve «إِلَّا»', 'البدل على المحل وغير', R(16, 4, 7), M[3], ['Lafza bedelin niçin olmadığını söylemek', '«غَيْر»e doğru i‘râbı vermek']),
 ('«كَانَ» haberi, «إِنَّ» ismi', 'خبر كان واسم إن', R(17, 0, 2), M[4], ['«إِنْ خَيْرًا فَخَيْرٌ»in dört veçhini kurmak', '«أَمَّا أَنْتَ» misalini açmak']),
 ('Cinsi nefyeden «لَا» ve «مَا» haberi', 'لا النافية للجنس وخبر ما', R(17, 3, 7), M[4], ['«لَا حَوْلَ وَلَا قُوَّةَ»nin beş veçhini saymak', '«مَا»nın amelinin bittiği yerleri bilmek']),
]
# 3. kısım: mecrûrât ve tâbiler
UC = [
 ('Mecrûrât ve mânevî izâfet', 'المجرورات والإضافة المعنوية', R(18, 0, 2), T[0], ['İzâfetin hangi harf mânâsında olduğunu bulmak', 'Ta‘rîf ile tahsîsi ayırmak']),
 ('Lafzî izâfet ve câiz olmayan izâfetler', 'الإضافة اللفظية', R(18, 3, 5), T[0], ['“Yalnız hafiflik” kâidesinin neticelerini çıkarmak', '«مَسْجِدُ الْجَامِعِ» gibileri te’vil etmek']),
 ('Yâ’ya izâfet ve esmâ-i sitte', 'الإضافة إلى ياء المتكلم', R(19, 0, 1), T[0], ['Kelimeyi sonuna göre yâ’ya muzâf yapmak', '«ذُو»nun kullanılışını bilmek']),
 ('Na‘t', 'النعت', R(20, 0, 3), T[1], ['Hakikî ve sebebî na‘tta uyumu kurmak', 'Hangi ma‘rifenin neyle vasıflanacağını bilmek']),
 ('Atıf', 'العطف', R(21, 0, 3), T[1], ['Zamire atfın şartlarını uygulamak', 'İki ayrı âmile atıf ihtilafını açıklamak']),
 ('Te’kîd', 'التأكيد', R(22, 0, 3), T[1], ['Nisbet ve şümûl te’kîdini ayırmak', 'Zamiri «نَفْس» ile doğru te’kîd etmek']),
 ('Bedel ve atf-ı beyân', 'البدل وعطف البيان', R(23, 0, 2), T[1], ['Dört bedeli tanımak', 'Bedel ile atf-ı beyânı lafızda ayırmak']),
]
# 4. kısım: mebnî isimler
DORT = [
 ('Mebnî ve zamirin nev‘ileri', 'المبني والمضمر', ['24.0'] + R(25, 0, 2), B[0], ['Binâ sebeplerini saymak', 'Zamirin beş nev‘ini ve gizlendiği yerleri bilmek']),
 ('Munfasıl zamir ve nûn-ı vikâye', 'المنفصل ونون الوقاية', R(25, 3, 4) + ['26.0'], B[0], ['Munfasılın altı yerini saymak', 'Nûnun gerekli, câiz ve tercihli olduğu yerleri ayırmak']),
 ('Fasl, zamîr-i şe’n ve ism-i işaret', 'الفصل والشأن والإشارة', R(26, 1, 2) + R(27, 0, 1), B[0], ['Faslı mübtedâ olan zamirden ayırmak', 'İşaret edileni ve muhâtabı birlikte göstermek']),
 ('Mevsûl', 'الموصول', R(27, 2, 4), B[1], ['Sıla ve âidi bulmak', '«الَّذِي» ile haber verme alıştırmasını yapmak']),
 ('İsm-i fiil, sesler, mürekkebler', 'أسماء الأفعال والمركبات', R(28, 0, 2), B[1], ['«فَعَالِ»nin dört kullanışını ayırmak', '«خَمْسَةَ عَشَرَ» ile «بَعْلَبَكَّ»yi karşılaştırmak']),
 ('«كَمْ» ve kinayeler', 'كم والكنايات', R(29, 0, 1), B[1], ['İki «كَمْ»i ayırmak', '«كَمْ»in mahallini üç soruyla bulmak']),
 ('Mebnî zarflar', 'الظروف المبنية', R(29, 2, 4), B[1], ['«قَبْلُ» ve «بَعْدُ»nün hâllerini bilmek', '«مُذْ», «قَطُّ», «عَوْضُ»yu yerinde kullanmak']),
]
# 5. kısım: ma‘rife-nekre, sayı, cins, cemi, türemiş isimler
BES = [
 ('Ma‘rife, nekre ve sayılar', 'المعرفة والعدد', ['30.0'] + R(31, 0, 1), S[0], ['Altı ma‘rifeyi saymak', 'Sayıyı sayılanın cinsine göre kurmak']),
 ('Sayının temyîzi ve sıra sayıları', 'تمييز العدد', R(31, 2, 3), S[0], ['Üç grubun temyîzini doğru okumak', '«ثَالِثُ اثْنَيْنِ» ile «ثَالِثُ ثَلَاثَةٍ»yi ayırmak']),
 ('Müzekker ve müennes', 'المذكر والمؤنث', R(32, 0, 1), S[0], ['Hakikî ve lafzî müennesi ayırmak', 'Fiilde tâ’nın gerekli ve serbest olduğu yerleri bilmek']),
 ('Tesniye ve cemi', 'المثنى والمجموع', R(33, 0, 2), S[0], ['Maksûr ve memdûdun tesniyesini yapmak', '«قَاضُونَ» ve «مُصْطَفَوْنَ»yi açıklamak']),
 ('Cem‘in şartları ve çeşitleri', 'شروط الجمع وأنواعه', R(33, 3, 4), S[0], ['Vâv-nûn ile cemi olacak kelimeyi seçmek', 'Azlık ve çokluk vezinlerini bilmek']),
 ('Masdar, ism-i fâil, ism-i mef‘ûl', 'المصدر واسم الفاعل والمفعول', R(34, 0, 3), S[1], ['Amel şartlarını uygulamak', 'Kisâî ihtilafını açıklamak']),
 ('Sıfat-ı müşebbehe', 'الصفة المشبهة', R(35, 0, 2), S[1], ['İsm-i fâilden ayırmak', 'On sekiz meseleyi zamir hesabıyla çözmek']),
 ('İsm-i tafdîl', 'اسم التفضيل', R(36, 0, 3), S[1], ['Üç kullanışı ve uyumu bilmek', '«مَسْأَلَةُ الْكُحْلِ»yi açıklamak']),
]
# 6. kısım: fiiller
ALTI = [
 ('Fiil, mâzî ve muzâri', 'الفعل الماضي والمضارع', R(37, 0, 2), 'Fiiller', ['Mâzînin üç binâsını bilmek', 'Muzârinin i‘râbını dört grupta vermek']),
 ('Muzârinin nasbı', 'نواصب المضارع', R(38, 0, 2), 'Fiiller', ['«أَنْ»in çeşitlerini ayırmak', '«حَتَّى»dan sonra nasb ve ref‘i sebebiyle seçmek']),
 ('Muzârinin cezmi ve emir', 'جوازم المضارع والأمر', R(39, 0, 3), 'Fiiller', ['Cezâda fâ’nın gerektiği yerleri bilmek', 'Muzâriden emir yapmak']),
 ('Meçhul, müteaddî ve kalp fiilleri', 'المجهول والمتعدي وأفعال القلوب', R(40, 0, 3), 'Fiiller', ['Meçhulü doğru kurmak', 'İlgâ ile ta‘lîki ayırmak']),
 ('Nâkıs fiiller', 'الأفعال الناقصة', R(41, 0, 3), 'Fiiller', ['Her fiilin mânâsını söylemek', 'Haberin yerini sebebiyle bilmek']),
 ('Mukārebe, taaccüb, medih ve zem', 'أفعال المقاربة والتعجب والمدح', R(42, 0, 4), 'Fiiller', ['«مَا كَادَ» ihtilafını açıklamak', 'Taaccüb ve medih cümlesini i‘râb etmek']),
]
# 7. kısım: harfler
YEDI = [
 ('Harf-i cerler', 'حروف الجر', R(43, 0, 2), 'Harfler', ['«مِنْ», bâ ve lâmın mânâlarını ayırmak', 'Zâid harfi tanımak']),
 ('«رُبَّ», kasem ve isim olan harfler', 'رب والقسم', R(43, 3, 5), 'Harfler', ['Kasemin cevabını doğru kurmak', 'Bir harfin ne zaman isim olduğunu göstermek']),
 ('Kesra mı fetha mı: «إِنَّ» ve «أَنَّ»', 'كسر همزة إن وفتحها', R(44, 0, 2), 'Harfler', ['Yerine masdar koyma ölçüsünü kullanmak', 'İsme ref‘ ile atfı şartıyla yapmak']),
 ('Lâm, hafifletme ve kardeşler', 'اللام والتخفيف', R(44, 3, 4), 'Harfler', ['Hafif «إِنْ» ile «أَنْ»i ayırmak', '«لَكِنَّ, لَيْتَ, لَعَلَّ»yi yerinde kullanmak']),
 ('Atıf harfleri', 'الحروف العاطفة', R(45, 0, 2), 'Harfler', ['Vâv, fâ ve «ثُمَّ»yi ayırmak', 'Muttasıl ve munkatı‘ «أَمْ»i tanımak']),
 ('Tenbîh, nidâ, cevap ve ziyade', 'التنبيه والإيجاب والزيادة', R(46, 0, 2), 'Harfler', ['«نَعَمْ» ile «بَلَى»yı doğru kullanmak', 'Zâid harflerin yerlerini bilmek']),
 ('Tefsîr, masdar, tahdîd, istifhâm', 'التفسير والمصدر والاستفهام', R(47, 0, 2), 'Harfler', ['Üç «أَنْ»i birbirinden ayırmak', 'Hemze ile «هَلْ»in farkını söylemek']),
 ('Şart harfleri ve «كَلَّا»', 'حروف الشرط', R(48, 0, 2), 'Harfler', ['Kasem ile şart birleşince cevabı bulmak', '«أَمَّا» cümlesini açmak']),
 ('Tâ, tenvîn ve te’kîd nûnu', 'التاء والتنوين والنون', R(49, 0, 3), 'Harfler', ['Beş tenvîni ayırmak', 'Nûndan önceki harekeyi doğru vermek']),
]
# (üniteler, deneme adı, Arapçası, bankadaki anahtarı, boşluk paragrafları, hedef, açıklama)
KISIM = [
 (BIR, '1. kısım denemesi: merfûât', 'اختبار المرفوعات', 'd', ['0.1', '1.4', '2.9', '3.2', '6.0', '6.6'], 'Merfûâtı karışık cümlelerde tanımak ve i‘râb etmek', 'Mukaddimeden merfûâtın sonuna kadar bütün bahislerden karışık âyet, hadis ve cümleler. Kitaba bakmadan çözün; her etkinlikte hedef %80.'),
 (IKI, '2. kısım denemesi: mansûbât', 'اختبار المنصوبات', 'd2', ['8.0', '10.1', '12.0', '14.0', '15.0', '16.1', '17.3'], 'Mansûbâtı karışık cümlelerde tanımak ve i‘râb etmek', 'Mef‘ûl-i mutlaktan «مَا» haberine kadar bütün mansûbâttan karışık âyet, hadis ve cümleler. Kitaba bakmadan çözün; her etkinlikte hedef %80.'),
 (UC, '3. kısım denemesi: mecrûrât ve tâbiler', 'اختبار المجرورات والتوابع', 'd3', ['18.1', '18.3', '20.2', '21.1', '22.1', '23.0'], 'İzâfeti ve beş tâbiyi karışık cümlelerde tanımak ve i‘râb etmek', 'Mecrûrât ve beş tâbiden karışık âyet ve cümleler. Kitaba bakmadan çözün; her etkinlikte hedef %80.'),
 (DORT, '4. kısım denemesi: mebnî isimler', 'اختبار المبنيات', 'd4', ['24.0', '25.3', '26.1', '27.2', '28.2', '29.2'], 'Mebnî isimleri tanımak ve mahallini söylemek', 'Sekiz mebnî çeşidinden karışık âyet ve cümleler. Kitaba bakmadan çözün; her etkinlikte hedef %80.'),
 (BES, '5. kısım denemesi: sayı, cemi, türemiş isimler', 'اختبار الأسماء', 'd5', ['31.2', '32.1', '33.2', '34.2', '35.0', '36.1'], 'Sayı, cemi ve türemiş isimleri karışık cümlelerde i‘râb etmek', 'Ma‘rifeden ism-i tafdîle kadar olan bahislerden karışık âyet ve cümleler. Kitaba bakmadan çözün; her etkinlikte hedef %80.'),
 (ALTI, '6. kısım denemesi: fiiller', 'اختبار الأفعال', 'd6', ['37.2', '38.0', '39.1', '40.2', '41.1', '42.3'], 'Fiil bahislerini karışık cümlelerde tanımak ve i‘râb etmek', 'Mâzîden medih ve zem fiillerine kadar karışık âyet ve cümleler. Kitaba bakmadan çözün; her etkinlikte hedef %80.'),
 (YEDI, '7. kısım denemesi: harfler', 'اختبار الحروف', 'd7', ['43.1', '44.1', '45.1', '46.1', '48.1', '49.1'], 'Harfleri mânâsı ve ameliyle tanımak', 'Harf bahislerinden karışık âyet ve cümleler. Kitaba bakmadan çözün; her etkinlikte hedef %80.'),
 ([], 'Bitiriş denemesi: bütün Kâfiye', 'اختبار الكافية كلها', 'd8', ['0.5', '6.6', '12.2', '18.3', '25.3', '33.3', '38.1', '44.1'], 'Kitabın bütün bahislerini karışık cümlelerde tanımak ve i‘râb etmek', 'Mukaddimeden te’kîd nûnuna kadar bütün kitaptan karışık âyet, hadis ve cümleler. Kitaba bakmadan çözün; %80’e ulaşınca Kâfiye’yi bitirmiş sayabilirsiniz.'),
]
if __name__ == '__main__':
    import irab
    UN, PROG = [], []
    OKU = ['Kâfiye’de ilgili bölümü şerhiyle okuyun', '#/oku/kafiye']; TEK = [['Bugünün tekrarı', '#/tekrar'], ['Yanlışlarım', '#/yanlislar']]
    for no, (L, ad, ar, ak, kz, hd, ac) in enumerate(KISIM):
        ilk = len(UN)
        for j, u in enumerate(L):
            i = len(UN); UN.append(N.unite_ayetli(i, *u))
            PROG.append({"ad": u[0], "is": [OKU, [f'Ünite {i + 1}: {u[0]}', f'#/calisma/kafiye/{i}']]})
            if j % 4 == 3: PROG.append({"ad": "Tekrar", "is": TEK + [['Kâfiye alıştırması', '#/oku/kafiye/alistirma']]})
        D = N.deneme(kz, ac, '', ak) if not L else N.deneme(kz, ac, '', ak, {str(k + 1) for k in range(ilk, len(UN))}) if no else N.deneme(kz, ac, '', ak, {str(k) for k in range(1, 16)})
        D.update(ad=ad, ar=ar, grup='Deneme', hedef=[hd]); UN.append(D)
        PROG.append({"ad": ad, "is": [[f'Ünite {len(UN)}: {ad}', f'#/calisma/kafiye/{len(UN) - 1}']]})
    PROG.append({"ad": "Bitiriş", "is": [['Kâfiye alıştırması: %80 üstü', '#/oku/kafiye/alistirma'], ['Zayıf ünitelere dönün', '#/kitap/kafiye']]})
    L = [(f'ü{u + 1}.e{e}', E['irab']) for u, U in enumerate(UN) for e, E in enumerate(U['etkinlik']) if E.get('irab')]
    uy, nq = irab.denetle(L); print(f'{len(UN)} ünite, {len(L)} cümle ({nq} Kur’an, {sum(1 for _, C in L if C.get("h"))} hadis) denetlendi; {len(uy)} uyarı', *uy, sep='\n  ')
    for U in UN:
        for E in U['etkinlik']: E.pop('irab', None)
    yaz('kafiye', {"id": "kafiye", "baslik": "Kâfiye Çalışma Kitabı",
      "giris": GIRIS, "uniteler": UN, "program": PROG})
