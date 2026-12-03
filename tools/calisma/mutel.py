"""Sülâsî mücerred mu‘tel, muzâ‘af ve mehmûz fiillerin çekimi (çalışma kitapları için).
cekM(tip, kök) → {'mazi','muz','lan','lam','emr','maziM','muzM','fail','meful'}; sîga listeleri [(si, şekil)].
Uç ekler model fiillerden elle yazılmıştır; 'f','a','l' kökün harfleridir."""
F, Ki, D, S, SH = 'َ', 'ِ', 'ُ', 'ْ', 'ّ'
PRE = [None, 'ي','ي','ي','ت','ت','ي','ت','ت','ت','ت','ت','ت','أ','ن']
ALL = list(range(1, 15)); HZ = [7, 8, 9, 10, 11, 12]
MAZI = [None, F, F+'ا', D+'وا', F+'تْ', F+'تَا', S+'نَ', S+'تَ', S+'تُمَا', S+'تُمْ', S+'تِ', S+'تُمَا', S+'تُنَّ', S+'تُ', S+'نَا']
MERFU = [None, D, F+'انِ', D+'ونَ', D, F+'انِ', S+'نَ', D, F+'انِ', D+'ونَ', Ki+'ينَ', F+'انِ', S+'نَ', D, D]
MANSUB = [None, F, F+'ا', D+'وا', F, F+'ا', S+'نَ', F, F+'ا', D+'وا', Ki+'ي', F+'ا', S+'نَ', F, F]
MECZUM = [None, S, F+'ا', D+'وا', S, F+'ا', S+'نَ', S, F+'ا', D+'وا', Ki+'ي', F+'ا', S+'نَ', S, S]
KISA = {1, 4, 6, 7, 12, 13, 14}   # meczûmda kısa gövde alan sîgalar (ecvef)
def L(t, k): return t.replace('f', k[0]).replace('a', k[1]).replace('l', k[2])

# ---- nâkıs uçları (gövdeye eklenir) ----
NM = {  # mâzî
 'w': ['َا', 'َوَا', 'َوْا', 'َتْ', 'َتَا', 'َوْنَ', 'َوْتَ', 'َوْتُمَا', 'َوْتُمْ', 'َوْتِ', 'َوْتُمَا', 'َوْتُنَّ', 'َوْتُ', 'َوْنَا'],
 'y': ['َى', 'َيَا', 'َوْا', 'َتْ', 'َتَا', 'َيْنَ', 'َيْتَ', 'َيْتُمَا', 'َيْتُمْ', 'َيْتِ', 'َيْتُمَا', 'َيْتُنَّ', 'َيْتُ', 'َيْنَا'],
 'i': ['ِيَ', 'ِيَا', 'ُوا', 'ِيَتْ', 'ِيَتَا', 'ِينَ', 'ِيتَ', 'ِيتُمَا', 'ِيتُمْ', 'ِيتِ', 'ِيتُمَا', 'ِيتُنَّ', 'ِيتُ', 'ِينَا']}
NU = {  # muzâri‘ merfû
 'w': ['ُو', 'ُوَانِ', 'ُونَ', 'ُو', 'ُوَانِ', 'ُونَ', 'ُو', 'ُوَانِ', 'ُونَ', 'ِينَ', 'ُوَانِ', 'ُونَ', 'ُو', 'ُو'],
 'y': ['ِي', 'ِيَانِ', 'ُونَ', 'ِي', 'ِيَانِ', 'ِينَ', 'ِي', 'ِيَانِ', 'ُونَ', 'ِينَ', 'ِيَانِ', 'ِينَ', 'ِي', 'ِي'],
 'a': ['َى', 'َيَانِ', 'َوْنَ', 'َى', 'َيَانِ', 'َيْنَ', 'َى', 'َيَانِ', 'َوْنَ', 'َيْنَ', 'َيَانِ', 'َيْنَ', 'َى', 'َى']}
NN = {  # mansûb
 'w': ['ُوَ', 'ُوَا', 'ُوا', 'ُوَ', 'ُوَا', 'ُونَ', 'ُوَ', 'ُوَا', 'ُوا', 'ِي', 'ُوَا', 'ُونَ', 'ُوَ', 'ُوَ'],
 'y': ['ِيَ', 'ِيَا', 'ُوا', 'ِيَ', 'ِيَا', 'ِينَ', 'ِيَ', 'ِيَا', 'ُوا', 'ِي', 'ِيَا', 'ِينَ', 'ِيَ', 'ِيَ'],
 'a': ['َى', 'َيَا', 'َوْا', 'َى', 'َيَا', 'َيْنَ', 'َى', 'َيَا', 'َوْا', 'َيْ', 'َيَا', 'َيْنَ', 'َى', 'َى']}
