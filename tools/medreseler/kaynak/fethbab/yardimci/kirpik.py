# sayfa altında kesik satır parçası arar: son mürekkep bandı ince ve öncekinden uzaksa
import sys,glob,re,cv2,numpy as np
d=sys.argv[1]
for f in sorted(glob.glob(d+'/p-*.jpg')):
    a=cv2.imread(f,0);h=a.shape[0];r=(a[:int(h*.95)]<150).any(axis=1);b=[];s=None
    for i,v in enumerate(r):
        if v and s is None:s=i
        if not v and s is not None:b.append((s,i));s=None
    if len(b)>2 and b[-1][1]-b[-1][0]<=2 and b[-1][0]>h*.85:print(f[-7:-4],b[-2:],h)
