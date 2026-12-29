"""Tercüman'ın ek cümleleri ve sözlüklerle alışverişi.
1) tools/tercuman/.ara/ek-{ar,fa,en}.json {h:[[tr,x]..] kendi hikâye, okuma metni ve romanlarımız, s:[[tr,x]..] uygulamanın sözlükleri, t:[[tr,x]..] Tatoeba}
   Tatoeba: Helsinki-NLP/Tatoeba-Challenge deposundaki data/devtest (CC BY 2.0 FR, kaynak sayfada yazılır). Arapça-Farsça, İngilizcesi aynı olan cümle üzerinden de eşlenir.
2) Sözlüklere verilenler: tools/roman/sozluk/{ar_22,fa_90,en_90}.txt (yeni maddeler; sozluk_ekle.py ile eklenir) ve data/roman/ornek_*.json (örneği olmayan kelimeye bizim cümlemiz).
Çalıştırma: python3 tools/tercuman/ek.py /yol/tatoeba-challenge   (önce derle.py)"""
import collections, glob, json, os, re, subprocess, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
TAT = sys.argv[1] if len(sys.argv) > 1 else None
J = lambda f: json.load(open(f, encoding='utf-8'))
ARAP = re.compile('[\u0600-\u06ff]'); TIRNAK = re.compile(r'[()\[\]<>_﴿﴾{}/=→*«»“”"‘…|]')
BOL = re.compile(r'(?<!\bMr)(?<!\bMs)(?<!\bMrs)(?<!\bDr)(?<!\bSt)(?<=[.!?؟])\s+')
def bol(tr, x):
    A, B = BOL.split(tr.strip()), BOL.split(x.strip())
    if len(A) != len(B): return []
    for p, q in zip(A, B):
        if ('?' in p) != bool(re.search('[?؟]', q)) or not .3 < len(p) / max(1, len(re.sub('[\u064b-\u0652]', '', q))) < 3: return []
    return zip(A, B)
KAY = {'ar': ['arapca-kelime', 'arapca-ders'], 'fa': ['farsca-kelime', 'farsca-ders'], 'en': ['ingilizce-kelime', 'ingilizce']}
METIN = {'ar': 'data/modern/modern.json', 'fa': 'data/yds-fa/metinler.json', 'en': 'data/yds-en/metinler.json'}
# Uygulamaya yakışmayan ya da kişi adı taşıyan dış cümleler alınmaz
KARA = re.compile(r"\b(sex\w*|nude|naked|kiss\w*|breast\w*|beer|wine|whisky|whiskey|vodka|drunk\w*|alcohol\w*|drink(?:ing)? too|pork|bacon|ham|pig\w*|kill\w*|murder\w*|suicid\w*|gun\w*|shoot\w*|shot|rape\w*|bomb\w*|dead|corpse|hang(?:ed)? (?:him|her|my)self|hitler|nazi\w*|jew\w*|christ\w*|church\w*|jesus|bible|priest|pope|god\w*|islam\w*|muslim\w*|allah|prophet|quran|koran|relig\w*|atheis\w*|devil|hell|damn\w*|shit\w*|fuck\w*|ass|asshole|bitch\w*|bastard\w*|crap|stupid|idiot\w*|dating|girlfriend\w*|boyfriend\w*|lover\w*|gay|lesbian\w*|casino|gambl\w*|bet|poker|cigar\w*|smok\w*|drug\w*|heroin|cocaine|terror\w*|war|israel\w*|palestin\w*|kurd\w*|armenia\w*|trump|obama|erdo\w*|santa|christmas|halloween|dog meat|virgin\w*|underwear|bra|panties|toilet paper|vampire\w*|witch\w*|zombie\w*)\b", re.I)
KARATR = re.compile(r"(seks|çıplak|öp|bira|şarap|sarhoş|alkol|içki|domuz|öldür|intihar|tecavüz|hitler|nazi|yahudi|hristiyan|hıristiyan|kilise|papaz|tanrı|allah|peygamber|dinsiz|ateist|şeytan|cehennem|lanet|kahrolası|\bbok\b|piç|orospu|aptal|salak|flört|sevgili|eşcinsel|kumar|sigara|uyuşturucu|terör|savaş|israil|kürt|ermeni|tom\b|mary)", re.I)
def dis(p):
    for f in sorted(glob.glob(f'{TAT}/data/devtest/{p}/*.txt')):
        for l in open(f, encoding='utf-8'):
            c = l.rstrip('\n').split('\t')
            if len(c) >= 4: yield c[0], c[1], c[2].strip(), c[3].strip()
