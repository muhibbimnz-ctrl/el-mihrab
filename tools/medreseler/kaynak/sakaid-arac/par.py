import re
t=open('/root/n/sk/ham3.txt').read()
o=None;n=0
s=lambda a,b:re.sub(r'\s+',' ',t[max(0,a):b])
for i,c in enumerate(t):
    if c=='(':
        if o is not None:n+=1;print('KAPANMAMIŞ',s(o-30,o+260),'\n')
        o=i
    elif c==')':
        if o is None:n+=1;print('FAZLA )',s(i-220,i+40),'\n')
        o=None
print(n)
