"""Binâ çalışma kitabı: her bâb ve her kısım ayrı ünite + Pekiştirme + genel deneme.
Çalıştır: cd tools/calisma && python3 serh.py bina serh_bina*.txt && python3 cal_bina.py"""
import json, random, re
from ortak import *
from kokler import KOK
import sarf

K = json.load(open('../../data/kitap/bina.json', encoding='utf8'))
SR = json.load(open('../../data/kitap/serh/bina.json', encoding='utf8'))['b']
LEM = {x[0]: x for x in json.load(open('../../data/kk/lemma.json', encoding='utf8'))}
def S(ref): b, p = map(int, ref.split('.')); return SR[b][p]
def P(ref): b, p = map(int, ref.split('.')); return K['bolumler'][b]['p'][p]
HZ = set('أإآءؤئ'); IL = set('وي')
def norm(r): return ''.join('ء' if c in HZ else c for c in r)

# ---------- bâblar ----------
MUC = [  # Binâ sırası: (ad, motor bâbı, model kök, paragraflar)
 ('Nasara', 1, 'نصر', ['0.0', '0.1', '0.2']), ('Daraba', 2, 'ضرب', ['0.3']), ('Fetaha', 3, 'فتح', ['0.4']),
 ('Alime', 4, 'علم', ['0.5']), ('Hasune (kerume)', 6, 'حسن', ['0.6']), ('Hasibe', 5, 'حسب', ['0.7'])]
MEZ = [  # (sarf anahtarı, Kur’an VF, paragraflar, ek kökler, binâ kelimesi)
 ('ifal', 4, ['1.0', '1.1'], []), ('tefil', 2, ['1.2'], []), ('mufaale', 3, ['1.3'], []),
 ('infial', 7, ['1.4', '1.5'], []), ('iftial', 8, ['1.6'], []), ('ifilal', 9, ['1.7'], ['صفر', 'خضر', 'عور']),
 ('tefaul', 5, ['1.8'], []), ('tefaaul', 6, ['1.9'], []), ('istifal', 10, ['1.10', '1.11'], []),
 ('ifiial', None, ['1.12'], ['خشن', 'غدن']), ('ifivval', None, ['1.13'], ['علط']), ('ifilal2', None, ['1.14'], ['صفر', 'دهم']),
 ('falele', 'R4', ['2.0'], ['زلزل', 'بعثر', 'زحزح', 'دمدم', 'ترجم', 'وسوس']),
 ('fevale', None, ['2.1', '2.2'], ['جرب']), ('feyale', None, ['2.3'], ['سطر']), ('favele', None, ['2.4'], ['هرل']),
 ('fayele', None, ['2.5'], []), ('celbebe', None, ['2.6'], ['شمل']), ('selka', None, ['2.7'], ['جعب']),
 ('tefalul', None, ['3.0'], ['زلزل', 'بعثر']), ('ifinlal', None, ['3.1'], ['فرقع']), ('ifillal', 'R4f', ['3.2'], ['طمأن', 'شمأز']),
 ('tecelbebe', None, ['3.3'], []), ('tefevul', None, ['3.4'], []), ('tefeyul', None, ['3.5'], []), ('tefavul', None, ['3.6'], []),
 ('teselka', None, ['3.7', '3.8'], ['جعب']), ('ifinlal2', None, ['3.9'], ['سحك']), ('islenka', None, ['3.10'], ['حرب'])]
# Medrese tertibi (bâblar cetveliyle aynı): rubâî mücerred → sülâsî mezîd → rubâî mezîd → mülhaklar
TERTIP = ['falele', 'ifal', 'tefil', 'mufaale', 'infial', 'iftial', 'ifilal', 'tefaul', 'tefaaul', 'istifal', 'ifiial', 'ifivval', 'ifilal2',
          'tefalul', 'ifinlal', 'ifillal', 'fevale', 'feyale', 'favele', 'fayele', 'celbebe', 'selka', 'tecelbebe', 'tefevul', 'tefeyul', 'tefavul', 'teselka', 'ifinlal2', 'islenka']
assert sorted(TERTIP) == sorted(x[0] for x in MEZ)
VFAD = {2: 'Tef‘îl', 3: 'Mufâ‘ale', 4: 'İf‘âl', 5: 'Tefa‘‘ul', 6: 'Tefâ‘ul', 7: 'İnfi‘âl', 8: 'İfti‘âl', 9: 'İf‘ilâl', 10: 'İstif‘âl'}
BINAAD = [None, 'Nasara', 'Daraba', 'Fetaha', 'Alime', 'Hasibe', 'Hasune (kerume)']   # motor numarasıyla
def bilgi(bk): return sarf.NAKIS[bk] if bk in sarf.NAKIS else sarf.B[bk]
def cekB(bk, kok): return sarf.cekN(bk, kok) if bk in sarf.NAKIS else sarf.cek2(bk, kok)
def model(bk): return {'selka': 'سلق', 'teselka': 'سلق', 'islenka': 'سلق'}.get(bk) or sarf.B[bk]['model']
ADI = {bk: bilgi(bk)['ad'] for bk, *_ in MEZ}
NEVI = {bk: bilgi(bk)['nevi'] for bk, *_ in MEZ}

# ---------- Kur’an ----------
def vf_of(seg):
    m = re.search(r'VF:(\d+)', seg[2]); return int(m.group(1)) if m else 1
def root_seg(seg):
    m = re.search(r'ROOT:([^|]+)', seg[2]); return m.group(1) if m else ''
def kalip(seg):
    t = seg[2]
    if seg[1] == 'V':
        k = 'Mâzî' if 'PERF' in t else 'Emir' if 'IMPV' in t else 'Muzâri‘'
        return k + (' meçhûl' if 'PASS' in t else '')
    if 'ACT_PCPL' in t: return 'İsm-i fâil'
    if 'PASS_PCPL' in t: return 'İsm-i mef‘ûl'
    if 'VN' in t: return 'Masdar'
    return None
KALIPLAR = ['Mâzî', 'Muzâri‘', 'Emir', 'Masdar', 'İsm-i fâil', 'İsm-i mef‘ûl', 'Mâzî meçhûl', 'Muzâri‘ meçhûl']
def kseg(w):
    for s in w[5]:
        if (s[1] == 'V' or kalip(s)) and root_seg(s): return s
    return None
def kuran_vf(vf, n, atla=(), sadece_fiil=False, ibdal_haric=True):
    def f(w):
        s = kseg(w)
        if not s or (sadece_fiil and s[1] != 'V') or not kalip(s): return False
        r = root_seg(s)
        if vf == 'R4': return len(r) == 4 and vf_of(s) == 1
        if vf == 'R4f': return len(r) == 4 and vf_of(s) == 4
        if not sound(r) or vf_of(s) != vf: return False
        if vf in (5, 6, 8) and Q.yalin(w[3]).lstrip('وف').startswith('ا') and vf != 8: return False
        if vf == 8 and ibdal_haric and r[0] in 'صضطظدذزثتو': return False
        if 'BAB:' in s[2] and vf == 1: return False
        return True
    return Q.bul(f, n=n, atla=atla)
def kuran_bab(bab, n, atla=()):
    def f(w):
        s = kseg(w)
        if not s or s[1] != 'V' or vf_of(s) != 1: return False
        m = re.search(r'BAB:(\d)(\||$)', s[2]); r = root_seg(s)
        return bool(m) and int(m.group(1)) == bab and sound(r)
    return Q.bul(f, n=n, atla=atla)
