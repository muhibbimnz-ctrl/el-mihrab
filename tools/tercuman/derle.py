"""Tercüman'ın cümle verisi: kalip.txt (elle yazılan yolculuk cümleleri) + uygulamadaki kelime ve derslerin Türkçesi hazır kısa cümleleri.
Çıktı: tools/tercuman/.ara/{ar,fa,en}.json (ara dosya, depoya girmez; yayın dosyalarını arsiv.mjs kurar)  k: konu konu yolculuk cümleleri, s: kalıptan türetilenler, c: ders ve diyalog cümleleri, w: tek kelimeler; diyalog-*.json: diyalogların tamamı
Âyet, hadis ve kaynaklı metin alınmaz (parantezli cümleler atlanır). Hepsi birden: bash tools/tercuman/hepsi.sh /yol/tatoeba-challenge"""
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
os.makedirs('tools/tercuman/.ara', exist_ok=True)
sinif = ''
GRUP = {'yer': 'Yer sorma ve gitme', 'şey': 'İsteme ve satın alma', 'fiil': 'Yapmak istediğim işler', 'aile': 'Ailem ve arkadaşım', 'vücut': 'Neresi ağrıyor?', 'meslek': 'Meslekler', 'ülke': 'Nereliyim?', 'gün': 'Günler', 'renk': 'Renkler', 'sıfat': 'Nasıl bir şey?', 'gidis': 'Birlikte gitme', 'istek': 'Siz ve biz: isteme', 'kilo': 'Kiloyla alma', 'nitelik': 'Büyük, küçük, renkli', 'siz': 'Siz ve biz: ne yapalım', 'zaman': 'Ne zaman yapacağım', 'aileis': 'Ailem ne yapmak istiyor?', 'aileyer': 'Ailem nereye gitmek istiyor?', 'cekim': 'Yaptım, yapıyorum, yapacağım', 'ailecekim': 'Ailem ne yaptı, ne yapıyor?', 'aileistek': 'Ailem ne istiyor?', 'bu': 'Bu eşya nasıl?', 'almak': 'Ne alacağım', 'gunluk': 'Haydi, unuttum, seviyorum', 'esya2': 'Bende var, başka, nerede satılır', 'yemek2': 'Biraz, sade, alerjim var', 'yer2': 'Nereden, nerede, hangi tarafta', 'ailezaman': 'Ailem dün ve yarın'}
turet = {g: [] for g in GRUP}
def buyuk(t): return ('İ' if t[0] == 'i' else t[0].upper()) + t[1:]
def soru(t): # mı/mi/mu/mü
    v = [c for c in t.lower().replace('â', 'a').replace('î', 'i').replace('û', 'u') if c in 'aıoueiöü'][-1]
    return {'a': 'mı', 'ı': 'mı', 'e': 'mi', 'i': 'mi', 'o': 'mu', 'u': 'mu', 'ö': 'mü', 'ü': 'mü'}[v]
def siz(t): m = soru(t); return m + 's' + m[1] + 'n' + m[1] + 'z'
def cogul(i): return i.endswith('s') and not i.startswith(('a ', 'an '))
def ic(t): return t if re.match("SIM|Antep|Kur'ân", t) else {'I': 'ı', 'İ': 'i'}.get(t[0], t[0].lower()) + t[1:] # cümle içinde küçük harf
def the(i): return 'the ' + re.sub(r'^(a|an) ', '', i)
KAPALI = set('Eczane Çarşı Market Lokanta Banka Postane Müze Fırın Kütüphane Kitapçı Çamaşırhane Kasap Manav Kuyumcu Kafeterya Cami Pastane Ayakkabıcı Berber Terzi Havuz Klinik Laboratuvar'.split()) | {'Döviz bürosu', 'Hurma pazarı', 'Alışveriş merkezi', 'Bilet gişesi', 'Yemek salonu', 'Hayvanat bahçesi', 'Türk Konsolosluğu', 'Kayıp eşya bürosu', 'Abdesthane', 'Spor salonu', 'Diş kliniği', 'Araba kiralama ofisi', 'Turizm ofisi'}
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
        be = 'are' if i in ('the stairs',) else 'is'; di = 'ة*' in a or 'ةُ ' in a or t in ('Arafat', 'Müzdelife', 'Mina', 'Cemerat')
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
        ek = soru(t)[1]; tum = {'öğretmen': 'Öğretmenim', 'işçi': 'İşçiyim', 'çiftçi': 'Çiftçiyim', 'aşçı': 'Aşçıyım', 'terzi': 'Terziyim', 'gazeteci': 'Gazeteciyim', 'araştırmacı': 'Araştırmacıyım', 'eczacı': 'Eczacıyım', 'öğrenci': 'Öğrenciyim', 'tamirci': 'Tamirciyim', 'elektrikçi': 'Elektrikçiyim', 'muhasebeci': 'Muhasebeciyim', 'kasap': 'Kasabım'}.get(t, buyuk(t) + ek + 'm')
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
OLUMSUZ = {'hasta.', 'burada.', 'otelde.', 'hastanede.', "Türkiye'de.", 'yorgun.', 'aç.', 'evde.', 'camide.', 'çarşıda.', 'yolda.', 'oruçlu.'}
# ---- Kalıpların çaprazlanması: öteki şahıslar, zaman, aile, nitelik ----
YENIR = set('Et Tavuk Balık Pilav Hurma Peynir Portakal Elma Muz Üzüm Domates Salatalık Zeytin Kavun Karpuz Limon Nar İncir Çilek Patates Soğan Sarımsak Biber Havuç Patlıcan Fasulye Nohut Mercimek Makarna Un Tereyağı Fındık Ceviz Badem Bal Baharat Bisküvi Kıyma Zencefil Nane Tarçın Lahana Marul Kabak Kayısı Şeftali Kiraz Armut Mandalina Mango Ananas Mısır Mantar Ispanak Turp Avokado'.split()) | {'Kuzu eti', 'Dana eti', 'Kuru üzüm', 'Antep fıstığı'}
GIYIM = {'Ayakkabı', 'Gömlek', 'Elbise', 'Başörtüsü', 'Çanta', 'Terlik', 'Seccade', 'Pantolon', 'Ceket', 'Mont', 'Çorap', 'Kemer', 'Takke', 'Şapka', 'Ferace', 'Cüzdan', 'Şemsiye', 'Kalem', 'Defter', 'Battaniye', 'Havlu', 'Tesbih', 'Halı', 'Perde', 'Çarşaf', 'Eldiven', 'Atkı', 'Pijama', 'Etek', 'Kazak'}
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
    return e if re.match("(Harem|Kâbe|Arafat|Mina|Müzdelife|Kuba|Uhud|Hira|Cennet|Türk|Cemerat|Safa|Merve|Nur|Sevr|Kıbleteyn)", e) else {'I': 'ı', 'İ': 'i'}.get(e[0], e[0].lower()) + e[1:]
