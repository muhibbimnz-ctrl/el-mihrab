"""İzzî çalışma kitabı: 25 fasıl + genel deneme. Çalıştır: cd tools/calisma && python3 cal_izzi.py"""
import json, random, re
from ortak import *
from kokler import KOK
import sarf, mutel
from cal_bina import kseg, kalip, vf_of, root_seg, kisim_of, alt_tur, ALTLAR, YEDI, VFAD, BINAAD, KALIPLAR, kok_alan, kuran_vf, kuran_kisim, ADI, cekB, model
from cal_maksud import T, cek_tab, kur_tahlil, f_kalip_kok, f_bab_kalip, f_kisim, f_kisim_kalip, Qp, dy, sec, ilal, mkok, mm, tasrif, kur_vf_list, kuran_lem, eng, MANA, BABI, LZM

K = json.load(open('../../data/kitap/izzi.json', encoding='utf8'))
SR = json.load(open('../../data/kitap/serh/izzi.json', encoding='utf8'))['b']
def S_(r): b, p = map(int, r.split('.')); return SR[b][p]
def P_(r): b, p = map(int, r.split('.')); return K['bolumler'][b]['p'][p]
def hatirla(refs):
    kd, ist = [], []
    for r in refs: kd += S_(r).get('kd', [])[:2]; ist += S_(r).get('is', [])[:1]
    E = {"tip": "bilgi", "baslik": "Hatırla", "p": [S_(refs[0])['k'][0], 'Ayrıntılı şerh İzzî’de ilgili paragrafın altındaki **Şerh** kutusundadır.'], "kaide": kd[:6], "istisna": ist[:2]}
    tb = (S_(refs[-1]).get('tb') or [{}])[0].get('t')
    if tb: E["tablo"] = tb
    return E
STOP = set('في من على إلى عن مع أن إن ما لا لم لن أو ثم كان يكون هو هي هذا ذلك التي الذي كل بين نحو مثل غير إلا وهو وهي فإن'.split())
def kloz(refs, n, rnd):
    out = []
    for r in refs:
        toks = P_(r).split(' '); idx = [i for i, t in enumerate(toks) if len(Q.yalin(t.strip('،.؛:()«»'))) >= 4 and Q.yalin(t.strip('،.؛:()«»')) not in STOP]
        rnd.shuffle(idx)
        for i in sorted(idx[:2]):
            w = toks[i].strip('،.؛:()«»'); a = max(0, i - 6); b = min(len(toks), i + 7)
            out.append({"s": ('… ' if a else '') + ' '.join(toks[a:b]).replace(w, '___', 1) + (' …' if b < len(toks) else ''), "c": w})
    rnd.shuffle(out)
    return {"tip": "bosluk", "baslik": "İzzî metninden boşluk doldurma", "ar": True, "kay": 'İzzî, ' + ', '.join(refs[:2]), "maddeler": out[:n]}
ARA = {"tip": "ara", "baslik": "Pekiştirme", "p": ['Yeni köklerle çekim ve türetme, i‘lâl, Kur’an’dan kelimeler ve İzzî metninden boşluk doldurma.']}
UNITS = []
def unit(ad, ar, refs, grup, hedef):
    def deco(fn): UNITS.append((ad, ar, refs, grup, hedef, fn)); return fn
    return deco
def H(rows, hd, baslik, yon=None): return T(baslik, hd, [[a] + ['?' + x for x in b] for a, *b in rows], yon)

@unit('Tasrîf ve fiilin kısımları', 'التصريف وأقسام الفعل', ['0.0', '0.1', '0.2'], 'Mukaddime ve bâblar', ['Tasrîfi lügat ve ıstılah olarak tarif etmek', 'Fiili üç ayrımla sınıflamak', 'Kelimeyi «ف ع ل» ile tartmak'])
def u1(rnd):
    rows = [(f, vz) for f, vz in [('نَصَرَ', ['فَعَلَ']), ('أَكْرَمَ', ['أَفْعَلَ']), ('فَرَّحَ', ['فَعَّلَ']), ('قَاتَلَ', ['فَاعَلَ']), ('اِجْتَمَعَ', ['اِفْتَعَلَ']), ('اِسْتَخْرَجَ', ['اِسْتَفْعَلَ']), ('دَحْرَجَ', ['فَعْلَلَ']), ('تَكَلَّمَ', ['تَفَعَّلَ']), ('اِنْقَطَعَ', ['اِنْفَعَلَ']), ('جَلْبَبَ', ['فَعْلَلَ'])]]
    ws = Qp(lambda w, s, r: s[1] == 'V' and kisim_of(r) == 'Sahih', 5) + Qp(lambda w, s, r: s[1] == 'V' and kisim_of(r) not in ('Sahih', None) and len(r) == 3, 5)
    rnd.shuffle(ws)
    E = [dy(('Tasrîf lügatte “değiştirmek”tir.', True, ''), ('«قَاتَلَ» gayr-i sâlimdir; çünkü elif vardır.', False, 'Elif zâid; aslî harfler sâlim.'), ('Fiil 2 × 2 × 2 = 8 kısma ayrılır.', True, '')),
         ARA, T('Vezni yazın', ["Kelime", "Vezin"], [[a, '?' + b[0]] for a, b in rows], 'Kelimeyi «ف ع ل» ile tartın.'),
         kur_tahlil('Sâlim mi, gayr-i sâlim mi?', ws, rnd, lambda w, s, r, rnd: ([alan('Hüküm', 'Sâlim' if kisim_of(r) == 'Sahih' else 'Gayr-i sâlim', ['Sâlim', 'Gayr-i sâlim'], rnd, 2), kok_alan(r, rnd)], alt_tur(kisim_of(r), r))),
         kloz(['0.1', '0.2'], 3, rnd)]
    return E

@unit('Sülâsî mücerred bâbları', 'أبواب الثلاثي المجرد', ['0.3', '0.4', '0.5'], 'Mukaddime ve bâblar', ['Mâzî vezninden muzâri‘ ihtimallerini bulmak', 'Halk harfi şartını uygulamak', 'Fe‘ile yef‘ilü şâzlarını tanımak'])
def u2(rnd):
    it = []
    for k, b, m, l in rnd.sample([x for x in KOK if x[1] != 5], 9) + [('حسب', 5, 'sanmak', 0)]:
        sc = motor([(k, b)])[(k, b)]['sec']
        it.append((f'«{sc["mazi"]["rows"][0]["f"]}» ({m}) – muzâri‘si?', [sc['muz']['rows'][0]['f']] + [x for x in {motor([(k, bb)])[(k, bb)]['sec']['muz']['rows'][0]['f'] for bb in (1, 2, 3)} if x != sc['muz']['rows'][0]['f']][:2], 0, f'{BINAAD[b]} bâbı.'))
    for x in it: o = x[1][:]; rnd.shuffle(o); it[it.index(x)] = (x[0], o, o.index(x[1][0]), x[3])
    E = [dy(('İzzî fe‘ile yef‘ilü’yü ayrı bâb değil şâz sayar.', True, ''), ('Fe‘ule’nin muzâri‘si yef‘alü da olabilir.', False, 'Daima yef‘ulü.'), ('«يَعْكُفُونَ» iki şekilde okunmuştur.', True, ''))]
    E += [ARA, sec('Muzâri‘yi seçin', it)]
    for k in rnd.sample([x[0] for x in KOK if x[1] in (2, 4)], 2):
        s = eng(k, 'muz'); E.append(cekim(f'«{eng(k, "mazi")["rows"][0]["f"]}» ({MANA[k]}) muzâri‘', k, BABI[k], 'muz', sorted(rnd.sample(range(2, 15), 6))))
    E.append(kloz(['0.3', '0.4'], 3, rnd))
    return E

