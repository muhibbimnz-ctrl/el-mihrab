"""Ünitenin çalışma dosyası: KAY=… python3 tools/medreseler/kaynak/cem-yaz.py 12 [13 …] → ekrana harekeli metin, nüsha farkları ve kaynak sayfaları.
Seçenek: -a Attâr sınırı, -t Teşnîf sınırı, -g Gays sınırı, -d Dürer sınırı, -s Asl sınırı (harf)."""
import sys,re,importlib.util,bisect
s=importlib.util.spec_from_file_location('m','tools/medreseler/kaynak/cem-metin.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
D,T,P,U,pg=m.D,m.T,m.P,m.U,m.pg;K=m.K
L={'a':1300,'t':1700,'g':3600,'d':900,'s':0,'e':2300};A=[];q=sys.argv[1:]
while q:
    x=q.pop(0)
    if x[0]=='-':L[x[1]]=int(q.pop(0))
    else:A.append(int(x))
duz=lambda t:re.sub(r'\s+',' ',re.sub('[\u0610-\u061a\u064b-\u0652\u0670\u0640]','',t)).strip()
SAY={}
def sayfa(k):
    if k not in SAY:
        z=re.split(r'PageV(\d+)P(\d+)',open(K+k+'.txt',encoding='utf8').read().split('#META#Header#End#')[1]);SAY[k]=[(f'{int(z[i+1])}/{int(z[i+2])}',z[i]) for i in range(0,len(z)-2,3)]
    return SAY[k]
SURE=re.compile('^(ال)?')
for u in A:
    a=P[u-1][0];b=P[u][0] if u<len(P) else len(T)
    print(f'═══ {u} | {P[u-1][1]} | Attâr {pg[a]}–{pg[b-1]} | {b-a} kelime');print(U[u-1])
    print('ÂYET:',' · '.join(D['ref'][i] for i in range(a,b) if i in D['ref']))
    print('METİN:',duz(m.matn(u-1)))
    for k in('ansm','gay','tes'):
        F=[f"{' '.join(m.N[i] for i in m.MI if x[0]<=i)[:0]}{duz(' '.join(T[i][0] for i in [i for i in m.MI if i>=x[0]][:x[1]]))}→{duz(x[2])}" for x in D['fark'][k] if a<=x[0]<b and (x[1]<25 and len(x[2].split())<25)]
        if F:print('fark',k,' ¦ '.join(F)[:700])
    F=[]
    for k in('ans','jk'):
        for x in D['fark'][k]:
            if a<=x[0]<b:
                e=duz(' '.join(T[i][0] for i in range(x[0],x[1])));y=duz(x[2])
                if k=='jk' and not y and not e:continue
                if x[1]-x[0]<40:F.append(f'{k}:{e}→{y[:160]}')
    if F:print('şerh fark',' ¦ '.join(F)[:1500])
    if L['e']:
        o=' '.join(f'[{p}] {duz(t)}' if 1 else '' for i,p,t in D['ansh'] if a<=i<b);o=re.sub(r'(\[1/\d+\]) (.*?)(?= \[1/)',r'\1 \2',o);z='';son=''
        for x in re.split(r'(\[\d+/\d+\]) ',o):
            if re.match(r'\[\d+/\d+\]$',x):
                if x!=son:z+=x+' ';son=x
            else:z+=x+' '
        print('ENSÂRÎ:',z[:L['e']])
    def ara(k,lim,ad):
        if not lim:return
        S=sayfa(k);Y=[x[0] for x in S];sy=D['sy'][k];ps=[sy[i] for i in m.MI if a<=i<b and i in sy and sy[i]!='?']
        if not ps:print(ad,'eşleşme yok');return
        I=sorted(Y.index(p) for p in ps if p in Y);md=I[len(I)//2];I=[i for i in I if abs(i-md)<12];i0,i1=I[0],I[-1];nx=[sy[i] for i in m.MI if b<=i<b+400 and i in sy and sy[i]!='?'][:1]
        if nx and nx[0] in Y and i1<=Y.index(nx[0])<i1+9:i1=Y.index(nx[0])
        t=[(Y[i],duz(S[i][1])) for i in range(i0,i1+1)];top=sum(len(x[1]) for x in t);o=''
        for p,x in t:o+=f'[{p}] '+(x if top<=lim else x[:max(260,int(lim*len(x)/top))])+' '
        print(ad,f'({top}):',o[:int(lim*1.25)])
    ara('gay',L['g'],'GAYS');ara('tes',L['t'],'TEŞNÎF');ara('dur',L['d'],'DÜRER');ara('asl',L['s'],'ASL')
    if L['a']:
        S=sayfa('att');Y=[x[0] for x in S];i0,i1=Y.index(pg[a]),Y.index(pg[b-1]);t=[(Y[i],duz(S[i][1])) for i in range(i0,i1+1)];o=''
        G=[(p,g) for p,x in t for g in re.split(r'(?=\(قوله)',x) if len(g)>40];lim=max(110,L['a']//max(1,len(G)));son=''
        for p,g in G:
            o+=(f'[{p}] ' if p!=son else '')+g[:lim]+'… ';son=p
        print('ATTÂR:',o[:int(L['a']*1.3)])
