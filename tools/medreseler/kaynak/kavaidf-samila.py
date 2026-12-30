"""shamela.ws sayfalarını kaynağa ekler: KAY=… python3 tools/medreseler/kaynak/kavaidf-samila.py <anahtar> <kitap no> <şamile sayfası> [a-b …]
OpenITI metninde sayfa numarası bozuk olan kaynaklar içindir (mec, mrk …). $KAY/<anahtar>.ek.txt dosyasına yazılır; kavaidf-ara.py ana dosyanın üstüne okur."""
import json,re,subprocess,sys,time,html,os
from concurrent.futures import ThreadPoolExecutor
k,b=sys.argv[1:3];K=os.environ.get('KAY','/home/claude/kay')+'/';P=[p for q in sys.argv[3:] for p in range(int(q.split('-')[0]),int(q.split('-')[-1])+1)]
def al(p):
    for d in (0,2,6,15):
        time.sleep(d);t=subprocess.run(['curl','-sS','-m','60',f'https://shamela.ws/book/{b}/{p}'],capture_output=True,text=True).stdout
        m=re.search(r'<div class="nass[^>]*data-page-num="(\d*)"[^>]*>(.*?)(?:<div class="(?:clear|text-left|betaka)|<div id="appended_pages"|تحميل الصفحة التالية)',t,re.S)
        if m:break
    else:return p,None
    c=re.search(r'<title>[^<]*?ج(\d+)',t);x=re.sub(r'<a [^>]*btn_tag.*?</a>','',m[2],flags=re.S);x=re.sub(r'<hr[^>]*>','\n‖ ',x);x=re.sub(r'</p>|<br ?/?>','\n',x)
    return p,(int(c[1]) if c else 1,int(m[1] or 0),re.sub(r' *\n\s*','\n',re.sub(r'[ \t]+',' ',html.unescape(re.sub('<[^>]+>','',x)))).strip())
with ThreadPoolExecutor(5) as E:S=list(E.map(al,P))
with open(K+k+'.ek.txt','a',encoding='utf8') as f:
    for p,v in S:
        if v:f.write('# '+v[2].replace('\n','\n# ')+' PageV%02dP%03d\n'%v[:2]);print(p,'%d/%d'%v[:2],v[2][:60].replace('\n',' '))
        else:print('yok',p)
for x in(k+'.kavaidf.pkl',k+'.kavaidf-ham.pkl'):
    if os.path.exists(K+x):os.remove(K+x)
