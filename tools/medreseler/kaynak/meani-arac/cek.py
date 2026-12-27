import sys,os,threading,functools
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
class S(SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(S,directory='.'));threading.Thread(target=srv.serve_forever,daemon=True).start()
n=int(sys.argv[2]);o=sys.argv[3];os.makedirs(o,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ['CHROME'])
    for th in ('','gece') if len(sys.argv)>4 else ('',):
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,service_workers='block');c.add_init_script("localStorage.setItem('beyan2.set',JSON.stringify({theme:'%s'}))"%th)
        def yol(r):
            if '127.0.0.1' not in r.request.url:return r.abort()
            if 'medreseler-veri.js' in r.request.url:return r.fulfill(content_type='text/javascript; charset=utf-8',body=open('medreseler-veri.js').read()+f'\nOKU.meani={n};SERH.meani=60;')
            r.continue_()
        c.route('**/*',yol);g=c.new_page();g.on('pageerror',lambda x:print('HATA',x))
        for u in map(int,sys.argv[1].split(',')):
            g.goto(f'http://127.0.0.1:{srv.server_port}/medreseler.html#o-meani-{u}');g.wait_for_selector('.sr section');g.wait_for_timeout(600)
            print(u,g.evaluate("[document.documentElement.scrollWidth,innerWidth,document.body.scrollHeight]"))
            H=g.evaluate("document.body.scrollHeight");k=0
            for y in range(0,H,780):g.evaluate(f'scrollTo(0,{y})');g.wait_for_timeout(80);g.screenshot(path=f'{o}/{th}{u}-{k:02d}.png');k+=1
            g.goto('about:blank')
    b.close()