ICERI = {'Merdiven', 'Kapı', 'Çıkış', 'Giriş', 'Asansör', 'Resepsiyon', 'Tuvalet', 'Pasaport kontrolü', 'Gümrük'}
def sahis(a, h): # muzâri mansûb: ben → o/sen (ي ت) / biz (ن); ilk kelimenin ilk harfi değişir
    if a[0] == 'آ': return h + '\u064eأْ' + a[1:]
    assert a[0] == 'أ' and a[1] in '\u064e\u064f', a
    return h + a[1:]
def fsahis(f, e): assert f.endswith('م'), f; return f[:-1] + e # بروم → برود / برویم / بروید
AD = {t: (t, c, a, f, i[3:]) for t, c, a, f, i in SATIR['aile']}
BENIM = ('ailemi', 'üstümü', 'bavulumu', 'biletimi', 'ellerimi', 'dişlerimi') # "benim" anlamı taşıyanlar başka şahsa çevrilmez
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
        turet['aileyer'] += [[f'{t2} {kucuk(e)} gidiyor.', f'{aa} {"ذَاهِبٌ" if c == "e" else "ذَاهِبَةٌ"} إِلَى {g}.', f'{af} دارد به {f} می‌رود.', f'My {ai} is going to {i}.'], [f'{t2} {kucuk(e)} gitti.', f'{aa} {"ذَهَبَ" if c == "e" else "ذَهَبَتْ"} إِلَى {g}.', f'{af} به {f} رفت.', f'My {ai} went to {i}.']]
        turet['aileyer'].append([f'{t2} {kucuk(e)} gitmek istiyor.', f'{aa} {"يُ" if c == "e" else "تُ"}رِيدُ الذَّهَابَ إِلَى {g}.', f'{af} می‌خواهد به {f} برود.', f'My {ai} wants to go to {i}.'])
for t, a, f, i in SATIR['şey']:
    turet['istek'] += [[f'{t} ister misiniz?', f'هَلْ تُرِيدُ {ten(a, 1)}؟', f'{f} می‌خواهید؟', f'Would you like {i}?'],
                       [f'{t} istiyoruz.', f'نُرِيدُ {ten(a, 1)}.', f'{f} می‌خواهیم.', f'We want {i}.'],
                       [f'Bana {ic(t)} getirir misiniz?', f'هَلْ تُحْضِرُ لِي {ten(a, 1)}؟', f'می‌شود برایم {f} بیاورید؟', f'Could you bring me {i}?'],
                       [f'{t} bulamadım.', f'لَمْ أَجِدْ {ten(a, 1)}.', f'{f} پیدا نکردم.', f"I couldn't find {i}."]]
    k = ic(t)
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

# ---- Zaman çekimleri ----
UNLU = 'aeıioöuü'
def dar(k): # son ünlüye göre ı i u ü
    v = [c for c in k.lower().replace('â', 'a') if c in UNLU]; return {'a': 'ı', 'ı': 'ı', 'e': 'i', 'i': 'i', 'o': 'u', 'u': 'u', 'ö': 'ü', 'ü': 'ü'}[v[-1]] if v else 'i'
def gen(k): return 'a' if dar(k) in 'ıu' else 'e'
def kokler_(me): # "yemek yemem" → fiil kökü
    assert me.endswith(('mem', 'mam')), me; k = me[:-3]; b, _, f = k.rpartition(' '); return (b + ' ' if b else ''), f
YUM = {'git': 'gid', 'et': 'ed'} # ünlü önünde yumuşayan kökler
def simdi(me):
    b, f = kokler_(me); f = YUM.get(f, f)
    if f[-1] in UNLU: f = f[:-1]
    return b + f + dar(f) + 'yor'
