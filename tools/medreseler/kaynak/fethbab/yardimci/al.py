import json,glob,sys
n=0
for f in glob.glob('/tmp/claude-tool-results/*/*.txt'):
    try:d=json.load(open(f,encoding='utf8'))
    except Exception:continue
    for s in d.get('sources',[]):
        if s["book_id"]==1141 and s["text"] and s.get("field")!="footnotes":
            json.dump(s,open(f"/home/claude/kay/sm/{s['page_id']:04d}.json",'w',encoding='utf8'),ensure_ascii=False);n+=1
print(n)