@unit('Rubâî ve dört harfli mezîd', 'الرباعي والمزيد الرباعي', ['0.6', '0.7'], 'Mukaddime ve bâblar', ['Rubâî mücerredi tasrîf etmek', 'If‘âl, tef‘îl, mufâ‘ale tasrîf-i sağîrini yapmak', 'Kur’an’da bu bâbları tanımak'])
def u3(rnd):
    return [dy(('Rubâî mücerredin tek binâsı vardır.', True, ''), ('İzzî mülhakları rubâî içinde sayar.', False, 'Sülâsî mezîde katar.'), ('«قِتَالٌ» mufâ‘ale masdarıdır.', True, '')),
            ARA, tasrif(['falele', 'ifal', 'tefil', 'mufaale'], 2, rnd), kur_tahlil('Kur’an’dan', rnd.sample(kur_vf_list([2, 3, 4], 3) + kuran_vf('R4', 3), 7), rnd, f_bab_kalip), kloz(['0.7'], 2, rnd)]

@unit('Beş ve altı harfli mezîd, rubâî mezîd', 'الخماسي والسداسي والرباعي المزيد', ['0.8', '0.9', '0.10'], 'Mukaddime ve bâblar', ['Tâlı ve hemzeli beş harflileri ayırmak', 'Altı harfli bâbları saymak', 'Rubâî mezîdi tasrîf etmek'])
def u4(rnd):
    bs = ['tefaul', 'tefaaul', 'infial', 'iftial', 'ifilal', 'istifal', 'ifilal2', 'ifivval', 'ifiial', 'ifinlal2', 'islenka', 'tefalul', 'ifinlal', 'ifillal']
    it = []
    for bk in rnd.sample(bs, 10):
        c = cekB(bk, model(bk)); o = [ADI[bk]] + rnd.sample([ADI[x] for x in bs if x != bk], 3); rnd.shuffle(o)
        it.append((f'«{c["masdar"][0]}» hangi bâbın masdarı?', o, o.index(ADI[bk]), ''))
    return [dy(('Tâlı beş harflilerin emri hemzesizdir.', True, '«تَكَسَّرْ».'), ('İzzî’ye göre sülâsî mezîd 12 bâbdır.', False, '14.'), ('«اِفْعَنْلَلَ» vezni hem sülâsî hem rubâî mezîdde bulunur.', True, '')),
            ARA, tasrif(['tefaul', 'tefaaul', 'infial', 'iftial', 'istifal'], 1, rnd), sec('Masdardan bâb', it),
            kur_tahlil('Kur’an’dan', rnd.sample(kur_vf_list([5, 6, 7, 8, 10], 2), 6), rnd, f_bab_kalip)]

@unit('Müteaddî ve lâzım', 'المتعدي واللازم', ['0.11'], 'Mukaddime ve bâblar', ['Müteaddî ve lâzımın diğer adlarını bilmek', 'Lâzımı tad‘îf, hemze ve harf-i cerle geçişli yapmak', 'Harf-i cerli meçhûlü kurmak'])
def u5(rnd):
    rows = [['ذَهَبَ (gitmek)', '?أَذْهَبَ', '?ذَهَبَ بِهِ'], ['فَرِحَ (sevinmek)', '?أَفْرَحَ|فَرَّحَ', '?فَرِحَ بِهِ'], ['نَزَلَ (inmek)', '?أَنْزَلَ|نَزَّلَ', '?نَزَلَ بِهِ'], ['خَرَجَ (çıkmak)', '?أَخْرَجَ|خَرَّجَ', '?خَرَجَ بِهِ'],
            ['دَخَلَ (girmek)', '?أَدْخَلَ', '?دَخَلَ بِهِ'], ['جَلَسَ (oturmak)', '?أَجْلَسَ', '?جَلَسَ بِهِ'], ['كَرُمَ (değerli olmak)', '?أَكْرَمَ|كَرَّمَ', '—'], ['حَزِنَ (üzülmek)', '?أَحْزَنَ|حَزَّنَ', '—']]
    it = [(f'«{w}»', ['müteaddî', 'lâzım'], d, '') for w, d in [('ضَرَبَ زَيْدًا', 0), ('حَسُنَ زَيْدٌ', 1), ('أَجْلَسَهُ', 0), ('اِنْكَسَرَ', 1), ('فَرَّحَهُ', 0), ('ذَهَبَ', 1), ('عَلَّمَهُ', 0), ('اِحْمَرَّ', 1), ('اِسْتَخْرَجَهُ', 0), ('تَبَاعَدَا', 1)]]
    return [dy(('Müteaddîye “vâki‘” ve “mücâviz” de denir.', True, ''), ('Harf-i cerle ta‘diye yalnız sülâsîde olur.', False, 'Her fiilde olur.'), ('«ذُهِبَ بِزَيْدٍ» doğru bir meçhûldür.', True, '')),
            ARA, T('Lâzımı müteaddî yapın', ["Lâzım", "Hemze / tad‘îf", "Harf-i cer ile"], rows, 'Kullanılan şekli yazın; ikisi de kullanılıyorsa biri yeter.'), sec('Müteaddî mi, lâzım mı?', it), kloz(['0.11'], 3, rnd)]

@unit('Mâzî: ma‘lûm ve meçhûl', 'الماضي المعلوم والمجهول', ['1.0', '1.1'], 'Tasrîf misalleri', ['Ma‘lûm mâzînin alâmetini uygulamak', 'Bütün bâblarda meçhûl mâzî yapmak', 'Vasl hemzesinin dammeye tâbi oluşunu göstermek'])
def u6(rnd):
    rows = []
    for bk in ['ifal', 'tefil', 'mufaale', 'tefaul', 'tefaaul', 'iftial', 'istifal', 'falele']:
        r = (kuran_lem(bk) or [model(bk)])[1 if len(kuran_lem(bk)) > 1 else 0]; c = cekB(bk, r)
        if c.get('maziM'): rows.append([c['mazi'][0][1], '?' + c['maziM'][0][1]])
    k = rnd.choice([x[0] for x in KOK if not x[3] and x[1] in (1, 3)])
    return [dy(('Ma‘lûm mâzîde vasl hemzesinin harekesi alâmete katılır.', False, 'Katılmaz.'), ('Meçhûl mâzîde sondan önceki harf her zaman kesrelidir.', True, ''), ('«تُفُوعِلَ» tefâ‘ul’ün meçhûlüdür.', True, '')),
            ARA, T('Meçhûl mâzî', ["Ma‘lûm", "Meçhûl"], rows), cekim(f'«{eng(k, "maziM")["rows"][0]["f"]}» meçhûl mâzî', k, BABI[k], 'maziM', sorted(rnd.sample(range(2, 15), 6))),
            kur_tahlil('Kur’an’dan meçhûl mâzîler', Qp(lambda w, s, r: s[1] == 'V' and 'PERF' in s[2] and 'PASS' in s[2] and sound(r), 6), rnd, f_bab_kalip)]

@unit('Muzâri‘', 'المضارع', ['1.2', '1.3', '1.4', '1.5'], 'Tasrîf misalleri', ['Muzâraat harflerini sîgalara dağıtmak', 'Sîn-sevfe ile zamanı belirlemek', 'Ma‘lûm-meçhûl muzâri‘yi alâmetinden tanımak'])
def u7(rnd):
    it = [(f'«{SIGA[si]}» sîgasında muzâraat harfi', ['أ', 'ن', 'ي', 'ت'], d, '') for si, d in [(1, 2), (4, 3), (6, 2), (7, 3), (5, 3), (13, 0), (14, 1), (3, 2), (12, 3)]]
    r2 = []
    for bk in ['ifal', 'tefil', 'mufaale', 'tefaul', 'iftial', 'istifal', 'falele', 'tefaaul']:
        r = (kuran_lem(bk) or [model(bk)])[0]; c = cekB(bk, r)
        if c.get('muzM'): r2.append([c['muz'][0][1], '?' + c['muzM'][0][1]])
    return [dy(('Cem‘-i müennes gâibenin muzâraat harfi tâdır.', False, 'Yâdır: «يَنْصُرْنَ».'), ('Mâzîsi dört harfli fiilde ma‘lûm muzâri‘nin alâmeti sondan önceki kesredir.', True, ''), ('«سَ» muzâri‘yi geçmişe çevirir.', False, 'İstikbâle tahsis eder.')),
            ARA, sec('Muzâraat harfi', it), T('Meçhûl muzâri‘', ["Ma‘lûm", "Meçhûl"], r2),
            kur_tahlil('Kur’an’dan meçhûl muzâri‘ler', Qp(lambda w, s, r: s[1] == 'V' and 'IMPF' in s[2] and 'PASS' in s[2] and sound(r), 6), rnd, f_bab_kalip), kloz(['1.4'], 2, rnd)]

