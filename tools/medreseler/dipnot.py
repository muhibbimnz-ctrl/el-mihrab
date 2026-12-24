"""Dipnotsuz şerh paragrafını bulur. Kullanım (depo kökünden): python3 tools/medreseler/dipnot.py <kitap>
k:, kd:, dk: satırı ya [^n] taşır ya da **İzah:** ile başlar; değilse satır basılır ve çıkış kodu 1 olur."""
import glob,re,sys
n=0
for f in sorted(glob.glob(f'tools/medreseler/serh/{sys.argv[1]}[0-9].txt')):
    for i,l in enumerate(open(f,encoding='utf8'),1):
        m=re.match(r'(k|kd|dk): *(.*)',l)
        if m and '[^' not in l and not m[2].startswith('**İzah:**'):n+=1;print(f'{f}:{i}: {l.strip()[:140]}')
sys.exit(n>0)
