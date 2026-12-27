"""Harekeli metni kurar: KAY/mugh.json (Şâmile 11444, sayfa üstü) → KAY/metin-ham.txt ve sayfa dizini KAY/metin-yer.json; B/C nüshalarıyla farkı KAY/fark.txt.
Düzeltmeler minhactalib-duzelt.txt: `cilt/sayfa | eski | yeni` (harekeli, o sayfada bir kere geçmeli). Çıktı kaynak/minhactalib.txt; elle değiştirilmez."""
import json,re,difflib,os,sys
D=os.environ.get('KAY','/home/claude/kay')+'/';H=os.path.dirname(os.path.abspath(__file__))+'/'
def nz(t):
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي');return re.findall('[\u0621-\u064a]+',t)
J=json.load(open(D+'mugh.json'));DZ={}
if os.path.exists(H+'minhactalib-duzelt.txt'):
    for l in open(H+'minhactalib-duzelt.txt',encoding='utf8'):
        if l.strip() and l[0]!='#':
            a,b,c=[x.strip('\n').replace('\\n','\n') for x in l.split(' | ')];DZ.setdefault(a.strip(),[]).append((b,c.rstrip()))
S=[]
for p in sorted(J,key=int):
    c,n,t=J[p];y=re.split(r'^ـ+\s*$|^ــ+\s*$',t,flags=re.M)
    if len(y)<2:
        if 'مغني المحتاج]' in t:y=[t.split('⟦[مغني')[0]]
        else:print('ayraç yok',p,c,n,t[:80]);continue
    m=re.sub('[⟦⟧]','',y[0]);m=re.sub(r'(?:\. ?){4,}\.?','',m);m=re.sub(r'\s*\n\s*','\n',m).strip()
    m=re.sub(r'([\u0621-\u064a\u064b-\u0652]) ([،.؛:])',r'\1\2',m);m=re.sub(r' - (رَحِمَ[^-]*?|صَلَّى[^-]*?|رَضِيَ[^-]*?|تَعَالَى[^-]*?) -',r' \1',m)
    for e,g in DZ.get(f'{c}/{n}',[]):
        if m.count(e)!=1:print('DÜZELTME YERİ',c,n,e,m.count(e))
        m=m.replace(e,g)
    if m:S.append((f'{c}/{n}',m))
json.dump(S,open(D+'metin-yer.json','w'),ensure_ascii=False)
def oku(k):
    t=open(D+k+'.txt',encoding='utf8').read().split('#META#Header#End#')[-1];t=re.sub(r'### \|.*','',t);return nz(re.sub(r'ms\d+|PageV\d+P\d+','',re.sub(r'\n~~',' ',t)))
# imlâ: harfler değişmez; yalnız eski neşir harekesi bugünkü mushaf dışı imlâya çevrilir (إلى → إِلَى ، قُلْت → قُلْتُ ، مِنْ الْ → مِنَ الْ), nâşirin sûre numarası ve ayraçları kalkar
def imla(t):
    t=re.sub(r' ?\[[^\]\d٠-٩]*: ?[\d٠-٩ ،-]+\]','',t);t=re.sub(r'\[مُقَدِّمَة الْكتاب\]\s*|["”“]| ?\. ?(?=رَحِمَهُ اللَّهُ تَعَالَى ذِي)',' ',t);t=re.sub(r'\[([^\]]*)\]',r'\1',t)
    t=re.sub(r'\s+([،.؛:])',r'\1',re.sub(r'\s+',' ',t));t=re.sub(r'([.،])[،.]+',r'\1',t);t=re.sub(r'\(\s*([^()]*?)\s*\)',r'\1',t)
    t=re.sub(r'إ(?![\u064b-\u0652])','إِ',t);t=t.replace('وَاَللَّهُ','وَاللَّهُ').replace('اَلَّ','الَّ')
    t=re.sub(r'(?<![\u0621-\u0652])((?:وَ|فَ)?قُلْت)(?![\u0621-\u0652])',r'\1ُ',t)
    t=re.sub(r'(?<![\u0621-\u0652])((?:وَ|فَ)?مِنْ)(?= ال)',lambda m:m[1][:-1]+'َ',t)
    t=re.sub(r'([كهت][ُِ]مْ)(?= ا(?!َ))',lambda m:m[1][:-1]+'ُ',t);t=re.sub(r'(\S{2})ْ(?= ا(?!َ))',r'\1ِ',t);t=re.sub(r'(?<![\u0621-\u0652])أَوْ(?= ا(?!َ))','أَوِ',t)
    return t.strip()
W=[];Y=[]
for y,m in S:
    for w in nz(re.sub(r'\[[^\]]*[:٠-٩][^\]]*\]|\[مُقَدِّمَة[^\]]*\]','',m)):W.append(w);Y.append(y)
with open(D+'fark.txt','w') as f:
    for k in('mtnB','mtnC'):
        Q=oku(k);f.write(f'== {k}\n')
        for o,i,j,a,b in difflib.SequenceMatcher(None,W,Q,autojunk=False).get_opcodes():
            if o!='equal' and re.sub('[ ء]','',''.join(W[i:j])).replace('ا','')!=re.sub('[ ء]','',''.join(Q[a:b])).replace('ا',''):f.write(f"{k[-1]} {Y[min(i,len(Y)-1)]} | {' '.join(W[max(0,i-3):i])} [{' '.join(W[i:j])}] {' '.join(W[j:j+2])} | [{' '.join(Q[a:b])}]\n")
open(H+'minhactalib.txt','w',encoding='utf8').write('# Minhâcü’t-tâlibîn, harekeli tam metin. minhactalib-metin.py ile kurulur; düzeltme minhactalib-duzelt.txt’ye yazılır\n'+re.sub(r'([.]) ',r'\1\n',imla('\n'.join(m for y,m in S)))+'\n')
print(len(S),'sayfa',len(W),'kelime')
