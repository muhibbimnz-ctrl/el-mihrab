import sys,re,json,time,os,subprocess
from concurrent.futures import ThreadPoolExecutor
import urllib.request
b,n=sys.argv[1],int(sys.argv[2]);O=f'/home/claude/kay/ham/{b}.jsonl'
D={json.loads(l)['i'] for l in open(O)} if os.path.exists(O) else set()
def al(i):
    for q in range(6):
        try:
            t=urllib.request.urlopen(urllib.request.Request(f'https://shamela.ws/book/{b}/{i}',headers={'User-Agent':'Mozilla/5.0'}),timeout=40).read().decode()
            m=re.search(r'<div class="nass" data-page-id="(\d+)" data-page-num="([^"]*)">(.*?)</div> <div id="appended_pages">',t,re.S)
            v=re.search(r'اختر جزءًا">\s*ج\s*([^<]*?)\s*<',t)
            if m and int(m[1])==i:return {'i':i,'p':m[2],'v':v[1] if v else '1','h':re.sub(r'<a href="#p\d+" class="btn_tag.*?</a>','',m[3],flags=re.S)}
            if i>1 and not m:return {'i':i,'p':'','v':'','h':'','yok':1}
        except Exception as x:
            time.sleep(2**q)
    print('OLMADI',i,flush=True)
L=[i for i in range(1,n+1) if i not in D]
with open(O,'a') as f,ThreadPoolExecutor(4) as e:
    for r in e.map(al,L):
        if r:f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush()
print('bitti',b)
