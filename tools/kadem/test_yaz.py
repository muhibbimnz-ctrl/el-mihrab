# Mini test (10–15 soru) üretir: sade metinden data/kadem/test/<id>.json
#   python3 tools/kadem/test_yaz.py kaynak.txt
# Dosyanın ilk satırı:  #id | ad | ders | sınavlar | konular | soru öneki | sıra
#   sınavlar: virgülle (dhbt,mbsts) ya da "*" (bağlı konuların "sinavlar" alanlarının birleşimi)
#   konular : virgülle konu id’leri (fikih-6,fikih-7) — testin dayandığı konu sayfaları
# Sonraki satırlar deneme_yaz.py biçimindedir: "z | kök ( // = yeni satır)", 5 adet "- şık || şık açıklaması",
# "= doğru harf", "> genel açıklama", "~ kaynak". Bir kaynak dosyada birden çok test olabilir (her biri yeni "#" satırıyla başlar).
import json,sys,re,os,collections
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','data','kadem')
T=[];q=None;hata=[]
for ln in open(sys.argv[1],encoding='utf-8'):
    ln=ln.rstrip('\n')
    if not ln.strip():continue
    if ln.startswith('#'):
        p=[x.strip() for x in ln[1:].split('|')]
        T.append({'id':p[0],'ad':p[1],'ders':p[2],'sinavlar':p[3],'konular':[k.strip() for k in p[4].split(',') if k.strip()],'on':p[5],'sira':int(p[6]) if len(p)>6 and p[6] else 0,'S':[]});continue
    m=re.match(r'^([123])\s*\|\s*(.*)$',ln)
    if m:q={'z':int(m.group(1)),'s':m.group(2).replace(' // ','\n'),'c':[],'ac':[]};T[-1]['S'].append(q);continue
    if ln.startswith('- '):o,a=ln[2:].split(' || ');q['c'].append(o.strip());q['ac'].append(a.strip());continue
    if ln.startswith('= '):q['d']='ABCDE'.index(ln[2:].strip());continue
    if ln.startswith('> '):q['a']=ln[2:].strip();continue
    if ln.startswith('~ '):q['kay']=ln[2:].strip();continue
    raise SystemExit('anlaşılmadı: '+ln[:60])
for t in T:
    K={}
    for k in t['konular']:
        f=f'{R}/konu/{k}.json'
        if not os.path.exists(f):hata.append(t['id']+' konu yok: '+k);continue
        K[k]=json.load(open(f))
    if t['sinavlar']=='*':
        s=[];[s.append(x) for k in K.values() for x in k.get('sinavlar',[]) if x not in s];sin=s
    else: sin=[x.strip() for x in t['sinavlar'].split(',') if x.strip()]
    out=[]
    for i,q in enumerate(t['S'],1):
        out.append({'id':f"{t['on']}-{i:02d}",'z':q['z'],'s':q['s'],'c':q['c'],'d':q['d'],'a':q['a'],'ac':q['ac'],'kay':q.get('kay','')})
    n=len(out);z=collections.Counter(x['z'] for x in out)
    if not 10<=n<=15:hata.append(f"{t['id']} soru sayısı {n} (10–15 olmalı)")
    for x in out:
        if len(x['c'])!=5 or len(x['ac'])!=5:hata.append(x['id']+' şık')
        if any(len(a)<15 for i,a in enumerate(x['ac']) if i!=x['d']):hata.append(x['id']+' kısa ac')
        if any(re.search(r'\b[A-E]\s*(şıkkı|seçeneği|\))',a) for a in x['ac']+[x['a']]):hata.append(x['id']+' harf')
        if not x['kay']:hata.append(x['id']+' kaynak yok')
    for k in K.values():
        if k['ders']!=t['ders']:hata.append(f"{t['id']}: {k['id']} dersi farklı ({k['ders']})")
    d={'id':t['id'],'ad':t['ad'],'ders':t['ders'],'konular':t['konular'],'sinavlar':sin,'sira':t['sira'],
       'aciklama':f"{n} soru · {z[1]} kolay, {z[2]} orta, {z[3]} zor",'sorular':out}
    json.dump(d,open(f"{R}/test/{t['id']}.json",'w',encoding='utf-8',newline='\n'),ensure_ascii=False,indent=1)
    print(t['id'],n,'soru',dict(z),'→',','.join(sin))
if hata:print('\n'.join(hata));sys.exit(1)
print('✓')
