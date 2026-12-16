"""kullanım: ek.py 'kelime=okunuş;…' → sozluk_ek.json"""
import json,sys
p='/home/claude/el-mihrab/tools/farsca-kelime/sozluk_ek.json';d=json.load(open(p))
for x in sys.argv[1].replace('~','‌').split(';'):
    if '=' in x: a,b=x.split('=');d[a.strip()]=b.strip()
json.dump(d,open(p,'w'),ensure_ascii=False,indent=0)
