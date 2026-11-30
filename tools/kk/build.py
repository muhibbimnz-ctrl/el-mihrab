import sys,json,os,re,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import anlam,okunus
from anlam import NF
import os
HERE=os.path.dirname(os.path.abspath(__file__))
R=os.path.join(HERE,'..','..','data')+'/'
OUT=R+'kk/'; os.makedirs(OUT,exist_ok=True)
L=json.load(open(os.path.join(HERE,'lemmas.json')))
lid={}; lem_out=[]
for x in L:
    k=NF(x[0]); 
    if k in lid: continue
    lid[k]=len(lem_out); lem_out.append([x[0],anlam.lemma_gloss(k,{} if x[1]!='PN' else {'PN':1}),x[2],x[3],x[1]])
first_occ={}
for s in range(1,115):
    m=json.load(open(R+f'morph/{s}.json'))
    ok,_=okunus.build(s)
    A=[]
    for ai,ay in enumerate(m['a']):
        mn=anlam.verse_meanings(ay)
        W=[]
        for wi,(w,(mean,lem)) in enumerate(zip(ay,mn)):
            ar=''.join(x[0] for x in w)
            kol,ilm=ok[ai]['w'][wi]
            li=lid.get(NF(lem),-1) if lem else -1
            if li>=0 and li not in first_occ: first_occ[li]=f'{s}:{ai+1}:{wi+1}'
            W.append([ar,kol,ilm,mean,li])
        A.append({'w':W,'b':ok[ai]['b']})
    json.dump({'s':s,'a':A},open(OUT+f'{s}.json','w'),ensure_ascii=False,separators=(',',':'))
for i,x in enumerate(lem_out): x.append(first_occ.get(i,''))
json.dump(lem_out,open(OUT+'lemma.json','w'),ensure_ascii=False,separators=(',',':'))
print('ok',len(lem_out))