def lem_ok(w):
    s = kseg(w); m = re.search(r'LEM:([^|]+)', s[2]) if s else None
    return LEM.get(m.group(1)) if m else None
def kur_lemleri(vf, n):
    """bu VF’den sâlim köklü fiil lemmaları: [(kök, mâzî lemması, mânâ)]"""
    out, gor = [], set()
    for w in Q.yukle():
        s = kseg(w)
        if not s or s[1] != 'V' or vf_of(s) != vf: continue
        r = root_seg(s)
        if not sound(r) or r in gor: continue
        if vf == 8 and r[0] in 'صضطظدذزثتو': continue
        L = lem_ok(w)
        if not L or not L[1] or L[1] == '-': continue
        gor.add(r); out.append((r, L[1].split(';')[0].strip()))
    return out[:n]

# ---------- yardımcı etkinlikler ----------
def hatirla(refs, ek_tablo=None):
    S0 = S(refs[-1]); kd = []; ist = []
    for r in refs: kd += S(r).get('kd', [])[:3]; ist += S(r).get('is', [])[:1]
    E = {"tip": "bilgi", "baslik": "Hatırla", "p": [S0['k'][0], 'Konunun bütün şerhi (kâideler, istisnalar, kelime tahlilleri) Binâ’da bu paragrafın altındaki **Şerh** kutusundadır.'], "kaide": kd[:5], "istisna": ist[:2]}
    if ek_tablo: E["tablo"] = ek_tablo
    return E
def ornek_kuran(ws, ad_fn):
    if not ws: return None
    return {"tip": "ornek", "baslik": "Kur’an’dan örnekler", "fiiller": [[w[3], f'{anlam(w)} — {Q.kunye(w)}', ad_fn(w)] for w in ws]}
def cekim_tablo(baslik, rows, bos, yon=None):
    sat = [["Sîga", "Şekil"]] + [[SIGA[si], ('?' + f) if si in bos else f] for si, f in rows]
    e = {"tip": "tablo", "baslik": baslik, "rtl": False, "satirlar": sat}
    if yon: e["yon"] = yon
    return e
HEDEF_KELIME = ['لِلتَّعْدِيَةِ', 'لِلتَّكْثِيرِ', 'لِلْمُشَارَكَةِ', 'لِلْمُطَاوَعَةِ', 'لِمُبَالَغَةِ', 'لِلتَّكَلُّفِ', 'لِلَّازِمِ', 'أَرْبَعَةِ', 'خَمْسَةِ', 'سِتَّةِ', 'الْهَمْزَةِ', 'التَّاءِ', 'الْأَلِفِ', 'الْوَاوِ', 'الْيَاءِ', 'النُّونِ', 'مَفْتُوحًا', 'مَضْمُومًا', 'مَكْسُورًا', 'لَازِمًا', 'الْحَلْقِ', 'فَائِهِ', 'عَيْنِهِ', 'لَامِهِ', 'الْعِلَّةِ', 'وَاجِبٌ', 'جَائِزٌ', 'مُمْتَنِعٌ', 'الثَّمَانِيَةُ', 'السَّبْعَةُ', 'الْمُتَعَدِّي', 'اللَّازِمُ', 'أَصْلِيَّةً', 'الْمَصْدَرَيْنِ']
def kloz_par(ref, n, rnd, ekler=()):
    p = P(ref); toks = p.split(' '); aday = []
    for i, t in enumerate(toks):
        tt = t.strip('،.؛:()«»﴿﴾')
        if tt in HEDEF_KELIME or tt in ekler: aday.append(i)
    rnd.shuffle(aday); out = []
    for i in sorted(aday[:n]):
        w = toks[i].strip('،.؛:()«»﴿﴾'); a = max(0, i - 7); b = min(len(toks), i + 8)
        s = ' '.join(toks[a:b]).replace(w, '___', 1)
        out.append({"s": ('… ' if a else '') + s + (' …' if b < len(toks) else ''), "c": w})
    return out
def bosluk_metin(refs, rnd, ekler=(), n=3):
    m = []
    for r in refs: m += kloz_par(r, n, rnd, ekler)
    m = m[:n]
    return {"tip": "bosluk", "baslik": "Binâ metninden boşluk doldurma", "ar": True, "kay": 'Binâ, ' + ', '.join(f'{int(r.split(".")[0]) + 1}. bölüm' for r in refs[:1]), "maddeler": m} if m else None
def kok_alan(r, rnd):
    rr = ' '.join(r); per = {' '.join(x) for x in [r[1] + r[0] + r[2:], r[0] + r[2] + r[1] + r[3:], r[::-1]] if x != r}
    return alan('Kök', rr, sorted(per) + [rr], rnd)

# ---------- mücerred ünite ----------
MUC_AYET = {  # morph’ta bâbı güvenilir olmayan iki bâb için elle seçilmiş örnekler (motor numarası)
 6: [('بَصُرْتُ', 'gördüm', 'Tâhâ 20/96', 'Mâzî'), ('كَبُرَتْ', 'ne büyük oldu', 'Kehf 18/5', 'Mâzî'), ('وَحَسُنَ', 'ne güzel oldu', 'Nisâ 4/69', 'Mâzî'),
     ('ضَعُفَ', 'zayıf oldu', 'Hac 22/73', 'Mâzî'), ('خَبُثَ', 'kötü oldu', 'A‘râf 7/58', 'Mâzî'), ('كَثُرَ', 'çok oldu', 'Nisâ 4/7', 'Mâzî')],
 5: [('وَوَرِثَ', 'vâris oldu', 'Neml 27/16', 'Mâzî'), ('يَرِثُنِي', 'bana vâris olur', 'Meryem 19/6', 'Muzâri‘'), ('وَرِثُوا', 'vâris oldular', 'A‘râf 7/169', 'Mâzî'),
     ('وَيَرِثُ', 'vâris olur', 'Meryem 19/6', 'Muzâri‘'), ('نَرِثُ', 'vâris oluruz', 'Meryem 19/40', 'Muzâri‘')]}
