"""Öbekleri harekesiz döker: ihtiyar-ob.py <cüz> <ilk> <son>"""
import re,sys
c,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
for l in open(f'/home/claude/el-mihrab/tools/medreseler/kaynak/ihtiyar-metin/{c}.obek'):
    if l[0]=='#':
        if l[:2]=='# ':s=l.strip()
        continue
    n,p,q,x=l.rstrip('\n').split('\t')
    if a<=int(n)<=b:print(n,f'[{p}]',re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',x).replace('عليه الصلاة والسلام','ﷺ').replace('رضي الله عنه',''))
