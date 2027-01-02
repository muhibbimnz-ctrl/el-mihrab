import re,sys
B='/home/user/el-mihrab/data/medreseler/serh/'
D={k:open(B+k+'.json',encoding='utf8').read() for k in('tahavi','isarat','tuhfemurid','cem')}
for q in sys.argv[1:]:print(q,{k:len(re.findall(q,v)) for k,v in D.items()})
