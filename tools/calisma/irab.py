"""İ‘râb denetimi (tools/calisma içinden).
1) Tutarlılık: i‘râb ↔ alâmet ↔ görev (her cümle için).
2) Kur’an: künyeli cümlede (ör. "2:195") parça âyette var mı; her kelimenin yazılan i‘râbı
   data/morph’taki hâl/kip etiketiyle (NOM/ACC/GEN, MOOD:IND/SUBJ/JUS) tutuyor mu.
Cümle: {"c": metin, "q": "s:a" | None, "k": [[kelime, görev, i‘râb, alâmet, âmil, not], …]}
Kullanım:  python3 irab.py serh_avamil1.txt …   (şerh kaynakları)
           python3 irab.py --json ../../data/kitap/calisma/avamil.json
"""
import json, re, sys, os
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../')
DIAK = re.compile('[ؐ-ًؚ-ٰٟۖ-ۭـ]')
def sk(s):
    """iskelet: hareke, hemze, elif, boşluk ve noktalama yok"""
    s = DIAK.sub('', s)
    s = re.sub(r'[أإآٱءؤئاىيو\s﴿﴾«»(),.،؛:!؟\-–…]', '', s).replace('ة', 'ه')
    return re.sub(r'(.)\1+', r'\1', s)

def hal(ir):
    """i‘râb metninden beklenen hâl: R N C J veya None (mebnî, mahalli yok)"""
    t = ir.lower()
    if 'lafzen' in t: t = t[t.index('lafzen'):]
    bul = [(t.find(a), b) for a, b in (('merfû', 'R'), ('mansûb', 'N'), ('mecrûr', 'C'), ('meczûm', 'J')) if a in t]
    return min(bul)[1] if bul else None
ALAMET = {'R': ('damme', 'vâv', 'elif', 'nûnun sübûtu', 'nûn'), 'N': ('fetha', 'kesra', 'elif', 'yâ', 'nûnun hazfi'),
          'C': ('kesra', 'fetha', 'yâ'), 'J': ('sükûn', 'hazf', 'nûnun hazfi')}
def gorev_hal(g):
    g = g.lower().replace('ism-i mef‘ûl', '').replace('ism-i fâil', '')
    if 'muzâfun ileyh' in g or 'muzâf ileyh' in g or (g.startswith('mecrûr') and 'câr-mecrûr' not in g): return 'C'
    if any(x in g for x in ('câr-mecrûr', 'şibh', 'sıfat', 'na‘t', 'atf', 'ma‘tûf', 'bedel', 'te’kîd', 'tekid', 'müstesnâ', 'münâdâ', 'cümle', 'şibh-i cümle', 'mahzûf', 'harf', 'edat', 'zamir-i şe’n')): return None
    if re.search(r'(inne|enne|keenne|lâkinne|leyte|lealle|lâ-yı nefy-i cins|lâ[- ]nâfiye li’l-cins)[^ ]* ismi', g): return 'N'
    if re.search(r'(kâne|nâkıs|leyse|sâra|asbaha|emsâ|adhâ|zalle|bâte|zâle|dâme|berihe|fetie|infekke|mâ-yı hicâziyye|leyse’ye benzeyen|lâ \(leyse\)|mâ \(leyse\)|asâ|kâde|kerebe|evşeke|mukârebe)[^ ]* haberi', g): return 'N'
    if re.search(r'(kâne|nâkıs|leyse|sâra|asbaha|emsâ|adhâ|zalle|bâte|zâle|dâme|berihe|fetie|infekke|leyse’ye benzeyen|asâ|kâde|kerebe|evşeke|mukârebe)[^ ]* ismi', g): return 'R'
    if re.search(r'(inne|enne|keenne|lâkinne|leyte|lealle)[^ ]* haberi', g): return 'R'
    if 'mef‘ûl' in g or g.startswith('hâl') or 'temyîz' in g: return 'N'
    if 'mecrûr' in g or 'muzâfun ileyh' in g or 'muzâf ileyh' in g: return 'C'
    if 'nâib-i fâil' in g or g.startswith('fâil') or 'mübtedâ' in g or g.startswith('haber'): return 'R'
    if 'şart fiili' in g or 'cevâb' in g or 'cezâ' in g: return 'J'
    return None

