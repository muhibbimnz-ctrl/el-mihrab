"""Şerhlerdeki çekimleri üreten ve denetleyen motor (sarf.py + mutel.py + mezîd mu‘teller).
cek(tip, kök) → {'mazi','maziM','muz','muzM','lan','lanM','lam','lamM','emr','sakile','sakileM','hafife','hafifeM','emr_s','emr_h': [(sîga no, şekil)], 'fail','meful','masdar'}
tip: nasara daraba fetaha alime hasune hasibe (sahih) · mutel.TIP adları (ecvef_w, nakis_y, lefif_m, muzaaf_u, mehmuz_f, misal_w …)
     · sarf.B adları (ifal, tefil, mufaale … falele, tefalul …) ve selka/teselka/islenka · mezîd mu‘teller: <bâb>_e ecvef, _n nâkıs, _z muzâ‘af, _m misâl
Kullanım: python3 tools/medreseler/cekim.py goster ifal_e قوم      → bütün çekim
          python3 tools/medreseler/cekim.py denet <kitap>          → tablolardaki ve «…» içindeki fiillerden motorun üretmediklerini yazar
Kitap dosyasında kullanılan kökler: "# kok: tip kök; tip kök" satırı (# ile başlayan satır derleyicide atlanır)."""
import sys, os, re, glob
KOKY = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(KOKY, 'tools', 'calisma'))
import sarf, mutel
F, Ki, D, S, SH = 'َ', 'ِ', 'ُ', 'ْ', 'ّ'
ALL = list(range(1, 15)); HZ = [7, 8, 9, 10, 11, 12]
SG = [None, 'o (erkek)', 'o ikisi (erkek)', 'onlar (erkek)', 'o (kadın)', 'o ikisi (kadın)', 'onlar (kadın)', 'sen (erkek)', 'siz ikiniz (erkek)', 'siz (erkek)', 'sen (kadın)', 'siz ikiniz (kadın)', 'siz (kadın)', 'ben', 'biz']
AD = dict(mazi='Mâzî ma‘lûm', maziM='Mâzî meçhûl', muz='Muzâri‘ ma‘lûm', muzM='Muzâri‘ meçhûl', lan='Lenli nefiy', lanM='Lenli nefiy meçhûl', lam='Cahd (lem)', lamM='Cahd meçhûl', lamma='Cahd-ı müstağrak (lemmâ)', lammaM='Cahd-ı müstağrak meçhûl',
          ma='Mâzî menfî', maM='Mâzî menfî meçhûl', la='Nefy-i hâl', laM='Nefy-i hâl meçhûl', emr='Emr-i hâzır', emrg='Emr-i gâib', emrgM='Emr-i gâib meçhûl', nehy='Nehy', nehyM='Nehy meçhûl', sakile='Nûn-ı sakîle ile', sakileM='Nûn-ı sakîle, meçhûl', hafife='Nûn-ı hafîfe ile', hafifeM='Nûn-ı hafîfe, meçhûl', emr_s='Emir, sakîle ile', emr_h='Emir, hafîfe ile')
NM, NU, NN, NC, NMM = mutel.NM, mutel.NU, mutel.NN, mutel.NC, mutel.NMM
PRE, MAZI, MERFU, MANSUB, MECZUM, KISA = mutel.PRE, mutel.MAZI, mutel.MERFU, mutel.MANSUB, mutel.MECZUM, mutel.KISA
def bir(st, e):
    """gövde + ek; kök nûn/tâ ile biterse ekin sâkininden sonraki aynı harfle idgam (كُنَّ، مُتُّ)"""
    if e[:1] == S and len(e) > 1 and st[-1] == e[1] and e[1] in 'نت': return st + SH + e[2:]
    return st + e
