"""ukudcuman'ı siteye tanıtır (yalnız “Oku”, rumuzlu düzen, beyit numarası, şerhte âyet ayrı renkte).
Deneme: CIKTI=<klasör>/data/medreseler python3 tools/medreseler/kaynak/ukudcuman-site.py <klasör>  → site dosyalarının denemelik kopyasını o klasöre yazar.
Yayında: … --yaz  → depodaki dosyaları değiştirir (yalnız kitap bitince ve sahibinin onayıyla). Tekrar çalıştırılabilir."""
import sys,re,json,os
if len(sys.argv)<2:sys.exit(__doc__)
HE='' if sys.argv[1]=='--yaz' else sys.argv[1].rstrip('/')+'/';CK=os.environ.get('CIKTI','data/medreseler');K='ukudcuman'
if HE:os.makedirs(HE,exist_ok=True)
def d(s,a,b,n=1):
    if b in s:return s
    assert s.count(a)==n,(s.count(a),a[:80]);return s.replace(a,b)
def yaz(f,s):open(HE+f,'w',encoding='utf8').write(s)
s=open('medreseler.js',encoding='utf8').read()
for ad in('KELSIZ','SORUSUZ','YALNIZOKU','RUMUZLU'):
    m=re.search(ad+r'=new Set\(\[([^\]]*)\]',s)
    if f"'{K}'" not in m[1]:s=s[:m.end(1)]+f",'{K}'"+s[m.end(1):]
if not re.search(r"RZ&&!\[[^\]]*'ukudcuman'",s):s=re.sub(r"(\$\{RZ&&!\[[^\]]*)(\]\.includes\(k\)\?`<p class=\"rza\")",r"\1,'ukudcuman'\2",s,count=1)   # yalnız rumuzlar görünür
s=d(s,"${b.map(y=>`<span>${sozc(y)}</span>`).join('')}</p>`","${b[2]?`<i class=\"bno\">${b[2]}</i>`:''}${b.slice(0,2).map(y=>`<span>${sozc(y)}</span>`).join('')}</p>`")
s=d(s,"`<article class=\"mt sr${RENKSIZ.has(k)?'':' rk'}","`<article class=\"mt sr${k==='ukudcuman'?' ukc':''}${RENKSIZ.has(k)?'':' rk'}")
s=d(s,"w=>`<bdi class=\"ar\" lang=\"ar\">${w}</bdi>`).replace(/\\{([^{}~]+) ~","w=>`<bdi class=\"ar${w[0]==='\\ufd3f'?' ayt':''}\" lang=\"ar\">${w}</bdi>`).replace(/\\{([^{}~]+) ~")
s=d(s,":ciftler(o).map(o=>`<div class=\"bm\">",":(o.t||!o.su?ciftler(o):[]).map(o=>`<div class=\"bm\">")
s=d(s,"${!o.k&&!(SORUSUZ.has(k)&&o.ky)?'':`<div class=\"bsr\">","${!o.k&&!o.su&&!(SORUSUZ.has(k)&&o.ky)?'':`<div class=\"bsr\">${o.su?etk('s',ad('s','Şerh'))+o.su.map((x,j)=>`<p class=\"${j%2?'srt':'sra ar'}\"${j%2?'':` lang=\"${L}\"`}>${yz(x)}</p>`).join(''):''}")   # nâzımın şerhi: Arapça paragraf, altında tercümesi
s=d(s,"['t','k','mh','ms','kd','dk']","['t','su','k','mh','ms','kd','dk']")
yaz('medreseler.js',s)
s=open('medreseler.html',encoding='utf8').read()
s=d(s,"/* üniteler ve alıştırma */","/* Ukūdü’l-cümân: beyit numarası, şerhte âyet rengi, şiir şahidi */\n.sr .by{position:relative}.bno{position:absolute;left:0;top:50%;transform:translateY(-50%);font:600 12px/1 var(--sans);color:var(--ink2);direction:ltr}.ukc .ayt{color:var(--tel)}.ukc .bsr .byt{margin:10px 0}.ukc .bsr .byt bdi.ar{font-size:1.25em;line-height:1.75;color:var(--sar)}.ukc .sra{direction:rtl;text-align:right;font-size:calc(var(--pt,25px)*.94);line-height:1.95;margin:18px 0 6px}.ukc .etik+.sra{margin-top:4px}.ukc .srt{margin:0 0 6px}\n/* üniteler ve alıştırma */")
yaz('medreseler.html',s)
def say(o):return len(o.split()) if isinstance(o,str) else sum(map(say,o.values() if isinstance(o,dict) else o)) if isinstance(o,(list,dict)) else 0
U=json.load(open(f'{CK}/serh/{K}.json',encoding='utf8'));M=json.load(open(f'{CK}/metin/{K}.json',encoding='utf8'))
s=open('medreseler-veri.js',encoding='utf8').read()
for ad,n in (('OKU',len(U)),('SERH',round(say(U)/45.5)),('KEL',say(M))):
    m=re.search(r'const '+ad+r'=(\{.*?\})',s);o=json.loads(m[1]);sr=list(o)==sorted(o);o[K]=n
    s=s[:m.start(1)]+json.dumps(dict(sorted(o.items())) if sr else o,separators=(',',':'),ensure_ascii=False)+s[m.end(1):]
yaz('medreseler-veri.js',s)
