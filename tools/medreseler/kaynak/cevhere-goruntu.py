"""390px telefon görüntüsü (sütun sütun). Önce cevhere-site.py ve kayit.py çalışır; sonra: mkdir -p D/gonder; python3 cevhere-goruntu.py D/  (D: çıktı klasörü, sonunda /)"""
import threading,functools,sys
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np
Image.MAX_IMAGE_PIXELS=None
class H(SimpleHTTPRequestHandler):
    def log_message(s,*x):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='/home/user/el-mihrab'));threading.Thread(target=srv.serve_forever,daemon=True).start()
D=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,service_workers='block');g=c.new_page()
    for k in('cevhere','ithafmurid','tuhfemurid'):
        g.goto(f'http://127.0.0.1:{srv.server_port}/medreseler.html#o-{k}-0');g.wait_for_selector('#ic .o, #ic p');g.wait_for_timeout(1200)
        h=g.evaluate('document.documentElement.scrollHeight');C=[]
        g.evaluate("document.querySelectorAll('*').forEach(e=>{if(['fixed','sticky'].includes(getComputedStyle(e).position))e.style.position='static';e.style.contentVisibility='visible'})");g.wait_for_timeout(500)
        h=g.evaluate('document.documentElement.scrollHeight');T=Image.new('RGB',(780,h*2));y=0
        while y<h:
            g.evaluate(f'scrollTo(0,{y})');r=g.evaluate('scrollY');g.screenshot(path=D+'t.png');T.paste(Image.open(D+'t.png').convert('RGB'),(0,round(r*2)));y+=844
        a=np.asarray(T.convert('L')).astype(int);dz=(a[:,30:750].max(1)-a[:,30:750].min(1))<6
        y=0;K=[]
        while y<h*2:
            e=min(y+3640,h*2)
            if e<h*2:
                while not dz[e-14:e+1].all() and e>y+2400:e-=1
                e-=6
            K.append((y,e));y=e
        for i in range(0,len(K),4):
            q=K[i:i+4];im=Image.new('RGB',(810*len(q)-30,max(e-s for s,e in q)),'#cfc6ae')
            for j,(s,e) in enumerate(q):im.paste(T.crop((0,s,780,e)),(810*j,0))
            im.save(f'{D}gonder/telefon-{k}-{i//4+1}.png',optimize=False)
        print(k,h,len(K))
    b.close()