def govde(mzL, mzS, muL, muS, pv, mML, mMS, uML, uMS, x, z=0):
    """sahih/ecvef (z=0) ve muzâ‘af (z=1) gövdelerden çekim"""
    o = {}
    mz = lambda L, K: [(i, bir(L if MAZI[i][0] != S else K, MAZI[i])) for i in ALL]
    ku = lambda i, e: (i in (6, 12)) or (not z and e == S)
    mu = lambda L, K, E, p, bas='': [(i, bas + PRE[i] + p + (L + F if z and E[i] == S else bir(K if ku(i, E[i]) else L, E[i]))) for i in ALL]
    o['mazi'] = mz(mzL, mzS); o['muz'] = mu(muL, muS, MERFU, pv); o['lan'] = mu(muL, muS, MANSUB, pv, 'لَنْ '); o['lam'] = mu(muL, muS, MECZUM, pv, 'لَمْ ')
    if mML: o['maziM'] = mz(mML, mMS); o['muzM'] = mu(uML, uMS, MERFU, D); o['lanM'] = mu(uML, uMS, MANSUB, D, 'لَنْ '); o['lamM'] = mu(uML, uMS, MECZUM, D, 'لَمْ ')
    o['emr'] = [(i, x(i in (12,) and z) + (muL + F if z and MECZUM[i] == S else bir(muS if ku(i, MECZUM[i]) else muL, MECZUM[i]))) for i in HZ]
    return o
def nakis(mz, mt, mu, ut, pv, mM, uM, x):
    o = {'mazi': [(i, mz + NM[mt][i-1]) for i in ALL], 'muz': [(i, PRE[i] + pv + mu + NU[ut][i-1]) for i in ALL], 'lan': [(i, 'لَنْ ' + PRE[i] + pv + mu + NN[ut][i-1]) for i in ALL],
         'lam': [(i, 'لَمْ ' + PRE[i] + pv + mu + NC[ut][i-1]) for i in ALL], 'emr': [(i, x(0) + mu + NC[ut][i-1]) for i in HZ]}
    if mM: o.update(maziM=[(i, mM + NMM[i-1]) for i in ALL], muzM=[(i, PRE[i] + D + uM + NU['a'][i-1]) for i in ALL], lanM=[(i, 'لَنْ ' + PRE[i] + D + uM + NN['a'][i-1]) for i in ALL], lamM=[(i, 'لَمْ ' + PRE[i] + D + uM + NC['a'][i-1]) for i in ALL])
    return o
SAHIH = {'nasara': (F, D), 'daraba': (F, Ki), 'fetaha': (F, F), 'alime': (Ki, F), 'hasune': (D, D), 'hasibe': (Ki, Ki)}
def sahih(b, k):
    m, u = SAHIH[b]; f, a, l = k
    mz, mu = f+F+a+m+l, f+S+a+u+l; mM, uM = f+D+a+Ki+l, f+S+a+F+l
    o = govde(mz, mz, mu, mu, F, mM, mM, uM, uM, lambda z: 'اُ' if u == D else 'اِ')
    o['fail'] = f+F+'ا'+a+Ki+l+'ٌ'; o['meful'] = 'مَ'+f+S+a+D+'و'+l+'ٌ'; return o
