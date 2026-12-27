"""Özel ad ve terim yazımını bütün ünitelerde birler (Kudûrî'deki yazımla). Kullanım: ihtiyar-yazim.py [cüz]"""
import re,glob,sys
C=sys.argv[1] if len(sys.argv)>1 else '*'
D=[(r'Mesud\b','Mes‘ûd'),(r'Abbâs\b','Abbas'),(r'\bnafile','nâfile'),(r'\bNafile','Nâfile'),(r'\beda\b','edâ'),(r'\beda(?=[sy]ı|sın|ya|ya|nın|dır)','edâ'),
(r'kāmet','kamet'),(r'mescidler','mescitler'),(r'\blugat','lügat'),(r'İbrahim','İbrâhim'),(r'\bsa‘(?!y)','sâ‘'),(r'\bKâ‘b\b','Ka‘b'),(r'\bzeval\b','zevâl'),(r'\bzevali','zevâli'),(r'\bzevalden','zevâlden')]
n=0
for f in sorted(glob.glob(f'/home/user/el-mihrab/tools/medreseler/kaynak/ihtiyar-unite/{C}/*.txt')):
    s=t=open(f).read()
    for a,b in D:s,k=re.subn(a,b,s);n+=k
    if s!=t:open(f,'w').write(s)
print('yazım',n)
