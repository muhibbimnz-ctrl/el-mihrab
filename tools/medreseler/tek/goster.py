"""Birleşmiş kitabı okumak için düz metin döker:  python3 tools/medreseler/tek/goster.py <kitap> <ünite | ilk-son> [--et]
 Oku kısmı (metin, tercüme, kelime, şerh, kaide…, i‘râb, tablo, özet, sorular); --et ile çalışma etkinlikleri de yazılır (tahlil şıkları kısaltılır, cevap *)."""
import json,sys
AN={'ajurrumiyye':'acur','kavaid':'kavirab'};k=sys.argv[1];K=AN.get(k,k);a,_,b=sys.argv[2].partition('-');a=int(a);b=int(b or a);Z=json.load(open(f'data/medreseler/serh/{K}.json',encoding='utf8'))
sys.path.insert(0,'tools/medreseler');import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    import birlestir;PU=birlestir.birlestir(k)['PU']
def tb(t):print('  [tablo]',t['b']);[print('   | '+' | '.join(map(str,r))) for r in t['t']]
for u in range(a,min(b,len(Z)-1)+1):
    z=Z[u];print(f'\n##### ÜNİTE {u}: {z["t"]} · {z["a"]}\nhedef: '+' / '.join(z['he']))
    if u==0:print('giriş:',z['kg'],'\ntanıtım:',json.dumps(z['tn'],ensure_ascii=False))
    for q in('g','oz'):[print(q+':',x) for x in z[q]]
    for i,o in enumerate(z['o']):
        print(f'\n--- {PU[u][i][0]}.{PU[u][i][1]}'+(' · '+' | '.join(o['h']) if o.get('h') else ''));[print('n:',x) for x in o.get('n',[])];print('p:',*o['p']);print('t:',o['t'])
        if o.get('w'):print('w:','; '.join(' = '.join(x) for x in o['w']))
        for q in('k','kd','sb','mi','is','ht','ns','kt'):[print(q+':',x) for x in o.get(q,[])]
        for c in o.get('ir',[]):print('ir:',c['c'],'·',c.get('qa',''),c.get('m',''),c.get('h','') or '');[print('   '+' | '.join(x)) for x in c['k']]
        for x in o.get('th',[]):print('th:',' | '.join(x))
        if not(k=='emsile'):[tb(t) for t in o.get('tb',[])]
    for x in z.get('om',[]):print('Kur’an örneği:',' ; '.join(' = '.join(f) for f in x['fiiller']))
    for x in z['s']:print('s:',x[0],'→',x[1],'| yanlış:',' / '.join(x[2:-1]),'||',x[-1])
    if '--et' in sys.argv:
        for e in json.load(open(f'data/medreseler/serh/{K}-et-{u//10}.json',encoding='utf8'))[u%10]:
            t=e['tip']
            if t=='bilgi' and z['o']:continue
            print(f'  <{t}> {e.get("baslik","")} · {e.get("yon","")}');[print('    p:',x) for x in e.get('p',[])]
            for m in e.get('maddeler',[]):
                if t=='sec':print('    ',m['s'],'→',' / '.join(('*' if i==m['d'] else '')+x for i,x in enumerate(m['k'])),'||',m.get('a',''))
                elif t=='tahlil':print('    ',m['k'],'→',' · '.join(f'{x[0]}: *{x[1][x[2]]} ({len(x[1])} şık)' for x in m['alan']),'||',m.get('a',''))
                else:print('    ',m['s'],'→',m.get('c',''))
            for r in e.get('satirlar',[])+e.get('adimlar',[])+e.get('ciftler',[]):print('    ',' | '.join(map(str,r)))