W = lambda v: lambda z: v
def mezid(b, t, k):
    f, a, l = k; o = None
    # ön: mâzî başı, muzâri‘ başı (muzâraat harfinden sonra), meçhûl mâzî başı, harekesi
    if t == 'e':
        P = {'ifal': ('أَ'+f, f, D, 'أُ'+f, 'أَ', Ki, 'إِ'+f+'َا'+l+'َةً'), 'istifal': ('اِسْتَ'+f, 'سْتَ'+f, F, 'اُسْتُ'+f, 'اِ', Ki, 'اِسْتِ'+f+'َا'+l+'َةً'),
             'infial': ('اِنْ'+f, 'نْ'+f, F, 'اُنْ'+f, 'اِ', F, 'اِنْ'+f+'ِيَا'+l+'ًا'), 'iftial': ('اِ'+f+'ْت', f+'ْت', F, 'اُ'+f+'ْت', 'اِ', F, 'اِ'+f+'ْتِيَا'+l+'ًا')}[b]
        uz, kz = ('ِي', Ki) if P[5] == Ki else ('َا', F)
        o = govde(P[0]+'َا'+l, P[0]+F+l, P[1]+uz+l, P[1]+kz+l, P[2], P[3]+'ِي'+l, P[3]+Ki+l, P[1]+'َا'+l, P[1]+F+l, W(P[4]))
        o['masdar'] = [P[6]]; o['fail'] = 'مُ'+P[1]+uz+l+'ٌ'; o['meful'] = 'مُ'+P[1]+'َا'+l+'ٌ'
    elif t == 'n':
        A = {'ifal': ('أَ'+f+S+a, f+S+a, D, 'أُ'+f+S+a, 'أَ', 'y', 'إِ'+f+S+a+'َاءً'), 'tefil': (f+F+a+SH, f+F+a+SH, D, f+D+a+SH, '', 'y', 'تَ'+f+S+a+'ِيَةً'), 'mufaale': (f+'َا'+a, f+'َا'+a, D, f+'ُو'+a, '', 'y', 'مُ'+f+'َا'+a+'َاةً'),
             'infial': ('اِنْ'+f+F+a, 'نْ'+f+F+a, F, 'اُنْ'+f+D+a, 'اِ', 'y', 'اِنْ'+f+Ki+a+'َاءً'), 'iftial': ('اِ'+f+'ْتَ'+a, f+'ْتَ'+a, F, 'اُ'+f+'ْتُ'+a, 'اِ', 'y', 'اِ'+f+'ْتِ'+a+'َاءً'), 'istifal': ('اِسْتَ'+f+S+a, 'سْتَ'+f+S+a, F, 'اُسْتُ'+f+S+a, 'اِ', 'y', 'اِسْتِ'+f+S+a+'َاءً'),
             'tefaul': ('تَ'+f+F+a+SH, 'تَ'+f+F+a+SH, F, 'تُ'+f+D+a+SH, '', 'a', 'تَ'+f+F+a+SH+'ِيًا'), 'tefaaul': ('تَ'+f+'َا'+a, 'تَ'+f+'َا'+a, F, 'تُ'+f+'ُو'+a, '', 'a', 'تَ'+f+'َا'+a+'ِيًا')}[b]
        o = nakis(A[0], 'y', A[1], A[5], A[2], A[3], A[1], W(A[4])); o['masdar'] = [A[6]]; o['fail'] = 'مُ'+A[1]+'ٍ'; o['meful'] = 'مُ'+A[1]+'ًى'
    elif t == 'z':
        Z = {'ifal': ('أَ'+f, f, D, 'أُ'+f, 'أَ', Ki, S, 'إِ'+f+S+a+'َا'+a+'ًا'), 'istifal': ('اِسْتَ'+f, 'سْتَ'+f, F, 'اُسْتُ'+f, 'اِ', Ki, S, 'اِسْتِ'+f+S+a+'َا'+a+'ًا')}
        if b in Z:
            A = Z[b]; o = govde(A[0]+F+a+SH, A[0]+S+a+F+a, A[1]+A[5]+a+SH, A[1]+S+a+A[5]+a, A[2], A[3]+Ki+a+SH, A[3]+S+a+Ki+a, A[1]+F+a+SH, A[1]+S+a+F+a, W(A[4]), 1); g, h = A[1]+Ki+a+SH, A[1]+F+a+SH; ms = A[7]
        else:
            A = {'infial': ('اِنْ'+f+F+a, 'نْ'+f+F+a, F, 'اُنْ'+f+D+a, 'اِ', 'اِنْ'+f+Ki+a+'َا'+a+'ًا', F), 'iftial': ('اِ'+f+'ْتَ'+a, f+'ْتَ'+a, F, 'اُ'+f+'ْتُ'+a, 'اِ', 'اِ'+f+'ْتِ'+a+'َا'+a+'ًا', F),
                 'mufaale': (f+'َا'+a, f+'َا'+a, D, f+'ُو'+a, '', 'مُ'+f+'َا'+a+SH+'َةً', Ki), 'tefaaul': ('تَ'+f+'َا'+a, 'تَ'+f+'َا'+a, F, 'تُ'+f+'ُو'+a, '', 'تَ'+f+'َا'+a+SH+'ًا', F)}[b]
            u = Ki if b != 'tefaaul' else F
            o = govde(A[0]+SH, A[0]+F+a, A[1]+SH, A[1]+u+a, A[2], A[3]+SH, A[3]+Ki+a, A[1]+SH, A[1]+F+a, W(A[4]), 1); g = h = A[1]+SH; ms = A[5]
        o['masdar'] = [ms]; o['fail'] = 'مُ'+g+'ٌ'; o['meful'] = 'مُ'+h+'ٌ'
    elif t == 'm':
        if b == 'ifal': y = f == 'ي'; g = a+Ki+l; o = govde('أَ'+f+S+a+F+l, 'أَ'+f+S+a+F+l, 'و'+S*y+(S if not y else '')+g if 0 else 'و'+(S if y else S)+g, 'و'+S+g, D, 'أُو'+a+Ki+l, 'أُو'+a+Ki+l, 'و'+S+a+F+l, 'و'+S+a+F+l, W('أَ')); o['emr'] = [(i, 'أَ'+f+S+x[3+1:]) for i, x in o['emr']]; o['masdar'] = ['إِي'+a+'َا'+l+'ًا']; o['fail'] = 'مُو'+a+Ki+l+'ٌ'; o['meful'] = 'مُو'+a+F+l+'ٌ'
        elif b == 'iftial': o = govde('اِتَّ'+a+F+l, 'اِتَّ'+a+F+l, 'تَّ'+a+Ki+l, 'تَّ'+a+Ki+l, F, 'اُتُّ'+a+Ki+l, 'اُتُّ'+a+Ki+l, 'تَّ'+a+F+l, 'تَّ'+a+F+l, W('اِ')); o['masdar'] = ['اِتِّ'+a+'َا'+l+'ًا']; o['fail'] = 'مُتَّ'+a+Ki+l+'ٌ'; o['meful'] = 'مُتَّ'+a+F+l+'ٌ'
        elif b == 'istifal': o = sarf.cek(b, k); o = {x: v for x, v in o.items() if x != 'nehy'}; o['masdar'] = ['اِسْتِي'+a+'َا'+l+'ًا']
    return o
