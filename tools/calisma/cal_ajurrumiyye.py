"""Âcurrûmiyye çalışma kitabı — 1. kısım: 8 ünite (bölüm 0–3). Kalan bölümler (4–24) yazıldıkça UNITS'e eklenir, sonda deneme konur.
Çalıştır: python3 kisa.py acur1.kisa serh_ajurrumiyye1.txt && python3 serh.py ajurrumiyye serh_ajurrumiyye*.txt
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
]
if __name__ == '__main__':
    UN = [N.unite(i, *u) for i, u in enumerate(UNITS)]
    g = lambda *ix: [[f'Ünite {i + 1}: {UN[i]["ad"]}', f'#/calisma/ajurrumiyye/{i}'] for i in ix]
    OKU = ['Âcurrûmiyye’de ilgili bölümü şerhiyle okuyun', '#/oku/ajurrumiyye']; TEK = [['Bugünün tekrarı', '#/tekrar'], ['Âcurrûmiyye alıştırması', '#/oku/ajurrumiyye/alistirma']]
    PROG = [{"ad": "Kelâm", "is": [OKU] + g(0)}, {"ad": "İ‘râb", "is": [OKU] + g(1)}, {"ad": "Ref‘", "is": [OKU] + g(2)}, {"ad": "Nasb", "is": [OKU] + g(3)}, {"ad": "Tekrar", "is": TEK},
            {"ad": "Cer ve cezm", "is": [OKU] + g(4)}, {"ad": "Mu‘rebler", "is": [OKU] + g(5)}, {"ad": "Fiiller", "is": [OKU] + g(6)}, {"ad": "Câzimler", "is": [OKU] + g(7)}, {"ad": "Tekrar", "is": TEK + [['Yanlışlarım', '#/yanlislar']]}]
    yaz('ajurrumiyye', {"id": "ajurrumiyye", "baslik": "Âcurrûmiyye Çalışma Kitabı",
      "giris": "Birinci kısım: kelâm, i‘râb, i‘râb alâmetleri ve fiiller (8 ünite). Merfû‘, mansûb ve mecrûr isimlerin üniteleri hazırlanıyor. Her ünitede şerhten hatırlatma, kelime kelime cümle i‘râbı, âmili bulma, doğru harekeyi seçme, cümleyi dönüştürme, künyeli âyet i‘râbı ve metinden boşluk doldurma var.",
      "uniteler": UN, "program": PROG})
