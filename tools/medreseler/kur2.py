import re,os,json,shutil,runpy
H='#META#Header#End#';src='/tmp/ham/';y='/tmp/yeni/'
def oku(p):return re.sub(r"<[^<>]*>","",open(p,encoding="utf8").read().split(H,1)[-1])
def sade(t):return re.sub(r'\n~~',' ',re.sub(r' ?\bms\d+\b','',t))
ANA=re.compile(r'(^|[\[( ])(كتاب|باب|فصل|الفصل|مقدمة|خاتمة|القول|الشرط)')
def bas(t,ana):  # başlıkları süz: alt başlıklar metnin içine iner
    o=[]
    for l in t.split('\n'):
        m=re.match(r'### [|$]+\s*(.*)',l)
        if not m:o.append(l);continue
        h=re.sub(r'\b(AUTO|CHECK)\b','',m[1]);h=re.sub(r'PageV\w+','',h).strip()
        if not h:continue
        if ana(h) and len(h)<110:o.append('### | '+h)
        else:o.append('# '+h.strip('[]'))
    return '\n'.join(o)
def yaz(k,t):open(f'/tmp/son/{k}.txt','w',encoding='utf8').write(H+'\n'+t)
shutil.rmtree('/tmp/son',ignore_errors=True);os.makedirs('/tmp/son')
yaz('sagir',bas(sade(oku(y+'sagir.txt')),lambda h:ANA.search(h[:14])))
c=sade(oku(y+'cem.txt'));c='\n'.join(l for l in c.split('\n') if not re.match(r'### .*حاشية',l));yaz('cem',c)
yaz('sluma',bas(sade(oku(src+'sluma2.txt')),lambda h:re.search(r'(كتاب|الفصل|فصل|مقدمة|باب)',h[:22])))
yaz('multeka',sade(oku(src+'multeka.txt')))
yaz('behce',bas(sade(oku(src+'behce.txt')),lambda h:1))
yaz('tedeb','\n'.join(l for l in sade(oku(src+'tedeb.txt')).split('\n') if not re.fullmatch(r'### \| *\.*\s*',l)))
t=sade(oku(src+'cakaid.txt'));t=re.sub(r'\n# (الفصل (?:الأول|الثاني|الثالث|الرابع|الخامس|السادس|السابع) في \S+(?: \S+)?)',r'\n### | \1\n# \1',t);yaz('cakaid',t)
s=open('/home/claude/el-mihrab/tools/medreseler/cevir.py').read().replace("/home/claude/md/oku.json","/tmp/w/oku.json").replace("/home/claude/md/o","/tmp/w/o").replace("/tmp/ham/","/tmp/son/")
exec(compile(s,'cevir','exec'))