def tekid(L, h=0):
    """mansûb şekillerden nûn-ı sakîle (h=0) veya hafîfe (h=1); hafîfe tesniyelere ve cem‘-i müennese gelmez"""
    r = []
    for i, x in L:
        if i in (2, 5, 8, 11, 6, 12):
            if h: continue
            y = x + 'نِّ' if i not in (6, 12) else x + 'انِّ'
        elif i in (3, 9): y = x[:-3] + 'وُنَّ' if x.endswith('َوْا') else x[:-2] + 'نَّ'
        elif i == 10: y = x[:-1] + 'ِنَّ' if x.endswith('َيْ') else x[:-1] + 'نَّ'
        else: y = x[:-1] + 'يَنَّ' if x.endswith('ى') else x + 'نَّ'
        r.append((i, y[:-3] + 'ن' + S if h and y.endswith('نَّ') or h and y.endswith('ن' + SH + F) else y))
    return r
def cek(tip, k):
    if tip in SAHIH: o = sahih(tip, k)
    elif tip in mutel.TIP: o = mutel.cekM(tip, k)
    elif tip in sarf.B: o = sarf.cek2(tip, k); o.pop('nehy', None)
    elif tip in sarf.NAKIS: o = sarf.cekN(tip, k)
    else: b, t = tip.rsplit('_', 1); o = mezid(b, t, k); assert o, tip
    if tip not in sarf.NAKIS:
        if 'muzM' in o and 'lanM' not in o:   # meçhûl mansûb ve meczûm: ma‘lûmun ekleri meçhûl gövdeye
            if tip.split('_')[0] in ('nakis', 'lefif'):
                y = [x[2:] for _, x in o['muzM']]; g = y[0][:-2]
                o['lanM'] = [(i, 'لَنْ ' + PRE[i] + D + g + NN['a'][i-1]) for i in ALL]; o['lamM'] = [(i, 'لَمْ ' + PRE[i] + D + g + NC['a'][i-1]) for i in ALL]
            else:
                E = lambda x, i: x[:-len(MERFU[i])]
                z = tip.split('_')[0] == 'muzaaf'; ec = tip.startswith('ecvef'); d = dict(o['muzM']); kis = E(d[6], 6) if d[6].endswith(MERFU[6]) else d[6][:-2]
                o['lanM'] = [(i, 'لَنْ ' + (x if i in (6, 12) else E(x, i) + MANSUB[i])) for i, x in o['muzM']]
                o['lamM'] = [(i, 'لَمْ ' + (x if i in (6, 12) else E(x, i) + F if z and MECZUM[i] == S else PRE[i] + kis[1:] + S if ec and MECZUM[i] == S else E(x, i) + MECZUM[i])) for i, x in o['muzM']]
        c = lambda L, n: [(i, x[len(n):]) for i, x in L]
        for M in ('', 'M'):
            if 'lan' + M not in o: continue
            m, j = c(o['lan'+M], 'لَنْ '), c(o['lam'+M], 'لَمْ ')
            o['lamma'+M] = [(i, 'لَمَّا ' + x) for i, x in j]; o['nehy'+M] = [(i, 'لَا ' + x) for i, x in j]; o['emrg'+M] = [(i, 'لِ' + x) for i, x in j if M or i not in HZ]
            o['ma'+M] = [(i, 'مَا ' + x) for i, x in o['mazi'+M]]; o['la'+M] = [(i, 'لَا ' + x) for i, x in o['muz'+M]]
            o['sakile'+M] = [(i, 'لَ' + x) for i, x in tekid(m)]; o['hafife'+M] = [(i, 'لَ' + x) for i, x in tekid(m, 1)]
        m = dict(c(o['lan'], 'لَنْ ')); e8 = dict(o['emr'])[8]; r8 = m[8][2:]
        if e8.endswith(r8):
            X = e8[:len(e8)-len(r8)]; Y = dict(o['emr'])[12]; R = Y[:len(Y)-len(m[12][2:])] if Y.endswith(m[12][2:]) else X
            t = [(i, (R if i == 12 else X) + m[i][2:]) for i in HZ]; o['emr_s'] = tekid(t); o['emr_h'] = tekid(t, 1)
    n = lambda s: s.replace('أَأْ', 'آ').replace('أُأْ', 'أُو').replace('ُوْ', 'ُو')
    return {a: ([(i, n(x)) for i, x in v] if isinstance(v, list) and v and isinstance(v[0], tuple) else v) for a, v in o.items()}
