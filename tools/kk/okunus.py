import json,re
import os
HERE=os.path.dirname(os.path.abspath(__file__))
R=os.path.join(HERE,'..','..','data')+'/'
HAR='ً-ْٰۡ۟۠ۢ-ۭٕٓٔۖ-ۜ'
def letters(w):  # base letters with following marks
    L=[]
    for ch in w:
        if re.match('[ء-يٱ]',ch): L.append([ch,''])
        elif L: L[-1][1]+=ch
    return L
LONG={'e':'â','a':'â','i':'î','ı':'î','u':'û','ü':'û'}
def ends_madd(w):
    L=letters(w)
    if not L: return False
    c,m=L[-1]
    if c in 'اىوي' and not re.search('[ًَُِّ-ٍْ]',m): return True
    if 'ٰ' in m and c in 'ى': return True
    return False
def ends_n(w):
    L=letters(w)
    if not L: return None
    c,m=L[-1]
    if re.search('[ًٌٍ]',m): return 'n'
    if c in 'اى' and len(L)>1 and 'ً' in L[-2][1]: return 'n'
    if c=='ن' and not re.search('[َُِّ]',m): return 'n'
    if c=='ل' and not re.search('[َُِّ]',m): return 'l'
    if c=='د' and not re.search('[َُِّ]',m): return 'd'
    if c=='ت' and not re.search('[َُِّ]',m): return 't'
    if c=='ذ' and not re.search('[َُِّ]',m): return 'ẕ'
    return None
def vasl_vowel(w):
    L=letters(w)
    # ٱ + C(sukun) + C(harake)
    if len(L)>=3:
        m=L[2][1]
        if 'ُ' in m: return 'u'
    return 'i'
SK=lambda w: re.sub('[^\u0621-\u064A\u0671]','',w)
def restore(tok,word,isallah,isdet,pre_h,post_h,stop,nxt):
    t=tok; sk=SK(word)
    if pre_h and sk.startswith('ٱ'):
        if isallah and t.startswith('ll'): t='a'+t
        elif isdet:
            if t.startswith('l'): t='el'+t[1:]
            else: t='e'+t
        elif sk.startswith('ٱل'): t='e'+t
        else: t=vasl_vowel(word)+t
    if isdet and sk.startswith('ٱل') and not sk.startswith('ٱلل') or isdet and sk.startswith('ٱلل') and not isallah and not sk.startswith('ٱلَّ') and False:
        pass
    if isdet and t.startswith('e') and len(t)>3:
        if t[1]==t[2] and t[1]!='l' : t='e'+t[1]+'-'+t[2:]
        elif t[1]=='l' and t[2]!='l' and t[2]!='-': t='el-'+t[2:]
    if post_h and ends_madd(word) and t and t[-1] in LONG: t=t[:-1]+LONG[t[-1]]
    if not post_h and not stop and nxt:
        e=ends_n(word)
        if e and t and t[-1]!=e and t[-1] in 'mvyrl' and (nxt[0]==t[-1] or (t[-1]=='m' and nxt[0]=='b')):
            t=t[:-1]+e
    if isallah and t.startswith('allâh'): t='A'+t[1:]
    return t
EMPH='ṣṭḍżḳḫ'
def kolay(t,word=True):
    o=''
    for i,ch in enumerate(t):
        if ch=='i' and i>0 and t[i-1] in EMPH: ch='ı'
        o+=ch
    tr=str.maketrans({'ḥ':'h','ḫ':'h','ṣ':'s','ṭ':'t','ḍ':'d','ż':'z','ẕ':'z','ŝ':'s','ḳ':'k','g':'ğ'})
    o=o.translate(tr)
    o=re.sub(r"(^|[\s-])[`']",r"\1",o)
    return o.replace('`',"'")
def bitis(raw):
    x=raw
    x=re.sub(r'-ll(â|a)h',r'll\1h',x)
    x=re.sub(r'-([^\W\d_aeıioöuüâîû`\'])\1',r'\1 \1',x)
    x=re.sub(r'-l(?=[^l])','l ',x)
    x=x.replace('-','')
    x=kolay(x)
    x=re.sub(r'([.]\s*)(\w)',lambda m:m.group(1)+m.group(2).replace('i','İ').upper(),x)
    return (x[:1].replace('i','İ').upper()+x[1:])
