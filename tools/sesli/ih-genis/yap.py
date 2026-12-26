import os
# 29. tur: IslamHouse ses kayıtlarından geniş liste (ih-genis.json + ihb/) üretir. Girdi: k0.json (kur.py), mevcut katalog.
import json,collections,re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sec import norm
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../')
K=json.load(open('k0.json'))
KAT=json.load(open(R+'data/sesli/katalog.json'))['kitaplar']
varU=set(p['u'] for k in KAT if k.get('kay')=='ih' for p in k['p'])
varID=set(str(k['id']) for k in KAT)
SERI=re.compile(r'^(.*?\S)\s*\[\s*(\d+)(?:\s*-\s*\d+)*\s*\]\s*(.*)$')
def temiz(t): return re.sub(r'\s*\[\s*(كتاب صوتي|قراءة صوتية)\s*\]','',t or '').strip() or t
def pad(p,i):
    d=p['d']
    if not d or d=='null': d='%d. bölüm'%(i+1)
    return d
def birlestir(L,ad,adlar=None):
    """L: [(sıra, alt ad, kayıt)] sıralı → tek kitap"""
    ana=L[0][2]; y=dict(ana); y['t']=ad; y['p']=[]; y['ids']=[]
    for n,alt,k in L:
        for i,pr in enumerate(k['p']):
            d=pr['d'] if pr['d'] and pr['d']!='null' else ''
            if len(k['p'])==1: d='%d. %s'%(n,alt or d or 'bölüm')
            else: d='%d. %s — %s'%(n,alt,d or '%d. bölüm'%(i+1)) if alt else '%d. %s'%(n,d or '%d. bölüm'%(i+1))
            y['p'].append(dict(d=d,u=pr['u'],s=pr['s']))
        y['ids'].append(k['id']); y['pdf']=y['pdf'] or k['pdf']; y['o']=max(y['o'],k['o']); y['z']=max(y['z'],k['z'])
        y['cat']=sorted(set(y['cat'])|set(k['cat']))
        for a in k['ya']:
            if a not in y['ya']: y['ya']=y['ya']+[a]
        for a in k['yh']:
            if a not in y['yh']: y['yh']=y['yh']+[a]
    if any(k['tip']=='serh' for _,_,k in L): y['tip']='serh'
    return y
gr=collections.defaultdict(list); tek=[]
for k in K:
    m=SERI.match(k['t'])
    if m: gr[(m.group(1),(k['ya'] or k['yh'] or [''])[0])].append((int(m.group(2)),m.group(3).strip(' -'),k))
    else: tek.append(k)
# yazarı boş olan seri üyeleri aynı tabanlı tek gruba katılır
for (b,a),L in list(gr.items()):
    if a=='' :
        o=[x for x in gr if x[0]==b and x[1]!='']
        if len(o)==1: gr[o[0]]+=L; del gr[(b,a)]
taban=collections.Counter(b for b,a in gr)
out=[]
KISA={'عبد العزيز بن عبد الله الراجحي':'الراجحي','عبد الكريم بن عبد الله الخضير':'الخضير','محمد بن صالح العثيمين':'ابن عثيمين'}
for (b,a),L in gr.items():
    if len(L)<2:
        for e in L: tek.append(e[2])
        continue
    L.sort(key=lambda e:(e[0],e[2]['id']))
    ad=temiz(b)+(' — '+KISA.get(a,a) if taban[b]>1 else '')
    out.append(birlestir(L,ad))
# kümeler (seri numarası köşeli parantezde olmayanlar)
def kume(sec,ad,sira):
    global tek
    L=[k for k in tek if sec(k)]
    if len(L)<2: return
    tek=[k for k in tek if not sec(k)]
    L.sort(key=sira); out.append(birlestir([(i+1,altad(k),k) for i,k in enumerate(L)],ad))
