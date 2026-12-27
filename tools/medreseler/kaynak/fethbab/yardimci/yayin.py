"""Biten PDF ciltlerini main ağacına hazırlar. Kullanım: yayin.py <main ağacı> <kaç PDF cildi yayında olacak> "açıklama"
Dalda derlenmiş data/medreseler/serh/fethbab'dan yalnız biten ciltlerin üniteleri kopyalanır; sayılar ve sürümler yeniden yazılır. PDF, denetim ve kayıt ayrıca yapılır."""
import json,re,sys,os,shutil,glob
W,N,AC=sys.argv[1],int(sys.argv[2]),sys.argv[3];R='/home/user/el-mihrab';K='tools/medreseler/kaynak/fethbab'
PC=[[x.strip() for x in l.split('|')] for l in open(f'{R}/{K}/pdf-cilt.txt',encoding='utf8') if l.strip() and l[0]!='#'][:N]
FF=sorted(os.path.basename(f)[:-4] for f in glob.glob(f'{R}/{K}/unite/*.txt'));n=sum(f<=PC[-1][2] for f in FF)
# kaynak ve derlenmiş üniteler
for y in glob.glob(f'{W}/{K}/unite/*.txt'):os.remove(y)
shutil.copytree(f'{R}/{K}',f'{W}/{K}',dirs_exist_ok=True,ignore=shutil.ignore_patterns('unite','__pycache__'))
os.makedirs(f'{W}/{K}/unite',exist_ok=True)
for f in FF[:n]:shutil.copy(f'{R}/{K}/unite/{f}.txt',f'{W}/{K}/unite/')
for f in('tools/medreseler/fethbab_pdf.py','tools/medreseler/serh/DEVAM-FETHBAB.md'):shutil.copy(f'{R}/{f}',f'{W}/{f}')
S='data/medreseler/serh/fethbab';shutil.rmtree(f'{W}/{S}',ignore_errors=True);os.makedirs(f'{W}/{S}')
L=json.load(open(f'{R}/{S}.json',encoding='utf8'))[:n];json.dump(L,open(f'{W}/{S}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
kel=tum=dip=0
for i in range(n):
    s=open(f'{R}/{S}/{i}.json',encoding='utf8').read();z=json.loads(s);shutil.copy(f'{R}/{S}/{i}.json',f'{W}/{S}/{i}.json')
    tum+=len(re.sub(r'[\[\]{}",:]',' ',s).split());kel+=sum(len(o.get('m','').split())+sum(len(y[1].split()) for c in o['c'] for y in c) for o in z['o']);dip+=sum(len(o.get('d') or []) for o in z['o'])
son=[L[-1]['c'],L[-1]['sf'].split('–')[-1]]
def yaz(f,g):
    s=open(f'{W}/{f}',encoding='utf8').read();y=g(s);assert y!=s,f;open(f'{W}/{f}','w',encoding='utf8').write(y)
def veri(s):
    for a,v in(('OKU',n),('SERH',round(tum/47)),('KEL',kel)):s,k=re.subn(rf'(const {a}=\{{.*?"fethbab":)\d+',rf'\g<1>{v}',s,count=1);assert k,a
    s,k=re.subn(r"fethbab:\['Tahâret'[^\]]*\]","fethbab:["+','.join(f"'{x[0]}'" for x in PC)+"]",s,count=1);assert k
    s,k=re.subn(r"(fethbab:\['Fethu[^\n]*?tam tercüme ve izahla\. )[^']*'",lambda m:m[1]+AC+"'",s,count=1);assert k;return s
yaz('medreseler-veri.js',veri)
yaz('medrese.js',lambda s:re.sub(r"cSerh\('fethbab', 'Fethu bâbi’l-inâye[^']*', ('[^']*'), \d+\)",lambda m:f"cSerh('fethbab', 'Fethu bâbi’l-inâye{'' if N==len(PC) and 'Kitap tamam' in AC else ' ('+str(L[-1]['c'])+'. cilt)'}', {m[1]}, {n})",s))
v=int(re.search(r"medreseler-veri\.js\?v=(\d+)",open(f'{W}/sw.js',encoding='utf8').read())[1])
for f in('medreseler.html','sw.js'):yaz(f,lambda s:s.replace(f'medreseler-veri.js?v={v}',f'medreseler-veri.js?v={v+1}'))
sv=[]
def sw(s):
    a=int(re.search(r'mihrab-v(\d+)',s)[1]);sv.append(a+1);return s.replace(f'mihrab-v{a}',f'mihrab-v{a+1}')
yaz('sw.js',sw);print(n,'ünite',kel,'Arapça kelime',tum,'toplam kelime',dip,'dipnot; son sayfa',son,'sw',sv)