NC = {  # meczûm
 'w': ['ُ', 'ُوَا', 'ُوا', 'ُ', 'ُوَا', 'ُونَ', 'ُ', 'ُوَا', 'ُوا', 'ِي', 'ُوَا', 'ُونَ', 'ُ', 'ُ'],
 'y': ['ِ', 'ِيَا', 'ُوا', 'ِ', 'ِيَا', 'ِينَ', 'ِ', 'ِيَا', 'ُوا', 'ِي', 'ِيَا', 'ِينَ', 'ِ', 'ِ'],
 'a': ['َ', 'َيَا', 'َوْا', 'َ', 'َيَا', 'َيْنَ', 'َ', 'َيَا', 'َوْا', 'َيْ', 'َيَا', 'َيْنَ', 'َ', 'َ']}
NMM = ['ِيَ', 'ِيَا', 'ُوا', 'ِيَتْ', 'ِيَتَا', 'ِينَ', 'ِيتَ', 'ِيتُمَا', 'ِيتُمْ', 'ِيتِ', 'ِيتُمَا', 'ِيتُنَّ', 'ِيتُ', 'ِينَا']   # meçhûl mâzî (دُعِيَ، رُمِيَ)

TIP = {
 # ad, model kök, bâb adı, kısım
 'ecvef_w': ('Ecvef-i vâvî (nasara)', 'قول', 'Nasara', 'Ecvef'), 'ecvef_y': ('Ecvef-i yâî (daraba)', 'بيع', 'Daraba', 'Ecvef'), 'ecvef_a': ('Ecvef (alime)', 'خوف', 'Alime', 'Ecvef'),
 'nakis_w': ('Nâkıs-ı vâvî (nasara)', 'دعو', 'Nasara', 'Nâkıs'), 'nakis_y': ('Nâkıs-ı yâî (daraba)', 'رمي', 'Daraba', 'Nâkıs'), 'nakis_a': ('Nâkıs (alime)', 'خشي', 'Alime', 'Nâkıs'),
 'misal_w': ('Misâl-i vâvî (daraba)', 'وعد', 'Daraba', 'Misâl'), 'misal_a': ('Misâl-i vâvî (alime)', 'وجل', 'Alime', 'Misâl'),
 'lefif_m': ('Lefîf-i makrûn (daraba)', 'طوي', 'Daraba', 'Lefîf'), 'lefif_f': ('Lefîf-i mefrûk (daraba)', 'وقي', 'Daraba', 'Lefîf'),
 'muzaaf_u': ('Muzâ‘af (nasara)', 'مدد', 'Nasara', 'Muzâ‘af'), 'muzaaf_i': ('Muzâ‘af (daraba)', 'فرر', 'Daraba', 'Muzâ‘af'), 'muzaaf_a': ('Muzâ‘af (alime)', 'عضض', 'Alime', 'Muzâ‘af'),
 'mehmuz_f': ('Mehmûzü’l-fâ (nasara)', 'أخذ', 'Nasara', 'Mehmûz'), 'mehmuz_a': ('Mehmûzü’l-ayn (fetaha)', 'سأل', 'Fetaha', 'Mehmûz'), 'mehmuz_l': ('Mehmûzü’l-lâm (fetaha)', 'قرأ', 'Fetaha', 'Mehmûz'),
}
def lst(f): return [(si, f(si)) for si in ALL]

