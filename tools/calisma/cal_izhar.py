"""İzhâr çalışma kitabı: 24 ünite + genel deneme.
Çalıştır: cd tools/calisma && python3 cal_izhar.py && python3 irab.py --json ../../data/kitap/calisma/izhar.json"""
import json
from ortak import yaz
from cal_nahiv import Nahiv, D
N = Nahiv('izhar', 'İzhâr')
NP = [len(b['p']) for b in json.load(open(f'{D}/../../data/kitap/izhar.json', encoding='utf8'))['bolumler']]
R = lambda *bs: [f'{b}.{p}' for b in bs for p in range(NP[b])]
G1, G2, G3 = '1. bâb: Âmil', '2. bâb: Ma‘mûl', '3. bâb: İ‘râb'
UNITS = [  # ad, ar, paragraflar, grup, hedef
 ('Mukaddime; âmilin tarifi', 'المقدمة وتعريف العامل', R(0, 1), 'Mukaddime', ['Kelimenin üç kısmını hususiyetleriyle ayırmak', 'Muzâri‘in isme üç yönden benzeyişini açıklamak']),
 ('Âmilin kısımları; cer harfleri', 'أقسام العامل وحروف الجر', R(2), G1, ['Semâî–kıyâsî, lafzî–ma‘nevî ayrımını yapmak', 'Yirmi cer harfini mânâlarıyla saymak']),
 ('Müteallak; müstekarr ve lağv zarf', 'المتعلق والظرف المستقر واللغو', R(3, 4), G1, ['Câr-mecrûrun müteallakını bulmak', 'Müstekarr ve lağv zarfı ayırmak']),
 ('Cer harfinin hazfı; hazf ve îsâl', 'حذف الجار والحذف والإيصال', R(5, 6, 7), G1, ['Kıyâsî hazfın üç yerini göstermek', 'Hazf ve îsâlde mahallî i‘râbı vermek']),
 ('İnne ve kardeşleri; kesre ve fetha yerleri', 'إنّ وأخواتها وكسر إنّ وفتحها', R(8, 9), G1, ['Altı harfin amelini uygulamak', '«إِنَّ»nin kesre, fetha ve caiz yerlerini ayırmak']),
 ('Tahfîf; munkatı‘ illâ, lâ ve mâ', 'التخفيف وإلا ولا وما', R(10, 11), G1, ['Muhaffef «إِنْ/أَنْ»in hükümlerini uygulamak', 'Nefy-i cins «لَا»sı ile Hicâzî «مَا»yı i‘râb etmek']),
 ('Muzâri‘i nasbeden ve cezmedenler', 'نواصب المضارع وجوازمه', R(12), G1, ['Dört nâsıbın ve on beş câzimin amelini göstermek', 'Şart ve cezâyı i‘râb etmek']),
 ('Fiil; lâzım fiil; medih ve zem', 'الفعل اللازم والمدح والذم', R(13), G1, ['Her fiilin merfû‘unu bulmak', '«نِعْمَ/بِئْسَ» cümlesini i‘râb etmek']),
 ('Müteaddî fiil; kalp fiilleri; ta‘lîk', 'المتعدي وأفعال القلوب والتعليق', R(14, 15), G1, ['Bir, iki ve üç mef‘ûllü fiilleri ayırmak', 'İlga ve ta‘lîki göstermek']),
 ('Nâkıs fiiller ve mukârebe fiilleri', 'كان وأخواتها وأفعال المقاربة', R(16, 17), G1, ['Kâne ailesinin amelini uygulamak', '«عَسَى» ve «كَادَ»nın haberini ayırmak']),
 ('Müştaklar ve masdar', 'المشتقات والمصدر', R(18, 19, 20), G1, ['İsm-i fâil ve benzerlerinin amel şartlarını bilmek', 'Masdarın amelini göstermek']),
 ('Muzâf isim; tam mübhem isim', 'المضاف والاسم التام', R(21, 22), G1, ['Ma‘nevî ve lafzî izâfeti ayırmak', 'Sayıların temyîzini doğru vermek']),
 ('Fiil mânâsı; mânevî âmil', 'معنى الفعل والعامل المعنوي', R(23, 24, 25), G1, ['İsm-i fiilleri tanımak', 'İbtidâ ve muzâri‘in ref‘ âmilini açıklamak']),
 ('Ma‘mûl; mâzî ve cümlenin ma‘mûl oluşu', 'المعمول والجملة', R(26, 27), G2, ['Hiç ma‘mûl olmayanları saymak', 'Cümlenin mahallî i‘râbını vermek']),
 ('Fâil, nâib-i fâil; zamirler; te’nîs', 'الفاعل ونائبه والضمائر والتأنيث', R(28, 29, 30), G2, ['Fâil ve nâib-i fâili bulmak', 'Fiilin te’nîs ve sayıda uyumunu uygulamak']),
 ('Mübtedâ ve haber; diğer merfû‘lar', 'المبتدأ والخبر وبقية المرفوعات', R(31, 32), G2, ['Mübtedâ ve haberi i‘râb etmek', 'Habere fâ girmesini göstermek']),
 ('Mef‘ûller', 'المفاعيل', R(33, 34), G2, ['Beş mef‘ûlü ayırmak', 'Mef‘ûlün leh ve me‘ahın şartlarını bilmek']),
 ('Hâl ve temyîz', 'الحال والتمييز', R(35, 36), G2, ['Hâl ile temyîzi ayırmak', 'Sâhibü’l-hâli bulmak']),
 ('Müstesnâ ve diğer mansûblar', 'المستثنى وبقية المنصوبات', R(37, 38), G2, ['Müstesnânın i‘râb hâllerini uygulamak', '«غَيْر» ve «سِوَى»yı i‘râb etmek']),
 ('Mecrûrlar; meczûm; cezâya fâ', 'المجرورات والمجزوم والفاء في الجزاء', R(39, 40), G2, ['İki mecrûru göstermek', 'Cezâya fânın vâcib olduğu yerleri bilmek']),
 ('Sıfat; ma‘rife ve nekra', 'النعت والمعرفة والنكرة', R(41, 42), G2, ['Hakiki ve sebebî sıfatı ayırmak', 'Ma‘rifelerin derecelerini bilmek']),
 ('Atf, te’kîd, bedel, atf-ı beyân', 'العطف والتوكيد والبدل وعطف البيان', R(43, 44), G2, ['Atf harflerinin mânâlarını ayırmak', 'Bedelin dört çeşidini tanımak']),
 ('İ‘râbın taksimleri; munsarif ve gayr-i munsarif', 'الإعراب والمنصرف وغير المنصرف', R(45, 46), G3, ['İ‘râbın nevi ve alâmetlerini saymak', 'Gayr-i munsarifin dokuz sebebini uygulamak']),
 ('Takdîrî ve mahallî i‘râb; mebnî', 'الإعراب التقديري والمحلي والمبني', R(47, 48), G3, ['Takdîrî i‘râbın yedi yerini göstermek', 'Lâzım ve câiz binâyı ayırmak']),
]

