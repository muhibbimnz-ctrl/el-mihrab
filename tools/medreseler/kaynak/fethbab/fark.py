"""Yazılan ünitelerin Arapçasını ikinci kopya ($KAY/ham.txt, OpenITI ShamAY0033181) ile kelime kelime karşılaştırır: KAY=… python3 tools/medreseler/kaynak/fethbab/fark.py
Çıkan her fark metin-duzelt.txt'de olmalıdır; AÇIKLANMAYAN 0 olmadıkça metin tamam sayılmaz."""
import json,re,os,glob,difflib,importlib.util
s=importlib.util.spec_from_file_location('a','tools/medreseler/kaynak/serh-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
nz=lambda t:re.sub('[ئؤ]','ء',A.nz(t)).replace('يء','ء').split()
t=open(os.environ['KAY']+'/ham.txt',encoding='utf8').read().split('#META#Header#End#')[-1];t=t[t.find('# بسم الله الرحمن الرحيم'):]
z='# فصل في صلاة الكسوف والخسوف والاستسقاء';i=t.find(z);j=t.find(z,i+9);t=t[:i]+t[j:] if j>0 else t # ikinci kopyada 1/344-345 iki defa yazılmış
t=re.sub(r'ms\d+|PageV\d+P\d+','',t).replace('\n~~',' ')
H=nz(t);U=[]
for i in range(len(glob.glob('data/medreseler/serh/fethbab/*.json'))):
    for o in json.load(open(f'data/medreseler/serh/fethbab/{i}.json',encoding='utf8'))['o']:
        if o.get('h'):U+=nz(o['h'][0])
        for c in o['c']:
            for x in c:U+=nz(x[1])
H=H[:len(U)+400];S=difflib.SequenceMatcher(None,U,H,autojunk=False);B=S.get_opcodes()
if B[-1][0]=='insert':B=B[:-1]
DZ=[(nz(l.split('|')[1]),nz(l.split('|')[2])) for l in open('tools/medreseler/kaynak/fethbab/metin-duzelt.txt',encoding='utf8') if '|' in l and l[0]!='#']
DZ+=[(nz(l.split('|')[1]),nz(l.split('|')[0])) for l in open('tools/medreseler/kaynak/fethbab/fark-bilinen.txt',encoding='utf8') if '|' in l and l[0]!='#']
n=0
for k,a,b,c,d in B:
    if k=='equal':continue
    u,h=U[a:b],H[c:d]
    if ''.join(u)==''.join(h):continue
    ok=any(all(x in y[1] for x in u) and all(x in y[0] for x in h) for y in DZ);n+=not ok
    print('düzeltme' if ok else 'AÇIKLANMAYAN',' '.join(U[max(0,a-3):a]),'[',' '.join(u),'|',' '.join(h),']')
print(len(U),'kelime · açıklanmayan fark',n)