def ilmi(t): return t.replace('`','ʿ').replace("'",'ʾ')
PATCH={(2,181):[('ba`de mâ','ba`demâ')],(4,78):[('eyne mâ','eynemâ')],(4,91):[('küllemâ','külle mâ')],(8,6):[('ba`de mâ','ba`demâ')],(13,37):[('ba`de mâ','ba`demâ')],(23,44):[('küllemâ','külle mâ')],(31,27):[('enne mâ','ennemâ')],(33,61):[('eyne mâ','eynemâ')],(39,46):[('fîmâ','fî mâ')],(63,10):[('mimmâ','mim mâ')],(72,16):[('veel levi','veellevi')]}
def build(s):
    m=json.load(open(R+f'morph/{s}.json')); tl=json.load(open(R+f'q/tr.transliteration/{s}.json'))['a']
    sm=m.get('sm',{}); res=[]; bad=[]
    for ai,ay in enumerate(m['a']):
        raw=tl[ai]['t'].strip()
        for a_,b_ in PATCH.get((s,ai+1),[]): raw=raw.replace(a_,b_)
        raw=re.sub(r'^-','e',raw)
        words=[''.join(x[0] for x in w) for w in ay]
        if len(ay)==1 and 'INL' in ay[0][0][2] or (ay and 'INL' in ay[0][0][2]):
            # initials first word: consume tokens joined by hyphen in first whitespace token
            pass
        # tokenize
        toks=[]
        for sp in re.split(r'\s+',raw):
            stop=sp.endswith('.') ; sp=sp.rstrip('.')
            sub=sp.split('-')
            for j,x in enumerate(sub):
                toks.append({'t':x,'pre':j>0,'post':j<len(sub)-1,'stop':stop and j==len(sub)-1})
        # initials
        groups=[[] for _ in ay]
        ti=0; wi=0
        mp=sm.get(str(ai+1))
        if ay and 'INL' in ay[0][0][2]:
            n=len(re.sub('[^ء-ي]','',words[0]))
            groups[0]=list(range(0,n)); ti=n; wi=1
            if mp: mp=None
        if mp and ti==0:
            if len(mp)!=len(toks):
                if len(toks)!=len(ay): bad.append((s,ai+1,'sm',len(mp),len(toks)))
                mp=None
            else:
                for k,w in enumerate(mp): groups[w].append(k)
        if not mp:
            if len(toks)-ti!=len(ay)-wi: bad.append((s,ai+1,len(ay),len(toks)))
            for w in range(wi,len(ay)):
                if ti<len(toks): groups[w].append(ti); ti+=1
            while ti<len(toks): groups[-1].append(ti); ti+=1
        V=[]
        for w,g in enumerate(groups):
            parts=ay[w]
            isallah=any('ROOT:أله' in p[2] and 'PN' in p[2] for p in parts) and SK(words[w]).startswith('ٱلل')
            isdet=any('DET' in p[2] for p in parts)
            if w==0 and 'INL' in parts[0][2]:
                o=' '.join(toks[k]['t'] for k in g)
            else:
                o=' '.join(restore(toks[k]['t'],words[w],isallah,isdet,toks[k]['pre'],toks[k]['post'],toks[k]['stop'],toks[k+1]['t'] if k+1<len(toks) else '') for k in g)
            V.append([kolay(o),ilmi(o)])
        r2=raw
        if ay and 'INL' in ay[0][0][2]:
            f,_,rest=r2.partition(' '); r2=f.replace('-',' ')+(' '+rest if rest else '')
        bk=bitis(r2)
        res.append({'w':V,'b':[bk,ilmi(raw)]})
    return res,bad
if __name__=='__main__':
    import sys
    allbad=[]
    out={}
    for s in range(1,115):
        r,b=build(s); out[s]=r; allbad+=b
    print(len(allbad)); print(allbad[:40])
    json.dump(out,open('okunus_all.json','w'),ensure_ascii=False)
    for s,a in [(1,1),(1,2),(1,6),(1,7),(2,1),(2,21),(2,282),(3,43),(2,255),(108,1),(2,61)]:
        v=out[s][a-1]; print(s,a,' | '.join(x[0] for x in v['w'][:16])); print('   B:',v['b'][0][:150])
