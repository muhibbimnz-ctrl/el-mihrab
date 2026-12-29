"""Tercüman'ın cümle verisi: kalip.txt (elle yazılan yolculuk cümleleri) + uygulamadaki kelime ve derslerin Türkçesi hazır kısa cümleleri.
Çıktı: data/tercuman/{ar,fa,en}.json  k: konu konu yolculuk cümleleri, s: kalıptan türetilenler, c: ders ve diyalog cümleleri, w: tek kelimeler; diyalog-*.json: diyalogların tamamı
Âyet, hadis ve kaynaklı metin alınmaz (parantezli cümleler atlanır). Çalıştırma: python3 tools/tercuman/derle.py"""
import glob, json, os, re
KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); os.chdir(KOK)
konu = []
for i, s in enumerate(open('tools/tercuman/kalip.txt', encoding='utf-8'), 1):
    s = s.strip()
    if not s: continue
    if s[0] == '#': konu.append((s[1:].strip(), [])); continue
    p = [x.strip() for x in s.split('|')]
    assert len(p) == 4 and all(p), f'{i}: {s}'
    assert len({x.count('{n}') for x in p}) == 1, f'{i}: sayı yeri tutmuyor'
    konu[-1][1].append(p)
# kelime.txt: her kelime kalıplara oturtulur → s (yolculuk cümlesi sayılır, Cümleler listesinde gösterilmez)
sinif = ''
GRUP = {'yer': 'Yer sorma ve gitme', 'şey': 'İsteme ve satın alma', 'fiil': 'Yapmak istediğim işler', 'aile': 'Ailem ve arkadaşım', 'vücut': 'Neresi ağrıyor?', 'meslek': 'Meslekler', 'ülke': 'Nereliyim?', 'gün': 'Günler', 'renk': 'Renkler', 'sıfat': 'Nasıl bir şey?', 'gidis': 'Birlikte gitme', 'istek': 'Siz ve biz: isteme', 'kilo': 'Kiloyla alma', 'nitelik': 'Büyük, küçük, renkli', 'siz': 'Siz ve biz: ne yapalım', 'zaman': 'Ne zaman yapacağım', 'aileis': 'Ailem ne yapmak istiyor?', 'aileyer': 'Ailem nereye gitmek istiyor?'}
turet = {g: [] for g in GRUP}
def buyuk(t): return ('İ' if t[0] == 'i' else t[0].upper()) + t[1:]
def soru(t): # mı/mi/mu/mü
    v = [c for c in t.lower().replace('â', 'a').replace('î', 'i').replace('û', 'u') if c in 'aıoueiöü'][-1]
    return {'a': 'mı', 'ı': 'mı', 'e': 'mi', 'i': 'mi', 'o': 'mu', 'u': 'mu', 'ö': 'mü', 'ü': 'mü'}[v]
def siz(t): m = soru(t); return m + 's' + m[1] + 'n' + m[1] + 'z'
def cogul(i): return i.endswith('s') and not i.startswith(('a ', 'an '))
def the(i): return 'the ' + re.sub(r'^(a|an) ', '', i)
KAPALI = set('Eczane Çarşı Market Lokanta Banka Postane Müze Fırın Kütüphane Kitapçı Çamaşırhane Kasap Manav Kuyumcu Kafeterya Cami'.split()) | {'Döviz bürosu', 'Hurma pazarı', 'Alışveriş merkezi', 'Bilet gişesi', 'Yemek salonu', 'Hayvanat bahçesi', 'Türk Konsolosluğu', 'Kayıp eşya bürosu', 'Abdesthane'}
def har(w, i): # i: 0 ref, 1 nasb, 2 cer · belirli
    if '~' in w: return w.split('~')[i]
    return w.replace('*', '\u064f\u064e\u0650'[i])
def ten(w, i):
    if '~' in w: return w.split('~')[{1: 0, 0: 1, 2: 2}[i]]
    if i == 1: return w.replace('*', '\u064b' if w[-2] in 'ةء' else '\u064bا')
    return w.replace('*', '\u064c' if i == 0 else '\u064d')
GUNES = 'تثدذرزسشصضطظلن'
def belirli(w): # harf-i ta'rif, ref
    return 'ال' + w[0] + ('\u0651' if w[0] in GUNES else '') + w[1:].replace('*', '\u064f')