def cift(a, b): # hep (a dilindeki, b dilindeki) sırasıyla
    if os.path.isdir(f'{TAT}/data/devtest/{a}-{b}'): yield from dis(f'{a}-{b}')
    elif os.path.isdir(f'{TAT}/data/devtest/{b}-{a}'):
        for l1, l2, p, q in dis(f'{b}-{a}'): yield l2, l1, q, p
def temiz_en(e, enc=12):
    return 2 <= len(e.split()) <= enc and e[-1:] in '.!?' and not KARA.search(e) and not re.search(r'[0-9;:"“”()]', e) and not any(w[0].isupper() and not re.match(r"I('|\b)|(?:Arabic|Turkish|Turkey|English|Persian|Istanbul|Ankara|Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday|January|February|March|April|May|June|July|August|September|October|November|December)\b", w) for w in e.split()[1:]) and not re.match(r'(Tom|Mary|Sami|Layla|Ziri|Yanni|Mennad|Skura|Fadil|John|Ken|Dan|Linda|Bill|Jack|Jane|Mike)\b', e)
def temiz_tr(t, enc=13): return 1 <= len(t.split()) <= enc and t[-1:] in '.!?' and not KARATR.search(t) and not re.search(r'[0-9;:"“”()]', t) and not ARAP.search(t)
ENTR = {}
FREK = collections.Counter()
if TAT:
    say = collections.Counter()
    for a, b, e, t in dis('eng-tur'):
        if temiz_en(e) and temiz_tr(t) and ('?' in e) == ('?' in t): ENTR.setdefault(e, []).append(t); say.update(re.findall("[a-z']+", e.lower()))
    FREK = say
YAB = {'ar': collections.defaultdict(list), 'fa': collections.defaultdict(list)}
if TAT:
    for l1, l2, p, q in cift('ara', 'eng'):
        if l1 == 'ara': YAB['ar'][q].append(p)
    for l1, l2, p, q in cift('fas', 'eng'): YAB['fa'][q].append(p)
def sade(e): # en az bilinen kelimesinin sıklığı: yüksekse gündelik cümle
    return min(FREK[w] for w in re.findall("[a-z']+", e.lower()) or ['-'])
