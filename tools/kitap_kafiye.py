"""el-Kâfiye kitabı: tools/kafiye1.txt … → data/kitap/kafiye.json. Metin, data/medreseler/metin/kafiye.json (Şâmile 122234) ile harf harf (harekesiz) karşılaştırılır.
Harekeyi ve tercümeyi el-Mihrâb yazmıştır. Kullanım:  python3 tools/kitap_kafiye.py"""
import json, re, glob, difflib, random
D = json.load(open('data/medreseler/metin/kafiye.json', encoding='utf8'))
SON = {1: 19, 2: 39, 3: 46, 4: 71, 5: 200}     # kaçıncı kaynak dosyası hangi bölüme kadar
DUZ = {}   # «فرزانة→فرازنة», «شاد→شاذ» kaynak dosyada düzeltildi (Câmî metniyle doğrulandı)
def sk(s):
    s = re.sub(r'[\u064b-\u0670ـ]', '', s); s = re.sub('[أإآٱ]', 'ا', s)
    s = re.sub(r'\[[^\]]*\]', '', s); return re.findall(r'[\u0621-\u064a]+', s)
B, cur, n = [], None, 0
for y in sorted(glob.glob('tools/kafiye[0-9].txt')):
    for no, l in enumerate(open(y, encoding='utf8'), 1):
        l = l.strip()
        if not l or l[0] == '#' and l[:2] != '##': continue
        if l[:2] == '##': a, t = [x.strip() for x in l[2:].split('|')]; cur = {'b': a, 'tr_b': t, 'p': [], 'tr': [], '_s': []}; B.append(cur)
        elif l[:2] == 'p:': cur['p'].append(l[2:].strip())
        elif l[:2] == 't:': cur['tr'].append(l[2:].strip())
        elif l[:2] == 's:':
            q, _, z = l[2:].partition('||'); q = [x.strip() for x in q.split('|')]; cur['_s'].append((q[0], q[1:], z.strip()))
        else: raise SystemExit(f'{y}:{no}: {l[:40]}')
    n += 1
for b in B: assert len(b['p']) == len(b['tr']), b['b']
kay = ' '.join(p for t, ps in D[:SON[n] + 1] for p in ps)
for a, c in DUZ.items(): kay = kay.replace(a, c)
A, C = sk(kay), sk(' '.join(p for b in B for p in b['p']))
f = [(o, ' '.join(A[i:j]), ' '.join(C[k:l])) for o, i, j, k, l in difflib.SequenceMatcher(None, A, C, autojunk=False).get_opcodes() if o != 'equal']
print(len(A), 'kelime; fark', len(f)); [print('  ', x) for x in f]
Q = []
for i, b in enumerate(B):
    for s, k, a in b.pop('_s'):
        o = k[:]; random.Random(s).shuffle(o); Q.append({'b': i, 's': s, 'k': o, 'd': o.index(k[0]), 'a': a})
json.dump({'id': 'kafiye', 'baslik': 'الكافية', 'kaynak': 'İbnü’l-Hâcib (ö. 646/1249) · Şâmile 122234; hareke ve tercüme: el-Mihrâb', 'bolumler': B, 'sorular': Q}, open('data/kitap/kafiye.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
print(len(B), 'bölüm', sum(len(b['p']) for b in B), 'paragraf', len(Q), 'soru')
