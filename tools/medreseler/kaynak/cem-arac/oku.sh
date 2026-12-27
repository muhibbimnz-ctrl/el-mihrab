# oku.sh ilk son : /home/claude/y/N.txt
cd /home/user/el-mihrab; export KAY=/home/claude/kay; mkdir -p /home/claude/y; rm -f /home/claude/y/*
python3 tools/medreseler/kaynak/cem-yaz.py $(seq $1 $2) $3 $4 $5 $6 > /home/claude/y.txt
python3 - <<'P'
import re
t=open('/home/claude/y.txt').read();P=re.split(r'(?m)^(?=═══ )',t)[1:];n=1;b=''
def yz(n,b):open(f'/home/claude/y/{n}.txt','w').write(b)
for p in P:
    p=p.replace(' … ','…')
    if b and len((b+p).encode())>62000:yz(n,b);n+=1;b=''
    b+=p
yz(n,b);print(n,'dosya')
P
wc -c /home/claude/y/*
