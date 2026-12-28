# her ünitenin Oku sekmesi telefonda baştan sona; levha: 20 sütun
import sys,io,threading,functools
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
from PIL import Image
a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
class S(SimpleHTTPRequestHandler):
    def log_message(self,*x):pass
s=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(S,directory='/home/user/el-mihrab'));threading.Thread(target=s.serve_forever,daemon=True).start()
P=[]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');g=br.new_page(viewport={'width':390,'height':844})
    g.goto(f'http://127.0.0.1:{s.server_port}/medreseler.html');g.wait_for_selector('.mk');g.add_style_tag(content='*{content-visibility:visible!important}nav{position:static!important}')
    for i in range(a,b):
        h=f'o-minhactalib-{i}';g.evaluate('h=>{location.hash=h}',h)
        g.wait_for_function("i=>document.body.dataset.e==='o'&&document.querySelector('#blm')&&document.querySelector('#blm').selectedIndex==i&&document.querySelector('.mt')",arg=i,timeout=9000);g.wait_for_timeout(60)
        im=Image.open(io.BytesIO(g.screenshot(full_page=True))).convert('RGB');w=100;im=im.resize((w,im.height*w//390),Image.LANCZOS)
        for y in range(0,im.height,1600):P.append(im.crop((0,y,w,min(y+1600,im.height))))
n=0
for k in range(0,len(P),19):
    L=Image.new('RGB',(19*106,1600),(120,120,120))
    for j,x in enumerate(P[k:k+19]):L.paste(x,(j*106,0))
    L.save(f'{out}-{n:02d}.png');n+=1
print(out,len(P),n)
