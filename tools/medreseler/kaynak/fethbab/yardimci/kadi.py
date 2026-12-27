# "kadının" iki okunuşlu yerlerde (kadı/kadın) kadı mânâsındaysa açık biçime çevirir: kadi.py cilt [atlanacak ünite,…]
import re,glob,sys
at=set((sys.argv[2] if len(sys.argv)>2 else '').split(','))
for p in sorted(glob.glob(f'unite/{sys.argv[1]}-*.txt')):
    if p[6:11] in at:continue
    s=open(p,encoding='utf8').read();o=s
    s=re.sub(r'\bkadının (hükm|emr|izn|kapıs)',r'kadı \1',s)
    s=s.replace('kadının önünde','kadı önünde').replace('kadının huzurunda','kadı huzurunda')
    if s!=o:open(p,'w',encoding='utf8').write(s);print(p)
