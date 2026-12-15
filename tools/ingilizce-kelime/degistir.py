"""Bir ünitenin diyalog, hikâye ve bilgi metnini değiştirir; kelime kartları ve kelime alıştırmaları (#K #Q #B #E #R) kalır.
Kullanım: python3 degistir.py NN "Yeni ad" yeni.txt   (yeni.txt: #D #D #H #I bölümleri)"""
import sys,re,os
n,ad,yeni=sys.argv[1:];f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'kaynak',n+'.txt')
B=re.split(r'(?m)^(?=#)',open(f).read());Y=re.split(r'(?m)^(?=#)',open(yeni).read().strip()+'\n')
al=lambda L,h:[x for x in L if x[:2] in ['#'+c for c in h]]
u=B[0].strip().split('|') if B[0].startswith('#U') else al(B,'U')[0].strip().split('|');u[1]=ad
assert [x[1] for x in Y if x.strip()]==list('DDHI')
open(f,'w').write('|'.join(u)+'\n'+''.join(al(B,'KQB')+al(Y,'D')+al(B,'E')+al(Y,'HI')+al(B,'R')))
