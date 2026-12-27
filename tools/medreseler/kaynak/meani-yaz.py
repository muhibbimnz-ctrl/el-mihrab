import re,sys
t=open('/tmp/des-oku.txt').read();P=dict(re.findall(r'\[\[(\d+/\d+)\]\] ([^\n]*)',t))
c=sys.argv[1];n=1
for r in sys.argv[2:]:
    a,b=map(int,r.split('-'));s='\n'.join(f'[{p}] '+re.sub(r' ms\d+','',P[f'{c}/{p}']) for p in range(a,b+1) if f'{c}/{p}' in P);open(f'/tmp/d{n}.txt','w').write(s);print(n,len(s.encode()));n+=1
