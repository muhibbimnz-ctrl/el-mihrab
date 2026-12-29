# yer.py N [N2..] : ünite metni + her kaynakta sözü geçen sayfalar (eşleşen 4'lü sayısı)
import re,os,sys,pickle
import importlib;KAY=os.environ['KAY'];sys.path.insert(0,'tools/medreseler/kaynak')
A=importlib.import_module('ibnsalah-ara');K='ira nuk zer ebn bin tak ted feth nuz'.split();P=KAY+'/yer.pkl'
if os.path.exists(P):Y=pickle.load(open(P,'rb'))
else:
    Y={}
    for k in K:
        B=A.yukle(k);d={}
        for s,t in B.items():
            w=A.nz(t).split()
            for i in range(len(w)-3):d.setdefault(' '.join(w[i:i+4]),set()).add(s)
        Y[k]=d
    pickle.dump(Y,open(P,'wb'))
T=dict(re.findall(r'(?m)^# (\d+)\. .*\n(.*)$',open('tools/medreseler/kaynak/ibnsalah.txt',encoding='utf8').read()));D={}
G={}
for u,t in T.items():
    w=A.nz(t).split()
    for q in {' '.join(w[i:i+4]) for i in range(len(w)-3)}:G[q]=G.get(q,0)+1
for u in sys.argv[1:]:
    w=A.nz(T[u]).split();Q=[' '.join(w[i:i+4]) for i in range(len(w)-3)];Q=[q for q in dict.fromkeys(Q) if G[q]==1]
    b=[l for l in open('tools/medreseler/kaynak/ibnsalah.txt',encoding='utf8') if l.startswith(f'# {u}. ')][0].strip();print('═══',b,len(w))
    for k in K:
        c={}
        for q in Q:
            s=Y[k].get(q,())
            if 0<len(s)<4:
                for x in s:c[x]=c.get(x,0)+1
        print(k,' '.join(f'{a}/{b}:{n}' if k!='x' else '' for (a,b),n in sorted(c.items()) if n>2))
    print(T[u])
