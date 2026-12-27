"""Kudûrî'nin ek kaynakları: ünitelerde anılan tek tük sayfalar shamela.ws'den indirilir (metin depoya konmaz).
kuduri-ek.py [KAY klasörü]. Anahtar: (Şâmile kitabı, Şâmile sayfaları); cilt ve basılı sayfa sayfanın kendisinden okunur."""
import json,re,subprocess,sys,time,html,os
from concurrent.futures import ThreadPoolExecutor
D=(sys.argv[1] if len(sys.argv)>1 else os.environ.get('KAY','/home/claude/kay'))+'/'
L={'bhr':(12227,[38]),'bed':(8183,[817]),'mbs':(5423,[4870]),'nsb':(11428,[1578]),'tlh':(123608,[1908]),'zhy':(384,[304,1754]),
   'kuv':(663,[506,617]),'msr':(432,[4185,4635]),'mec':(8356,[6777,16964]),'sym':(30079,[266,267,268])}
def al(b,p):
    for d in (0,3,8,20):
        time.sleep(d);t=subprocess.run(['curl','-sS','-m','60',f'https://shamela.ws/book/{b}/{p}'],capture_output=True,text=True).stdout
        m=re.search(r'class="nass[^>]*data-page-num="(\d+)"[^>]*>(.*)',t,re.S)
        if m:break
    else:sys.exit(f'inmedi {b}/{p}')
    c=re.search(r'<title>[^<]*?ج(\d+)',t);x=re.sub(r'<(script|style).*?</\1>','',m[2].split('تحميل الصفحة التالية')[0],flags=re.S)
    return int(c[1]) if c else 1,int(m[1]),re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',x))).strip()
with ThreadPoolExecutor(6) as E:
    R={k:[E.submit(al,b,p) for p in P] for k,(b,P) in L.items()}
    for k,F in R.items():
        S=[f.result() for f in F]
        with open(D+k+'.txt','w',encoding='utf8') as w:
            w.write('#META#Header#End#\n')
            for c,n,x in S:w.write(f'{x}\nPageV{c:02d}P{n:03d}\n')
        if os.path.exists(D+k+'.ara.pkl'):os.remove(D+k+'.ara.pkl')
        print(k,' '.join(f'{c}/{n}' for c,n,_ in S))
