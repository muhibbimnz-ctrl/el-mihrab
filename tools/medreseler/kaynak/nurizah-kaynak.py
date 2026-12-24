import re,json
t=open('N',encoding='utf8').read().split('#META#Header#End#')[-1]
t=re.sub(r'PageV\d+P\d+','',t);t=re.sub(r'\n~~',' ',t);t=re.sub(r'ms\d+','',t)
def tem(x):
    x=re.sub(r'\[[^\[\]]*\]',' ',x);x=re.sub(r'(?<!\w)\d+\s*(?:و\s*\d+\s*)?-\s*(?:\d+\s*-\s*)?',' ',x);x=re.sub(r'(?<![\w])[أبجده]\s*-\s*',' ',x)
    x=re.sub(r'[\u064b-\u065f]','',x);x=re.sub(r'\s+([.،,:؟])',r'\1',x);return re.sub(r'\s+',' ',x.replace('(','').replace(')','')).strip()
S=[]
for l in t.split('\n'):
    h=re.match(r'### \| ?(.*)',l);l=re.sub(r'^(### \| ?|# ?)','',l)
    if h and re.match(r'(فصل|باب|كتاب|خاتمة)',h[1]):bas=re.sub(r'\[[^\]]*\]','',h[1]).replace('...','').strip(' -.');bas=re.sub(r'^فصل:? ?(في )?(?=باب)','',bas);S.append([re.sub(r'[\[\]]','',h[1]).strip(),[bas+'.']]);continue
    l=tem(l)
    if l and S and not l.startswith('...'):S[-1][1].append(l)
S=[[a,' '.join(p)] for a,p in S if p]
S[0][1]=S[0][1].replace('المياه المياه','المياه',1)
D=json.load(open('duz.json')) if __import__('os').path.exists('duz.json') else []
B='\n'.join('# '+a+'\n'+p for a,p in S)
B=re.sub(r'(?m)^(((?:باب|كتاب)[^.\n]*)\. ?)\2',r'\1',B);B=re.sub(r'(?<![\w])([وفبكل]) ?:? (?=\w)',r'\1',B)
for a,b in D:
    r=re.compile(r'[\s.:،,\]\[]+'.join(map(re.escape,re.findall(r'[^\s.:،,\[\]]+',a))));n=len(r.findall(B))
    if n!=1:print('DUZ',n,a);continue
    B=r.sub(lambda m:b,B)
SON=[(r'والتراويح\W+و\W+والوتر','والتراويح والوتر'),(r'تعالى ك\W+سبحان','تعالى كسبحان'),(r'أصابعه\W+و\W+وسبح','أصابعه. وسبح'),(r'زحمة. ز -','زحمة.'),('ويقرءون','ويقرؤون'),(r'\bو "المعوذات"','والمعوذات'),(r'عاطس ب "','عاطس ب'),(r'ند ب "','ند ب'),(r'وعجب ب "','وعجب ب'),(r'الجواب ك \{','الجواب ك'),('ودفع المارة','ودفع المار'),('ووإذا','وإذا'),(r'الينابيع" و "','الينابيع" و'),(r'\. و "حم"','. وحم'),('جاءت الأخرى إن شاءوا','جاءت الأخرى إن شاؤوا'),(r'القبلة\. يقول','القبلة. ويقول'),('مالا يفسد','ما لا يفسد')]
for a,b in SON:
    B,n=re.subn(a,b,B)
    if not n:print('SON',a)
R='/home/claude/el-mihrab/'
open(R+'tools/medreseler/kaynak/nurizah.txt','w').write('# Nûru’l-îzâh (Şürünbülâlî). Karşılaştırma metni: Mektebetü’ş-Şâmile 12117; nâşirin numaraları, köşeli parantezleri ve ara başlıkları çıkarıldı.\n# Düzeltmeler nurizah-notlar.txt dosyasında.\n'+B+'\n')
M=[]
for x in B.split('\n'):
    if x[0]=='#':M.append([x[2:],[]])
    else:M[-1][1]=[y.strip() for y in re.split(r'(?<=[.])\s+',x) if y.strip()]
if __name__=='__main__':
    json.dump(M,open(R+'data/medreseler/metin/nurizah.json','w'),ensure_ascii=False,separators=(',',':'));print(len(M),sum(len(p.split()) for _,L in M for p in L))
