import os,sys,threading,functools
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
S=os.path.dirname(os.path.abspath(__file__));KOK='/home/user/el-mihrab'
class Q(SimpleHTTPRequestHandler):
    def log_message(self,*x):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start()
B=f'http://127.0.0.1:{srv.server_port}'
def yol(r):
    p=r.request.url.split('?')[0].split('#')[0]
    if not p.startswith(B):return r.abort()
    if p.endswith('/medreseler.js'):return r.fulfill(body=open(S+'/sahte/medreseler.js',encoding='utf8').read(),content_type='text/javascript; charset=utf-8')
    if p.endswith('/medreseler-veri.js'):return r.fulfill(body=open(KOK+'/medreseler-veri.js',encoding='utf8').read()+'\n'+open(S+'/sahte/ek.js',encoding='utf8').read(),content_type='text/javascript; charset=utf-8')
    r.continue_()
with sync_playwright() as P:
    b=P.chromium.launch(executable_path=os.environ['CHROME']);c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,service_workers='block');g=c.new_page();E=[]
    g.on('pageerror',lambda x:E.append(str(x)));g.route('**/*',yol);g.goto(B+'/medreseler.html#o-isarat-0');g.wait_for_selector('.sr section');g.wait_for_timeout(1500)
    H=g.evaluate('document.documentElement.scrollHeight');print(H,E,g.evaluate('document.documentElement.scrollWidth'));n=0;y=0;[ (g.evaluate(f'scrollTo(0,{q})'),g.wait_for_timeout(40)) for q in range(0,70000,1500)];H=g.evaluate('document.documentElement.scrollHeight');print(H)
    while y<H:
        g.evaluate(f'scrollTo(0,{y})');g.wait_for_timeout(120);g.screenshot(path=f'{S}/tel/{n:02d}.png');n+=1;y+=700
    print(n)
