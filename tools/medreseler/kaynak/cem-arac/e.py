"""stdin: N@@öbeğin tercümesinden bir parça@@eklenecek satır → o tercüme satırının hemen altına ekler"""
import sys
for l in sys.stdin.read().strip().split('\n'):
    n,a,b=l.split('@@');p=f'/home/user/el-mihrab/tools/medreseler/kaynak/cem-unite/{int(n):02d}.txt';L=open(p,encoding='utf8').read().split('\n')
    i=[k for k,x in enumerate(L) if a in x]
    if len(i)!=1:print('YER',len(i),n,a);continue
    L.insert(i[0]+1,b);open(p,'w',encoding='utf8').write('\n'.join(L))
