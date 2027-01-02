"""hikem'ı siteye tanıtır (KELSIZ, RUMUZLU; sorusu vardır, SORUSUZ'a girmez).
Deneme: CIKTI=<klasör>/data/medreseler python3 tools/medreseler/kaynak/hikem-site.py <klasör>  → site dosyalarının denemelik kopyasını o klasöre yazar.
Yayında: … --yaz  → depodaki dosyaları değiştirir (yalnız kitap bitince ve sahibinin onayıyla). Tekrar çalıştırılabilir."""
import sys,re,json,os
if len(sys.argv)<2:sys.exit(__doc__)
HE='' if sys.argv[1]=='--yaz' else sys.argv[1].rstrip('/')+'/';CK=os.environ.get('CIKTI','data/medreseler');K='hikem'
if HE:os.makedirs(HE,exist_ok=True)
def d(s,a,b,n=1):
    if b in s:return s
    assert s.count(a)==n,(s.count(a),a[:80]);return s.replace(a,b)
def yaz(f,s):open(HE+f,'w',encoding='utf8').write(s)
s=open('medreseler.js',encoding='utf8').read()
for ad in('KELSIZ','RUMUZLU'):
    m=re.search(ad+r'=new Set\(\[([^\]]*)\]',s)
    if f"'{K}'" not in m[1]:s=s[:m.end(1)]+f",'{K}'"+s[m.end(1):]
if not re.search(r"RZ&&!\[[^\]]*'hikem'",s):
    s,n=re.subn(r"(\$\{RZ&&!\[[^\]]*)(\]\.includes\(k\)\?`<p class=\"rza\")",r"\1,'hikem'\2",s,count=1);assert n   # yalnız rumuzlar görünür
if not re.search(r"'varakat'[^\]]*'hikem'[^\]]*\]\.includes\(k\)\?' ukc'",s):
    s,n=re.subn(r"(\$\{\['ukudcuman','sullem','varakat'[^\]]*)(\]\.includes\(k\)\?' ukc')",r"\1,'hikem'\2",s,count=1);assert n   # beyit usulü
s=d(s,"includes(k)?' ukc':''}","includes(k)?' ukc':''}${k==='hikem'?' hkm':''}")
if "k==='hikem'?'Hikmetin özü'" not in s:
    a='<section class="ozs"><h3>Bölümün özeti</h3>';assert s.count(a)==1,s.count(a);s=s.replace(a,"<section class=\"ozs\"><h3>${k==='hikem'?'Hikmetin özü':'Bölümün özeti'}</h3>")
yaz('medreseler.js',s)
s=open('medreseler.html',encoding='utf8').read()
# beyit numarası, âyet rengi ve şiir usulü ukudcuman ile geldi (.ukc)
# .ayt ayar düğmesinin de adıdır, kutusu âyete bulaşıyor; yalnız bu kitapta kaldırılır (kutu içinde kutu olmaz)
CSS='.hkm bdi.ayt{width:auto;min-height:0;margin:0;padding:0;border:0;border-radius:0;background:none;color:var(--yz);font-weight:400;line-height:1.9}.hkm .etik{color:var(--yz)!important}.hkm .bm>.etik{color:#fff!important}.hkm .dk>b.h,.hkm .dk>.etik{border-color:var(--cz)!important;color:var(--yz)!important}'   # iki renk
if CSS not in s:i=s.index('</style>');s=s[:i]+CSS+s[i:]
yaz('medreseler.html',s)
def say(o):return len(o.split()) if isinstance(o,str) else sum(map(say,o.values() if isinstance(o,dict) else o)) if isinstance(o,(list,dict)) else 0
U=json.load(open(f'{CK}/serh/{K}.json',encoding='utf8'));M=json.load(open(f'{CK}/metin/{K}.json',encoding='utf8'))
s=open('medreseler-veri.js',encoding='utf8').read()
for ad,n in (('OKU',len(U)),('SERH',round(say(U)/45.5)),('KEL',say(M))):
    m=re.search(r'const '+ad+r'=(\{.*?\})',s);o=json.loads(m[1]);sr=list(o)==sorted(o);o[K]=n
    s=s[:m.start(1)]+json.dumps(dict(sorted(o.items())) if sr else o,separators=(',',':'),ensure_ascii=False)+s[m.end(1):]
yaz('medreseler-veri.js',s)
