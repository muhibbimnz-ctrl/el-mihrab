# Ebü'l-Hâc neşrinin dizgi metnini çıkarır: satır satır, dipnotsuz; ebu.pkl = [(sayfa, kelime)]
import warnings;warnings.filterwarnings('ignore')
import pymupdf,glob,re,pickle,collections
d=pymupdf.open(glob.glob('/home/user/envar-kaynak/ebu/*المنار.pdf')[0]);O=[]
for i in range(20,len(d)):
    L=[]
    for b in d[i].get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            s=[x for x in l['spans'] if x['text'].strip()]
            if not s:continue
            z=max(x['size'] for x in s);qc=any('QCF' in x['font'] for x in s)
            L.append((round(l['bbox'][1]/6),-l['bbox'][2],l['bbox'][1],z,' '.join(x['text'] for x in s) if qc else ''.join(x['text'] for x in l['spans']),qc))
    O.append((i+1,L))
print(collections.Counter(round(x[3]) for _,L in O for x in L))
pickle.dump(O,open('ebu-ham.pkl','wb'))
for x in O[60][1]:print(x)
