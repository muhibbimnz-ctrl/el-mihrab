import json,glob,re
P={}
for f in glob.glob('/tmp/claude-tool-results/*/*.txt'):
    try:d=json.load(open(f))
    except Exception:continue
    S=d.get('sources') or d.get('evidence',{}).get('sources') or []
    for s in S:
        if s['book_id']==985:P[s['page_id']]=s['text']
O={}
try:O=json.load(open('/home/claude/kay/tas.json'))
except Exception:pass
O.update({str(k):v for k,v in P.items()})
json.dump(O,open('/home/claude/kay/tas.json','w'),ensure_ascii=False)
with open('/home/claude/kay/tas.txt','w') as w:
    w.write('#META#Header#End#\n')
    for k in sorted(O,key=int):w.write(O[k]+f'\nPageV01P{int(k)+15:03d}\n')
import os
if os.path.exists('/home/claude/kay/tas.ara.pkl'):os.remove('/home/claude/kay/tas.ara.pkl')
print(len(O),'sayfa')
