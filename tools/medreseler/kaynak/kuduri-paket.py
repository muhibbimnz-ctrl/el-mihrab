"""Bir bahsin okuma dosyası: kuduri-paket.py cikti.txt 'lub 2/54 2/65' 'hid 4/412 4/425' 'cev 1/226 1/239 500' ...
4. sayı verilirse her "قوله:" / "قال:" parçasının yalnız ilk o kadar harfi alınır (kesilen yer …). Lübâb'ın üst metni ve baştaki kalıp sözler atılır."""
import re,sys
def oku(k,a,b):
    p1,p2=[tuple(map(int,x.split('/'))) for x in (a,b)]
    t=open(f'/home/claude/kay/{k}.txt',encoding='utf8').read().split('#META#Header#End#')[-1]
    t=re.sub(r'ms\d+ ?','',re.sub(r'\n~~',' ',t));q=re.split(r'PageV(\d+)P(\d+)',t)
    for i in range(0,len(q)-1,3):
        c=(int(q[i+1]),int(q[i+2]))
        if p1<=c<=p2:
            x=q[i];x=re.split(r'matn-hr">\s*</span>',x)[-1]
            x=re.sub(r'<[^>]+>|### \|+ .*|^# |^\.\.\.$','',x,flags=re.M)
            x=re.sub(r' ?- (رحمه|رضي|صلى|عليه|رحمهم|رحمهما|رضى)[^-\n]{3,30} -|رحمه(م|ما)? الله( تعالى)?|رضي الله (تعالى )?عنه(م|ما|ا)?','',x);x=re.sub(r'عليه الصلاة والسلام','ﷺ',x)
            yield c,re.sub(r'\s*\n\s*','\n',x).strip()
o=[]
def tas(a,b):
    import json
    d=json.load(open('/home/claude/kay/tas.json'))
    for p in range(int(a),int(b)+1):
        x=re.sub(r'\s+',' ',d.get(str(p-15),'YOK'));i=min([j for j in (x.find('قوله:'),x.find('قوله :')) if j>=0] or [-1])
        if i<0:i=max(x.find('*'),0) if len(x)<600 else -300
        yield (0,p),x[max(0,i-350):] if i>=0 else x[i:]
for a in sys.argv[2:]:
    k,s,e,*n=a.split();o.append(f'===== {k}')
    for c,x in (tas(s,e) if k=='tas' else oku(k,s,e)):
        if n:
            n0=int(n[0]);x=re.sub(r'"([^"]{18,}?)"',r'«\1»',x) if k=='hid' else x;P=re.split(r'(?=\(?قوله:? ?\(?|قال: ?["(]|«)',x);x=' ¶'.join(p if len(p)<=n0 else p[:n0]+'…' for p in P)
        o.append(f'[{c[0]}/{c[1]}] {x}')
s='\n'.join(o);open(sys.argv[1],'w').write(s);print(len(s))