def gelecek(me):
    b, f = kokler_(me); f0 = f; f = YUM.get(f, f)
    if f == 'ye': return b + 'yiyecek'
    return b + f + ('y' if f[-1] in UNLU else '') + gen(f) + 'c' + gen(f) + 'k'
def gecmis(me):
    b, f = kokler_(me); return b + f + ('t' if f[-1] in 'fstkçşhp' else 'd') + dar(f)
def olumsuz(me): b, f = kokler_(me); return b + f, gen(f)
def ref(a): # muzâri mansûb → merfû (ilk kelime)
    f, _, k = a.partition(' ')
    if re.search('\u0650\u0651?ي\u064e$|\u064fو\u064e$', f): f = f[:-1] # يَدْعُو, يَمْشِي: ref hâlinde hareke düşer
    else: f = re.sub('\u064e(\u0651?)$', '\u064f\\1', f)
    return f + (' ' + k if k else '')
FMAZI = {'بروم': 'رفتم', 'بخورم': 'خوردم', 'بنشینم': 'نشستم', 'کنم': 'کردم', 'بخوابم': 'خوابیدم', 'بمانم': 'ماندم', 'برگردم': 'برگشتم', 'شوم': 'شدم', 'بخوانم': 'خواندم', 'بگیرم': 'گرفتم', 'بزنم': 'زدم', 'بخرم': 'خریدم', 'ببندم': 'بستم', 'بپرسم': 'پرسیدم', 'دهم': 'دادم', 'بدهم': 'دادم', 'بشویم': 'شستم', 'بنویسم': 'نوشتم', 'بفرستم': 'فرستادم', 'بدوم': 'دویدم', 'ببرم': 'بردم', 'بگردم': 'گشتم', 'ببینم': 'دیدم'}
def fbol(f): a, _, z = f.rpartition(' '); return (a + ' ' if a else ''), z
def fsimdi(f, e, olm=False): # e: م / د / یم / ید
    a, z = fbol(f); on = 'نمی\u200c' if olm else 'می\u200c'
    z = 'بر' + on + 'گردم' if z == 'برگردم' else on + (z[1:] if z[0] == 'ب' else z)
    return a + z[:-1] + e
def fmazi(f, e, olm=False): # e: م / '' / یم / ید
    a, z = fbol(f); z = FMAZI[z]; z = ('برن' + z[2:] if z == 'برگشتم' else 'ن' + z) if olm else z
    return a + z[:-1] + e
IPAST = {'eat': 'ate', 'drink': 'drank', 'sit': 'sat', 'sleep': 'slept', 'go': 'went', 'read': 'read', 'make': 'made', 'withdraw': 'withdrew', 'buy': 'bought', 'take': 'took', 'get': 'got', 'speak': 'spoke', 'see': 'saw', 'pay': 'paid', 'enter': 'entered', 'study': 'studied', 'stay': 'stayed', 'pray': 'prayed', 'have': 'had', 'write': 'wrote', 'send': 'sent', 'run': 'ran', 'swim': 'swam', 'give': 'gave', 'travel': 'travelled', 'carry': 'carried', 'break': 'broke'}
IING = {'sit': 'sitting', 'get': 'getting', 'stop': 'stopping', 'run': 'running', 'swim': 'swimming', 'travel': 'travelling'}
def ipast(i): f, _, k = i.partition(' '); return (IPAST.get(f) or (f + 'd' if f.endswith('e') else f + 'led' if f == 'cancel' else f + 'ed')) + (' ' + k if k else '')
def iing(i): f, _, k = i.partition(' '); return (IING.get(f) or (f if f == 'see' else f[:-1] if f.endswith('e') else f + 'l' if f == 'cancel' else f) + 'ing') + (' ' + k if k else '')
def bitis(w, s): return re.sub('\u062a[\u0650\u0652]$', '\u062a' + ('\u0650' if s[0] == 'ا' else '\u0652'), w) # شَرِبَتْ أُمِّي / شَرِبَتِ ابْنَتِي
MAZI = {}
for q in open('tools/tercuman/mazi.txt', encoding='utf-8'):
    if q.strip() and q[0] != '#': q = [x.strip() for x in q.split('|')]; MAZI[q[0]] = q[1:]