@unit('Nefy, nasb ve cezm; lâmlı emir ve nehiy', 'النفي والجوازم', ['1.6', '1.7'], 'Tasrîf misalleri', ['Câzim ve nâsıbın etkisini söylemek', 'Cem‘-i müennes nûnunun neden düşmediğini açıklamak', 'Gâib emri ve nehyi çekmek'])
def u8(rnd):
    E = [dy(('Cem‘-i müennes nûnu i‘râb nûnudur.', False, 'Zamirdir.'), ('Nâsıb dammeyi fethaya çevirir.', True, ''), ('Nehiy «لَا»sı gâib için de kullanılır.', True, '')), ARA]
    for key, k in zip(['lam', 'lan', 'emrG', 'nehy'], rnd.sample([x[0] for x in KOK if x[1] in (1, 2, 3, 4)], 4)):
        s = eng(k, key); ks = [r['si'] for r in s['rows']]; E.append(cekim(f'«{eng(k, "mazi")["rows"][0]["f"]}» — {s["tr"]}', k, BABI[k], key, sorted(rnd.sample(ks, min(5, len(ks))))))
    E.append(kur_tahlil('Kur’an’dan meczûm fiiller', Qp(lambda w, s, r: s[1] == 'V' and 'MOOD:JUS' in s[2] and sound(r), 6), rnd, f_bab_kalip))
    return E

@unit('Emir ve iki tâ', 'الأمر واجتماع التاءين', ['1.8', '1.9', '1.10'], 'Tasrîf misalleri', ['Muzâri‘den hemzeli ve hemzesiz emir yapmak', 'If‘âl emrindeki hemzeyi açıklamak', 'İki tâdan birinin hazfını tanımak'])
def u9(rnd):
    rows = []
    for bk in ['ifal', 'tefil', 'mufaale', 'tefaul', 'tefaaul', 'infial', 'iftial', 'istifal', 'falele', 'tefalul']:
        r = (kuran_lem(bk) or [model(bk)])[0]; c = cekB(bk, r); rows.append([dict(c['muz'])[7], '?' + dict(c['emr'])[7]])
    rows2 = [['تَتَصَدَّى', '?تَصَدَّى'], ['تَتَلَظَّى', '?تَلَظَّى'], ['تَتَنَزَّلُ', '?تَنَزَّلُ'], ['تَتَذَكَّرُونَ', '?تَذَكَّرُونَ'], ['تَتَعَارَفُوا', '?تَعَارَفُوا']]
    return [dy(('«أَكْرِمْ»deki hemze vasl hemzesidir.', False, 'Asıl hemzenin dönüşü; kat‘.'), ('«دَحْرِجْ» emrinde hemze yoktur.', True, ''), ('İki tâdan birinin hazfı vâciptir.', False, 'Caizdir.')),
            ARA, T('Muzâri‘den emir', ["Muzâri‘ (muhâtab)", "Emir"], rows), T('İki tâ', ["Asıl", "Hazfli"], rows2),
            ilal('Adım adım: «أَكْرِمْ»', [['تُؤَكْرِمُ', 'Muzâri‘nin aslı', 'تُؤَكْرِمُ'], ['تُؤَكْرِمُ', 'Muzâraat harfi atılır, son harf cezm', '?ؤَكْرِمْ'], ['ؤَكْرِمْ', 'Terk edilmiş asıl hemze fethalı döner', '?أَكْرِمْ']]),
            kur_tahlil('Kur’an’dan emirler', Qp(lambda w, s, r: s[1] == 'V' and 'IMPV' in s[2] and vf_of(s) > 1 and sound(r), 5), rnd, f_bab_kalip)]

@unit('İfti‘âlde ibdâl', 'الإبدال في الافتعال', ['1.11', '1.12'], 'Tasrîf misalleri', ['İtbâk harflerinden sonra tâyı tıya çevirmek', 'Dâl-zâl-zâdan sonra tâyı dâle çevirmek', 'Vâv-yâ-se’yi tâya çevirip idgâm etmek'])
def u10(rnd):
    rows = [['صلح', '?اِصْطَلَحَ', '?يَصْطَلِحُ', '?مُصْطَلِحٌ'], ['ضرب', '?اِضْطَرَبَ', '?يَضْطَرِبُ', '?مُضْطَرِبٌ'], ['طرد', '?اِطَّرَدَ', '?يَطَّرِدُ', '?مُطَّرِدٌ'], ['ظلم', '?اِظَّلَمَ|اِظْطَلَمَ|اِطَّلَمَ', '?يَظَّلِمُ|يَظْطَلِمُ|يَطَّلِمُ', '?مُظَّلِمٌ|مُظْطَلِمٌ|مُطَّلِمٌ'],
            ['درأ', '?اِدَّرَأَ', '?يَدَّرِئُ', '?مُدَّرِئٌ'], ['ذكر', '?اِدَّكَرَ|اِذَّكَرَ', '?يَدَّكِرُ|يَذَّكِرُ', '?مُدَّكِرٌ|مُذَّكِرٌ'], ['زجر', '?اِزْدَجَرَ', '?يَزْدَجِرُ', '?مُزْدَجِرٌ'], ['وعد', '?اِتَّعَدَ', '?يَتَّعِدُ', '?مُتَّعِدٌ'], ['يسر', '?اِتَّسَرَ', '?يَتَّسِرُ', '?مُتَّسِرٌ'], ['صبر', '?اِصْطَبَرَ', '?يَصْطَبِرُ', '?مُصْطَبِرٌ']]
    ws = Qp(lambda w, s, r: vf_of(s) == 8 and r[:1] in 'صضطظدذزوت' and len(r) == 3, 7)
    return [dy(('«اِصْطَلَحَ»de tâ tıya dönmüştür.', True, ''), ('Fâ «ز» olunca tâ «ط» olur.', False, 'Dâl olur.'), ('«اِتَّسَرَ»de yâ tâya dönmüştür.', True, '')),
            ARA, T('İfti‘âl tasrîfi (ibdâlli)', ["Kök", "Mâzî", "Muzâri‘", "Fâil"], rows), kur_tahlil('Kur’an’dan ibdâllı ifti‘âller', ws, rnd, f_kalip_kok)]