def u_mucerred(i, rnd):
    ad, eb, mk, refs = MUC[i]
    E = [hatirla(refs, [["Kalıp", "Şekil"]] + [[x, motor([(mk, eb)])[(mk, eb)]['sec'][k]['rows'][0]['f']] for x, k in [('Mâzî', 'mazi'), ('Muzâri‘', 'muz'), ('Emir', 'emr'), ('Nehiy', 'nehy'), ('İsm-i fâil', 'fail'), ('Zaman-mekân', 'zaman')]])]
    ws = [] if eb in MUC_AYET else kuran_bab(eb, 6)
    o = ornek_kuran(ws, lambda w: kalip(kseg(w))) if ws else ({"tip": "ornek", "baslik": "Kur’an’dan örnekler", "fiiller": [[a, f'{b} — {c}', d] for a, b, c, d in MUC_AYET[eb][:3]]} if eb in MUC_AYET else None)
    if o: E.append(o)
    E.append({"tip": "dy", "maddeler": DY_MUC[i]})
    E.append({"tip": "ara", "baslik": "Pekiştirme", "p": ['Bu bâbtan yeni köklerle tasrîf-i sağîr ve çekim, bâb tanıma, Kur’an kelimeleri ve Binâ metninden boşluk.']})
    havuz = [k for k, b, m, l in KOK if b == eb] + ([mk] if eb in (5, 6) else [])
    rnd.shuffle(havuz); havuz = list(dict.fromkeys(havuz))
    mana = {k: m for k, b, m, l in KOK}; mana.setdefault(mk, '')
    lz = {k for k, b, m, l in KOK if l}
    sat = [["Kök (mânâ)", "Mâzî", "Muzâri‘", "Emir", "İsm-i fâil", "Zaman-mekân"]]
    for k in havuz[:5]:
        sc = motor([(k, eb)])[(k, eb)]['sec']; g = lambda key: sc[key]['rows'][0]['f'] if key != 'emr' else sc['emr']['rows'][0]['f']
        sat.append([f'{" ".join(k)} ({mana.get(k, "")})', g('mazi'), '?' + g('muz'), '?' + g('emr'), '?' + g('fail'), '?' + g('zaman')])
    E.append({"tip": "tablo", "baslik": "Tasrîf-i sağîr", "yon": "Mâzîsi verilen fiilin muzâri‘, emir, ism-i fâil ve ism-i zaman-mekânını yazın.", "rtl": False, "satirlar": sat})
    for j, key in enumerate(['mazi', 'muz', 'emr']):
        k = havuz[(j + 1) % len(havuz)]; sc = motor([(k, eb)])[(k, eb)]['sec'][key]; ks = [satir_k(r) for r in sc['rows']]
        E.append(cekim(f'«{sc["rows"][0]["f"]}» ({mana.get(k, "")}) — {sc["tr"]}', k, eb, key, sorted(rnd.sample(ks, min(6 if key != 'emr' else 4, len(ks))), key=ks.index)))
    # bâb tanıma
    mad = []
    for k, b, m, l in rnd.sample([x for x in KOK if x[1] != 5], 8):
        sc = motor([(k, b)])[(k, b)]['sec']
        mad.append({"s": f'«{sc["mazi"]["rows"][0]["f"]} {sc["muz"]["rows"][0]["f"]}» ({m})', "k": BINAAD[1:5] + ['Hasune (kerume)', 'Hasibe'], "d": [1, 2, 3, 4, 6, 5].index(b), "a": f'{BINAAD[b]} bâbı.'})
    E.append({"tip": "sec", "baslik": "Hangi bâb?", "maddeler": mad})
    ws2 = [] if eb in MUC_AYET else kuran_bab(eb, 5, atla=[Q.yalin(w[3]) for w in ws])
    if eb in MUC_AYET:
        E.append({"tip": "tahlil", "baslik": "Kur’an’dan kelimeler", "maddeler": [{"k": a, "alan": [alan('Bâb', BINAAD[eb], BINAAD[1:], rnd), alan('Kalıp', d, KALIPLAR, rnd)], "a": f'{c}: {b}.'} for a, b, c, d in MUC_AYET[eb][3:]]})
    if ws2:
        mad = []
        for w in ws2:
            s = kseg(w); r = root_seg(s)
            mad.append({"k": w[3], "alan": [alan('Bâb', BINAAD[eb], BINAAD[1:], rnd), alan('Kalıp', kalip(s), KALIPLAR, rnd), kok_alan(r, rnd)], "a": f'{Q.kunye(w)}: {anlam(w)}; kök «{" ".join(r)}», {BINAAD[eb]} bâbı, {kalip(s).lower()}.'})
        E.append({"tip": "tahlil", "baslik": "Kur’an’dan kelimeler", "maddeler": mad})
    b = bosluk_metin(refs[-1:], rnd)
    if b: E.append(b)
    return {"ad": f'{i + 1}. bâb: {ad}', "ar": BABAR[eb] if eb <= 4 else ('حَسُنَ يَحْسُنُ' if eb == 6 else 'حَسِبَ يَحْسِبُ'), "grup": "Sülâsî mücerred", "bolum": 0,
            "hedef": [f'{ad} bâbının alâmetini ve binâsını söylemek', 'Bu bâbtan yeni köklerle tasrîf-i sağîr yapmak', 'Mâzî–muzâri‘ çiftinden bâbı tanımak'], "etkinlik": E}

