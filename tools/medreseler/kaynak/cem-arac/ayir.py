import json,re,html,sys
H='/home/claude/kay/ham/';K='/home/claude/kay/'
def oku(b):
    D={}
    for l in open(H+b+'.jsonl',encoding='utf8'):
        r=json.loads(l);D[r['i']]=r
    return [D[i] for i in sorted(D)]
def duz(h):
    h=re.sub(r'</p>|<br ?/?>|<hr>','\n',h);h=re.sub(r'<[^>]+>','',h);return html.unescape(h).replace('\xa0',' ')
AR=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')
def vp(r):
    v=re.findall(r'\d+',r['v'].translate(AR));p=re.findall(r'\d+',r['p'].translate(AR));return int(v[0]) if v else 0,int(p[0]) if p else 0
def yaz(k,S):
    with open(K+k+'.txt','w',encoding='utf8') as f:
        f.write('#META#Header#End#\n')
        for v,p,t in S:f.write(re.sub(r'\n\s*\n+','\n',t).strip()+f'\nPageV{v:02d}P{p:03d}\n')
for b,k in (('122142','tes'),('14252','gay'),('132415','dur'),('1469','asl')):
    try:R=oku(b)
    except FileNotFoundError:continue
    yaz(k,[(*vp(r),duz(r['h'].split('<p class="hamesh">')[0] if k!='x' else r['h'])) for r in R if not r.get('yok')]);print(k,len(R),vp(R[0]),vp(R[-1]))
R=oku('21608');M=[];A=[];bos=[]
for r in R:
    if r.get('yok'):print('yok',r['i']);continue
    t=duz(r['h']);x=re.split(r'\n?\s*ــ+\s*\n|\[\s*حاشية العطار\s*\]',t,maxsplit=1)
    ust=x[0];alt=x[1] if len(x)>1 else ''
    alt=re.sub(r'\[\s*حاشية العطار\s*\]|ــ+','',alt)
    if len(x)==1:bos.append((r['i'],vp(r),t[:60]))
    M.append((*vp(r),ust));A.append((*vp(r),alt))
yaz('cemmet',M);yaz('att',A);print(len(M),'tek parça sayfa',len(bos),bos[:12])
