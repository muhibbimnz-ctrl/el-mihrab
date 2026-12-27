# birinci okuma: Arapça ve tercüme yan yana; python3 oku.py <ünite sırası> [tr]
import json,sys,re
for n in sys.argv[1].split(','):
    z=json.load(open(f'/home/claude/el-mihrab/data/medreseler/serh/fethbab/{n}.json',encoding='utf8'));tr=len(sys.argv)>2
    print('=====',n,z['t'])
    for a,b in z.get('mk',[]):print(a,b)
    for o in z['o']:
        if o.get('h'):print('H',*([o['h'][1]] if tr else o['h']))
        if o.get('m'):
            if not tr:print('M',o['m'])
            print('MT',o['mt'])
        for j,c in enumerate(o['c']):
            if not tr:print('A',re.sub('[\u064b-\u065f\u0670]','',' '.join(x[1] for x in c)))
            v=o['t'][j] if j<len(o['t']) else '???';print('T',v)
        for x in o['k']:print('K',x)
    if tr:
        for x in z['oz']:print('Ö',x)
        for a,b in z['al']:print('S',a,'→',b)