for s in [*open('tools/tercuman/kelime.txt', encoding='utf-8'), *open('tools/tercuman/turet.txt', encoding='utf-8')]:
    s = s.strip()
    if s.startswith('#'):
        sinif = s[2:].split(':')[0]; continue
    if not s: continue
    p = [x.strip() for x in s.split('|')]
    if sinif == 'yer':
        t, e, a, f, i = p; T = turet['yer']
        be = 'are' if i in ('the stairs',) else 'is'; di = 'ة*' in a or 'ةُ ' in a or t in ('Arafat', 'Müzdelife', 'Mina')
        hel = 'هَلِ ' if a.startswith('ال') else 'هَلْ '; an = 'عَنِ ' if a.startswith('ال') else 'عَنْ '
        T += [[f'{t} nerede?', f'أَيْنَ {har(a, 0)}؟', f'{f} کجاست؟', f'Where {be} {i}?'],
              [f'{e} gitmek istiyorum.', f'أُرِيدُ الذَّهَابَ إِلَى {har(a, 2)}.', f'می‌خواهم به {f} بروم.', f'I want to go to {i}.'],
              [f'{e} nasıl giderim?', f'كَيْفَ أَذْهَبُ إِلَى {har(a, 2)}؟', f'چطور به {f} بروم؟', f'How do I get to {i}?'],
              [f'{t} uzak mı?', hel + har(a, 0) + (' بَعِيدَةٌ؟' if di else ' بَعِيدٌ؟'), f'{f} دور است؟', f'{be.capitalize()} {i} far?'],
              [f'{t} buraya yakın mı?', hel + har(a, 0) + (' قَرِيبَةٌ مِنْ هُنَا؟' if di else ' قَرِيبٌ مِنْ هُنَا؟'), f'{f} به اینجا نزدیک است؟', f'{be.capitalize()} {i} near here?'],
              [f'{t} arıyorum.', f'أَبْحَثُ {an}{har(a, 2)}.', f'دنبال {f} می‌گردم.', f'I am looking for {i}.'],
              [f'{e} kaç dakika?', f'كَمْ دَقِيقَةً إِلَى {har(a, 2)}؟', f'تا {f} چند دقیقه راه است؟', f'How many minutes is it to {i}?'],
              [f'{e} götürün beni.', f'خُذْنِي إِلَى {har(a, 2)}.', f'مرا به {f} ببرید.', f'Take me to {i}.']]
        if t in KAPALI:
            T += [[f'{t} açık mı?', hel + har(a, 0) + (' مَفْتُوحَةٌ؟' if di else ' مَفْتُوحٌ؟'), f'{f} باز است؟', f'Is {i} open?'],
                  [f'{t} kapalı mı?', hel + har(a, 0) + (' مُغْلَقَةٌ؟' if di else ' مُغْلَقٌ؟'), f'{f} بسته است؟', f'Is {i} closed?'],
                  [f'{t} kaçta açılıyor?', ('مَتَى تَفْتَحُ ' if di else 'مَتَى يَفْتَحُ ') + har(a, 0) + '؟', f'{f} ساعت چند باز می‌شود؟', f'What time does {i} open?'],
                  [f'{t} kaçta kapanıyor?', ('مَتَى تُغْلِقُ ' if di else 'مَتَى يُغْلِقُ ') + har(a, 0) + '؟', f'{f} ساعت چند بسته می‌شود؟', f'What time does {i} close?']]
    elif sinif in ('şey', 'kişi'):
        t, a, f, i = p; T = turet['şey']; be = 'are' if cogul(i) else 'is'
        T += [[f'{t} istiyorum.', f'أُرِيدُ {ten(a, 1)}.', f'{f} می‌خواهم.', f'I want {i}.'],
              [f'{t} istemiyorum.', f'لَا أُرِيدُ {ten(a, 1)}.', f'{f} نمی‌خواهم.', f"I don't want {i}."],
              [f'{t} var mı?', f'هَلْ عِنْدَكُمْ {ten(a, 0)}؟', f'{f} دارید؟', f'Do you have {i}?'],
              [f'{t} yok.', f'لَيْسَ عِنْدَنَا {ten(a, 0)}.', f'{f} نداریم.', f"We don't have {i}."],
              [f'{t} lazım.', f'أَحْتَاجُ إِلَى {ten(a, 2)}.', f'{f} لازم دارم.', f'I need {i}.'],
              [f'{t} arıyorum.', f'أَبْحَثُ عَنْ {ten(a, 2)}.', f'دنبال {f} می‌گردم.', f'I am looking for {i}.']]
        if sinif == 'şey':
            T += [[f'{t} nereden alabilirim?', f'مِنْ أَيْنَ أَشْتَرِي {ten(a, 1)}؟', f'از کجا {f} بخرم؟', f'Where can I buy {i}?'],
                  [f'{t} alabilir miyim?', f'هَلْ يُمْكِنُنِي أَنْ آخُذَ {ten(a, 1)}؟', f'می‌توانم {f} بگیرم؟', f'Can I have {i}?'],
                  [f'{t} verir misiniz?', f'أَعْطِنِي {ten(a, 1)} مِنْ فَضْلِكَ.', f'لطفاً {f} بدهید.', f'Could you give me {i}?'],
                  [f'{t} satıyor musunuz?', f'هَلْ تَبِيعُونَ {ten(a, 1)}؟', f'{f} می‌فروشید؟', f'Do you sell {i}?'],
                  [f'{t} aldım.', f'اِشْتَرَيْتُ {ten(a, 1)}.', f'{f} خریدم.', f'I bought {i}.']]
            if '~' not in a:
                T += [[f'{t} ne kadar?', f'بِكَمِ {belirli(a)}؟', f'{f} چند است؟', f'How much {be} {i}?'],
                      [f'{t} nerede?', f'أَيْنَ {belirli(a)}؟', f'{f} کجاست؟', f'Where {be} {the(i)}?']]
    elif sinif == 'fiil':
        m, eb, me, a, f, i = p; T = turet['fiil']; yildiz = m.endswith('*'); m = m.rstrip('*'); assert eb.endswith(('ebilir', 'abilir')), eb
        olm = eb[:-6] + ('emiyorum' if eb.endswith('ebilir') else 'amıyorum')
        T += [[buyuk(f'{m} istiyorum.'), f'أُرِيدُ أَنْ {a}.', f'می‌خواهم {f}.', f'I want to {i}.'],
              [buyuk(f'{m} istemiyorum.'), f'لَا أُرِيدُ أَنْ {a}.', f'نمی‌خواهم {f}.', f"I don't want to {i}."],
              [buyuk(f'{eb} miyim?'), f'هَلْ يُمْكِنُنِي أَنْ {a}؟', f'می‌توانم {f}؟', f'Can I {i}?'],
              [buyuk(f'{me} lazım.'), f'يَجِبُ أَنْ {a}.', f'باید {f}.', f'I have to {i}.'],
              [buyuk(f'{olm}.'), f'لَا أَسْتَطِيعُ أَنْ {a}.', f'نمی‌توانم {f}.', f"I can't {i}."]]
        if yildiz: T.append([f'Nerede {eb}im?', f'أَيْنَ يُمْكِنُنِي أَنْ {a}؟', f'کجا می‌توانم {f}؟', f'Where can I {i}?'])
    elif sinif == 'aile': AILE = globals().setdefault('AILE', []); AILE.append(p)
    elif sinif == 'hâl':
        for t, c, a, f, i in AILE:
            h, ae, ak, hf, hi = p; x = ae if c == 'e' else ak
            turet['aile'].append([f'{t} {h}', f'{x[1:]} {a}؟' if x[0] == '@' else f'{a} {x}', f'{f} {hf}', f'{hi[1:]} my{i[2:]}?' if hi[0] == '@' else f'{i} {hi}'])
    elif sinif == 'sıfat':
        t, a, f, i = p
        turet['sıfat'] += [[f'Bu çok {t}.', f'هٰذَا {ten(a, 0)} جِدًّا.', f'این خیلی {f} است.', f'This is very {i}.'],
                           [f'Bu {t} mı?'.replace('mı', soru(t)), f'هَلْ هٰذَا {ten(a, 0)}؟', f'این {f} است؟', f'Is this {i}?'],
                           [f'Bu {t} değil.', f'هٰذَا لَيْسَ {ten(a, 1)}.', f'این {f} نیست.', f'This is not {i}.'],
                           [buyuk(f'{t} bir şey istiyorum.'), f'أُرِيدُ شَيْئًا {ten(a, 1)}.', f'یک چیز {f} می‌خواهم.', f'I want something {i}.']]
    elif sinif == 'meslek':
        t, a, f, i = p; a0 = a.split('~')[0] if '~' in a else ten(a, 0)
        ek = soru(t)[1]; tum = {'öğretmen': 'Öğretmenim', 'işçi': 'İşçiyim', 'çiftçi': 'Çiftçiyim', 'aşçı': 'Aşçıyım', 'terzi': 'Terziyim', 'gazeteci': 'Gazeteciyim', 'araştırmacı': 'Araştırmacıyım', 'eczacı': 'Eczacıyım', 'öğrenci': 'Öğrenciyim'}.get(t, buyuk(t) + ek + 'm')
        turet['meslek'] += [[f'{tum}.', f'أَنَا {a0}.', f'من {f} هستم.', f'I am {i}.'], [buyuk(f'{t} {siz(t)}?'), f'هَلْ أَنْتَ {a0}؟', f'شما {f} هستید؟', f'Are you {i}?']]
    elif sinif == 'ülke':
        t, a, f, i = p; ek = soru(t)[1]; mi = 'مِنَ' if a.startswith('ال') else 'مِنْ'
        turet['ülke'] += [[f'{t}{ek}m.', f'أَنَا {mi} {a}.', f'من اهل {f} هستم.', f'I am from {i}.'], [f'{t} {siz(t)}?', f'هَلْ أَنْتَ {mi} {a}؟', f'شما اهل {f} هستید؟', f'Are you from {i}?']]
    elif sinif == 'gün':
        t, a, f, i = p
        turet['gün'] += [[f'{t} günü gidiyorum.', f'سَأَذْهَبُ {a}.', f'{f} می‌روم.', f'I am leaving {i}.'], [f'{t} günü geliyorum.', f'سَآتِي {a}.', f'{f} می‌آیم.', f'I am coming {i}.'],
                         [f'{t} günü açık mı?', f'هَلْ هُوَ مَفْتُوحٌ {a}؟', f'{f} باز است؟', f'Is it open {i}?'], [f'{t} günü buluşalım.', f'لِنَلْتَقِ {a}.', f'{f} همدیگر را ببینیم.', f"Let's meet {i}."]]
    elif sinif == 'renk':
        t, a, f, i = p
        turet['renk'] += [[f'{t} rengi var mı?', f'هَلْ يُوجَدُ بِاللَّوْنِ {har(a, 2)}؟', f'رنگ {f} دارید؟', f'Do you have it in {i}?'], [f'{t} olanı istiyorum.', f'أُرِيدُ اللَّوْنَ {har(a, 1)}.', f'رنگ {f} را می‌خواهم.', f'I want the {i} one.'],
                          [f'{t} rengi istemiyorum.', f'لَا أُرِيدُ اللَّوْنَ {har(a, 1)}.', f'رنگ {f} را نمی‌خواهم.', f"I don't want the {i} one."]]
    elif sinif == 'vücut':
        t, o, a, f, z, i = p
        turet['vücut'] += [[f'{t} ağrıyor.', f'عِنْدِي أَلَمٌ فِي {a}.', f'{f} درد می‌کند.', f'My {i} hurts.'], [f'Oğlumun {o} ağrıyor.', f'عِنْدَ ابْنِي أَلَمٌ فِي {a}.', f'{z} پسرم درد می‌کند.', f"My son's {i} hurts."],
                           [f'Kızımın {o} ağrıyor.', f'عِنْدَ ابْنَتِي أَلَمٌ فِي {a}.', f'{z} دخترم درد می‌کند.', f"My daughter's {i} hurts."]]
