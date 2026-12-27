"""İki nüshanın kelime farkı: A = Şâmile 124336 (Uveyda), B = Lübâb'ın üst metni. python3 nusha.py 'başlık A başı' 'başlık A sonu'"""
import re,sys,difflib
def nz(t):t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه');return re.findall('[\u0621-\u064a]+',t)
a=open('/home/claude/kay/kud.txt',encoding='utf8').read().split('#META#Header#End#')[-1]
a=re.sub(r'ms\d+','',re.sub(r'\n~~',' ',a))
b=open('/home/claude/kay/lub.txt',encoding='utf8').read().split('#META#Header#End#')[-1]
b=re.sub(r'ms\d+','',re.sub(r'\n~~',' ',b))
# B: sayfa başındaki metin parçaları
B=[];pg='1/5'
parts=re.split(r'(PageV\d+P\d+)',b)
# her sayfanın metni: '<span class="matn">' ... '</span><span class="matn-hr">'
cur=(1,5)
out=[]
for i in range(0,len(parts),2):
    seg=parts[i]
    for m in re.finditer(r'<span class="matn">(.*?)</span><span class="matn-hr">',seg,re.S):
        out.append((cur,m.group(1)))
    if i==0:
        m=re.match(r'(.*?)</span><span class="matn-hr">',seg,re.S)
        if m:out.insert(0,((1,5),m.group(1)))
    if i+1<len(parts):
        m=re.match(r'PageV(\d+)P(\d+)',parts[i+1]);cur=(int(m[1]),int(m[2])+1)
if __name__=='__main__':
    s,e=sys.argv[1],sys.argv[2]
    ia=a.find(s);ja=a.find(e,ia+10) if e!='-' else len(a)
    A=re.sub(r'PageV\d+P\d+|### \|+ AUTO','',a[ia:ja])
    p1,p2=[tuple(map(int,x.split('/'))) for x in sys.argv[3:5]]
    Bt=' '.join(re.sub(r'\(\d+\)|### \|+|^# -? ?','',x,flags=re.M) for c,x in out if p1<=c<=p2)
    if len(sys.argv)>5:
        open(sys.argv[5]+'.A','w').write(A);open(sys.argv[5]+'.B','w').write(Bt)
    wa,wb=nz(A),nz(Bt)
    sm=difflib.SequenceMatcher(None,wa,wb,autojunk=False)
    for t,i1,i2,j1,j2 in sm.get_opcodes():
        if t!='equal':print(t,'| A:',' '.join(wa[max(0,i1-3):i1]),'[',' '.join(wa[i1:i2]),']',' '.join(wa[i2:i2+2]),'| B: [',' '.join(wb[j1:j2]),']')
