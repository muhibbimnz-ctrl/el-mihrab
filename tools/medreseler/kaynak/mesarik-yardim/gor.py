# python3 gor.py ÜNİTE [ÜNİTE…] [-c azami]: üniteyi ve şerhini okumak için basar (depo kökünden)
import json,re,sys
K='/home/user/mesarik-kaynak/js/';P='tools/medreseler/kaynak/mesarik';a=sys.argv[1:];mx=170
if '-c' in a:mx=int(a[a.index('-c')+1]);a=a[:a.index('-c')]
U=set(map(int,a));S={};n=0
G=re.compile('zammesi|fethası|fethasıyla|kesresi|sükûn|bâbından|mâzi fiil|muzâri|mansub|merfû|atfedil|haberi|fâili|mef‘ûl|zamiri|sıfatıdır|bedeldir|nasb|cemidir|noktalı|noktasız|sîgası|Farsça|en iyi bil|Zikrettiği burada|devamı vardır')
for c in range(1,6):
    d=json.load(open(f'{K}c{c}.json'));FN=d['fn']
    for x in d['r']:
        if x[1]=='Fihristler':break
        if x[0]=='TBL' and x[1][0][0]=='HadisArapca':n+=1;S[n]=[];w=0;continue
        if n and x[0]!='TBL' and n in S:
            t=re.sub(r'\[\[(\d+)\]\]','',x[1]);t=re.sub('[\u200e\u200f]','',t);t=' '.join(c for c in re.split(r'(?<=[.?!”])\s+(?=[A-ZÇĞİÖŞÜÂÎ“«(\u0621-\u064a])',t) if not G.search(c));t=re.sub(r'([«﴿])([^»﴾]*)([»﴾])',lambda m:m[0] if len(m[2])<40 else m[1]+'~'+m[3],t)
            if w<mx and t.strip():
                q=t.split();S[n].append(' '.join(q[:max(mx-w,0)+25])+(' …' if len(q)>mx-w+25 else ''))
            w+=len(t.split())
BAK={l.split('|')[0].strip():l for l in open(P+'-numara-bak.txt')}
EL={l.split('|')[0].strip() for l in open(P+'-numara-elle.txt') if l[0] in '-0123456789'}
TX={k:{(x[0][-1] if isinstance(x[0],list) else x[0]):x[1] for x in json.load(open(f'data/hadis/ara/{k}.json'))} for k in('bukhari','muslim')}
BOL={l.split(' | ')[0] for l in open(P+'-bol.txt')}
u=0;k=None
def son():
    if k:
        for t in S.get(int(k.rstrip('+')),[]) if not k.endswith('+') else []:print(' ·',t)
for l in open(P+'.txt'):
    if l.startswith('# ') and re.match(r'# \d+\.',l):
        if u in U:son()
        k=None;u=int(l.split()[1][:-1])
        if u in U:print('\n######',l.strip()[2:])
        continue
    if u not in U:continue
    if l[0]=='@':
        son();p=[x.strip() for x in l[1:].split('|')];k=p[1]
        print(f'\n@{p[0]} k{k} {p[2]} {p[3]} ({p[4]}) B:{p[7]} M:{p[8]}'+(' [BÖL]' if k in BOL else ''))
        if k in BAK and k not in EL:
            for kb,v in(('bukhari',p[7]),('muslim',p[8])):
                m=re.match(r'(\d+)',v)
                if m and int(m[1]):print('   ?',kb[0],m[1],' '.join(TX[kb].get(int(m[1]),'').split()[-38:]))
                elif v!='-':print('   ?',kb[0],'yok')
    elif l[:2] in('A ','T '):print(re.sub(r'^T .{3,60}?radıyallahu an\w+’d[ae]n: ','T ',l.rstrip()) if l[0]=='T' else l.rstrip())
son()