def cekM(tip, k):
    o = {}
    f, a, l = k[0], k[1], k[2]
    if tip.startswith('ecvef'):
        v = {'ecvef_w': ('َا', 'ُ', 'ُو', 'ُ', 'ُ'), 'ecvef_y': ('َا', 'ِ', 'ِي', 'ِ', 'ِ'), 'ecvef_a': ('َا', 'ِ', 'َا', 'َ', 'َ')}[tip]
        # alime ecvefinin meçhûl mâzîsi de «خِيفَ»
        mzL, mzS = f + v[0] + l, f + v[1] + l          # قَال / قُل
        muL, muS = f + v[2] + l, f + v[3] + l          # قُول / قُل
        o['mazi'] = lst(lambda si: (mzL + MAZI[si]) if si <= 5 else (mzS + MAZI[si]))
        o['muz'] = lst(lambda si: PRE[si] + F + ((muS if si in (6, 12) else muL) + MERFU[si]))
        o['lan'] = lst(lambda si: 'لَنْ ' + PRE[si] + F + ((muS if si in (6, 12) else muL) + MANSUB[si]))
        o['lam'] = lst(lambda si: 'لَمْ ' + PRE[si] + F + ((muS if si in KISA else muL) + MECZUM[si]))
        o['emr'] = [(si, (muS if si in KISA else muL) + MECZUM[si]) for si in HZ]
        o['maziM'] = lst(lambda si: (f + 'ِي' + l + MAZI[si]) if si <= 5 else (f + 'ِ' + l + MAZI[si]))
        o['muzM'] = lst(lambda si: PRE[si] + D + ((f + 'َ' + l if si in (6, 12) else f + 'َا' + l) + MERFU[si]))
        o['fail'] = f + 'َائِ' + l + 'ٌ'
        o['meful'] = 'مَ' + f + ('ُو' if a == 'و' else 'ِي') + l + 'ٌ'
    elif tip.startswith('nakis') or tip.startswith('lefif'):
        t = {'nakis_w': ('w', 'w', D), 'nakis_y': ('y', 'y', Ki), 'nakis_a': ('i', 'a', F), 'lefif_m': ('y', 'y', Ki), 'lefif_f': ('y', 'y', Ki)}[tip]
        mz = f + F + a                                  # دَع
        mu = (a if tip == 'lefif_f' else f + S + a)     # دْع / ق
        o['mazi'] = [(si, mz + NM[t[0]][si - 1]) for si in ALL]
        o['muz'] = [(si, PRE[si] + F + mu + NU[t[1]][si - 1]) for si in ALL]
        o['lan'] = [(si, 'لَنْ ' + PRE[si] + F + mu + NN[t[1]][si - 1]) for si in ALL]
        o['lam'] = [(si, 'لَمْ ' + PRE[si] + F + mu + NC[t[1]][si - 1]) for si in ALL]
        hz = {'nakis_w': 'اُ', 'nakis_y': 'اِ', 'nakis_a': 'اِ', 'lefif_m': 'اِ', 'lefif_f': ''}[tip]
        o['emr'] = [(si, hz + mu + NC[t[1]][si - 1]) for si in HZ]
        o['maziM'] = [(si, f + D + a + NMM[si - 1]) for si in ALL]
        o['muzM'] = [(si, PRE[si] + D + (a if tip == 'lefif_f' and False else f + S + a) + NU['a'][si - 1]) for si in ALL]
        o['fail'] = f + 'َا' + a + 'ٍ'
        o['meful'] = 'مَ' + f + S + a + ('ُوٌّ' if tip == 'nakis_w' else 'ِيٌّ')
    elif tip.startswith('misal'):
        dus = tip == 'misal_w'
        mz = f + F + a + ('َ' if dus else 'ِ') + l
        mu = (a + 'ِ' + l) if dus else (f + S + a + 'َ' + l)
        o['mazi'] = [(si, mz + MAZI[si][1:] if MAZI[si][0] == F else mz + MAZI[si]) for si in ALL]
        o['mazi'] = [(si, (mz[:-1] if False else mz) + MAZI[si]) for si in ALL]
        o['mazi'] = [(si, f + F + a + ('َ' if dus else 'ِ') + l + MAZI[si]) for si in ALL]
        o['muz'] = lst(lambda si: PRE[si] + F + mu + MERFU[si])
        o['lan'] = lst(lambda si: 'لَنْ ' + PRE[si] + F + mu + MANSUB[si])
        o['lam'] = lst(lambda si: 'لَمْ ' + PRE[si] + F + mu + MECZUM[si])
        o['emr'] = [(si, (mu if dus else 'اِي' + a + 'َ' + l) + MECZUM[si]) for si in HZ]
        o['maziM'] = lst(lambda si: f + D + a + Ki + l + MAZI[si])
        o['muzM'] = lst(lambda si: PRE[si] + D + 'و' + a + 'َ' + l + MERFU[si])
        o['fail'] = f + 'َا' + a + 'ِ' + l + 'ٌ'
        o['meful'] = 'مَ' + f + S + a + 'ُو' + l + 'ٌ'
    elif tip.startswith('muzaaf'):
        uv = {'muzaaf_u': D, 'muzaaf_i': Ki, 'muzaaf_a': F}[tip]; mzv = Ki if tip == 'muzaaf_a' else F
        mzI, mzU = f + F + a + SH, f + F + a + mzv + a          # مَدّ / مَدَد
        muI, muU = f + uv + a + SH, f + S + a + uv + a          # مُدّ / مْدُد
        def ek(I, U, suf, cz=False):
            if suf[0] == S and len(suf) > 1: return U + suf
            if suf == S: return I + (F if cz else '')
            return I + suf
        o['mazi'] = lst(lambda si: ek(mzI, mzU, MAZI[si]))
        o['muz'] = lst(lambda si: PRE[si] + F + ek(muI, muU, MERFU[si]))
        o['lan'] = lst(lambda si: 'لَنْ ' + PRE[si] + F + ek(muI, muU, MANSUB[si]))
        o['lam'] = lst(lambda si: 'لَمْ ' + PRE[si] + F + ek(muI, muU, MECZUM[si], True))
        o['emr'] = [(si, (('اُ' if uv == D else 'اِ') if MECZUM[si][0] == S and len(MECZUM[si]) > 1 else '') + ek(muI, muU, MECZUM[si], True)) for si in HZ]
        o['maziM'] = lst(lambda si: ek(f + D + a + SH, f + D + a + Ki + a, MAZI[si]))
        o['muzM'] = lst(lambda si: PRE[si] + D + ek(f + F + a + SH, f + S + a + F + a, MERFU[si]))
        o['fail'] = f + 'َا' + a + SH + 'ٌ'
        o['meful'] = 'مَ' + f + S + a + 'ُو' + l + 'ٌ'
    elif tip.startswith('mehmuz'):
        uv = {'mehmuz_f': D, 'mehmuz_a': F, 'mehmuz_l': F}[tip]
        mz = f + F + a + F + l
        mu = f + S + a + uv + l
        o['mazi'] = lst(lambda si: mz + MAZI[si])
        o['muz'] = lst(lambda si: PRE[si] + F + mu + MERFU[si])
        o['lan'] = lst(lambda si: 'لَنْ ' + PRE[si] + F + mu + MANSUB[si])
        o['lam'] = lst(lambda si: 'لَمْ ' + PRE[si] + F + mu + MECZUM[si])
        hz = 'اُ' if uv == D else 'اِ'
        o['emr'] = [(si, hz + mu + MECZUM[si]) for si in HZ]
        o['maziM'] = lst(lambda si: f + D + a + Ki + l + MAZI[si])
        o['muzM'] = lst(lambda si: PRE[si] + D + f + S + a + F + l + MERFU[si])
        o['fail'] = f + 'َا' + a + 'ِ' + l + 'ٌ'
        o['meful'] = 'مَ' + f + S + a + 'ُو' + l + 'ٌ'
        if tip == 'mehmuz_f':   # «أَأْخُذُ ← آخُذُ», emir «خُذْ» (yalnız أخذ أكل أمر)
            o['muz'] = [(si, x.replace('أَأْ', 'آ')) for si, x in o['muz']]
            o['lan'] = [(si, x.replace('أَأْ', 'آ')) for si, x in o['lan']]
            o['lam'] = [(si, x.replace('أَأْ', 'آ')) for si, x in o['lam']]
            if k in ('أخذ', 'أكل', 'أمر'): o['emr'] = [(si, x[4:]) for si, x in o['emr']]
            else: o['emr'] = [(si, 'اُو' + x[4:]) for si, x in o['emr']]
            o['fail'] = 'آ' + o['fail'][3:]
    o = {key: ([(si, hemze(x)) for si, x in v] if isinstance(v, list) else hemze(v)) for key, v in o.items()}
    return o