for m, eb, me, a, f, i in SATIR['fiil']:
    m = m.rstrip('*'); b1, b3, bk = MAZI[m]; T = turet['cekim']; S_, G_, P_ = simdi(me), gelecek(me), gecmis(me); O_, og = olumsuz(me); od = dar(O_ + 'm' + og)
    r_ = ref(a); gm = G_[:-1] + 'ğ' + dar(G_) + 'm'; olmz = O_ + 'm' + dar(O_) + 'yor'
    w1, _, rest = b1.partition(' '); assert w1.endswith('\u062a\u064f'), b1
    T += [[buyuk(f'{S_}um.'), f'{r_}.', f'{fsimdi(f, "م")}.', f'I am {iing(i)}.'],
          [buyuk(f'{gm}.'), f'سَ{r_}.' if r_[0] == 'أ' else f'سَآ{r_[1:]}.', f'{fsimdi(f, "م")}.', f'I will {i}.'],
          [buyuk(f'{P_}m.'), f'{b1}.', f'{fmazi(f, "م")}.', f'I {ipast(i)}.'],
          [buyuk(f'{O_}m{og}d{od}m.'), f'مَا {b1}.', f'{fmazi(f, "م", True)}.', f"I didn't {i}."],
          [buyuk(f'{olmz}um.'), f'لَا {r_}.', f'{fsimdi(f, "م", True)}.', f'I am not {iing(i)}.'],
          [buyuk(f'{O_}m{og}y{og}c{og}ğ{od}m.'), f'لَنْ {a}.', f'{fsimdi(f, "م", True)}.', f"I won't {i}."]]
    if m.startswith(BENIM): continue
    siz_ = ref(sahis(a, 'ت')); biz_ = ref(sahis(a, 'ن')); k2 = (' ' + rest if rest else '')
    T += [[buyuk(f'{S_} musunuz?'), f'هَلْ {siz_}؟', f'{fsimdi(f, "ید")}؟', f'Are you {iing(i)}?'],
          [buyuk(f'{P_}n{dar(P_)}z m{dar(P_)}?'), f'هَلْ {w1[:-1]}\u064e{k2}؟', f'{fmazi(f, "ید")}؟', f'Did you {i}?'],
          [buyuk(f'{G_} misiniz?' if gen(G_) == 'e' else f'{G_} mısınız?'), f'هَلْ سَ{siz_}؟', f'{fsimdi(f, "ید")}؟', f'Will you {i}?'],
          [buyuk(f'{S_}uz.'), f'{biz_}.', f'{fsimdi(f, "یم")}.', f'We are {iing(i)}.'],
          [buyuk(f'{P_}k.'), f'{w1[:-2]}نَا{k2}.', f'{fmazi(f, "یم")}.', f'We {ipast(i)}.'],
          [buyuk(f'{G_[:-1]}ğ{dar(G_)}z.'), f'سَ{biz_}.', f'{fsimdi(f, "یم")}.', f'We will {i}.'],
          [buyuk(f'{O_}m{og}d{od}k.'), f'مَا {w1[:-2]}نَا{k2}.', f'{fmazi(f, "یم", True)}.', f"We didn't {i}."]]
    for t, c, aa, af, ai in AD.values():
        h = 'ي' if c == 'e' else 'ت'; o3 = b3 if c == 'e' else bk; m3 = ref(sahis(a, h))
        turet['ailecekim'] += [[f'{t} {S_}.', f'{aa} {m3}.', f'{af} {fsimdi(f, "د")}.', f'My {ai} is {iing(i)}.'],
                               [f'{t} {G_}.', f'{aa} سَ{m3}.', f'{af} {fsimdi(f, "د")}.', f'My {ai} will {i}.'],
                               [f'{t} {P_}.', f'{aa} {o3}.', f'{af} {fmazi(f, "")}.', f'My {ai} {ipast(i)}.'],
                               [f'{t} {O_}m{og}d{od}.', f'{aa} مَا {o3}.', f'{af} {fmazi(f, "", True)}.', f"My {ai} didn't {i}."],
                               [f'{t} {P_} m{dar(P_)}?', f'هَلْ {bitis(o3.split(" ")[0], aa)} {aa}{" " + o3.split(" ", 1)[1] if " " in o3 else ""}؟', f'{af} {fmazi(f, "")}؟', f'Did my {ai} {i}?']]
