"""Tercüman'ın cümle verisi: kalip.txt (elle yazılan yolculuk cümleleri) + uygulamadaki kelime ve derslerin Türkçesi hazır kısa cümleleri.
Çıktı: data/tercuman/{ar,fa,en}.json  {k:[[konu,[[tr,x],...]],...], c:[[tr,x],...]}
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
for s in open('tools/tercuman/kelime.txt', encoding='utf-8'):
    s = s.strip()
    if s.startswith('#'): sinif = s[2:].split(':')[0]; continue
    if not s: continue
    p = [x.strip() for x in s.split('|')]
    if sinif == 'yer':
        t, e, a, f, i = p; assert len(p) == 5
        turet += [[f'{t} nerede?', f'أَيْنَ {har(a, 0)}؟', f'{f} کجاست؟', f'Where is {i}?'],
                  [f'{e} gitmek istiyorum.', f'أُرِيدُ الذَّهَابَ إِلَى {har(a, 2)}.', f'می‌خواهم به {f} بروم.', f'I want to go to {i}.'],
                  [f'{e} nasıl giderim?', f'كَيْفَ أَذْهَبُ إِلَى {har(a, 2)}؟', f'چطور به {f} بروم؟', f'How do I get to {i}?'],
                  [f'{t} uzak mı?', ('هَلِ ' if a.startswith('ال') else 'هَلْ ') + har(a, 0) + (' بَعِيدَةٌ؟' if 'ة*' in a or t in ('Arafat', 'Müzdelife', 'Mina') else ' بَعِيدٌ؟'), f'{f} دور است؟', f'Is {i} far?']]
    else:
        t, a, f, i = p
        turet += [[f'{t} istiyorum.', f'أُرِيدُ {ten(a, 1)}.', f'{f} می‌خواهم.', f'I want {i}.'],
                  [f'{t} var mı?', f'هَلْ عِنْدَكُمْ {ten(a, 0)}؟', f'{f} دارید؟', f'Do you have {i}?'],
                  [f'{t} lazım.', f'أَحْتَاجُ إِلَى {ten(a, 2)}.', f'{f} لازم دارم.', f'I need {i}.']]
var = {p[0].lower() for _, C in konu for p in C}; turet = [p for p in turet if p[0].lower() not in var]
KAYNAK = {'ar': ['arapca-kelime', 'arapca-ders'], 'fa': ['farsca-kelime', 'farsca-ders'], 'en': ['ingilizce-kelime', 'ingilizce']}
def topla(o, out):
    if isinstance(o, dict):
        if o.get('ornek') and o.get('ornekTr'): out.append((o['ornekTr'], o['ornek']))
        for v in o.get('gunluk') or []: out.append((v[1], v[0]))
        for v in o.get('cumleler') or []:
            if isinstance(v, list) and len(v) > 1: out.append((v[-1], v[0]))
        for v in o.values(): topla(v, out)
    elif isinstance(o, list):
        for v in o: topla(v, out)
ARAP = re.compile('[\u0600-\u06ff]')
for no, (d, L) in enumerate(KAYNAK.items(), 1):
    ham = []
    for k in L:
        for f in sorted(glob.glob(f'data/{k}/*.json')): topla(json.load(open(f, encoding='utf-8')), ham)
    gor = {p[0].lower() for _, C in konu for p in C} | {p[0].lower() for p in turet}; c = []
    for tr, x in ham:
        if not (isinstance(tr, str) and isinstance(x, str)): continue
        tr, x = tr.strip(), x.strip()
        if not tr or not x or len(tr.split()) > 9 or re.search(r'[()\[\]<>_﴿﴾{}/=→*]', tr + x) or tr.lower() in gor: continue
        if tr[-1] not in '.!?…' or ARAP.search(tr) or (d != 'en') != bool(ARAP.search(x)): continue
        gor.add(tr.lower()); c.append([tr, x])
    v = {'k': [[a, [[p[0], p[no]] for p in C]] for a, C in konu], 's': [[p[0], p[no]] for p in turet], 'c': c}
    y = f'data/tercuman/{d}.json'; open(y, 'w', encoding='utf-8').write(json.dumps(v, ensure_ascii=False, separators=(',', ':')))
    print(d, 'yolculuk', sum(len(C) for _, C in konu), 'kalıptan', len(turet), 'uygulamadan', len(c), os.path.getsize(y) // 1024, 'KB')
