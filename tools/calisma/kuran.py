"""Kur'an'dan örnek kelime bulucu (data/morph + data/kk). Betikler tools/calisma içinden çalıştırılır."""
import json, re, os
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../')
_ust = open(K + 'index.html', encoding='utf8').read()
SURE = [None] + re.search(r'Fâtiha\|Bakara.*?\|Nâs', _ust).group(0).replace("'", '’').split('|')
HAR = re.compile('[ً-ْٰـۜ-ۭ]')
def yalin(s): return HAR.sub('', s).replace('ٱ','ا').replace('أ','ا').replace('إ','ا').replace('آ','ا')
W = []   # (s, a, i, kelime, anlam, segs, onceki_kelime_segs)
def yukle():
    if W: return W
    for s in range(1, 115):
        m = json.load(open(f'{K}data/morph/{s}.json', encoding='utf8'))['a']
        k = json.load(open(f'{K}data/kk/{s}.json', encoding='utf8'))['a']
        for ai, (ma, ka) in enumerate(zip(m, k)):
            onc = None
            for wi, (mw, kw) in enumerate(zip(ma, ka['w'])):
                W.append((s, ai + 1, wi + 1, kw[0], kw[3], mw, onc)); onc = mw
    return W
def etiket(seg): return dict((t.split(':', 1) + [True])[:2] for t in seg[2].split('|'))
def fiil(w):
    for seg in w[5]:
        if seg[1] == 'V': return seg, etiket(seg)
    return None, None
def kunye(w): return f'{SURE[w[0]]} {w[0]}/{w[1]}'
def bul(kosul, n=8, tekil=True, atla=()):
    """kosul(w) → True. Aynı lemmadan tek örnek (tekil)."""
    out, gor = [], set(atla)
    for w in yukle():
        try: ok = kosul(w)
        except Exception: ok = False
        if not ok: continue
        key = yalin(w[3])
        if tekil and key in gor: continue
        gor.add(key); out.append(w)
        if len(out) >= n: break
    return out
