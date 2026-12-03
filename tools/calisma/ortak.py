"""Çalışma kitabı üreticilerinin ortak araçları (tools/calisma içinden çalıştırılır)."""
import json, subprocess, os, random, re
import kuran as Q
D = os.path.dirname(os.path.abspath(__file__))
SIGA = [None, 'Müfred müzekker gâib', 'Tesniye müzekker gâib', 'Cem‘-i müzekker gâib', 'Müfred müennes gâibe', 'Tesniye müennes gâibe', 'Cem‘-i müennes gâibe',
        'Müfred müzekker muhâtab', 'Tesniye müzekker muhâtab', 'Cem‘-i müzekker muhâtab', 'Müfred müennes muhâtaba', 'Tesniye müennes muhâtaba', 'Cem‘-i müennes muhâtaba',
        'Nefs-i mütekellim vahdehû', 'Nefs-i mütekellim ma‘a’l-gayr']
BABAD = [None, 'Nasara', 'Daraba', 'Fetaha', 'Alime', 'Hasibe', 'Kerume']
BABAR = [None, 'نَصَرَ يَنْصُرُ', 'ضَرَبَ يَضْرِبُ', 'فَتَحَ يَفْتَحُ', 'عَلِمَ يَعْلَمُ', 'حَسِبَ يَحْسِبُ', 'كَرُمَ يَكْرُمُ']
KISI = {'3MS': 1, '3MD': 2, '3MP': 3, '3FS': 4, '3FD': 5, '3FP': 6, '2MS': 7, '2MP': 9, '2FS': 10, '2FP': 12, '1S': 13, '1P': 14}
HAR = re.compile('[ً-ْٰ]')

_M = {}
def motor(pairs):
    """[(kök, bâb)] → {(kök,bâb): {'sec': {key: section}, 'mh': [...]}}"""
    need = [p for p in pairs if p not in _M]
    if need:
        out = json.loads(subprocess.run(['node', os.path.join(D, 'motor.js'), json.dumps(need, ensure_ascii=False)], capture_output=True, text=True, check=True).stdout)
        for k, v in out.items():
            r, b = k.split('|'); _M[(r, int(b))] = {'sec': {s['key']: s for s in v['sec']}, 'liste': v['sec'], 'mh': v['mh']}
    return {p: _M[p] for p in pairs}
def sec(kok, bab, key): return motor([(kok, bab)])[(kok, bab)]['sec'].get(key)
def satir_ad(r): return SIGA[r['si']] if r.get('si') else r['lbl']
def satir_k(r): return r['si'] if r.get('si') else r['lbl']
def tekil_satirlar(s):
    """lafzı bölüm içinde tek olan satırlar"""
    say = {}
    for r in s['rows']: say[r['f']] = say.get(r['f'], 0) + 1
    return [r for r in s['rows'] if say[r['f']] == 1]

def cekim(baslik, kok, bab, key, bos, yon=None):
    e = {"tip": "cekim", "baslik": baslik, "kok": kok, "bab": bab, "bolum": key, "bos": bos}
    if yon: e["yon"] = yon
    return e
def sec_secenek(dogru, havuz, n, rnd):
    d = [x for x in dict.fromkeys(havuz) if x != dogru]; rnd.shuffle(d)
    ops = [dogru] + d[:n - 1]; rnd.shuffle(ops); return ops, ops.index(dogru)
def alan(ad, dogru, havuz, rnd, n=4):
    ops, d = sec_secenek(dogru, havuz, n, rnd); return [ad, ops, d]

def ayet_ornekleri(kosul, n, atla=()):
    return Q.bul(kosul, n=n, atla=atla)
def sound(root): return root and len(root) == 3 and not set(root) & set('اأإآءؤئوىي') and root[1] != root[2]
def vtag(w):
    """kelimedeki fiil parçası ve etiketleri; önündeki edatlar"""
    seg, t = Q.fiil(w)
    if not seg: return None, None
    return seg, t
def onek(w, lem):  # aynı kelimede ön ek (ör. lâm-ı emr)
    return any(s[1] == 'P' and ('LEM:' + lem) in s[2] and 'PREF' in s[2] for s in w[5])
def onceki(w, lem, tur='NEG'):
    return bool(w[6]) and any(s[1] == 'P' and tur in s[2] and ('LEM:' + lem) in s[2] for s in w[6])
def ek_var(w, tag): return any(tag in s[2] for s in w[5])
def anlam(w): return w[4] if w[4] and w[4] != '-' else ''

def kloz_satir(rows, i, gen=3):
    """Emsile tablosundan boşluklu satır: i. sîga boş"""
    a = max(0, i - gen); b = min(len(rows), i + gen + 1)
    parca = [('___' if j == i else rows[j]['f']) for j in range(a, b)]
    return {"s": ' ، '.join(parca), "c": rows[i]['f']}

def yaz(id_, C):
    p = os.path.join(D, f'../../data/kitap/calisma/{id_}.json')
    json.dump(C, open(p, 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    sor = lambda e: e['tip'] not in ('bilgi', 'ornek', 'ara')
    madde = 0
    for U in C['uniteler']:
        for e in U['etkinlik']:
            if not sor(e): continue
            madde += len(e.get('maddeler') or e.get('ciftler') or e.get('satirlar', [[]])[1:] or ([1] * (len(e['bos']) if isinstance(e.get('bos'), list) else 14)) or [1])
    print(f'{id_}: {len(C["uniteler"])} ünite, ~{madde} madde, {os.path.getsize(p) // 1024} KB')
