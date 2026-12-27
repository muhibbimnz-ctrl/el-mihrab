"""el-İhtiyâr ünitelerini derler (depo kökünden): KAY=… python3 tools/medreseler/kaynak/ihtiyar-kur.py <cilt>
ihtiyar-unite/<cilt>/NNN.txt + ihtiyar-metin/<cilt>.obek → serh/ihtiyar<0-9>.txt (serh.py okur) ve kaynak/ihtiyar.txt (--fark için).
Ünite biçimi:  ## Arapça | Türkçe · g: giriş · bs: öbek başlığı · `12 tercüme…` (12: metin öbeğinin numarası; sıra atlanamaz; Arapça oradan gelir)
 tercümede {…} el-Muhtâr'ın karşılığı · hr: ز konu; ف konu (öbekteki her harf için bir madde) · k: kd: dk: ms: mh: or: hd: tb: | · N anahtar c/s | ne alındı | ibare · oz: al: s:"""
import sys,re,glob,os,json,functools,importlib.util
C=sys.argv[1];K='tools/medreseler/kaynak/';AY=json.load(open(K+'ihtiyar-unite/kaynak.json',encoding='utf8'));KAYN=AY['kaynak']
sp=importlib.util.spec_from_file_location('a',K+'serh-ara.py');A=importlib.util.module_from_spec(sp);sp.loader.exec_module(A)
HR={'س':'Ebû Yûsuf','م':'Muhammed','سم':'Ebû Yûsuf ile Muhammed','ز':'Züfer','ف':'Şâfiî'}
ER=0;dip=0;KUL=set();uy=[]
def ha(*a):
    global ER
    ER+=1;print(*a)
def hazir(c):return {int(l.split('\t')[0]):l.rstrip('\n').split('\t')[1:] for l in open(f'{K}ihtiyar-metin/{c}.obek',encoding='utf8') if l[0]!='#'}
def yakin(k,c,q):
    import difflib
    w=A.yukle(k)[c].split();n=len(q.split());b=max((difflib.SequenceMatcher(None,q,' '.join(w[i:i+n])).ratio(),i) for i in range(len(w)));return ' '.join(w[max(0,b[1]-3):b[1]+n+4])
@functools.lru_cache(None)
def yy(x):   # ibare karşılaştırması: dua cümleleri ve hemze taşıyıcıları sayılmaz
    x=x.replace('ؤ','و').replace('ئ','ي').replace('ء','')
    for q in ('رحمه الله تعالي','رحمهما الله تعالي','رحمهم الله تعالي','رحمه الله','رحمهما الله','رحمهم الله','عليه الصلاه والسلام','عليه السلام','صلي الله تعالي عليه وسلم','صلي الله عليه وسلم','رضي الله تعالي عنهما','رضي الله تعالي عنه','رضي الله عنهما','رضي الله عنهم','رضي الله عنها','رضي الله عنه'):x=x.replace(q,'')
    return ' '.join(x.split())
def ky(key,ne,an,yer):
    k,p=key.split(' ',1)
    if k not in KAYN:ha('ANAHTAR BİLİNMİYOR',yer,key);return '?'
    B=A.yukle(k);c=tuple(map(int,p.split('/'))) if '/' in p else (1,int(p));q=A.nz(an);KUL.add(k)
    if c not in B:ha('SAYFA YOK',yer,key)
    elif len(q.split())<3 and len(q)<12:ha('İBARE KISA',yer,key,q)
    elif yy(q) not in yy(B[c]):ha('İBARE YOK',yer,key,'|',q,'→',[A.ad(x) for x in B if q in B[x]][:5],'≈',yakin(k,c,q))
    return KAYN[k][0]+' '+(str(c[1]) if KAYN[k][2] else p)
