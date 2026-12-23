import re,json
def tam(m):
    s,a,w=m.group(1),int(m.group(2)),m.group(3)
    d=json.load(open(f'/home/user/el-mihrab/data/q/quran-simple/{s}.json'))
    t=[x for x in d['a'] if x['n']==a][0]['t']
    if a==1 and s not in('1','9'): t=' '.join(t.split()[4:])
    if w:
        x,y=map(int,w[1:].split('-')); t=' '.join(t.split()[x-1:y])
    return '﴿'+t+'﴾'
def ac(t): return re.sub(r'﴿(\d+):(\d+)(#\d+-\d+)?﴾',tam,t)
if __name__=='__main__':
    import sys
    for a in sys.argv[1:]:
        t=ac('﴿'+a+'﴾'); print(a,' '.join(f'{i+1}{w}' for i,w in enumerate(t.split())))
