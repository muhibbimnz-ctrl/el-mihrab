"""Dünya Medreseleri ekran denemesi: bütün ekranları, verilen kitapların bütün üniteleri ve sekmelerini gezer, ölçer, ekran görüntüsü alır.
Kullanım (depo kökünden):  python3 tools/medreseler/dene.py tuhfe sefine tahavi
 --boy 390x844,1440x900   yalnız bu boyutlar (yoksa 390×844, 820×1180, 1180×820, 1440×900)
 --gorunum acik           yalnız açık (veya gece) görünüm
 --cikti /tmp/ekran       görüntü klasörü; --hepsi her ünitenin görüntüsünü de alır (yoksa ilk ünite)
 --sahte DIZIN            DIZIN altındaki dosyalar deponunkilerin yerine sunulur (aynı yol, ör. DIZIN/data/medreseler/serh/x.json);
                          DIZIN/ek.js varsa medreseler-veri.js'in sonuna eklenir (OKU.x=3;SERH.x=60 gibi). Depoya sahte veri konmaz.
Ölçülenler: yatay taşma, ekrandan veya kutusundan taşan öğe, üst üste binen kardeşler, 13px'ten küçük yazı, 44px'ten kısa düğme,
 uzun satır (geniş ekranda ortanca 76 karakterden çok), konsol ve sayfa hatası, çizilemeyen ekran. Sorun varsa çıkış kodu 1."""
import argparse,json,mimetypes,os,sys,threading,functools,collections
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from urllib.parse import urlparse,unquote
from playwright.sync_api import sync_playwright
KOK=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
a=argparse.ArgumentParser();a.add_argument('kitap',nargs='+');a.add_argument('--boy',default='390x844,820x1180,1180x820,1440x900');a.add_argument('--gorunum',default='acik,gece')
a.add_argument('--cikti',default='/tmp/ekran');a.add_argument('--sahte');a.add_argument('--hepsi',action='store_true');A=a.parse_args()
class Sun(SimpleHTTPRequestHandler):
    def log_message(self,*x):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Sun,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start()
