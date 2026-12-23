"""Şerh metnini (satır önekli düz metin) data/kitap/serh/<id>.json'a çevirir.
Kullanım (tools/calisma içinden):  python3 serh.py emsile serh_emsile.txt [ek.txt …]

Biçim:
  @@ anahtar          Emsile'de bölüm anahtarı (mazi, muz …, muhtelife); kitaplarda "bölüm.paragraf" (0'dan)
  k:  paragraf        konu izahı ve müellifin maksadı
  kd: madde           sarf kâidesi
  is: madde           istisna / şâz
  th: kelime | aslî | zâid | bâb | kısım | not
  tb: başlık          ardından "| a | b | c" satırları (ilk satır başlık)
  kt: madde           kontrol bekleyen bilgi
  sb: / mi: / ht: / ns:  sebebi · adım adım misal · sık yapılan hata · i‘râb yaparken nasıl söylenir (Kavâid'den itibaren)
  ir: [s:a | · h:bukhari | · ş |] cümle [~~ meâl]   (nahiv; h: hadis kitabı, ş: şâhid beyti) tam i‘râb edilecek cümle; künye varsa Kur’an (irab.py morph ile denetler)
  i:  kelime | görevi | i‘râbı | alâmeti | âmili [| not]   (ir: altındaki her kelime/parça)
  #  yorum
Kitaplarda her paragrafın şerhi olup olmadığı denetlenir.
"""
import json, sys, os, re
NAHIV = {'avamil', 'birgivi', 'izhar', 'zuruf', 'kavaid', 'ajurrumiyye', 'katr', 'serhkatr', 'kafiye'}
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../')

def oku(yollar):
    D, cur, tb = {}, None, None
    for yol in yollar:
        for n, sat in enumerate(open(yol, encoding='utf8'), 1):
            s = sat.rstrip('\n').strip()
            if not s or s.startswith('#'): continue
            if s.startswith('@@'):
                cur = D.setdefault(s[2:].strip(), {}); tb = None; continue
            if cur is None: raise SystemExit(f'{yol}:{n}: @@ yok')
            if s.startswith('|'):
                if tb is None: raise SystemExit(f'{yol}:{n}: tb: başlığı yok')
                tb['t'].append([c.strip() for c in s.strip('|').split('|')]); continue
            m = re.match(r'(kd|k|sb|mi|is|ht|ns|th|tb|kt|ir|i):\s*(.*)', s)
            if not m: raise SystemExit(f'{yol}:{n}: tanınmayan satır: {s[:60]}')
            t, v = m.groups()
            if t == 'th':
                p = [x.strip() for x in v.split('|')]
                if len(p) < 5: raise SystemExit(f'{yol}:{n}: th en az 5 alan ister')
                cur.setdefault('th', []).append(p[:6])
            elif t == 'ir':
                import irab
                cur.setdefault('ir', []).append(irab.bas(v)); tb = None
            elif t == 'i':
                if not cur.get('ir'): raise SystemExit(f'{yol}:{n}: i: satırından önce ir: yok')
                p = [x.strip() for x in v.split('|')]
                if len(p) < 5: raise SystemExit(f'{yol}:{n}: i: en az 5 alan ister (kelime|görev|i‘râb|alâmet|âmil)')
                cur['ir'][-1]['k'].append(p[:6])
            elif t == 'tb':
                tb = {'b': v, 't': []}; cur.setdefault('tb', []).append(tb)
            else:
                tb = None; cur.setdefault(t, []).append(v)
    for k, S in D.items():
        for T in S.get('tb', []):
            w = {len(r) for r in T['t']}
            if len(w) != 1: raise SystemExit(f'{k}: tablo sütun sayıları farklı: {T["b"]}')
        if '«' in json.dumps(S, ensure_ascii=False) and json.dumps(S, ensure_ascii=False).count('«') != json.dumps(S, ensure_ascii=False).count('»'):
            raise SystemExit(f'{k}: « » sayısı eşit değil')
    return D

if __name__ == '__main__':
    id_, yollar = sys.argv[1], sys.argv[2:]
    D = oku(yollar)
    if any(S.get('ir') for S in D.values()):
        import irab
        U, nq = irab.denetle([(f'{k}#{i}', C) for k, S in D.items() for i, C in enumerate(S.get('ir', []))])
        print(f'i‘râb denetimi: {sum(len(S.get("ir", [])) for S in D.values())} cümle, {nq} Kur’an; {len(U)} uyarı')
        for u in U: print('  ⚠', u)
    if id_ == 'emsile':
        out = D
    else:
        B = json.load(open(f'{K}data/kitap/{id_}.json', encoding='utf8'))['bolumler']
        out = {'b': [[None] * len(b['p']) for b in B]}
        if id_ in NAHIV: out['tur'] = 'nahiv'
        for k, S in D.items():
            bi, pi = map(int, k.split('.'))
            out['b'][bi][pi] = S
        eks = [f'{i}.{j}' for i, b in enumerate(out['b']) for j, x in enumerate(b) if x is None]
        if eks: print('Şerhi olmayan paragraflar:', ' '.join(eks))
    if any(S.get('ir') for S in D.values()):
        import kuran
        for S in D.values():
            for C in S.get('ir', []):
                if C['q']: a, b = map(int, C['q'].split(':')); C['qa'] = f'{kuran.SURE[a]} {a}/{b}'
    os.makedirs(f'{K}data/kitap/serh', exist_ok=True)
    json.dump(out, open(f'{K}data/kitap/serh/{id_}.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    n = len(D); print(f'{id_}: {n} şerh, {os.path.getsize(f"{K}data/kitap/serh/{id_}.json") // 1024} KB')
