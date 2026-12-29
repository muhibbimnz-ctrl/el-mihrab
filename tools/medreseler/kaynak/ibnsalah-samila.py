"""shamela.ws sayfalarını harekeli indirir: ibnsalah-samila.py <kitap no> <ilk> <son> <çıktı.json>  (kalınan yerden sürer)
çıktı: {şamile sayfası:[cilt,basılı sayfa,metin]}; paragraflar \\n, renkli sözler ⟦ ⟧ arasındadır. ‖ işaretinden sonrası sayfanın altıdır (Irâkī ve Bulkīnî şerhi orada). Metin depoya konmaz.
ibnsalah: 22870 1 405 itr-h.json · 7581 1 470 ira-h.json · 29878 1 910 bin-h.json; sonra ibnsalah-samila.py cevir (ira.txt, bin.txt yazar)."""
import json,re,subprocess,sys,time,html,os
from concurrent.futures import ThreadPoolExecutor
if sys.argv[1]=='cevir':
    K=os.environ['KAY']+'/'
    for k in('ira','bin'):
        O=json.load(open(K+k+'-h.json'));P=sorted(O,key=int)
        open(K+k+'.txt','w',encoding='utf8').write('#META#Header#End#\n'+'\n'.join('# '+re.sub('[⟦⟧]','',O[p][2]).replace('\n','\n# ')+' PageV%02dP%03d'%(O[p][0],O[p][1]) for p in P)+'\n')
        for x in(k+'.ibnsalah.pkl','ibnsalah-hiza.pkl'):
            if os.path.exists(K+x):os.remove(K+x)
        print(k,len(P))
    sys.exit()
b,i,j,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
O=json.load(open(o)) if os.path.exists(o) else {}
def al(p):
    for d in (0,2,6,15,30):
        time.sleep(d);t=subprocess.run(['curl','-sS','-m','60',f'https://shamela.ws/book/{b}/{p}'],capture_output=True,text=True).stdout
        m=re.search(r'<div class="nass[^>]*data-page-num="(\d*)"[^>]*>(.*?)(?:<div class="(?:clear|text-left|betaka)|<div id="appended_pages"|تحميل الصفحة التالية)',t,re.S)
        if m:break
    else:return p,None
    c=re.search(r'<title>[^<]*?ج(\d+)',t);x=re.sub(r'<a [^>]*btn_tag.*?</a>','',m[2],flags=re.S)
    x=re.sub(r'<span class="c\d">(.*?)</span>',r'⟦\1⟧',x,flags=re.S);x=re.sub(r'<hr[^>]*>','\n‖ ',x);x=re.sub(r'</p>|<br ?/?>','\n',x)
    return p,[int(c[1]) if c else 1,int(m[1] or 0),re.sub(r' *\n\s*','\n',re.sub(r'[ \t]+',' ',html.unescape(re.sub('<[^>]+>','',x)))).strip()]
P=[p for p in range(i,j+1) if str(p) not in O]
with ThreadPoolExecutor(5) as E:
    for n,(p,v) in enumerate(E.map(al,P)):
        if v:O[str(p)]=v
        else:print('yok',p,flush=True)
        if n%200==199:json.dump(O,open(o,'w'),ensure_ascii=False);print(n+1,flush=True)
json.dump(O,open(o,'w'),ensure_ascii=False);print(len(O),'sayfa')
