"""İlmü usûli’l-fıkh'ın (Hallâf) metnini ve izah kaynaklarını shamela.ws'den sayfa sayfa indirir: KAY=<klasör> python3 hallaf-indir.py [anahtar …]
Çıktı $KAY/<anahtar>.jsonl (ham HTML). Yarıda kalırsa yeniden çalıştırılır, inen sayfa yeniden istenmez. Kaynak metinler depoya konmaz."""
import subprocess,sys,re,json,time,os
from concurrent.futures import ThreadPoolExecutor
KITAP={'met':(12380,330),'dav':(10767,260),'ser':(6301,800),'kef':(9062,2300),'deb':(13782,520),'tel':(9508,900),'sas':(6302,420),'mus':(5459,420),'ami':(10801,1500),'tnk':(21813,520),'isn':(7332,460),'bah':(21593,3900),'muv':(11435,3400),'irs':(11437,900)}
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
