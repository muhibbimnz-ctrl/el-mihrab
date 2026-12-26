"""Kaynak sayfalarını okur: python3 oku.py lub 1/8 1/12  (metin kutuları ayıklanır)"""
import re,sys
k=sys.argv[1];p1,p2=[tuple(map(int,x.split('/'))) for x in sys.argv[2:4]]
t=open(f'/home/claude/kay/{k}.txt',encoding='utf8').read().split('#META#Header#End#')[-1]
t=re.sub(r'ms\d+ ?','',re.sub(r'\n~~',' ',t))
q=re.split(r'PageV(\d+)P(\d+)',t)
for i in range(0,len(q)-1,3):
    c=(int(q[i+1]),int(q[i+2]))
    if p1<=c<=p2:
        x=q[i]
        x=re.sub(r'<span class="matn">.*?matn-hr">.</span>','',x,flags=re.S)
        x=re.sub(r'^.*?matn-hr">.</span>','',x,flags=re.S)
        x=re.sub(r'\n# ','\n',x)
        print(f'[{c[0]}/{c[1]}]',x.strip())
