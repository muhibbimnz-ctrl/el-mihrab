# hd.py "ibare" [kitap,..] [uzunluk]: depodaki hadis metinlerinde arar
import sys,re,json
sys.path.insert(0,'/root/n/sk')
s=open('/home/user/el-mihrab/tools/medreseler/kaynak/telhis-kur.py').read();m=re.search(r'^HAD=(\{.*?\})',s,re.M|re.S);HAD=eval(m[1])
def nz(t):
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed\u200c-\u200f]','',t);return re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي')
N=int(sys.argv[3]) if len(sys.argv)>3 else 350
for k in (sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='-' else HAD):
    n=0
    try:D=json.load(open(f'/home/user/el-mihrab/data/hadis/ara/{HAD[k]}.json',encoding='utf8'))
    except Exception as e:print(k,e);continue
    for x in D:
        T=re.sub(r'\s+',' ',nz(x[1]))
        m=re.search(re.sub(r'\.\.','.{0,120}?',nz(sys.argv[1])).replace(' ',r'[^\u0621-\u064a]+'),T)
        if m:
            print(f'[{k} {x[0]}] …{T[max(0,m.start()-60):m.start()+N]}…'[:N+500]);n+=1
            if n>2:break
