# Nâşirin nüsha ayraçlarını bulup metin-duzelt.txt'ye ekler: ayrac.py <cilt> <ilk basılı sayfa> <son> [yaz]
# "(…) (n)" biçiminde olup metinde bulunmayan ayraçlar, tek satırlık ayraçlı başlıklar ve metindeki köşeli başlıklar
import json,re,sys,os
sys.path.insert(0,'yardimci')
K=os.environ.get('KAY','/home/claude/kay');c,a,b=map(int,sys.argv[1:4]);D='metin-duzelt.txt'
import unicodedata
def n(s):
    s=''.join(x for x in unicodedata.normalize('NFD',s) if not unicodedata.combining(x));s=re.sub('[أإآٱ]','ا',s).replace('ى','ي').replace('ة','ه');return re.sub(r'[^\u0621-\u064a]','',s)
var=set(open(D,encoding='utf8').read().split('\n'));cik=[]
R=re.compile(r'\[?\(([^()\n]+)\)(\s*\([٠-٩]+\))')
sf={}
for f in sorted(os.listdir(K+'/sm')):
    j=json.load(open(f'{K}/sm/{f}'));m=re.search(r'\(([٠-٩]+)/ ([٠-٩]+)\)',j['citation']['markdown'])
    cc,ss=(int(x.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789'))) for x in m.groups())
    if cc==c:sf[ss]=j['text']
for s in range(a,b+1):
    if s not in sf:print('YOK',s);continue
    t=sf[s];u,_,g=t.partition('\n===\n');M=n(u)
    for m in R.finditer(g):
        if not re.search('[\u0621-\u064a]',m[1]):continue
        if n(m[1]) in M:continue
        cik.append(f'{c}/{s}|({m[1]}){m[2]}|{m[1]}{m[2]}|nâşir ayracı')
    for l in g.split('\n'):
        m=re.fullmatch(r'\(([^()]+)\)\s*',l)
        if m and (n(m[1]) not in M or n(m[1])[:3] in('فصل','باب','كتا')):cik.append(f'{c}/{s}|{l.strip()}|{m[1]}|başlık')
    for l in u.split('\n'):
        if re.fullmatch(r'\s*(\[.*\]|(فَ?صْ?لٌ?|بَ?ابُ?|كِ?تَ?ابُ?)[ \[].*)\s*',l) and len(l)<120:cik.append(f'{c}/{s}|{l}\\n||ara başlık; şerhte duruyor')
Z=lambda x:unicodedata.normalize('NFC','|'.join(x.split('|')[:2]))
V={Z(v) for v in var};cik=[x for x in cik if Z(x) not in V]
print('\n'.join(cik))
if len(sys.argv)>4:open(D,'a',encoding='utf8').write('\n'.join(cik)+'\n')
