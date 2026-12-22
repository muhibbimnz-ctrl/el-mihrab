"""kaynak/*.txt → data/farsca-kelime/*.json + harita.json. Hata varsa hiçbir dosya yazılmaz. Biçim: README.md"""
import re,json,glob,sys,random,os,collections
from okunus import Ok,temiz
K=os.path.dirname(os.path.abspath(__file__));C=K+'/../../data/farsca-kelime/';Z='‌'
# hikâye kelime sayısı (en az, en çok), hikâyede geçmesi gereken hedef kelime, diyalog satırı
SINIR={'a1':(250,350,20,12),'a2':(400,550,20,16),'b1':(650,850,18,20),'b2':(700,950,18,20),'c1':(900,1200,20,20)}
ADET=dict(kelimeler=20,kullanim=10,bosluk=20,durum=8,esle=8,kur=8)
TUR={'i':'isim','f':'fiil','s':'sıfat','z':'zarf','e':'edat','b':'bağlaç','d':'deyim'}
HRF='ؐ-ؚؠ-ٰٟ-ۓە-ۿ‌'
AR=re.compile('[؀-ۿ]')
def tur(t): return ' / '.join(TUR[x] for x in t.split('/'))
def fa(s):
    s=s.replace('~',Z).replace('ي','ی').replace('ك','ک').replace('?','؟').replace(',','،').replace(';','؛')
    return s.replace('ۀ','هٔ').strip()
def sekil(b):
    """Bir gövdenin çekimli biçimleri; 'mastar:geçmiş/geniş' fiil çekimidir."""
    if ':' in b:
        m,g=b.split(':');ge,si=(g.split('/')+[''])[:2];F=[m];on=['','ن','می'+Z,'نمی'+Z,'ب']
        for k in ('','م','ی','یم','ید','ند'): F+=[o+ge+k for o in on]
        for k in ('ه','ه'+Z+'ام','ه'+Z+'ای','ه'+Z+'ایم','ه'+Z+'اید','ه'+Z+'اند'): F+=[o+ge+k for o in on[:4]]
        if si:
            S=[si]+([si[1:]] if si.startswith('آ') else [])
            for k in ('','م','ی','د','یم','ید','ند'): F+=[o+si+k for o in ['ن','می'+Z,'نمی'+Z,'ب']]+([o+'یا'+si[1:]+k for o in 'بن'] if si[0]=='آ' else [])+[si+k for k in ['نده','م','د','ند']]
        return F
    E=['','یم','ید','ی','م','ت','ش','مان','تان','شان','ان','ها','های','هایی','اند','ند','ٔ','تر','ترین']
    E+=[Z+x for x in ['ها','های','هایی','هایم','هایت','هایش','هایمان','هایتان','هایشان','تر','ترین','تری','ای','ام','ات','اش','اند','ایم','اید','مان','تان','شان']]
    F=[b+x for x in E]
    if b[-1] in 'اوی': F+=[b+'ست']
    F+=[b+x for x in ['هایم','هایت','هایش','هایشان','هایمان']]
    if b[-1] in 'او': F+=[b+x for x in ['یی','یم','یت','یش','یمان','یشان','یان','ی']]
    if b[-1]=='ه': F+=[b[:-1]+'گان',b[:-1]+'گی',b[:-1]+'هٔ']
    return F
