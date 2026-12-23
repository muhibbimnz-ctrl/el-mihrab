"""Zurûf çalışma kitabı: 12 ünite + genel deneme (Nahiv.unite_ayetli düzeni).
Çalıştır: export HAREKE=1; for n in 1 2; do python3 kisa.py zuruf$n.kisa serh_zuruf$n.txt; done; python3 serh.py zuruf serh_zuruf[12].txt
          python3 kisa.py banka_zuruf.kisa banka_zuruf.txt && python3 cal_zuruf.py"""
from ortak import yaz
from cal_nahiv import Nahiv
N = Nahiv('zuruf', 'Zurûf')
R = lambda b, a, z: [f'{b}.{i}' for i in range(a, z + 1)]
G = ['Zarf ve taalluk', 'Zaman ve mekân', 'Zarfın cümledeki yeri', 'Lağv ve müstekarr', 'İ‘râb bilgisi']
UNITS = [
 ('Zarf nedir?', 'الظرف الحقيقي والمجازي', R(0, 0, 4), G[0], ['Zarfı “ne zaman?” ve “nerede?” ile bulmak', 'Hakikî zarfı mecâzîden ayırmak']),
 ('Taalluk ve müteallak', 'التعلق والمتعلَّق', R(1, 0, 2), G[0], ['Zarfın bağlandığı kelimeyi bulmak', 'Müteallak olabilen altı çeşidi saymak']),
 ('Mef‘ûlün fîh ve masdarın vekâleti', 'المفعول فيه ونيابة المصدر', R(1, 3, 4), G[0], ['Cumhûr ile İbnü’l-Hâcib’in farkını söylemek', 'Zarf yerine geçen masdarı tanımak']),
 ('Zaman zarfı', 'ظرف الزمان', ['2.0'], G[1], ['Mübhem ile muayyen zamanı ayırmak', 'Zarf olan zaman ismini mef‘ûlden ayırmak']),
 ('Mübhem mekân ve altı cihet', 'المكان المبهم والجهات الست', R(2, 1, 3), G[1], ['Mübhem ile muayyen mekânı ayırmak', 'Altı ciheti cümlede kullanmak']),
 ('«عِنْدَ»den fersaha diğer mekân zarfları', 'عند ولدى ومكان ودخل وفرسخ', R(2, 4, 7), G[1], ['Cihet dışındaki zarfları tanımak', '«دَخَلَ، نَزَلَ، سَكَنَ» istisnasını bilmek']),
 ('Haber, sıfat, hâl, sıla', 'الخبر والصفة والحال والصلة', R(3, 0, 4), G[2], ['Zarfın dört yerini ayırmak', 'Nekre ve ma‘rife ölçüsünü uygulamak']),
 ('Zarfın fâil alması', 'رفع الظرف الفاعل', R(3, 5, 6), G[2], ['Altı dayanağı saymak', 'İki i‘râbı karşılaştırmak']),
 ('Lağv (hâs) zarf', 'الظرف اللغو', R(4, 0, 4), G[3], ['Lağv zarfı silme denemesiyle bulmak', 'Mahallin kime ait olduğunu söylemek']),
 ('Müstekarr (âmm) zarf', 'الظرف المستقر', R(4, 5, 8), G[3], ['Üç şartı uygulamak', 'Basra ve Kûfe’nin takdirini karşılaştırmak']),
 ('Nahiv ilmi ve ismin i‘râbı', 'علم النحو وإعراب الاسم', R(5, 0, 8), G[4], ['Nahvin tarifini, konusunu, faydasını söylemek', 'Altı i‘râb kısmını misalleriyle bilmek']),
 ('Fiilin i‘râbı ve hâtime', 'إعراب الفعل والخاتمة', R(5, 9, 13) + R(6, 0, 1), G[4], ['Muzârinin ref‘, nasb ve cezm alâmetlerini bulmak', 'İsim ile fiilin i‘râb paylaşımını bilmek']),
]
if __name__ == '__main__':
    UN = [N.unite_ayetli(i, *u) for i, u in enumerate(UNITS)] + [N.deneme(['1.0', '2.1', '3.2', '4.1', '4.5', '5.5'], 'Risâlenin bütün bölümlerinden karışık âyet, hadis ve cümleler. Kitaba bakmadan çözün; her etkinlikte hedef %80.', 'ajurrumiyye')]
    OKU = ['Zurûf’ta ilgili bölümü şerhiyle okuyun', '#/oku/zuruf']; TEK = [['Bugünün tekrarı', '#/tekrar'], ['Yanlışlarım', '#/yanlislar']]
    PROG = []
    for i, U in enumerate(UN[:-1]):
        PROG.append({"ad": U['ad'], "is": [OKU, [f'Ünite {i + 1}: {U["ad"]}', f'#/calisma/zuruf/{i}']]})
        if i % 4 == 3: PROG.append({"ad": "Tekrar", "is": TEK + [['Zurûf alıştırması', '#/oku/zuruf/alistirma']]})
    PROG.append({"ad": "Genel deneme", "is": [[f'Ünite {len(UN)}: {UN[-1]["ad"]}', f'#/calisma/zuruf/{len(UN) - 1}']]})
    PROG.append({"ad": "Bitiriş", "is": [['Zurûf alıştırması: %80 üstü', '#/oku/zuruf/alistirma'], ['Zayıf ünitelere dönün; sonra Âcurrûmiyye', '#/kitap/ajurrumiyye']]})
    import irab
    L = [(f'ü{u + 1}.e{e}', E['irab']) for u, U in enumerate(UN) for e, E in enumerate(U['etkinlik']) if E.get('irab')]
    uy, nq = irab.denetle(L); print(f'{len(L)} cümle ({nq} Kur’an, {sum(1 for _, C in L if C.get("h"))} hadis) denetlendi; {len(uy)} uyarı', *uy, sep='\n  ')
    for U in UN:
        for E in U['etkinlik']: E.pop('irab', None)
    yaz('zuruf', {"id": "zuruf", "baslik": "Zurûf Çalışma Kitabı",
      "giris": "Risâlenin tamamı 12 ünitede işlenir; sonda genel deneme var. Her ünitede sıra şöyledir: kâideyi hatırlama, âyetin hangi kâideye delil olduğunu bulma, âyet ve hadis i‘râbı, cümle ve dönüştürme, seçeneksiz kendi i‘râbınız ve metinden boşluk doldurma.",
      "uniteler": UN, "program": PROG})
