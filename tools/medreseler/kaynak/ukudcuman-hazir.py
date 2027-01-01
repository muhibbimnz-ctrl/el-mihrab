"""Ünite yazmaya yardım eder (kitap bitince silinir). python3 tools/medreseler/kaynak/ukudcuman-hazir.py 3 [4 …]
ukudcuman-ham.txt.gz (tahkikten: beyitler + şerh, âyetler çözülmüş) ve ukudcuman-serhduz.txt (düzeltmeler: `ünite | tahkikte | metinde`) → ukudcuman-serhmetni.txt'deki ünite.
Ayrıca ünite dosyasındaki [[§]] işaretini, üstündeki sm'nin bulunduğu şerh sayfasını gösteren dipnota çevirir."""
import sys,re,gzip,os,importlib.util,unicodedata;nfc=lambda x:unicodedata.normalize('NFC',x)
K='tools/medreseler/kaynak/ukudcuman'
def ham():
    U={}
    for p in re.split(r'(?m)^### (?=\d+ \()',gzip.open(K+'-ham.txt.gz','rt',encoding='utf8').read())[1:]:U[int(p.split(' ')[0])]=p
    return U
def duzler():
    D={}
    if os.path.exists(K+'-serhduz.txt'):
        for l in open(K+'-serhduz.txt',encoding='utf8'):
            if l.strip() and l[0]!='#':
                u,a,b=[x.strip(' \n') for x in l.split('|')];D.setdefault(int(u),[]).append((a,b))
    return D
def metin(u,H,D):
    t=nfc(H[u]).split('### şerh\n')[1];o=[]
    for l in t.split('\n'):
        l=l.strip()
        if not l or re.fullmatch(r'\[\d+\]',l):continue
        l=re.sub(r'^«s\d+» ','',l);l=re.sub('(﴿.*?﴾)<.*?>',r'\1',l).replace('[','').replace(']','')
        if len(l.split())<=6 and not (o and o[-1].rstrip()[-1:]==':') and not re.search('[.،:﴿{]',l):continue
        o.append(l)
    t=' ⏎ '.join(o)
    t=re.sub(r'(?<![ء-ي])(عبد)(?=ال)',r'\1 ',t);t=re.sub('،و ','، و',t);t=re.sub(r'(?<![ء-ي])و (?=بالعكس|المسند)','و',t)
    for a,b in D.get(u,[]):
        a,b=(re.sub('<[^>]*>','',nfc(z)) for z in(a,b))
        hr='[\u064b-\u065f\u0670]*\\s*';x=re.compile(hr.join(re.escape(c) for c in re.sub('[\\s\u064b-\u0650\u0652-\u065f]','',a)));n=len(x.findall(t))
        if t.count(a)==1:t=t.replace(a,b);continue
        if n!=1:print('DÜZELTME',u,n,a)
        t=x.sub(lambda m:b+' ',t,count=1)
    return [x.strip() for x in t.split('⏎') if x.strip()]
if __name__=='__main__':
    H,D=ham(),duzler();f=K+'-serhmetni.txt';t=open(f,encoding='utf8').read();P=re.split(r'(?m)^(?=# \d+\.)',t);B={int(re.match(r'# (\d+)',p)[1]):p for p in P[1:]}
    os.environ.setdefault('KAY','/home/user/ukud-kaynak/kay')
    s=importlib.util.spec_from_file_location('a',K+'-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
    SP={p[1]:' '.join(x.split('‖')[0].split()) for p,x in A.yukle('ser').items()}
    for u in map(int,sys.argv[1:]):
        B[u]=f'# {u}.\n'+'\n'.join(metin(u,H,D))+'\n'
        g=f'{K}-unite/{u:02}.txt'
        if not os.path.exists(g):continue
        L=open(g,encoding='utf8').read().split('\n');bs=sm=''
        for i,l in enumerate(L):
            if l[:4]=='bs: ':bs=l;m=re.search(r'\((\d+)(?:–(\d+))?\)',l)
            if l[:4]=='sm: ':sm=A.nz(re.sub('﴿.*?﴾|{.*?}',' ',l[4:])).split()
            if '[[§]]' in l:
                y=next(((p,' '.join(sm[j:j+w])) for w in(9,7,5,4) for j in range(0,min(len(sm)-w+1,40)) for p in SP if ' '.join(sm[j:j+w]) in SP[p]),None)
                if not y:print('SAYFA BULUNAMADI',u,bs);continue
                ne=(f'{m[1]}–{m[2]}. beyitlerin' if m[2] else f'{m[1]}. beytin')+' şerhi buradan başlar' if m else 'şerhin bu parçası buradan başlar'
                L[i]=l.replace('[[§]]',f'[[ser {y[0]}|{ne}|{y[1]}]]')
        open(g,'w',encoding='utf8').write('\n'.join(L))
    open(f,'w',encoding='utf8').write(P[0]+''.join(B[u].rstrip()+'\n' for u in sorted(B)))
