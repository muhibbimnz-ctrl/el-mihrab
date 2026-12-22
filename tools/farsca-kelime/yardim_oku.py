import json,sys
d=json.load(open('/home/claude/el-mihrab/data/farsca-kelime/%s.json'%sys.argv[1]))
for k in d['kelimeler']:print(k['ok'],'|',k['ornekOk'],'|',' / '.join(x[2] for x in k['kalip']+k.get('gunluk',[])))
for x in d['diyaloglar']:
  for s in x['satirlar']:print('-',s[3])