def altad(k):
    t=k['t']; m=re.search(r'(سورة\s+.+?)(?:\s+من تفسير.*)?$',t)
    if m: return m.group(1).strip()
    m=re.search(r'(تفسير\s+.+?)(?:\s+من تفسير.*)?$',t)
    return (m.group(1) if m else t).strip()
kume(lambda k:re.match(r'قراءة المختصر في تفسير القرآن الكريم\s*:',k['t']),'المختصر في تفسير القرآن الكريم — قراءة ياسين اللحياني',lambda k:int(re.search(r':\s*(\d+)',k['t']).group(1)))
kume(lambda k:re.match(r'قراءة تفسير .* من تفسير السعدي',k['t']) and 'العرفج' in ' '.join(k['yh']),'تفسير السعدي — قراءة محمد العرفج',lambda k:k['id'])
kume(lambda k:re.match(r'تفسير سورة',k['t']) and (k['ya'] or [''])[0]=='محمد بن صالح العثيمين','تفسير جزء عم — ابن عثيمين',lambda k:k['id'])
tek=[k for k in tek if not re.search('للرقيه|ختم البرنامج|ختم المهمات|الاذان',norm(k['t']))]
for k in tek: k['t']=temiz(k['t']); k['ids']=[k['id']]; out.append(k)
# raf
CAT={'278241':'akaid','296381':'hadis','729179':'fikih','729178':'usul','729177':'nahiv','729176':'tecvid','729175':'tefsir'}
KUR=[('tefsir','تفسير|التفسير|علوم القران|المفسر|القران الميسر|اضواء البيان|ايات الاحكام'),
 ('tecvid','تجويد|التجويد|الجزريه|تحفه الاطفال|الشاطبيه|القراءات|السمنوديه|السلسبيل الشافي|متشابه الكتاب'),
 ('usul','اصول الفقه|الورقات|القواعد الفقهيه|مراقي السعود|روضه الناظر|قواعد الاصول|جمع الجوامع|الاصول من علم الاصول|مقاصد الشريعه|علم الاصول|القواعد والاصول الجامعه|الجدل|القواعد النورانيه|الضوابط الفقهيه|قواعد ابن رجب|الموافقات|مختصر التحرير|البلبل'),
 ('hadis','حديث|الحديث|احاديث|البخاري|صحيح مسلم|سنن |الاربعين|الاربعون|بلوغ المرام|عمده الاحكام|رياض الصالحين|مصطلح|نخبه الفكر|البيقونيه|الموطا|موطا|المنتقي|الترمذي|مسند|الادب المفرد|اللؤلؤ والمرجان|المحرر|الترغيب|الصحيحين|مشكاه|جامع العلوم والحكم|نزهه النظر|الباعث الحثيث|الموقظه|الفيه العراقي|السنه النبويه|كتب السنه|الجامع الصحيح|التجريد الصريح'),
 ('ahlak','الداء والدواء|الجواب الكافي|الوسائل المفيده|اغاثه اللهفان|الوابل الصيب|حصن المسلم'),
 ('akaid','الكافيه الشافيه|القصيده النونيه'),
 ('fikih','فقه|الفقه|زاد المستقنع|الروض المربع|منار السبيل|دليل الطالب|الطهاره|الصلاه|الزكاه|الصيام|الصوم|الحج|المناسك|البيوع|النكاح|الفرائض|الرحبيه|المقنع|اخصر المختصرات|منهج السالكين|الدرر البهيه|الملخص الفقهي|التسهيل|الجنائز|الوضوء|المعاملات|الطلاق|الاطعمه|الجهاد|الكافي في فقه|الكافي لابن قدامه|العده شرح العمده|المواريث|بدايه المجتهد|الاختيارات|الفتاوي|القضاء|الحدود|الايمان والنذور|الوصايا|السلسبيل في معرفه الدليل|احكام'),
 ('akaid','عقيده|العقيده|عقائد|توحيد|التوحيد|الايمان|الواسطيه|الطحاويه|الحمويه|التدمريه|لمعه الاعتقاد|السنه|الاعتقاد|القدر|الاسماء والصفات|الاسماء الحسني|السفارينيه|النونيه|نونيه|الشريعه للاجري|الفرق|البدع|البدعه|الشرك|الكافيه الشافيه|الحائيه|حائيه|الطائفه|الولاء|القبور|الشفاعه|الردود|الرد علي|السلف|الاستقامه|العبوديه|الفرقان|الصارم|العرش|العلو|الصفات|اليوم الاخر|اهل السنه|الاصفهانيه|التسعينيه|النبوات|الوصيه الكبري|الصواعق|اقتضاء الصراط|سلم الوصول|اعلام السنه|قطف الجني|الداليه|لاميه|اللاميه|الميميه'),
 ('nahiv','النحو|الاجروميه|الفيه ابن مالك|قطر الندي|الصرف|ملحه الاعراب|اللغه العربيه|الاعراب|شذور الذهب|البلاغه|لاميه الافعال'),
 ('siyer','السيره|سيره|الصحابه|التاريخ|تاريخ|الشمائل|قصص الانبياء|زاد المعاد|الرحيق|البدايه والنهايه|الخلفاء|تراجم|من حياه|الهدي النبوي|غزو|مناقب|فضائل المدينه|الفصول في'),
 ('ahlak','اذكار|الاذكار|الذكر|الدعاء|الادعيه|الاخلاق|الاداب|الادب|اداب|الرقائق|الزهد|التوبه|القلوب|حصن المسلم|الوابل الصيب|الداء والدواء|الفوائد|مدارج السالكين|تزكيه|حليه طالب العلم|طلب العلم|تعظيم العلم|الكبائر|الوصايا|وصيه|نصيحه|الوسائل المفيده|التبيان في اداب|روضه العقلاء|الصبر|الشكر|عده الصابرين|الجواب الكافي|اغاثه اللهفان|صيد الخاطر|الورع|المواعظ|فضل علم السلف|كشف الكربه|تحفه الملاطفه|عنوان الحكم|المنظومه الميميه|التحفه العراقيه|الاعمال القلبيه|رساله ابن القيم|طريق الهجرتين|مفتاح دار السعاده|روضه المحبين|لطائف المعارف|العلم')]
