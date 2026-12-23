"""Âcurrûmiyye çalışma kitabı: 19 ünite + genel deneme.
Çalıştır: for n in 1 2; do python3 kisa.py acur$n.kisa serh_ajurrumiyye$n.txt; done; python3 serh.py ajurrumiyye serh_ajurrumiyye*.txt
          python3 kisa.py banka_acur.kisa banka_ajurrumiyye.txt && python3 cal_ajurrumiyye.py && python3 irab.py --json ../../data/kitap/calisma/ajurrumiyye.json"""
from ortak import yaz
from cal_nahiv import Nahiv
N = Nahiv('ajurrumiyye', 'Âcurrûmiyye')
R = lambda b, a, z: [f'{b}.{i}' for i in range(a, z + 1)]
UNITS = [
 ('Kelâm ve kısımları', 'الكلام وأقسامه', R(0, 0, 3), 'Kelâm ve i‘râb', ['Kelâmın dört şartını örnekte göstermek', 'İsim, fiil ve harfi alâmetiyle ayırmak']),
 ('İ‘râb nedir?', 'الإعراب وأقسامه', R(1, 0, 1), 'Kelâm ve i‘râb', ['Lafzî ve takdîrî i‘râbı ayırmak', 'Dört i‘râbın isme ve fiile paylaşımını bilmek']),
 ('Ref‘in alâmetleri', 'علامات الرفع', R(2, 0, 4), 'İ‘râb alâmetleri', ['Damme, vâv, elif ve nûnun yerlerini söylemek', 'Esmâ-i hamsenin şartlarını uygulamak']),
 ('Nasbın alâmetleri', 'علامات النصب', R(2, 5, 10), 'İ‘râb alâmetleri', ['Beş nasb alâmetini tanımak', 'Kesra ile mansûbu mecrûrdan ayırmak']),
 ('Cer ve cezmin alâmetleri', 'علامات الخفض والجزم', R(2, 11, 17), 'İ‘râb alâmetleri', ['Gayr-i munsarifin cerrini göstermek', 'Hazf ile cezmi uygulamak']),
 ('Mu‘reb kelimeler', 'المعربات', R(2, 18, 27), 'İ‘râb alâmetleri', ['Sekiz çeşidi tablosuyla saymak', 'Asıldan ayrılan üç şeyi söylemek']),
 ('Fiiller ve nâsıblar', 'الأفعال والنواصب', R(3, 0, 3), 'Fiiller', ['Üç fiilin hükmünü bilmek', 'On nâsıbı mânâsıyla kullanmak']),
 ('Câzimler', 'الجوازم', R(3, 4, 5), 'Fiiller', ['Tek ve iki fiil cezmedenleri ayırmak', 'Şart cümlesini i‘râb etmek']),
 ('Merfû‘lar ve fâil', 'المرفوعات والفاعل', R(4, 0, 1) + R(5, 0, 3), 'Merfû‘lar', ['Yedi merfû‘u saymak', 'Zâhir, bâriz ve müstetir fâili bulmak']),
 ('Nâib-i fâil', 'نائب الفاعل', R(6, 0, 1), 'Merfû‘lar', ['Mâzî ve muzâriyi meçhûl yapmak', 'Nâib-i fâili i‘râb etmek']),
 ('Mübtedâ ve haber', 'المبتدأ والخبر', R(7, 0, 8), 'Merfû‘lar', ['Haberin dört gayr-i müfred şeklini tanımak', 'Râbıtı göstermek']),
 ('Kâne, inne ve zanne', 'كان وإن وظن وأخواتها', R(8, 0, 3), 'Merfû‘lar', ['Üç ailenin amelini uygulamak', 'Harflerin mânâlarını ayırmak']),
 ('Na‘t, ma‘rife ve nekre', 'النعت والمعرفة والنكرة', R(9, 0, 2), 'Tâbiler', ['Sıfatın uyumunu kurmak', 'Beş ma‘rifeyi saymak']),
 ('Atf, te’kîd, bedel', 'العطف والتوكيد والبدل', R(10, 0, 2) + R(11, 0, 1) + R(12, 0, 2), 'Tâbiler', ['On atf harfinin mânâsını bilmek', 'Dört bedeli ayırmak']),
 ('Mef‘ûlün bih ve mef‘ûl-i mutlak', 'المفعول به والمصدر', R(13, 0, 1) + R(14, 0, 5) + R(15, 0, 2), 'Mansûblar', ['Mansûbları sorusuyla bulmak', 'Muttasıl ve munfasıl zamirleri kullanmak']),
 ('Zarflar ve hâl', 'الظرف والحال', R(16, 0, 1) + R(17, 0, 1), 'Mansûblar', ['Zarfı mübtedâ ve mef‘ûlden ayırmak', 'Hâlin üç şartını uygulamak']),
 ('Temyîz ve istisnâ', 'التمييز والاستثناء', R(18, 0, 1) + R(19, 0, 5), 'Mansûblar', ['Hâl ile temyîzi ayırmak', '«إِلَّا»nın üç hâlini i‘râb etmek']),
 ('Lâ, münâdâ, mef‘ûlün leh ve maah', 'لا والمنادى والمفعول له ومعه', R(20, 0, 2) + R(21, 0, 2) + ['22.0'] + R(23, 0, 1), 'Mansûblar', ['Lâ’nın üç hâlini bilmek', 'Beş münâdâyı i‘râb etmek']),
 ('Mecrûr isimler', 'المخفوضات', R(24, 0, 2), 'Mecrûrlar', ['Üç cer yolunu göstermek', 'İzâfetin mânâsını söylemek']),
]
if __name__ == '__main__':
    UN = [N.unite(i, *u) for i, u in enumerate(UNITS)] + [N.deneme(['1.0', '2.22', '4.1', '13.0', '19.1', '24.2'], 'Âcurrûmiyye’nin bütün bâblarından karışık sorular. Kitaba bakmadan çözün; her etkinlikte hedef %80. Bu deneme kitabın bitiriş sınavıdır; geçtikten sonra Katru’n-nedâ’ya geçin.', 'katr')]
    g = lambda *ix: [[f'Ünite {i + 1}: {UN[i]["ad"]}', f'#/calisma/ajurrumiyye/{i}'] for i in ix]
    OKU = ['Âcurrûmiyye’de ilgili bölümü şerhiyle okuyun', '#/oku/ajurrumiyye']; TEK = [['Bugünün tekrarı', '#/tekrar'], ['Âcurrûmiyye alıştırması', '#/oku/ajurrumiyye/alistirma']]
    PROG = [{"ad": "Kelâm", "is": [OKU] + g(0)}, {"ad": "İ‘râb", "is": [OKU] + g(1)}, {"ad": "Ref‘", "is": [OKU] + g(2)}, {"ad": "Nasb", "is": [OKU] + g(3)}, {"ad": "Tekrar", "is": TEK},
            {"ad": "Cer ve cezm", "is": [OKU] + g(4)}, {"ad": "Mu‘rebler", "is": [OKU] + g(5)}, {"ad": "Fiiller", "is": [OKU] + g(6)}, {"ad": "Câzimler", "is": [OKU] + g(7)}, {"ad": "Tekrar", "is": TEK + [['Yanlışlarım', '#/yanlislar']]},
            {"ad": "Fâil", "is": [OKU] + g(8)}, {"ad": "Nâib-i fâil", "is": [OKU] + g(9)}, {"ad": "Mübtedâ ve haber", "is": [OKU] + g(10)}, {"ad": "Kâne, inne, zanne", "is": [OKU] + g(11)}, {"ad": "Tekrar", "is": TEK},
            {"ad": "Na‘t", "is": [OKU] + g(12)}, {"ad": "Atf, te’kîd, bedel", "is": [OKU] + g(13)}, {"ad": "Mef‘ûller", "is": [OKU] + g(14)}, {"ad": "Zarflar ve hâl", "is": [OKU] + g(15)}, {"ad": "Tekrar", "is": TEK + [['Zayıf konularım', '#/rapor']]},
            {"ad": "Temyîz ve istisnâ", "is": [OKU] + g(16)}, {"ad": "Lâ, münâdâ, leh, maah", "is": [OKU] + g(17)}, {"ad": "Mecrûrlar", "is": [OKU] + g(18)}, {"ad": "Genel deneme", "is": g(19)},
            {"ad": "Bitiriş", "is": [['Âcurrûmiyye alıştırması: %80 üstü', '#/oku/ajurrumiyye/alistirma'], ['Zayıf ünitelere dönün; sonra Katru’n-nedâ', '#/kitap/katr']]}]
    yaz('ajurrumiyye', {"id": "ajurrumiyye", "baslik": "Âcurrûmiyye Çalışma Kitabı",
      "giris": "Kitabın tamamı 19 üniteye bölündü: kelâm ve i‘râb, i‘râb alâmetleri, fiiller, merfû‘lar, tâbiler, mansûblar, mecrûrlar; sonda bitiriş denemesi var. Her ünitede şerhten hatırlatma, kelime kelime cümle i‘râbı, âmili bulma, doğru harekeyi seçme, cümleyi dönüştürme, künyeli âyet i‘râbı ve metinden boşluk doldurma var.",
      "uniteler": UN, "program": PROG})
