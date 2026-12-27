# okuma dökümünü ekrana sığacak parçalara böler: parca.py ilk son [tr] → /tmp/s/p-NNN.txt (ünite numarasıyla, 1-034 = 34; sıra numarası bir eksiktir)
import subprocess,sys,glob,os
for f in glob.glob('/tmp/s/p-*.txt'):os.remove(f)
a,b=int(sys.argv[1]),int(sys.argv[2]);tr=sys.argv[3:]
t=subprocess.run(['python3','yardimci/oku.py',','.join(str(i-1) for i in range(a,b+1)),*tr],capture_output=True,text=True,check=True).stdout
P=[];c='';on=''
for l in t.split('\n'):
    if not tr and (l[:2]=='K '):continue
    if len((c+l).encode())>28500 and not (l[:2]=='T ' and not tr):P.append(c);c=''
    c+=l+'\n'
P.append(c)
for i,x in enumerate(P):open(f'/tmp/s/p-{i:03d}.txt','w').write(x)
print(len(P),'parça',max(len(x.encode()) for x in P))
