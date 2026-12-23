"""Kâfiye çalışma kitabı, 1. kısım: 15 ünite + kısım denemesi (Nahiv.unite_ayetli düzeni). Yeni kısımların üniteleri denemeden SONRA eklenir (ünite sıraları değişmesin).
Çalıştır: export HAREKE=1; for n in 1 2; do python3 kisa.py kafiye$n.kisa serh_kafiye$n.txt; done; python3 serh.py kafiye serh_kafiye[12].txt
          python3 kisa.py banka_kafiye.kisa banka_kafiye.txt && python3 cal_kafiye.py"""
from ortak import yaz
from cal_nahiv import Nahiv
N = Nahiv('kafiye', 'Kâfiye')
R = lambda b, a, z: [f'{b}.{i}' for i in range(a, z + 1)]
G = ['Mukaddime', 'Gayr-i munsarif', 'Fâil bahisleri', 'Mübtedâ ve haber', 'Merfûâtın kalanı']
UNITS = [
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
if __name__ == '__main__':
    UN = [N.unite_ayetli(i, *u) for i, u in enumerate(UNITS)] + [N.deneme(['0.1', '1.4', '2.9', '3.2', '6.0', '6.6'], 'Mukaddimeden merfûâtın sonuna kadar bütün bahislerden karışık âyet, hadis ve cümleler. Kitaba bakmadan çözün; her etkinlikte hedef %80.', '')]
    UN[-1].update(ad='1. kısım denemesi: merfûât', ar='اختبار المرفوعات', grup='Deneme', hedef=['Merfûâtı karışık cümlelerde tanımak ve i‘râb etmek'])
    OKU = ['Kâfiye’de ilgili bölümü şerhiyle okuyun', '#/oku/kafiye']; TEK = [['Bugünün tekrarı', '#/tekrar'], ['Yanlışlarım', '#/yanlislar']]
    PROG = []
    for i, U in enumerate(UN[:-1]):
        PROG.append({"ad": U['ad'], "is": [OKU, [f'Ünite {i + 1}: {U["ad"]}', f'#/calisma/kafiye/{i}']]})
        if i % 4 == 3: PROG.append({"ad": "Tekrar", "is": TEK + [['Kâfiye alıştırması', '#/oku/kafiye/alistirma']]})
    PROG.append({"ad": "1. kısım denemesi", "is": [[f'Ünite {len(UN)}: {UN[-1]["ad"]}', f'#/calisma/kafiye/{len(UN) - 1}']]})
    PROG.append({"ad": "Bitiriş", "is": [['Kâfiye alıştırması: %80 üstü', '#/oku/kafiye/alistirma'], ['Zayıf ünitelere dönün; sonra mansûbât (hazırlanıyor)', '#/kitap/kafiye']]})
    import irab
    L = [(f'ü{u + 1}.e{e}', E['irab']) for u, U in enumerate(UN) for e, E in enumerate(U['etkinlik']) if E.get('irab')]
    uy, nq = irab.denetle(L); print(f'{len(L)} cümle ({nq} Kur’an, {sum(1 for _, C in L if C.get("h"))} hadis) denetlendi; {len(uy)} uyarı', *uy, sep='\n  ')
    for U in UN:
        for E in U['etkinlik']: E.pop('irab', None)
    yaz('kafiye', {"id": "kafiye", "baslik": "Kâfiye Çalışma Kitabı",
      "giris": "Birinci kısım: mukaddimeden merfûâtın sonuna kadar 15 ünite ve bir deneme. Mansûbât ve sonrası hazırlanıyor. Her ünitede sıra şöyledir: kâideyi hatırlama, âyetin hangi kâideye delil olduğunu bulma, âyet ve hadis i‘râbı, cümle ve dönüştürme, seçeneksiz kendi i‘râbınız ve metinden boşluk doldurma.",
      "uniteler": UN, "program": PROG})
