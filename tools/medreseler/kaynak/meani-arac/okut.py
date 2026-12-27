# python3 /tmp/okut.py 1|2 ilk son  -> /tmp/o1/NN.txt (Arapça+tercüme) yahut /tmp/o2 (yalnız Türkçe)
import json,re,glob,sys
K='/home/user/el-mihrab/';m,a,b=map(int,sys.argv[1:4]);lim=int(sys.argv[4]) if len(sys.argv)>4 else 46000
D=json.load(open(K+'data/medreseler/metin/meani.json'))
H=re.compile('[\u064b-\u0652\u0670\u0640]');dn=re.compile(r'\[\[.*?\]\]')
out=[]
for u in range(a,b+1):
    g=glob.glob(K+f'tools/medreseler/kaynak/meani-unite/{u}.txt') or glob.glob(K+f'tools/medreseler/kaynak/meani-unite/{u:02d}.txt') or glob.glob(K+f'tools/medreseler/kaynak/meani-unite/{u:03d}.txt')
    L=open(g[0]).read().split('\n');P=D[u-1][1];i=0;s=[f'### {u}']
    for l in L:
        l=dn.sub('',l)
        if not l or l.startswith('N '):continue
        if m==1:
            if l.startswith('p: '):
                s.append(f'{i+1}A '+H.sub('',P[i]) if i<len(P) else 'YOK');i+=1
            elif l.startswith('t:'):s.append('T '+l[3:])
        else:
            if l.startswith(('p: ',)):continue
            s.append(re.sub(r'^## .*\| ?','## ',l))
    out.append('\n'.join(s))
n=1;buf=''
for o in out:
    if buf and len((buf+o).encode())>lim:open(f'/tmp/o{m}/{n}.txt','w').write(buf);n+=1;buf=''
    buf+=o+'\n'
open(f'/tmp/o{m}/{n}.txt','w').write(buf);print(n,'parça')