# ---------- mezîd / rubâî / mülhak ünite ----------
def u_mezid(bk, vf, refs, ekk, rnd):
    B0 = bilgi(bk); mk = model(bk); C = cekB(bk, mk)
    kun = [["Kalıp", "Şekil"], ["Mâzî", C['mazi'][0][1]], ["Muzâri‘", C['muz'][0][1]], ["Masdar", ' / '.join(C['masdar'])], ["Emir", C['emr'][0][1]], ["İsm-i fâil", C['fail']]]
    if C.get('meful'): kun.append(["İsm-i mef‘ûl", C['meful']])
    if C.get('maziM'): kun += [["Meçhûl mâzî", C['maziM'][0][1]], ["Meçhûl muzâri‘", C['muzM'][0][1]]]
    E = [hatirla(refs, kun)]
    ws = []
    if vf: ws = kuran_vf(vf, 6)
    o = ornek_kuran(ws, lambda w: kalip(kseg(w)))
    if o: E.append(o)
    E.append({"tip": "dy", "maddeler": dy_mezid(bk, rnd)})
    E.append({"tip": "ara", "baslik": "Pekiştirme", "p": ['Yeni köklerle tasrîf-i sağîr ve çekim, kalıp-bâb tahlili, Kur’an kelimeleri, aslını bulma ve Binâ metninden boşluk.']})
    # kökler
    kokler = []
    if isinstance(vf, int): kokler = [r for r, m in kur_lemleri(vf, 12)]
    kokler = [r for r in dict.fromkeys(kokler + ekk + [mk]) if r]
    mana = {}
    if isinstance(vf, int): mana = dict(kur_lemleri(vf, 40))
    rnd.shuffle(kokler)
    if mk in kokler: kokler.remove(mk); kokler.append(mk)
    # tasrîf-i sağîr
    hd = ["Kök (mânâ)", "Mâzî", "Muzâri‘", "Masdar", "Emir", "İsm-i fâil"] + (["İsm-i mef‘ûl"] if not B0['lazim'] else [])
    sat = [hd]
    for r in kokler[:5]:
        c = cekB(bk, r)
        row = [f'{" ".join(r)}' + (f' ({mana[r]})' if mana.get(r) else ''), c['mazi'][0][1], '?' + c['muz'][0][1], '?' + '|'.join(c['masdar']), '?' + c['emr'][0][1], '?' + c['fail']]
        if not B0['lazim']: row.append('?' + (c['meful'] or '—'))
        sat.append(row)
    E.append({"tip": "tablo", "baslik": "Tasrîf-i sağîr", "yon": "Mâzîsi verilen fiilin muzâri‘, masdar, emir, ism-i fâil" + ('' if B0['lazim'] else ' ve ism-i mef‘ûlünü') + ' yazın. Birden çok masdar varsa biri yeter.', "rtl": False, "satirlar": sat})
    # çekimler
    k1, k2, k3 = (kokler * 3)[0], (kokler * 3)[1 if len(kokler) > 1 else 0], (kokler * 3)[2 if len(kokler) > 2 else 0]
    c1, c2, c3 = cekB(bk, k1), cekB(bk, k2), cekB(bk, k3)
    E.append(cekim_tablo(f'Mâzî çekimi: «{c1["mazi"][0][1]}»', c1['mazi'], sorted(rnd.sample(range(2, 15), 6))))
    E.append(cekim_tablo(f'Muzâri‘ çekimi: «{c2["muz"][0][1]}»', c2['muz'], sorted(rnd.sample(range(2, 15), 6))))
    E.append(cekim_tablo(f'Emir: «{c3["emr"][0][1]}»', c3['emr'], sorted(rnd.sample(range(8, 13), 3))))
    # tahlil
    mad = []; diger = [x for x, *_ in MEZ if x != bk and NEVI[x] == NEVI[bk]] or [x for x, *_ in MEZ if x != bk]
    secenek = [ADI[bk]] + [ADI[x] for x in rnd.sample(diger, min(3, len(diger)))] + ([ADI[x] for x in rnd.sample([y for y, *_ in MEZ if y != bk], 3)])
    for j in range(6):
        r = kokler[j % len(kokler)]; c = cekB(bk, r)
        secim = [('Mâzî', c['mazi'][rnd.randrange(14)][1]), ('Muzâri‘', c['muz'][rnd.randrange(14)][1]), ('Emir', c['emr'][rnd.randrange(6)][1]), ('Masdar', c['masdar'][0]), ('İsm-i fâil', c['fail'])]
        if c.get('meful'): secim.append(('İsm-i mef‘ûl', c['meful']))
        if c.get('maziM'): secim.append(('Mâzî meçhûl', c['maziM'][0][1]))
        kl, f = secim[j % len(secim)]
        mad.append({"k": f, "alan": [alan('Bâb', ADI[bk], secenek, rnd), alan('Kalıp', kl, KALIPLAR, rnd), kok_alan(r, rnd)], "a": f'«{f}»: kök «{" ".join(r)}», {ADI[bk]} bâbı ({B0["ar"]}), {kl.lower()}.'})
    E.append({"tip": "tahlil", "baslik": "Bâb, kalıp ve kök tahlili", "maddeler": mad})
    # Kur’an
    if vf:
        ws2 = kuran_vf(vf, 5, atla=[Q.yalin(w[3]) for w in ws])
        if ws2:
            mad = []
            for w in ws2:
                s = kseg(w); r = root_seg(s)
                havuz = list(VFAD.values()) if isinstance(vf, int) else [ADI['falele'], ADI['ifillal'], ADI['tefalul'], ADI['ifinlal']]
                mad.append({"k": w[3], "alan": [alan('Bâb', ADI[bk], havuz + [ADI[bk]], rnd), alan('Kalıp', kalip(s), KALIPLAR, rnd), kok_alan(r, rnd)], "a": f'{Q.kunye(w)}: {anlam(w)}; kök «{" ".join(r)}», {ADI[bk]}, {kalip(s).lower()}.'})
            E.append({"tip": "tahlil", "baslik": "Kur’an’dan kelimeler", "maddeler": mad})
    # aslını bulma
    sat = [["Kelime", "Kök", "Masdarı"]]
    for j in range(5):
        r = kokler[(j + 2) % len(kokler)]; c = cekB(bk, r)
        f = [c['muz'][rnd.randrange(14)][1], c['mazi'][rnd.randrange(14)][1], c['fail'], c['emr'][rnd.randrange(6)][1], c['lam'][rnd.randrange(14)][1] if 'lam' in c else c['muz'][0][1]][j]
        sat.append([f, '?' + ' '.join(r) + '|' + r, '?' + '|'.join(c['masdar'])])
    E.append({"tip": "tablo", "baslik": "Aslını bulun", "yon": "Kelimenin kökünü ve bâbın masdarını (bu kökle) yazın.", "satirlar": sat})
    b = bosluk_metin(refs[-1:], rnd, ekler=[Q.yalin(x) for x in []] + [C['mazi'][0][1], C['muz'][0][1]] + C['masdar'])
    if b: E.append(b)
    return {"ad": ADI[bk], "ar": B0['ar'], "grup": NEVI[bk], "bolum": int(refs[0].split('.')[0]),
            "hedef": [f'{ADI[bk]} bâbının alâmetini (ziyade harfleri) ve binâsını söylemek', 'Bu bâbın bütün kalıplarını yeni köklerle türetmek', 'Bâbı kelimeden tanımak'], "etkinlik": E}

BINA_ANLAM = {'ifal': 'ta‘diye', 'tefil': 'teksîr', 'mufaale': 'müşâreket', 'infial': 'mutâvaat', 'iftial': 'mutâvaat', 'ifilal': 'lâzımın mübalağası', 'tefaul': 'tekellüf', 'tefaaul': 'müşâreket',
              'istifal': 'ta‘diye / talep', 'ifiial': 'lâzımın mübalağası', 'ifivval': 'lâzımın mübalağası', 'ifilal2': 'lâzımın mübalağası', 'falele': 'ta‘diye', 'fevale': 'lâzım', 'feyale': 'ta‘diye',
              'favele': 'ta‘diye', 'fayele': 'lâzım', 'celbebe': 'ta‘diye', 'selka': 'ta‘diye', 'tefalul': 'mutâvaat', 'ifinlal': 'mutâvaat', 'ifillal': 'lâzımın mübalağası', 'tecelbebe': 'mutâvaat',
              'tefevul': 'mutâvaat', 'tefeyul': 'lâzım', 'tefavul': 'lâzım', 'teselka': 'lâzım', 'ifinlal2': 'lâzımın mübalağası', 'islenka': 'mutâvaat'}
def dy_mezid(bk, rnd):
    B0 = bilgi(bk); C = cekB(bk, model(bk)); out = []
    out.append({"s": f'{ADI[bk]} bâbının masdarı «{C["masdar"][0]}» veznindedir.', "d": True, "a": f'{B0["ar"]}.'})
    yan = rnd.choice([x for x, *_ in MEZ if x != bk and cekB(x, model(x))['masdar'][0] != C['masdar'][0]])
    out.append({"s": f'{ADI[bk]} bâbının masdarı «{cekB(yan, model(yan))["masdar"][0]}»dir.', "d": False, "a": f'O, {ADI[yan]} bâbının masdarıdır; bu bâbınki «{C["masdar"][0]}».'})
    out.append({"s": f'Binâ’ya göre bu bâbın binâsı (aslî mânâsı) “{BINA_ANLAM[bk]}”dir.', "d": True, "a": 'Müellifin ifadesine bakınız.'})
    harf = len(Q.yalin(C['mazi'][0][1])) + C['mazi'][0][1].count('ّ')
    yanlis = 4 if harf != 4 else 5
    out.append({"s": f'Bu bâbın mâzîsi {yanlis} harflidir.', "d": False, "a": f'Mâzî «{C["mazi"][0][1]}» {harf} harflidir.'})
    return out

