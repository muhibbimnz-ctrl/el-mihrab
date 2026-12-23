import re,os,json,shutil
H='#META#Header#End#'
def oku(k):
    t=open(f'/tmp/ham/{k}.txt',encoding='utf8').read().split(H,1)[-1]
    return re.sub(r'\n~~',' ',re.sub(r' ?\bms\d+\b','',re.sub(r'<[^<>]*>','',t)))
def yaz(k,t):open(f'/tmp/son/{k}.txt','w',encoding='utf8').write(H+'\n'+t)
shutil.rmtree('/tmp/w/o3',ignore_errors=True);shutil.rmtree('/tmp/son',ignore_errors=True);os.makedirs('/tmp/son')
def bas(t,ok):
    o=[]
    for l in t.split('\n'):
        m=re.match(r'### [|$]+\s*(.*)',l)
        if not m:o.append(l);continue
        h=re.sub(r'\b(AUTO|CHECK)\b|PageV\w+','',m[1]).strip()
        if not h or re.fullmatch(r'[\d\W]*',h):continue
        o.append(('### | ' if ok(h,l) else '# ')+h)
    return '\n'.join(o)
# Mütenebbî: "% a % % b % n" -> beyit; "البحر" yeni şiir
t=oku('mutenebbi');o=[]
for l in t.split('\n'):
    if re.match(r'### ',l):continue
    m=re.search(r'البحر ?: ?([^%\d]*)',l);bir=l
    x=re.match(r'# ?%\s*(.*)',l)
    if x:
        p=[re.sub(r'PageV\w+|\d+','',a).strip() for a in re.split(r'%',re.split(r'البحر',l)[0].lstrip('# '))];p=[a for a in p if len(a)>3]
        if len(p)>=2:
            if o and o[-1]=='§':o[-1]='### | '+' '.join(p[0].split()[:6])
            o.append('# '+p[0]+' ... '+p[1])
        elif p:o.append('# '+p[0])
    if m:o.append('§')
yaz('mutenebbi','\n'.join(a for a in o if a!='§'))
yaz('hamase',bas(re.sub(r'(### \$) *\d+ *- *',r'\1 ',oku('hamase')),lambda h,l:l.startswith('### $')))
for k in('cezeriyye','muvmuh','takribnevevi','itmam','kelile','sssuzur','telhis'):yaz(k,bas(oku(k),lambda h,l:len(h)<110 and 'بسم الله' not in h))
yaz('nehcbelaga',bas(oku('nehcbelaga'),lambda h,l:not l.startswith('### |||') and len(h)<160))
yaz('lubbusul',re.sub(r'\n# ((?:الكتاب|المقدمات|خاتمة)[^\n]{0,60})',r'\n### | \1\n# \1',oku('lubbusul')))
T=re.sub(r'\n# _{5,}\n.*?(?=PageV\w+|\Z)','\n',oku('kitabasar'),flags=re.S)
T=re.sub(r'\bB(ه|ها|هما|هم)\b',r'رضي الله عن\1',T);T=re.sub(r'(?<![A-Za-z])A(?![A-Za-z])','صلى الله عليه وسلم',T);T=re.sub(r'(?<![A-Za-z])C(?![A-Za-z])','رحمه الله',T)
T=re.sub(r'\s*\(\d+\)','',T)
T=re.sub(r'PageV\w+\s+(باب[^\n]{2,140}?)\s*PageV\w+',r'\n### | \1\n',T)
T=re.sub(r'(?:PageV\w+)?\s*(\b\d{1,3} - (?=\S))',r'\n# \1',T);T=re.sub(r'PageV\w+','',T).replace('# الآثار لمحمد بن الحسن','')
yaz('kitabasar',re.sub(r'\n(?![#\n])',r'\n# ',T))
yaz('cevamicami',re.sub(r'\n# \W*(سورة [\u0621-\u064a ]{2,22}?)(?=[\s(*\d,،:]*(?:مكية|مدنية|\n))',r'\n### | \1\n# \1',oku('cevamicami')))
yaz('ezheriyye',re.sub(r'\n# \(?((?:باب|فصل)[^\n]{0,60})',r'\n### | \1\n# \1',oku('ezheriyye')))
yaz('cevhermeknun',re.sub(r'\n# \(?((?:الباب|الفن|مقدمة|المقدمة|فصل)[^\n]{0,50})',r'\n### | \1\n# \1',oku('cevhermeknun').replace('### | CHECK [اللب المصون شرح الجوهر]','')))
s=open('/home/claude/el-mihrab/tools/medreseler/cevir.py').read().replace("/home/claude/md/oku.json","/tmp/w/oku3.json").replace("/home/claude/md/o","/tmp/w/o3").replace("/tmp/ham/","/tmp/son/")
exec(compile(s,'cevir','exec'))

import glob
R='/home/claude/el-mihrab/data/medreseler/metin/';O=json.load(open('/tmp/w/oku3.json'))
for k in O:
    A=json.load(open(f'/tmp/w/o3/{k}.json',encoding='utf8'));P={}
    for f in glob.glob(f'/tmp/w/o3/{k}-*.json'):P[int(f.rsplit('-',1)[1][:-5])]=json.load(open(f,encoding='utf8'))
    assert all(P[a[1]][a[2]] for a in A) and sum(map(len,P.values()))==len(A)
    top=sum(os.path.getsize(f) for f in glob.glob(f'/tmp/w/o3/{k}-*.json'))
    for f in glob.glob(R+k+'.json')+glob.glob(R+k+'-*.json'):os.remove(f)
    y=lambda ad,v:json.dump(v,open(R+ad+'.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    if top<1300000:y(k,[[a[0],P[a[1]][a[2]]] for a in A])
    else:
        y(k,[a[:2] for a in A])
        for n in P:y(f'{k}-{n}',{str(i):P[n][a[2]] for i,a in enumerate(A) if a[1]==n})
