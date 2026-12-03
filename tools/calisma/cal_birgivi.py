"""Birgivî Avâmili çalışma kitabı: 20 ünite + genel deneme.
Çalıştır: cd tools/calisma && python3 cal_birgivi.py && python3 irab.py --json ../../data/kitap/calisma/birgivi.json"""
from ortak import yaz
from cal_nahiv import Nahiv
N = Nahiv('birgivi', 'Birgivî')

R = lambda b, a, z: [f'{b}.{i}' for i in range(a, z + 1)]
UNITS = [  # ad, ar, paragraflar, grup, hedef
 ('Yüz şey: âmil, ma‘mûl, i‘râb', 'المائة: العامل والمعمول والإعراب', R(0, 0, 3) + ['1.0'], 'Mukaddime', ['Birgivî’nin üçlü tasnifini bilmek', 'Âmillerin 60’lık dökümünü söylemek']),
 ('Cer harfleri (1): bâ, min, ilâ, an, alâ, lâm, fî', 'حروف الجر (١)', R(1, 1, 8), '1. bâb: Âmil — semâî âmiller', ['Cer harflerinin mânâlarını örnekle göstermek', 'Câr-mecrûrun müteallakını bulmak']),
 ('Cer harfleri (2): kâf, hattâ, rubbe, kasem, hâşâ, müz, münzü', 'حروف الجر (٢)', R(1, 9, 16), '1. bâb: Âmil — semâî âmiller', ['Kasem cevabının iki şeklini ayırmak', '«رُبَّ»nin mecrûrunu i‘râb etmek']),
 ('Cer harfleri (3): halâ, adâ, levlâ, keyme, lealle', 'حروف الجر (٣)', R(1, 17, 21), '1. bâb: Âmil — semâî âmiller', ['Birgivî’nin eklediği üç harfi tanımak', 'İstifhâm «مَا»sının elifinin düşmesini göstermek']),
 ('İnne ve kardeşleri', 'إنّ وأخواتها', R(2, 0, 7), '1. bâb: Âmil — semâî âmiller', ['Altı harfin amelini uygulamak', '«إِنَّ» ile «أَنَّ»yi ayırmak']),
 ('Munkatı‘ illâ, lâ-yı nefy-i cins, mâ ve lâ', 'إلا ولا النافية للجنس وما ولا', R(2, 8, 10), '1. bâb: Âmil — semâî âmiller', ['Lâ’nın isminin mebnî ve mansûb hâllerini ayırmak', 'Hicazî «مَا»nın amelini göstermek']),
 ('Muzâri‘i nasbedenler', 'نواصب المضارع', R(3, 0, 4), '1. bâb: Âmil — semâî âmiller', ['Nasb alâmetlerini uygulamak', '«إِذَنْ»in şartlarını bilmek']),
 ('Tek fiili cezmedenler', 'الجوازم لفعل واحد', R(3, 5, 10), '1. bâb: Âmil — semâî âmiller', ['Cezmin üç alâmetini uygulamak', 'Emir lâmı ve nehiy «لَا»sını i‘râb etmek']),
 ('İki fiili cezmedenler', 'الجوازم لفعلين', R(3, 11, 22), '1. bâb: Âmil — semâî âmiller', ['Şart isminin yerini bulmak', 'Fâ ile gelen cevabı tanımak']),
 ('Fiil: tam ve nâkıs', 'الفعل التام والناقص', R(4, 0, 4), '1. bâb: Âmil — kıyâsî ve ma‘nevî', ['Her fiilin merfû‘unu bulmak', 'Tam ve nâkıs fiili ayırmak']),
 ('İsm-i fâil, ism-i mef‘ûl, sıfat-ı müşebbehe, ism-i tafdîl', 'المشتقات العاملة', R(4, 5, 8), '1. bâb: Âmil — kıyâsî ve ma‘nevî', ['Müştakların amelini göstermek', 'Kuhl meselesini açıklamak']),
 ('Masdar, muzâf, tam isim, fiil mânâsı, ma‘nevî âmiller', 'المصدر والمضاف والاسم التام ومعنى الفعل', R(4, 9, 13), '1. bâb: Âmil — kıyâsî ve ma‘nevî', ['Masdarın amelini göstermek', 'Fiil mânâsıyla amel eden lafızları tanımak']),
 ('Merfû‘lar', 'المرفوعات', R(5, 0, 6), '2. bâb: Ma‘mûl', ['Dokuz merfû‘u saymak ve örneklemek', 'Fâil ile nâib-i fâili ayırmak']),
 ('Mansûblar', 'المنصوبات', R(5, 7, 12), '2. bâb: Ma‘mûl', ['On üç mansûbu saymak', 'Beş mef‘ûl, hâl ve temyîzi ayırmak']),
 ('Mecrûr ve meczûm', 'المجرور والمجزوم', R(5, 13, 14), '2. bâb: Ma‘mûl', ['İki mecrûr ve bir meczûmu göstermek']),
 ('Tâbiler (1): sıfat ve atf', 'التوابع: النعت والعطف', R(6, 0, 6), '2. bâb: Ma‘mûl', ['Sıfatın uyum kurallarını uygulamak', 'On atf harfinin mânâlarını ayırmak']),
 ('Tâbiler (2): te’kîd, bedel, atf-ı beyân', 'التوكيد والبدل وعطف البيان', R(6, 7, 9), '2. bâb: Ma‘mûl', ['Te’kîd çeşitlerini ayırmak', 'Bedelin üç çeşidini tanımak']),
 ('İ‘râbın alâmetleri', 'علامات الإعراب', R(7, 0, 4), '3. bâb: İ‘râb', ['On alâmeti saymak', 'Mu‘rebin dokuz nev‘ini tablo hâlinde vermek']),
 ('İsimlerde i‘râb', 'إعراب الأسماء', R(7, 5, 10), '3. bâb: İ‘râb', ['Tam ve nâkıs i‘râbı ayırmak', 'Esmâ-i sitte, tesniye ve cem‘lerin i‘râbını vermek']),
 ('Fiilde i‘râb; lafzî, takdîrî, mahallî', 'إعراب الفعل والإعراب اللفظي والتقديري والمحلي', R(7, 11, 16), '3. bâb: İ‘râb', ['Muzâri‘in üç i‘râb türünü uygulamak', 'Lafzî, takdîrî ve mahallî i‘râbı ayırmak']),
]