def tutarlilik(C, yer):
    U = []
    for k in C['k']:
        kel, gor, ir, al = (k + ['', '', '', ''])[:4]
        h = hal(ir); a = al.lower()
        if gor.startswith(('fiil-i mâzî', 'nâkıs fiil (mâzî')) and al and 'sükûn' not in al and re.search(r'ْ(تُ|تَ|تِ|تُمْ|تُمُ|تُمَا|تُنَّ|نَا|نَ)$', kel): U.append(f'{yer}: «{kel}» mâzî, bitişik merfû‘ zamirle sükûn üzere olmalı; yazılan “{al}”')
        mahal = 'mahall' in ir.lower() or 'mebnî' in ir.lower() and 'mahall' in ir.lower()
        if h and not mahal and a and not any(x in a for x in ALAMET[h]):
            U.append(f'{yer}: «{kel}» i‘râbı {ir} ama alâmet “{al}”')
        if 'mebnî' in ir.lower() and not mahal and any(x in a for x in ('takdîr',)):
            U.append(f'{yer}: «{kel}» mebnî ama alâmet takdîrî denmiş')
        gh = gorev_hal(gor)
        if gh and h and gh != h and 'lafzen' not in ir.lower():
            U.append(f'{yer}: «{kel}» görevi “{gor}” → beklenen {gh}, yazılan {ir}')
    return U

_A = {}
def ayet(s, a):
    if s not in _A:
        _A[s] = (json.load(open(f'{K}data/morph/{s}.json', encoding='utf8'))['a'], json.load(open(f'{K}data/kk/{s}.json', encoding='utf8'))['a'])
    m, k = _A[s]
    return m[a - 1], k[a - 1]
