"""katr'ı siteye tanıtır: şerh usulü (.ukc), iki renk, ünite sonunda kapalı “Tam i‘râb”, skatr satırı katr kitabına açılır.
Deneme: CIKTI=<klasör>/data/medreseler python3 tools/medreseler/kaynak/katr-site.py <klasör>   ·   Dalda: … --yaz. Tekrar çalıştırılabilir."""
import sys,re,json,os
if len(sys.argv)<2:sys.exit(__doc__)
HE='' if sys.argv[1]=='--yaz' else sys.argv[1].rstrip('/')+'/';CK=os.environ.get('CIKTI','data/medreseler');K='katr'
if HE:os.makedirs(HE,exist_ok=True)
def d(s,a,b,n=1):
    if b in s:return s
    assert s.count(a)==n,(s.count(a),a[:90]);return s.replace(a,b)
def yaz(f,s):open(HE+f,'w',encoding='utf8').write(s)
s=open('medreseler.js',encoding='utf8').read()
s=d(s,"${['ukudcuman','sullem','varakat'].includes(k)?' ukc':''}","${['ukudcuman','sullem','varakat','katr'].includes(k)?' ukc':''}")
s=d(s,"'tuhfemurid','varakat','fevzkebir'].includes(k)?' ikr':''}","'tuhfemurid','varakat','fevzkebir','katr'].includes(k)?' ikr':''}")
s=d(s,"'tuhfemurid','varakat','fevzkebir'].includes(k)?' dar':''}","'tuhfemurid','varakat','fevzkebir','katr'].includes(k)?' dar':''}")
s=d(s,"const tk=!!GOC[k];const kt=","const tk=!!GOC[k]&&k!=='katr';const kt=")   # katr şerhli düzendedir: izah, tenbih, dipnot
s=d(s,"'ukudcuman','sullem','varakat','fevzkebir'].includes(k)?`<p class=\"rza\">","'ukudcuman','sullem','varakat','fevzkebir','katr'].includes(k)?`<p class=\"rza\">")
s=d(s,"${(IST||[]).map(o=>`<section><h3>${yz(o.sh)}</h3><p class=\"kw\" style","${Z.ib?irabTam(Z.ib):''}${(IST||[]).map(o=>`<section><h3>${yz(o.sh)}</h3><p class=\"kw\" style")
s=d(s,"'tuhfemurid','varakat','fevzkebir'].includes(k)?{t:o.t.replace(","'tuhfemurid','varakat','fevzkebir','katr'].includes(k)?{t:o.t.replace(")   # ezber: birden çok parçalı metin
IB=r""" const irabTam=L=>`<details class="ibt"><summary>Tam i‘râb <small>${L.length} cümle</small></summary>${L.map(C=>`<div class="ibc"><p class="ar irc" lang="ar">${e(C.c)}</p>${C.qa||C.m?`<p class="irm">${[C.qa&&e(C.qa),C.m&&yz(C.m)].filter(Boolean).join(' · ')}</p>`:''}<table class="ibk"><tr><th scope="col">Kelime</th><th scope="col">Görevi</th><th scope="col">İ‘râbı</th><th scope="col">Alâmeti</th><th scope="col">Âmili</th></tr>${C.k.map(x=>`<tr><th scope="row" class="ar" lang="ar">${e(x[0])}</th>${[1,2,3,4].map(j=>x[j]&&x[j]!=='—'?`<td${j===4?' class="ami"':''}>${yz(x[j])}</td>`:'<td class="bos"></td>').join('')}</tr>${x[5]?`<tr class="ibn"><td colspan="5">${yz(x[5])}</td></tr>`:''}`).join('')}</table></div>`).join('')}</details>`;
"""
s=d(s," const tablo=t=>`<div class=\"tbw\">",IB+" const tablo=t=>`<div class=\"tbw\">") if 'irabTam=L' not in s else s
m=re.search(r'PDFS=\{[^}]*?katr:(\d+)',s);s=s[:m.start(1)]+'4'+s[m.end(1):]
s=d(s,"if(location.hash==='#devam')","if(/^#k-skatr(-|$)/.test(location.hash)){location.replace(location.hash.replace('skatr','katr'));return}if(location.hash==='#devam')")   # Şerhu Katri’n-nedâ satırı aynı kitaba açılır
yaz('medreseler.js',s)
s=open('medreseler.html',encoding='utf8').read()
CSS='''/* ünite sonunda kapalı i'râb cetvelleri: geniş ekranda tablo, telefonda her kelime kendi altında; yana kaymaz */
.ibt{border:1px solid var(--al);border-radius:10px;margin:22px 0;padding:0 14px}.ibt>summary{cursor:pointer;padding:13px 2px;font-weight:600}.ibt>summary small{font-weight:400;color:var(--ink2);margin-inline-start:6px}.ibc{border-top:1px solid var(--cz);padding:10px 0 14px}.sr .ibc .irc{color:var(--sar,inherit);margin:2px 0}.sr .ibk{width:100%;table-layout:fixed;border-collapse:collapse;font-size:15.5px;line-height:1.45}.sr .ibk :is(th,td){padding:6px 8px;text-align:start;vertical-align:middle;border:0;border-top:1px solid var(--cz);background:none;color:inherit;overflow-wrap:break-word;white-space:normal;position:static}.sr .ibk th[scope=col]{font-size:13.5px;font-weight:600;color:var(--ink2);border-top:0}.sr .ibk th.ar{font-size:23px;line-height:1.7;font-weight:400;text-align:center;direction:rtl}.sr .ibk .ibn td{border-top:0;padding-top:0;color:var(--ink2);font-size:14.5px}.ibk bdi.ar{font-size:1.25em;line-height:1.3}
@media(max-width:700px){.ibt{padding:0 11px}.sr .ibk,.sr .ibk :is(tbody,tr){display:block}.sr .ibk tr{padding:5px 0;border-top:1px solid var(--cz)}.sr .ibk tr:has(th[scope=col]){display:none}.sr .ibk :is(th,td){display:inline;border:0;padding:0;font-size:14.5px;line-height:1.55}.sr .ibk tr{display:flow-root}.sr .ibk th.ar{display:block;float:right;max-width:45%;margin-left:14px;text-align:right;font-size:22px;line-height:1.5}.sr .ibk td:nth-child(2){font-weight:600}.sr .ibk td:nth-child(n+3):not(.bos)::before{content:" · ";font-weight:400}.sr .ibk td.ami:nth-child(5)::before{content:" · âmili: "}.sr .ibk .ibn td{font-weight:400!important}.sr .ibk .ibn{border-top:0;padding:0 0 5px;margin-top:-2px}}
'''
if '.ibt{' not in s:s=d(s,".rzl{--kn:46px",CSS+".rzl{--kn:46px")
yaz('medreseler.html',s)
def say(o):return len(o.split()) if isinstance(o,str) else sum(map(say,o.values() if isinstance(o,dict) else o)) if isinstance(o,(list,dict)) else 0
U=json.load(open(f'{CK}/serh/{K}.json',encoding='utf8'));M=json.load(open(f'{CK}/metin/{K}.json',encoding='utf8'))
s=open('medreseler-veri.js',encoding='utf8').read()
s=d(s,"{c:'serhkatr'}]","{u:['#k-katr','Metin, tercüme ve şerh']}]")
for ad,n in (('OKU',len(U)),('SERH',round(say(U)/45.5)),('KEL',say(M))):
    m=re.search(r'const '+ad+r'=(\{.*?\})',s);o=json.loads(m[1]);sr=list(o)==sorted(o);o[K]=n
    s=s[:m.start(1)]+json.dumps(dict(sorted(o.items())) if sr else o,separators=(',',':'),ensure_ascii=False)+s[m.end(1):]
yaz('medreseler-veri.js',s)