# ---- Eşya: aile, almak, "bu ..." ----
NASIL = [('pahalı', 'غَالٍ', 'غَالِيَةٌ', 'گران', 'expensive'), ('ucuz', 'رَخِيصٌ', 'رَخِيصَةٌ', 'ارزان', 'cheap'), ('güzel', 'جَمِيلٌ', 'جَمِيلَةٌ', 'قشنگ', 'nice'), ('küçük', 'صَغِيرٌ', 'صَغِيرَةٌ', 'کوچک', 'small'), ('büyük', 'كَبِيرٌ', 'كَبِيرَةٌ', 'بزرگ', 'big'), ('eski', 'قَدِيمٌ', 'قَدِيمَةٌ', 'کهنه', 'old'), ('kirli', 'مُتَّسِخٌ', 'مُتَّسِخَةٌ', 'کثیف', 'dirty'), ('kaliteli', 'مُمْتَازٌ', 'مُمْتَازَةٌ', 'باکیفیت', 'good quality')]
TAT = [NASIL[0], NASIL[1], ('taze', 'طَازَجٌ', 'طَازَجَةٌ', 'تازه', 'fresh'), ('lezzetli', 'لَذِيذٌ', 'لَذِيذَةٌ', 'خوشمزه', 'delicious')]
for t, a, f, i in SATIR['şey']:
    k = ic(t)
    turet['almak'] += [[buyuk(f'{k} almak istiyorum.'), f'أُرِيدُ أَنْ أَشْتَرِيَ {ten(a, 1)}.', f'می‌خواهم {f} بخرم.', f'I want to buy {i}.'], [buyuk(f'{k} almam lazım.'), f'يَجِبُ أَنْ أَشْتَرِيَ {ten(a, 1)}.', f'باید {f} بخرم.', f'I have to buy {i}.'],
                       [buyuk(f'{k} alacağım.'), f'سَأَشْتَرِي {ten(a, 1)}.', f'{f} می‌خرم.', f'I will buy {i}.'], [buyuk(f'{k} aldınız mı?'), f'هَلِ اشْتَرَيْتَ {ten(a, 1)}؟', f'{f} خریدید؟', f'Did you buy {i}?'], [buyuk(f'{k} almadım.'), f'مَا اشْتَرَيْتُ {ten(a, 1)}.', f'{f} نخریدم.', f"I didn't buy {i}."]]
    KIM = [x for x in AD.values() if x[1] == 'k' or t not in ('Etek', 'Küpe')]
    for t2, c, aa, af, ai in KIM:
        y = 'يُ' if c == 'e' else 'تُ'
        turet['aileistek'] += [[f'{t2} {k} istiyor.', f'{aa} {y}رِيدُ {ten(a, 1)}.', f'{af} {f} می‌خواهد.', f'My {ai} wants {i}.'], [f'{t2} için {k} istiyorum.', f'أُرِيدُ {ten(a, 1)} لِ{aa}.', f'برای {af} {f} می‌خواهم.', f'I want {i} for my {ai}.']]
    for t2, c, aa, af, ai in KIM:
        y, sh = ('يُ', 'اشْتَرَى') if c == 'e' else ('تُ', 'اشْتَرَتْ')
        turet['aileistek'] += [[f'{t2} {k} istemiyor.', f'{aa} لَا {y}رِيدُ {ten(a, 1)}.', f'{af} {f} نمی‌خواهد.', f"My {ai} doesn't want {i}."], [f'{t2} {k} arıyor.', f'{aa} {"يَ" if c == "e" else "تَ"}بْحَثُ عَنْ {ten(a, 2)}.', f'{af} دنبال {f} می‌گردد.', f'My {ai} is looking for {i}.'],
                               [f'{t2} {k} aldı.', f'{aa} {sh} {ten(a, 1)}.', f'{af} {f} خرید.', f'My {ai} bought {i}.'], [f'{t2} için {k} aldım.', f'اِشْتَرَيْتُ {ten(a, 1)} لِ{aa}.', f'برای {af} {f} خریدم.', f'I bought {i} for my {ai}.']]
    if '~' in a or '*' not in a: continue
    di = a.endswith('ة*') or t in ('Çiçek', 'Terlik'); cok = cogul(i); y = re.sub(r'^an? ', '', i); bu = ('هٰذِهِ ' if di else 'هٰذَا ') + belirli(a)
    turet['bu'].append([f'Bu {k} ne kadar?', f'بِكَمْ {bu[:-1] + chr(0x64f)}؟', f'این {f} چند است؟', f'How much {"are these" if cok else "is this"} {y}?'])
    for n1, nm, nk, nf, ne in (NASIL if t in GIYIM or i.startswith(('a ', 'an ')) else TAT if t in YENIR else NASIL[:3]):
        turet['bu'].append([f'Bu {k} çok {n1}.', f'{bu} {nk if di else nm} جِدًّا.', f'این {f} خیلی {nf} است.', f'{"These" if cok else "This"} {y} {"are" if cok else "is"} very {ne}.'])

# ---- Konuşmada sık geçen kalıplar ----
def eki(t, e): return "'" if "'" in e else '' # özel ad kesmesi
def hal(t, e, ek): # yönelme hâlinden bulunma/ayrılma: Otele → Otelden, Uhud Dağı'na → Uhud Dağı'ndan
    s = 'a' if e[-1] == 'a' else 'e'; ke = eki(t, e)
    if e in (t + 'n' + s, t + "'n" + s): return t + ke + 'nd' + s + ek
    return t + ke + ('t' if t[-1] in 'fstkçşhp' else 'd') + s + ek