def varmi(bic,t): return re.search('(?<![%s])(%s)(?![%s])'%(HRF,'|'.join(map(re.escape,sorted(bic,key=len,reverse=True))),HRF),t)
GEN={}
def coz(f):
    U=dict(kelimeler=[],kullanim=[],bosluk=[],durum=[],diyaloglar=[],esle=[],kur=[]);b=None;cur=None;L=[];ek={}
    for no,l in enumerate(open(f),1):
        l=l.strip()
        if l.startswith('#O '): ek.update(x.split('=',1) for x in l[3:].replace('~',Z).split(';') if x.strip())
        elif l: L.append((no,l))
    ek={k.strip():v.strip() for k,v in ek.items()};O=Ok({**GEN,**ek})
    for k,v in ek.items():
        if k not in('عمر','مهر','کشتی','رسید'): GEN.setdefault(k,v)   # bir ünitede verilen okunuş sonrakilerde de geçerli
    def ok(m,b=True): return O.cevir(fa(m),b)
    def t(m): return temiz(fa(m))
    for no,l in L:
        try:
            if l[0]=='#':
                b=l[1];a=l[3:].split('|')
                if b=='U': U.update(no=int(a[0]),ad=t(a[1]),alan=a[2],adTr=a[3])
                elif b=='D':
                    kis={};say=[0,1]
                    for x in a[3].split(','):
                        n,c=x.split('=');i=0 if c=='k' else 1;kis[n]=say[i];say[i]+=2
                    cur=dict(baslik=t(a[0]),baslikTr=a[1],alan=U['alan'],durum=a[2],kisiler=kis,satirlar=[]);U['diyaloglar'].append(cur)
                elif b in 'HI':
                    cur=dict(baslik=t(a[0]),baslikTr=a[1],alan=a[2],tur=a[3],paragraflar=[],sorular=[]);U['hikaye' if b=='H' else 'bilgi']=cur
                continue
            p=l.split('|')
            if b=='K':
                w,tu,tr,tan,o,otr,kal,bic=p[:8]
                F=[]
                for x in ([fa(w)] if not bic.strip() else [])+[fa(y) for y in bic.split(' ') if y]: F+=sekil(x.replace('+',' '))
                k=dict(k=t(w),ok=ok(w,False),t=tur(tu),tr=tr,tanim=t(tan),ornek=t(o),ornekOk=ok(o),ornekTr=otr,kalip=[[t(x.split('=')[0]),x.split('=')[1],ok(x.split('=')[0],False)] for x in re.split(r';(?=[^;=]*=)',kal) if x],bicim=list(dict.fromkeys([t(w)]+F)))
                if len(p)>8 and p[8]: k['not']=p[8]
                U['kelimeler'].append(k)
            elif b=='Q':
                c=[t(x) for x in p[1].split('/')];U['kullanim'].append(dict(s=t(p[0]),c=c,d=0,tr=p[2],n=t(p[3])));assert '___' in p[0] and len(set(c))==3
            elif b=='B':
                c=[t(x) for x in re.split('[,،]',p[0])];i=[n for n,k in enumerate(U['kelimeler']) if c[0] in k['bicim']][0];assert '___' in p[1] and len(set(c))==3
                U['bosluk'].append(dict(s=t(p[1]),c=c,d=0,tr=p[2],k=i))
            elif b=='G':
                k=[x for x in U['kelimeler'] if x['k']==t(p[0])][0];k['gunluk']=[[t(x.split('=')[0]),x.split('=')[1],ok(x.split('=')[0])] for x in re.split(r';(?=[^;=]*=)',p[1])];assert len(k['gunluk'])==3
            elif b=='S':
                def g(x):
                    m=re.fullmatch(r'(.+?)([123])',x.strip());return [y for y in U['kelimeler'] if y['k']==t(m.group(1))][0]['gunluk'][int(m.group(2))-1]
                c=[g(x) for x in p[1:4]];U['durum'].append(dict(s=p[0],c=[x[0] for x in c],d=0,n=c[0][1]));assert len(p)==4
            elif b=='D':
                i=l.index(':');e,u=l[i+1:].strip().split('|');assert l[:i] in cur['kisiler'];cur['satirlar'].append([l[:i],t(e),u,ok(e)])
            elif b=='E': assert len(p)==2;U['esle'].append([t(x) for x in p])
            elif b in 'HI':
                if l[0]=='?': c=[t(x) for x in p[2].split('/')];assert len(c)==3;cur['sorular'].append(dict(s=t(p[0][1:]),tr=p[1],c=c,d=0))
                else: assert len(p)==2;cur['paragraflar'].append([t(p[0]),p[1]])
            elif b=='R': U['kur'].append(dict(tr=p[0],parca=[t(x) for x in p[1].split('/')],sahte=[t(x) for x in p[2].split('/')]))
        except Exception as e: print('HATA',os.path.basename(f),no,repr(e),l[:110]);sys.exit(1)
    U['id']=os.path.basename(f)[:-4]
    if not U['bosluk']:kendi(U,[fa(l.split('|')[4]) for l in open(f).read().split('#K')[1].split('\n#')[0].strip().split('\n')])
    assert int(U['id'][3:])==U['no'],f
    U['_yok']=sorted(O.yok);U['_gor']=O.gor;return U
CUM=r'(?<=[.!؟]») |(?<=[.!؟]) '
def metinler(U):
    return (' '.join(p[0] for p in U['hikaye']['paragraflar']),' '.join(s[1] for x in U['diyaloglar'] for s in x['satirlar']),' '.join(p[0] for p in U['bilgi']['paragraflar']))
