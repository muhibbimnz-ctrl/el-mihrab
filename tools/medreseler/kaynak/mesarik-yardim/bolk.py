import sys
n=1;b=0;o=open('/tmp/g.1','w')
for l in sys.stdin:
    k=len(l.encode())
    if b+k>29000:n+=1;b=0;o=open(f'/tmp/g.{n}','w')
    b+=k;o.write(l)
print(n)