if __name__ == '__main__':
    UN = [N.unite(i, *u) for i, u in enumerate(UNITS)] + [N.deneme(['0.2', '1.1', '3.22', '4.0', '5.1', '7.4'], 'Birgivî’nin üç bâbından (âmil, ma‘mûl, i‘râb) karışık sorular. Kitaba bakmadan çözün; her etkinlikte hedef %80. Bu deneme Birgivî Avâmili’nin bitiriş sınavıdır; geçtikten sonra İzhâr’a geçin.', 'izhar')]
    A = [U['ad'] for U in UN]
    def g(*ix): return [[f'Ünite {i + 1}: {A[i]}', f'#/calisma/birgivi/{i}'] for i in ix]
    OKU = ['Birgivî Avâmili’nde ilgili bölümü şerhiyle okuyun', '#/oku/birgivi']; TEK = [['Bugünün tekrarı', '#/tekrar'], ['Birgivî alıştırması', '#/oku/birgivi/alistirma']]
    PROG = [{"ad": "Mukaddime", "is": [OKU] + g(0)}, {"ad": "Cer harfleri (1)", "is": [OKU] + g(1)}, {"ad": "Cer harfleri (2–3)", "is": [OKU] + g(2, 3)},
            {"ad": "İnne ailesi; lâ ve mâ", "is": [OKU] + g(4, 5)}, {"ad": "Tekrar", "is": TEK},
            {"ad": "Nasb ve tek fiil cezmi", "is": [OKU] + g(6, 7)}, {"ad": "Şart ve cezâ", "is": [OKU] + g(8)}, {"ad": "Tekrar", "is": TEK + [['Yanlışlarım', '#/yanlislar']]},
            {"ad": "Kıyâsî âmiller (1)", "is": [OKU] + g(9, 10)}, {"ad": "Kıyâsî ve ma‘nevî âmiller (2)", "is": [OKU] + g(11)}, {"ad": "Tekrar", "is": TEK},
            {"ad": "Merfû‘lar", "is": [OKU] + g(12)}, {"ad": "Mansûblar; mecrûr ve meczûm", "is": [OKU] + g(13, 14)}, {"ad": "Tâbiler", "is": [OKU] + g(15, 16)}, {"ad": "Tekrar", "is": TEK + [['Zayıf konularım', '#/rapor']]},
            {"ad": "İ‘râb alâmetleri; isimler", "is": [OKU] + g(17, 18)}, {"ad": "Fiilde i‘râb", "is": [OKU] + g(19)},
            {"ad": "Genel deneme", "is": g(len(UN) - 1)},
            {"ad": "Bitiriş", "is": [['Birgivî alıştırması: %80 üstü', '#/oku/birgivi/alistirma'], ['Zayıf ünitelere dönün; sonra İzhâr', '#/kitap/izhar']]}]
    yaz('birgivi', {"id": "birgivi", "baslik": "Birgivî Avâmili Çalışma Kitabı",
      "giris": "Birgivî’nin üç bâbı (âmil, ma‘mûl, i‘râb) 20 üniteye bölündü; sonda bitiriş denemesi var. Her ünitede şerhten hatırlatma ve doğru-yanlış, ardından geniş Pekiştirme: kelime kelime cümle i‘râbı (görev, i‘râb, alâmet), âmili bulma, doğru harekeyi seçme, cümle dönüştürme, künyeli Kur’an âyetlerinin i‘râbı ve Birgivî metninden boşluk doldurma. Kur’an i‘râbları Kur’an morfoloji verisindeki hâl ve kip etiketleriyle denetlenmiştir.",
      "uniteler": UN, "program": PROG})
