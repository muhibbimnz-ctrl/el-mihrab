import json,sys,re
# say.py kod n sayfa[,sayfa] : sayfa metinleri
k,n=sys.argv[1],int(sys.argv[2]);S=sys.argv[3].split(',')
for l in open(f'/home/claude/kay/{k}.jsonl'):
    r=json.loads(l)
    if str(r['s']) in S:
        h=re.sub('&#x27;|&quot;|&lt;|&gt;','',r['h']);i=h.find('النبراس');h=h[:60]+h[max(i,0):] if k=='nib' else h
        print('#####',r['s'],re.sub(r'\s+',' ',h)[:n])
