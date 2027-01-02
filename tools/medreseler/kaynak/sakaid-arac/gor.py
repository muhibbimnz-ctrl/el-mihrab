# gor.py "harekesiz ibare" n : ham3'te ibareyi bulup oradan n kelime yazar
import sys,re
W=open('/root/n/sk/ham3.txt').read().split()
nz=lambda t:re.sub('[إأآٱ]','ا',re.sub('[^\u0621-\u064a]','',re.sub('[\u064b-\u0652\u0670]','',t)))
B=[nz(w) for w in W];q=[nz(x) for x in sys.argv[1].split()]
for i in range(len(B)):
    if B[i:i+len(q)]==q:print(i,' '.join(W[i:i+int(sys.argv[2])]))
