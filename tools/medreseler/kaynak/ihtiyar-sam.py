"""İndirilen Şâmile sayfalarını serh-ara.py'nin okuduğu metne çevirir: ihtiyar-sam.py → KAY/tar.txt (30086, et-Ta'rîf), KAY/tas.txt (985, et-Tashîh). Sayfa numarası basılı sayfadır."""
import re,html,glob,os
KAY=os.environ.get('KAY','/home/claude/kay')
for b,k in (('30086','tar'),('985','tas'),('1066','iht')):
    F=sorted(glob.glob(f'{KAY}/sm/{b}/*.html'),key=lambda f:int(os.path.basename(f)[:-5]));O={};son=0;bas=b!='30086'
    for f in F:
        t=open(f,encoding='utf8',errors='ignore').read();i=t.find('class="nass')
        if i<0:continue
        x=t[i:];j=x.find('id="appended_pages"');x=x[:j] if j>0 else x;m=re.search(r'data-page-num="(\d+)"',x)
        if not m:continue
        cl=re.search(r'title="الجزء|aria-label="الجزء (\d+)',t);c=int(cl[1]) if cl and cl[1] else 1
        x=x[x.find('>')+1:];x=re.sub(r'<a [^>]*class="btn_tag.*?</a>','',x,flags=re.S);x=re.sub(r'</p>|<br ?/?>','\n',x);x=html.unescape(re.sub('<[^>]+>','',x));x=re.sub(r'\n?\s*<div.*','',x,flags=re.S)
        if not bas:   # et-Ta'rîf: nâşirin önsözü metinle aynı sayfa numaralarını taşır, atlanır
            n_=int(m[1]);eski,son=son,n_
            if n_>=eski or eski<20:continue   # numara 1'e dönünce metin başlar
            bas=True
        O[(c,int(m[1]))]=O.get((c,int(m[1])),'')+'\n'+x.strip()
    with open(f'{KAY}/{k}.txt','w',encoding='utf8') as w:
        w.write('#META#Header#End#\n')
        for (c,p),x in O.items():w.write(re.sub(r'\n+','\n# ',x).strip()+f'\nPageV{c:02d}P{p:03d}\n')
    if os.path.exists(f'{KAY}/{k}.ara.pkl'):os.remove(f'{KAY}/{k}.ara.pkl')
    print(k,len(F),'dosya',len(O),'sayfa',list(O)[:2],list(O)[-1:])
