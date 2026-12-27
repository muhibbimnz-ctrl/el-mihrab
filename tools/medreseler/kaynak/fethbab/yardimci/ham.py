# ham.py C "sayfa|M/S|kelimeler" … : ham metinde (metin-duzelt öncesi) harekesiz arama; M: en-Nukāye satırları, S: şerh
import json,sys,re
K='/home/claude/kay/sm/%04d.json';ek={'1':23,'2':736,'3':1306}
def nz(t):
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);return re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه')
C=sys.argv[1]
for q in sys.argv[2:]:
    p,y,w=q.split('|');t=json.load(open(K%(ek[C]+int(p))))['text'];a,_,b=t.partition('\n===\n');s=a if y=='M' else b
    W=[re.sub('[^ء-ي]','',nz(x)) for x in w.split()];T=[(m.start(),m.end(),re.sub('[^ء-ي]','',nz(m[0]))) for m in re.finditer(r'\S+',s)];T=[x for x in T if x[2]]
    r=[i for i in range(len(T)) if [x[2] for x in T[i:i+len(W)]]==W]
    print(p,y,repr(s[T[max(r[0]-1,0)][0]:T[min(r[0]+len(W),len(T)-1)][1]]) if r else 'YOK '+w)
