"""Dipnotların yerinden okunması için liste: her kaynak sayfasında, iki kitabın oradan ne aldığı ve sayfadaki söz (çevresiyle)."""
import sys,re,glob,collections;sys.path.insert(0,'tools/medreseler/kaynak')
import importlib.util
s=importlib.util.spec_from_file_location('a','tools/medreseler/kaynak/envar-ara.py');a=importlib.util.module_from_spec(s);s.loader.exec_module(a)
D=collections.OrderedDict()
for k in('envar','menar'):
    for f in sorted(glob.glob(f'tools/medreseler/kaynak/{k}-unite/[0-9]*.txt')):
        u=f[-7:-4].strip('/')
        for m in re.finditer(r'\[\[(\w+) ([^|\]]+)\|([^|\]]*)\|([^\]]*)\]\]',open(f,encoding='utf8').read()):
            D.setdefault((m[1],m[2].strip()),[]).append((k[0]+u,m[3],m[4]))
def an(x):
    k,p=x;c,q=p.split('/') if '/' in p else ('1',p);return k,int(c),int(re.match(r'\d+',q)[0])
o=[]
for x in sorted(D,key=an):
    k,c,p=an(x);t=a.yukle(k).get((c,p)) or '';o.append(f'## {x[0]} {x[1]}');w=[]
    for n,(u,ne,ib) in enumerate(D[x]):
        i=t.find(a.nz(ib));o.append(f'{u} {ne}')
        if i<0:o.append(f'   YOK {ib}');continue
        w.append([max(0,i-60),i+len(a.nz(ib))+90])
    w.sort();b=[]
    for i,j in w:
        if b and i<=b[-1][1]+15:b[-1][1]=max(j,b[-1][1])
        else:b.append([i,j])
    o.append('> '+' … '.join(t[i:j] for i,j in b))
n=1;t=''
for l in '\n'.join(o).split('\n## '):
    if len((t+l).encode())>47000:open(f'{sys.argv[1]}/{n:02d}.txt','w',encoding='utf8').write(t);n+=1;t=''
    t+='## '*(not l.startswith('## '))+l+'\n'
open(f'{sys.argv[1]}/{n:02d}.txt','w',encoding='utf8').write(t)
