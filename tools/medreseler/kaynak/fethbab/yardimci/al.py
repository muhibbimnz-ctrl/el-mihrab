# Şâmile 1141 çıktılarını $KAY/sm'ye alır: oturum dökümündeki (jsonl) ve ayrı dosyaya yazılmış araç sonuçlarını tarar
import json,glob,os
K=os.environ.get('KAY','/home/claude/kay');P=os.path.expanduser('~/.claude/projects/');n=0
os.makedirs(K+'/smd',exist_ok=True)
def bak(x):
    global n
    if isinstance(x,str):
        if '"book_id":1141' in x.replace(' ','')[:4000]:
            try:bak(json.loads(x[x.index('{'):]))
            except ValueError:pass
    elif isinstance(x,list):
        for y in x:bak(y)
    elif isinstance(x,dict):
        if x.get('book_id')==1141 and x.get('text'):
            d='smd' if x.get('field')=='footnotes' else 'sm';f=f"{K}/{d}/{x['page_id']:04d}.json"
            if not os.path.exists(f):json.dump(x,open(f,'w',encoding='utf8'),ensure_ascii=False);n+=1
            return
        for y in x.values():bak(y)
for f in glob.glob(P+'**/*.jsonl',recursive=True)+glob.glob('/tmp/claude-tool-results/*/*.txt')+glob.glob(P+'**/tool-results/*.txt',recursive=True):
    if f.endswith('.jsonl'):
        for l in open(f,encoding='utf8'):
            if '1141' in l:
                try:bak(json.loads(l))
                except ValueError:pass
    else:bak(open(f,encoding='utf8',errors='ignore').read())
print('yeni sayfa',n)