DY_MUC = [
 [{"s": "Nasara bâbının alâmeti, ayn’ın mâzîde fethalı, muzâri‘de dammeli olmasıdır.", "d": True}, {"s": "Lâzım fiilin etkisi bir mef‘ûle geçer.", "d": False, "a": "Lâzımın etkisi fâilde kalır."}, {"s": "Tasrîf bâbları otuz beştir.", "d": True}, {"s": "Lâzım fiil hemze ile müteaddî yapılabilir.", "d": True, "a": "«خَرَجَ ← أَخْرَجَ»."}],
 [{"s": "Daraba bâbında muzâri‘nin ayn’ı kesrelidir.", "d": True}, {"s": "«جَلَسَ» müteaddîdir.", "d": False, "a": "Lâzımdır."}, {"s": "Misâl-i vâvînin vâvı bu bâbta muzâri‘de düşer.", "d": True, "a": "«يَعِدُ»."}, {"s": "Bu bâbın emrinde vasl hemzesi dammelidir.", "d": False, "a": "Kesrelidir: «اِضْرِبْ»."}]],
DY_MUC = DY_MUC[0] + [
 [{"s": "Fetaha bâbında ayn veya lâm halk harfi olmalıdır.", "d": True}, {"s": "Halk harfli her fiil fetaha bâbındandır.", "d": False, "a": "«دَخَلَ يَدْخُلُ»."}, {"s": "«أَبَى يَأْبَى» şâzdır.", "d": True}, {"s": "Halk harfleri yedidir.", "d": False, "a": "Altıdır: ح خ ع غ ه ء."}],
 [{"s": "Alime bâbında mâzînin ayn’ı kesreli, muzâri‘ninki fethalıdır.", "d": True}, {"s": "Duygu bildiren fiillerin çoğu bu bâbtandır.", "d": True}, {"s": "«وَجِلَ»nin muzâri‘sinde vâv düşer.", "d": False, "a": "«يَوْجَلُ»; vâv düşmez."}, {"s": "Bu bâbın lâzım sıfatı çoğunlukla sıfat-ı müşebbehe ile gelir.", "d": True}],
 [{"s": "Hasune bâbı daima lâzımdır.", "d": True}, {"s": "Bu bâbtan ism-i mef‘ûl kıyasla yapılır.", "d": False, "a": "Lâzım olduğu için yapılmaz."}, {"s": "Binâ’da hasune beşinci, hasibe altıncı bâbtır.", "d": True}, {"s": "«كَبُرَتْ كَلِمَةً» âyetinde fiil zem için bu bâba nakledilmiştir.", "d": True}],
 [{"s": "Hasibe bâbında ayn hem mâzîde hem muzâri‘de kesrelidir.", "d": True}, {"s": "Bu bâbın sahih fiilleri çoktur.", "d": False, "a": "Çok azdır; çoğu misâl-i vâvîdir."}, {"s": "«وَرِثَ»in muzâri‘si «يَرِثُ»dur.", "d": True}, {"s": "«وَقَى»nın emri «قِ»dir.", "d": True}]]
for L_ in DY_MUC:
    for m in L_: m.setdefault("a", "")

# ---------- kısım üniteleri ----------
def kisim_of(r):
    r = norm(r)
    if len(r) == 4: return 'Muzâ‘af' if r[0] == r[2] and r[1] == r[3] else ('Sahih' if not set(r) & (IL | {'ء'}) else None)
    if len(r) != 3: return None
    f, a, l = r; ks = []
    if 'ء' in r: ks.append('Mehmûz')
    if a == l: ks.append('Muzâ‘af')
    il = [c in IL for c in r]
    if il[1] and il[2] or il[0] and il[2]: ks.append('Lefîf')
    else:
        if il[0]: ks.append('Misâl')
        if il[1]: ks.append('Ecvef')
        if il[2]: ks.append('Nâkıs')
    if not ks: ks = ['Sahih']
    return ks[0] if len(ks) == 1 else None
YEDI = ['Sahih', 'Misâl', 'Ecvef', 'Nâkıs', 'Lefîf', 'Muzâ‘af', 'Mehmûz']
def alt_tur(k, r):
    r = norm(r)
    if k in ('Misâl', 'Ecvef', 'Nâkıs'): c = r[{'Misâl': 0, 'Ecvef': 1, 'Nâkıs': 2}[k]]; return k + ('-i vâvî' if c == 'و' else '-i yâî')
    if k == 'Lefîf': return 'Lefîf-i makrûn' if r[1] in IL else 'Lefîf-i mefrûk'
    if k == 'Mehmûz': return 'Mehmûzü’l-' + ['fâ', 'ayn', 'lâm'][r.index('ء')]
    if k == 'Muzâ‘af': return 'Muzâ‘af-ı rubâî' if len(r) == 4 else 'Muzâ‘af-ı sülâsî'
    return 'Sahih'
ALTLAR = {'Misâl': ['Misâl-i vâvî', 'Misâl-i yâî'], 'Ecvef': ['Ecvef-i vâvî', 'Ecvef-i yâî'], 'Nâkıs': ['Nâkıs-ı vâvî', 'Nâkıs-ı yâî'], 'Lefîf': ['Lefîf-i makrûn', 'Lefîf-i mefrûk'],
          'Mehmûz': ['Mehmûzü’l-fâ', 'Mehmûzü’l-ayn', 'Mehmûzü’l-lâm'], 'Muzâ‘af': ['Muzâ‘af-ı sülâsî', 'Muzâ‘af-ı rubâî'], 'Sahih': ['Sahih']}
def vfad(s):
    v = vf_of(s); r = root_seg(s)
    if len(r) == 4: return {1: 'Rubâî mücerred', 4: 'İf‘illâl'}.get(v, 'Rubâî')
    if v == 1:
        m = re.search(r'BAB:(\d)', s[2]); return 'Sülâsî mücerred' + (f' ({BINAAD[int(m.group(1))]})' if m else '')
    return VFAD.get(v, f'Mezîd ({v})')
def kuran_kisim(k, n, atla=(), fiil=True):
    def f(w):
        s = kseg(w)
        if not s or (fiil and s[1] != 'V'): return False
        return kisim_of(root_seg(s)) == k
    return Q.bul(f, n=n, atla=atla)