SEVILEN = {'yürümek', 'yüzmek', 'koşmak', 'kitap okumak', "Kur'an okumak", "Kur'an dinlemek", 'çay içmek', 'kahve içmek', 'seyahat etmek', 'yemek pişirmek', 'alışveriş yapmak', 'fotoğraf çekmek', 'cemaatle namaz kılmak', 'televizyon izlemek', 'çalışmak', 'Arapça öğrenmek', 'Farsça öğrenmek', 'İngilizce öğrenmek'}
for m, eb, me, a, f, i in SATIR['fiil']:
    yildiz = m.endswith('*'); m = m.rstrip('*'); T = turet['gunluk']; b1, b3, bk = MAZI[m]; r_ = ref(a); G_, P_ = gelecek(me), gecmis(me); O_, og = olumsuz(me); yi = f'{O_}m{og}y{dar(og)}'
    gm = G_[:-1] + 'ğ' + dar(G_) + 'm'; sr = f'سَ{r_}' if r_[0] == 'أ' else f'سَآ{r_[1:]}'
    T += [[buyuk(f'{m} zorundayım.'), f'عَلَيَّ أَنْ {a}.', f'مجبورم {f}.', f'I must {i}.'], [buyuk(f'{yi} unuttum.'), f'نَسِيتُ أَنْ {a}.', f'یادم رفت {f}.', f'I forgot to {i}.'],
          [f'Dün {P_}m.', f'{b1} أَمْسِ.', f'دیروز {fmazi(f, "م")}.', f'I {ipast(i)} yesterday.'], [f'Yarın {gm}.', f'{sr} غَدًا.', f'فردا {fsimdi(f, "م")}.', f'I will {i} tomorrow.']]
    if m in SEVILEN: T.append([buyuk(f'{yi} seviyorum.'), f'أُحِبُّ أَنْ {a}.', f'دوست دارم {f}.', f'I like to {i}.'])
    if m.startswith(BENIM): continue
    bz = ref(sahis(a, 'ن')); sz = ref(sahis(a, 'ت')); w1, _, rest = b1.partition(' '); k2 = ' ' + rest if rest else ''; kb, kf = kokler_(me); kf = YUM.get(kf, kf); g1 = gen(kf)
    ist = kb + ('yiy' if kf == 'ye' else kf + ('y' if kf[-1] in UNLU else '')) + g1 + 'l' + dar(g1) + 'm'; G2 = G_[:-1] + 'ğ' + dar(G_) + 'z'
    T += [[f'Hadi {ist}.', f'هَيَّا {bz}.', f'بیایید {fsahis(f, "یم")}.', f"Let's {i}."], [buyuk(f'{O_}m{dar(O_)}yoruz.'), f'لَا {bz}.', f'{fsimdi(f, "یم", True)}.', f'We are not {iing(i)}.'],
          [buyuk(f'{O_}m{og}y{og}c{og}ğ{dar(og)}z.'), f'لَنْ {sahis(a, "ن")}.', f'{fsimdi(f, "یم", True)}.', f"We won't {i}."],
          [f'Ne zaman {G_}s{dar(G_)}n{dar(G_)}z?', f'مَتَى سَ{sz}؟', f'کی {fsimdi(f, "ید")}؟', f'When will you {i}?'], [f'Ne zaman {G2}?', f'مَتَى سَ{bz}؟', f'کی {fsimdi(f, "یم")}؟', f'When will we {i}?']]
    if yildiz: T.append([f'Nerede {P_}n{dar(P_)}z?', f'أَيْنَ {w1[:-1]}\u064e{k2}؟', f'کجا {fmazi(f, "ید")}؟', f'Where did you {i}?'])
    for t, c, aa, af, ai in AD.values():
        if m == 'tıraş olmak' and c == 'k': continue
        turet['ailezaman'] += [[f'{t} dün {P_}.', f'{aa} {b3 if c == "e" else bk} أَمْسِ.', f'{af} دیروز {fmazi(f, "")}.', f'My {ai} {ipast(i)} yesterday.'],
                               [f'{t} yarın {G_}.', f'{aa} سَ{ref(sahis(a, "ي" if c == "e" else "ت"))} غَدًا.', f'{af} فردا {fsimdi(f, "د")}.', f'My {ai} will {i} tomorrow.']]
YIYECEK = YENIR | set('Su Çay Kahve Süt Ekmek Çorba Salata Meyve Yumurta Tuz Şeker Yoğurt Kebap Çikolata Safran Zeytinyağı Sirke Reçel Karabiber Maydanoz Buz Pizza Kek Limonata Pirinç Bulgur Yulaf Helva Lokum Baklava Susam Kimyon Zerdeçal'.split()) | {'Yer fıstığı', 'Kuru incir', 'Maden suyu', 'Meyve suyu'}
KATKI = set('Tuz Şeker Süt Buz Soğan Sarımsak Biber Karabiber Limon Nane Tarçın Zencefil Peynir Et Domates Salatalık Havuç Maydanoz Yumurta Baharat Tereyağı Bal Zeytin Mantar Susam Kimyon'.split())
YON = {'Nohut': 'nohuda', 'Armut': 'armuda', 'Yoğurt': 'yoğurda', 'Kebap': 'kebaba', 'Havuç': 'havuca', 'Et': 'ete', 'Süt': 'süte', 'Kek': 'keke', 'Pirinç': 'pirince', 'Kitap': 'kitaba', 'Çorap': 'çoraba', 'İlaç': 'ilaca', 'Saat': 'saate', 'Misvak': 'misvaka', 'Kâğıt': 'kâğıda', 'Ağrı kesici': 'ağrı kesiciye', 'Ateş düşürücü': 'ateş düşürücüye', 'Kol saati': 'kol saatine', "Kur'ân-ı Kerîm": "Kur'ân-ı Kerîm'e", 'Top': 'topa', 'Hadis kitabı': 'hadis kitabına', 'Zeytinyağı': 'zeytinyağına', 'Tereyağı': 'tereyağına'}
def yonelme(t):
    k = ic(t); g1 = gen(k)
    if t in YON: return YON[t]
    if ' ' in k and k[-1] in 'ıiuü': return k + 'n' + g1
    return k[:-1] + 'ğ' + g1 if k[-1] == 'k' else k + ('y' if k[-1] in UNLU else '') + g1
