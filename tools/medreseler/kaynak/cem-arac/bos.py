import subprocess,sys,re,os,glob
import numpy as np
from PIL import Image
P=sys.argv[1];a=int(sys.argv[2]) if len(sys.argv)>2 else 1
os.system('rm -rf /tmp/bs;mkdir /tmp/bs');os.system(f'pdftoppm -r 30 -gray -f {a} {P} /tmp/bs/p')
r=[]
for f in sorted(glob.glob('/tmp/bs/p*')):
    m=np.array(Image.open(f));h=m.shape[0];y=np.where((m[:int(h*.925)]<200).any(1))[0];d=(y.max()/h if len(y) else 0);n=int(re.findall(r'-(\d+)\.',f)[0]);r.append((n,round(float(d),2)))
print('ortalama doluluk',round(sum(x for _,x in r)/len(r),2));print('az dolu:',[x for x in r if x[1]<.3])