var = {p[0].lower() for _, C in konu for p in C}; 
# ---- Kalıpların çaprazlanması: öteki şahıslar, zaman, aile, nitelik ----
YENIR = set('Et Tavuk Balık Pilav Hurma Peynir Portakal Elma Muz Üzüm Domates Salatalık Zeytin Kavun Karpuz Limon Nar İncir Çilek Patates Soğan Sarımsak Biber Havuç Patlıcan Fasulye Nohut Mercimek Makarna Un Tereyağı Fındık Ceviz Badem Bal Baharat Bisküvi'.split()) | {'Kuzu eti', 'Dana eti', 'Kuru üzüm'}
GIYIM = {'Ayakkabı', 'Gömlek', 'Elbise', 'Başörtüsü', 'Çanta', 'Terlik', 'Seccade', 'Pantolon', 'Ceket', 'Mont', 'Çorap', 'Kemer', 'Takke', 'Şapka', 'Ferace', 'Cüzdan', 'Şemsiye', 'Kalem', 'Defter', 'Battaniye', 'Havlu', 'Tesbih'}
NITELIK = [('Büyük', 'كَبِير', 'بزرگ', 'big'), ('Küçük', 'صَغِير', 'کوچک', 'small'), ('Yeni', 'جَدِيد', 'نو', 'new'), ('Ucuz', 'رَخِيص', 'ارزان', 'cheap'), ('Güzel', 'جَمِيل', 'قشنگ', 'nice'), ('Temiz', 'نَظِيف', 'تمیز', 'clean')]
RENK2 = [('Beyaz', 'أَبْيَضُ', 'بَيْضَاءُ', 'سفید', 'white'), ('Siyah', 'أَسْوَدُ', 'سَوْدَاءُ', 'سیاه', 'black'), ('Kırmızı', 'أَحْمَرُ', 'حَمْرَاءُ', 'قرمز', 'red'), ('Yeşil', 'أَخْضَرُ', 'خَضْرَاءُ', 'سبز', 'green'), ('Mavi', 'أَزْرَقُ', 'زَرْقَاءُ', 'آبی', 'blue'), ('Sarı', 'أَصْفَرُ', 'صَفْرَاءُ', 'زرد', 'yellow'), ('Kahverengi', 'بُنِّيٌّ', 'بُنِّيَّةٌ', 'قهوه‌ای', 'brown'), ('Gri', 'رَمَادِيٌّ', 'رَمَادِيَّةٌ', 'خاکستری', 'grey')]
SATIR, sinif = {}, ''
for q in [*open('tools/tercuman/kelime.txt', encoding='utf-8'), *open('tools/tercuman/turet.txt', encoding='utf-8')]:
    q = q.strip()
    if q.startswith('#'): sinif = q[2:].split(':')[0]; continue
    if q: SATIR.setdefault(sinif, []).append([x.strip() for x in q.split('|')])