@unit('Te’kîd nûnları', 'نونا التوكيد', ['1.13', '1.14', '1.15'], 'Tasrîf misalleri', ['İki sâkin kuralını uygulamak', 'Elifli nâkısta zamirin harekelendiğini göstermek', 'Te’kîdli emri çekmek'])
def u11(rnd):
    k1, k2 = rnd.sample([x[0] for x in KOK if x[1] in (1, 2, 3)], 2)
    rows = [['تَخْشَوْنَ', '?لَتَخْشَوُنَّ'], ['تَخْشَيْنَ (muhâtaba)', '?لَتَخْشَيِنَّ'], ['تَنْصُرُونَ', '?لَتَنْصُرُنَّ'], ['تَنْصُرِينَ', '?لَتَنْصُرِنَّ'], ['تَنْصُرَانِ', '?لَتَنْصُرَانِّ'], ['يَنْصُرْنَ', '?لَيَنْصُرْنَانِّ']]
    it = [(f'«{w}»', ['caiz', 'caiz değil'], d, a) for w, d, a in [('دَابَّةٌ', 0, 'med + müdgam'), ('اِذْهَبَانِّ', 0, ''), ('اِذْهَبَانْ', 1, 'Hafîfe tesniyeye girmez.'), ('الضَّالِّينَ', 0, ''), ('اِذْهَبْنَانْ', 1, '')]]
    return [dy(('İki sâkin ancak birincisi med, ikincisi müdgam olursa buluşabilir.', True, ''), ('«لَتُبْلَوُنَّ»de vâv düşmüştür.', False, 'Öncesi fethalı; vâv harekelenmiştir.'), ('Te’kîd nûnu mâzîye girer.', False, '')),
            ARA, cekim(f'Sakîle: «{eng(k1, "tekS")["rows"][0]["f"]}»', k1, BABI[k1], 'tekS', sorted(rnd.sample(range(2, 15), 6))), cekim(f'Te’kîdli emir: «{eng(k2, "emrT")["rows"][0]["f"]}»', k2, BABI[k2], 'emrT', [8, 9, 10, 12]),
            T('Zamir ve te’kîd nûnu', ["Fiil", "Te’kîdli"], rows), sec('İki sâkin kuralı', it), kloz(['1.13'], 2, rnd)]

@unit('İsm-i fâil ve ism-i mef‘ûl', 'اسم الفاعل والمفعول', ['2.0', '2.1'], 'Fâil, mef‘ûl ve muzâ‘af', ['Sülâsî ve mezîdden fâil-mef‘ûl türetmek', 'Lâzım fiilden harf-i cerle mef‘ûl kurmak', 'Lafzı aynı fâil-mef‘ûlleri (مُخْتَارٌ) açıklamak'])
def u12(rnd):
    rows = []
    for bk in ['ifal', 'tefil', 'mufaale', 'iftial', 'istifal', 'falele', 'tefaul']:
        r = (kuran_lem(bk) or [model(bk)])[2 if len(kuran_lem(bk)) > 2 else 0]; c = cekB(bk, r); rows.append([c['muz'][0][1], '?' + c['fail'], '?' + (c['meful'] or '—')])
    rows2 = [['bir erkek', '?مَمْرُورٌ بِهِ'], ['iki kişi', '?مَمْرُورٌ بِهِمَا'], ['erkekler', '?مَمْرُورٌ بِهِمْ'], ['bir kadın', '?مَمْرُورٌ بِهَا'], ['kadınlar', '?مَمْرُورٌ بِهِنَّ']]
    it = [(f'«{w}» – aslî vezni (fâil)', o, 0, '') for w, o in [('مُخْتَارٌ', ['مُخْتَيِرٌ', 'مُخْتَيَرٌ', 'مُخْتَوِرٌ']), ('مُضْطَرٌّ', ['مُضْطَرِرٌ', 'مُضْطَرَرٌ', 'مُضْتَرِرٌ']), ('مُعْتَدٌّ', ['مُعْتَدِدٌ', 'مُعْتَدَدٌ', 'مُعْدَدِتٌ'])]]
    for i, (s, o, d, a) in enumerate(it): oo = o[:]; rnd.shuffle(oo); it[i] = (s, oo, oo.index(o[0]), a)
    return [dy(('«قَتِيلٌ» mef‘ûl mânâsındadır.', True, ''), ('Mezîdde fâil ile mef‘ûlün farkı muzâraat harfindedir.', False, 'Sondan önceki harfte.'), ('«مَمْرُورٌ بِهِنَّ»de mef‘ûl kelimesi çoğul yapılır.', False, 'Zamir çoğul olur.')),
            ARA, T('Mezîdde fâil ve mef‘ûl', ["Muzâri‘", "Fâil", "Mef‘ûl"], rows), T('Harf-i cerli mef‘ûl («مَرَّ بِـ»)', ["Kime", "Şekil"], rows2), sec('Takdir (aslî vezin)', it),
            kur_tahlil('Kur’an’dan fâil ve mef‘ûller', Qp(lambda w, s, r: s[1] == 'N' and ('ACT_PCPL' in s[2] or 'PASS_PCPL' in s[2]) and vf_of(s) > 1 and sound(r), 6), rnd, f_bab_kalip)]

@unit('Muzâ‘af', 'المضاعف', ['2.2', '2.3', '2.4', '2.5'], 'Fâil, mef‘ûl ve muzâ‘af', ['Muzâ‘afın türlerini ve “esamm” adını bilmek', 'İdgâmın vâcip, câiz, mümteni‘ yerlerini uygulamak', 'Muzâ‘afta ibdâl ve hazf örneklerini tanımak'])
def u13(rnd):
    E = [dy(('Muzâ‘afa “esamm” da denir.', True, ''), ('«ظَلْتُمْ»de bir lâm hazfedilmiştir.', True, ''), ('«مَادٌّ»ın mef‘ûlü «مَمَدٌّ»dır.', False, '«مَمْدُودٌ».')), ARA]
    for tip, key, n in [('muzaaf_u', 'mazi', 7), ('muzaaf_i', 'muz', 6), ('muzaaf_a', 'emr', 4)]:
        k = mkok(tip, 1, rnd)[0]; c = mutel.cekM(tip, k); E.append(cek_tab(f'«{dict(c["mazi"])[1]}» ({mm(tip, k)})', c[key], n, rnd))
    rows = []
    for tip in ['muzaaf_u', 'muzaaf_i']:
        for k in mkok(tip, 2, rnd, False): c = mutel.cekM(tip, k); rows.append([dict(c['mazi'])[1], '?' + c['fail'], '?' + c['meful']])
    E += [T('Fâil ve mef‘ûl', ["Mâzî", "Fâil", "Mef‘ûl"], rows), T('Hazf ve ibdâl', ["Asıl", "Değişmiş"], [['ظَلِلْتُ', '?ظَلْتُ|ظِلْتُ'], ['مَسِسْتُ', '?مَسْتُ|مِسْتُ'], ['أَحْسَسْتُ', '?أَحَسْتُ'], ['أَمْلَلْتُ', '?أَمْلَيْتُ']]),
          kur_tahlil('Kur’an’dan muzâ‘af', Qp(lambda w, s, r: kisim_of(r) == 'Muzâ‘af' and len(r) == 3, 5), rnd, f_kisim_kalip)]
    return E

@unit('Mu‘tel ve misâl', 'المعتل والمثال', ['3.0', '3.1', '3.2', '3.3', '3.4'], 'Mu‘tel: misâl ve ecvef', ['Mu‘telin yedi nevini saymak', 'Misâl-i vâvînin vâvının düştüğü ve kaldığı yerleri ayırmak', 'Misâlin if‘âl ve ifti‘âlini yapmak'])
def u14(rnd):
    E = [dy(('İzzî’nin yedi nevi Binâ’nın yedi kısmıyla aynıdır.', False, 'Farklı tasnif.'), ('«يَهَبُ»de vâv halk harfi yüzünden düşmüştür.', False, 'Aslı kesreliydi; fetha sonradan.'), ('«يُوسِرُ»de yâ vâva dönmüştür.', True, '')), ARA]
    for tip, key, n in [('misal_w', 'muz', 6), ('misal_w', 'emr', 4), ('misal_a', 'emr', 4)]:
        k = mkok(tip, 1, rnd)[0]; c = mutel.cekM(tip, k); E.append(cek_tab(f'«{dict(c["mazi"])[1]}» ({mm(tip, k)})', c[key], n, rnd))
    E += [T('Misâlde masdar ve ifti‘âl', ["Mâzî", "«فِعْلَةٌ» masdarı", "İfti‘âl"], [['وَعَدَ', '?عِدَةٌ', '?اِتَّعَدَ'], ['وَصَلَ', '?صِلَةٌ', '?اِتَّصَلَ'], ['وَزَنَ', '?زِنَةٌ', '?اِتَّزَنَ'], ['وَهَبَ', '?هِبَةٌ', '?اِتَّهَبَ'], ['وَصَفَ', '?صِفَةٌ', '?اِتَّصَفَ']]),
          kur_tahlil('Kur’an’dan misâl', Qp(lambda w, s, r: s[1] == 'V' and kisim_of(r) == 'Misâl', 6), rnd, f_kisim_kalip), kloz(['3.1', '3.3'], 2, rnd)]
    return E

