# DEVAM-FETHBAB.md'deki ünite tablosunu derlenmiş veriden tamamlar. durum.py [1|2 ilk son tarih]: okuma işaretler (1-034 1-044 27.12 gibi)
import json,glob,re,sys,os
R='/home/claude/el-mihrab/';p=R+'tools/medreseler/serh/DEVAM-FETHBAB.md';s=open(p,encoding='utf8').read()
ad=[os.path.basename(f)[:-4] for f in sorted(glob.glob(R+'tools/medreseler/kaynak/fethbab/unite/*.txt'))]
S={m[1]:m[0] for m in re.finditer(r'^\| (\d-\d{3}) \|.*$',s,re.M)};Y=[]
for i,a in enumerate(ad):
    z=json.load(open(R+f'data/medreseler/serh/fethbab/{i}.json',encoding='utf8'))
    h=[x.strip() for x in S[a].split('|')] if a in S else ['',a,z['t'],z['sf'],'evet','yapılmadı','yapılmadı','']
    if len(sys.argv)>1 and sys.argv[2]<=a<=sys.argv[3]:h[4+int(sys.argv[1])]=f'yapıldı ({sys.argv[4]})'
    Y.append(' | '.join(h).strip())
b=s.index('| 1-001 |');e=s.index('\n\n',b);s=s[:b]+'\n'.join(Y)+s[e:];open(p,'w',encoding='utf8').write(s)
print(len(Y),'ünite; 1. okuma',sum('yapıldı' in y.split('|')[5] for y in Y),'2. okuma',sum('yapıldı' in y.split('|')[6] for y in Y))