def izafe(f): # Farsça sıfat tamlaması
    if f[-1] == 'ه' and f != 'کلاه': return f + '\u0654'
    return f + 'ی' if f[-1] in 'او' else f
def kucuk(e): # özel ad değilse cümle içinde küçük
    return e if re.match("(Harem|Kâbe|Arafat|Mina|Müzdelife|Kuba|Uhud|Hira|Cennet|Türk)", e) else {'I': 'ı', 'İ': 'i'}.get(e[0], e[0].lower()) + e[1:]
ICERI = {'Merdiven', 'Kapı', 'Çıkış', 'Giriş', 'Asansör', 'Resepsiyon', 'Tuvalet'}
def sahis(a, h): # muzâri mansûb: ben → o/sen (ي ت) / biz (ن); ilk kelimenin ilk harfi değişir
    if a[0] == 'آ': return h + '\u064eأْ' + a[1:]
    assert a[0] == 'أ' and a[1] in '\u064e\u064f', a
    return h + a[1:]
def fsahis(f, e): assert f.endswith('م'), f; return f[:-1] + e # بروم → برود / برویم / بروید
AD = {t: (t, c, a, f, i[3:]) for t, c, a, f, i in SATIR['aile']}
BENIM = ('ailemi', 'üstümü', 'bavulumu', 'biletimi') # "benim" anlamı taşıyanlar başka şahsa çevrilmez
ZAMAN = [('Bugün', 'اليَوْمَ', 'امروز', 'today'), ('Yarın', 'غَدًا', 'فردا', 'tomorrow'), ('Şimdi', 'الآنَ', 'الان', 'now'), ('Namazdan sonra', 'بَعْدَ الصَّلَاةِ', 'بعد از نماز', 'after the prayer'), ('Bu akşam', 'هٰذَا المَسَاءَ', 'امشب', 'this evening')]
for m, eb, me, a, f, i in SATIR['fiil']:
    m = m.rstrip('*'); T = turet['zaman']
    for zt, za, zf, ze in ZAMAN: T.append([f'{zt} {m} istiyorum.', f'أُرِيدُ أَنْ {a} {za}.', f'{zf} می‌خواهم {f}.', f'I want to {i} {ze}.'])
    T.append([f'Ne zaman {eb}im?', f'مَتَى يُمْكِنُنِي أَنْ {a}؟', f'کی می‌توانم {f}؟', f'When can I {i}?'])
    if m.startswith(BENIM): continue
    turet['siz'] += [[buyuk(f'{m} istiyoruz.'), f'نُرِيدُ أَنْ {sahis(a, "ن")}.', f'می‌خواهیم {fsahis(f, "یم")}.', f'We want to {i}.'],
                     [buyuk(f'{m} istemiyoruz.'), f'لَا نُرِيدُ أَنْ {sahis(a, "ن")}.', f'نمی‌خواهیم {fsahis(f, "یم")}.', f"We don't want to {i}."],
                     [buyuk(f'{m} istiyor musunuz?'), f'هَلْ تُرِيدُ أَنْ {sahis(a, "ت")}؟', f'می‌خواهید {fsahis(f, "ید")}؟', f'Do you want to {i}?'],
                     [buyuk(f'{eb} miyiz?'), f'هَلْ يُمْكِنُنَا أَنْ {sahis(a, "ن")}؟', f'می‌توانیم {fsahis(f, "یم")}؟', f'Can we {i}?'],
                     [buyuk(f'{eb} misiniz?'), f'هَلْ يُمْكِنُكَ أَنْ {sahis(a, "ت")}؟', f'می‌توانید {fsahis(f, "ید")}؟', f'Can you {i}?'],
                     [f'Ne zaman {eb}iz?', f'مَتَى يُمْكِنُنَا أَنْ {sahis(a, "ن")}؟', f'کی می‌توانیم {fsahis(f, "یم")}؟', f'When can we {i}?']]
    for t, c, aa, af, ai in AD.values():
        h = 'ي' if c == 'e' else 'ت'; v = h + '\u064f' + 'رِيدُ'; k = aa
        turet['aileis'] += [[f'{t} {m} istiyor.', f'{k} {v} أَنْ {sahis(a, h)}.', f'{af} می‌خواهد {fsahis(f, "د")}.', f'My {ai} wants to {i}.'],
                            [f'{t} {m} istemiyor.', f'{k} لَا {v} أَنْ {sahis(a, h)}.', f'{af} نمی‌خواهد {fsahis(f, "د")}.', f"My {ai} doesn't want to {i}."],
                            [f'{t} {eb} mi?', f'هَلْ {"يَ" if c == "e" else "تَ"}سْتَطِيعُ {k} أَنْ {sahis(a, h)}؟', f'{af} می‌تواند {fsahis(f, "د")}؟', f'Can my {ai} {i}?']]