def tablo(tip, k, ks):
    c = cek(tip, k); ks = [x.strip() for x in ks.split(',')]; S_ = [i for i in ALL if any(i in dict(c[x]) for x in ks)]
    return [['Sîga'] + [AD[x] for x in ks]] + [[SG[i]] + [dict(c[x]).get(i, '-') for x in ks] for i in S_]
def sade(s): return re.sub('[\u0651]([\u064e-\u0650])', lambda m: m[1] + '\u0651', s)   # şedde-hareke sırası bir olsun
norm = lambda s: ''.join(sorted_h(s))
def sorted_h(s): return re.sub('[\u064b-\u0652]+', lambda m: ''.join(sorted(m[0])), s.replace('ٱ', 'ا'))
def denet(k):
    U = set(); T = []
    for f in sorted(glob.glob(f'{KOKY}/tools/medreseler/serh/{k}[0-9].txt')):
        for no, l in enumerate(open(f, encoding='utf8'), 1):
            if l.startswith('# kok:'):
                for x in l[6:].split(';'):
                    if x.strip():
                        t, r = x.split()
                        for v in cek(t, r).values():
                            for y in (v if isinstance(v, list) else [v]):
                                y = y[1] if isinstance(y, tuple) else y
                                if y: U.update(sorted_h(w) for w in [y] + y.split())
            elif l[0] in '|': T.append((f, no, l, 0))
            elif '«' in l or l.startswith(('or:', 'w:')): T.append((f, no, l, 1))
    kotu = {}
    for f, no, l, m in T:
        if m and l.startswith(('or:', 'w:', 'p:', 'b:')): continue
        for g in ([l] if not m else re.findall('«([^»]*)»', l)):
            for w in re.findall('[\u0621-\u064a\u064b-\u0652\u0670\u0671]+', g):
                if len(re.sub('[^\u0621-\u064a]', '', w)) < 3 or not re.search('[\u064b-\u0652]', w): continue
                if sorted_h(w) not in U: kotu.setdefault(w, f'{os.path.basename(f)}:{no}{"" if m else " TABLO"}')
    for w, y in kotu.items(): print(w, y)
    print(len(U), 'şekil üretildi;', len(kotu), 'kelime motorun dışında (isim, sahih misal, kaide dışı veya YANLIŞ: her birine gözle bak)')
if __name__ == '__main__':
    if sys.argv[1] == 'goster':
        c = cek(sys.argv[2], sys.argv[3])
        for a, v in c.items(): print(a, ' '.join(x[1] if isinstance(x, tuple) else x for x in v) if isinstance(v, list) else v)
    else: denet(sys.argv[2])
