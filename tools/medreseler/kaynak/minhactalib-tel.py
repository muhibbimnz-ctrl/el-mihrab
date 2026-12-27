import sys,threading,functools
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
from PIL import Image
class S(SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(S,directory='/home/user/el-mihrab'));threading.Thread(target=srv.serve_forever,daemon=True).start()
n,bas,son,cik=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5)
    g.goto(f'http://127.0.0.1:{srv.server_port}/medreseler.html#o-minhactalib-{n}');g.wait_for_timeout(2500)
    H=g.evaluate('document.documentElement.scrollHeight');print('boy',H,'taşma',g.evaluate('document.documentElement.scrollWidth'))
    I=[]
    for i in range(bas,son):
        g.evaluate(f'scrollTo(0,{i*730})');g.wait_for_timeout(250);g.screenshot(path='/tmp/_t.png');I.append(Image.open('/tmp/_t.png').convert('RGB'))
    w,h=I[0].size;M=Image.new('RGB',(w*len(I)+12*(len(I)-1),h),'#999')
    for i,x in enumerate(I):M.paste(x,(i*(w+12),0))
    M.save(cik)
