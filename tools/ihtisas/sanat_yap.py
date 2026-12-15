# İslâm Sanatları alanını data/ihtisas/sanatlar.json olarak üretir ve liste.json'a ekler (yap.py'nin kutu döngüsüyle aynı).
#   python3 tools/ihtisas/sanat_yap.py
import json, os, sys, re
B = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(B, '..', '..'); sys.path.insert(0, B)
from t_sanatlar import ALAN
yil = lambda o: int((re.match(r'\D*(\d+)', o['t']) or [0, 0])[1])
ad = 'sanatlar'; A = dict(ALAN)
A['tarih'] = dict(A['tarih'], olaylar=sorted(A['tarih']['olaylar'], key=yil))
n = 0; KT = []
for s in A['basamaklar']:
    for k in s['kitaplar']:
        n += 1; k['id'] = f"{ad}{n}"
        KT.append(dict(c=s['ad'], tr=k['ad'], ar=k['ar'], mu=k['mu'], v=k['v'], d=k['neden']))
g = set(); A['kutuphane'] = [b for b in KT + A['kutuphane'] if not (b['tr'] + b['mu'] in g or g.add(b['tr'] + b['mu']))]
A['kitapSayisi'] = n
json.dump(A, open(os.path.join(K, 'data', 'ihtisas', ad + '.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
LP = os.path.join(K, 'data', 'ihtisas', 'liste.json'); L = [x for x in json.load(open(LP)) if x['id'] != ad]
L.append(dict(id=ad, ad=A['ad'], ar=A['ar'], renk=A['renk'], kisa=A['kisa'], n=n, b=len(A['basamaklar']), on=[ad], u='', grup='kutu'))
json.dump(L, open(LP, 'w'), ensure_ascii=False, separators=(',', ':'))
print(ad, n, 'kitap', len(A['sahsiyetler']), 'şahsiyet', len(A['kutuphane']), 'kütüphane')
for s in A['basamaklar']:
    for k in s['kitaplar']: print(' ', k['id'], k['ad'])
