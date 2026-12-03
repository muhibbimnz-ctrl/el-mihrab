"""Avâmil-i Cürcânî çalışma kitabı: 21 ünite + genel deneme.
Çalıştır: cd tools/calisma && python3 cal_avamil.py   (sonra: python3 irab.py --json ../../data/kitap/calisma/avamil.json)
Kaynaklar: data/kitap/avamil.json (metin), data/kitap/serh/avamil.json (şerh), banka_avamil.txt (yeni cümleler, elle i‘râb)."""
import random
from ortak import yaz
from cal_nahiv import Nahiv
N = Nahiv('avamil', 'Avâmil')

# ---- üniteler ----
UNITS = [  # ad, ar, paragraflar, grup, hedef
 ('Âmil, ma‘mûl ve i‘râb', 'العامل والمعمول والإعراب', ['0.0', '0.1', '0.2', '0.3', '0.4'], 'Giriş', ['Âmil, ma‘mûl, mu‘reb ve mebnîyi tanımak', 'Dört i‘râbı ve alâmetlerini söylemek', 'Sayı-temyîz kâidesini uygulamak']),
 ('Harf-i cer (1): bâ', 'حروف الجر: الباء', ['1.0', '1.1', '1.2', '1.3', '1.4', '1.5', '1.6', '1.7', '1.8'], '1. çeşit: harf-i cerler', ['Bâ’nın sekiz mânâsını ayırmak', 'Zâid bâ’nın mecrûrunu lafzen ve mahallen i‘râb etmek', 'Câr-mecrûrun müteallakını bulmak']),
 ('Harf-i cer (2): min, ilâ, fî, hattâ', 'من، إلى، في، حتى', ['1.9', '1.10', '1.11', '1.12', '1.13', '1.14', '1.15', '1.16', '1.17'], '1. çeşit: harf-i cerler', ['«مِنْ»in dört mânâsını ayırmak', 'Zâid «مِنْ»in şartlarını bilmek', '«حَتَّى»den sonraki üç okuyuşu açıklamak']),
 ('Harf-i cer (3): lâm, rubbe, alâ, an, kâf', 'اللام، رب، على، عن، الكاف', ['1.18', '1.19', '1.20', '1.21', '1.22', '1.23', '1.24', '1.25', '1.26'], '1. çeşit: harf-i cerler', ['Lâmın temlîk, tahsîs, kasem ve zâid mânâlarını ayırmak', '«رُبَّ»nin şartlarını ve mecrûrunun i‘râbını bilmek', '«عَلَى»nın harf, fiil ve isim kullanımını ayırmak']),
 ('Harf-i cer (4): müz, münzü, kasem, istisnâ', 'مذ، منذ، واو القسم وتاؤه، حاشا، عدا، خلا', ['1.27', '1.28', '1.29', '1.30'], '1. çeşit: harf-i cerler', ['Kasem harflerinin farkını bilmek', '«عَدَا، خَلَا، حَاشَا»nın harf ve fiil hâllerini ayırmak']),
 ('Fiile benzeyen harfler', 'الحروف المشبهة بالفعل', ['2.0', '2.1', '2.2', '2.3', '2.4', '2.5'], '2–4. çeşitler', ['«إِنَّ» ailesinin amelini uygulamak', '«إِنَّ» ile «أَنَّ»yi ayırmak', 'Temennî fâsından sonra nasbı tanımak']),
 ('Leyse’ye benzeyen mâ ve lâ', 'ما ولا المشبهتان بليس', ['3.0', '3.1', '3.2'], '2–4. çeşitler', ['Hicazî «مَا»nın şartlarını bilmek', 'Temîm lehçesini ve «لَاتَ»i tanımak']),
 ('Me‘a vâvı ve istisnâ', 'واو المعية والاستثناء', ['4.0', '4.1', '4.2'], '2–4. çeşitler', ['Mef‘ûlün me‘ahı tanımak', 'Müstesnânın i‘râbını kelâm türüne göre vermek']),
 ('Nidâ harfleri', 'حروف النداء', ['4.3', '4.4'], '2–4. çeşitler', ['Münâdânın beş türünü ve hükmünü bilmek', '«يَا أَيُّهَا» yapısını i‘râb etmek']),
 ('Muzâri‘i nasbedenler', 'نواصب المضارع', ['5.0', '5.1', '5.2', '5.3', '5.4'], '5–7. çeşitler', ['Dört nasb harfini ve alâmetlerini uygulamak', '«إِذَنْ»in şartlarını bilmek']),
 ('Muzâri‘i cezmeden harfler', 'الحروف الجازمة', ['6.0', '6.1', '6.2', '6.3', '6.4', '6.5'], '5–7. çeşitler', ['Cezmin üç alâmetini uygulamak', '«لَمْ» ile «لَمَّا»yı ayırmak']),
 ('Şart isimleri', 'أسماء الشرط الجازمة', ['7.0', '7.1', '7.2', '7.3', '7.4', '7.5', '7.6', '7.7', '7.8', '7.9'], '5–7. çeşitler', ['Şart isminin cümledeki yerini bulmak', 'Şart ve cevabı cezmetmek']),
 ('Temyîz nasbeden isimler', 'الأسماء الناصبة على التمييز', ['8.0', '8.1', '8.2', '8.3', '8.4'], '8–9. çeşitler', ['Mürekkeb sayı ve «كَمْ»in temyîzini vermek', 'İki «كَمْ»i ayırmak']),
 ('Fiil isimleri', 'أسماء الأفعال', ['9.0', '9.1', '9.2', '9.3', '9.4', '9.5', '9.6', '9.7', '9.8', '9.9'], '8–9. çeşitler', ['Emir ve mâzî fiil isimlerini ayırmak', 'Fiil isminin ma‘mûlünü i‘râb etmek']),
 ('Nâkıs fiiller (1): kâne ve kardeşleri', 'كان وأخواتها', ['10.0', '10.1', '10.2', '10.3', '10.4', '10.5', '10.6', '10.7'], '10–13. çeşitler', ['«كَانَ»nın dört kullanımını ayırmak', 'Nâkıs ve tâmme fiili ayırmak']),
 ('Nâkıs fiiller (2): mâ zâle, mâ dâme, leyse', 'ما زال، ما دام، ليس', ['10.8', '10.9', '10.10', '10.11'], '10–13. çeşitler', ['Nefy şartlı nâkıs fiilleri tanımak', '«مَا دَامَ» ve «لَيْسَ»i i‘râb etmek']),
 ('Mukârebe fiilleri', 'أفعال المقاربة', ['11.0', '11.1', '11.2', '11.3', '11.4'], '10–13. çeşitler', ['Haberde «أَنْ»in durumunu bilmek', 'Tâmme «عَسَى، أَوْشَكَ»yi i‘râb etmek']),
 ('Medih ve zem fiilleri', 'أفعال المدح والذم', ['12.0', '12.1', '12.2', '12.3', '12.4'], '10–13. çeşitler', ['Fâil ve mahsûsu ayırmak', 'Temyîzli kullanımı tanımak']),
 ('Kalbî fiiller', 'أفعال القلوب', ['13.0', '13.1', '13.2', '13.3', '13.4', '13.5', '13.6', '13.7'], '10–13. çeşitler', ['İki mef‘ûlü nasbetmek', 'Tek mef‘ûl aldıkları mânâları bilmek']),
 ('Kıyâsî âmiller', 'العوامل القياسية', ['14.0', '14.1', '14.2', '14.3', '14.4', '14.5', '14.6', '14.7'], 'Kıyâsî ve ma‘nevî âmiller', ['Masdar, ism-i fâil, ism-i mef‘ûl ve sıfat-ı müşebbehenin amelini göstermek', 'İzâfet ve tam ismin temyîzini i‘râb etmek']),
 ('Ma‘nevî âmiller', 'العوامل المعنوية', ['15.0', '15.1', '15.2'], 'Kıyâsî ve ma‘nevî âmiller', ['İbtidâyı ve muzâri‘in ref‘ âmilini açıklamak', 'Lafzî âmil gelince ma‘nevînin düştüğünü göstermek']),
]

