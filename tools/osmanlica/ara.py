# Tanık arama: python3 ara.py kapı nasıl ...  (Latin → tanıklı yazımlar)   |  python3 ara.py -o قاپو ... (yazım tanıklı mı, kaç kez)
import sys,json,os,re
T=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kaynak/tanik.json'),encoding='utf-8'))
def nz(w):
    w=re.sub(r'[ً-ٰٟـ‌‍\s]','',w)
    return w.translate(str.maketrans({'ي':'ی','ى':'ی','ک':'ك','گ':'ك','ڭ':'ك','ۀ':'ه','ة':'ه','أ':'ا','إ':'ا','ٱ':'ا'}))
a=sys.argv[1:]
if a and a[0]=='-o':
    for w in a[1:]: print(w, T['bicim'].get(nz(w),0))
else:
    for w in a:
        r={k:v for k,v in T['latin'].items() if k==w.lower() or (len(w)>3 and k.startswith(w.lower()))}
        print(w,'→',' ; '.join(k+': '+', '.join(f'{o}({n})' for o,n in v.items()) for k,v in list(r.items())[:6]) or '—')
