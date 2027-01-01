"""Şâmile sayfalarını indirir: KAY=<klasör> python3 tools/medreseler/kaynak/varakat-indir.py anahtar:kitapno …  → $KAY/<anahtar>.jsonl ({id,c,s,h}); kesilirse kaldığı yerden sürer. 50 sn sonra kendiliğinden durur, yeniden çalıştırılır."""
import sys,re,json,os,time,urllib.request
from concurrent.futures import ThreadPoolExecutor
K=os.environ['KAY'].rstrip('/')+'/';T0=time.time();SUR=float(os.environ.get('SURE','50'))
def getir(b,i):
    for q in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(f'https://shamela.ws/book/{b}/{i}',headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read().decode()
        except Exception:time.sleep(2**q)
def al(a):
    b,i=a
    if time.time()-T0>SUR:return
    t=getir(b,i)
    if not t:return
    m=re.search(r'<div class="nass" data-page-id="(\d+)" data-page-num="([^"]*)">(.*?)</div> <div id="appended_pages">',t,re.S);v=re.search(r'اختر جزءًا">\s*ج\s*(\d+)',t)
    if not m:return {'id':i,'c':0,'s':0,'h':''}
    h=re.sub(r'<a href="#p\d+" class="btn_tag.*?</a>','',m[3],flags=re.S);n=re.search(r'\d+',m[2])
    return {'id':i,'c':int(v[1]) if v else 1,'s':int(n[0]) if n else 0,'h':h}
for x in sys.argv[1:]:
    k,b=x.split(':');O=K+k+'.jsonl';D={json.loads(l)['id'] for l in open(O,encoding='utf8')} if os.path.exists(O) else set()
    N=K+k+'.say'
    if not os.path.exists(N):
        t=getir(b,1);open(N,'w').write(str(max(int(i) for i in re.findall(r'/book/'+b+r'/(\d+)',t))))
    son=int(open(N).read());L=[(b,i) for i in range(1,son+1) if i not in D];n=0
    with open(O,'a',encoding='utf8') as f,ThreadPoolExecutor(8) as e:
        for r in e.map(al,L):
            if r:f.write(json.dumps(r,ensure_ascii=False)+'\n');n+=1
    print(k,b,'son',son,'inen',len(D)+n,flush=True)