KUR=[(r,re.compile(p)) for r,p in KUR]
def raf(k):
    for c in ['278241','296381','729179','729178','729177','729176','729175']:
        if c in k['cat']: return CAT[c]
    t=norm(k['t'])
    for r,p in KUR:
        if p.search(t): return r
    if '192529' in k['cat']: return 'mutun'
    if '81795' in k['cat']: return 'kitap'
    t=norm(k['d'][:160])
    for r,p in KUR:
        if p.search(t): return r
    return 'kitap'
son=[];atla=0
for k in out:
    if any(p['u'] in varU for p in k['p']) or str(k['id']) in varID: atla+=1; continue
    ya=k['ya'] or k['yh'][:1]
    son.append(dict(id=k['id'],t=k['t'],y=ya,yz=[a for a in k['yh'] if a not in ya],r=raf(k),serh=1 if k['tip']=='serh' else 0,o=1 if k['tip']!='serh' else 0,
        z=k['z'],n=len(k['p']),sb=sum(p['s'] for p in k['p']),d=(k['d'][:237].rsplit(' ',1)[0]+'…') if len(k['d'])>240 else k['d'],pdf=k['pdf'],ids=k['ids'],p=k['p'],tip=k['tip']))
# aynı ad + aynı müellif birden çok kez: ayırt etmek için sıra eki yok; bırakılır
print('toplam eser',len(out),'zaten var',atla,'yeni',len(son),'bölüm',sum(k['n'] for k in son),'GB',round(sum(k['sb'] for k in son)/2**30))
print(collections.Counter(k['r'] for k in son)); print(collections.Counter(k['tip'] for k in son))
assert len(set(k['id'] for k in son))==len(son)
json.dump(son,open('son.json','w'),ensure_ascii=False)
