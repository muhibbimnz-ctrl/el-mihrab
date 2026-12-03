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

def denetle(cumleler):
    """[(yer, C)] → uyarılar"""
    U, nq = [], 0
    for yer, C in cumleler:
        U += tutarlilik(C, yer)
        if C.get('q'): nq += 1; U += kuran(C, yer)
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