ILAL = {
 'Sahih': [],
 'Misâl': [{"tip": "ilal", "baslik": "Adım adım: «يَعِدُ»", "adimlar": [["يَوْعِدُ", "Muzâri‘nin aslı (daraba bâbı)", "يَوْعِدُ"], ["يَوْعِدُ", "Vâv, fethalı yâ ile kesre arasında kaldı → hazfedilir", "?يَعِدُ"]]},
           {"tip": "ilal", "baslik": "Adım adım: «عِدَةٌ»", "adimlar": [["وِعْدٌ", "Masdarın «فِعْلٌ» vezninde aslı", "وِعْدٌ"], ["وِعْدٌ", "Vâv atılır, kesresi aynın harekesi olur; sona bedel «ة» gelir", "?عِدَةٌ"]]}],
 'Ecvef': [{"tip": "ilal", "baslik": "Adım adım: «قَالَ – قُلْتُ»", "adimlar": [["قَوَلَ", "Aslı", "قَوَلَ"], ["قَوَلَ", "Harekeli vâv fethadan sonra elife döner", "?قَالَ"], ["قَالْتُ", "Elif ile «ل» sâkin birleşti → elif düşer, fâ dammelenir (vâvî)", "?قُلْتُ"]]},
           {"tip": "ilal", "baslik": "Adım adım: «يَقُولُ»", "adimlar": [["يَقْوُلُ", "Aslı", "يَقْوُلُ"], ["يَقْوُلُ", "Vâvın dammesi önceki sâkin «ق»ya nakledilir", "?يَقُولُ"]]}],
 'Nâkıs': [{"tip": "ilal", "baslik": "Adım adım: «رَمَى – رَمَوْا»", "adimlar": [["رَمَيَ", "Aslı", "رَمَيَ"], ["رَمَيَ", "Harekeli yâ fethadan sonra elife döner (ى suretinde)", "?رَمَى"], ["رَمَيُوا", "Cem‘de yâ elife döner, elif ile vâv birleşince elif düşer", "?رَمَوْا"]]},
           {"tip": "ilal", "baslik": "Adım adım: «يَدْعُو – لَمْ يَدْعُ»", "adimlar": [["يَدْعُوُ", "Aslı", "يَدْعُوُ"], ["يَدْعُوُ", "Vâv üzerindeki damme ağır gelir → hazfedilir", "?يَدْعُو"], ["لَمْ يَدْعُو", "Cezmde son illet harfi düşer", "?لَمْ يَدْعُ"]]}],
 'Lefîf': [{"tip": "ilal", "baslik": "Adım adım: «قِ»", "adimlar": [["وَقَيَ", "Mâzînin aslı", "?وَقَى"], ["يَوْقِيُ", "Muzâri‘ aslı: vâv düşer (misâl), yâ’nın dammesi düşer (nâkıs)", "?يَقِي"], ["تَقِي", "Emir: muzâraat harfi atılır, son harf düşer", "?قِ"]]}],
 'Muzâ‘af': [{"tip": "ilal", "baslik": "Adım adım: «مَدَّ – يَمُدُّ»", "adimlar": [["مَدَدَ", "Aslı", "مَدَدَ"], ["مَدَدَ", "Birinci dâlin harekesi hazfedilip ikinciye idgâm edilir", "?مَدَّ"], ["يَمْدُدُ", "Muzâri‘de harekesi önceki sâkin «م»e nakledilir, idgâm", "?يَمُدُّ"]]},
             {"tip": "ilal", "baslik": "Adım adım: «لَمْ يَمُدَّ»", "adimlar": [["لَمْ يَمْدُدْ", "Cezm: ikinci dâl ârızî sükûnla sâkin", "لَمْ يَمْدُدْ"], ["لَمْ يَمْدُدْ", "Harekeyi nakil + idgâm; ikinci dâl fetha alır (câiz idgâm)", "?لَمْ يَمُدَّ"]]}],
 'Mehmûz': [{"tip": "ilal", "baslik": "Adım adım: «آكُلُ»", "adimlar": [["أَأْكُلُ", "Mütekellim muzâri‘ aslı: iki hemze", "أَأْكُلُ"], ["أَأْكُلُ", "İkinci sâkin hemze, öncekinin fethasına uygun elife döner", "?آكُلُ"]]},
            {"tip": "ilal", "baslik": "Adım adım: «خُذْ»", "adimlar": [["اُؤْخُذْ", "Kıyâsî emir", "اُؤْخُذْ"], ["اُؤْخُذْ", "Çok kullanım sebebiyle hemze ve vasl hemzesi hazfedilir", "?خُذْ"]]}],
}
DY_K = {
 'Sahih': [("«قَاتَلَ» sahihtir; elif zâiddir.", True), ("«تَوَكَّلَ» sahihtir.", False), ("Binâ’ya göre sahih fiilde hemze bulunmaz.", True), ("İllet harfleri vâv, yâ ve hemzedir.", False)],
 'Misâl': [("«يَسَرَ يَيْسِرُ» fiilinde yâ muzâri‘de düşer.", False), ("«وَجِلَ يَوْجَلُ»de vâv düşmez.", True), ("Misâl, mâzîde sahih gibi çekilir.", True), ("«عِدْ» «وَعَدَ»nin emridir.", True)],
 'Ecvef': [("Ecvefe “zû’s-selâse” de denir.", True), ("«بِعْتُ» kelimesinde fâ dammelidir.", False), ("«قَالَ»nin aslı «قَوَلَ»dir.", True), ("«لَمْ يَقُلْ»de vâv iki sâkin yüzünden düşmüştür.", True)],
 'Nâkıs': [("Nâkısa “zû’l-erba‘a” denir.", True), ("«لَمْ يَرْمِ»de cezm alâmeti sükûndur.", False), ("«رَضِيَ»nin aslı «رَضِوَ»dir.", True), ("«دَعَوْا» cem‘-i müzekker gâibdir.", True)],
 'Lefîf': [("«طَوَى» lefîf-i mefrûktur.", False), ("Lefîf-i makrûnda ayn i‘lâl edilmez.", True), ("«قِ» emri vakıfta «قِهْ» olur.", True), ("«اِتَّقَى» lefîf-i mefrûkun ifti‘âlidir.", True)],
 'Muzâ‘af': [("«مَدَدْتُ»te idgâm mümteni‘dir.", True), ("«لَمْ يَمُدَّ» ve «لَمْ يَمْدُدْ» ikisi de caizdir.", True), ("Vâcip idgâmda ikinci harf sâkindir.", False), ("«زَلْزَلَ» muzâ‘af-ı rubâîdir.", True)],
 'Mehmûz': [("«سَأَلَ» mehmûzü’l-fâdır.", False), ("«خُذْ، كُلْ، مُرْ» hemzesiz gelen emirlerdir.", True), ("Mehmûzü’l-lâm çekimde sahih gibidir.", True), ("Hemze bir illet harfidir.", False)],
}
KREF = {'Sahih': '4.1', 'Misâl': '4.2', 'Ecvef': '4.3', 'Nâkıs': '4.4', 'Lefîf': '4.5', 'Muzâ‘af': '4.6', 'Mehmûz': '4.7'}
def u_kisim(k, rnd):
    refs = [KREF[k]] + (['4.8', '4.9'] if k == 'Mehmûz' else [])
    E = [hatirla(refs, S(KREF[k]).get('tb', [{}])[0].get('t'))]
    ws = kuran_kisim(k, 6)
    E.append(ornek_kuran(ws, lambda w: alt_tur(k, root_seg(kseg(w)))))
    E.append({"tip": "dy", "maddeler": [{"s": s, "d": d, "a": ""} for s, d in DY_K[k]]})
    E.append({"tip": "ara", "baslik": "Pekiştirme", "p": ['Kısım tanıma, Kur’an’dan kelimeler, aslını bulma, adım adım i‘lâl ve Binâ metninden boşluk.']})
    mad = []
    for kk in rnd.sample(YEDI, 7) + [k, k, k]:
        w = kuran_kisim(kk, 1, atla=[Q.yalin(x[3]) for x in ws] + [m['k'] for m in mad])[0]; s = kseg(w); r = root_seg(s)
        mad.append({"k": Q.yalin(w[3]) and w[3], "alan": [alan('Kısım', kk, YEDI, rnd, 4), kok_alan(r, rnd)], "a": f'{Q.kunye(w)}: kök «{" ".join(r)}» → {alt_tur(kk, r)}.'})
    E.append({"tip": "tahlil", "baslik": "Hangi kısım?", "yon": "Kelimenin aslî harflerini ve yedi kısımdan hangisine girdiğini seçin.", "maddeler": mad})
    ws2 = kuran_kisim(k, 6, atla=[Q.yalin(w[3]) for w in ws] + [Q.yalin(m['k']) for m in mad])
    if ws2:
        mm = []
        for w in ws2:
            s = kseg(w); r = root_seg(s)
            mm.append({"k": w[3], "alan": [alan('Alt tür', alt_tur(k, r), ALTLAR[k] + ['Sahih'], rnd, len(ALTLAR[k]) + 1), alan('Bâb', vfad(s), [vfad(s)] + list(VFAD.values()) + ['Sülâsî mücerred (Nasara)', 'Sülâsî mücerred (Daraba)'], rnd)], "a": f'{Q.kunye(w)}: {anlam(w)}; kök «{" ".join(r)}», {alt_tur(k, r)}, {vfad(s)}.'})
        E.append({"tip": "tahlil", "baslik": "Kur’an’dan kelimeler", "maddeler": mm})
    sat = [["Kelime", "Kök"]]
    for w in kuran_kisim(k, 6, atla=[Q.yalin(x[3]) for x in ws + ws2]):
        r = root_seg(kseg(w)); rr = norm(r)
        sat.append([w[3], '?' + ' '.join(r) + '|' + r + '|' + ' '.join(rr) + '|' + rr])
    E.append({"tip": "tablo", "baslik": "Aslını bulun", "yon": "Kelimenin aslî harflerini yazın; illet harfinin aslını (و / ي) gösterin.", "satirlar": sat})
    E += ILAL[k]
    b = bosluk_metin(refs[:1], rnd, n=2)
    if b: E.append(b)
    return {"ad": k, "ar": {'Sahih': 'الصحيح', 'Misâl': 'المثال', 'Ecvef': 'الأجوف', 'Nâkıs': 'الناقص', 'Lefîf': 'اللفيف', 'Muzâ‘af': 'المضاعف', 'Mehmûz': 'المهموز'}[k], "grup": "Yedi kısım", "bolum": 4,
            "hedef": [f'{k} fiili tarif etmek ve alt türlerini ayırmak', 'Kur’an kelimelerinde kısmı tanımak', 'Temel i‘lâli adım adım yapmak'], "etkinlik": [e for e in E if e]}
