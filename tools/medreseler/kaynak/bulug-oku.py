"""Bulûğ şerhi için kaynak okuyucu. bulug-oku.py KEY c/s [c/s]  ·  bulug-oku.py KEY -a "regex" [adet] [önce] [sonra]
KEY: bulug-indir.py listesindeki kısa ad. Klasör: $KAY (yoksa /home/claude/kay)."""
import os,pickle,re,sys
D=os.environ.get('KAY','/home/claude/kay')+'/'
def yukle(k):
    p=D+k+'.pkl'
    if os.path.exists(p):return pickle.load(open(p,'rb'))
    t=open(D+k+'.txt',encoding='utf8').read().split('#META#Header#End#')[-1];t=re.sub(r'ms\d+','',re.sub(r'\n~~',' ',t));q=re.split(r'PageV(\d+)P(\d+)',t)
    S=[(int(q[i+1]),int(q[i+2]),q[i].strip()) for i in range(0,len(q)-1,3)];pickle.dump(S,open(p,'wb'));return S
def temiz(x):
    x=re.sub(r'\(¬?\d+\)|\([أبجدهوزحطي]\)|# ','',x);x=re.sub(r'- رضي الله عنهم?ا? -|رضي الله عنهم?ا?','ر',x);return re.sub(r'\s+',' ',re.sub(r'(- )?صلى الله عليه وسلم( -)?','ﷺ',x))
norm=lambda t:re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه')
if __name__=='__main__':
    a=sys.argv;S=yukle(a[1])
    if a[2]=='-a':
        r=re.compile(norm(a[3]));n,b,c=[int(x) for x in (a[4:]+['8','100','400'][len(a[4:]):])]
        for v,p,x in S:
            x=norm(temiz(x));m=r.search(x)
            if m and n:n-=1;print(f'[{a[1]} {v}/{p}]',x[max(0,m.start()-b):m.end()+c],'\n')
    else:
        u=tuple(map(int,a[2].split('/')));w=tuple(map(int,a[-1].split('/')))
        for v,p,x in S:
            if u<=(v,p)<=w:print(f'[{v}/{p}]',temiz(x))