ciltler=[C] if C!='hepsi' else [str(i) for i in range(1,6) if os.path.isdir(f'{K}ihtiyar-unite/{i}')]
T=[];MET=[]
for c in ciltler:
    M=hazir(c);sira=1
    for f in sorted(glob.glob(f'{K}ihtiyar-unite/{c}/[0-9]*.txt')):
        u=c+'-'+os.path.basename(f)[:-4];bas=[];B=[];son=[]
        for l in open(f,encoding='utf8'):
            l=l.rstrip()
            if not l:continue
            if l[:4]=='bs: ':B.append([l])
            elif re.match('(oz|al|s): ',l):son.append(l)
            elif B:B[-1].append(l)
            else:bas.append(l)
        T+=['# '+u]+bas
        for b in B:
            P=[];TR=[];N={};R=[];hr=[];ilk=''
            for l in b[1:]:
                m=re.match(r'(\d+) (.*)',l)
                if m:
                    n=int(m[1])
                    if n!=sira:ha('SIRA',u,'beklenen',sira,'gelen',n)
                    if n not in M:sys.exit(f'{u} öbek yok {n}')
                    x=M[n][2];sira=n+1;P.append(x);MET.append(x);TR.append(m[2]);H=re.findall('‹(.*?)›',x);ilk=ilk or M[n][0]
                    if not(c=='1' and n<5):hr+=H   # mukaddimede harflerin kendisi sayılır
                    a_=len(re.findall(r'\(',x));t_=m[2].count('{')
                    if m[2].count('{')!=m[2].count('}'):ha('SÜSLÜ AYRAÇ',u,n)
                    if bool(a_ or ')' in x)!=bool(t_):ha('İKİ RENK',u,n,'Arapça ( ) :',a_,'tercüme { } :',t_)
                    av,tv=x.count('﴿'),len(re.findall('﴿|“',m[2]))
                    if av>tv:ha('ÂYET TIRNAĞI AZ',u,n,av,tv)
                    kr=len(m[2].split())/max(1,len(x.split()))
                    if kr<.85 or kr>2.6:uy.append(f'{u} öbek {n} tercüme oranı {kr:.2f}')
                elif l[:2]=='N ':
                    y=[z.strip() for z in l[2:].split('|')]
                    if len(y)!=3:ha('N biçimi',u,l);continue
                    if y[0] in N:ha('N iki kere',u,y[0])
                    N[y[0]]=(y[1],y[2])
                elif l[:4]=='hr: ':
                    h=[z.strip().split(' ',1) for z in l[4:].split(';')];q=[]
                    for z in h:
                        if z[0] not in HR:ha('HARF?',u,l);continue
                        q.append(f'‹{z[0]}› {z[1]}: **{HR[z[0]]}** ayrılır')
                    R.append(('k','k: **Harfler.** '+'; '.join(q)+'.'));kul=[z[0] for z in h];hr=[x for x in hr if True];b_hr=kul
                    if sorted(kul)!=sorted(hr):ha('HARF SAYISI',u,b[0][:40],'metinde',hr,'izahta',kul)
                    hr=[]
                else:
                    if not re.match(r'(k|mh|ms|kd|dk|or|hd|tb): |\|',l):sys.exit(f'{u} satır: {l[:80]}')
                    R.append((l.split(':')[0] if l[0]!='|' else '|',l))
            if hr:ha('HARF İZAHSIZ',u,b[0][:40],hr)
            if not P:sys.exit(f'{u}: {b[0]} metinsiz')
            for t,l in R:
                if t in('k','kd','dk') and '[[' not in l and not l.startswith('k: **Harfler'):ha('DİPNOTSUZ',u,l[:70])
            G=[l for z in('k','mh','ms','kd','dk') for t,l in R if t==z]+[l for t,l in R if t in('or','hd')]
            tab=[l for t,l in R if t in('tb','|')];m={}
            def gg(x):
                if x[1] not in N:ha('NOTU YOK',u,b[0][:40],x[1]);N[x[1]]=('?','')
                m.setdefault(x[1],len(m)+1);return '[^%d]'%m[x[1]]
            sr=[re.sub(r'\[\[(.+?)\]\]',gg,l) for l in G+tab]
            if set(N)-set(m):ha('KULLANILMAYAN NOT',u,set(N)-set(m))
            if not any(l[:3]=='k: ' for l in sr):sr.insert(0,'k: Bu öbekte açıklanacak kapalı bir yer yoktur.') if False else ha('k: YOK',u,b[0])
            # metin kelimesi · tercüme satırları
            T+=[b[0]]+['p: '+x for x in P]+['t: '+('¶' if i else '')+x for i,x in enumerate(TR)]+sr+[f'ky: {ky(k_,N[k_][0],N[k_][1],u)} | {N[k_][0]}' for k_ in m]
            dip+=len(m)
        S=[len([l for l in son if l.startswith(z)]) for z in('oz: ','al: ','s: ')]
        if not(3<=S[0]<=6 and S[1]>=3 and S[2]>=4):ha('SAYI',u,S)
        T+=son+['']
    print(c,'. cüz: öbek',sira-1,'/',len(M))
mk=[l.rstrip('\n') for l in open(K+'ihtiyar-unite/00.txt',encoding='utf8') if l.strip()]
for q in sorted(KUL):
    if KAYN[q][0] not in {l.strip('| ').split(' ')[0] for l in mk if l[0]=='|'}:ha('MUKADDİMEDE RUMUZ YOK',q)
for g in glob.glob('tools/medreseler/serh/ihtiyar[0-9].txt'):os.remove(g)
# en çok 10 dosya
bol=[i for i,l in enumerate(T) if re.match(r'# \d-\d',l)];adet=-(-len(bol)//10);J=[0]+[bol[i] for i in range(adet,len(bol),adet)]+[len(T)]
for g in range(len(J)-1):open(f'tools/medreseler/serh/ihtiyar{g}.txt','w',encoding='utf8').write('# el-İhtiyâr; ihtiyar-unite/ klasöründen ihtiyar-kur.py ile derlenir, elle değiştirilmez\n'+('\n'.join(mk)+'\n' if g==0 else '')+'\n'.join(T[J[g]:J[g+1]])+'\n')
open(K+'ihtiyar.txt','w',encoding='utf8').write('# ihtiyar-metin/*.obek dosyalarından; ihtiyar-kur.py yazar\n'+'\n'.join(MET)+'\n')
print('\n'.join(uy));print(len(bol),'ünite',dip,'dipnot · hata',ER)