for t, a, f, i in SATIR['şey']:
    k = ic(t); T = turet['esya2']; tek = i.startswith(('a ', 'an ')); y = re.sub(r'^an? ', '', i); yalniz = '~' not in a and '*' in a; di = a.endswith('ة*')
    T += [[f'Bende {k} var.', f'عِنْدِي {ten(a, 0)}.', f'من {f} دارم.', f'I have {i}.'], [f'Bende {k} yok.', f'لَيْسَ عِنْدِي {ten(a, 0)}.', f'من {f} ندارم.', f"I don't have {i}."],
          [buyuk(f'{k} almayı unuttum.'), f'نَسِيتُ أَنْ أَشْتَرِيَ {ten(a, 1)}.', f'یادم رفت {f} بخرم.', f'I forgot to buy {i}.'],
          [buyuk(f'{yonelme(t)} ihtiyacım var.'), f'أَنَا بِحَاجَةٍ إِلَى {ten(a, 2)}.', f'به {f} نیاز دارم.', f'I am in need of {i}.']]
    if yalniz: T.append([f'{t} nerede satılıyor?', f'أَيْنَ {"تُبَاعُ" if di or t == "Çiçek" else "يُبَاعُ"} {belirli(a)}؟', f'{f} کجا فروخته می‌شود؟', f'Where {"are" if cogul(i) else "is"} {y if cogul(i) or not tek else i} sold?'])
    if yalniz and tek: T.append([f'Başka bir {k} istiyorum.', f'أُرِيدُ {ten(a, 1)} {"أُخْرَى" if di else "آخَرَ"}.', f'یک {f} دیگر می‌خواهم.', f'I want another {y}.'])
    if t in YIYECEK and yalniz:
        bn = belirli(a)[:-1]; T = turet['yemek2']
        T.append([f'Biraz {k} istiyorum.', f'أُرِيدُ قَلِيلًا مِنَ {bn}\u0650.', f'کمی {f} می‌خواهم.', f'I want some {i}.'])
        if t not in ('Buz', 'Un', 'Tuz'): T += [[f'{t} seviyorum.', f'أُحِبُّ {bn}\u064e.', f'{f} دوست دارم.', f'I like {i}.'], [f'{t} sevmiyorum.', f'لَا أُحِبُّ {bn}\u064e.', f'{f} دوست ندارم.', f"I don't like {i}."]]
        if t not in ('Su', 'Buz', 'Tuz', 'Kek', 'Çorba', 'Salata'): T.append([buyuk(f'{yonelme(t)} alerjim var.'), f'عِنْدِي حَسَاسِيَّةٌ مِنَ {bn}\u0650.', f'به {f} حساسیت دارم.', f'I am allergic to {i}.']); T.append([buyuk(f'{yonelme(t)} alerjim yok.'), f'لَيْسَ عِنْدِي حَسَاسِيَّةٌ مِنَ {bn}\u0650.', f'به {f} حساسیت ندارم.', f'I am not allergic to {i}.'])
    if t in KATKI:
        s1 = dar(k); T = turet['yemek2']; T += [[f'{"Tereyağ" if t == "Tereyağı" else t}s{s1}z olsun.', f'بِدُونِ {ten(a, 2)} مِنْ فَضْلِكَ.', f'بدون {f} باشد.', f'Without {i}, please.'], [f'İçinde {k} var mı?', f'هَلْ فِيهِ {ten(a, 0)}؟', f'توی آن {f} هست؟', f'{"Are" if cogul(i) else "Is"} there {i} in it?']]
YANINDA = {'Merdiven', 'Kapı', 'Çıkış', 'Giriş', 'Köprü', 'Göl', 'Deniz', 'Sahil', 'Kâbe', 'Asansör', 'Resepsiyon', 'Durak', 'Otobüs durağı', 'Taksi durağı', 'Pasaport kontrolü', 'Bilet gişesi', 'Uhud Dağı', 'Dağ', 'Nur Dağı', 'Sevr Dağı', 'Safa Tepesi', 'Merve Tepesi', 'Cemerat'}
ENYAKIN = set('Otel Hastane Eczane Cami Market Lokanta Banka Fırın Müze Park Asansör Tuvalet Metro Köprü Çıkış Kütüphane Okul Çamaşırhane Kasap Kafeterya Durak Havuz Klinik Havaalanı Laboratuvar Köy'.split())
for t, e, a, f, i in SATIR['yer']:
    g = har(a, 2); T = turet['yer2']; T.append([f'{e} gitmek istiyoruz.', f'نُرِيدُ الذَّهَابَ إِلَى {g}.', f'می‌خواهیم به {f} برویم.', f'We want to go to {i}.']); min_ = 'مِنَ ' if g.startswith('ال') else 'مِنْ '; fi = 'عِنْدَ ' if t in YANINDA else 'فِي '; cog = i == 'the stairs'
    T += [[f'{hal(t, e, "n")} geliyorum.', f'أَنَا قَادِمٌ {min_}{g}.', f'از {f} می‌آیم.', f'I am coming from {i}.'], [f'{hal(t, e, "")}yım.' if e[-1] == 'a' else f'{hal(t, e, "")}yim.', f'أَنَا {fi}{g}.', f'من {"کنار" if t in YANINDA else "در"} {f} هستم.', f'I am at {i}.'],
          [f'{hal(t, e, "")} buluşalım.', f'لِنَلْتَقِ {fi}{g}.', f'{"کنار" if t in YANINDA else "در"} {f} همدیگر را ببینیم.', f"Let's meet at {i}."],
          [f'{t} hangi tarafta?', f'فِي أَيِّ اتِّجَاهٍ {har(a, 0)}؟', f'{f} کدام طرف است؟', f'Which way {"are" if cog else "is"} {i}?']]
    if t not in ICERI: T.append([f'{e} taksi ne kadar?', f'كَمْ أُجْرَةُ السَّيَّارَةِ إِلَى {g}؟', f'تاکسی تا {f} چند است؟', f'How much is a taxi to {i}?'])
    if t in ENYAKIN and (a.startswith('ال') and ' ' not in a or a == 'المُسْتَشْفَى'):
        x = re.sub('^(.[\u064b-\u0650]?)\u0651', r'\1', a[2:]); x = 'مُسْتَشْفًى' if t == 'Hastane' else 'مَقْهًى' if t == 'Kafeterya' else x if '*' not in x else ten(x, 2)
        T.append([f'En yakın {kucuk(t)} nerede?', f'أَيْنَ أَقْرَبُ {x}؟', f'نزدیک‌ترین {f} کجاست؟', f'Where is the nearest {i[4:]}?'])

