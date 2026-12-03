"""Âyet yardımcısı: python3 ayet.py 2:195 [2:196 …]  → kelimeler + morph hâl/kip
   python3 ayet.py ara "يأذن لي أبي"  → iskeleti geçen âyetler"""
import sys, json, re
from irab import ayet, sk, K
import kuran
def goster(q):
    s, a = map(int, q.split(':')); M, k = ayet(s, a)
    print(f'== {kuran.SURE[s]} {s}/{a}:', ' '.join(w[0] for w in k['w']))
    print('   ', ' · '.join(f"{w[0]}[{'+'.join((x[0]+':'+'/'.join(t for t in x[2].split('|') if t in ('NOM','ACC','GEN','PRON','PERF','IMPF','IMPV') or t.startswith('MOOD'))) for x in m)}]" for w, m in zip(k['w'], M)))
if sys.argv[1] == 'ara':
    h = sk(sys.argv[2]); n = 0
    for s in range(1, 115):
        A = json.load(open(f'{K}data/kk/{s}.json', encoding='utf8'))['a']
        for i, a in enumerate(A):
            if h in sk(''.join(w[0] for w in a['w'])):
                print(f'{s}:{i+1}', ' '.join(w[0] for w in a['w'])[:160]); n += 1
                if n > 15: sys.exit()
else:
    for q in sys.argv[1:]: goster(q)
