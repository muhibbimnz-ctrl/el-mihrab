"""Katru'n-nedâ çalışma kitabı: 30 ünite + genel deneme (âyet ve hadis ağırlıklı düzen: Nahiv.unite_ayetli).
Çalıştır: export HAREKE=1; for n in 1 2 3 4; do python3 kisa.py katr$n.kisa serh_katr$n.txt; done; python3 serh.py katr serh_katr[1-4].txt
          python3 kisa.py banka_katr.kisa banka_katr.txt && python3 cal_katr.py"""
from ortak import yaz
from cal_nahiv import Nahiv
N = Nahiv('katr', 'Katru’n-nedâ')
R = lambda b, a, z: [f'{b}.{i}' for i in range(a, z + 1)]
G = ['Kelime ve i‘râb', 'Fiilin i‘râbı', 'Ma‘rifeler', 'Mübtedâ, haber ve nevâsih', 'Fâil bahisleri', 'Mansûblar', 'Mecrûrlar ve âmil isimler', 'Tâbiler', 'Son bahisler']
UNITS = [
 ('Kelime, mu‘reb ve mebnî', 'الكلمة، المعرب والمبني', R(0, 0, 4), G[0], ['İsmi alâmetleriyle tanımak', 'Mebnîyi son harekesine göre ayırmak']),
 ('Mâzî, emir, muzâri', 'الماضي والأمر والمضارع', R(0, 5, 9), G[0], ['Üç fiilin binâsını söylemek', 'Muzârinin mebnî olduğu iki yeri bulmak']),
 ('Harf ve kelâm', 'الحرف والكلام', R(0, 10, 11), G[0], ['İhtilaflı edatları bilmek', 'Kelâmı cümle parçasından ayırmak']),
 ('Altı isim, tesniye, cem‘', 'الأسماء الستة والمثنى والجمع', R(0, 12, 14), G[0], ['Harfle i‘râbı uygulamak', 'Mülhakları tanımak']),
 ('Fer‘î ve takdîrî alâmetler', 'العلامات الفرعية والتقدير', R(0, 15, 16), G[0], ['Yedi istisna yerini saymak', 'Takdirin sebebini söylemek']),
 ('Muzârinin ref‘i ve nasbı', 'رفع المضارع ونصبه', R(0, 17, 19), G[1], ['Dört nâsıbı şartlarıyla kullanmak', 'Gizli «أَنْ»in yerlerini bilmek']),
 ('Fâ, vâv ve tek fiil cezmedenler', 'فاء السببية وجزم فعل واحد', ['0.20'], G[1], ['Talebin cevabını cezmetmek', '«لَمْ» ile «لَمَّا»yı ayırmak']),
 ('Şart cümlesi', 'أدوات الشرط', R(0, 21, 23), G[1], ['Şart ve cevabı i‘râb etmek', 'Fâ gereken yerleri bulmak']),
 ('Nekre, zamir, alem', 'النكرة والضمير والعلم', R(0, 24, 26), G[2], ['Zamirin mahallini söylemek', 'İsim, lakap ve künyeyi ayırmak']),
 ('İşaret, mevsûl, «أَلْ», muzâf', 'الإشارة والموصول وأل', R(0, 27, 30), G[2], ['Sıla ve âidi göstermek', '«أَلْ»in mânâlarını ayırmak']),
 ('Mübtedâ ve haber', 'المبتدأ والخبر', R(1, 0, 1), G[3], ['Nekrenin mübtedâ olma sebebini bulmak', 'Haberin vâcib hazfini bilmek']),
 ('Kâne ve kardeşleri', 'كان وأخواتها', R(2, 0, 1), G[3], ['Nâkıs ile tâmı ayırmak', '«كَانَ»nin dört özelliğini uygulamak']),
 ('Mâ, lâ, lâte', 'ما ولا ولات', R(2, 2, 4), G[3], ['Hicaz «مَا»sının şartlarını saymak', '«لَاتَ»yi i‘râb etmek']),
 ('İnne ve kardeşleri', 'إن وأخواتها', R(2, 5, 6), G[3], ['«إِنَّ» ile «أَنَّ»yi ayırmak', 'Hafifletmenin hükmünü bilmek']),
 ('Lâ-yı nefy-i cins', 'لا النافية للجنس', ['2.7'], G[3], ['İsmin mebnî ve mu‘reb hâlini ayırmak', 'Beş vechi söylemek']),
 ('Zanne ve kardeşleri', 'ظن وأخواتها', R(2, 8, 13), G[3], ['İki mef‘ûlü bulmak', 'İlgâ ile ta‘lîki ayırmak']),
 ('Fâil', 'الفاعل', R(3, 0, 1), G[4], ['Te’nîs tâ’sının hükmünü vermek', 'Fâil ile mef‘ûlün sırasını açıklamak']),
 ('Nâib-i fâil', 'نائب الفاعل', ['4.0'], G[4], ['Fiili meçhûl yapmak', 'Fâilin yerine geçeni bulmak']),
 ('İştiğâl ve tenâzu‘', 'الاشتغال والتنازع', R(5, 0, 1) + R(6, 0, 4), G[4], ['İştiğâlin beş hükmünü ayırmak', 'Tenâzu‘da iki mezhebi uygulamak']),
 ('Münâdâ', 'المنادى', R(7, 0, 5), G[5], ['Mansûb ve mebnî münâdâyı ayırmak', 'Terhîm, istigâse ve nüdbeyi tanımak']),
 ('Dört mef‘ûl', 'المفاعيل', R(7, 6, 11), G[5], ['Mansûbu sorusuyla bulmak', 'Şartı eksik olanı harfle söylemek']),
 ('Hâl ve temyîz', 'الحال والتمييز', R(8, 0, 7), G[5], ['Hâl sahibini göstermek', 'Temyîzin neden çevrildiğini bulmak']),
 ('İstisnâ', 'الاستثناء', R(8, 8, 11), G[5], ['Tam, olumlu, muttasıl sorularını sormak', 'Diğer istisnâ edatlarını kullanmak']),
 ('Mecrûrlar ve izâfet', 'المجرورات والإضافة', ['9.0'], G[6], ['Harf-i cerleri iki gruba ayırmak', 'Mânevî ile lafzî izâfeti ayırmak']),
 ('İsm-i fiil ve masdar', 'اسم الفعل والمصدر', R(10, 0, 3), G[6], ['Masdarı fiile çevirmek', 'Masdarın fâil ve mef‘ûlünü bulmak']),
 ('Vasıflar ve tafdîl', 'المشتقات العاملة', R(10, 4, 7), G[6], ['İsm-i fâilin amel şartlarını uygulamak', 'Tafdîlin uyumunu bilmek']),
 ('Na‘t ve te’kîd', 'النعت والتوكيد', R(11, 0, 10), G[7], ['Hakikî ve sebebî na‘tı ayırmak', 'Te’kîd lafızlarını yerinde kullanmak']),
 ('Atıf ve bedel', 'العطف والبدل', R(11, 11, 16), G[7], ['Atf-ı beyân ile bedeli ayırmak', 'Atıf harflerinin mânâsını bilmek']),
 ('Sayı ve gayr-i munsarif', 'العدد وموانع الصرف', ['12.0'] + R(13, 0, 2), G[8], ['Sayının cinsini ve temyîzini kurmak', 'Dokuz illeti uygulamak']),
 ('Taaccüb, vakf, hemze', 'التعجب والوقف وهمزة الوصل', ['14.0'] + R(15, 0, 1), G[8], ['İki taaccüb kalıbını i‘râb etmek', 'Vakıf ve imlâ kâidelerini uygulamak']),
]
if __name__ == '__main__':
    UN = [N.unite_ayetli(i, *u) for i, u in enumerate(UNITS)] + [N.deneme(['0.13', '1.1', '2.6', '3.0', '8.2', '11.15'], 'Katru’n-nedâ’nın bütün bâblarından karışık âyet, hadis ve cümleler. Kitaba bakmadan çözün; her etkinlikte hedef %80. Bu deneme kitabın bitiriş sınavıdır.', 'serhkatr')]
    OKU = ['Katru’n-nedâ’da ilgili bölümü şerhiyle okuyun', '#/oku/katr']; TEK = [['Bugünün tekrarı', '#/tekrar'], ['Yanlışlarım', '#/yanlislar']]
    PROG = []
    for i, U in enumerate(UN[:-1]):
        PROG.append({"ad": U['ad'], "is": [OKU, [f'Ünite {i + 1}: {U["ad"]}', f'#/calisma/katr/{i}']]})
        if i % 5 == 4: PROG.append({"ad": "Tekrar", "is": TEK + [['Katru’n-nedâ alıştırması', '#/oku/katr/alistirma']]})
    PROG.append({"ad": "Genel deneme", "is": [[f'Ünite {len(UN)}: {UN[-1]["ad"]}', f'#/calisma/katr/{len(UN) - 1}']]})
    PROG.append({"ad": "Bitiriş", "is": [['Katru’n-nedâ alıştırması: %80 üstü', '#/oku/katr/alistirma'], ['Zayıf ünitelere dönün; sonra Şerhu Katri’n-nedâ', '#/kitap/serhkatr']]})
    import irab   # denetim burada yapılır; sayfanın kullanmadığı ham i‘râb verisi yayına konmaz
    L = [(f'ü{u + 1}.e{e}', E['irab']) for u, U in enumerate(UN) for e, E in enumerate(U['etkinlik']) if E.get('irab')]
    uy, nq = irab.denetle(L); print(f'{len(L)} cümle ({nq} Kur’an, {sum(1 for _, C in L if C.get("h"))} hadis) denetlendi; {len(uy)} uyarı', *uy, sep='\n  ')
    for U in UN:
        for E in U['etkinlik']: E.pop('irab', None)
    yaz('katr', {"id": "katr", "baslik": "Katru’n-nedâ Çalışma Kitabı",
      "giris": "Kitabın tamamı 30 ünitede işlenir; sonda bitiriş denemesi var. Her ünitede sıra şöyledir: kâideyi hatırlama, âyetin hangi kâideye delil olduğunu bulma, âyet i‘râbı, hadis i‘râbı, cümle ve dönüştürme, seçeneksiz kendi i‘râbınız ve metinden boşluk doldurma.",
      "uniteler": UN, "program": PROG})