def test(U):
    """Bağlam testi: hikâye/diyalogdan cümle, kelime yerine boşluk; çeldiriciler başka türden."""
    src=[];R=[];rnd=random.Random(U['no']);used=set()
    for p,_ in U['hikaye']['paragraflar']: src+=re.split(CUM,p)
    d=[s[1] for x in U['diyaloglar'] for s in x['satirlar']]+[p for q,_ in U['bilgi']['paragraflar'] for p in re.split(CUM,q)]
    for i,k in enumerate(U['kelimeler']):
        ad=None
        for hav in (src,d):
            c=[s for s in hav if varmi(k['bicim'],s) and s not in used and 5<=len(s.split())<=24]
            if c: ad=min(c,key=lambda s:abs(len(s.split())-11));break
        if not ad: ad=k['ornek']
        used.add(ad)
        if ad.count('«')!=ad.count('»'): ad=re.sub('[«»]','',ad)
        tk=set(k['t'].split(' / '))
        o=[j for j,x in enumerate(U['kelimeler']) if j!=i and not tk&set(x['t'].split(' / ')) and not varmi(x['bicim'],ad)]
        if len(o)<2:o=[j for j,x in enumerate(U['kelimeler']) if j!=i and not varmi(x['bicim'],ad)]
        c=rnd.sample(o,2);m=varmi(k['bicim'],ad)
        R.append(dict(s=ad[:m.start()]+'___'+ad[m.end():],c=[m.group(0)]+[U['kelimeler'][j]['k'] for j in c],d=0,k=i))
    return R
def gez(x):
    if isinstance(x,str): yield x
    elif isinstance(x,list):
        for y in x: yield from gez(y)
    elif isinstance(x,dict):
        for a,y in x.items():
            if a not in('bicim','not') and a[0]!='_': yield from gez(y)
def kendi(U,ham):
    """Hafif ünite (#G #Q #B #S #E #R yok): boşluk ve cümle kurma, kartlardaki örnek cümlelerden üretilir."""
    rnd=random.Random(U['no']+77);KK=U['kelimeler'];U['hafif']=1
    for i,k in enumerate(KK):
        s=k['ornek'];m=varmi(k['bicim'],s);assert m,k['k'];tk=set(k['t'].split(' / '))
        o=[j for j,x in enumerate(KK) if j!=i and not tk&set(x['t'].split(' / ')) and not varmi(x['bicim'],s)]
        if len(o)<2:o=[j for j,x in enumerate(KK) if j!=i and not varmi(x['bicim'],s)]
        U['bosluk'].append(dict(s=s[:m.start()]+'___'+s[m.end():],c=[m.group(0)]+[KK[j]['k'] for j in rnd.sample(o,2)],d=0,tr=k['ornekTr'],k=i))
    say=0
    for i in sorted(range(20),key=lambda i:abs(len(KK[i]['ornek'].split())-5)):
        P=[]
        for w in ham[i].split():
            if P and (P[-1][-1] in 'ِٔ' or P[-1] in ('از','به','در','با','برای','این','آن','یک','هر','چه') or w.startswith('را')): P[-1]+=' '+w
            else: P.append(w)
        P=[temiz(x) for x in P]
        if len(P)<3 or len(set(P))<len(P): continue
        sah=[x['k'] for x in rnd.sample(KK,20) if not varmi(x['bicim'],KK[i]['ornek'])][:2]
        U['kur'].append(dict(tr=KK[i]['ornekTr'],parca=P,sahte=sah));say+=1
        if say==8: break