def etk(seg): return set(seg[2].split('|'))
MAP_N = {'NOM': 'R', 'ACC': 'N', 'GEN': 'C'}
MAP_V = {'MOOD:IND': 'R', 'MOOD:SUBJ': 'N', 'MOOD:JUS': 'J'}
# data/morph'un takdîrî i‘râblı ve tesniye kelimelerde bilinen etiket hataları (elle kontrol edildi)
MORPH_HATA = {('16:96', 'بَاقٍ'), ('8:58', 'تَخَافَنَّ'), ('28:28', 'الْأَجَلَيْنِ'), ('37:57', 'رَبِّ'), ('9:107', 'الْحُسْنَى'), ('23:64', 'مُتْرَفِي'), ('20:20', 'تَسْعَى'), ('40:28', 'فِرْعَوْنَ'), ('14:35', 'رَبِّ'), ('18:19', 'هَا'), ('37:8', 'الْأَعْلَى'), ('36:26', 'قَوْمِ'), ('14:39', 'رَبِّ'), ('10:53', 'رَبِّ'), ('21:3', 'النَّجْوَى'), ('19:26', 'تَرَيِ'), ('28:23', 'امْرَأَتَيْنِ'), ('24:40', 'يَرَا'), ('7:4', 'كَمْ'), ('22:46', 'تَعْمَى'), ('26:48', 'مُوسَى'), ('26:48', 'هَارُونَ'), ('12:39', 'صَاحِبَيِ'), ('13:14', 'فَا'), ('15:43', 'جَهَنَّمَ'), ('11:50', 'أَخَا'), ('19:42', 'أَبَتِ'), ('20:94', 'أُمَّ'), ('39:56', 'حَسْرَتَا'), ('7:151', 'رَبِّ'), ('18:33', 'الْجَنَّتَيْنِ'), ('35:28', 'يَخْشَى'), ('26:82', 'خَطِيئَتِ'), ('35:36', 'يُقْضَى'), ('28:27', 'إِحْدَى'), ('28:27', 'ابْنَتَ'), ('14:42', 'تَحْسَبَ'), ('18:12', 'الْحِزْبَيْنِ'), ('54:41', 'فِرْعَوْنَ'), ('12:4', 'أَبَتِ'), ('39:16', 'عِبَادِ'), ('39:53', 'عِبَادِ'), ('4:161', 'الرِّبَا'), ('18:18', 'ذِرَاعَيْ'), ('34:13', 'تَمَاثِيلَ'), ('35:1', 'ثُلَاثَ'), ('35:1', 'رُبَاعَ'), ('13:7', 'هَادٍ'), ('12:100', 'أَبَوَيْ'), ('12:84', 'أَسَفَى'), ('69:47', 'حَاجِزِينَ'), ('33:13', 'يَثْرِبَ'), ('17:1', 'الْأَقْصَى'), ('39:38', 'كَاشِفَاتُ'), ('28:15', 'رَجُلَيْنِ'), ('11:61', 'أَخَا'), ('21:60', 'فَتًى'), ('28:27', 'ابْنَتَيَّ'), ('10:10', 'دَعْوَا'), ('53:20', 'مَنَاةَ'), ('53:20', 'الْأُخْرَى')}
def kuran(C, yer):
    U = []; s, a = map(int, C['q'].split(':'))
    try: M, _ = ayet(s, a)
    except Exception: return [f'{yer}: künye {C["q"]} bulunamadı']
    segs = [(seg, wi) for wi, w in enumerate(M) for seg in w]
    S, idx = '', []
    for si, (seg, wi) in enumerate(segs):
        for ch in sk(seg[0]):
            if S and S[-1] == ch: continue
            S += ch; idx.append(si)
    parca = sk(re.sub(r'[﴿﴾]', '', C['c']))
    if parca and parca not in S: U.append(f'{yer}: parça {C["q"]} âyetinde bulunamadı (iskelet {parca[:30]}…)')
    p = S.find(parca) if parca in S else 0
    for k in C['k']:
        kel, ir = k[0], k[2]; w = sk(kel)
        if not w: continue
        j = S.find(w, p); st = j
        if p and w[0] == S[p - 1] and S.startswith(w[1:], p) and (j < 0 or j > p): j = p - 1; st = p
        if j > p + 15: j = -1
        if j < 0: U.append(f'{yer}: «{kel}» âyette sırayla bulunamadı'); continue
        p = j + len(w)
        cov = sorted(set(idx[st:p])); h = hal(ir)
        if len(cov) > 1 and idx[st:p].count(cov[0]) == 1 and len(sk(segs[cov[0]][0][0])) > 1: cov = cov[1:]
        if (C['q'], kel) in MORPH_HATA: continue
        if 'morph verisi' in (k[5] if len(k) > 5 else '').lower(): continue
        got = None; fiil = False
        for si in cov:
            seg = segs[si][0]; t = etk(seg)
            if seg[1] == 'V':
                fiil = True
                for x, y in MAP_V.items():
                    if x in t: got = y
                break
            if seg[1] == 'N' and 'PRON' not in t:
                for x, y in MAP_N.items():
                    if x in t: got = y; break
                if got: break
        if fiil and got is None and h and 'mahall' not in ir.lower():
            U.append(f'{yer}: «{kel}» morph’ta mebnî fiil (kip yok), yazılan {ir}')
        elif got and 'mebnî' in ir.lower() and {'R': 'damm', 'N': 'feth', 'C': 'kesr'}.get(got, '#') in (k[3] or '').lower(): pass
        elif got in ('N', 'J') and h in ('N', 'J') and 'nûnun hazfi' in (k[3] or '').lower(): pass
        elif got == 'C' and h == 'N' and 'cem‘-i müennes' in (k[3] or '').lower(): pass
        elif got and h and got != h:
            U.append(f'{yer}: «{kel}» morph {got}, yazılan {ir} ({h})')
        elif got and not h and 'mebnî' not in ir.lower() and 'mahall' not in ir.lower():
            U.append(f'{yer}: «{kel}» morph {got} ama i‘râbda hâl yok: {ir}')
    return U

HADIS_AD = {'bukhari': 'Buhârî', 'muslim': 'Müslim', 'abudawud': 'Ebû Dâvûd', 'tirmidhi': 'Tirmizî', 'nasai': 'Nesâî', 'ibnmajah': 'İbn Mâce', 'malik': 'Muvatta’', 'ahmed': 'Müsned-i Ahmed', 'darimi': 'Dârimî'}
def bas(v):
    """ir: satırı → cümle:  [s:a | veya h:kitap[:no] | veya ş |] cümle [~~ meâl]"""
    v, _, me = v.partition('~~'); v = v.strip(); C = {'c': v, 'q': None, 'k': []}
    m = re.match(r'(\d+:\d+|h:\w+(?::\d+)?|ş)\s*\|\s*(.*)', v)
    if m:
        C['c'] = m.group(2)
        if m.group(1) == 'ş': C['s'] = 1; C['qa'] = 'şâhid beyti'
        elif m.group(1)[0] == 'h': C['h'] = m.group(1)[2:]
        else: C['q'] = m.group(1)
    if me.strip(): C['m'] = me.strip()
    return C
