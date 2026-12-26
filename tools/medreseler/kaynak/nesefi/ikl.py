"""ikl.py cilt 'regex' [adet önce sonra] : el-İklîl djvu metninde arama"""
import sys,re,os
def nz(t):
    t=re.sub('[\u064b-\u065f\u0670\u0640\u200e\u200f]','',t);t=re.sub('[أإآٱ]','ا',t);t=re.sub('[ىیئ]','ي',t).replace('ة','ه').replace('ؤ','و').replace('ک','ك').replace('ھ','ه').replace('ء','')
    return re.sub(' +',' ',re.sub('[^\u0621-\u064a0-9٠-٩]+',' ',t))
v,q=sys.argv[1:3];n,a,b=(list(map(int,sys.argv[3:]))+[3,150,300][len(sys.argv)-3:])[:3]
t=nz(open(f"{os.environ['KAY']}/ikl{v}.djvu",encoding='utf8').read().split('<pre>')[-1])
for m in list(re.finditer(nz(q) if not re.search(r'[.*\[]',q) else q,t))[:n]:
    p=re.findall(r'سوره \S+ الايه [0-9٠-٩]+',t[max(0,m.start()-3500):m.start()]);print('['+(p[-1] if p else '?')+']',t[max(0,m.start()-a):m.end()+b],'\n')