@unit('Ecvef: mâzî ve meçhûl', 'الأجوف الماضي والمجهول', ['3.5', '3.6'], 'Mu‘tel: misâl ve ecvef', ['Ecvef mâzîsinde bâb naklini açıklamak', 'Meçhûlde nakil ve kalbı ayırmak', 'İ‘lâlin türünü adlandırmak'])
def u15(rnd):
    E = [dy(('«صُنْتُ»te önce fe‘ule’ye nakil yapılır.', True, ''), ('«بِيعَ»nin i‘lâli nakil ve kalbdir.', False, 'Yalnız nakil.'), ('«يَخَافُ»un i‘lâli nakil ve kalbdir.', True, '')), ARA]
    for tip in ['ecvef_w', 'ecvef_y', 'ecvef_a']:
        k = mkok(tip, 1, rnd)[0]; c = mutel.cekM(tip, k); E.append(cek_tab(f'Mâzî: «{dict(c["mazi"])[1]}» ({mm(tip, k)})', c['mazi'], 6, rnd))
    it = [(f'«{w}»', ['nakil', 'kalb', 'nakil + kalb'], d, '') for w, d in [('صِينَ', 2), ('بِيعَ', 0), ('يَصُونُ', 0), ('يَبِيعُ', 0), ('يَخَافُ', 2), ('يَهَابُ', 2), ('قَالَ', 1), ('قِيلَ', 2)]]
    E += [sec('İ‘lâlin türü', it), ilal('Adım adım: «صُنْتُ»', [['صَوَنْتُ', 'Asıl', 'صَوَنْتُ'], ['صَوَنْتُ', 'Vâvî fe‘ale → fe‘ule’ye nakil', '?صَوُنْتُ'], ['صَوُنْتُ', 'Damme fâya nakledilir', '?صُوْنْتُ'], ['صُوْنْتُ', 'İki sâkin; ayn düşer', '?صُنْتُ']])]
    return E

@unit('Ecvef: cezm ve emir', 'الأجوف المجزوم والأمر', ['3.7'], 'Mu‘tel: misâl ve ecvef', ['Cezmde aynın düşüp kaldığı sîgaları ayırmak', 'Ecvef emrini çekmek', 'Te’kîdle aynın dönüşünü göstermek'])
def u16(rnd):
    E = [dy(('«لَمْ يَصُونَا»da ayn düşmüştür.', False, 'Sonrası harekeli; kalır.'), ('«صُونَنَّ»de ayn geri dönmüştür.', True, ''), ('«لَا تَخَفْ» nehiydir.', True, '')), ARA]
    for tip, key in [('ecvef_w', 'lam'), ('ecvef_y', 'emr'), ('ecvef_a', 'emr'), ('ecvef_w', 'emr')]:
        k = mkok(tip, 1, rnd)[0]; c = mutel.cekM(tip, k); E.append(cek_tab(f'«{dict(c["mazi"])[1]}» ({mm(tip, k)}) – {"cezm" if key == "lam" else "emir"}', c[key], 5 if key == 'lam' else 4, rnd))
    E += [T('Te’kîdli ecvef emri', ["Emir", "Te’kîdli"], [['صُنْ', '?صُونَنَّ'], ['صُونُوا', '?صُونُنَّ'], ['صُونِي', '?صُونِنَّ'], ['بِعْ', '?بِيعَنَّ'], ['خَفْ', '?خَافَنَّ']]),
          kur_tahlil('Kur’an’dan ecvef (cezm ve emir)', Qp(lambda w, s, r: s[1] == 'V' and ('IMPV' in s[2] or 'MOOD:JUS' in s[2]) and kisim_of(r) == 'Ecvef' and vf_of(s) == 1, 6), rnd, f_kisim_kalip)]
    return E

@unit('Ecvef: mezîd, fâil ve mef‘ûl', 'مزيد الأجوف وفاعله ومفعوله', ['3.8', '3.9', '3.10'], 'Mu‘tel: misâl ve ecvef', ['İ‘lâl gören dört mezîd bâbı bilmek', 'İ‘lâl görmeyen bâbları ve sebeplerini söylemek', 'Ecvef fâil ve mef‘ûlünü kurmak'])
def u17(rnd):
    rows = [['أَجَابَ', '?يُجِيبُ', '?إِجَابَةً', '?أَجِبْ'], ['أَقَامَ', '?يُقِيمُ', '?إِقَامَةً', '?أَقِمْ'], ['أَرَادَ', '?يُرِيدُ', '?إِرَادَةً', '?أَرِدْ'], ['اِسْتَقَامَ', '?يَسْتَقِيمُ', '?اِسْتِقَامَةً', '?اِسْتَقِمْ'], ['اِسْتَعَانَ', '?يَسْتَعِينُ', '?اِسْتِعَانَةً', '?اِسْتَعِنْ'], ['اِخْتَارَ', '?يَخْتَارُ', '?اِخْتِيَارًا', '?اِخْتَرْ'], ['اِنْقَادَ', '?يَنْقَادُ', '?اِنْقِيَادًا', '?اِنْقَدْ']]
    it = [(f'«{w}»', ['i‘lâl olur', 'sahih kalır'], d, a) for w, d, a in [('أَقَامَ', 0, ''), ('قَوَّمَ', 1, 'Ayn şeddeli.'), ('قَاوَمَ', 1, 'Önünde elif.'), ('اِسْتَقَامَ', 0, ''), ('تَقَوَّلَ', 1, ''), ('اِسْوَدَّ', 1, 'Renk.'), ('اِنْقَادَ', 0, ''), ('تَسَايَرَ', 1, '')]]
    rows2 = []
    for tip in ['ecvef_w', 'ecvef_y']:
        for k in mkok(tip, 3, rnd, False): c = mutel.cekM(tip, k); rows2.append([dict(c['mazi'])[1], '?' + c['fail'], '?' + c['meful']])
    return [dy(('Sülâsî mezîd ecvefte yalnız dört bâb i‘lâl edilir.', True, ''), ('«مَبِيعٌ»de Sîbeveyh’e göre ayn düşmüştür.', False, 'Mef‘ûl vâvı.'), ('«إِجَابَةٌ»da «ة» düşen elifin bedelidir.', True, '')),
            ARA, T('Mezîd ecvef', ["Mâzî", "Muzâri‘", "Masdar", "Emir"], rows), sec('İ‘lâl olur mu?', it), T('Sülâsî ecvef fâil ve mef‘ûl', ["Mâzî", "Fâil", "Mef‘ûl"], rows2),
            kur_tahlil('Kur’an’dan mezîd ecvef', Qp(lambda w, s, r: kisim_of(r) == 'Ecvef' and vf_of(s) in (4, 8, 10), 6), rnd, f_bab_kalip)]

