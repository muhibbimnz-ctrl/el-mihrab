"""Kavâidü'l-i‘râb çalışma kitabı (Nahiv.unite_ayetli düzeni; ek etkinlikler: mh = cümlenin mahalli, ed = edatın mânâsı). Yeni bâb hep SONA eklenir (banka anahtarı = ünite sırası).
Çalıştır: export HAREKE=1; for n in 1 2 3 4 5; do python3 kisa.py kavaid$n.kisa serh_kavaid$n.txt; done; python3 serh.py kavaid serh_kavaid[1-9].txt
          python3 kisa.py banka_kavaid.kisa banka_kavaid.txt && python3 cal_kavaid.py"""
from ortak import yaz
from cal_nahiv import Nahiv
N = Nahiv('kavaid', 'Kavâid')
R = lambda b, a, z: [f'{b}.{i}' for i in range(a, z + 1)]
G1 = '1. Bâb: Cümle'
BIR = [
 ('Cümle ve kelâm', 'الجملة والكلام', R(1, 0, 1) + ['0.0'], G1, ['Bir sözün cümle mi, kelâm mı olduğunu söylemek', 'Şart cümlesinin niçin kelâm olmadığını açıklamak']),
 ('İsim ve fiil cümlesi', 'الاسمية والفعلية', R(1, 2, 3), G1, ['Baştaki harfi atlayıp cümleyi adlandırmak', 'Nidâ ve iştigālde gizli fiili bulmak']),
 ('Büyük ve küçük cümle', 'الكبرى والصغرى', R(1, 4, 6), G1, ['İç içe mübtedâları sondan başa çözmek', 'Haber cümlesinin bağını göstermek']),
 ('Haber ve hâl olan cümle', 'الواقعة خبرا وحالا', R(2, 0, 1), G1, ['Haber cümlesinin mahallini bâbına göre vermek', 'Hâl cümlesinin sahibini ve bağını bulmak']),
 ('Mef‘ûl ve muzâfun ileyh olan cümle', 'الواقعة مفعولا ومضافا إليه', R(2, 2, 3), G1, ['Mekûlü ve ta‘lîki tanımak', 'Cümleye muzâf olan zarfları bilmek']),
 ('Şartın cevabı olan cümle', 'الواقعة جوابا لشرط جازم', R(2, 4, 6), G1, ['Cezmin fiilde mi cümlede mi olduğunu söylemek', 'Merfû‘ cevap hakkındaki iki görüşü açıklamak']),
 ('Tâbi olan cümleler', 'التابعة لمفرد ولجملة', R(2, 7, 9), G1, ['Sıfat cümlesinin mahallini mevsûfa göre vermek', 'Vâvın çeşidine göre mahalli değiştirmek']),
 ('İbtidâiyye cümlesi', 'الابتدائية', R(3, 0, 4), G1, ['Mânâya bakıp istînâfı tanımak', '«حَتَّى»dan sonraki cümle ihtilafını açıklamak']),
 ('Sıla ve ara cümle', 'الصلة والمعترضة', R(3, 5, 7), G1, ['İsim ve harf mevsûlü ayırmak', 'Ara cümleyi çıkararak bulmak']),
 ('Tefsîriyye cümlesi', 'التفسيرية', R(3, 8, 14), G1, ['Açıklayan cümleyi haberden ayırmak', 'Şelevbîn’in görüşünü uygulamak']),
 ('Kasemin ve câzim olmayan şartın cevabı', 'جواب القسم والشرط غير الجازم', R(3, 15, 20), G1, ['Kasemin cevabını tanımak', 'Hangi şart cevabının mahalli olmadığını söylemek']),
 ('Nekre ve ma‘rifeden sonra gelen cümle', 'الجمل بعد النكرات والمعارف', R(4, 0, 4), G1, ['Sıfat, hâl ve iki ihtimali ayırmak', 'Kâidenin şartlarını saymak']),
]
G2 = '2. Bâb: Câr-mecrûr ve zarf'
IKI = [
 ('Taalluk', 'التعلق', R(5, 0, 1), G2, ['Câr-mecrûrun bağlandığı kelimeyi soruyla bulmak', 'Fiil ile fiil mânâsındaki kelimeyi ayırmak']),
 ('Hiçbir şeye bağlanmayan harfler', 'ما لا يتعلق بشيء', R(5, 2, 5), G2, ['Zâid harfi tanıyıp mecrûrun asıl görevini söylemek', '«لَعَلَّ», «لَوْلَاكَ» ve kâf ihtilafını açıklamak']),
 ('Sıfat, hâl, haber ve sıla olan câr-mecrûr', 'متعلق الصفة والحال والخبر والصلة', R(6, 0, 1) + R(7, 0, 1), G2, ['Mahzûf müteallakı takdir etmek', 'Sılada niçin yalnız fiil takdir edildiğini söylemek']),
 ('Fâil alan câr-mecrûr ve zarf', 'رفع الفاعل والظرف', R(8, 0, 5), G2, ['Altı dayanağı saymak', 'Câr-mecrûrun hükümlerini zarfa uygulamak']),
]
G3 = '3. Bâb: Mu‘ribin muhtaç olduğu kelimeler'
UC = [
 ('Tek vecihli kelimeler', 'قط وعوض وأجل وبلى', R(9, 0, 3), G3, ['Geçmiş ve gelecek için doğru zarfı seçmek', 'Menfî söze doğru cevabı vermek']),
 ('«إِذَا» ve «إِذْ»', 'إذا وإذ', R(10, 0, 1) + ['11.0'], G3, ['Şart ile müfâceeyi ardındaki cümleden ayırmak', '«إِذْ»in ta‘lîl mânâsını tanımak']),
 ('«لَمَّا», «نَعَمْ», «إِي»', 'لما ونعم وإي', R(11, 1, 4), G3, ['«لَمَّا»nın üç vechini ayırmak', 'Cevap harflerini yerinde kullanmak']),
 ('«حَتَّى»', 'حتى', R(11, 5, 8), G3, ['«حَتَّى»nın üç vechini i‘râbdan tanımak', '«إِلَى» ve «كَيْ» mânâlarını denemek']),
 ('«كَلَّا» ve «لَا»', 'كلا ولا', R(11, 9, 11), G3, ['Üç «لَا»yı ayırmak', '«كَلَّا»nın mânâsını delille seçmek']),
 ('«لَوْلَا»', 'لولا', R(12, 0, 2), G3, ['İmtinâ‘, tahdîd, arz ve tevbîhi ardındaki kelimeden ayırmak', 'Mahzûf haberi takdir etmek']),
 ('Kesralı «إِنْ»', 'إن المكسورة الخفيفة', R(12, 3, 4), G3, ['Dört «إِنْ»i ayırmak', '«مَا» ile «إِنْ» bir araya gelince hangisinin zâid olduğunu söylemek']),
 ('Fethalı «أَنْ»', 'أن المفتوحة الخفيفة', R(12, 5, 9), G3, ['Dört «أَنْ»i öncesine bakarak ayırmak', 'Müfessirenin şartlarını uygulamak']),
 ('«مَنْ» ve «أَيّ»', 'من وأي', ['12.10'] + R(13, 0, 1), G3, ['Şart, mevsûl ve istifhâmı fiilin i‘râbından ayırmak', '«أَيّ»nün harekesinden görevini bulmak']),
 ('«لَوْ»: geçmişte şart', 'لو الشرطية', R(13, 2, 5), G3, ['Cevabın hükmünü sebep sayısından çıkarmak', 'Müellifin tarifini savunmak']),
 ('«لَوْ»: öteki vecihler', 'لو المصدرية والتمني وغيرهما', R(13, 6, 9), G3, ['Masdariyye, temennî, arz ve taklîli ayırmak', 'Gizli «أَنْ» ile nasbın iki sebebini bilmek']),
 ('«قَدْ»', 'قد', R(14, 0, 4), G3, ['«قَدْ»in yedi vechini tanımak', 'Kasem ve hâldeki «قَدْ»i açıklamak']),
 ('Vâv', 'الواو', R(15, 0, 4), G3, ['Sekiz vâvı ardındaki i‘râbdan tanımak', '“Sekiz vâvı” iddiasını cevaplamak']),
 ('İsim olan «مَا»', 'ما الاسمية', R(16, 0, 3), G3, ['Yedi vechi ayırmak', 'İstifhâm «مَا»sının elifini düşürmek']),
 ('Harf olan «مَا»', 'ما الحرفية', R(16, 4, 6), G3, ['Masdariyye ile mevsûlü ayırmak', 'Kâffe ile zâideyi amelden ayırmak']),
]
G4 = '4. Bâb: İ‘râb ibareleri'
DORT = [
 ('Doğru ibare: fiil, edat, izâfet', 'عبارات الإعراب', R(17, 0, 2), G4, ['Her kelime için kısa ve eksiksiz ibareyi söylemek', 'Yanlış ibarenin kusurunu göstermek']),
 ('Atıf harfleri ve «إِنَّ»nin ibareleri', 'عبارات العطف وإن', R(17, 3, 4), G4, ['Dört atıf harfini mânâsıyla söylemek', 'Kısa söyleyişi yerinde kullanmak']),
 ('İ‘râb yapanın borçları', 'وصايا المعرب', R(18, 0, 4), G4, ['Beş borcu her cümlede ödemek', 'Çeşit ile görevi ayırmak']),
 ('Kur’an’da te’kîd harfi', 'الزائد في القرآن', R(18, 5, 7), G4, ['“Zâid” sözünün ıstılah mânâsını bilmek', 'Bir i‘râb iddiasını adım adım sınamak']),
]
# (üniteler, deneme adı, Arapçası, bankadaki anahtarı, boşluk paragrafları, hedef, açıklama)
KISIM = [
 (BIR, '1. Bâb denemesi: cümle', 'اختبار باب الجملة', 'd', ['1.1', '2.3', '2.7', '3.6', '4.0', '4.3'], 'Her cümlenin mahallini karışık misallerde bulmak', 'Birinci Bâb’ın bütün meselelerinden karışık âyet, hadis ve cümleler. Kitaba bakmadan çözün; her etkinlikte hedef %80.'),
 (IKI, '2. Bâb denemesi: câr-mecrûr ve zarf', 'اختبار باب الجار والمجرور', 'd2', ['5.0', '5.2', '6.0', '7.0', '8.1', '8.3'], 'Her câr-mecrûrun ve zarfın müteallakını bulmak', 'İkinci Bâb’ın bütün meselelerinden karışık âyet, hadis ve cümleler. Kitaba bakmadan çözün; her etkinlikte hedef %80.'),
 (UC, '3. Bâb denemesi: edatlar', 'اختبار باب الأدوات', 'd3', ['9.3', '11.5', '12.3', '13.4', '15.1', '16.4'], 'Yirmi kelimeyi karışık misallerde mânâsıyla tanımak', 'Üçüncü Bâb’ın yirmi kelimesinden karışık âyet, hadis ve cümleler. Kitaba bakmadan çözün; her etkinlikte hedef %80.'),
 (DORT, '4. Bâb denemesi: i‘râb ibareleri', 'اختبار باب العبارات', 'd4', ['17.0', '17.1', '17.3', '18.0', '18.3', '18.5'], 'İ‘râbı kısa, açık ve eksiksiz söylemek', 'Dördüncü Bâb’dan karışık âyet, hadis ve cümleler. Kitaba bakmadan çözün; her etkinlikte hedef %80.'),
 ([], 'Bitiriş denemesi: bütün Kavâid', 'اختبار القواعد كلها', 'd5', ['1.1', '2.4', '3.8', '5.2', '8.1', '11.7', '13.2', '16.1', '18.0'], 'Cümlenin mahallini, müteallakı ve edatın mânâsını karışık misallerde bulmak', 'Mukaddimeden hâtimeye kadar bütün kitaptan karışık âyet, hadis ve cümleler. Kitaba bakmadan çözün; %80’e ulaşınca Kavâid’i bitirmiş sayılırsınız.'),
]
GIRIS = 'Kitap dört bâbdır: cümle ve mahalli, câr-mecrûr ve zarf, mu‘ribin muhtaç olduğu yirmi kelime, i‘râb ibareleri. Her bâbın sonunda deneme vardır. Her ünitede sıra şöyledir: kâideyi hatırlama, cümlenin mahallini veya edatın mânâsını bulma, âyetin hangi kâideye delil olduğunu bulma, âyet ve hadis i‘râbı, cümle dönüştürme, kendi i‘râbınızı yazma ve metinden boşluk doldurma.'
if __name__ == '__main__':
    import irab
    UN, PROG = [], []
    OKU = ['Kavâid’de ilgili bölümü şerhiyle okuyun', '#/oku/kavaid']; TEK = [['Bugünün tekrarı', '#/tekrar'], ['Yanlışlarım', '#/yanlislar']]
    for no, (L, ad, ar, ak, kz, hd, ac) in enumerate(KISIM):
        ilk = len(UN)
        for j, u in enumerate(L):
            i = len(UN); UN.append(N.unite_ayetli(i, *u))
            PROG.append({"ad": u[0], "is": [OKU, [f'Ünite {i + 1}: {u[0]}', f'#/calisma/kavaid/{i}']]})
            if j % 4 == 3: PROG.append({"ad": "Tekrar", "is": TEK + [['Kavâid alıştırması', '#/oku/kavaid/alistirma']]})
        if not ak: continue   # bâb daha bitmedi: deneme yok
        D = N.deneme(kz, ac, '', ak, {str(k + 1) for k in range(ilk, len(UN))} if L else None)
        D.update(ad=ad, ar=ar, grup='Deneme', hedef=[hd]); UN.append(D)
        PROG.append({"ad": ad, "is": [[f'Ünite {len(UN)}: {ad}', f'#/calisma/kavaid/{len(UN) - 1}']]})
    PROG.append({"ad": "Bitiriş", "is": [['Kavâid alıştırması: %80 üstü', '#/oku/kavaid/alistirma'], ['Zayıf ünitelere dönün', '#/kitap/kavaid']]})
    L = [(f'ü{u + 1}.e{e}', E['irab']) for u, U in enumerate(UN) for e, E in enumerate(U['etkinlik']) if E.get('irab')]
    uy, nq = irab.denetle(L); print(f'{len(UN)} ünite, {len(L)} cümle ({nq} Kur’an, {sum(1 for _, C in L if C.get("h"))} hadis) denetlendi; {len(uy)} uyarı', *uy, sep='\n  ')
    print('mahal sorusu', sum(len(U['mh']) for U in N.BK.values()), '· edat sorusu', sum(len(U['ed']) for U in N.BK.values()))
    for U in UN:
        for E in U['etkinlik']: E.pop('irab', None)
    yaz('kavaid', {"id": "kavaid", "baslik": "Kavâidü’l-i‘râb Çalışma Kitabı", "giris": GIRIS, "uniteler": UN, "program": PROG})