for t, e, a, f, i in SATIR['yer']:
    g = har(a, 2)
    turet['gidis'] += [[f'{e} gidiyorum.', f'أَنَا ذَاهِبٌ إِلَى {g}.', f'دارم به {f} می‌روم.', f'I am going to {i}.'],
                       [f'{e} gidiyoruz.', f'نَحْنُ ذَاهِبُونَ إِلَى {g}.', f'داریم به {f} می‌رویم.', f'We are going to {i}.'],
                       [f'{e} gidiyor musunuz?', f'هَلْ أَنْتَ ذَاهِبٌ إِلَى {g}؟', f'به {f} می‌روید؟', f'Are you going to {i}?'],
                       [f'{e} beraber gidelim.', f'لِنَذْهَبْ مَعًا إِلَى {g}.', f'با هم به {f} برویم.', f"Let's go to {i} together."],
                       [f'{e} yürüyerek gidilir mi?', f'هَلْ يُمْكِنُ الذَّهَابُ إِلَى {g} مَشْيًا؟', f'می‌شود پیاده به {f} رفت؟', f'Can you walk to {i}?'],
                       [f'{e} otobüs var mı?', f'هَلْ تُوجَدُ حَافِلَةٌ إِلَى {g}؟', f'به {f} اتوبوس هست؟', f'Is there a bus to {i}?'],
                       [f'{t} nerede, biliyor musunuz?', f'هَلْ تَعْرِفُ أَيْنَ {har(a, 0)}؟', f'می‌دانید {f} کجاست؟', f'Do you know where {i} {"are" if i == "the stairs" else "is"}?']]
    if t in ICERI:
        turet['gidis'] = [q for q in turet['gidis'] if not (q[0].startswith(e) and re.search('beraber|yürüyerek|otobüs', q[0]))]; continue
    for t2, c, aa, af, ai in AD.values():
        turet['aileyer'].append([f'{t2} {kucuk(e)} gitmek istiyor.', f'{aa} {"يُ" if c == "e" else "تُ"}رِيدُ الذَّهَابَ إِلَى {g}.', f'{af} می‌خواهد به {f} برود.', f'My {ai} wants to go to {i}.'])
