"""Esas metni (kaynak/varakat.txt) Şâmile nüshalarıyla harekesiz karşılaştırır: 21547 (Affâne; şerhin tamamı) ve 6297 (yalnız Cüveynî metni, parantez içi).
KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/varakat-nusha.py   → her farkı yazar; farklar varakat-notlar.txt'ye işlenir, metin kendiliğinden düzeltilmez."""
import re,json,os,html,difflib
N=lambda t:re.sub('[أإآٱ]','ا',re.sub('[\u064b-\u0652\u0640\u0670]','',t)).replace('ى','ي').replace('ئ','ي').replace('ؤ','و').replace('ة','ه')
W=lambda t:re.findall('[ء-ي]+',N(t))
def oku(k):
    t=''
    for l in open(f"{os.environ['KAY']}/{k}.jsonl",encoding='utf8'):t+=' '+json.loads(l)['h'].split('<hr')[0].split('class="hamesh"')[0]
    return W(html.unescape(re.sub('<[^>]+>',' ',t)))
P=re.split(r'(?m)^# (\d+)\..*$',open('tools/medreseler/kaynak/varakat.txt',encoding='utf8').read())[1:]
for k in('mah','vrk'):
    B=oku(k)
    for u,x in zip(P[::2],P[1::2]):
        w=W(x if k=='mah' else ' '.join(re.findall(r'\(([^()]*)\)',x)))
        m=difflib.SequenceMatcher(None,B,w,False);q=[z for z in m.get_matching_blocks() if z.size>3]
        if not q:print(k,u,'yeri bulunamadı');continue
        z=max(q,key=lambda z:z.size);a=max(0,z.a-z.b-25);b=z.a+len(w)-z.b+40;C=B[a:b]   # en uzun ortak yerin çevresi
        print(f'== {k} ünite {u}: {len(w)} kelime')
        for o,i,j,r,s in difflib.SequenceMatcher(None,C,w,False).get_opcodes():
            if o!='equal' and not(r==s and (r in(0,len(w)))):print('  nüsha:',' '.join(C[i:j])or'—','| esas:',' '.join(w[r:s])or'—','| önce:',' '.join(w[max(0,r-3):r]))