@unit('Nâkıs: mâzî', 'الناقص الماضي', ['3.11', '3.12', '3.13'], 'Mu‘tel: nâkıs ve lefîf', ['Lâmın düştüğü ve kaldığı mâzî sîgalarını ayırmak', 'Cem‘ vâvından önceki harekeyi açıklamak', 'Maksûr ismi tanımak'])
def u18(rnd):
    E = [dy(('«فَعَلُوا» kalıbında lâm her zaman düşer.', True, ''), ('«رَضِيَتْ»te lâm düşmüştür.', False, 'Ayn kesreli; lâm kalır.'), ('«عَصًا» maksûr isimdir.', True, '')), ARA]
    for tip in ['nakis_w', 'nakis_y', 'nakis_a']:
        k = mkok(tip, 1, rnd)[0]; c = mutel.cekM(tip, k); E.append(cek_tab(f'Mâzî: «{dict(c["mazi"])[1]}» ({mm(tip, k)})', c['mazi'], 6, rnd))
    ws = Qp(lambda w, s, r: s[1] == 'V' and 'PERF' in s[2] and '3MP' in s[2] and kisim_of(r) == 'Nâkıs' and vf_of(s) == 1, 6)
    E += [kur_tahlil('Cem‘ vâvı öncesindeki hareke', ws, rnd, lambda w, s, r, rnd: ([alan('Öncesi', 'fetha' if re.search('َو', w[3]) else 'damme', ['fetha', 'damme'], rnd, 2), kok_alan(r, rnd)], '')),
          ilal('Adım adım: «رَضُوا»', [['رَضِيُوا', 'Asıl', 'رَضِيُوا'], ['رَضِيُوا', 'Yâ’nın dammesi dâda nakledilir', '?رَضُيْوا'], ['رَضُيْوا', 'Yâ ile vâv sâkin; yâ düşer', '?رَضُوا']])]
    return E

@unit('Nâkıs: muzâri‘', 'الناقص المضارع', ['3.14', '3.15', '3.16', '3.17', '3.18', '3.19'], 'Mu‘tel: nâkıs ve lefîf', ['Ref‘, nasb ve cezmde lâmın durumunu söylemek', 'Lafzı aynı sîgaları takdirle ayırmak', 'Lâmdan önceki harekeye göre tip belirlemek'])
def u19(rnd):
    E = [dy(('«يَغْزُونَ» iki sîgada ortaktır.', True, ''), ('«لَنْ يَرْضَى»de fetha zâhirdir.', False, 'Takdîrî.'), ('«يَشْتَرِي» «يَرْمِي» gibi çekilir.', True, '')), ARA]
    for tip in ['nakis_w', 'nakis_y', 'nakis_a']:
        k = mkok(tip, 1, rnd)[0]; c = mutel.cekM(tip, k); E.append(cek_tab(f'Muzâri‘: «{dict(c["muz"])[1]}» ({mm(tip, k)})', c['muz'], 6, rnd))
    rows = []
    for tip in ['nakis_w', 'nakis_y', 'nakis_a']:
        k = mkok(tip, 1, random.Random(tip))[0]; c = mutel.cekM(tip, k); rows.append([dict(c['muz'])[1], '?' + dict(c['lan'])[1], '?' + dict(c['lam'])[1], '?' + dict(c['lam'])[10]])
    it = [(f'«{w}» lafzı', ['tek sîga', 'iki sîgaya ortak'], d, a) for w, d, a in [('يَغْزُونَ', 1, 'cem‘-i müzekker / müennes'), ('تَرْمِينَ', 1, 'muhâtaba / cem‘-i müennes'), ('تَغْزِينَ', 0, 'yalnız muhâtaba'), ('تَرْضَيْنَ', 1, ''), ('يَرْمُونَ', 0, 'yalnız cem‘-i müzekker')]]
    E += [T('Nasb ve cezm', ["Merfû", "Lenli", "Lemli", "Lemli (muhâtaba)"], rows), sec('Lafız ortaklığı', it)]
    return E

@unit('Nâkıs: emir, fâil, mef‘ûl', 'أمر الناقص وفاعله ومفعوله', ['3.20', '3.21', '3.22', '3.23', '3.24'], 'Mu‘tel: nâkıs ve lefîf', ['Nâkıs emrini ve te’kîdli şeklini kurmak', 'Fâil ve mef‘ûlde و + ي kâidesini uygulamak', 'Mezîdde dördüncü harf vâvının yâya dönüşünü göstermek'])
def u20(rnd):
    E = [dy(('Te’kîdle nâkıs emrinde lâm geri döner.', True, ''), ('«مَرْمِيٌّ»nin aslı «مَرْمُويٌ»dir.', True, ''), ('«أَعْطَيْتُ»te yâ aslîdir.', False, 'Vâvdan döner (dördüncü harf).')), ARA]
    for tip in ['nakis_w', 'nakis_y', 'nakis_a']:
        k = mkok(tip, 1, rnd)[0]; c = mutel.cekM(tip, k); E.append(cek_tab(f'Emir: «{dict(c["emr"])[7]}» ({mm(tip, k)})', c['emr'], 4, rnd))
    rows = []
    for tip in ['nakis_w', 'nakis_y']:
        for k in mkok(tip, 3, rnd, False): c = mutel.cekM(tip, k); rows.append([dict(c['mazi'])[1], '?' + c['fail'], '?' + c['meful']])
    E += [T('Fâil ve mef‘ûl', ["Mâzî", "Fâil", "Mef‘ûl"], rows),
          T('Dördüncü harf kâidesi', ["Mezîd mâzî", "Mütekellim", "Muzâri‘"], [['أَعْطَى', '?أَعْطَيْتُ', '?يُعْطِي'], ['اِعْتَدَى', '?اِعْتَدَيْتُ', '?يَعْتَدِي'], ['اِدَّعَى', '?اِدَّعَيْتُ', '?يَدَّعِي'], ['أَلْقَى', '?أَلْقَيْتُ', '?يُلْقِي'], ['نَادَى', '?نَادَيْتُ', '?يُنَادِي']]),
          kur_tahlil('Kur’an’dan nâkıs fâil, mef‘ûl ve emir', Qp(lambda w, s, r: kisim_of(r) == 'Nâkıs' and ('IMPV' in s[2] or 'ACT_PCPL' in s[2]) and vf_of(s) == 1, 6), rnd, f_kisim_kalip)]
    return E

@unit('Lefîf', 'اللفيف', ['3.25', '3.26', '4.0'], 'Mu‘tel: nâkıs ve lefîf', ['Lefîf-i makrûn ve mefrûku çekmek', 'Tek harfli emre vakıf hâsı eklemek', 'Fiil yapılmayan iki neviyi bilmek'])
def u21(rnd):
    E = [dy(('Lefîf-i makrûnda ayn sahih kalır.', True, ''), ('«قِ» emri vakıfta «قِهْ» olur.', True, ''), ('«يَوْمٌ» kökünden fiil yapılır.', False, '')), ARA]
    for tip, key, n in [('lefif_m', 'mazi', 6), ('lefif_m', 'muz', 5), ('lefif_f', 'muz', 5), ('lefif_f', 'emr', 5)]:
        k = mkok(tip, 1, rnd)[0]; c = mutel.cekM(tip, k); E.append(cek_tab(f'«{dict(c["mazi"])[1]}» ({mm(tip, k)})', c[key], n, rnd))
    E.append(kur_tahlil('Kur’an’dan lefîf', Qp(lambda w, s, r: kisim_of(r) == 'Lefîf', 6), rnd, f_kisim_kalip))
    return E

