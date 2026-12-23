"""Katru'n-nedâ metnindeki nüsha hatalarını, müellifin kendi şerhindeki matne (data/kitap/serhkatr.json) göre düzeltir.
Bir kez çalıştırıldı (2026-12-23). Yalnız şerhte işaretlenmiş yerler; her biri metinde tam bir kez geçmelidir."""
import json
Y='data/kitap/katr.json'; D=json.load(open(Y,encoding='utf8')); B=D['bolumler']
P=[('0.21','إن وإذ وإذما','إن وإذما'),('0.25','"أقوم" و "تقوم"','"أقوم" و "نقوم"'),('0.25','جوازا فشي نحو','جوازا في نحو'),
('0.28','{وما عملته أيديهم}','{وما عملت أيديهم}'),('1.0','{إله مع الله}','{أإله مع الله}'),('2.0','وظل وبات ومازال','وظل وبات وصار وليس وما زال'),
('2.3','عضلى الأرض باتيا','على الأرض باقيا'),('2.3','بما قضى','مما قضى'),('7.5','الذي يتكرر معه','الذي لم يتكرر معه'),('8.1','لمة موحشا','لمية موحشا'),
('8.10','آل محمد','آل أحمد'),('8.11','"خلا وعدا وليس وحاشا"','"خلا وعدا وحاشا"'),('10.0','تحمدي أو تستريحي".','تحمدي أو تستريحي"، ولا ينصب.'),('10.1','ولا ينصب والمصدر كضرب','والمصدر كضرب'),
('10.1','ولا مضمرا ولا منعوتا','ولا مضمرا ولا محدودا ولا منعوتا'),('11.15','والتراخين وحتى','والتراخي، وحتى'),('11.16','وغلط نسيان','وغلط ونسيان'),
('15.0','فيهما بالإثبات. ويوقف على "إذا"','فيهما بالإثبات، وقد يعكس فيهن، وليس في نصب قاض والقاضي إلا الياء. ويوقف على "إذًا"')]
T=[('8.10','Âl-i Muhammed’den','Âl-i Ahmed’den'),('15.0','yâyı ispat ederek durulur.','yâyı ispat ederek durulur. Bunların tersi de yapılabilir. قاضٍ ve القاضي’nin nasb hâlinde ise yalnız yâ ile durulur.')]
for L,al in((P,'p'),(T,'tr')):
    for r,a,b in L:
        i,j=map(int,r.split('.')); s=B[i][al][j]
        if s.count(a)!=1: raise SystemExit(f'{r}: "{a}" {s.count(a)} kez')
        B[i][al][j]=s.replace(a,b)
json.dump(D,open(Y,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':')); print('düzeltildi:',len(P),'+',len(T))
