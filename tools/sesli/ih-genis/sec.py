import os
import json,collections,re
I=json.load(open('ih.json'))['items']; C=json.load(open('ih.json'))['cat']
def norm(s):
    s=re.sub('[\u064b-\u0652\u0670\u0640]','',s or ''); s=re.sub('[أإآٱ]','ا',s); return s.replace('ة','ه').replace('ى','ي')
cat=collections.defaultdict(list)
for c,ids in C.items():
    for i in ids: cat[i].append(c)
MIAW=re.compile('محمد بن عبد ?الوهاب(?! (العقيل|الوصابي))|ابن عبد ?الوهاب|الامام المجدد|الشيخ المجدد|شيخ الاسلام المجدد|الاصول الثلاثه|ثلاثه الاصول|القواعد الاربع|كشف الشبهات|نواقض الاسلام|مسائل الجاهليه|اداب المشي الي الصلاه|الاصول السته|سته اصول|مفيد المستفيد|شروط الصلاه واركانها|تلقين (اصول )?العقيده للعام|مجموعه التوحيد|الواجبات المتحتمات|فتح المجيد|تيسير العزيز الحميد|قره عيون الموحدين|القول المفيد|القول السديد|التمهيد لشرح كتاب التوحيد|اعانه المستفيد|الملخص في شرح كتاب التوحيد|حاشيه كتاب التوحيد|مختصر سيره الرسول|مختصر زاد المعاد|الدرر السنيه|معني الطاغوت|الجامع لعباده الله|اسراج الخيول|الرساله المفيده|سته مواضع من السيره|فضل الاسلام|غايه المريد في شرح|ابطال التنديد|الجديد في شرح كتاب التوحيد|المحاوره في كتاب التوحيد')
KT=re.compile('كتاب التوحيد')
DIGER=re.compile('السنه لعبد الله|نقض (عثمان|الدارمي|الامام)|الرد علي بشر')
def miaw(x):
    t=norm(x['t']); a=t+' '+norm(x['d'])+' '+' '.join(norm(y[0]) for y in x['y'])
    if MIAW.search(a): return True
    if KT.search(t) and not re.search('البخاري|ابن خزيمه|ابن منده|صحيح',t): return True
    if KT.search(norm(x['d'])) and re.search('حق الله علي العبيد',a): return True
    return False
def tip(x):
    t=norm(x['t']); ds=norm(x['d']); b=ds[:220]
    if re.search('خطبه|خطب ',t) or re.match(r'\s*خطبه',ds): return 'hutbe'
    if re.search('كتاب صوتي|قراءه صوتيه|كتاب مسموع|مقروء|قراءه كتاب|قراءه متن|قراءه ل|قراءه تفسير|\\[ ?قراءه',t): return 'okuma'
    if re.search(r'^\s*(شرح|التعليق|تعليق|تعليقات|حاشيه|التعليقات|توضيح|اتحاف|التقريرات|الشرح)',t) or 'شرح' in t: return 'serh'
    if re.search('تفسير',t): return 'tefsir'
    if re.match(r'\s*قراءه',ds) and not re.search('شرح|تعليق',b): return 'okuma'
    if re.search('قراءه (صوتيه|وتعليق)',b): return 'okuma' if 'تعليق' not in b else 'serh'
    if re.search('(شرح|تعليق)[^.،]{0,60}(كتاب|رساله|متن|منظومه|لكتاب|لرساله|لمتن|نظم|قصيده)',b): return 'serh'
    if re.search('فتاوي|فتوي|لقاء|اسئله',t): return 'fetva'
    if re.search('تلاوه|المصحف|سوره|ختمه|مصحف|للرقيه|الاذان',t): return 'tilavet'
    if re.search('محاضره|كلمه (صوتيه|موجزه)|ندوه',t+b): return 'muhadara'
    return 'diger'
sec=[];T=collections.Counter();M=[]
for x in I:
    x['tip']=tip(x); x['cat']=cat.get(x['id'],[])
    if miaw(x): T['MIAW']+=1; M.append(x); continue
    if DIGER.search(norm(x['t'])): T['diger-yasak']+=1; continue
    tp=x['tip']
    if tp in('okuma','serh','tefsir') or (x['cat'] and tp not in('hutbe',)):
        sec.append(x); T['+'+tp]+=1
    else: T['-'+tp]+=1
print(T, len(sec))
json.dump(sec,open('sec.json','w'),ensure_ascii=False); json.dump(M,open('miaw.json','w'),ensure_ascii=False)
if __name__=='__main__':
    import sys
    if len(sys.argv)>1:
        print('--- MIAW örnek'); 
        for x in M[::4]: print(x['id'],x['t'][:90])
        print('--- seçilen diger/fetva/muhadara/tilavet (kategoride)')
        for x in sec:
            if x['tip'] in('diger','fetva','muhadara','tilavet'): print(x['tip'],x['id'],x['t'][:90])
        print('--- atılan diger çok parçalı')
        for x in I:
            if x['tip']=='diger' and not x['cat'] and len(x['a'])>=6 and not miaw(x): print(x['id'],x['t'][:70],'|',len(x['a']),'|',x['d'][:60].replace('\n',' '))
