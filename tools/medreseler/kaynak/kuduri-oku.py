import re,sys
k=sys.argv[1];p1,p2=[tuple(map(int,x.split('/'))) for x in sys.argv[2:4]]
t=open(f'/home/claude/kay/{k}.txt',encoding='utf8').read().split('#META#Header#End#')[-1]
t=re.sub(r'ms\d+ ?','',re.sub(r'\n~~',' ',t));q=re.split(r'PageV(\d+)P(\d+)',t)
for i in range(0,len(q)-1,3):
    c=(int(q[i+1]),int(q[i+2]))
    if p1<=c<=p2:
        x=q[i];y=x.rfind('matn-hr"> </span>');x=x[y+17:] if y>=0 else x
        print(f'[{c[0]}/{c[1]}]',re.sub(r'\n# ','\n',x).strip())