for t, a, f, i in SATIR['şey']:
    turet['istek'] += [[f'{t} ister misiniz?', f'هَلْ تُرِيدُ {ten(a, 1)}؟', f'{f} می‌خواهید؟', f'Would you like {i}?'],
                       [f'{t} istiyoruz.', f'نُرِيدُ {ten(a, 1)}.', f'{f} می‌خواهیم.', f'We want {i}.'],
                       [f'Bana {t[0].lower() if t[0] not in "Iİ" else {"I": "ı", "İ": "i"}[t[0]]}{t[1:]} getirir misiniz?', f'هَلْ تُحْضِرُ لِي {ten(a, 1)}؟', f'می‌شود برایم {f} بیاورید؟', f'Could you bring me {i}?'],
                       [f'{t} bulamadım.', f'لَمْ أَجِدْ {ten(a, 1)}.', f'{f} پیدا نکردم.', f"I couldn't find {i}."]]
    k = t[0].replace('İ', 'i').replace('I', 'ı').lower() + t[1:]
    if t in YENIR:
        turet['kilo'] += [[f'Bir kilo {k} istiyorum.', f'أُرِيدُ كِيلُو {ten(a, 2)}.', f'یک کیلو {f} می‌خواهم.', f'I want a kilo of {i}.'], [f'Yarım kilo {k} istiyorum.', f'أُرِيدُ نِصْفَ كِيلُو {ten(a, 2)}.', f'نیم کیلو {f} می‌خواهم.', f'I want half a kilo of {i}.'],
                          [f'{{n}} kilo {k} istiyorum.', f'أُرِيدُ {{n}} كِيلُو {ten(a, 2)}.', f'{{n}} کیلو {f} می‌خواهم.', f'I want {{n}} kilos of {i}.'], [f'Bir kilo {k} ne kadar?', f'بِكَمْ كِيلُو {ten(a, 2)}؟', f'یک کیلو {f} چند است؟', f'How much is a kilo of {i}?'],
                          [f'Taze {k} var mı?', f'هَلْ عِنْدَكُمْ {ten(a, 0)} {"طَازَجَةٌ" if "ة" in a else "طَازَجٌ"}؟' if '~' not in a else f'هَلْ عِنْدَكُمْ {ten(a, 0)} {"طَازَجٌ" if a.startswith("لَحْم") else "طَازَجَةٌ"}؟', f'{izafe(f)} تازه دارید؟', f'Do you have fresh {i}?']]
    if i.startswith(('a ', 'an ')) and '~' not in a and '*' in a:
        di = a.endswith('ة*'); y = re.sub(r'^an? ', '', i)
        for nt, na, nf, ne in NITELIK:
            turet['nitelik'].append([f'{nt} bir {k} istiyorum.', f'أُرِيدُ {ten(a, 1)} {na + "َةً" if di else ten(na + "*", 1)}.', f'یک {izafe(f)} {nf} می‌خواهم.', f'I want a {ne} {y}.'])
    if t in GIYIM:
        di = a.endswith('ة*'); y = re.sub(r'^an? ', '', i)
        for rt, rm, rk, rf, re_ in RENK2:
            turet['nitelik'].append([f'{rt} {k} var mı?', f'هَلْ عِنْدَكُمْ {ten(a, 0)} {rk if di else rm}؟', f'{izafe(f)} {rf} دارید؟', f'Do you have {"" if cogul(i) else "an " if re_[0] in "aeiou" else "a "}{re_} {y}?'])

