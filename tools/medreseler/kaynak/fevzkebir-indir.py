"""el-Fevzü'l-kebîr'in izah kaynaklarını shamela.ws'den sayfa sayfa indirir: KAY=<klasör> python3 fevzkebir-indir.py [anahtar …]
Çıktı $KAY/<anahtar>.jsonl (ham HTML). Yarıda kalırsa yeniden çalıştırılır, inen sayfa yeniden istenmez. Kaynak metinler depoya konmaz."""
import subprocess,sys,re,json,time,os
from concurrent.futures import ThreadPoolExecutor
KITAP={'huc':(773,900),'bur':(11436,1950),'itk':(11728,1500),'fus':(13897,260),'muh':(13896,360),'izh':(30945,260),'hlf':(11183,470),'skr':(38191,180),'nhs':(13073,735),'cvz':(2176,645),'ubd':(37834,490),'arb':(133367,424),'vec':(2547,3800)}
# yalnız gereken sayfaları alınan kaynaklar: (Şâmile no, [dijital sayfa …])
SAYFA={'kst':(21715,[1269,1270]),'ahd':(38190,[7]),'imc':(1198,[565]),'cel':(12876,[409]),'buh':(1681,[7947,*range(5030,5420),*range(6515,7520),6961,7469,7362,5312,7831,7743,16,17,4272,7433,7434,7011,9138,*range(66,69),*range(76,88),2259,2637,6540,6846,7027,7117,7142,2783,6574,6576,6577,6612,6692,6700,6831,4252,5435,5555,6516,10218,10898,11152,*range(11192,11196)]),'beg':(12217,[*range(73,2700),713,714,2529,200,227,228,1998,2000,2323,2324,428,1766,1872,1934,975,1332,2122,2123,2124,2407,66,67,68,69,70]),'tab':(7798,[15344,15346,15383,5479,5482,15163,315,316]),'hkm':(2266,[*range(3138,4240),3135,3136,3137]),'tir':(1435,[*range(5042,5560),5498,1157,5187,5188,5177,5266,2481,3670,3671,5292,5293,5449,4528,5040,5041]),'msl':(1727,[954,7135,7115,6995,6674,1511,5529,7021,288,289,1672,4356,2741,*range(4379,4385)]),'tms':(5683,[209]),'slb':(18686,[840,841])}
def indir(k):
    b,N=KITAP[k] if k in KITAP else SAYFA[k];F=os.environ['KAY']+f'/{k}.jsonl';var={json.loads(l)['id'] for l in open(F,encoding='utf8')} if os.path.exists(F) else set()
    def al(p):
        for d in (0,2,6,15):
            time.sleep(d);t=subprocess.run(['curl','-sS','-m','60',f'https://shamela.ws/book/{b}/{p}'],capture_output=True,text=True).stdout
            if '404 Page Not Found' in t:return None
            m=re.search(r'<div class="nass[^>]*data-page-num="(\d*)"[^>]*>(.*?)(?:<div class="(?:clear|text-left|betaka)|<div id="appended_pages"|تحميل الصفحة التالية)',t,re.S)
            if m:c=re.search(r'<title>[^<]*?ج(\d+)',t);return {'id':p,'c':int(c[1]) if c else 1,'s':int(m[1] or 0),'h':m[2]}
    with ThreadPoolExecutor(4) as E,open(F,'a',encoding='utf8') as f:
        for r in E.map(al,[p for p in (range(1,N+1) if isinstance(N,int) else N) if p not in var]):
            if r:f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush()
if __name__=='__main__':
    for k in sys.argv[1:] or [*KITAP,*SAYFA]:indir(k);print(k)
