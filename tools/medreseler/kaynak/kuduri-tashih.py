"""et-Tashîh'i (Şâmile 985) curl ile indirir: kuduri-tashih.py <ilk Şâmile s.> <son>. Basılı sayfa sayfanın kendisinden (data-page-num) okunur. Çıktı KAY/tas.json, tas.txt. Metin depoya konmaz."""
import json,re,subprocess,sys,time,html,os
D='/home/claude/kay/'
try:O=json.load(open(D+'tas.json'))
except Exception:O={}
for p in range(int(sys.argv[1]),int(sys.argv[2])+1):
    if str(p) in O:continue
    for d in (0,3,8,20):
        time.sleep(d);t=subprocess.run(['curl','-sS','-m','60',f'https://shamela.ws/book/985/{p}'],capture_output=True,text=True).stdout
        m=re.search(r'class="nass[^>]*data-page-num="(\d+)"[^>]*>(.*?)<div class="(?:clear|text-left|betaka)|class="nass[^>]*data-page-num="(\d+)"[^>]*>(.*)',t,re.S)
        if m:break
    if not m:print('yok',p);continue
    n,x=(m[1],m[2]) if m[1] else (m[3],m[4][:30000]);x=x.split('تحميل الصفحة التالية')[0];x=re.sub(r'<(script|style).*?</\1>','',x,flags=re.S)
    O[str(p)]=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',x))).strip()
    if int(n)!=p+15:print('sayfa farkı',p,n)
    if p%20==0:json.dump(O,open(D+'tas.json','w'),ensure_ascii=False)
json.dump(O,open(D+'tas.json','w'),ensure_ascii=False)
O={k:v.split('تحميل الصفحة التالية')[0] for k,v in O.items()}
json.dump(O,open(D+'tas.json','w'),ensure_ascii=False)
with open(D+'tas.txt','w') as w:
    w.write('#META#Header#End#\n')
    for k in sorted(O,key=int):w.write(O[k]+f'\nPageV01P{int(k)+15:03d}\n')
if os.path.exists(D+'tas.ara.pkl'):os.remove(D+'tas.ara.pkl')
print(len(O),'sayfa')
