import re,json,glob,sys,random,os
from kelimeler import P,A2,B1
KEL={'a1':P,'a2':{n:w for n,(_,w) in A2.items()},'b1':{n:w for n,(_,w) in B1.items()}}
# seviyeye göre sınırlar: hikâye kelime sayısı, hikâyede geçmesi gereken hedef kelime, diyalog satırı
SINIR={'a1':(450,600,4,18),'a2':(550,700,18,20),'b1':(650,850,18,20)}
ADET=dict(kelimeler=20,kullanim=10,bosluk=20,durum=8,esle=8,kur=8)
TUR={'n':'noun','v':'verb','adj':'adjective','adv':'adverb','prep':'preposition','conj':'conjunction','pron':'pronoun'}
def tur(t): return ' / '.join(TUR.get(x,x) for x in t.split('/'))
def coz(f):
    U=dict(kelimeler=[],kullanim=[],bosluk=[],durum=[],diyaloglar=[],esle=[],kur=[]);b=None;cur=None
    for no,l in enumerate(open(f),1):
        l=l.strip()
        if not l: continue
        try:
            if l[0]=='#':
                b=l[1];a=l[3:].split('|')
                if b=='U': U.update(no=int(a[0]),ad=a[1],alan=a[2])
                elif b=='D': cur=dict(baslik=a[0],alan=a[1],durum=a[2],kisiler={n:i for i,n in enumerate(a[3].split(','))},satirlar=[]);U['diyaloglar'].append(cur)
                elif b in 'HI':
                    cur=dict(baslik=a[0],alan=a[1],tur=a[2],paragraflar=[],sorular=[]);U['hikaye' if b=='H' else 'bilgi']=cur
                continue
            p=l.split('|')
            if b=='K':
                w,ipa,t,tr,tan,o,otr,kal,bic=p
                U['kelimeler'].append(dict(k=w,ipa='/'+ipa.strip('/')+'/',t=tur(t),tr=tr,tanim=tan,ornek=o,ornekTr=otr,kalip=[x.split('=') for x in kal.split(';')],bicim=bic.split()))
            elif b=='Q':
                c=p[1].split('/');U['kullanim'].append(dict(s=p[0],c=c,d=0,tr=p[2],n=p[3]));assert '___' in p[0] and len(set(c))==3
            elif b=='B':
                c=p[0].split(',');i=[n for n,k in enumerate(U['kelimeler']) if c[0] in k['bicim']][0];assert '___' in p[1] and len(set(c))==3
                U['bosluk'].append(dict(s=p[1],c=c,d=0,tr=p[2],k=i))
            elif b=='G':
                k=[x for x in U['kelimeler'] if x['k']==p[0]][0];k['gunluk']=[x.split('=') for x in p[1].split(';')];assert len(k['gunluk'])==3 and all(len(x)==2 for x in k['gunluk'])
            elif b=='S': c=p[1].split('=');assert len(p)==4 and len(c)==2;U['durum'].append(dict(s=p[0],c=[c[0],p[2],p[3]],d=0,n=c[1]))
            elif b=='D':
                i=l.index(':');e,t=l[i+1:].strip().split('|');assert l[:i] in cur['kisiler'];cur['satirlar'].append([l[:i],e,t])
            elif b=='E': assert len(p)==2;U['esle'].append(p)
            elif b in 'HI':
                if l[0]=='?': c=p[2].split('/');assert len(c)==3;cur['sorular'].append(dict(s=p[0][1:],tr=p[1],c=c,d=0))
                else: assert len(p)==2;cur['paragraflar'].append(p)
            elif b=='R': U['kur'].append(dict(tr=p[0],parca=p[1].split('/'),sahte=p[2].split('/')))
        except Exception as e: print('HATA',f,no,repr(e),l[:90]);sys.exit(1)
    if not U['durum']: del U['durum']
    a=os.path.basename(f)[:-4];U['id']=a if '-' in a else 'a1-'+a;assert int(U['id'][3:])==U['no'],f;return U
def varmi(bic,t): return re.search(r'\b(%s)\b'%'|'.join(bic),t,re.I)
def test(U):
    """Bağlam testi: hikâye/diyalogdan cümle, kelime yerine boşluk; çeldiriciler başka türden."""
    src=[]
    for p,_ in U['hikaye']['paragraflar']: src+=re.split(r'(?<=[.!?]["”]) |(?<=[.!?]) ',p)
    d=[s[1] for x in U['diyaloglar'] for s in x['satirlar']]+[p for q,_ in U['bilgi']['paragraflar'] for p in re.split(r'(?<=[.!?]) ',q)]
    R=[];rnd=random.Random(U['no']);used=set()
    for i,k in enumerate(U['kelimeler']):
        ad=None
        for hav in (src,d):
            c=[s for s in hav if varmi(k['bicim'],s) and s not in used and 5<=len(s.split())<=24]
            if c: ad=min(c,key=lambda s:abs(len(s.split())-11));break
        if not ad: ad=k['ornek']
        used.add(ad);m=varmi(k['bicim'],ad)
        tk=set(k['t'].split(' / '))
        o=[j for j,x in enumerate(U['kelimeler']) if j!=i and not tk&set(x['t'].split(' / ')) and not varmi(x['bicim'],ad)] 
        if len(o)<2:o=[j for j,x in enumerate(U['kelimeler']) if j!=i and not varmi(x['bicim'],ad)]
        c=rnd.sample(o,2);q=ad.count('"')%2 and ad.replace('"','') or ad
        m=varmi(k['bicim'],q)
        R.append(dict(s=q[:m.start()]+'___'+q[m.end():],c=[m.group(0).lower()]+[U['kelimeler'][j]['k'] for j in c],d=0,k=i))
    return R
