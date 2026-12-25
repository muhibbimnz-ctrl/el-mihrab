# s.py key regex [after] ... : çoklu kısa arama ; "bt a/b c/d" süzülmüş okuma
import sys,re;sys.path.insert(0,'/home/claude/el-mihrab/tools/medreseler/kaynak')
import importlib;O=importlib.import_module('bulug-oku')
C={}
def ara(k,rx,n=1,b=60,c=600):
    S=C.setdefault(k,O.yukle(k));r=re.compile(O.norm(rx));print(f'## {k} {rx}')
    for v,p,x in S:
        x=O.norm(O.temiz(re.sub('<[^>]+>','',x)));m=r.search(x)
        if m:
            print(f'[{v}/{p}]',x[max(0,m.start()-b):m.end()+c]);n-=1
            if n<=0:break
A='دلال|ذهب|جمهور|الشافعي|ابو حنيف|مالك|احمد|المراد|معني|معناه|حكم|سبب|يستحب|يجب|واجب|سنه|مكروه|حرام|يحرم|يجوز|الظاهر|ضعيف|صحح|قال المصنف|النووي|اختلف|الحكمه|اجماع|وقيل|يحتمل|والجمع|وقد ورد|وفي روايه|هو ان|قصه'
def oku(a,b,lim=700):
    u=tuple(map(int,a.split('/')));w=tuple(map(int,b.split('/')))
    for v,p,x in O.yukle('bt'):
        if u<=(v,p)<=w:
            x=O.temiz(re.sub(r'[#|]+|AUTO','',x));q=re.split(r'(?<=[.])\s|(?<=،) (?=و(?:ذهب|قال|قد|في))',x)
            y=' '.join(s for s in q if re.search(A,O.norm(s)) and not re.search('روى عنه|مات سنة|مات بـ|بضم ال|بفتح ال|بكسر ال|الدارقطني في|أخرجه ابن|وفي إسناده',s))
            y=re.sub(r'(الهادي|الهادوية|المؤيد بالله|المؤيد|أبو طالب|الناصر|القاسم|أبو العباس|الإمام يحيى|زيد بن علي|العترة|المنصور بالله|المرتضى)( و|،)? ?','',y)
            print(f'[{v}/{p}]',y[:lim] if y else '-')
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='bt':oku(a[1],a[2],int(a[3]) if len(a)>3 else 700)
    else:
        for q in a:   # key:regex[@after]
            k,r=q.split(':',1);c=500
            if '@' in r:r,c=r.rsplit('@',1);c=int(c)
            try:ara(k,r,1,60,c)
            except Exception as e:print(q,e)
