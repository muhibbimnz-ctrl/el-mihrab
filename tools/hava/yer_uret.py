"""Hava durumu sayfasının yer listesini üretir (data/hava/ilce.json, tum.json, il/<plaka>.json).
Girdi (depoda durmaz):
  1) npm turkey-neighbourhoods (MIT): src/data/neighbourhoodsByDistrictAndCityCode.json
  2) npm all-the-cities (GeoNames, CC BY 4.0) içinden Türkiye: [[ad, il kodu, tür, nüfus, [boylam, enlem]], ...]
Kullanım: python3 tools/hava/yer_uret.py <1.json> <iller.json> <2.json>
ilce.json: [[plaka, il, enlem, boylam, [[ilçe, enlem, boylam], ...]], ...]   (yer bulunamazsa enlem/boylam 0)
tum.json: il ve ilçe sırasıyla aynı düzende; il/<plaka>.json: yalnız o ilin ilçeleri. Her ilçe tek metin, satır satır:
          "Ad|tür|enlem,boylam|bağlı olduğu köy"  tür: k köy, m mahalle, b belde, y diğer; bilinmeyen alan boş """
import json, re, sys, os
N = json.load(open(sys.argv[1])); IL = json.load(open(sys.argv[2])); G = json.load(open(sys.argv[3]))
KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'hava')
def kucuk(s): return s.replace('I', 'ı').replace('İ', 'i').lower()
def buyuk1(w): return ({'i': 'İ', 'ı': 'I'}.get(w[0], w[0].upper()) + w[1:]) if w else w
def ad(s): return re.sub(r'(^|[\s\-/.])(\S)', lambda m: m[1] + buyuk1(m[2]), kucuk(s.strip()))
def nz(s):
    s = kucuk(s)
    for a, b in zip('çğıöşüâîû', 'cgiosuaiu'): s = s.replace(a, b)
    return re.sub('[^a-z0-9]', '', s)
def anahtar(s): return ['abcçdefgğhıijklmnoöprsştuüvyz'.find({'â': 'a', 'î': 'i', 'û': 'u'}.get(c, c)) for c in kucuk(s)]
KOD2 = {'69': '29', '82': '18'}  # Gümüşhane, Çankırı (GeoNames'te İngilizce yazılmış)
# GeoNames il kodu -> plaka (il merkezinin adından)
ilad = {nz(v): k for k, v in IL.items()}; ek = {'icel': 'mersin', 'afyon': 'afyonkarahisar', 'maras': 'kahramanmaras', 'urfa': 'sanliurfa', 'izmit': 'kocaeli', 'adapazari': 'sakarya', 'antakya': 'hatay'}
kod, merkez = {}, {}
for a, c, t, n, (lo, la) in G:
    if t in ('PPLA', 'PPLC'):
        p = KOD2.get(c) or ilad.get(nz(a)) or ilad.get(ek.get(nz(a), ''))
        if p: kod[c] = p; merkez[p] = (round(la, 4), round(lo, 4))
        else: print('il eşleşmedi', a, c)
yer = {}
for a, c, t, n, (lo, la) in sorted(G, key=lambda x: (x[2] not in ('PPLA', 'PPLA2'), -x[3])):
    if c in kod: yer.setdefault((kod[c], nz(a)), (round(la, 4), round(lo, 4)))
def satir(p, i, a, t, bag): return f'{a}|{t}||{bag}'.rstrip('|') if bag else f'{a}|{t}'
# GeoNames'te bulunmayan ilçe merkezleri: OpenStreetMap'ten bir kez alınıp burada saklanır (ODbL)
EKF = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ilce-ek.json'); EK = json.load(open(EKF)) if os.path.exists(EKF) else {}
C, Y, bos, say = [], [], [], 0
for p in sorted(N):
    il, S, YS = IL[p], [], []; m = merkez.get(p, (0, 0))
    for i in sorted(N[p], key=anahtar):
        k = m if nz(i) == 'merkez' or nz(i) == nz(il) else yer.get((p, nz(i)), (0, 0))
        if not k[0]: k = tuple(EK.get(i + '/' + il, (0, 0)))
        if not k[0]: bos.append(i + '/' + il)
        S.append([i, *k]); L = {}
        for x in N[p][i]:
            u = re.match(r'^(.*?)(?:\s*\((.*?)\)?\s*(?:osb)?)?$', x.strip()); bas, par = u[1], u[2] or ''
            def coz(s):
                s = s.strip()
                for r, t in ((r'\s+Köyü$|\s+Köy$', 'k'), (r'\s+Beldesi$', 'b'), (r'\s+Mah$', 'm')):
                    if re.search(r, s, re.I): return ad(re.sub(r, '', s, flags=re.I)), t
                return ad(s), 'y'
            b, t = coz(bas)
            if par:
                q, qt = coz(par); L.setdefault((q, qt, ''), 1)
                if re.search(r'(^|\s)Merkez$', b) or nz(b) == nz(q): continue
                L.setdefault((b, t, q), 1)
            else: L.setdefault((b, t, ''), 1)
        R = sorted(L, key=lambda z: (anahtar(z[0]), z[2])); say += len(R)
        YS.append('\n'.join(satir(p, i, *z) for z in R))
    C.append([p, il, *m, S]); Y.append(YS)
json.dump(C, open(os.path.join(KOK, 'ilce.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(Y, open(os.path.join(KOK, 'tum.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
os.makedirs(os.path.join(KOK, 'il'), exist_ok=True)
for c, y in zip(C, Y): json.dump(y, open(os.path.join(KOK, 'il', c[0] + '.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print('il', len(C), 'ilçe', sum(len(x[4]) for x in C), 'yer', say, 'merkezi olmayan', len(bos), json.dumps(bos, ensure_ascii=False)); print('il merkezi yok', [x[1] for x in C if not x[2]])
