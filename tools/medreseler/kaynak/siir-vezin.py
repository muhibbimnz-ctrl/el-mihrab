"""Harekeli beyitlerin veznini denetler: python3 tools/medreseler/kaynak/siir-vezin.py <ünite no…|hepsi>. `{mısra ~ mısra}` bulur, uyan bahri yazar; uymayanı gösterir."""
import re,sys,glob
H='\u064b-\u0652\u0670'
def takti(m,son=True):
    m=m.replace("\u0640","");m=re.sub(f'[^\u0621-\u064a\u0671{H} ]','',m);m=re.sub(r'\bابْن','ٱبْن',m)
    m=m.replace('\u064b\u0651','\u0651\u064b')
    for a,b in(('ىً','ً'),('ًى','ً'),('ًا','ً'),('اً','ً'),('آ','ءَا'),('ٰ','ا')):m=m.replace(a,b)
    m=re.sub(r'\bهَذ','هَاذ',m);m=re.sub(r'ذَلِك','ذَالِك',m);m=re.sub(r'\bلَكِن','لَاكِن',m);m=re.sub(r'(?<=ل)ل(?=[هَ]?ّ?َ?هِ|ّ?َ?هُ)','ل',m)
    m=re.sub(r'(ل[\u0651\u064e]{2})(ه[\u064f\u0650\u064e])(?= |$)',lambda x:x[1]+'ا'+x[2] if re.search(r'(ا|^| |[وفبت][\u064e\u0650])ل?'+x[1][0]+'$','ا'+x[1][0]) and '\u0651' in x[1] and re.search(r'(^| )[وفبتأ]?[\u064e\u0650]?(ا|ل)[^ ]*$',m[:x.start()]+'') else x[0],m)
    O='';W=m.split()
    for i,w in enumerate(W):
        w=re.sub('و(ْ?)ا$',r'و\1',w) ;L=re.findall(f'([\u0621-\u064a\u0671])([{H}]*)',w)
        for n,(c,h) in enumerate(L):
            ts='\u0651' in h;vow=[x for x in h if x in '\u064b\u064c\u064d\u064e\u064f\u0650'];tn=any(x in h for x in '\u064b\u064c\u064d')
            nx=L[n+1] if n+1<len(L) else None
            if c in 'اٱ' and not h:
                if n==0 or (n==2 and L[0][0] in 'وف' and L[1][0] in 'بك' and nx and nx[0]=='ل' and not '\u064e' in nx[1]) or (n==1 and re.fullmatch('[وفبكل]',L[0][0]) and nx and (nx[0]=='ل' or '\u0652' in nx[1] or '\u0651' in nx[1]) and not(nx[0]!='ل' and '\u0651' in nx[1])):   # vasıl hemzesi
                    if not O:O+='1'
                    elif n==0 and i and re.search('[ً-ٍ]ا?$',W[i-1]):O=O[:-1]+'1'   # tenvinden sonra vasıl: نِ
                    elif O[-1]=='0':O=O[:-1] if n==0 and not (i and re.search('[\u0652]$|[\u064b-\u064d]ى?$',W[i-1])) else O
                    continue
                O+='0';continue
            if c=='ل' and not h and nx and '\u0651' in nx[1]:continue
            if c=='ى' and not vow:
                if O and not(n and any(x in L[n-1][1] for x in '\u064b\u064d\u064c')):O+='0'
                continue
            if ts:O+='0'
            if vow:O+='1'+('0' if tn else '')
            elif '\u0652' in h or not ts:O+='0'
        if re.search('ُمُ$|ِمُ$',w) and i+1<len(W) and not re.match('[اٱ]',W[i+1]):O+='?'   # كُمُو
        if w and re.search('هُ$|هِ$',w) and i+1<len(W) and len(L)>1 and L[-2][1] and not re.match('[اٱ]',W[i+1]):O+='?'   # sâkinden sonra da uzatılabilir: مِنْهُو
    if son and O and O[-1]=='1':O+='0'
    return re.sub('0+','0',O) if 0 else O
