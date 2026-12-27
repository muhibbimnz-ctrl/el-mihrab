# Şâmile 1141 sayfalarını doğrudan siteden $KAY/sm'ye alır (robots.txt izin veriyor): indir.py <ilk id> <son id> | indir.py dene <id>…
import sys,re,html,json,os,time,urllib.request
K=os.environ.get('KAY','/home/claude/kay')
def al(n):
    for k in range(4):
        try:return urllib.request.urlopen(urllib.request.Request(f'https://shamela.ws/book/1141/{n}',headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read().decode('utf8')
        except Exception as e:
            if getattr(e,'code',0)==404:return None
            time.sleep(3*(k+1));s=e
    raise s
def coz(h,n):
    m=re.search(r'<div class="nass"[^>]*data-page-id="%d"[^>]*>(.*?)</div>'%n,h,re.S);b=m[1]
    b=re.sub(r'<p class="hamesh.*','',b,flags=re.S)
    b=re.sub(r'<a [^>]*btn_tag.*?</a>','',b,flags=re.S)
    b=re.sub(r'</p>\s*|<br ?/?>','\n',b);b=html.unescape(re.sub(r'<[^>]+>','',b))
    t='\n'.join(x.strip() for x in b.split('\n') if x.strip())
    c=re.search(r'<title>ج(\d+) - ص(\d+)',h)
    return t,(c and (int(c[1]),int(c[2])))
if __name__=='__main__':
    if sys.argv[1]=='dene':
        for n in map(int,sys.argv[2:]):
            t,c=coz(al(n),n);e=json.load(open(f'{K}/sm/{n:04d}.json'));e=e if isinstance(e,str) else e['text']
            z=lambda s:re.sub(r'\s+',' ',s);print(n,c,z(t)==z(e),t.count('\n')==e.count('\n'))
            if z(t)!=z(e):
                a,b=z(t),z(e);i=next((i for i in range(min(len(a),len(b))) if a[i]!=b[i]),min(len(a),len(b)));print('  yeni',a[i-30:i+60],'\n  eski',b[i-30:i+60])
        sys.exit()
    y=b=0
    for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
        f=f'{K}/sm/{n:04d}.json'
        if os.path.exists(f):continue
        h=al(n)
        if not h:
            print('yok',n);b+=1
            if b>4:break
            continue
        b=0
        t,c=coz(h,n);
        if not c:print('cilt/sayfa okunamadı',n)
        json.dump({'book_id':1141,'page_id':n,'text':t,'citation':{'markdown':('[x (%d/ %d)](y)'%(c or (0,0))).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))}},open(f,'w'),ensure_ascii=False);y+=1;time.sleep(.4)
    print('yeni sayfa',y)
