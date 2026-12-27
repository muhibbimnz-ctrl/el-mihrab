"""stdin: satırlar 'N@@eski@@yeni' (N ünite) → değiştirir, tam bir yer ister. N@@-@@satır: sona ekler"""
import sys;s=sys.stdin.read()
for l in s.split('\n'):
    if not l.strip():continue
    n,a,b=l.split('@@');f=f'/home/user/el-mihrab/tools/medreseler/kaynak/cem-unite/{int(n):02d}.txt';t=open(f,encoding='utf8').read();a=a.replace('\\n','\n');b=b.replace('\\n','\n')
    c=t.count(a)
    if c!=1:print('YER',n,c,a[:70]);continue
    open(f,'w',encoding='utf8').write(t.replace(a,b))
