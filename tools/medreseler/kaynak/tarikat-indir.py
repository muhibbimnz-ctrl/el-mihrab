"""et-Tarîkatü'l-Muhammediyye'nin izah kaynaklarını shamela.ws'den sayfa sayfa indirir: KAY=<klasör> python3 tarikat-indir.py [anahtar …]
Çıktı $KAY/<anahtar>.jsonl (ham HTML). Yarıda kalırsa yeniden çalıştırılır, inen sayfa yeniden istenmez. Kaynak metinler depoya konmaz."""
import subprocess,sys,re,json,time,os
from concurrent.futures import ThreadPoolExecutor
KITAP={'had':(21654,1500),'mug':(21550,6200),'zuh':(151169,60),'ihy':(9472,1750),'kus':(9953,620),'sif':(1614,80),'red':(21613,4000)}
def indir(k):
    b,N=KITAP[k];F=os.environ['KAY']+f'/{k}.jsonl';var={json.loads(l)['id'] for l in open(F,encoding='utf8')} if os.path.exists(F) else set()
    def al(p):
        for d in (0,2,6,15):
            time.sleep(d);t=subprocess.run(['curl','-sS','-m','60',f'https://shamela.ws/book/{b}/{p}'],capture_output=True,text=True).stdout
            if '404 Page Not Found' in t:return None
            m=re.search(r'<div class="nass[^>]*data-page-num="(\d*)"[^>]*>(.*?)(?:<div class="(?:clear|text-left|betaka)|<div id="appended_pages"|تحميل الصفحة التالية)',t,re.S)
            if m:c=re.search(r'<title>[^<]*?ج(\d+)',t);return {'id':p,'c':int(c[1]) if c else 1,'s':int(m[1] or 0),'h':m[2]}
    with ThreadPoolExecutor(4) as E,open(F,'a',encoding='utf8') as f:
        for r in E.map(al,[p for p in range(1,N+1) if p not in var]):
            if r:f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush()
if __name__=='__main__':
    for k in sys.argv[1:] or KITAP:indir(k);print(k)
