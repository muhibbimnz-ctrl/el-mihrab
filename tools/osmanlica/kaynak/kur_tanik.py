# Tanıklı yazımlar sözlüğü: gerçek Osmanlıca metinlerde geçen yazımlar.
# Kaynaklar: UD_Ottoman_Turkish-BOUN (iki yazılı, uzman transkripsiyonlu; CC BY-SA 4.0)
#            OpenITI arabic_print_data, Osmanlıca nesih baskı satırları (CC BY 4.0)
# Çalıştır: python3 kaynak/kur_tanik.py /tmp/src   (iki depo bu klasöre klonlanmış olmalı)
import sys,glob,re,json,html,collections,os
S=sys.argv[1];O=os.path.dirname(os.path.abspath(__file__))
def nz(w):
    w=re.sub(r'[ً-ٰٟـ‌‍\s]','',w)
    return w.translate(str.maketrans({'ي':'ی','ى':'ی','ئ':'ئ','ک':'ك','گ':'ك','ڭ':'ك','ۀ':'ه','ة':'ه','أ':'ا','إ':'ا','ٱ':'ا'}))
L=collections.defaultdict(collections.Counter);F=collections.Counter()
for f in glob.glob(S+'/UD_Ottoman_Turkish-BOUN/*.conllu'):
    for l in open(f,encoding='utf-8'):
        p=l.rstrip('\n').split('\t')
        if len(p)==10 and p[0].isdigit() and re.search('[؀-ۿ]',p[9]):
            a=' '.join(re.findall('[\u0600-\u06ff\u200c]+(?: [\u0600-\u06ff\u200c]+)*',p[9])).strip()
            L[p[1].lower()][a]+=1;F[nz(a)]+=1
for f in glob.glob(S+'/op/**/*.xml',recursive=True):
    for m in re.findall(r'CONTENT="([^"]*)"',open(f,encoding='utf-8').read()):
        for w in re.findall(r'[؀-ۿ‌]+',html.unescape(m)): F[nz(w)]+=1
json.dump({"bicim":dict(F),"latin":{k:dict(v) for k,v in L.items()}},open(O+'/tanik.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(F),len(L))