def bak(U):
    e=[];n=U['no'];sv=U['id'][:2];PL=KEL[sv];enaz,encok,hedef,satir=SINIR[sv];W=[k['k'] for k in U['kelimeler']]
    tekrar=[w for w in W if sum(w in v.split() for K2 in KEL.values() for v in K2.values())>1]
    if tekrar: e.append('başka ünitede de var %s'%tekrar)
    if sorted(W)!=sorted(PL[n].split()): e.append('kelime farkı %s'%(set(W)^set(PL[n].split())))
    if sorted(x['k'] for x in U['bosluk'])!=list(range(20)): e.append('bosluk %s'%[W[i] for i in range(20) if [x['k'] for x in U['bosluk']].count(i)!=1])
    ht=' '.join(p[0] for p in U['hikaye']['paragraflar']);dt=' '.join(s[1] for x in U['diyaloglar'] for s in x['satirlar']);it=' '.join(p[0] for p in U['bilgi']['paragraflar'])
    y=[k['k'] for k in U['kelimeler'] if not varmi(k['bicim'],' '.join((ht,dt,it)))]
    if y:e.append('metinlerde eksik %s'%y)
    dis=[k['k'] for k in U['kelimeler'] if not varmi(k['bicim'],ht)]
    if sv!='a1':
        for a,m in ADET.items():
            if len(U.get(a,[]))!=m:e.append('%s %d, %d olmalı'%(a,len(U.get(a,[])),m))
        if (len(U['diyaloglar']),len(U['hikaye']['sorular']),len(U['bilgi']['sorular']))!=(2,8,4):e.append('diyalog ya da soru sayısı')
    if 'durum' in U or sv!='a1':
        y=[k['k'] for k in U['kelimeler'] if 'gunluk' not in k]
        if y:e.append('günlük cümle eksik %s'%y)
        for k in U['kelimeler']:
            for c in k.get('gunluk',[]):
                if not re.search(r'\b'+k['k'][:max(3,len(k['k'])-2)],c[0],re.I):e.append('günlük? %s: %s'%(k['k'],c[0]))
        if len(W)-len(dis)<hedef:e.append('hikâyede %d hedef kelime var, en az %d olmalı; eksik %s'%(len(W)-len(dis),hedef,dis))
        if not enaz<=len(ht.split())<=encok:e.append('hikâye boyu')
        if min(len(x['satirlar']) for x in U['diyaloglar'])<satir:e.append('diyalog boyu')
    for k in U['kelimeler']:
        if not varmi(k['bicim'],k['ornek']):e.append('örnek? '+k['k'])
        if len(k['kalip'])!=2 or any(len(x)!=2 for x in k['kalip']):e.append('kalıp? '+k['k'])
    for q in U['hikaye']['sorular']+U['bilgi']['sorular']:
        if len(set(q['c']))<3:e.append('soru '+q['s'])
    print(U['id'],U['ad'],'| hikâyede %d/%d'%(len(W)-len(dis),len(W)),('dışarıda: '+', '.join(dis)) if dis and sv!='a1' else '','| H',len(ht.split()),'I',len(it.split()),'D',[len(x['satirlar']) for x in U['diyaloglar']],'Q',len(U['kullanim']),'E',len(U['esle']),'S',len(U['hikaye']['sorular']),len(U['bilgi']['sorular']),'R',len(U['kur']),'→',e or 'TAMAM');return e
if __name__=='__main__':
    K=os.path.dirname(os.path.abspath(__file__));C=K+'/../../data/ingilizce-kelime/';hata=0
    Us=[]
    for f in sorted(glob.glob(K+'/kaynak/*.txt')):
        U=coz(f);hata+=len(bak(U));U['test']=test(U);Us.append(U)
    if hata: print('hata:',hata,'- hiçbir dosya yazılmadı');sys.exit(1)   # hatalı ünite yayına giremez
    for U in Us: json.dump(U,open(C+U['id']+'.json','w'),ensure_ascii=False)
    TRA=json.load(open(K+'/adlar_tr.json'));ad={u['id']:u['ad'] for u in Us};alan={u['id']:u['alan'] for u in Us};H=[]
    def ekle(sv,n,baslik,al):
        i='%s-%02d'%(sv.lower(),n);H.append(dict(id=i,no=n,seviye=sv,tr=TRA[sv][n-1],ad=ad.get(i,baslik),alan=al,kel=', '.join(KEL[sv.lower()][n].split()[:6])+'…',hazir=i in ad))
    n=0
    for a,L in json.load(open(K+'/alanlar.json')):
        for t in L: n+=1;ekle('A1',n,t,a)
    for n in sorted(A2): ekle('A2',n,A2[n][0],alan.get('a2-%02d'%n,''))
    for n in sorted(B1): ekle('B1',n,B1[n][0],alan.get('b1-%02d'%n,''))
    json.dump(dict(uniteler=H),open(C+'harita.json','w'),ensure_ascii=False,indent=1)
    print(len(Us),'ünite hazır; hata: 0')