@unit('Mehmûz', 'المهموز', ['4.1', '4.2'], 'Mehmûz ve isimler', ['İki hemzenin birleşmesinde ikincisini çevirmek', 'Mürekkeb mehmûzları modeline bağlamak', '«رَأَى» muzâri‘sindeki hemze hazfını bilmek'])
def u22(rnd):
    E = [dy(('Mehmûz sahih gibi çekilir.', True, ''), ('«آمَنَ»nin aslı «أَأْمَنَ»dir.', True, ''), ('«يَرَى»de hemze kıyas üzere düşmüştür.', False, 'Araplar icmâ‘ ile hazfetmiştir.')), ARA,
         T('İki hemze', ["Asıl", "Sonuç"], [['أَأْمَنَ', '?آمَنَ'], ['أُؤْمِنَ', '?أُومِنَ'], ['إِئْمَانٌ', '?إِيمَانٌ'], ['اُؤْمُلْ', '?اُومُلْ'], ['اِئْزِرْ', '?اِيزِرْ'], ['أَأْكُلُ', '?آكُلُ']])]
    for tip, key, n in [('mehmuz_f', 'muz', 5), ('mehmuz_l', 'muz', 5)]:
        k = mkok(tip, 1, rnd)[0]; c = mutel.cekM(tip, k); E.append(cek_tab(f'«{dict(c["mazi"])[1]}» ({mm(tip, k)})', c[key], n, rnd))
    it = [(f'«{w}» hangi fiil gibi çekilir?', o, 0, '') for w, o in [('جَاءَ يَجِيءُ', ['كَالَ يَكِيلُ', 'قَالَ يَقُولُ', 'رَمَى يَرْمِي']), ('سَاءَ يَسُوءُ', ['صَانَ يَصُونُ', 'بَاعَ يَبِيعُ', 'خَافَ يَخَافُ']), ('أَتَى يَأْتِي', ['رَمَى يَرْمِي', 'دَعَا يَدْعُو', 'رَضِيَ يَرْضَى']), ('أَسَا يَأْسُو', ['دَعَا يَدْعُو', 'رَمَى يَرْمِي', 'خَشِيَ يَخْشَى']), ('أَوَى يَأْوِي', ['شَوَى يَشْوِي', 'وَقَى يَقِي', 'قَالَ يَقُولُ']), ('نَأَى يَنْأَى', ['رَعَى يَرْعَى', 'رَمَى يَرْمِي', 'دَعَا يَدْعُو'])]]
    for i, (s, o, d, a) in enumerate(it): oo = o[:]; rnd.shuffle(oo); it[i] = (s, oo, oo.index(o[0]), a)
    E += [sec('Mürekkeb mehmûz', it), kur_tahlil('Kur’an’dan mehmûz', Qp(lambda w, s, r: kisim_of(r) == 'Mehmûz', 6), rnd, f_kisim_kalip)]
    return E

@unit('«رَأَى» ve «أَرَى»', 'رأى وأرى', ['4.3', '4.4', '4.5'], 'Mehmûz ve isimler', ['«رَأَى»nin muzâri‘ ve emrini çekmek', '«أَرَى»yı tasrîf etmek', 'Mehmûzü’l-fânın ifti‘âlini yapmak'])
def u23(rnd):
    muz = [(1, 'يَرَى'), (2, 'يَرَيَانِ'), (3, 'يَرَوْنَ'), (4, 'تَرَى'), (5, 'تَرَيَانِ'), (6, 'يَرَيْنَ'), (7, 'تَرَى'), (8, 'تَرَيَانِ'), (9, 'تَرَوْنَ'), (10, 'تَرَيْنَ'), (11, 'تَرَيَانِ'), (12, 'تَرَيْنَ'), (13, 'أَرَى'), (14, 'نَرَى')]
    emr = [(7, 'رَ'), (8, 'رَيَا'), (9, 'رَوْا'), (10, 'رَيْ'), (11, 'رَيَا'), (12, 'رَيْنَ')]
    rows = [['Muzâri‘', '?يُرِي'], ['Masdar', '?إِرَاءَةً|إِرَاءً'], ['Emir', '?أَرِ'], ['Nehiy', '?لَا تُرِ'], ['Fâil', '?مُرٍ'], ['Mef‘ûl', '?مُرًى']]
    E = [dy(('«رَأَى»nin emri hazf üzere «رَ»dir.', True, ''), ('«تَرَيْنَ» muhâtaba ve cem‘-i müennes için ortaktır.', True, ''), ('«أَرَى»nin masdarı «إِرْءَاءٌ»dir.', False, '«إِرَاءَةٌ».')),
         ARA, cek_tab('«رَأَى» muzâri‘', muz, 6, rnd), cek_tab('«رَأَى» emri', emr, 4, rnd), T('«أَرَى» tasrîfi', ["Kalıp", "Şekil"], rows),
         T('Mehmûzü’l-fâ ifti‘âli', ["Kök", "İfti‘âl"], [['ألو', '?اِيتَلَى'], ['أول', '?اِيتَالَ'], ['أمر', '?اِيتَمَرَ'], ['أخذ', '?اِتَّخَذَ']]),
         kur_tahlil('Kur’an’dan «ر أ ي»', Qp(lambda w, s, r: r == 'رأي' and s[1] == 'V', 6, kok_tekil=False), rnd, lambda w, s, r, rnd: ([alan('Bâb', 'İf‘âl' if vf_of(s) == 4 else 'Sülâsî mücerred', ['Sülâsî mücerred', 'İf‘âl', 'Mufâ‘ale'], rnd, 3), alan('Kalıp', kalip(s), KALIPLAR, rnd)], kalip(s).lower()))]
    return E

@unit('Zaman ve mekân isimleri', 'اسما الزمان والمكان', ['4.6', '4.7'], 'Mehmûz ve isimler', ['Kök türüne göre «مَفْعَلٌ / مَفْعِلٌ» seçmek', 'Şâz kelimeleri bilmek', 'Kesret mekânını («مَفْعَلَةٌ») isimden yapmak'])
def u24(rnd):
    rows = []
    for k in rnd.sample([x[0] for x in KOK if x[1] in (1, 2, 3, 4)], 6):
        sc = motor([(k, BABI[k])])[(k, BABI[k])]['sec']; rows.append([f'{sc["muz"]["rows"][0]["f"]} ({MANA[k]})', '?' + sc['zaman']['rows'][0]['f']])
    rows += [['يَعِدُ', '?مَوْعِدٌ'], ['يَضَعُ', '?مَوْضِعٌ'], ['يَرْعَى', '?مَرْعًى'], ['يَأْوِي', '?مَأْوًى'], ['يُقِيمُ (أَقَامَ)', '?مُقَامٌ'], ['يَقُومُ', '?مَقَامٌ']]
    return [dy(('Misâlde zaman-mekân daima kesrelidir.', True, ''), ('«مَقْبُرَةٌ» (dammeli) kıyâsîdir.', False, 'Şâz.'), ('«مَأْسَدَةٌ» aslanı çok yer demektir.', True, '')),
            ARA, T('Zaman-mekân ismi', ["Muzâri‘", "Zaman-mekân"], rows), T('Kesret mekânı', ["İsim", "«مَفْعَلَةٌ»"], [['أَسَدٌ', '?مَأْسَدَةٌ'], ['ذِئْبٌ', '?مَذْأَبَةٌ'], ['سَبُعٌ', '?مَسْبَعَةٌ'], ['بِطِّيخٌ', '?مَبْطَخَةٌ'], ['قِثَّاءٌ', '?مَقْثَأَةٌ']]),
            sec('Kıyâsî mi, şâz mı?', [(f'«{w}»', ['kıyâsî', 'şâz'], d, x) for w, d, x in [('مَسْجِدٌ', 1, 'Yef‘ulü’den; kıyâsı «مَسْجَدٌ».'), ('مَجْلِسٌ', 0, 'Yef‘ilü.'), ('مَطْلِعٌ', 1, ''), ('مَذْهَبٌ', 0, ''), ('مَشْرِقٌ', 1, ''), ('مَغْرِبٌ', 1, ''), ('مَقْعَدٌ', 0, ''), ('مَنْسِكٌ', 1, ''), ('مَوْعِدٌ', 0, 'Misâl: daima kesre.'), ('مَرْمًى', 0, 'Nâkıs: daima fetha.'), ('مَقْبُرَةٌ', 1, ''), ('مَقْبَرَةٌ', 0, '')]])]