U=f'http://127.0.0.1:{srv.server_port}/medreseler.html'
OLC=r'''()=>{const R=[],W=innerWidth,ad=x=>x.tagName.toLowerCase()+(x.id?'#'+x.id:'')+(typeof x.className==='string'&&x.className?'.'+x.className.trim().replace(/ +/g,'.'):'')+' “'+(x.textContent||'').trim().slice(0,30)+'”';
const gor=x=>{if(x.closest('.giz,[hidden],svg,details:not([open])>:not(summary),.cilt'))return 0;const r=x.getBoundingClientRect(),c=getComputedStyle(x);return r.width>1&&r.height>1&&c.visibility!=='hidden'};
const de=document.documentElement;if(de.scrollWidth>de.clientWidth)R.push('YATAY sayfa '+de.scrollWidth+'>'+de.clientWidth);
const kay=x=>{for(let y=x.parentElement;y&&y!==document.body;y=y.parentElement)if(getComputedStyle(y).overflowX!=='visible')return 1;return 0};
for(const x of document.querySelectorAll('nav *,#ust *,#ana *,#pn *')){if(!gor(x))continue;const r=x.getBoundingClientRect(),c=getComputedStyle(x);
 if((r.right>W+1||r.left<-1)&&!kay(x))R.push('EKRAN DIŞI '+ad(x));
 if(x.matches('.kr,.kr *,.mk,.mi *,.ck,.ck b,.ck small,.un2,.un2 *:not(.nk):not(u),.bbt,.bbt *,.dkt,.dkt h2,.arc a,.alm a,.kbu *:not(.cilt):not(.cilt *),.md a,.md button,.et,.ybl,.ybl *,.so button,.esl button,.il,.il *,.dg>*,.cp>*,.ds,.dv,.dv *,.ab>*,.oz>*,.sn a,.sn b,.kls *,.isb,.mt p,.mt p span,.ckt *')&&c.display!=='inline'&&x.scrollWidth>x.clientWidth+2&&x.clientWidth)R.push('KUTUDAN TAŞAN '+ad(x)+' '+x.scrollWidth+'>'+x.clientWidth);
 if([...x.childNodes].some(n=>n.nodeType===3&&n.data.trim())&&parseFloat(c.fontSize)<13)R.push('KÜÇÜK YAZI '+c.fontSize+' '+ad(x));
 if(x.matches('button,a,select')&&!x.closest(W<700?'.nt,.yol3':'.nt')&&r.height<43.5&&c.display!=='inline')R.push('KISA DÜĞME '+Math.round(r.height)+' '+ad(x));
 if(/grid|flex/.test(c.display)){const K=[...x.children].filter(y=>gor(y)&&!/absolute|fixed|sticky/.test(getComputedStyle(y).position)).slice(0,60).map(y=>[y,y.getBoundingClientRect()]);
  for(let i=0;i<K.length;i++)for(let j=i+1;j<K.length;j++){const p=K[i][1],q=K[j][1];if(Math.min(p.right,q.right)-Math.max(p.left,q.left)>2&&Math.min(p.bottom,q.bottom)-Math.max(p.top,q.top)>2)R.push('ÜST ÜSTE '+ad(K[i][0])+' × '+ad(K[j][0]))}}}
if(W>=800)for(const x of document.querySelectorAll('.sr>p,.sr section>p:not([data-x]):not(.kw):not(.ark)')){if(x.textContent.length<200||(x.textContent.match(/[\u0621-\u064a]/g)||[]).length>x.textContent.length/6)continue;const L=[],w=x.clientWidth/2,g=document.createRange(),T=document.createTreeWalker(x,4);let n=0,o=null,t;
 while(t=T.nextNode())for(let i=0;i<t.length;i++){if(/[\u064b-\u065f\u0670]/.test(t.data[i]))continue;g.setStart(t,i);g.setEnd(t,i+1);const l=g.getBoundingClientRect().left;if(o!==null&&l<o-w){L.push(n);n=0}n++;o=l}
 L.sort((p,q)=>p-q);const m=L[L.length>>1];if(m>76)R.push('UZUN SATIR '+m+' '+ad(x))}
return [...new Set(R)]}'''
TIK='''()=>{const g=b=>b&&b.offsetParent&&!b.disabled,Q=s=>[...document.querySelectorAll('#ic '+s)].filter(g);
 let b=Q('#ile .ana')[0]||Q('#gs .ana')[0]||Q('#kd2 .ana')[0]||Q('#kk')[0];if(b){b.click();return 1}
 if((b=Q('.so .sc button')).length){b[Math.random()*b.length|0].click();return 1}
 if((b=Q('.esl [data-l]')).length){const r=Q('.esl [data-r]').find(z=>z.dataset.r===b[0].dataset.l);b[0].click();r.click();return 1}
 if((b=Q('#hz button')).length){b[0].click();return 1}return 0}'''
S=collections.OrderedDict();say=0
def bas(yer,L):
    for x in L:S.setdefault(x,[]).append(yer)