for g in turet:
    y = []
    for q in turet[g]:
        assert len(q) == 4 and not re.search('[*~@|]', ''.join(q)), q
        if q[0].lower() not in var: var.add(q[0].lower()); y.append(q)
    turet[g] = y
hepsi = [q for g in turet.values() for q in g]
KAYNAK = {'ar': ['arapca-kelime', 'arapca-ders'], 'fa': ['farsca-kelime', 'farsca-ders'], 'en': ['ingilizce-kelime', 'ingilizce']}
BOL = re.compile(r'(?<!\bMr)(?<!\bMs)(?<!\bMrs)(?<!\bDr)(?<!\bSt)(?<=[.!?؟…])\s+')
def bol(tr, x): # konuşma sırası cümle cümle; sayılar ve soru işaretleri tutmazsa bölünmez
    A, B = BOL.split(tr.strip()), BOL.split(x.strip())
    if len(A) < 2: return [(tr, x)]
    if len(A) == len(B) and all(('?' in p) == bool(re.search('[?؟]', q)) for p, q in zip(A, B)): return list(zip(A, B))
    return [(tr, x)]
def satir(k, r): return (r[1], r[2] if k in ('farsca-kelime', 'arapca-kelime') else r[-1]) # yabancı, Türkçe
def topla(o, out):
    if isinstance(o, dict):
        if o.get('ornek') and o.get('ornekTr'): out.append((o['ornekTr'], o['ornek']))
        for v in o.get('gunluk') or []: out.append((v[1], v[0]))
        for v in o.get('cumleler') or []:
            if isinstance(v, list) and len(v) > 1: out.append((v[-1], v[0]))
        for v in o.values(): topla(v, out)
    elif isinstance(o, list):
        for v in o: topla(v, out)
