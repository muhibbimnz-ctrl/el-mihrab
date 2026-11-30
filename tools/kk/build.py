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

# ---------------- dizin: konkordans + biçim kodları ----------------
PNG=['3MS','3MD','3MP','3FS','3FD','3FP','2MS','2MD','2MP','2FS','2FD','2FP','1S','1P','MS','MD','MP','FS','FD','FP','M','F','S','D','P','2D','3D']
def code(w):
    st=None; det=False
    for seg in w:
        f=anlam.seginfo(seg)
        if 'PREF' in f:
            if 'DET' in f: det=True
            continue
        if st is None and 'SUFF' not in f: st=(seg,f)
    if st is None: return '-------'
    seg,f=st
    if 'INL' in f: pos='I'
    elif seg[1]=='V': pos='V'
    elif seg[1]=='P': pos='P'
    elif 'PN' in f: pos='Q'
    elif any(k in f for k in ('PRON','DEM','REL')): pos='R'
    elif 'ADJ' in f: pos='A'
    else: pos='N'
    vf=f.get('VF','-'); vf={'10':'a','11':'b','12':'c'}.get(vf,vf)[:1] if vf!='-' else '-'
    if pos=='V': t='p' if 'PERF' in f else 'i' if 'IMPF' in f else 'm' if 'IMPV' in f else '-'
    else: t='f' if 'ACT_PCPL' in f else 'e' if 'PASS_PCPL' in f else 'v' if 'VN' in f else '-'
    voice='s' if 'PASS' in f else ('a' if pos=='V' else '-')
    if pos=='V': md={'IND':'n','SUBJ':'s','JUS':'j'}.get(f.get('MOOD',''),'-')
    else: md='N' if 'NOM' in f else 'A' if 'ACC' in f else 'G' if 'GEN' in f else '-'
    pg=next((k for k in PNG if k in f),None)
    pgc=chr(97+PNG.index(pg)) if pg else '-'
    state='d' if det else 'n' if 'INDEF' in f else '-'
    return pos+vf+t+voice+md+pgc+state
WC=[]; FEAT=[]; LOCC=collections.defaultdict(list); n=0
for s in range(1,115):
    d=json.load(open(OUT+f'{s}.json'))
    m=json.load(open(R+f'morph/{s}.json'))
    WC.append([len(a['w']) for a in d['a']])
    for ai,a in enumerate(d['a']):
        for wi,w in enumerate(a['w']):
            FEAT.append(code(m['a'][ai][wi]))
            if w[4]>=0: LOCC[w[4]].append(n)
            n+=1
lem=[LOCC.get(i,[]) for i in range(len(lem_out))]
json.dump({'wc':WC,'f':''.join(FEAT),'lem':lem,'png':PNG},open(OUT+'dizin.json','w'),separators=(',',':'))
print('dizin',n,len(''.join(FEAT)))
