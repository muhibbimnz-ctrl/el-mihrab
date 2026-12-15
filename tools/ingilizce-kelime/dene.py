"""Sayfayı telefon boyunda açar, her ünitenin bütün alıştırmalarını çözer. Önce: python3 -m http.server 8123"""
from playwright.sync_api import sync_playwright as P
import glob,json,sys
ex=glob.glob('/opt/pw-browsers/chromium*/chrome-linux*/chrome')
H=[x for x in json.load(open('data/ingilizce-kelime/harita.json'))['uniteler'] if x['hazir']]
# dene.py [a2-01] → yalnız o üniteden sonrakiler
if len(sys.argv)>1:H=[x for x in H if x['id']>=sys.argv[1]]
with P() as p:
    b=p.chromium.launch(executable_path=ex[0] if ex else None);c=b.new_context(viewport=dict(width=390,height=844),service_workers='block');g=c.new_page();er=[]
    g.on('pageerror',lambda e:er.append(str(e)))
    g.goto('http://localhost:8123/diller.html');g.wait_for_timeout(800)
    l=g.locator('a[href="ingilizce-kelime.html"]');print('Diller bağlantısı',l.count());g.goto('http://localhost:8123/ingilizce-kelime.html');g.wait_for_selector('.kel')
    for x in H:
        n=x['no'];U=json.load(open('data/ingilizce-kelime/%s.json'%x['id']))
        g.click('[data-har]');g.click(f'#penI [data-sv="{x["seviye"]}"]');g.click(f'#penI [data-u="{x["id"]}"]');g.wait_for_function(f"location.hash==='#{x['id']}'&&document.querySelector('.ub h2')&&document.querySelector('.ub h2').textContent.startsWith('Ünite {n}:')")
        g.evaluate("for(let i=0;i<20;i++)document.querySelector(`#m [data-ogr='${i}']`).click()");w=0
        for s in range(2,6):
            g.click(f'#sek [data-s="{s}"]');w=max(w,g.evaluate("document.documentElement.scrollWidth"))
            g.evaluate("""U=>{document.querySelectorAll('[data-sm]').forEach(e=>{const L={u:U.kullanim,b:U.bosluk,t:U.test,g:U.durum}[e.dataset.sm];if(L)e.querySelector(`.sec:not(.kil) [data-j="${L[e.dataset.i].d}"]`)?.click()});
              document.querySelectorAll('[data-sq]').forEach(e=>{const q=(e.dataset.sq==='i'?U.bilgi:U.hikaye).sorular[e.dataset.i];e.querySelector(`.grid3:not(.kil) [data-j="${q.d}"]`)?.click()});
              document.querySelectorAll('[data-el]').forEach(x=>{x.click();document.querySelector(`[data-er='${x.dataset.el}']`).click()});
              document.querySelectorAll('[data-kur]').forEach(e=>{U.kur[e.dataset.kur].parca.forEach(p=>[...e.querySelectorAll('.sec .blok:not(.gz)')].find(b=>b.dataset.p===p)?.click());e.querySelector('[data-kt]')?.click()})}""",U)
        print(x['id'],g.inner_text('#yuz'),'genişlik',w,'HATA' if 'undefined' in g.inner_text('#m') or w>390 or g.inner_text('#yuz')!='100%' else 'tamam')
    print('sayfa hataları:',er)