F='(?:11010|1101)';M='(?:1101010|110110|110101)';MT='(?:1110110|1010110|110110)';MF='(?:1101110|1101010|110110)';FT='(?:1011010|111010|101101)';MS='(?:1010110|110110|101110|11110)';FA='(?:10110|1110)'
BH={'tavîl':f'(?:{F}|1010|101){M}{F}(?:1101010|110110|11010)','kâmil':f'{MT}{MT}?(?:{MT}|111010|101010|1110|1010|10110110|111011010|101011010)?','vâfir':f'(?:{MF}|101110|101010){MF}(?:11010)?','hafîf':f'{FT}{MS}(?:1011010|111010|101010|10110|1110)?','basît':f'{MS}{FA}{MS}(?:10110|1110|1010)|{MS}{FA}(?:{MS}|101010|11010)','recez':f'{MS}{MS}?(?:{MS}|101010|11010)','remel':f'{FT}(?:{FT})?(?:{FT}|10110|1110)','mütekārib':'(?:11010|1101|1010)(?:11010|1101){1,2}(?:11010|110|1101)','münserih':f'{MS}(?:1010101|101101|110101)(?:101110|101010|1010110)','serî‘':f'{MS}{MS}(?:10110|1110|1010|101100)','müctes':f'{MS}(?:1011010|111010|101010)','medîd':f'{FT}{FA}(?:{FT}|10110|1110|1010)','hezec':'(?:1101010|110101|110110)(?:1101010|11010)'}
def uyan(m):
    m=re.sub(r'عَمْر([ٌٍَُِ])و(?= |$)',r'عَمْر\1',m).replace('لَكَالطِّ','لَكَطِّ')   # okunmayan vâv; lâm-ı te'kidden sonra vasıl
    if re.search(r'أَنَا(?= )',m):   # أَنَا kısa da okunur
        s,o=uyan(re.sub(r'أَنَا(?= )','أَنَ',m,count=1))
        if s:return s,o
    o=takti(m);s=set()
    for k in range(2**min(o.count('?'),6)):
        t=o
        for j in range(o.count('?')):t=t.replace('?','0' if k>>j&1 else '',1)
        s|={a for a,r in BH.items() if re.fullmatch(r,t)}
    return s,o
if __name__=='__main__':
    A=sys.argv[1:];fs=sorted(glob.glob('tools/medreseler/kaynak/siir-unite/[0-9]*.txt'))
    for f in fs:
        if 'hepsi' not in A and re.search(r'(\d+)\.txt',f)[1].lstrip('0') not in A:continue
        for l in open(f,encoding='utf8'):
            if l[:2]!='p:':continue
            for b in re.findall(r'\{([^{}]*~[^{}]*)\}',l):
                if 'وَرَقٌ جَفَّ ~ فَأَلْوَتْ' in b or b.startswith('كَأَنَّ نُجُومَهُ ~'):continue   # mısra şeddeli harfin ortasında biter: جَفْـ ~ ـفَ (hafîf)
                x=[uyan(q) for q in b.split('~')];k=set.intersection(*[q[0] for q in x])
                if not k and 'ـ ~' in b and any(re.fullmatch('(?:'+r+')(?:'+r+')',takti(b.replace('ـ ~ ـ',''))) for r in BH.values()):continue   # mısra kelimenin ortasında biter
                if not k and len(y:=b.split('~'))==2:   # mısra şeddeli harfin ortasında biter: الْهَمْـ ~ ـمِ
                    u,v=(q.strip() for q in y)
                    if z:=re.fullmatch(r'ـ?([ء-ي])(ّ[َ-ِ]|[َ-ِ]ّ)(.*)',v):u,v=u.rstrip('ـ')+z[1]+'ْ',z[1]+z[2].replace('ّ','')+z[3]
                    elif z:=re.fullmatch(r'(.*[ء-ي])(ّ[َ-ِ]|[َ-ِ]ّ)',u):u,v=z[1]+'ْ',z[1][-1]+z[2].replace('ّ','')+' '+v
                    k=uyan(u)[0]&uyan(v)[0]
                if not k:print('UYMUYOR',f[-6:-4],[(q.strip(),sorted(y[0]),y[1]) for q,y in zip(b.split('~'),x)])
                elif '-v' in A:print(f[-6:-4],sorted(k),b[:50])