HR = 'ًٌٍَُِّْ'
def hemze(s):
    """orta ve sondaki hemzenin yazılışı: sonda önceki harekeye göre (أ ؤ ئ, sâkin/med sonrası ء); ortada kendi veya önceki kesre → ئ, damme → ؤ"""
    out = list(s)
    for i, ch in enumerate(s):
        if ch != 'أ' or i == 0 or s[i - 1] == ' ': continue
        j = i + 1; kendi = ''
        while j < len(s) and s[j] in HR:
            if s[j] in 'َُِْ': kendi = s[j]
            j += 1
        son = j >= len(s) or s[j] == ' '
        p = i - 1
        while p >= 0 and s[p] in HR: p -= 1
        onc = ''.join(c for c in s[p + 1:i] if c in 'َُِْ')
        prev = s[p] if p >= 0 else ''
        if son:
            if prev in 'اوي' and onc in ('', S): out[i] = 'ء'
            elif onc == Ki: out[i] = 'ئ'
            elif onc == D: out[i] = 'ؤ'
            elif onc == S: out[i] = 'ء'
        else:
            if kendi == Ki or onc == Ki: out[i] = 'ئ'
            elif kendi == D or onc == D: out[i] = 'ؤ'
    return ''.join(out)

if __name__ == '__main__':
    for t, (ad, k, b, q) in TIP.items():
        c = cekM(t, k)
        g = lambda key, i: dict(c[key])[i]
        print(f'{ad:28}', g('mazi', 1), g('mazi', 3), g('mazi', 6), g('mazi', 13), '|', g('muz', 1), g('muz', 3), g('muz', 6), g('muz', 10), '|', g('lam', 1), g('lam', 3), '|',
              g('emr', 7), g('emr', 9), g('emr', 10), g('emr', 12), '|', g('maziM', 1), g('muzM', 1), c['fail'], c['meful'])

