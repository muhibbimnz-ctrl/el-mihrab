"""390px telefon görüntüsü. Önce katr-site.py <klasör> ve CIKTI ile serh çalışır; sonra (depo kökünden): python3 katr-goruntu.py <deneme klasörü> <çıktı klasörü> [ünite sırası…]
Deneme klasöründe bulunan dosya oradan, öbürleri depodan sunulur. Her görüntü yan yana en çok dört telefon boyu sütundur."""
import threading,functools,sys,os
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np
Image.MAX_IMAGE_PIXELS=None
DN,D=sys.argv[1].rstrip('/'),sys.argv[2].rstrip('/')+'/';N=[int(x) for x in sys.argv[3:]] or [0];os.makedirs(D,exist_ok=True)
class H(SimpleHTTPRequestHandler):
    def log_message(s,*x):pass
    def translate_path(s,p):
        r=super().translate_path(p);y=DN+r[len(os.getcwd()):];return y if os.path.isfile(y) else r
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=os.getcwd()));threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,service_workers='block');g=c.new_page();g.on('pageerror',lambda x:print('HATA',x))
    for n in N:
        g.goto('about:blank');g.goto(f'http://127.0.0.1:{srv.server_port}/medreseler.html#o-katr-{n}');g.wait_for_selector('#ic article');g.evaluate("document.querySelectorAll('.ibt,.bil,.dnd').forEach(x=>x.open=true)");g.wait_for_timeout(1200)
        g.evaluate("document.querySelectorAll('*').forEach(e=>{if(['fixed','sticky'].includes(getComputedStyle(e).position))e.style.position='static';e.style.contentVisibility='visible'})");g.wait_for_timeout(500)
        print('yana taşma',g.evaluate('document.documentElement.scrollWidth'),g.evaluate("[...document.querySelectorAll('#ic .by span,#ic .byt span')].filter(x=>x.scrollWidth>x.clientWidth+1&&getComputedStyle(x).display!='inline').length"))
        h=g.evaluate('document.documentElement.scrollHeight');T=Image.new('RGB',(780,h*2));y=0
        while y<h:
            g.evaluate(f'scrollTo(0,{y})');r=g.evaluate('scrollY');g.screenshot(path=D+'t.png');T.paste(Image.open(D+'t.png').convert('RGB'),(0,round(r*2)));y+=844
        a=np.asarray(T.convert('L')).astype(int);dz=(a[:,30:750].max(1)-a[:,30:750].min(1))<6;y=0;K=[]
        while y<h*2:
            e=min(y+3640,h*2)
            if e<h*2:
                while not dz[e-14:e+1].all() and e>y+2400:e-=1
                e-=6
            K.append((y,e));y=e
        for i in range(0,len(K),4):
            q=K[i:i+4];im=Image.new('RGB',(810*len(q)-30,max(e-s for s,e in q)),'#cfc6ae')
            for j,(s,e) in enumerate(q):im.paste(T.crop((0,s,780,e)),(810*j,0))
            im.save(f'{D}telefon-{n}-{i//4+1}.png')
        print(n,h,len(K))
    os.remove(D+'t.png');b.close()
