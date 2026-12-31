# bak.py 'src#regex#adet#önce#sonra' ...   /  'src#s c/p-p'
import sys,re,pickle
C={}
def y(k):
    if k not in C:C[k]=pickle.load(open(f'/home/user/bidaye-kaynak/on_{k}.pkl','rb'))
    return C[k]
for q in sys.argv[1:]:
    x=q.split('#')
    if x[1][:2]=='s ':
        c,s=x[1][2:].split('/');a,b=(s.split('-')*2)[:2]
        for p in range(int(a),int(b)+1):print(f'[{x[0]} {c}/{p}]',y(x[0]).get((int(c),p),'YOK'))
        continue
    n,o,s=(list(map(int,x[2:]))+[2,80,500][len(x)-2:])[:3]
    print('##',q);v=0
    for a,t in y(x[0]).items():
        m=re.search(x[1],t)
        if m:
            print(f'[{x[0]} {a[0]}/{a[1]}]',t[max(0,m.start()-o):m.end()+s]);v+=1
            if v>=n:break
    if not v:print('YOK')
