"""Tek kitapların bütün ünite ve adımlarını dört boyutta dener (önce: python3 -m http.server 8123).  python3 tools/medreseler/tek/dene.py [kitap…]
Taşma, küçük yazı, sayfa hatası, boş ekran arar; boyutlar gündüz/gece ve renk ayarıyla dönüşümlü."""
import sys,json,re
from playwright.sync_api import sync_playwright as P
s=open('medreseler-veri.js',encoding='utf8').read();G=json.loads(re.search(r'^const GOC=(.*);$',s,re.M)[1]);KT=sys.argv[1:] or list(G)
SZ=[(390,844,'',{}),(820,1180,'gece',{}),(1180,820,'',{'vr':'mor','sr':'krem'}),(1440,900,'gece',{})]
JS="""()=>{const r=[],W=innerWidth;if(document.documentElement.scrollWidth>W)r.push('taşma '+document.documentElement.scrollWidth);const A=document.querySelector('#ana');if(A.innerText.trim().length<40)r.push('boş');
const y=document.createTreeWalker(A,4),g={};let n;while(n=y.nextNode()){if(!n.data.trim())continue;const p=n.parentElement;if(g[p.className+p.tagName])continue;g[p.className+p.tagName]=1;const f=parseFloat(getComputedStyle(p).fontSize);if(f<13)r.push('küçük yazı '+f+' '+n.data.slice(0,20))}
for(const e of A.querySelectorAll('section,.so,.bm,.bt2,.bsr,.sk2,.tbs,button,select,input')){const b=e.getBoundingClientRect();if(b.width&&b.right>W+1&&!e.closest('.tbs')||b.left<-1&&!e.closest('.tbs')){r.push('kenardan çıkan '+e.className);break}}return r}"""
hata=0
with P() as p:
    b=p.chromium.launch()
    for w,h,t,a in SZ:
        c=b.new_context(viewport=dict(width=w,height=h),service_workers='block');c.route('**/fonts.g*/**',lambda r:r.abort());g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:120]))
        g.goto('http://localhost:8123/medreseler.html');g.evaluate("a=>{const D=JSON.parse(localStorage.medreseler||'{}');localStorage.medreseler=JSON.stringify({...D,...a})}",a);g.reload();g.evaluate("t=>{if(t)document.documentElement.dataset.theme=t}",t);say=0
        for k in KT:
            for u in range(len(G[k]['u'])):
                for m in 'owaes':
                    g.evaluate(f"location.hash='{m}-{k}-{u}'")
                    try:g.wait_for_function("()=>{const x=document.querySelector('#ic');return x&&x.childElementCount&&location.hash.slice(1)===(window.__h=location.hash.slice(1))}",timeout=8000);g.wait_for_timeout(45)
                    except Exception:print('AÇILMADI',w,m,k,u);hata+=1;continue
                    say+=1
                    for x in g.evaluate(JS):print(w,m,k,u,x);hata+=1
        for x in set(er):print(w,'sayfa hatası',x);hata+=1
        print(f'{w}×{h} {t or "gündüz"}: {say} ekran',flush=True)
print('toplam sorun',hata)
