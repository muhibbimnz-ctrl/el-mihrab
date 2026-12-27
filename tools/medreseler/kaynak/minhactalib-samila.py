"""shamela.ws sayfalarını harekeli indirir: minhactalib-samila.py <kitap no> <ilk> <son> <çıktı.json>  (kalınan yerden sürer)
çıktı: {şamile sayfası:[cilt,basılı sayfa,metin]}; paragraflar \\n, renkli sözler ⟦ ⟧ arasındadır. Metin depoya konmaz."""
import json,re,subprocess,sys,time,html,os
from concurrent.futures import ThreadPoolExecutor
b,i,j,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
O=json.load(open(o)) if os.path.exists(o) else {}
def al(p):
    for d in (0,2,6,15,30):
        time.sleep(d);t=subprocess.run(['curl','-sS','-m','60',f'https://shamela.ws/book/{b}/{p}'],capture_output=True,text=True).stdout
        m=re.search(r'<div class="nass[^>]*data-page-num="(\d*)"[^>]*>(.*?)(?:<div class="(?:clear|text-left|betaka)|تحميل الصفحة التالية)',t,re.S)
        if m:break
    else:return p,None
    c=re.search(r'<title>[^<]*?ج(\d+)',t);x=re.sub(r'<a [^>]*btn_tag.*?</a>','',m[2],flags=re.S)
    x=re.sub(r'<span class="c\d">(.*?)</span>',r'⟦\1⟧',x,flags=re.S);x=re.sub(r'</p>|<br ?/?>|<hr[^>]*>','\n',x)
    return p,[int(c[1]) if c else 1,int(m[1] or 0),re.sub(r' *\n\s*','\n',re.sub(r'[ \t]+',' ',html.unescape(re.sub('<[^>]+>','',x)))).strip()]
P=[p for p in range(i,j+1) if str(p) not in O]
with ThreadPoolExecutor(10) as E:
    for n,(p,v) in enumerate(E.map(al,P)):
        if v:O[str(p)]=v
        else:print('yok',p,flush=True)
        if n%200==199:json.dump(O,open(o,'w'),ensure_ascii=False);print(n+1,flush=True)
json.dump(O,open(o,'w'),ensure_ascii=False);print(len(O),'sayfa')
