import os,sys,threading,functools
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
class S(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
s=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(S,directory=os.environ.get('KOK','/home/claude/el-mihrab')));threading.Thread(target=s.serve_forever,daemon=True).start()
C=os.environ['CHROME']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=C)
    for th in('acik','gece'):
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2 if th=='acik' else 1,reduced_motion='reduce');c.add_init_script("localStorage.setItem('beyan2.set',JSON.stringify({theme:'%s'}))"%('gece' if th=='gece' else ''))
        c.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort());g=c.new_page();g.goto(f'http://127.0.0.1:{s.server_port}/medreseler.html#o-fethbab-'+(sys.argv[1] if len(sys.argv)>1 else '1'));g.wait_for_selector('.mem .cft');g.wait_for_timeout(800)
        for i,y in enumerate((0,700,1400,2100,2800,3500)):
            g.evaluate(f'scrollTo(0,{y})');g.wait_for_timeout(150);g.screenshot(path=f'/tmp/tel-{th}-{i}.png')
        print(th,g.evaluate('document.documentElement.scrollWidth'),g.evaluate('document.body.scrollHeight'))
        g.evaluate("document.querySelector('.ozt').scrollIntoView()");g.wait_for_timeout(150);g.screenshot(path=f'/tmp/tel-{th}-son.png')
    b.close()
