"""Tercüman'ın cümle verisi: kalip.txt (elle yazılan yolculuk cümleleri) + uygulamadaki kelime ve derslerin Türkçesi hazır kısa cümleleri.
Çıktı: data/tercuman/{ar,fa,en}.json  k: konu konu yolculuk cümleleri, s: kalıptan türetilenler, c: ders ve diyalog cümleleri, w: tek kelimeler; diyalog-*.json: diyalogların tamamı
Âyet, hadis ve kaynaklı metin alınmaz (parantezli cümleler atlanır). Çalıştırma: python3 tools/tercuman/derle.py"""
import glob, json, os, re
KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); os.chdir(KOK)
konu = []
for i, s in enumerate(open('tools/tercuman/kalip.txt', encoding='utf-8'), 1):
    s = s.strip()
    if not s: continue
    if s[0] == '#': konu.append((s[1:].strip(), [])); continue
    p = [x.strip() for x in s.split('|')]
    assert len(p) == 4 and all(p), f'{i}: {s}'
    assert len({x.count('{n}') for x in p}) == 1, f'{i}: sayı yeri tutmuyor'
    konu[-1][1].append(p)
# kelime.txt: her kelime kalıplara oturtulur → s (yolculuk cümlesi sayılır, Cümleler listesinde gösterilmez)
sinif, turet = '', []
def har(w, i): # i: 0 ref, 1 nasb, 2 cer · belirli
    if '~' in w: return w.split('~')[i]
    return w.replace('*', '\u064f\u064e\u0650'[i])
def ten(w, i):
    if '~' in w: return w.split('~')[{1: 0, 0: 1, 2: 2}[i]]
    if i == 1: return w.replace('*', '\u064b' if w[-2] in 'ةء' else '\u064bا')
    return w.replace('*', '\u064c' if i == 0 else '\u064d')
GUNES = 'تثدذرزسشصضطظلن'
def belirli(w): # harf-i ta'rif, ref
    return 'ال' + w[0] + ('\u0651' if w[0] in GUNES else '') + w[1:].replace('*', '\u064f')
for s in open('tools/tercuman/kelime.txt', encoding='utf-8'):
    s = s.strip()
    if s.startswith('#'): sinif = s[2:].split(':')[0]; continue
    if not s: continue
    p = [x.strip() for x in s.split('|')]
    if sinif == 'yer':
        t, e, a, f, i = p; assert len(p) == 5
        cok = i in ('the stairs',)
        turet += [[f'{t} nerede?', f'أَيْنَ {har(a, 0)}؟', f'{f} کجاست؟', f'Where {"are" if cok else "is"} {i}?'],
                  [f'{e} gitmek istiyorum.', f'أُرِيدُ الذَّهَابَ إِلَى {har(a, 2)}.', f'می‌خواهم به {f} بروم.', f'I want to go to {i}.'],
                  [f'{e} nasıl giderim?', f'كَيْفَ أَذْهَبُ إِلَى {har(a, 2)}؟', f'چطور به {f} بروم؟', f'How do I get to {i}?'],
                  [f'{t} uzak mı?', ('هَلِ ' if a.startswith('ال') else 'هَلْ ') + har(a, 0) + (' بَعِيدَةٌ؟' if 'ة*' in a or 'ةُ ' in a or t in ('Arafat', 'Müzdelife', 'Mina') else ' بَعِيدٌ؟'), f'{f} دور است؟', f'{"Are" if cok else "Is"} {i} far?'],
                  [f'{e} götürün beni.', f'خُذْنِي إِلَى {har(a, 2)}.', f'مرا به {f} ببرید.', f'Take me to {i}.']]
    else:
        t, a, f, i = p; assert len(p) == 4
        turet += [[f'{t} istiyorum.', f'أُرِيدُ {ten(a, 1)}.', f'{f} می‌خواهم.', f'I want {i}.'],
                  [f'{t} istemiyorum.', f'لَا أُرِيدُ {ten(a, 1)}.', f'{f} نمی‌خواهم.', f"I don't want {i}."],
                  [f'{t} var mı?', f'هَلْ عِنْدَكُمْ {ten(a, 0)}؟', f'{f} دارید؟', f'Do you have {i}?'],
                  [f'{t} yok.', f'لَيْسَ عِنْدَنَا {ten(a, 0)}.', f'{f} نداریم.', f"We don't have {i}."],
                  [f'{t} lazım.', f'أَحْتَاجُ إِلَى {ten(a, 2)}.', f'{f} لازم دارم.', f'I need {i}.']]
        if sinif == 'şey':
            turet.append([f'{t} nereden alabilirim?', f'مِنْ أَيْنَ أَشْتَرِي {ten(a, 1)}؟', f'از کجا {f} بخرم؟', f'Where can I buy {i}?'])
            if '~' not in a:
                cok = i in ('eggs', 'dates', 'slippers', 'prayer beads', 'oranges', 'apples', 'bananas', 'grapes', 'cucumbers', 'olives', 'shoes', 'headphones')
                turet.append([f'{t} ne kadar?', f'بِكَمِ {belirli(a)}؟', f'{f} چند است؟', f'How much {"are" if cok else "is"} {i}?'])
