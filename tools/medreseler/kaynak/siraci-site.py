"""siraci'yi siteye tanıtır: rumuzlu şerh düzeni; izah, misal ve mesele cetvelleri yazıldığı sırayla (o.dz) görünür. Eski PDF bağı (mds:siraci) kalır.
Deneme: CIKTI=<klasör>/data/medreseler python3 tools/medreseler/kaynak/siraci-site.py <klasör>   ·   Dalda: … --yaz. Tekrar çalıştırılabilir."""
import sys,re,json,os
if len(sys.argv)<2:sys.exit(__doc__)
HE='' if sys.argv[1]=='--yaz' else sys.argv[1].rstrip('/')+'/';CK=os.environ.get('CIKTI','data/medreseler');K='siraci'
if HE:os.makedirs(HE,exist_ok=True)
def d(s,a,b,n=1):
    if b in s:return s
    assert s.count(a)==n,(s.count(a),a[:90]);return s.replace(a,b)
def yaz(f,s):open(HE+f,'w',encoding='utf8').write(s)
s=open('medreseler.js',encoding='utf8').read()
s=d(s,"${['ukudcuman','sullem','varakat','katr'].includes(k)?' ukc':''}","${['ukudcuman','sullem','varakat','katr','siraci'].includes(k)?' ukc':''}")
s=d(s,"'varakat','fevzkebir','katr'].includes(k)?' ikr':''}","'varakat','fevzkebir','katr','siraci'].includes(k)?' ikr':''}")
s=d(s,"'varakat','fevzkebir','katr'].includes(k)?' dar':''}","'varakat','fevzkebir','katr','siraci'].includes(k)?' dar':''}")
s=d(s,"'sullem','varakat','fevzkebir','katr'].includes(k)?`<p class=\"rza\">","'sullem','varakat','fevzkebir','katr','siraci'].includes(k)?`<p class=\"rza\">")
s=d(s,":k==='tarikat'?{t:o.t.replace(",":k==='tarikat'||k==='siraci'?{t:o.t.replace(")   # alıştırmada dipnot numarası görünmez
for ad in ('KELSIZ','RUMUZLU'):
    m=re.search(ad+r"=new Set\(\[([^\]]*)\]\)",s)
    if "'siraci'" not in m[1]:s=s[:m.end(1)]+",'siraci'"+s[m.end(1):]
DZ=r""" const dizi=o=>{const ix={},A={h:'mh',s:'ms',q:'kd',d:'dk',c:'tb'},B={h:'el-Mihrâb’ın izahı',s:'Misal',q:'Kaide ve ihtilaf',d:'Tenbih'};let son='',ac='',h='';for(const c of o.dz){const x=o[A[c]][ix[c]=(ix[c]??-1)+1];if(c==='c'){h+=ac+tablo(x);ac='';continue}if(c!==son||!ac){h+=ac+`<div class="sk2 ${A[c]}${c===son?' sdv':''}">${c===son?'':`<b>${ad(A[c],B[c])}</b>`}`;ac='</div>'}h+=`<p>${yz(x)}</p>`;son=c}return h+ac};/* es-Sirâcî: izah, misal ve cetvel yazıldığı sırada */
"""
if 'const dizi=' not in s:s=d(s," $('ic').innerHTML=`<article class=\"mt sr${['ukud",DZ+" $('ic').innerHTML=`<article class=\"mt sr${['ukud")
s=d(s,"${tk?kt('kd',ad('kd','Kaide'),o.kd)","${o.dz?dizi(o):tk?kt('kd',ad('kd','Kaide'),o.kd)")
s=d(s,"${kt('dk',ad('dk','Dikkat et'),o.dk)}${(o.ir||[])","${o.dz?'':kt('dk',ad('dk','Dikkat et'),o.dk)}${(o.ir||[])")
s=d(s,"${(o.tb||[]).map(tablo).join('')}${kt('dk','Hocaya sor'","${o.dz?'':(o.tb||[]).map(tablo).join('')}${kt('dk','Hocaya sor'")
s=d(s,"${!o.k&&!o.su&&!(SORUSUZ.has(k)&&o.ky)?''","${!o.k&&!o.su&&!o.dz&&!(SORUSUZ.has(k)&&o.ky)?''")
s=d(s,"((IST||SORUSUZ.has(k)?['t'","((IST||o.dz||SORUSUZ.has(k)?['t'")
s=d(s,"(o.t||!o.su?ciftler(o):[])","(o.t||!o.su&&!o.dz?ciftler(o):[])")   # metinsiz öbek: yalnız izah
yaz('medreseler.js',s)
def say(o):return len(o.split()) if isinstance(o,str) else sum(map(say,o.values() if isinstance(o,dict) else o)) if isinstance(o,(list,dict)) else 0
U=json.load(open(f'{CK}/serh/{K}.json',encoding='utf8'));M=json.load(open(f'{CK}/metin/{K}.json',encoding='utf8'))
s=open('medreseler-veri.js',encoding='utf8').read()
for ad,n in (('OKU',len(U)),('SERH',round(say(U)/45.5)),('KEL',say(M))):
    m=re.search(r'const '+ad+r'=(\{.*?\})',s);o=json.loads(m[1]);sr=list(o)==sorted(o);o[K]=n
    s=s[:m.start(1)]+json.dumps(dict(sorted(o.items())) if sr else o,separators=(',',':'),ensure_ascii=False)+s[m.end(1):]
yaz('medreseler-veri.js',s)