if __name__ == '__main__':
    UN = [N.unite(i, *u) for i, u in enumerate(UNITS)] + [N.deneme(['0.3', '2.0', '6.0', '10.0', '13.0', '14.0'], 'Avâmil’in on üç semâî çeşidinden, kıyâsî ve ma‘nevî âmillerden karışık sorular. Kitaba bakmadan çözün; her etkinlikte hedef %80. Bu deneme Avâmil’in bitiriş sınavıdır; geçtikten sonra Birgivî’nin Avâmil’ine geçin.', 'birgivi')]
    A = [U['ad'] for U in UN]
    def g(*ix): return [[f'Ünite {i + 1}: {A[i]}', f'#/calisma/avamil/{i}'] for i in ix]
    OKU = ['Avâmil’de ilgili bölümü şerhiyle okuyun', '#/oku/avamil']; TEK = [['Bugünün tekrarı', '#/tekrar'], ['Avâmil alıştırması', '#/oku/avamil/alistirma']]
    PROG = [{"ad": "Giriş: âmil ve i‘râb", "is": [OKU] + g(0)}, {"ad": "Bâ", "is": [OKU] + g(1)}, {"ad": "Min, ilâ, fî, hattâ", "is": [OKU] + g(2)},
            {"ad": "Lâm, rubbe, alâ, an, kâf", "is": [OKU] + g(3)}, {"ad": "Kasem ve istisnâ harfleri", "is": [OKU] + g(4)}, {"ad": "Tekrar: harf-i cerler", "is": TEK},
            {"ad": "İnne ailesi; mâ ve lâ", "is": [OKU] + g(5, 6)}, {"ad": "Me‘a vâvı, istisnâ, nidâ", "is": [OKU] + g(7, 8)}, {"ad": "Tekrar", "is": TEK + [['Yanlışlarım', '#/yanlislar']]},
            {"ad": "Nasb ve cezm harfleri", "is": [OKU] + g(9, 10)}, {"ad": "Şart isimleri", "is": [OKU] + g(11)}, {"ad": "Temyîz ve fiil isimleri", "is": [OKU] + g(12, 13)}, {"ad": "Tekrar", "is": TEK},
            {"ad": "Nâkıs fiiller", "is": [OKU] + g(14, 15)}, {"ad": "Mukârebe, medih-zem", "is": [OKU] + g(16, 17)}, {"ad": "Kalbî fiiller", "is": [OKU] + g(18)}, {"ad": "Tekrar", "is": TEK + [['Zayıf konularım', '#/rapor']]},
            {"ad": "Kıyâsî ve ma‘nevî âmiller", "is": [OKU] + g(19, 20)}, {"ad": "Genel deneme", "is": g(len(UN) - 1)},
            {"ad": "Bitiriş", "is": [['Avâmil alıştırması: %80 üstü', '#/oku/avamil/alistirma'], ['Zayıf ünitelere dönün; sonra Birgivî Avâmili', '#/kitap/birgivi']]}]
    yaz('avamil', {"id": "avamil", "baslik": "Avâmil-i Cürcânî Çalışma Kitabı",
      "giris": "Avâmil’in yüz âmili 21 üniteye bölündü; sonda bitiriş denemesi var. Her ünitede şerhten hatırlatma ve doğru-yanlış, ardından geniş Pekiştirme: kelime kelime cümle i‘râbı (görev, i‘râb, alâmet), âmili bulma, doğru harekeyi seçme, âmil girince cümleyi dönüştürme, künyeli Kur’an âyetlerinin i‘râbı ve Avâmil metninden boşluk doldurma. Kur’an i‘râbları Kur’an morfoloji verisindeki hâl ve kip etiketleriyle denetlenmiştir.",
      "uniteler": UN, "program": PROG})
