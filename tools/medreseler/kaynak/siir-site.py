"""siir ve makamat'ı siteye tanıtır: telhis/sakaid düzeninin aynısı (telhis-site.py), yeni kitap o şartlara eklenir.
Deneme: CIKTI=<klasör>/data/medreseler python3 tools/medreseler/kaynak/siir-site.py siir <klasör>   ·   Dalda: … siir --yaz. Tekrar çalıştırılabilir."""
import sys,re,json,os
if len(sys.argv)<3:sys.exit(__doc__)
K=sys.argv[1];assert K in('siir','makamat')
HE='' if sys.argv[2]=='--yaz' else sys.argv[2].rstrip('/')+'/';CK=os.environ.get('CIKTI','data/medreseler')
if HE:os.makedirs(HE,exist_ok=True)
oku=lambda f:open(HE+f if HE and os.path.exists(HE+f) else f,encoding='utf8').read()
def yaz(f,s):open(HE+f,'w',encoding='utf8').write(s)
s=oku('medreseler.js')
# telhis'in bulunduğu bütün listeler ve şartlar
for m in reversed(list(re.finditer(r"'telhis','sakaid'(?:,'(?:siir|makamat)')*",s))):
    if f"'{K}'" not in m[0]:s=s[:m.end()]+f",'{K}'"+s[m.end():]
for m in reversed(list(re.finditer(r"k==='telhis'\|\|k==='sakaid'(?:\|\|k==='(?:siir|makamat)')*",s))):
    if f"'{K}'" not in m[0]:s=s[:m.end()]+f"||k==='{K}'"+s[m.end():]
assert s.count(f"k==='{K}'")>=5,s.count(f"k==='{K}'")
yaz('medreseler.js',s)
def say(o):return len(o.split()) if isinstance(o,str) else sum(map(say,o.values() if isinstance(o,dict) else o)) if isinstance(o,(list,dict)) else 0
U=json.load(open(f'{CK}/serh/{K}.json',encoding='utf8'));M=json.load(open(f'{CK}/metin/{K}.json',encoding='utf8'))
s=oku('medreseler-veri.js')
for ad,n in (('OKU',len(U)),('SERH',round(say(U)/45.5)),('KEL',say(M))):
    m=re.search(r'const '+ad+r'=(\{.*?\})',s);o=json.loads(m[1]);sr=list(o)==sorted(o);o[K]=n
    s=s[:m.start(1)]+json.dumps(dict(sorted(o.items())) if sr else o,separators=(',',':'),ensure_ascii=False)+s[m.end(1):]
yaz('medreseler-veri.js',s)
