"""Sarf-ı Mîr kurucusu: <klasör>/mN.txt → serh/sarfmirN.txt (python3 tools/medreseler/sarfmir_kur.py <klasör>)
p: ve ## satırlarında harekesiz Farsça kelime SOZ sözlüğünden harekelenir ("/" = izafet esresi); harekeli Arapça kelimeye dokunulmaz.
{tip kök anahtar 1-3} → çekim motorundan sîgalar (anahtar=fail/meful/masdar ise aralık yok). {{H 16|ne alındı}} → [^n] + ky:"""
import re,sys,os,glob
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);sys.path.insert(0,os.path.join(D,'..','calisma'))
import cekim
B='(Büşrâ baskısı), s. '
KIS={'E':'Mevlevî Enver Ali, Sarf-ı Mîr hâşiyesi '+B,'A':'Mevlevî Abdülalî Âsî, Sarf-ı Mîr hâşiyesi '+B,'N':'Nûr Muhammed Lâhûrî, Sarf-ı Mîr şerhi, hâşiyede naklen '+B,'H':'Sarf-ı Mîr hâşiyesi, imzasız not '+B,
'R':'Radî el-Esterâbâdî, Şerhu’ş-Şâfiye, ','M':'İbn Cinnî, el-Munsif, ','D':'Dâvûdî, Tabakātü’l-müfessirîn, ','L':'Leknevî, el-Fevâidü’l-behiyye, s. '}
SOZ={}
for l in open(os.path.join(D,'kaynak','sarfmir-soz.txt'),encoding='utf8'):
    for x in l.split():
        a=re.sub('[ً-ْٰ]','',x);SOZ[a]=x
SOZ["الخ"]="إِلَخْ";EKS={};HA=re.compile('[ً-ْٰ]');CK={}
def mak(m):
    a=m[1].split();o=CK.setdefault((a[0],a[1]),cekim.cek(a[0],a[1]));v=o[a[2]]
    if isinstance(v,str):return v
    if len(a)==3:return ' '.join(x if isinstance(x,str) else x[1] for x in v)
    i=[]
    for q in a[3].split(','):
        x,_,y=q.partition('-');i+=range(int(x),int(y or x)+1)
    s=dict(v);return ' '.join(s[j] for j in i)
def soz(t):
    def f(m):
        w,e=m[1],m[2]
        if HA.search(w):return w+e.replace('/','')
        if w not in SOZ:EKS[w]=EKS.get(w,0)+1;return w
        x=SOZ[w]
        if e=='/':x=x[:-1]+'ِ' if x[-1]=='ْ' else (x+'ِ' if x[-1] in 'یو' else x[:-1]+'ٔ' if 0 else x+'ٔ' if x[-1]=='ه' else x+'یِ' if x[-1]=='ا' else x)
        return x
    return re.sub(r'([\u0621-\u065f\u0670-\u06d3]+)(/?)',f,t)
for f in sorted(glob.glob(sys.argv[1]+'/m[0-9].txt')):
    O=[];ky=[]
    def bos():
        global ky
        if ky:
            i=max(j for j,l in enumerate(O) if l[:2] in('k:','kd','dk','or','hd','| ') or l[:3] in('tb:','ck:'));O[i+1:i+1]=[f'ky: {a} | {b}' for a,b in ky];ky=[]
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n')
        if l.startswith('##') or l.startswith('oz:') or l.startswith('b:') or (l.startswith('p:') and O and not O[-1].startswith('p:')):bos()
        def r(m):
            s,_,w=m[1].partition('|');a,_,b=s.strip().partition(' ');t=(KIS[a]+b,w.strip());assert w.strip(),l
            if t not in ky:ky.append(t)
            return f'[^{ky.index(t)+1}]'
        l=re.sub(r' ?\{\{(.+?)\}\}',r,l);l=re.sub(r'\{([a-z_0-9]+ [^{}]+)\}',mak,l)
        if l.startswith('p:'):l='p:'+soz(l[2:])
        elif l.startswith('##'):a,_,b=l[2:].partition('|');l='##'+soz(a)+'|'+b
        elif l.startswith('w:'):l='w:'+'; '.join((lambda a,b:soz(a)+' = '+b)(*x.split(' = ',1)) for x in re.split(r'; (?=[\u0621-\u064a\u066e-\u06d5])',l[2:]))
        O.append(l)
    bos();open(os.path.join(D,'serh','sarfmir'+re.search(r'm(\d)\.',f)[1]+'.txt'),'w',encoding='utf8').write('\n'.join(O)+'\n')
if EKS:print('SÖZLÜKTE YOK:',' '.join(EKS))