def bak(U,say):
    e=[];enaz,encok,hedef,satir=SINIR[U['id'][:2]];W=[k['k'] for k in U['kelimeler']]
    for w in W:
        if len(say[w])>1:e.append('başka ünitede de var: %s %s'%(w,say[w]))
    if U['_yok']:e.append('okunuşu yok: '+' '.join(U['_yok']))
    if sorted(x['k'] for x in U['bosluk'])!=list(range(20)): e.append('bosluk %s'%[w for i,w in enumerate(W) if [x['k'] for x in U['bosluk']].count(i)!=1])
    ht,dt,it=metinler(U);hep=' '.join((ht,dt,it))
    y=[k['k'] for k in U['kelimeler'] if not varmi(k['bicim'],hep)]
    if y:e.append('metinlerde eksik %s'%y)
    dis=[k['k'] for k in U['kelimeler'] if not varmi(k['bicim'],ht)]
    for a,m in ADET.items():
        if len(U[a])!=m and not(U.get('hafif') and a in('kullanim','durum','esle')):e.append('%s %d, %d olmalı'%(a,len(U[a]),m))
    if (len(U['diyaloglar']) or 2*bool(U.get('hafif')),len(U['hikaye']['sorular']),len(U['bilgi']['sorular']),len(U['bilgi']['paragraflar']))!=(2,8,4,3):e.append('diyalog, soru ya da paragraf sayısı')
    if 20-len(dis)<hedef:e.append('hikâyede %d hedef kelime var, en az %d olmalı; eksik %s'%(20-len(dis),hedef,dis))
    n=len(ht.split())
    if not enaz<=n<=encok:e.append('hikâye boyu %d'%n)
    if U['diyaloglar'] and min(len(x['satirlar']) for x in U['diyaloglar'])<satir:e.append('diyalog boyu')
    if len(it.split())<{'a1':90,'a2':120,'c1':250}.get(U['id'][:2],170):e.append('bilgi metni kısa')
    for k in U['kelimeler']:
        if 'gunluk' not in k and not U.get('hafif'):e.append('günlük cümle eksik '+k['k']);continue
        if len(k['kalip'])!=2 and not U.get('hafif'):e.append('kalıp? '+k['k'])
        for s in [k['ornek']]+[x[0] for x in k.get('gunluk',[])+k['kalip']]:
            if not varmi(k['bicim'],s):e.append('%s geçmiyor: %s'%(k['k'],s))
    for q in U['hikaye']['sorular']+U['bilgi']['sorular']:
        if len(set(q['c']))<3:e.append('soru '+q['s'])
    for s in gez(U):
        if AR.search(s):
            if re.search('(?<![%s])(ن?می|ها|های|هایی) '%HRF,s.replace('_','ب')+' ') or Z+' ' in s or ' '+Z in s or '  ' in s:e.append('yazım? '+s[:80])
            if U['_yok'] and '?' in s:continue
            if re.search('[a-zçğıöşü~{}=]',s.lower().replace('i̇','i')):e.append('karışık yazı? '+s[:80])
    print(U['id'],U['adTr'],'| hikâyede %d/20'%(20-len(dis)),dis if dis else '','| H',n,'I',len(it.split()),'D',[len(x['satirlar']) for x in U['diyaloglar']],'→',e or 'TAMAM');return e
if __name__=='__main__':
    hata=0;Us=[coz(f) for f in sorted(glob.glob(K+'/kaynak/*.txt'),key=lambda f:(('/a2-' in f)+2*('/a1-' in f)+3*('/c1-' in f),f))]   # önce B1, B2; sonra A2, A1, en son C1: okunuşları öncekileri etkilemesin
    say=collections.defaultdict(list)
    for U in Us:
        for k in U['kelimeler']: say[k['k']].append(U['id'])
    for U in Us: hata+=len(bak(U,say));U['test']=test(U) if not hata else []
    if '-y' in sys.argv:
        from okunus import sozluk;TEMEL=set(sozluk())|set(json.load(open(K+'/sozluk_ek.json')))   # son ünitede ilk kez görülen kelimelerin okunuşu: göz gezdirmek için
        once=set().union(*[set(U['_gor']) for U in Us[:-1]]) if len(Us)>1 else set()
        print(' '.join('%s=%s'%(a,b) for a,b in Us[-1]['_gor'].items() if a not in once and b[0]!='?' and a not in TEMEL))
    if hata: print('hata:',hata,'- hiçbir dosya yazılmadı');sys.exit(1)
    H=[]
    for U in sorted(Us,key=lambda u:u['id']):
        tum=' '.join(gez(U))
        for k in U['kelimeler']: k['bicim']=[b for b in k['bicim'] if b==k['k'] or varmi([b],tum)]
        U.pop('_yok');U.pop('_gor',0);json.dump(U,open(C+U['id']+'.json','w'),ensure_ascii=False)
        H.append(dict(id=U['id'],no=U['no'],seviye=U['id'][:2].upper(),tr=U['adTr'],ad=U['ad'],alan=U['alan'],kel='، '.join(k['k'] for k in U['kelimeler'][:6])+'…',hazir=True))
    json.dump(dict(uniteler=H),open(C+'harita.json','w'),ensure_ascii=False,indent=1)
    # Diller sayfasındaki ünite sayısı kendiliğinden güncellenir
    n=collections.Counter(x['seviye'] for x in H);p=K+'/../../diller.html';h=open(p).read()
    yeni='id="fkAc">'+', '.join('%s: %d ünite'%(a,n[a]) for a in ('A1','A2','B1','B2','C1') if n[a])+' açık · hikâye ve testle kelime<'
    h2=re.sub(r'id="fkAc">[^<]*<',yeni,h)
    if h2!=h: open(p,'w').write(h2)
    print(len(Us),'ünite hazır; hata: 0')
