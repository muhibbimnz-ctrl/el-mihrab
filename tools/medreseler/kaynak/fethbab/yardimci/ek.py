# dipnot (footnotes) çıktılarından yazma farklarını döker: ek.py ilk son (basılı sayfa)
import json,glob,sys,re
D={}
for f in glob.glob('/tmp/claude-tool-results/*/*.txt'):
    try:d=json.load(open(f,encoding='utf8'))
    except Exception:continue
    for s in d.get('sources',[]):
        if s.get('field')=='footnotes' and s['book_id']==1141:D[s['page_id']]=s['text']
for p in sorted(D):
    if int(sys.argv[1])<=p+5<=int(sys.argv[2]):
        for x in re.split(r'(?=\([٠-٩]\)  )',D[p]):
            if re.search('مخطوط|مطبوع|الحاصرتين|سقط',x):print(p+5,x.strip()[:420])