if __name__ == '__main__':
    UN = [N.unite(i, *u) for i, u in enumerate(UNITS)] + [N.deneme(['2.7', '9.1', '16.0', '28.2', '35.0', '45.3', '48.30'], 'İzhâr’ın üç bâbından (âmil, ma‘mûl, i‘râb) karışık sorular. Kitaba bakmadan çözün; her etkinlikte hedef %80. Bu deneme İzhâr’ın bitiriş sınavıdır; geçtikten sonra Zurûf’a geçin.', 'zuruf')]
    A = [U['ad'] for U in UN]
    def g(*ix): return [[f'Ünite {i + 1}: {A[i]}', f'#/calisma/izhar/{i}'] for i in ix]
    OKU = ['İzhâr’da ilgili dersi şerhiyle okuyun', '#/oku/izhar']; TEK = [['Bugünün tekrarı', '#/tekrar'], ['İzhâr alıştırması', '#/oku/izhar/alistirma']]
    PROG = [{"ad": "Mukaddime", "is": [OKU] + g(0)}, {"ad": "Cer harfleri", "is": [OKU] + g(1)}, {"ad": "Müteallak ve hazf", "is": [OKU] + g(2, 3)}, {"ad": "Tekrar", "is": TEK},
            {"ad": "İnne ailesi", "is": [OKU] + g(4)}, {"ad": "Tahfîf; lâ ve mâ", "is": [OKU] + g(5)}, {"ad": "Nasb ve cezm", "is": [OKU] + g(6)}, {"ad": "Tekrar", "is": TEK + [['Yanlışlarım', '#/yanlislar']]},
            {"ad": "Fiil; medih ve zem", "is": [OKU] + g(7)}, {"ad": "Müteaddî ve kalp fiilleri", "is": [OKU] + g(8)}, {"ad": "Nâkıs ve mukârebe", "is": [OKU] + g(9)}, {"ad": "Tekrar", "is": TEK},
            {"ad": "Müştaklar ve masdar", "is": [OKU] + g(10)}, {"ad": "İzâfet ve temyîz", "is": [OKU] + g(11)}, {"ad": "Fiil mânâsı; mânevî âmil", "is": [OKU] + g(12)}, {"ad": "Tekrar", "is": TEK + [['Zayıf konularım', '#/rapor']]},
            {"ad": "Ma‘mûl ve cümle", "is": [OKU] + g(13)}, {"ad": "Fâil ve nâib-i fâil", "is": [OKU] + g(14)}, {"ad": "Mübtedâ ve haber", "is": [OKU] + g(15)}, {"ad": "Tekrar", "is": TEK},
            {"ad": "Mef‘ûller", "is": [OKU] + g(16)}, {"ad": "Hâl ve temyîz", "is": [OKU] + g(17)}, {"ad": "Müstesnâ", "is": [OKU] + g(18)}, {"ad": "Mecrûr ve meczûm", "is": [OKU] + g(19)}, {"ad": "Tekrar", "is": TEK + [['Yanlışlarım', '#/yanlislar']]},
            {"ad": "Sıfat; ma‘rife–nekra", "is": [OKU] + g(20)}, {"ad": "Diğer tâbiler", "is": [OKU] + g(21)}, {"ad": "İ‘râb ve munsarif", "is": [OKU] + g(22)}, {"ad": "Takdîrî, mahallî, mebnî", "is": [OKU] + g(23)}, {"ad": "Tekrar", "is": TEK},
            {"ad": "Genel deneme", "is": g(len(UN) - 1)},
            {"ad": "Bitiriş", "is": [['İzhâr alıştırması: %80 üstü', '#/oku/izhar/alistirma'], ['Zayıf ünitelere dönün; sonra Zurûf', '#/kitap/zuruf']]}]
    yaz('izhar', {"id": "izhar", "baslik": "İzhâr Çalışma Kitabı",
      "giris": "İzhâru’l-esrâr’ın 49 dersi 24 üniteye bölündü; sonda bitiriş denemesi var. Her ünitede şerhten hatırlatma ve doğru-yanlış, ardından geniş Pekiştirme: kelime kelime cümle i‘râbı (görev, i‘râb, alâmet), âmili bulma, doğru harekeyi seçme, cümle dönüştürme, künyeli Kur’an âyetlerinin i‘râbı ve İzhâr metninden boşluk doldurma. Kur’an i‘râbları Kur’an morfoloji verisindeki hâl ve kip etiketleriyle denetlenmiştir.",
      "uniteler": UN, "program": PROG})