with sync_playwright() as P:
    b=P.chromium.launch(executable_path=os.environ.get('CHROME') or None)
    for boy in A.boy.split(','):
        w,h=map(int,boy.split('x'))
        for th in A.gorunum.split(','):
            c=b.new_context(viewport={'width':w,'height':h},reduced_motion='reduce',has_touch=w<1200)
            c.add_init_script("localStorage.setItem('beyan2.set',JSON.stringify({theme:'%s'}))"%('gece' if th=='gece' else ''))
            def yol(r):
                u=urlparse(r.request.url)
                if u.hostname!='127.0.0.1':
                    return r.fulfill(status=200,content_type='text/css',body='') if r.request.resource_type=='stylesheet' else r.abort()
                p=unquote(u.path).lstrip('/')
                if A.sahte:
                    f=os.path.join(A.sahte,p);e=os.path.join(A.sahte,'ek.js')
                    if p=='medreseler-veri.js' and os.path.exists(e):return r.fulfill(content_type='text/javascript; charset=utf-8',body=open(os.path.join(KOK,p),encoding='utf8').read()+'\n'+open(e,encoding='utf8').read())
                    if os.path.isfile(f):return r.fulfill(content_type=mimetypes.guess_type(f)[0] or 'text/plain',body=open(f,'rb').read())
                r.continue_()
            c.route('**/*',yol);g=c.new_page();yer=''
            g.on('pageerror',lambda x:bas(yer,['SAYFA HATASI '+str(x)[:200]]));g.on('console',lambda m:bas(yer,['KONSOL '+m.text[:200]]) if m.type=='error' else None)
            k0=A.kitap[0];D=os.path.join(A.cikti,f'{boy}-{th}');os.makedirs(D,exist_ok=True)
            yer=f'{boy} {th} açılış';g.goto(U);g.wait_for_selector('.mk')
            # dolu hâli de görünsün: plan, kelime, işaret, okunan bölüm
            g.evaluate('''k=>{const t=new Date(),s=t.getFullYear()+'-'+String(t.getMonth()+1).padStart(2,'0')+'-'+String(t.getDate()).padStart(2,'0');localStorage.setItem('medreseler',JSON.stringify({d:{[k]:1,emsile:2},b:{[k]:1},t:{[k]:{0:1}},s:{[k]:{0:80}},a:{[k]:{0:75}},son:[k,1],pl:[{k,b:s,g:30}],
              i:[{k,n:0,p:0,x:'يَقُولُ رَاجِي رَحْمَةِ الْغَفُورِ دَوْمًا سُلَيْمَانُ هُوَ الْجَمْزُورِي'}],w:[{w:'رَاجِي',m:'uman, ümit eden',k,n:0,g:s,z:0}]}))}''',k0);g.reload();g.wait_for_selector('.mk')
            n=dict((k,g.evaluate(f'OKU["{k}"]||0')) for k in A.kitap);SR=dict((k,g.evaluate(f'!!SERH["{k}"]')) for k in A.kitap)
            TF=dict((k,g.evaluate(f'!!TEF["{k}"]')) for k in A.kitap)  # tefsir düzeni: yalnız Oku
            MD=g.evaluate('M.map(m=>[m.id,m.s.length])')
            L=[('medreseler',1),('oku',1),('calismam',1),('kelime',1),('karsilastir',1),('rehber',1),(f'plan-{k0}',1)]+[(f'm-{m}-{i}',m=='dogu' and i==1) for m,s in MD for i in range(1,s+1)]
            for k in A.kitap:
                L+=[(f'k-{k}-dogu',1)]+([(f'deneme-{k}',1)] if SR[k] and not TF[k] else [])
                if not n[k]:print('METİN YOK',k);continue
                L+=[(f'{m}-{k}-{i}',i==0 or A.hepsi) for i in range(n[k]) for m in ('o' if TF[k] else 'owaes' if SR[k] else 'oes')]
            def cek(ad):g.screenshot(path=os.path.join(D,ad+'.png'))
            def olc(ek=''):
                global say
                say+=1;bas(f'{boy} {th} #{hs}{ek}',g.evaluate(OLC))
            for hs,res in L:
                yer=f'{boy} {th} #{hs}';m=hs.split('-')[0];g.evaluate('h=>{location.hash=h}',hs)
                try:g.wait_for_function("h=>document.body.dataset.e===h&&!/yükleniyor/i.test(document.querySelector('#ana').textContent.slice(0,400))&&(!document.querySelector('#ana #ic')||document.querySelector('#ic').childElementCount)&&(h!=='k'||!document.querySelector('#unt')||document.querySelector('#unt .un2'))",arg=m,timeout=8000)
                except Exception:bas(yer,['ÇİZİLEMEDİ']);continue
                g.evaluate('()=>new Promise(r=>requestAnimationFrame(()=>r()))');olc()
                if res:cek(hs)
                if res and m in('k','o','medreseler','calismam','rehber'):
                    g.evaluate('scrollTo(0,innerHeight*.9)');g.wait_for_timeout(60);cek(hs+'-asagi')
                    if m=='o':
                        g.evaluate("document.querySelector('.mt u').click()");g.wait_for_timeout(120);olc(' kelime penceresi');cek(hs+'-kelime')
                if m=='k':
                    g.evaluate("document.querySelectorAll('details').forEach(x=>x.open=true)");g.wait_for_timeout(40);olc(' diğer');
                    if res:g.evaluate("document.querySelector('#dgk').scrollIntoView()");cek(hs+'-diger')
                if m in('w','a','s','deneme'):
                    j=0;son=None
                    while j<160 and g.evaluate(TIK):
                        j+=1;t=g.evaluate("document.querySelector('#ic').innerHTML.length")
                        if t!=son and j<60:olc(f' adım {j}')
                        son=t
                        if res and j in(1,3,6,12,20):cek(f'{hs}-{j}')
                    olc(' son')
                    if res:cek(hs+'-son')
            c.close()
    b.close()
print(say,'ekran ölçüldü;',len(S),'ayrı sorun')
for x,y in S.items():print('-',x,'|',len(y),'yerde, ilki:',y[0])
sys.exit(bool(S))