_H = {}
HAREKE = os.environ.get('HAREKE')   # HAREKE=1: âyet harekelerini de mushafla karşılaştır (Katr'dan itibaren)
def hduz(s):
    s = DIAK.sub('', s); s = re.sub('[أإآٱ]', 'ا', s).replace('ى', 'ي').replace('ة', 'ه').replace('ؤ', 'و').replace('ئ', 'ي')
    return ' '.join(re.sub(r'[^\u0621-\u064A\s]', ' ', s).split())
def hadis(C, yer):
    """parça, adı verilen hadis kitabının uygulamadaki metninde aynen var mı; numarayı ve qa'yı yazar"""
    kt, _, no = C['h'].partition(':')
    if kt not in _H: _H[kt] = [(x[0][-1] if isinstance(x[0], list) else x[0], ' ' + hduz(x[1]) + ' ') for x in json.load(open(f'{K}data/hadis/ara/{kt}.json', encoding='utf8'))]
    p = ' ' + hduz(C['c']) + ' '; n = [i for i, t in _H[kt] if p in t]
    if not n: return [f'{yer}: hadis parçası {kt} içinde yok: {C["c"]}']
    if no and int(no) not in n: return [f'{yer}: {kt} {no} değil; bulunan {n[:5]}']
    C['h'] = f'{kt}:{no or n[0]}'; C['qa'] = f'{HADIS_AD[kt]} {no or n[0]}'
    return []
def hareke(C, yer):
    """Kur’an parçasının harekesi mushafla (data/kk) tutuyor mu (med harfleri ve hemze hariç)"""
    def z(t):
        t = t.replace('ࣰ', 'ً').replace('ࣱ', 'ٌ').replace('ࣲ', 'ٍ'); out = []
        for ch in t:
            if '\u0621' <= ch <= '\u064A' and ch != 'ـ': out.append([ch.replace('ة', 'ه'), ''])
            elif ch in 'ًٌٍَُِ' and out: out[-1][1] += ch
        o = []
        for h, v in out:
            if h in 'اىيوأإآٱءؤئ': continue
            if o and o[-1][0] == h and not o[-1][1]: o[-1][1] = v; continue
            o.append([h, v])
        return o
    s, a = map(int, C['q'].split(':')); _, k = ayet(s, a)
    A, B = z(' '.join(w[0] for w in k['w'])), z(C['c']); n = len(B); iyi = None
    for i in range(len(A) - n + 1):
        if [x[0] for x in A[i:i + n]] == [x[0] for x in B]:
            f = [(x, y) for x, y in zip(A[i:i + n], B) if x[1] and y[1] and x[1] != y[1]]
            if iyi is None or len(f) < len(iyi): iyi = f
    if iyi is None: return [f'{yer}: hareke karşılaştırılamadı {C["q"]}: {C["c"]}']
    return [f'{yer}: hareke {C["q"]}: mushaf {x[0]}{x[1]}, yazılan {y[0]}{y[1]} — {C["c"]}' for x, y in iyi]

def denetle(cumleler):
    """[(yer, C)] → uyarılar"""
    U, nq = [], 0
    for yer, C in cumleler:
        U += tutarlilik(C, yer)
        if C.get('h'): U += hadis(C, yer)
        if C.get('q'): nq += 1; U += kuran(C, yer) + (hareke(C, yer) if HAREKE else [])
    return U, nq

if __name__ == '__main__':
    if sys.argv[1] == '--json':
        J = json.load(open(sys.argv[2], encoding='utf8')); L = []
        for ui, Un in enumerate(J['uniteler']):
            for ei, E in enumerate(Un['etkinlik']):
                if E.get('irab'): L.append((f'ü{ui+1}.e{ei}', E['irab']))
    else:
        import serh
        D = serh.oku(sys.argv[1:]); L = [(f'{k}#{i}', C) for k, S in D.items() for i, C in enumerate(S.get('ir', []))]
    U, nq = denetle(L)
    print(f'{len(L)} cümle ({nq} Kur’an) denetlendi; {len(U)} uyarı')
    for u in U: print('  ' + u)
    sys.exit(1 if U else 0)
