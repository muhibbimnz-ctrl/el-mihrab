import json,re,sys,difflib
def n(s):
    s=re.sub('[\u0610-\u061a\u064b-\u0670\u06d6-\u06ed\u0640]','',s); s=re.sub('[أإآٱ]','ا',s).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي')
    return re.sub(r'[^\u0621-\u064A\s]',' ',s).split()
def pencere(p,T,ad):
    # p kelimeleri T içinde sırayla: en iyi başlangıç, sonra eksikler
    sm=difflib.SequenceMatcher(None,T,p,autojunk=False); return sm
def eksik(p,T,bas=0,acik=60):
    """açgözlü değil: DP ile p'nin T[bas:] içinde sıralı eşleşmesi; bulunamayan kelimeler"""
    sm=difflib.SequenceMatcher(None,p,T[bas:],autojunk=False); 
    return sm
if __name__=='__main__':
    K=json.load(open(sys.argv[1],encoding='utf8'))['bolumler']; bas=[int(x) for x in sys.argv[2].split('-')]
    A=n(open('azh2.txt',encoding='utf8').read()); Z=n(open('zade2.txt',encoding='utf8').read())
    for b in range(bas[0],bas[1]+1):
        for i,p in enumerate(K[b]['p']):
            w=n(p); out=[]
            for ad,T in (('AZH',A),('ZADE',Z)):
                # başlangıç: 3'lü eşleşme yoğunluğu en yüksek pencere
                tri={}
                for j in range(len(w)-1): tri.setdefault((w[j],w[j+1]),[]).append(j)
                h=[j for j in range(len(T)-1) if (T[j],T[j+1]) in tri]
                W=max(80,len(w)*(5 if ad=='AZH' else 14)); best=(0,0); r=0
                for l in range(len(h)):
                    while r<len(h) and h[r]<h[l]+W: r+=1
                    u=len({(T[x],T[x+1]) for x in h[l:r]})
                    if u>best[0]: best=(u,h[l])
                S=T[max(0,best[1]-15):best[1]+W+40]
                # LCS
                m,k=len(w),len(S); L=[[0]*(k+1) for _ in range(m+1)]
                for x in range(m-1,-1,-1):
                    for y in range(k-1,-1,-1):
                        L[x][y]=L[x+1][y+1]+1 if w[x]==S[y] else max(L[x+1][y],L[x][y+1])
                x=y=0; miss=[]
                while x<m:
                    if y<k and w[x]==S[y] : x+=1;y+=1
                    elif y<k and L[x][y+1]>=L[x+1][y]: y+=1
                    else: miss.append(x); x+=1
                g=[]
                for x in miss:
                    if g and x==g[-1][-1]+1: g[-1].append(x)
                    else: g.append([x])
                out.append(f'  {ad} yok({len(miss)}/{m}): '+' | '.join(' '.join(w[x] for x in G) for G in g))
            print(f'{b}.{i}',*out,sep='\n')