def alistirma(o, out): # boşluk doldurma ve cümle kurma: doğru cevap yerine konur
    for a in ('bosluk', 'kullanim'):
        for q in o.get(a) or []:
            if q.get('tr') and q['s'].count('___') == 1 and isinstance(q.get('d'), int): out.append((q['tr'], re.sub(r'\s+([.!?؟،,])', r'\1', q['s'].replace('___', q['c'][q['d']]))))
    for q in o.get('kur') or []:
        if q.get('tr') and q.get('parca'): out.append((q['tr'], ' '.join(q['parca'])))
    for q in o.get('pasajSoru') or []:
        if q.get('tr'): out.append((q['tr'], q['s']))
ARAP = re.compile('[\u0600-\u06ff]')
for no, (d, L) in enumerate(KAYNAK.items(), 1):
    ham, konusma, D, K = [], [], [], {}
    for k in L:
        for f in sorted(glob.glob(f'data/{k}/*-[0-9]*.json')):
            o = json.load(open(f, encoding='utf-8'))
            for g in o.get('diyaloglar') or []:
                R = [[r[0], *satir(k, r)] for r in g['satirlar']]
                D.append([re.sub('[^a-z0-9].*', '', os.path.basename(f)), g.get('baslikTr') or g['baslik'], g.get('durum', ''), R])
                for r in R: konusma += bol(r[2], r[1])
            for w in o.get('kelimeler') or []:
                if not isinstance(w, dict) or not w.get('tr') or not w.get('k'): continue
                for t in re.split('[,;/]', re.sub(r'\([^)]*\)', '', w['tr'])):
                    t = t.strip()
                    if t and len(t.split()) <= 3 and not re.search(r'[<>=:]', t + w['k']): K.setdefault(t.lower(), [t, w['k'].strip()])
            alistirma(o, konusma); topla({a: v for a, v in o.items() if a != 'diyaloglar'}, ham)
    ham = konusma + ham
    gor = {p[0].lower() for _, C in konu for p in C} | {p[0].lower() for p in hepsi}; c = []
    for tr, x in ham:
        if not (isinstance(tr, str) and isinstance(x, str)): continue
        tr, x = tr.strip(), x.strip()
        if not tr or not x or len(tr.split()) > 16 or re.search(r'[()\[\]<>_﴿﴾{}/=→*«»“”"]', tr + x) or tr.lower() in gor: continue
        if tr[-1] not in '.!?…' or ARAP.search(tr) or (d != 'en') != bool(ARAP.search(x)): continue
        gor.add(tr.lower()); c.append([tr, x])
    v = {'k': [[a, [[p[0], p[no]] for p in C]] for a, C in konu], 's': [[GRUP[g], [[p[0], p[no]] for p in L_]] for g, L_ in turet.items()], 'c': c, 'w': [w for a, w in K.items() if a not in gor]}
    y = f'data/tercuman/{d}.json'; open(y, 'w', encoding='utf-8').write(json.dumps(v, ensure_ascii=False, separators=(',', ':')))
    D.sort(key=lambda g: ['elifba', 'a0', 'a1', 'a2', 'b1', 'b2', 'c1', 'c2'].index(g[0]) if g[0] in ('a0', 'a1', 'a2', 'b1', 'b2', 'c1', 'c2') else 0)
    z = f'data/tercuman/diyalog-{d}.json'; open(z, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, separators=(',', ':')))
    print(d, 'diyalog', len(D), 'satır', sum(len(g[3]) for g in D), os.path.getsize(z) // 1024, 'KB · kelime', len(v['w']), '·', 'yolculuk', sum(len(C) for _, C in konu), 'kalıptan', len(hepsi), 'uygulamadan', len(c), os.path.getsize(y) // 1024, 'KB')
