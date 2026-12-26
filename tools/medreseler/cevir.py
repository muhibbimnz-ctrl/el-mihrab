import re,json,os,glob,shutil
O='/home/claude/md/o';shutil.rmtree(O,ignore_errors=True);os.makedirs(O)
def tem(s):
    s=re.sub(r'PageV\w+P\w+|PageBeg\w*|PageEnd\w*|ms\d{3,}|Milestone\d+','',s);s=re.sub(r'@\w+@?|\$\w*|¬|\bms\d+\b|\bAUTO\b|\bCHECK\b|#+ ?\|*|\*{2,}|> ?>|~~','',s)
    return re.sub(r'\s+',' ',s.replace('‏','').replace('ـ','')).strip(' |')
def beyit(s):
    m=re.fullmatch(r'\(?\s*(.{6,90}?)\s*(?:%|\.\.\.+|…|\*\*\*|\* \*)\s*(.{6,90}?)\s*\)?',s)
    return '~'+m[1].strip()+'~'+m[2].strip() if m else None
R={}
for f in sorted(glob.glob('/tmp/ham/*.txt')):
    k=os.path.basename(f)[:-4];t=open(f,encoding='utf8').read().split('#META#Header#End#',1)[-1].replace('\r','')
    t=re.sub(r'\n~~',' ',t)
    if k=='sefine':t=re.sub(r'\(\s*فصل\s*\)','\n### | فصل\n# ',t)
    S=[];cur=None
    for l in t.split('\n'):
        l=l.strip()
        if not l or l.startswith('#META'):continue
        m=re.match(r'### [|$]+\s*(.*)',l) or re.match(r'# \|+\s*(.{2,90})$',l)
        if m:
            h=re.sub(r'^\d+\s*\(?|\)?\s*\d*$','',tem(m[1])).strip(' |()[]:-')
            if 'EDITOR' in h: continue
            q=re.match(r'(.{2,25}?) ?: ?\( ?\d+ ?\)(.*)',h)
            if q and k in('celaleyn','nesefiar'):
                h='سورة '+q[1].strip()
                if cur and cur[0]==h: continue
            if len(h)>1 and not re.fullmatch(r'[\d\W]*',h):
                if cur and not cur[1]: cur[0]=(cur[0]+' · '+h)[:110]
                else: cur=[h[:110],[]];S.append(cur)
                continue
            l='# '+m[1]
        s=tem(l.lstrip('# '))
        if len(s)<2 or s in('...','…','تأليف','هوامش') or re.fullmatch(r'[\d\W]+',s):continue
        if cur is None:cur=['Başlangıç',[]];S.append(cur)
        cur[1].append(beyit(s) or s)
    for x in S:
        i=0;p=x[1]
        while i<len(p)-1:
            if p[i][0]!='~' and re.search(r'(\.\.\.|…)$',p[i]) and len(p[i])<70 and p[i+1][0]!='~' and len(p[i+1])<70:p[i:i+2]=['~'+re.sub(r'[ .…]+$','',p[i])+'~'+p[i+1]]
            i+=1
    S=[x for x in S if x[1]];Y=[]
    say={}
    for x in S:say[x[0]]=say.get(x[0],0)+1
    ilk=lambda q:' '.join(q.replace('~',' ').split()[:6])
    for x in S:
        if len(S)>2 and (say[x[0]]>1 or x[0] in('فصل','باب')):x[0]=x[0]+': '+ilk(x[1][0])
    for h,p in S:
        b=[];n=0;bl=[]
        for q in p:
            while len(q)>6000 and ' ' in q[4000:6000]:
                c=q.rfind(' ',4000,5000);c=c if c>0 else 5000;bl.append(b+[q[:c]]);b=[];n=0;q=q[c:].strip()
            if n+len(q)>9000 and b:bl.append(b);b=[];n=0
            b.append(q);n+=len(q)
        if b:bl.append(b)
        for i,x in enumerate(bl):Y.append([(ilk(x[0]) if h=='Başlangıç' and len(bl)>1 else h+(f' ({i+1})' if len(bl)>1 else '')),x])
    D=[];F=[];par=[];n=0
    for h,p in Y:
        z=sum(len(x.encode()) for x in p)
        if n+z>420000 and par:F.append(par);par=[];n=0
        D.append([h,len(F),len(par)]);par.append(p);n+=z
    F.append(par)
    json.dump(D,open(f'{O}/{k}.json','w'),ensure_ascii=False,separators=(',',':'))
    for i,x in enumerate(F):json.dump(x,open(f'{O}/{k}-{i}.json','w'),ensure_ascii=False,separators=(',',':'))
    R[k]=len(D);v=sum(1 for _,p in Y for x in p if x[0]=='~')
    print(k,'bölüm',len(D),'dosya',len(F),'beyit',v,'|',' / '.join(d[0][:24] for d in D[:4]),'|',Y[min(1,len(Y)-1)][1][0][:70])
json.dump(R,open('/home/claude/md/oku.json','w'))
