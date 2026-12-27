"""Bir ünite kümesinin okuma dosyası: ihtiyar-paket.py <cilt> <ilk öbek> <son öbek> ['tar 1/7 1/14' 'hid 1/15 1/16' 'red 1/95 1/96' …]
Öbekler (harekesiz), harfler, nüsha farkları; sonra istenen kaynak sayfaları. Metindeki dipnotlar (٢) atılır."""
import re,sys,os
KAY=os.environ.get('KAY','/home/claude/kay');K='tools/medreseler/kaynak/ihtiyar-metin/'
hs=lambda t:re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t)
SAD=[(r'صلى الله عليه (وعلى آله )?وسلم|عليه الصلاة والسلام|عليه السلام|صلى الله تعالى عليه وسلم','ﷺ'),(r' ?-? ?(رضي|رضى) الله (تعالى )?عنه(ما|م|ا)?( أجمعين)? ?-?',''),(r' ?-? ?رحمه(ما|م)? الله( تعالى)? ?-?','')]
def sade(x):
    for a,b in SAD:x=re.sub(a,b,x)
    return re.sub(r'[ \t]+',' ',x)
def oku(k,a,b):
    p1,p2=[tuple(map(int,x.split('/'))) if '/' in x else (1,int(x)) for x in (a,b)]
    t=open(f'{KAY}/{k}.txt',encoding='utf8').read().split('#META#Header#End#')[-1]
    t=re.sub(r'ms\d+ ?','',re.sub(r'\n~~',' ',t));q=re.split(r'PageV(\d+)P(\d+)',t)
    for i in range(0,len(q)-1,3):
        c=(int(q[i+1]),int(q[i+2]))
        if p1<=c<=p2:
            x=hs(q[i])
            if k=='tar':x=re.split(r'\n# ?ـ+|\n# ?\(١\)[^\n]',x)[0]
            if k in('red','teb','lub'):x=re.split(r'matn-hr">\s*</span>',x)[-1]
            x=re.sub(r'<[^>]+>|### \|+|\(?\([٠-٩]+\)\)?|^# ?','',x,flags=re.M)
            yield c,sade(re.sub(r'\s*\n\s*','\n' if k=='tar' else ' ',x).strip())
if __name__=='__main__':
    if sys.argv[1]!='-':
        c,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);S=set();bas=None
        for l in open(K+c+'.obek',encoding='utf8'):
            if l[0]=='#':bas=l if l[:2]=='# ' else None;continue
            n,p,q,x=l.rstrip('\n').split('\t')
            if a<=int(n)<=b:
                if bas:print(hs(bas.strip()));bas=None
                print(f'{n} [{p}]' if p!=getattr(sys,'son',None) else n,sade(hs(x)));sys.son=p;S|={p,q}
            bas=None
        F=[l.strip() for l in open(f'{KAY}/nusha-{c}.txt') if l.split(' ')[0] in S];print('— NÜSHA:');print('\n'.join(l[:220] for l in F))
        del sys.argv[1:4]
    else:del sys.argv[1]
    for r in sys.argv[1:]:
        k,s,e,*g=r.split(' ',3);e=e or s;print('=====',k)
        for c,x in oku(k,s,e):
            if g:   # yalnız aranan sözün çevresi
                m=re.search(g[0],re.sub('[أإآ]','ا',x).replace('ى','ي').replace('ة','ه'))
                if m:print(f'[{c[0]}/{c[1]}] …{x[max(0,m.start()-250):m.end()+700]}…')
            else:print(f'[{c[0]}/{c[1]}]',x)
