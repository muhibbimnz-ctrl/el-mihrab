"""ara.py hazirla | ara.py s <kisa> <c/s> [n] | ara.py <kisa> "regex" [adet] [önce] [sonra] [c/s-c/s]"""
import re,sys,pickle,os
D=os.environ.get('KAY','kay').rstrip('/')+'/'  # kaynak metinlerin klasörü
HR='[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed]'
def nz(t):
    t=re.sub(HR,'',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي');return t
def dz(t):return ' '.join(re.findall('[\u0621-\u064a]+',nz(t)))
CB=[0,544,1032,1527,1999,2479,2987,3495,9999]
def yukle(k):
    f=D+k+'.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    t=open(D+k+'.txt',encoding='utf8').read();t=t.split('#META#Header#End#')[-1];t=re.sub(r'ms\d+','',t)
    R={}
    if k=='sav':
        for m in re.finditer(r'### \|\| \[(\d+)\.([\d\-, ]+)\]\n(.*?)(?=\n### |\Z)',t,re.S):
            r=re.findall(r'\d+',m[2]);x=re.sub(r'\s+',' ',re.sub(r'\n(~~|#+)?',' ',m[3])).strip('# ')
            for a in range(int(r[0]),int(r[-1])+1):R[(int(m[1]),a)]=x
    else:
        P=re.split(r'PageV(\d+)P(\d+)',t)
        for i in range(0,len(P)-1,3):
            v,p=int(P[i+1]),int(P[i+2])
            if k=='cml':
                j=max(z for z in range(8) if CB[z]<=p);v,p=j+1,p-CB[j]
            x=re.sub(r'\s+',' ',re.sub(r'\n(~~|#+)?',' ',P[i])).strip('# =');R[(v,p)]=R.get((v,p),'')+' '+x
    pickle.dump(R,open(f,'wb'));return R
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='hazirla':
        for f in sorted(os.listdir(D)):
            if f.endswith('.txt') and not f.startswith('cl'):print(f,len(yukle(f[:-4])),end=' ')
    elif a[0]=='s':
        R=yukle(a[1]);v,p=map(int,a[2].split('/'))
        for i in range(int(a[3]) if len(a)>3 else 1):print(f'[{a[1]} {v}/{p+i}]',re.sub(HR,'',R.get((v,p+i),'YOK')))
    else:
        R=yukle(a[0]);n=int(a[2]) if len(a)>2 else 3;o=int(a[3]) if len(a)>3 else 150;s=int(a[4]) if len(a)>4 else 400;rx=re.compile(nz(a[1]));c=0
        lo,hi=(tuple(map(int,z.split('/'))) for z in a[5].split('-')) if len(a)>5 else ((0,0),(99,9999))
        gor=set()
        for (v,p),x in R.items():
            if x in gor:continue
            gor.add(x)
            if not lo<=(v,p)<=hi:continue
            y=re.sub('\\s+',' ',nz(x));m=rx.search(y)
            if m:
                print(f'[{a[0]} {v}/{p}] …{y[max(0,m.start()-o):m.end()+s]}…');c+=1
                if c>=n:break