AR_OK = re.compile('^[\u0600-\u06ff\\s،؟.!\u200c]+$')
for d in KAY:
    ana = J(f'tools/tercuman/.ara/{d}.json'); gor = {c[0].lower() for g in ana['k'] + ana['s'] for c in g[1]} | {c[0].lower() for c in ana['c']}; h = []
    def ekle(L, tr, x, enc=16):
        tr, x = tr.strip(), x.strip()
        if not tr or not x or len(tr.split()) > enc or tr[-1] not in '.!?' or TIRNAK.search(tr + x) or tr.lower() in gor: return
        if ARAP.search(tr) or (d != 'en') != bool(ARAP.search(x)): return
        gor.add(tr.lower()); L.append([tr, x])
    for k in KAY[d]: # hikâye, okuma, pasaj, bilgi metinleri
        for f in sorted(glob.glob(f'data/{k}/*-[0-9]*.json')):
            def gez(o):
                if isinstance(o, dict):
                    for v in o.get('paragraflar') or []:
                        if isinstance(v, list) and len(v) == 2:
                            for tr, x in bol(v[1], v[0]): ekle(h, tr, x)
                    for v in o.values(): gez(v)
                elif isinstance(o, list):
                    for v in o: gez(v)
            gez(J(f))
    n1 = len(h)
    for f in sorted(glob.glob('data/roman/*.json')): # Türkçesi olan romanlar
        o = J(f) if not re.search('(sozluk|ornek|kok|hareke|beyit)_|liste', f) else None
        if not isinstance(o, dict) or o.get('dil') != d: continue
        for b in o['bolumler']:
            for c in b.get('c') or []:
                if len(c) > 1 and c[1]:
                    for tr, x in bol(c[1], c[0]) or [(c[1], c[0])]: ekle(h, tr, x)
    n2 = len(h)
    for m in J(METIN[d])['metinler']:
        if len(m[d]) == len(m['tr']):
            for x, tr in zip(m[d], m['tr']):
                for a, b in bol(tr, x): ekle(h, a, b)
    n3 = len(h); t = []
    # sözlük kelimeleri
    S = J(f'data/roman/sozluk_{d}.json'); HR = J('data/roman/hareke_ar.json') if d == 'ar' else {}; kel = {c[0].lower() for c in ana['w']}; ks = {re.sub('[\u064b-\u0652]', '', c[1]) for c in ana['w']}; s = []
    for k, v in S.items():
        if d == 'ar' and re.search('[پچژگکی]', k) or not isinstance(v, str) or re.search(r'[?:]', v) or k in ks: continue
        g = re.split('[,;/]', re.sub(r'\([^)]*\)', '', v))[0].strip()
        if g and len(g.split()) <= 3 and len(k.split()) <= 3 and not re.search(r'[.!…=]', g + k): s.append([g, HR.get(k, k)])
    if TAT:
        if d == 'en':
            aday = sorted(((sade(e) , e, T[0]) for e, T in ENTR.items()), reverse=True)
            for n, e, tr in aday:
                if len(t) >= 150000: break
                for z in ENTR[e][:2]: ekle(t, z, e)
        else:
            kod = {'ar': 'ara', 'fa': 'fas'}[d]; lehce = {'ar': ('ara',), 'fa': ('pes', 'fas')}[d]
            uygun = lambda x: AR_OK.match(x) and x[-1] in '.!؟' and 1 < len(x.split()) < 15 and not re.search('توم|تام |ماري|مری|سامي|ليلى|زيري|يهود|هتلر|مسيح|إسرائيل|اسرائیل|خمر|نبيذ|بيرة|شراب|آبجو|خنزير|خوک|جنس|قتل|كلب |الله|إله|خدا', x)
            for l1, l2, p, q in dis(f'{kod}-tur'): # doğrudan Türkçesi olanlar
                if l1 in lehce and temiz_tr(q) and uygun(p): ekle(t, q, p)
            dogru = len(t)
            for e, L in YAB[d].items(): # İngilizcesi aynı olanlar
                for x in L[:2]:
                    if e in ENTR and uygun(x) and ('?' in e) == ('؟' in x): ekle(t, ENTR[e][0], x)
            ing = len(t)
            for o in ('deu', 'fra', 'rus', 'spa', 'ita', 'epo', 'por', 'nld'): # öteki diller üzerinden: iki yanda da tek karşılığı varsa
                A, B = collections.defaultdict(set), collections.defaultdict(set)
                for l1, l2, p, q in cift(kod, o):
                    if l1 in lehce: A[q].add(p)
                for l1, l2, p, q in cift('tur', o): B[q].add(p)
                for z in sorted(A.keys() & B.keys()):
                    if len(B[z]) == 1 and len(z.split()) > 2:
                        tr = next(iter(B[z]))
                        for x in sorted(A[z])[:1]:
                            if temiz_tr(tr) and uygun(x) and ('?' in tr) == ('؟' in x): ekle(t, tr, x)
            print(d, 'doğrudan', dogru, 'İngilizceden', ing - dogru, 'öteki dillerden', len(t) - ing)
    y = f'tools/tercuman/.ara/ek-{d}.json'; open(y, 'w', encoding='utf-8').write(json.dumps({'h': h, 's': s, 't': t}, ensure_ascii=False, separators=(',', ':')))
    print(d, 'hikâye/okuma', n1, 'roman', n2 - n1, 'YDS-modern metin', n3 - n2, 'sözlük', len(s), 'dış', len(t), os.path.getsize(y) // 1024, 'KB')