@unit('İsm-i âlet, merre ve nev‘', 'اسم الآلة والمرة والنوع', ['4.8', '4.9'], 'Mehmûz ve isimler', ['Âlet kalıplarını ve şâzlarını bilmek', 'Mîmin harekesiyle âlet-mekân ayırmak', 'Merre ve nev‘ masdarlarını yapmak'])
def u25(rnd):
    rows = []
    for k in rnd.sample([x[0] for x in KOK if not x[3] and x[1] in (1, 2, 3, 4)], 6):
        sc = motor([(k, BABI[k])])[(k, BABI[k])]['sec']['alet']['rows']; rows.append([eng(k, 'mazi')['rows'][0]['f'] + f' ({MANA[k]})', '?' + sc[0]['f'] + '|' + sc[2]['f'] + '|' + sc[4]['f']])
    rows2 = [['جُلُوسٌ', '?جَلْسَةٌ', '?جِلْسَةٌ'], ['ضَرْبٌ', '?ضَرْبَةٌ', '?ضِرْبَةٌ'], ['مَشْيٌ', '?مَشْيَةٌ', '?مِشْيَةٌ'], ['أَكْلٌ', '?أَكْلَةٌ', '?إِكْلَةٌ'], ['قِيَامٌ', '?قَوْمَةٌ', '?قِيمَةٌ|قِوْمَةٌ']]
    return [dy(('«مِرْقَاةٌ» âlet, «مَرْقَاةٌ» mekândır.', True, ''), ('«مُنْخُلٌ» kıyâsîdir.', False, 'Şâz.'), ('«رَحْمَةٌ»nın merresi «رَحْمَةٌ وَاحِدَةٌ»dir.', True, '')),
            ARA, T('İsm-i âlet', ["Fiil", "Âlet ismi (bir kalıp yeter)"], rows), T('Merre ve nev‘', ["Masdar", "Merre", "Nev‘"], rows2),
            T('Mezîdde merre', ["Masdar", "Merre"], [['إِعْطَاءٌ', '?إِعْطَاءَةٌ'], ['اِنْطِلَاقٌ', '?اِنْطِلَاقَةٌ'], ['دَحْرَجَةٌ', '?دَحْرَجَةٌ وَاحِدَةٌ'], ['اِسْتِخْرَاجٌ', '?اِسْتِخْرَاجَةٌ']]), kloz(['4.8', '4.9'], 3, rnd)]

def deneme(rnd):
    E = [{"tip": "bilgi", "baslik": "Genel deneme", "p": ['İzzî’nin bütün fasıllarından karışık sorular. Kitaba bakmadan çözün; hedef her etkinlikte %80. Bu deneme aynı zamanda dört sarf kitabının bitiriş sınavıdır.']}]
    rows = []
    for tip in rnd.sample(list(mutel.TIP), 12):
        k = mkok(tip, 1, rnd)[0]; c = mutel.cekM(tip, k); em = dict(c['emr'])[7]
        if tip.startswith('muzaaf'): em += '|' + ('اُ' if tip == 'muzaaf_u' else 'اِ') + k[0] + 'ْ' + k[1] + {'muzaaf_u': 'ُ', 'muzaaf_i': 'ِ', 'muzaaf_a': 'َ'}[tip] + k[2] + 'ْ'
        em += {'مُرْ': '|اُومُرْ', 'خُذْ': '|اُوخُذْ', 'كُلْ': '|اُوكُلْ', 'اِسْأَلْ': '|سَلْ'}.get(dict(c['emr'])[7], '')
        rows.append([dict(c['mazi'])[1], '?' + dict(c['muz'])[1], '?' + em, '?' + c['fail']])
    E.append(T('Mu‘tel tasrîf (12)', ["Mâzî", "Muzâri‘", "Emir", "İsm-i fâil"], rows))
    E.append(tasrif(['ifal', 'tefaul', 'istifal', 'iftial', 'infial'], 1, rnd))
    ws = []
    for k in ['Ecvef', 'Nâkıs', 'Misâl', 'Lefîf', 'Muzâ‘af', 'Mehmûz', 'Sahih', 'Ecvef', 'Nâkıs', 'Mehmûz']: ws += kuran_kisim(k, 4, atla=[Q.yalin(w[3]) for w in ws])[-1:]
    E.append(kur_tahlil('Kur’an’dan kelimeler (10)', ws, rnd, f_kisim_kalip))
    E.append(dy(('«صُنْتُ»te bâb nakli vardır.', True, ''), ('«اِصْطَلَحَ»de ibdâl yoktur.', False, ''), ('«يَغْزُونَ» iki sîgaya ortaktır.', True, ''), ('Mezîd ecvefte tef‘îl i‘lâl edilir.', False, ''), ('«مَادٌّ»da vâcip idgâm vardır.', True, ''), ('«لَتُبْلَوُنَّ»de vâv düşmüştür.', False, ''), ('«رَأَى»nin muzâri‘sinde hemze düşer.', True, ''), ('Merre masdarı sülâsîde «فِعْلَةٌ»dir.', False, '«فَعْلَةٌ».')))
    return E

if __name__ == '__main__':
    UN = []
    for i, (ad, ar, refs, grup, hedef, fn) in enumerate(UNITS):
        rnd = random.Random('izzi' + str(i))
        E = [hatirla(refs)] + [e for e in fn(rnd) if e and (e.get('maddeler', 1) or e.get('satirlar') or e.get('ciftler'))]
        UN.append({"ad": ad, "ar": ar, "grup": grup, "bolum": int(refs[0].split('.')[0]), "hedef": hedef, "etkinlik": E})
    UN.append({"ad": "Genel deneme (dört kitabın bitirişi)", "ar": "اختبار عام", "grup": "Genel deneme", "hedef": ['İzzî’nin bütün fasıllarını ve sarfın tamamını karışık sorularda uygulamak'], "etkinlik": deneme(random.Random('izzi-d'))})
    A = [U['ad'] for U in UN]
    def g(*ix): return [[f'Ünite {i + 1}: {A[i]}', f'#/calisma/izzi/{i}'] for i in ix]
    OKU = ['İzzî’de ilgili paragrafları ve şerhlerini okuyun', '#/oku/izzi']; TEK = [['Bugünün tekrarı', '#/tekrar'], ['İzzî alıştırması', '#/oku/izzi/alistirma']]
    PROG = [{"ad": "Mukaddime ve bâblar", "is": [OKU] + g(0, 1, 2)}, {"ad": "Mezîd ve müteaddî", "is": [OKU] + g(3, 4)}, {"ad": "Tekrar", "is": TEK},
            {"ad": "Mâzî, muzâri‘", "is": [OKU] + g(5, 6)}, {"ad": "Cezm, emir", "is": [OKU] + g(7, 8)}, {"ad": "İbdâl ve te’kîd", "is": [OKU] + g(9, 10)}, {"ad": "Tekrar", "is": TEK + [['Yanlışlarım', '#/yanlislar']]},
            {"ad": "Fâil, mef‘ûl, muzâ‘af", "is": [OKU] + g(11, 12)}, {"ad": "Misâl", "is": [OKU] + g(13)}, {"ad": "Ecvef", "is": [OKU] + g(14, 15, 16)}, {"ad": "Tekrar", "is": TEK},
            {"ad": "Nâkıs", "is": [OKU] + g(17, 18, 19)}, {"ad": "Lefîf ve mehmûz", "is": [OKU] + g(20, 21, 22)}, {"ad": "İsimler", "is": [OKU] + g(23, 24)}, {"ad": "Tekrar", "is": TEK + [['Zayıf konularım', '#/rapor']]},
            {"ad": "Genel deneme", "is": g(len(UN) - 1)}, {"ad": "Bitiriş", "is": [['İzzî alıştırması: %80 üstü', '#/oku/izzi/alistirma'], ['Dört kitabın çalışma kitaplarındaki zayıf ünitelere dönün', '#/calisma/emsile']]}]
    yaz('izzi', {"id": "izzi", "baslik": "İzzî Çalışma Kitabı",
      "giris": "İzzî’nin fasılları 25 üniteye bölündü; sonda dört sarf kitabının bitiriş denemesi var. Her ünitede şerhten hatırlatma ve doğru-yanlış, ardından geniş Pekiştirme: mu‘tel ve mezîd çekim tabloları, i‘lâl türü ve adım adım i‘lâl, Kur’an’dan kelimeler ve İzzî metninden boşluk doldurma. Arapça cevaplarda hareke şart değildir.",
      "uniteler": UN, "program": PROG})
