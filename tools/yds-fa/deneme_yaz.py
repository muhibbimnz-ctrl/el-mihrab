#!/usr/bin/env python3
"""Farsça YDS denemesi ekler/yeniler:  python3 tools/yds-fa/deneme_yaz.py kaynak.txt N

Bankaya yazar: data/yds-fa/banka.json  {pasajlar:{id:metin}, sorular:[…], kelime:[[fa,tr]], sozluk:{}}
Aynı N’li deneme varsa önce silinir (yeniden yazma).

Kaynak biçimi (depo dışında tutulur):
  @<Bölüm adı>                (aşağıdaki BOLUM tablosundaki adlardan biri; sıra ÖSYM sırasıdır)
  % parça metni               (cloze/okuma parçası; ' // ' = yeni satır). Sonraki sorular bu parçaya bağlanır; "%-" ya da yeni "@" ile biter
  z | soru kökü               (z: 1 kolay, 2 orta, 3 zor; ' // ' = yeni satır. Çeviri, diyalog ve anlamı bozan sorularında
                               ilk satır yönerge, kalanı metindir)
  - şık || bu şıkkın neden doğru/yanlış olduğu      (5 kez)
  = doğru harf (A–E)
  > genel açıklama
  @kelime                     (isteğe bağlı) altında satır satır:  فارسی = Türkçe
Yazım: '¦' nim-fasıla (ZWNJ, U+200C) yerine yazılır; Arapça ي/ك/ى otomatik Farsça ی/ک olur.

Denetler: dağılım (6-10-10-10-6-20-5-4-4-5), okuma 5 parça × 4 soru, cloze 2 × 5, kolay ≤ %10, zor ≥ %65,
her yanlış şık açıklaması ≥ 15 harf, şık açıklamalarında harf atfı yok. Doğru şıkları her harfte 16’ya dengeler
(anlamı bozan sorularında şıklar I–V sırasında sabit kalır, öbürleri ona göre dizilir).
"""
import json, os, re, sys, random, collections

KOK = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BANKA = os.path.join(KOK, 'data', 'yds-fa', 'banka.json')
BOLUM = {'Kelime Bilgisi': 'kelime', 'Dil Bilgisi': 'gramer', 'Parçada Boşluk (Cloze)': 'cloze', 'Cümle Tamamlama': 'tamamlama',
         'Çeviri': 'ceviri', 'Okuma': 'paragraf', 'Diyalog Tamamlama': 'diyalog', 'Anlamca En Yakın Cümle': 'yakin',
         'Paragraf Tamamlama': 'bosluk', 'Anlam Bütünlüğünü Bozan Cümle': 'bozan'}
DAG = {'kelime': 6, 'gramer': 10, 'cloze': 10, 'tamamlama': 10, 'ceviri': 6, 'paragraf': 20, 'diyalog': 5, 'yakin': 4, 'bosluk': 4, 'bozan': 5}
ROMA = ['I', 'II', 'III', 'IV', 'V']


def fa(x):
    return x.replace('¦', '‌').replace('ي', 'ی').replace('ك', 'ک').replace('ى', 'ی')


def oku(yol, n):
    S, P, K = [], {}, []
    tip = None; par = None; q = None; kel = False; say = collections.Counter()
    for no, ln in enumerate(open(yol, encoding='utf-8').read().split('\n'), 1):
        ln = ln.rstrip()
        if not ln.strip(): continue
        if ln.startswith('@'):
            ad = ln[1:].strip(); par = None
            if ad == 'kelime': kel = True; continue
            kel = False; tip = BOLUM[ad]; continue
        if kel:
            a, b = ln.split(' = ', 1); K.append([fa(a.strip()), b.strip()]); continue
        if ln.startswith('%-'): par = None; continue
        if ln.startswith('% '):
            kisa = {'cloze': 'c', 'paragraf': 'p'}.get(tip, 'x'); say[kisa] += 1
            par = f'f{n}_{kisa}{say[kisa]}'; P[par] = fa(ln[2:].strip().replace(' // ', '\n')); continue
        m = re.match(r'^([123])\s*\|\s*(.*)$', ln)
        if m:
            q = {'tip': tip, 'z': int(m.group(1)), 'q': fa(m.group(2).replace(' // ', '\n')), 'k': [], 'ac': [], 'dn': n}
            if par: q['p'] = par
            S.append(q); continue
        if ln.startswith('- '):
            o, a = ln[2:].split(' || ', 1); q['k'].append(fa(o.strip())); q['ac'].append(fa(a.strip())); continue
        if ln.startswith('= '): q['d'] = 'ABCDE'.index(ln[2:].strip()); continue
        if ln.startswith('> '): q['a'] = fa(ln[2:].strip()); continue
        raise SystemExit(f'{no}: anlaşılmadı: {ln[:60]}')
    return S, P, K