var = {p[0].lower() for _, C in konu for p in C}; turet = [p for p in turet if p[0].lower() not in var]
KAYNAK = {'ar': ['arapca-kelime', 'arapca-ders'], 'fa': ['farsca-kelime', 'farsca-ders'], 'en': ['ingilizce-kelime', 'ingilizce']}
BOL = re.compile(r'(?<!\bMr)(?<!\bMs)(?<!\bMrs)(?<!\bDr)(?<!\bSt)(?<=[.!?؟…])\s+')
def bol(tr, x): # konuşma sırası cümle cümle; sayılar ve soru işaretleri tutmazsa bölünmez
    A, B = BOL.split(tr.strip()), BOL.split(x.strip())
    if len(A) < 2: return [(tr, x)]
    if len(A) == len(B) and all(('?' in p) == bool(re.search('[?؟]', q)) for p, q in zip(A, B)): return list(zip(A, B))
    return [(tr, x)]
def satir(k, r): return (r[1], r[2] if k in ('farsca-kelime', 'arapca-kelime') else r[-1]) # yabancı, Türkçe
def topla(o, out):
    if isinstance(o, dict):
        if o.get('ornek') and o.get('ornekTr'): out.append((o['ornekTr'], o['ornek']))
        for v in o.get('gunluk') or []: out.append((v[1], v[0]))
        for v in o.get('cumleler') or []:
            if isinstance(v, list) and len(v) > 1: out.append((v[-1], v[0]))
        for v in o.values(): topla(v, out)
    elif isinstance(o, list):
        for v in o: topla(v, out)
def alistirma(o, out): # boşluk doldurma ve cümle kurma: doğru cevap yerine konur
    for a in ('bosluk', 'kullanim'):
        for q in o.get(a) or []:
            if q.get('tr') and q['s'].count('___') == 1 and isinstance(q.get('d'), int): out.append((q['tr'], re.sub(r'\s+([.!?؟،,])', r'\1', q['s'].replace('___', q['c'][q['d']]))))
    for q in o.get('kur') or []:
        if q.get('tr') and q.get('parca'): out.append((q['tr'], ' '.join(q['parca'])))
    for q in o.get('pasajSoru') or []:
        if q.get('tr'): out.append((q['tr'], q['s']))
ARAP = re.compile('[\u0600-\u06ff]')
for no, (d, L) in enumerate(KAYNAK.items(), 1):
    ham, konusma, D, K = [], [], [], {}
    for k in L:
        for f in sorted(glob.glob(f'data/{k}/*-[0-9]*.json')):
            o = json.load(open(f, encoding='utf-8'))
            for g in o.get('diyaloglar') or []:
                R = [[r[0], *satir(k, r)] for r in g['satirlar']]
                D.append([re.sub('[^a-z0-9].*', '', os.path.basename(f)), g.get('baslikTr') or g['baslik'], g.get('durum', ''), R])
                for r in R: konusma += bol(r[2], r[1])
            for w in o.get('kelimeler') or []:
                if not isinstance(w, dict) or not w.get('tr') or not w.get('k'): continue
                for t in re.split('[,;/]', re.sub(r'\([^)]*\)', '', w['tr'])):
                    t = t.strip()
                    if t and len(t.split()) <= 3 and not re.search(r'[<>=:]', t + w['k']): K.setdefault(t.lower(), [t, w['k'].strip()])
            alistirma(o, konusma); topla({a: v for a, v in o.items() if a != 'diyaloglar'}, ham)
    ham = konusma + ham
    gor = {p[0].lower() for _, C in konu for p in C} | {p[0].lower() for p in turet}; c = []
    for tr, x in ham:
        if not (isinstance(tr, str) and isinstance(x, str)): continue
        tr, x = tr.strip(), x.strip()
        if not tr or not x or len(tr.split()) > 12 or re.search(r'[()\[\]<>_﴿﴾{}/=→*«»“”"]', tr + x) or tr.lower() in gor: continue
        if tr[-1] not in '.!?…' or ARAP.search(tr) or (d != 'en') != bool(ARAP.search(x)): continue
        gor.add(tr.lower()); c.append([tr, x])
    v = {'k': [[a, [[p[0], p[no]] for p in C]] for a, C in konu], 's': [[p[0], p[no]] for p in turet], 'c': c, 'w': [w for a, w in K.items() if a not in gor]}
    y = f'data/tercuman/{d}.json'; open(y, 'w', encoding='utf-8').write(json.dumps(v, ensure_ascii=False, separators=(',', ':')))
    D.sort(key=lambda g: ['elifba', 'a0', 'a1', 'a2', 'b1', 'b2', 'c1', 'c2'].index(g[0]) if g[0] in ('a0', 'a1', 'a2', 'b1', 'b2', 'c1', 'c2') else 0)
    z = f'data/tercuman/diyalog-{d}.json'; open(z, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, separators=(',', ':')))
    print(d, 'diyalog', len(D), 'satır', sum(len(g[3]) for g in D), os.path.getsize(z) // 1024, 'KB · kelime', len(v['w']), '·', 'yolculuk', sum(len(C) for _, C in konu), 'kalıptan', len(turet), 'uygulamadan', len(c), os.path.getsize(y) // 1024, 'KB')