KOKM = {  # tip: [(kök, mânâ)]
 'ecvef_w': [('قول', 'demek'), ('كون', 'olmak'), ('قوم', 'kalkmak'), ('صوم', 'oruç tutmak'), ('عود', 'dönmek'), ('فوز', 'kazanmak'), ('زور', 'ziyaret etmek'), ('لوم', 'kınamak')],
 'ecvef_y': [('بيع', 'satmak'), ('سير', 'yürümek'), ('طير', 'uçmak'), ('عيش', 'yaşamak'), ('زيد', 'artırmak'), ('كيل', 'ölçmek'), ('ميل', 'meyletmek'), ('غيب', 'kaybolmak')],
 'ecvef_a': [('خوف', 'korkmak'), ('نوم', 'uyumak'), ('هيب', 'heybet duymak'), ('نيل', 'ulaşmak')],
 'nakis_w': [('دعو', 'çağırmak'), ('غزو', 'savaşmak'), ('تلو', 'okumak'), ('عفو', 'affetmek'), ('نجو', 'kurtulmak'), ('رجو', 'ummak')],
 'nakis_y': [('رمي', 'atmak'), ('هدي', 'yol göstermek'), ('بني', 'bina etmek'), ('جري', 'akmak'), ('قضي', 'hükmetmek'), ('كفي', 'yetmek'), ('مشي', 'yürümek'), ('سقي', 'sulamak')],
 'nakis_a': [('خشي', 'korkmak'), ('رضي', 'razı olmak'), ('بقي', 'kalmak'), ('نسي', 'unutmak'), ('لقي', 'karşılaşmak'), ('عمي', 'kör olmak')],
 'misal_w': [('وعد', 'vaat etmek'), ('وصل', 'ulaşmak'), ('وزن', 'tartmak'), ('وقف', 'durmak'), ('وجد', 'bulmak'), ('ولد', 'doğurmak'), ('وصف', 'nitelemek')],
 'misal_a': [('وجل', 'korkmak'), ('وجع', 'ağrımak')],
 'lefif_m': [('طوي', 'dürmek'), ('روي', 'rivayet etmek'), ('شوي', 'kızartmak'), ('لوي', 'bükmek'), ('هوي', 'düşmek')],
 'lefif_f': [('وقي', 'korumak'), ('وعي', 'kavramak'), ('وفي', 'vefa etmek'), ('وشي', 'nakşetmek')],
 'muzaaf_u': [('مدد', 'uzatmak'), ('ردد', 'geri çevirmek'), ('شدد', 'sıkmak'), ('عدد', 'saymak'), ('حلل', 'çözmek'), ('شقق', 'yarmak')],
 'muzaaf_i': [('فرر', 'kaçmak'), ('خفف', 'hafif olmak'), ('عزز', 'aziz olmak'), ('قلل', 'az olmak'), ('ضلل', 'sapmak'), ('حقق', 'hak olmak')],
 'muzaaf_a': [('عضض', 'ısırmak'), ('مسس', 'dokunmak'), ('ظلل', 'durmak, kalmak')],
 'mehmuz_f': [('أخذ', 'almak'), ('أكل', 'yemek'), ('أمر', 'emretmek'), ('أفل', 'batmak')],
 'mehmuz_a': [('سأل', 'sormak'), ('جأر', 'yalvarmak')],
 'mehmuz_l': [('قرأ', 'okumak'), ('بدأ', 'başlamak'), ('ملأ', 'doldurmak'), ('نشأ', 'yetişmek'), ('ذرأ', 'yaratmak')],
}