def main():
    src, n = sys.argv[1], int(sys.argv[2])
    S, P, K = oku(src, n)
    hata = []
    c = collections.Counter(q['tip'] for q in S)
    if dict(c) != DAG: hata.append(f'dağılım {dict(c)}')
    pc = collections.Counter(q.get('p') for q in S if q['tip'] == 'paragraf')
    if sorted(pc.values()) != [4] * 5: hata.append(f'okuma parçaları {dict(pc)}')
    cc = collections.Counter(q.get('p') for q in S if q['tip'] == 'cloze')
    if sorted(cc.values()) != [5, 5]: hata.append(f'cloze {dict(cc)}')
    z = collections.Counter(q['z'] for q in S)
    if z[1] > 8: hata.append('kolay fazla')
    if z[3] < 52: hata.append(f'zor az {z[3]}')
    for i, q in enumerate(S):
        if len(q['k']) != 5 or len(set(q['k'])) != 5: hata.append(f'{i+1}: şık')
        if any(len(a) < 15 for j, a in enumerate(q['ac']) if j != q['d']): hata.append(f'{i+1}: kısa açıklama')
        if any(re.search(r'\b[A-E]\s*(şıkkı|seçeneği|\))', a) for a in q['ac'] + [q.get('a', '')]): hata.append(f'{i+1}: harf atfı')
        if 'a' not in q: hata.append(f'{i+1}: genel açıklama yok')
    # sıra: I–V şıkları sabit
    for q in S:
        if sorted(q['k'], key=lambda x: ROMA.index(x) if x in ROMA else 9) == ROMA:
            o = sorted(range(5), key=lambda i: ROMA.index(q['k'][i])); q['sabit'] = 1
            d = q['d']; q['k'] = [q['k'][i] for i in o]; q['ac'] = [q['ac'][i] for i in o]; q['d'] = o.index(d)
    # dengele
    r = random.Random(f'yds-fa-{n}')
    cnt = collections.Counter(q['d'] for q in S if q.get('sabit'))
    for q in S:
        if q.get('sabit'): continue
        m = min(cnt[i] for i in range(5)); t = r.choice([i for i in range(5) if cnt[i] == m]); s = q['d']
        if t != s:
            for k in ('k', 'ac'): q[k][s], q[k][t] = q[k][t], q[k][s]
            q['d'] = t
        cnt[t] += 1
    for i, q in enumerate(S, 1):
        q['id'] = f'fd{n}-{i:02d}'
    B = json.load(open(BANKA, encoding='utf-8')) if os.path.exists(BANKA) else {'pasajlar': {}, 'sorular': [], 'kelime': [], 'sozluk': {}}
    B['sorular'] = [q for q in B['sorular'] if q['dn'] != n]
    B['pasajlar'] = {k: v for k, v in B['pasajlar'].items() if not k.startswith(f'f{n}_')}
    eski = {tuple(x[:1]) for x in B['kelime']}
    B['kelime'] += [x for x in K if (x[0],) not in eski]
    kok = {re.sub(r'\s+', ' ', q['q']) for q in B['sorular'] if q['tip'] in ('kelime', 'gramer', 'tamamlama', 'yakin')}
    for q in S:
        if q['tip'] in ('kelime', 'gramer', 'tamamlama', 'yakin') and re.sub(r'\s+', ' ', q['q']) in kok: hata.append(f"{q['id']}: bankada aynı kök")
    for q in S: q.pop('sabit', None)
    B['sorular'] += S; B['pasajlar'].update(P)
    B['sorular'].sort(key=lambda q: (q['dn'], q['id']))
    os.makedirs(os.path.dirname(BANKA), exist_ok=True)
    if not hata:
        json.dump(B, open(BANKA, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, separators=(',', ':'))
    dn = sorted({q['dn'] for q in B['sorular']})
    print(f'{n}. deneme: {len(S)} soru, zorluk {dict(sorted(z.items()))}, doğru şık {dict(sorted(collections.Counter("ABCDE"[q["d"]] for q in S).items()))}, kelime +{len(K)}')
    print('banka:', len(dn), 'deneme,', len(B['sorular']), 'soru,', len(B['kelime']), 'kelime' if not hata else '(YAZILMADI)')
    if hata: print('HATA:', '; '.join(hata)); sys.exit(1)


main()
