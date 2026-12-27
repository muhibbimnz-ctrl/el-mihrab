"""stdin: '=== N' ile ayrılmış üniteler → cem-unite/NN.txt"""
import sys,re
t=sys.stdin.read()
for x in re.split(r'(?m)^=== ',t)[1:]:
    n,b=x.split('\n',1);n=int(n);open(f'/home/user/el-mihrab/tools/medreseler/kaynak/cem-unite/{n:02d}.txt','w',encoding='utf8').write(b.strip()+'\n')