def u_sekiz(rnd):
    E = [hatirla(['4.0'], S('4.0')['tb'][0]['t'])]
    mad = []
    tipler = [(3, 1, 1), (3, 1, 0), (4, 1, 1), (4, 1, 0), (3, 0, 1), (3, 0, 0), (4, 0, 1), (4, 0, 0)]
    gor = []
    for h, muc, sal in tipler + tipler[:4] + tipler[4:6]:
        def f(w):
            s = kseg(w)
            if not s or s[1] != 'V': return False
            r = root_seg(s)
            if len(r) != h: return False
            v = vf_of(s); s_ok = kisim_of(r) == 'Sahih'
            return (v == 1) == bool(muc) and s_ok == bool(sal) and (h == 3 or v in (1, 4))
        x = Q.bul(f, n=1, atla=gor)
        if not x: continue
        w = x[0]; gor.append(Q.yalin(w[3])); r = root_seg(kseg(w))
        mad.append({"k": w[3], "alan": [alan('Harf sayısı', 'Sülâsî' if h == 3 else 'Rubâî', ['Sülâsî', 'Rubâî'], rnd, 2), alan('Ziyade', 'Mücerred' if muc else 'Mezîd', ['Mücerred', 'Mezîd'], rnd, 2), alan('Harfler', 'Sâlim' if sal else 'Gayr-i sâlim', ['Sâlim', 'Gayr-i sâlim'], rnd, 2)],
                    "a": f'{Q.kunye(w)}: kök «{" ".join(r)}»; {"sülâsî" if h == 3 else "rubâî"} {"mücerred" if muc else "mezîd"} {"sâlim" if sal else "gayr-i sâlim"}.'})
    E.append({"tip": "dy", "maddeler": [{"s": "«أَوْعَدَ» sülâsî mezîd gayr-i sâlimdir.", "d": True, "a": ""}, {"s": "«قَاتَلَ» gayr-i sâlimdir; çünkü elif illet harfidir.", "d": False, "a": "Elif zâiddir; aslî harfler sâlim."}, {"s": "Sekiz kısım üç ayrımın birleşmesidir.", "d": True, "a": "2 × 2 × 2."}]})
    E.append({"tip": "ara", "baslik": "Pekiştirme", "p": ['Kur’an’dan fiillerin sekiz kısımdaki yerini bulun.']})
    E.append({"tip": "tahlil", "baslik": "Sekiz kısımdan hangisi?", "maddeler": mad})
    E.append({"tip": "eslestir", "baslik": "Misalleri eşleştirin", "ciftler": [[x[0], x[1]] for x in [("كَرُمَ", "sülâsî mücerred sâlim"), ("وَعَدَ", "sülâsî mücerred gayr-i sâlim"), ("دَحْرَجَ", "rubâî mücerred sâlim"), ("وَسْوَسَ", "rubâî mücerred gayr-i sâlim"), ("أَكْرَمَ", "sülâsî mezîd sâlim"), ("أَوْعَدَ", "sülâsî mezîd gayr-i sâlim"), ("تَدَحْرَجَ", "rubâî mezîd sâlim"), ("تَوَسْوَسَ", "rubâî mezîd gayr-i sâlim")]]})
    b = bosluk_metin(['4.0'], rnd, ekler=['سَالِمٌ', 'مُجَرَّدٌ', 'مَزِيدٌ', 'رُبَاعِيٌّ', 'ثُلَاثِيٌّ'], n=3)
    if b: E.append(b)
    return {"ad": "Sekiz kısım", "ar": "الأقسام الثمانية", "grup": "Sekiz kısım", "bolum": 4, "hedef": ['Fiili harf sayısı, ziyade ve sâlimliğe göre sınıflamak', 'Sâlim ile sahih arasındaki terim farkını bilmek', 'Kur’an fiillerini sekiz kısma yerleştirmek'], "etkinlik": E}

