"""Telefon görüntüsü (yayın öncesi; medreseler.js'e dokunmaz): CIK=<klasör> python3 tools/medreseler/kaynak/mesarik-yardim/tel.py <adres parçası> [en çok görüntü]
Örnek: o-mesarik-0 · e-mesarik-0 · k-mesarik"""
import os,sys,json,threading,functools,subprocess
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
KOK=os.getcwd();C=os.environ['CIK'];H=sys.argv[1];AZ=int(sys.argv[2]) if len(sys.argv)>2 else 99;os.makedirs(C,exist_ok=True)
J=C+'/'+H+'.js'
if 'SORUSUZ' in open('medreseler.js',encoding='utf8').read():JS=open('medreseler.js',encoding='utf8').read()
else:subprocess.run([sys.executable,'tools/medreseler/kaynak/mesarik-site.py','medreseler.js',J],check=True);JS=open(J,encoding='utf8').read();os.remove(J)
n=len(json.load(open('data/medreseler/serh/mesarik.json',encoding='utf8')))
VERI=open('medreseler-veri.js',encoding='utf8').read()+f"\nif(!OKU.mesarik){{OKU.mesarik={n};SERH.mesarik={n*17};KEL.mesarik={n*600}}}\n"
class Q(SimpleHTTPRequestHandler):
    def log_message(self,*x):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start()
B=f'http://127.0.0.1:{srv.server_port}'
def yol(r):
    p=r.request.url.split('?')[0].split('#')[0]
    if not p.startswith(B):return r.abort()
    for ad,g in(('/medreseler.js',JS),('/medreseler-veri.js',VERI)):
        if p.endswith(ad):return r.fulfill(body=g,content_type='text/javascript; charset=utf-8')
    r.continue_()
with sync_playwright() as P:
    b=P.chromium.launch(executable_path=os.environ.get('CHROME') or None);c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,service_workers='block');g=c.new_page();E=[]
    g.on('pageerror',lambda x:E.append(str(x)));g.route('**/*',yol);g.goto(B+'/medreseler.html#'+H);g.wait_for_timeout(2500)
    y=0
    while y<g.evaluate('document.documentElement.scrollHeight'):g.evaluate(f'scrollTo(0,{y})');g.wait_for_timeout(30);y+=1500
    T=g.evaluate('document.documentElement.scrollHeight');print('boy',T,'en',g.evaluate('document.documentElement.scrollWidth'),'hata',E);y=k=0
    while y<T and k<AZ:
        g.evaluate(f'scrollTo(0,{y})');g.wait_for_timeout(120);g.screenshot(path=f'{C}/{H}-{k:02d}.png');k+=1;y+=700
    print(k,'görüntü')
