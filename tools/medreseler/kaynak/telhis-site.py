"""telhis ve sakaid'i siteye tanıtır: rumuzlu şerh düzeni; izah, misal, görüş ve cetveller yazıldığı sırayla (o.dz) görünür.
Deneme: CIKTI=<klasör>/data/medreseler python3 tools/medreseler/kaynak/telhis-site.py telhis <klasör>   ·   Dalda: … telhis --yaz. Tekrar çalıştırılabilir."""
import sys,re,json,os
if len(sys.argv)<3:sys.exit(__doc__)
K=sys.argv[1];assert K in('telhis','sakaid')
HE='' if sys.argv[2]=='--yaz' else sys.argv[2].rstrip('/')+'/';CK=os.environ.get('CIKTI','data/medreseler')
if HE:os.makedirs(HE,exist_ok=True)
oku=lambda f:open(HE+f if HE and os.path.exists(HE+f) else f,encoding='utf8').read()
def yaz(f,s):open(HE+f,'w',encoding='utf8').write(s)
s=oku('medreseler.js')
def liste(kalip,n=1):   # 'x','y'].includes(k)… listesine kitabı ekler
    global s
    L=list(re.finditer(kalip,s));assert len(L)==n,(len(L),kalip)
    for m in reversed(L):
        if f"'{K}'" not in m[1]:s=s[:m.end(1)]+f",'{K}'"+s[m.end(1):]
for c in(' ukc',' ikr',' dar'):liste(r"\['?([^\[\]]*)\]\.includes\(k\)\?'"+c+"'")
liste(r"RZ&&!\[([^\[\]]*)\]\.includes\(k\)\?`<p class=\"rza\">")
for ad in('KELSIZ','RUMUZLU','IKR'):liste(r'\b'+ad+r"=new Set\(\[([^\]]*)\]\)")
# alıştırma: dipnot numarası, renk ayracı, mısra çizgisi ve tırnak görünmez; mısra kendi başına dizilir
def ekle(a,T):
    global s
    if T not in s:assert s.count(a)==1,(s.count(a),a);s=s.replace(a,T+a)
ekle(":k==='tarikat'||k==='siraci'?{t:o.t.replace(",":k==='telhis'||k==='sakaid'?{t:o.t.replace(/\\[\\^\\d+\\]/g,'').replace(/\\n¶?/g,' ').replace(/ \\/ /g,' ').replace(/[{}]/g,'').replace(/\\s+/g,' ').trim(),p:[metni(o).replace(/[{}~()«»]/g,' ').replace(/\\s+/g,' ').trim()]}")
ekle("k==='tarikat'?x.replace(/[{}]/g,'.')","k==='telhis'||k==='sakaid'?x.replace(/﴿[^﴾]*﴾|[{}~«»]/g,'.').replace(/[()]/g,' '):")
# tercüme: {…} asıl metnin karşılığı; “… / …” beytin iki mısraıdır, cümlenin içinde de ortalanır
T="k==='telhis'||k==='sakaid'?h.replace(/\\s*“([^“”]* \\/ [^“”]*)”((?:<sup>.*?<\\/sup>|[.,;:!?])*)\\s*/g,(m,c,z)=>c.split('\\n').map((x,i,L)=>`<span class=\"byt trc\"><span>${i?'':'“'}${x.replace(' / ','</span><span>')}${i<L.length-1?'':'”'+z}</span></span>`).join('')).replace(/\\{([^{}]*)\\}/g,'<b class=\"nb\">$1</b>'):"
if T not in s:
    a="const tnb=(k,h)=>";assert s.count(a)==1;s=s.replace(a,a+T)
# ezber metninde beyit iki mısra hâlinde; işaretlenen parçanın adında ayraç görünmez
E2="${k==='telhis'||k==='sakaid'?nb(k,bicim(p)):bicim(p)}</article>${ek||''}`;"
if E2 not in s:
    a="${bicim(p)}</article>${ek||''}`;";assert s.count(a)==1,s.count(a);s=s.replace(a,E2)
E3="x:p[x].replace(/~/g,' ').trim().slice(0,160)"
if E3 in s:
    assert s.count(E3)==1;s=s.replace(E3,"x:(k==='telhis'||k==='sakaid'?p[x].replace(/[{}]/g,''):p[x]).replace(/~/g,' ').trim().slice(0,160)")
# cetvelin içindeki dipnot numarası da sayılır (terimler sözlüğü)
a="JSON.stringify([o.lg,o.sn])]:o[u]||[]";b="JSON.stringify([o.lg,o.sn,o.dz?o.tb:0])]:o[u]||[]"
if b not in s:assert s.count(a)==1;s=s.replace(a,b)
yaz('medreseler.js',s)
def say(o):return len(o.split()) if isinstance(o,str) else sum(map(say,o.values() if isinstance(o,dict) else o)) if isinstance(o,(list,dict)) else 0
U=json.load(open(f'{CK}/serh/{K}.json',encoding='utf8'));M=json.load(open(f'{CK}/metin/{K}.json',encoding='utf8'))
s=oku('medreseler-veri.js')
for ad,n in (('OKU',len(U)),('SERH',round(say(U)/45.5)),('KEL',say(M))):
    m=re.search(r'const '+ad+r'=(\{.*?\})',s);o=json.loads(m[1]);sr=list(o)==sorted(o);o[K]=n
    s=s[:m.start(1)]+json.dumps(dict(sorted(o.items())) if sr else o,separators=(',',':'),ensure_ascii=False)+s[m.end(1):]
yaz('medreseler-veri.js',s)
