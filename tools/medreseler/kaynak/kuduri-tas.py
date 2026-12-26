import json,sys,re
d=json.load(open('/home/claude/kay/tas.json'))
for p in range(int(sys.argv[1]),int(sys.argv[2])+1):print(f'[[{p}]]',re.sub(r'\s+',' ',d.get(str(p-15),'YOK')))
