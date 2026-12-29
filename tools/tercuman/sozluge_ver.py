"""Tercüman'ın ve ders ünitelerinin kelimelerini üç dilin sözlüğüne, cümlelerini "Metinden örnek" bölümüne verir.
Var olan madde ve örnek değiştirilmez, yalnız eklenir. Çalıştırma: python3 tools/tercuman/sozluge_ver.py (derle.py ve ek.py'den sonra)"""
import glob, json, os, re, subprocess, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
J = lambda f: json.load(open(f, encoding='utf-8'))
def yazj(f, o): open(f, 'w', encoding='utf-8').write(json.dumps(o, ensure_ascii=False, separators=(',', ':')))
HR = re.compile('[\u064b-\u065f\u0670\u0640]')
def onorm(w, d): # sozluk.html > onorm ile aynı
    if d == 'en':
        w = re.sub(r"^['\".,!?;:]+|['\".,!?;:]+$", '', w.lower().strip()); return w[:-2] if w.endswith("'s") else w
    w = HR.sub('', re.sub(r'[«»،.؟!:؛()\-"]', '', w)).strip()
    if d == 'ar': return re.sub('[إأآٱ]', 'ا', w).replace('ى', 'ي')
    return w.replace('ي', 'ی').replace('ك', 'ک').replace('\u200c', '')
SATIR, sinif = {}, ''
for q in [*open('tools/tercuman/kelime.txt', encoding='utf-8'), *open('tools/tercuman/turet.txt', encoding='utf-8')]:
    q = q.strip()
    if q.startswith('#'): sinif = q[2:].split(':')[0]; continue
    if q: SATIR.setdefault(sinif, []).append([x.strip() for x in q.split('|')])
kucuk = lambda t: {'I': 'ı', 'İ': 'i'}.get(t[0], t[0].lower()) + t[1:]
def yalin(a, bel): # yazıma uygun yalın hâl
    if '~' in a: a = a.split('~')[0 if bel else 1]
    return re.sub('[\u064b-\u0650]$', '', a.replace('*', ''))
KEL = []
for s in ('şey', 'kişi'): KEL += [(kucuk(t), yalin(a, 0), f, i) for t, a, f, i in SATIR[s]]
KEL += [(kucuk(t), yalin(a, 1), f, i) for t, e, a, f, i in SATIR['yer'] if not re.match("(Harem|Kâbe|Arafat|Mina|Müzdelife|Kuba|Uhud|Hira|Cennet|Türk)", t)]
KEL += [(t, yalin(a, 0), f, i) for t, a, f, i in SATIR['sıfat'] + SATIR['meslek'] if '~' not in a]
KEL += [(kucuk(t), a.replace('*', ''), f, i) for t, a, f, i in SATIR['renk']]
no = {'ar': 1, 'fa': 2, 'en': 3}; DOSYA = {'ar': 'ar_22', 'fa': 'fa_90', 'en': 'en_90'}
KAY = {'ar': ['arapca-kelime', 'arapca-ders'], 'fa': ['farsca-kelime', 'farsca-ders'], 'en': ['ingilizce-kelime', 'ingilizce']}
hrk = J('data/roman/hareke_ar.json')
for d in no:
    y = f'tools/roman/sozluk/{DOSYA[d]}.txt'; S = J(f'data/roman/sozluk_{d}.json'); var = {onorm(k, d) for k in S}; yeni = {}
    if os.path.exists(y): var -= {onorm(l.split('=')[0].replace('_', '\u200c'), d) for l in open(y, encoding='utf-8') if '=' in l and l[0] != '#'}
    def ver(x, tr):
        x = re.sub(r'^(a|an|the) ', '', x) if d == 'en' else x; x = re.sub(r'\s+', ' ', x).strip(); n = onorm(x, d); tr = tr.strip()
        if not n or n in var or n in yeni or len(x.split()) > 3 or re.search(r'[=()/,،…]', x) or not tr or '=' in tr or len(tr) > 80: return
        yeni[n] = (x if d == 'en' else HR.sub('', x), tr); 
        if d == 'ar' and HR.search(x): hrk.setdefault(HR.sub('', x), re.sub('[\u064b-\u0650]$', '', x))
    for k in KAY[d]:
        for f in sorted(glob.glob(f'data/{k}/*-[0-9]*.json')):
            for w in J(f).get('kelimeler') or []:
                if isinstance(w, dict) and w.get('k') and w.get('tr'): ver(w['k'], w['tr'])
    for w in KEL: ver(w[no[d]], w[0])
    open(y, 'w', encoding='utf-8').write('# Ders ve kelime üniteleri ile Tercüman kelimeleri (tools/tercuman/sozluge_ver.py üretir)\n' + ''.join(f'{a.replace(chr(0x200c), "_") if d != "en" else a}={b}\n' for a, b in yeni.values()))
    print(subprocess.run([sys.executable, 'tools/roman/sozluk_ekle.py', y], capture_output=True, text=True, check=True).stdout.strip())
    # örnek cümleler
    O = J(f'data/roman/ornek_{d}.json'); S = J(f'data/roman/sozluk_{d}.json'); A = J(f'tools/tercuman/.ara/{d}.json'); E = J(f'tools/tercuman/.ara/ek-{d}.json')
    BAS = ['Tercüman cümleleri', 'Ders ve kelime ünitelerimiz', 'Hikâye ve okuma metinlerimiz']
    for b in BAS:
        if b not in O['k']: O['k'].append(b)
    lazim = {onorm(k, d) for k in S if ' ' not in k} - set(O['w']); aday = {}
    HAV = [(c, 1) for c in A['c']] + [(c, 2) for c in E['h']] + [(c, 0) for g in A['k'] + A['s'] for c in g[1]]
    for (tr, x), b in HAV:
        W = x.split()
        if not 3 <= len(W) <= 13 or '{n}' in x: continue
        puan = abs(len(W) - 6) + (0, -1, 1)[b] # kısa ama bağlamı belli cümle öne
        for w in {onorm(t, d) for t in re.findall(r"[A-Za-z'’-]+" if d == 'en' else '[\u0600-\u06ff\u200c]+', x)} & lazim:
            if w not in aday or puan < aday[w][0]: aday[w] = (puan, x, tr, b)
    yer = {c[0]: i for i, c in enumerate(O['s'])}; n0 = len(O['s'])
    for w, (p, x, tr, b) in aday.items():
        if x not in yer: yer[x] = len(O['s']); O['s'].append([x, tr, O['k'].index(BAS[b])])
        O['w'][w] = yer[x]
    yazj(f'data/roman/ornek_{d}.json', O); print(d, 'örnekli kelime +', len(aday), 'yeni örnek cümle', len(O['s']) - n0, os.path.getsize(f'data/roman/ornek_{d}.json') // 1024, 'KB')
yazj('data/roman/hareke_ar.json', hrk)
