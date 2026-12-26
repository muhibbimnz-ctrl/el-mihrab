"""Safvet Dirâsesi Türkçe tefsir ekran denemesi (depo kökünden): python3 tools/medreseler/kaynak/safvet/ekran.py [sûre…] [--cikti /tmp/sfv]
Her öbeği telefonda (360 ve 390), tablette ve bilgisayarda, açık ve gece görünümünde açar; taşma, küçük yazı, sayfa hatası ve internetsiz açılışı denetler.
CHROME=chromium yolu · AMIRI=/tmp/amiri (Google yazı tipleri yerine npm @fontsource)"""
import sys,os,json,threading,functools
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
a=sys.argv[1:];C='/tmp/sfv'
if '--cikti' in a:i=a.index('--cikti');C=a[i+1];del a[i:i+2]
import glob,re
L=sorted(int(re.search(r'(\d+)\.json',f)[1]) for f in glob.glob('data/safvet-tr/[0-9]*.json'));LJ=json.dumps({'v':'deneme','s':L,'p':{'1':'safvet-tr-1'}})   # denemede yazılmış bütün sûreler yayında sayılır
SU=[int(x) for x in a] or L;os.makedirs(C,exist_ok=True)
class S(SimpleHTTPRequestHandler):
    def log_message(self,*x):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),S);threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{srv.server_port}/safvet.html'
A=os.environ.get('AMIRI','/tmp/amiri')+'/package/files/amiri-arabic-';BQ=os.environ.get('AMIRIQ','/tmp/amiriq')+'/package/files/amiri-quran-arabic-400-normal.woff2'
import base64
F=lambda f:'data:font/woff2;base64,'+base64.b64encode(open(f,'rb').read()).decode()
AR='unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF;'
CSS=''.join(f"@font-face{{font-family:'Amiri';font-weight:{w};{AR}src:url({F(A+str(w)+'-normal.woff2')})}}" for w in(400,700))+(f"@font-face{{font-family:'Amiri Quran';{AR}src:url({F(BQ)})}}" if os.path.exists(BQ) else '')
CSS+=f"@font-face{{font-family:'Source Serif 4';font-weight:200 900;src:url({F('fonts/mx-serif.woff2')})}}@font-face{{font-family:'Source Sans 3';font-weight:200 900;src:url({F('fonts/mx-sans.woff2')})}}"
OLC='''()=>{const R=[],W=innerWidth;if(document.documentElement.scrollWidth>W)R.push('YATAY '+document.documentElement.scrollWidth);
for(const x of document.querySelectorAll('.trt *,.tgp *')){const r=x.getBoundingClientRect(),c=getComputedStyle(x);if(!r.width)continue;if(r.right>W+1||r.left<-1)R.push('TAŞAN '+x.tagName+' '+x.textContent.slice(0,40));
 if([...x.childNodes].some(n=>n.nodeType===3&&n.data.trim())&&parseFloat(c.fontSize)<13&&!x.closest('sup'))R.push('KÜÇÜK '+c.fontSize+' '+x.textContent.slice(0,30))}
const t=document.querySelector('.trt');if(!t)R.push('TEFSİR YOK');else if(/\\[\\^|\\*\\*|undefined/.test(t.textContent))R.push('BİÇİM');return R}'''
say=0
with sync_playwright() as P:
    b=P.chromium.launch(executable_path=os.environ.get('CHROME') or None)
    for w,h in((390,844),(360,740),(820,1180),(1440,900)):
        for th in('','gece'):
            c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if w<500 else 1,reduced_motion='reduce',has_touch=w<1200)
            c.add_init_script("localStorage.setItem('beyan2.set',JSON.stringify({theme:'%s'}))"%th)
            def yol(r):
                u=r.request.url
                if 'safvet-tr/liste.json' in u:return r.fulfill(status=200,content_type='application/json',body=LJ)
                if '127.0.0.1' in u:return r.continue_()
                return r.fulfill(status=200,content_type='text/css',body=CSS) if 'fonts.googleapis' in u else r.abort()
            c.route('**/*',yol);g=c.new_page();g.on('pageerror',lambda x:print('SAYFA HATASI',str(x)[:200]))
            for s in SU:
                d=json.load(open(f'data/safvet-tr/{s}.json',encoding='utf8'));g.goto(f'{U}?x={s}#{s}:1');g.wait_for_selector('#a1');g.wait_for_timeout(300)
                g.click('[data-tg]');g.wait_for_selector('#tgp p')
                if w in(390,1440):g.screenshot(path=f'{C}/{s}-giris-{w}{th}.png')
                g.click('[data-tg]')
                for o in d['o']:
                    g.evaluate(f"()=>{{if(st.acik)kutuKapat();kutuAc({o['n']},'tr')}}");g.wait_for_selector('.trt');say+=1
                    for x in g.evaluate(OLC):print(f'{s}:{o["n"]} {w}{th}',x)
                    if w in(390,1440) and (len(SU)<4 or o is d['o'][0]):g.locator('.ay.on').screenshot(path=f'{C}/{s}-{o["n"]}-{w}{th}.png')
            if w==390 and not th:   # internetsiz: bir kez açılan tefsir ağ kesilince de açılır
                c.unroute('**/*');g.evaluate('trIndir()');g.wait_for_timeout(1500)
                print('önbellekte',g.evaluate("caches.open('safvet-v1').then(c=>c.keys()).then(k=>k.filter(x=>/safvet-tr/.test(x.url)).length)"),'dosya')
            c.close()
    b.close()
print(say,'öbek ekranı denendi')