def deneme(rnd):
    E = [{"tip": "bilgi", "baslik": "Genel deneme", "p": ['Binâ’nın bütün bâbları ve kısımlarından karışık sorular. Kitaba bakmadan, tek oturuşta çözün; hedef her etkinlikte %80.']}]
    mad = []
    for bk, *_ in rnd.sample(MEZ, 15):
        r = model(bk); c = cekB(bk, r); kl, f = rnd.choice([('Mâzî', c['mazi'][0][1]), ('Muzâri‘', c['muz'][0][1]), ('Masdar', c['masdar'][0]), ('İsm-i fâil', c['fail'])])
        mad.append({"k": f, "alan": [alan('Bâb', ADI[bk], [ADI[x] for x, *_ in MEZ], rnd), alan('Kalıp', kl, KALIPLAR, rnd)], "a": f'{ADI[bk]} ({bilgi(bk)["ar"]}).'})
    E.append({"tip": "tahlil", "baslik": "Bâbı ve kalıbı bulun (15)", "maddeler": mad})
    sat = [["Mâzî", "Muzâri‘", "Masdar", "İsm-i fâil"]]
    for bk, vf, *_ in [x for x in MEZ if isinstance(x[1], int)][:9]:
        L_ = kur_lemleri(vf, 3)
        if L_:
            r = L_[-1][0]; c = cekB(bk, r); sat.append([c['mazi'][0][1], '?' + c['muz'][0][1], '?' + '|'.join(c['masdar']), '?' + c['fail']])
    E.append({"tip": "tablo", "baslik": "Tasrîf-i sağîr (karışık bâblar)", "rtl": False, "satirlar": sat})
    mad = []
    for vf in [2, 3, 4, 5, 6, 7, 8, 10, 'R4', 'R4f']:
        w = kuran_vf(vf, 3); w = w[-1] if w else None
        if not w: continue
        bk = {2: 'tefil', 3: 'mufaale', 4: 'ifal', 5: 'tefaul', 6: 'tefaaul', 7: 'infial', 8: 'iftial', 10: 'istifal', 'R4': 'falele', 'R4f': 'ifillal'}[vf]
        mad.append({"k": w[3], "alan": [alan('Bâb', ADI[bk], [ADI[x] for x, *_ in MEZ], rnd)], "a": f'{Q.kunye(w)}: {anlam(w)} — {ADI[bk]}.'})
    E.append({"tip": "tahlil", "baslik": "Kur’an’dan kelimeler (10)", "maddeler": mad})
    mad = []
    for k in YEDI + ['Ecvef']:
        w = kuran_kisim(k, 4)[-1]; r = root_seg(kseg(w))
        mad.append({"k": w[3], "alan": [alan('Kısım', k, YEDI, rnd, 4)], "a": f'{Q.kunye(w)}: kök «{" ".join(r)}», {alt_tur(k, r)}.'})
    E.append({"tip": "tahlil", "baslik": "Yedi kısım (8)", "maddeler": mad})
    E.append({"tip": "eslestir", "baslik": "Bâb ve binâsı", "ciftler": [[ADI[b], BINA_ANLAM[b]] for b in ['ifal', 'tefil', 'mufaale', 'infial', 'tefaul', 'ifilal', 'istifal', 'tefalul']]})
    E.append({"tip": "dy", "baslik": "Doğru mu, yanlış mı? (8)", "maddeler": [{"s": "Mülhak bâbların ziyadesi mânâ katmak içindir.", "d": False, "a": "Vezni uydurmak içindir."}, {"s": "İlhâk kelimenin başında olmaz.", "d": True, "a": ""}, {"s": "Mâzîsi dört harfli fiillerde muzâraat harfi dammelidir.", "d": True, "a": ""}, {"s": "«اِحْمَرَّ» ile «اِحْمَارَّ» aynı derecede mübalağalıdır.", "d": False, "a": "İkincisi daha beliğdir."}, {"s": "İfti‘âlde fâ «ص» ise tâ «ط»ye döner.", "d": True, "a": "«اِصْطَبَرَ»."}, {"s": "İnfi‘âl müteaddî olabilir.", "d": False, "a": "Mutâvaat içindir, lâzımdır."}, {"s": "Rubâî mücerredin masdarı «فَعْلَلَةٌ» ve «فِعْلَالٌ»dır.", "d": True, "a": ""}, {"s": "Otuz beş bâbın altısı sülâsî mücerreddir.", "d": True, "a": ""}]})
    return {"ad": "Genel deneme", "ar": "اختبار عام", "grup": "Genel deneme", "hedef": ['Otuz beş bâbı kelimeden tanımak', 'Karışık bâblarda tasrîf-i sağîr', 'Yedi kısmı Kur’an kelimelerinde bulmak'], "etkinlik": E}

if __name__ == '__main__':
    UN = []
    for i in range(6): UN.append(u_mucerred(i, random.Random(f'bina-m{i}')))
    MZ = {x[0]: x for x in MEZ}
    for bk in TERTIP: bk, vf, refs, ekk = MZ[bk]; UN.append(u_mezid(bk, vf, refs, ekk, random.Random('bina-' + bk)))
    UN.append(u_sekiz(random.Random('bina-8')))
    for k in YEDI: UN.append(u_kisim(k, random.Random('bina-' + k)))
    UN.append(deneme(random.Random('bina-d')))
    # program
    idx = {U['ad']: i for i, U in enumerate(UN)}
    def g(*ads): return [[f'Ünite {idx[a] + 1}: {a}', f'#/calisma/bina/{idx[a]}'] for a in ads]
    OKU = ['Binâ’da ilgili paragrafları ve şerhlerini okuyun', '#/oku/bina']; TEK = [['Bugünün tekrarı', '#/tekrar'], ['Binâ alıştırması', '#/oku/bina/alistirma']]
    A = [U['ad'] for U in UN]
    PROG = [{"ad": "Sülâsî mücerred 1–3", "is": [OKU] + g(*A[0:3])}, {"ad": "Sülâsî mücerred 4–6", "is": [OKU] + g(*A[3:6])}, {"ad": "Rubâî mücerred", "is": [OKU] + g(A[6])},
            {"ad": "Tekrar: mücerred", "is": TEK + [['Bâblar cetveli', '#/oku/bina']]},
            {"ad": "İf‘âl, tef‘îl, mufâ‘ale", "is": [OKU] + g(*A[7:10])}, {"ad": "İnfi‘âl, ifti‘âl", "is": [OKU] + g(*A[10:12])}, {"ad": "İf‘ilâl, tefa‘‘ul, tefâ‘ul", "is": [OKU] + g(*A[12:15])},
            {"ad": "Tekrar: sülâsî mezîd", "is": TEK + [['Yanlışlarım', '#/yanlislar']]}, {"ad": "İstif‘âl ve üç harf ziyadeliler", "is": [OKU] + g(*A[15:19])},
            {"ad": "Rubâî mezîd", "is": [OKU] + g(*A[19:22])}, {"ad": "Mülhak bi-dahrece (altı bâb)", "is": [OKU] + g(*A[22:28])},
            {"ad": "Mülhak bi-tedahrece ve bi-ihrancema", "is": [OKU] + g(*A[28:35])}, {"ad": "Tekrar: rubâî ve mülhaklar", "is": TEK},
            {"ad": "Sekiz kısım, sahih, misâl", "is": [OKU] + g(*A[35:38])}, {"ad": "Ecvef, nâkıs", "is": [OKU] + g(*A[38:40])}, {"ad": "Lefîf, muzâ‘af, mehmûz", "is": [OKU] + g(*A[40:43])},
            {"ad": "Tekrar: kısımlar", "is": TEK + [['Zayıf konularım', '#/rapor']]}, {"ad": "Genel deneme", "is": g(A[43])},
            {"ad": "Bitiriş", "is": [['Binâ alıştırması: %80 üstü', '#/oku/bina/alistirma'], ['Yanlışlarım', '#/yanlislar'], ['Sıradaki kitap: Maksûd', '#/kitap/maksud']]}]
    yaz('bina', {"id": "bina", "baslik": "Binâ Çalışma Kitabı",
      "giris": "Binâ’nın her bâbı ve her kısmı ayrı bir ünitedir (43 ünite + genel deneme). Her ünitede şerhten kısa hatırlatma, Kur’an’dan örnekler ve doğru-yanlış; ardından geniş bir Pekiştirme: yeni köklerle tasrîf-i sağîr ve çekim, bâb-kalıp-kök tahlili, Kur’an kelimeleri, aslını bulma, i‘lâl ve Binâ metninden boşluk doldurma. Arapça cevaplarda hareke şart değildir.",
      "uniteler": UN, "program": PROG})
