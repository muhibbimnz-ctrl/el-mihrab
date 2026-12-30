import re,html,json,sys,glob,os
def sayfa(b,p):
    t=open(f'/home/user/bidaye-kaynak/b{b}/{p}.html',encoding='utf8').read()
    bas=re.search(r'<title>(.*?)</title>',t).group(1)
    m=re.search(r'<div class="nass"[^>]*>(.*?)</div>\s*(?:<div id="appended|<div class="load-more|</article)',t,re.S)
    g=m.group(1) if m else ''
    dn=''
    q=re.search(r'<p class="hamesh">(.*?)</p>',g,re.S)
    if q: dn=q.group(1); g=g.replace(q.group(0),'')
    par=[]
    for x in re.findall(r'<p[^>]*>(.*?)</p>',g,re.S):
        x=re.sub(r'<a [^>]*btn_tag.*?</a>','',x,flags=re.S); x=re.sub(r'<br ?/?>','\n',x)
        x=html.unescape(re.sub(r'<[^>]+>','',x)); x=re.sub(r'[ \t\u200c\u200f]+',' ',x).strip()
        if x: par.append(x)
    dn=html.unescape(re.sub(r'<[^>]+>','',re.sub(r'<br ?/?>','\n',re.sub(r'<a [^>]*btn_tag.*?</a>','',dn,flags=re.S)))).strip()
    c=re.search(r'ج(\S+) - ص(\S+)',bas)
    return {'p':p,'c':c.group(1) if c else '','s':c.group(2) if c else '','par':par,'dn':dn,'yol':bas}
if __name__=='__main__':
    b=int(sys.argv[1]); L=sorted(int(os.path.basename(f)[:-5]) for f in glob.glob(f'/home/user/bidaye-kaynak/b{b}/*.html'))
    D=[sayfa(b,p) for p in L]; json.dump(D,open(f'/home/user/bidaye-kaynak/b{b}.json','w'),ensure_ascii=False)
    print(len(D),'boş:',[d['p'] for d in D if not d['par']][:20],'dn:',sum(bool(d['dn']) for d in D))