for h, ae, ak, hf, hi in SATIR['hâl']: # Annem otelde mi? / Annem otelde değil.
    if h not in OLUMSUZ: continue
    for t, c, aa, af, ai in AD.values():
        x = (ae if c == 'e' else ak)[:-1]; nx = x[:-1] + ('\u064b' if x[-2] == 'ة' else '\u064bا') if x[-1] == '\u064c' else x; h0 = h[:-1]
        turet['aile'] += [[f'{t} {h0} {soru(h0)}?', f'هَلْ {aa} {x}؟', f'{af} {hf[:-1]}؟', f'Is my {ai} {hi[3:-1]}?'],
                          [f'{t} {h0} değil.', f'{aa} {"لَيْسَ" if c == "e" else "لَيْسَتْ"} {nx}.', f'{af} ' + (hf[:-1].replace('ست', '') + ' نیست.' if h0 == 'burada' else hf.replace('است.', 'نیست.')), f'My {ai} is not {hi[3:]}']]
for t, a, f, i in SATIR['şey']: # Sarı çanta istiyorum.
    if t not in GIYIM: continue
    for rt, rm, rk, rf, re_ in RENK2:
        di = a.endswith('ة*'); r = rk if di else rm; r = 'بُنِّيًّا' if r.startswith('بُنِّي') and not di else r[:-1] + ('\u064b' if r[-2] == 'ة' else '\u064bا') if r[-1] == '\u064c' else r[:-1] + '\u064e'
        turet['nitelik'].append([f'{rt} {ic(t)} istiyorum.', f'أُرِيدُ {ten(a, 1)} {r}.', f'{izafe(f)} {rf} می‌خواهم.', f'I want {"" if cogul(i) else "an " if re_[0] in "aeiou" else "a "}{re_} {re.sub("^an? ", "", i)}.'])

for g in turet:
    y = []
    for q in turet[g]:
        q[1] = re.sub('(?<=\\S )اِ', 'ا', q[1]) # vasıl hemzesi cümle içinde okunmaz
        q[1] = re.sub('هَلْ ا(?![\u064e\u064f])', 'هَلِ ا', q[1])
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
    for s_, al in (('şey', lambda p: (p[0], [ten(p[1], 0), p[2], re.sub('^an? ', '', p[3])])), ('kişi', lambda p: (p[0], [ten(p[1], 0), p[2], re.sub('^an? ', '', p[3])])), ('yer', lambda p: (p[0], [har(p[2], 0), p[3], re.sub('^the ', '', p[4])])), ('sıfat', lambda p: (p[0], [ten(p[1], 0), p[2], p[3]])), ('meslek', lambda p: (p[0], [p[1].split('~')[0] if '~' in p[1] else ten(p[1], 0), p[2], re.sub('^an? ', '', p[3])]))):
        for p in SATIR[s_]: t, u = al(p); K.setdefault(t.lower().replace('i̇', 'i') if t[0] != 'I' else ic(t), [kucuk(t) if s_ == 'yer' else ic(t), u[no - 1]])
    ham = konusma + ham
    gor = {p[0].lower() for _, C in konu for p in C} | {p[0].lower() for p in hepsi}; c = []
    for tr, x in ham:
        if not (isinstance(tr, str) and isinstance(x, str)): continue
        tr, x = tr.strip(), x.strip()
        if not tr or not x or len(tr.split()) > 16 or re.search(r'[()\[\]<>_﴿﴾{}/=→*«»“”"]', tr + x) or tr.lower() in gor: continue
        if tr[-1] not in '.!?…' or ARAP.search(tr) or (d != 'en') != bool(ARAP.search(x)): continue
        gor.add(tr.lower()); c.append([tr, x])
    v = {'k': [[a, [[p[0], p[no]] for p in C]] for a, C in konu], 's': [[GRUP[g], [[p[0], p[no]] for p in L_]] for g, L_ in turet.items()], 'c': c, 'w': [w for a, w in K.items() if a not in gor]}
    y = f'tools/tercuman/.ara/{d}.json'; open(y, 'w', encoding='utf-8').write(json.dumps(v, ensure_ascii=False, separators=(',', ':')))
    D.sort(key=lambda g: ['elifba', 'a0', 'a1', 'a2', 'b1', 'b2', 'c1', 'c2'].index(g[0]) if g[0] in ('a0', 'a1', 'a2', 'b1', 'b2', 'c1', 'c2') else 0)
    z = f'tools/tercuman/.ara/diyalog-{d}.json'; open(z, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, separators=(',', ':')))
    print(d, 'diyalog', len(D), 'satır', sum(len(g[3]) for g in D), os.path.getsize(z) // 1024, 'KB · kelime', len(v['w']), '·', 'yolculuk', sum(len(C) for _, C in konu), 'kalıptan', len(hepsi), 'uygulamadan', len(c), os.path.getsize(y) // 1024, 'KB')
