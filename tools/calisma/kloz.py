import json, re
HAR = re.compile('[ً-ْٰـ]')
def strip(s): return HAR.sub('', s).replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ٱ','ا').replace('ة','ه').replace('ى','ي')
B = {i: json.load(open(f'../../data/kitap/{i}.json')) for i in ['bina','maksud','izzi']}
def kloz(kitap, b, hedef, bag=None, kes=170):
    """hedef: harekesiz kelime; bag: aynı cümlede bulunması gereken harekesiz parça"""
    for p in B[kitap]['bolumler'][b]['p']:
        for cum in re.split(r'(?<=[.؛:])\s+', p):
            toks = cum.split(' ')
            for i, t in enumerate(toks):
                tt = strip(t).strip('،.؛:()«»')
                if tt == hedef and (not bag or bag in strip(cum)):
                    w = t.strip('،.؛:()«»')
                    s = cum.replace(w, '___', 1)
                    if len(s) > kes:
                        k = s.index('___'); a = max(0, k - kes//2); e = a + kes
                        if a: a = s.index(' ', a) + 1
                        if e < len(s): e = s.rindex(' ', 0, e)
                        s = ('… ' if a else '') + s[a:e] + (' …' if e < len(s) else '')
                    return {"s": s, "c": w}
    raise SystemExit(f'yok: {kitap} {b} {hedef}')
