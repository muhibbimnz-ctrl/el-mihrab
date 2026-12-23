"""Nahiv çalışma kitabı üreticisi (ortak). cal_<id>.py bunu kullanır: N = Nahiv('<id>', 'Kitap adı')."""
import json, random, re, os
import kuran as Q
import irab
D = os.path.dirname(os.path.abspath(__file__))
# ---- banka ----
def banka(yol):
    B, cur = {}, None
    for n, sat in enumerate(open(yol, encoding='utf8'), 1):
        s = sat.strip()
        if not s or s.startswith('#'): continue
        if s.startswith('@@'): cur = B.setdefault(s[2:].strip(), {'ir': [], 'dn': [], 'dy': [], 'sh': [], 'mh': [], 'ed': []}); continue
        t, v = s.split(':', 1); v = v.strip()
        if t == 'ir':
            cur['ir'].append(irab.bas(v))
        elif t == 'i':
            p = [x.strip() for x in v.split('|')]
            if len(p) < 5: raise SystemExit(f'{yol}:{n}: i: 5 alan')
            cur['ir'][-1]['k'].append(p[:6])
        elif t == 'sh':
            p = [x.strip() for x in v.split('|')]; cur['sh'].append((irab.bas(p[0] + ' | ' + p[1]), p[2:]))
        elif t in ('mh', 'ed'):   # [s:a] | parça | soru | doğru | yanlış … || açıklama   (mh: cümlenin mahalli, ed: edatın mânâsı)
            v, _, ac = v.partition('||'); p = [x.strip() for x in v.split('|')]
            if len(p) < 5: raise SystemExit(f'{yol}:{n}: {t}: en az 5 alan')
            cur[t].append((irab.bas(f'{p[0]} | {p[1]}') if p[0] else irab.bas(p[1]), p[2], p[3:], ac.strip()))
        elif t == 'dn':
            p = [x.strip() for x in v.split('|')]; cur['dn'].append(p)
        elif t == 'dy':
            d = v[0] == '+'; p = [x.strip() for x in v[1:].split('|')]; cur['dy'].append((p[0], d, p[1] if len(p) > 1 else ''))
        else: raise SystemExit(f'{yol}:{n}: tanınmayan {t}')
    for k, U in B.items():
        for C in U['ir'] + [x[0] for x in U['sh'] + U['mh'] + U['ed']]:
            if C.get('h'):
                for u in irab.hadis(C, k): print('  ⚠', u)
            if C['q']: a, b = map(int, C['q'].split(':')); C['qa'] = f'{Q.SURE[a]} {a}/{b}'
    for k, U in B.items():
        for C, *_ in U['sh'] + [x for x in U['mh'] + U['ed'] if x[0]['q']]:
            for u in irab.kuran(C, f'{k} sh') + irab.hareke(C, f'{k} sh'): print('  ⚠', u)
    return B

# ---- yardımcılar ----
kisa = lambda g: re.sub(r'\s*\([^)]*\)', '', g).split(';')[0].strip()
IRAB = ['merfû‘', 'mansûb', 'mecrûr', 'meczûm', 'mebnî', 'mebnî, mahallen merfû‘', 'mebnî, mahallen mansûb', 'mebnî, mahallen mecrûr', 'lafzen mecrûr, mahallen merfû‘', 'lafzen mecrûr, mahallen mansûb']
ALZ = ['damme', 'fetha', 'kesra', 'sükûn', 'vâv', 'elif', 'yâ', 'nûnun sübûtu', 'nûnun hazfi', 'takdîrî damme', 'takdîrî fetha', 'takdîrî kesra']
ALM = ['feth üzere', 'damm üzere', 'kesr üzere', 'sükûn üzere', 'nûnun hazfi üzere', 'mukadder feth üzere', 'iki cüz‘ün fethi üzere']
def irab_k(i): i = i.split(';')[0].strip(); return i if i in IRAB else ('mebnî' if i.startswith('mebnî') and 'mahall' not in i else i)
def alam_k(a): return re.sub(r'\s*\([^)]*\)', '', a).strip()
def secenek(dogru, havuz, rnd, n=4):
    d = [x for x in dict.fromkeys(havuz) if x and x != dogru]; rnd.shuffle(d)
    o = [dogru] + d[:n - 1]; rnd.shuffle(o); return o, o.index(dogru)
GOREV_HAVUZ = ['fâil', 'mef‘ûlün bih', 'mübtedâ', 'haber', 'mecrûr', 'muzâfun ileyh', 'sıfat', 'ma‘tûf', 'temyîz', 'hâl', 'harf-i cer', 'fiil-i mâzî', 'fiil-i muzâri‘', 'inne’nin ismi', 'inne’nin haberi', 'kâne’nin ismi', 'kâne’nin haberi', 'nâib-i fâil', 'münâdâ', 'müstesnâ']
def tahlil(baslik, C, rnd, yon=None):
    """cümlenin her kelimesi: görev / i‘râb / alâmet"""
    gh = [kisa(k[1]) for k in C['k']] + GOREV_HAVUZ
    M = []
    for kel, g, i, a, m, *nt in C['k']:
        ir, al = irab_k(i), alam_k(a); alh = ALM if 'üzere' in al else ALZ
        M.append({"k": kel, "alan": [["Görevi", *secenek(kisa(g), gh, rnd)], ["İ‘râbı", *secenek(ir, IRAB, rnd)], ["Alâmeti", *secenek(al, alh, rnd)]],
                  "a": f'**{g}** · {i} · {a}' + (f' · âmili: {m}' if m and m != '—' else '') + (f' — {nt[0]}' if nt and nt[0] else '')})
    E = {"tip": "tahlil", "baslik": baslik, "yon": yon or f'«{C["c"]}»' + (f' ({C["qa"]})' if C.get('qa') else '') + (f' — {C["m"]}' if C.get('m') else ''), "maddeler": M, "irab": C}
    return E
def amil(cumleler, rnd, n):
    out, havuz = [], []
    for C in cumleler: havuz += [k[4] for k in C['k'] if k[4] not in ('—', '')]
    havuz += ['ibtidâ', 'tâbi', 'mukadder «أَنْ»']
    cand = [(C, k) for C in cumleler for k in C['k'] if k[4] not in ('—', '') and k[2] != 'mebnî']
    rnd.shuffle(cand)
    for C, k in cand[:n]:
        o, d = secenek(k[4], havuz, rnd)
        out.append((f'«{C["c"]}» – «{k[0]}» kelimesinin âmili hangisidir?', o, d, f'«{k[0]}»: {k[1]}, {k[2]}; âmili {k[4]}.'))
    return {"tip": "sec", "baslik": "Âmili bulun", "maddeler": [{"s": s, "k": k, "d": d, "a": a} for s, k, d, a in out]}

# hareke değişkeni
HV = 'ًٌٍَُِْ'
def varyant(w, fiil):
    if Q.yalin(w) in ('عمرا', 'عمرو'): return ['عَمْرٌو', 'عَمْرًا', 'عَمْرٍو']
    if w.endswith('ونَ') or w.endswith('ينَ'):
        b = w[:-3]; return [b + 'ونَ', b + 'ينَ'] + ([b + 'وا'] if fiil else [])
    if w.endswith('انِ') or w.endswith('يْنِ'):
        b = w[:-3] if w.endswith('انِ') else w[:-4]; return [b + 'انِ', b + 'يْنِ']
    if w.endswith('ًا'): b = w[:-2]; return [b + 'ٌ', b + 'ًا', b + 'ٍ']
    if w and w[-1] in 'ٌٍ' or (w.endswith('ً') and len(w) > 2 and w[-2] in 'ةء'):
        b = w[:-1]; return [b + 'ٌ', b + ('ً' if b[-1] in 'ةء' else 'ًا'), b + 'ٍ']
    if w and w[-1] in 'ُِ َْ'.replace(' ', ''):
        b = w[:-1]; return [b + 'ُ', b + 'َ', b + ('ْ' if fiil else 'ِ')]
    return None
def hareke(cumleler, rnd, n):
    out = []
    cand = [(C, j) for C in cumleler for j, k in enumerate(C['k']) if 'takdîr' not in k[3] and k[2] not in ('mebnî',) and 'mebnî' not in k[2] and k[3] not in ('—',) and 'hazf' not in k[3]]
    rnd.shuffle(cand)
    for C, j in cand:
        k = C['k'][j]; v = varyant(k[0], 'fiil' in k[1])
        if not v or k[0] not in v or len(set(v)) < 2: continue
        if C['c'].count(k[0]) != 1: continue
        s = C['c'].replace(k[0], '___', 1)
        o = v[:]; rnd.shuffle(o)
        out.append((f'«{s}» – boşluğa doğru şekli seçin ({kisa(k[1])}).', o, o.index(k[0]), f'{k[1]}: {k[2]}, alâmeti {k[3]}' + (f'; âmili {k[4]}' if k[4] != '—' else '') + '.'))
        if len(out) >= n: break
    return {"tip": "sec", "baslik": "Doğru harekeyi seçin", "maddeler": [{"s": s, "k": k, "d": d, "a": a} for s, k, d, a in out]}
def donustur(dn, rnd):
    M = []
    for soru, dogru, *yan in dn:
        o = [dogru] + yan; rnd.shuffle(o); M.append({"s": soru, "k": o, "d": o.index(dogru), "a": f'Doğrusu: «{dogru}».'})
    return {"tip": "sec", "baslik": "Cümleyi dönüştürün", "yon": 'Âmil girince veya değişince hangi kelimelerin i‘râbının değiştiğine dikkat edin.', "maddeler": M}
def dy(items, baslik='Doğru mu, yanlış mı?'): return {"tip": "dy", "baslik": baslik, "maddeler": [{"s": s, "d": d, "a": a} for s, d, a in items]}
STOP = set('في من على إلى عن مع أن إن ما لا لم لن أو ثم كان هو هي هذا ذلك التي الذي كل نحو مثل غير إلا وهو وهي وهما وهي وله'.split())
BOZUK = {'عضلى', 'باتيا', 'فشي', 'والتراخين', 'لمة', 'وإذ', 'يتكرر', 'كنة'}   # metindeki yazım hataları sorulmaz
def kloz(refs, n, rnd, P_, ad):
    out = []
    for r in refs:
        toks = P_(r).split(' '); idx = [i for i, t in enumerate(toks) if len(Q.yalin(t.strip('،.؛:()«»﴿﴾'))) >= 3 and Q.yalin(t.strip('،.؛:()«»﴿﴾')) not in STOP and t.strip('،.؛:()«»﴿﴾"{}') not in BOZUK]
        rnd.shuffle(idx)
        for i in sorted(idx[:2]):
            w = toks[i].strip('،.؛:()«»﴿﴾'); a = max(0, i - 6); b = min(len(toks), i + 7)
            out.append({"s": ('… ' if a else '') + ' '.join(toks[a:b]).replace(w, '___', 1) + (' …' if b < len(toks) else ''), "c": w})
    rnd.shuffle(out)
    return {"tip": "bosluk", "baslik": f"{ad} metninden boşluk doldurma", "ar": True, "kay": f'{ad}, ' + ', '.join(refs[:3]), "maddeler": out[:n]}
def hatirla(refs, S_):
    kd, ist, tb = [], [], None
    for r in refs:
        S = S_(r); kd += S.get('kd', [])[:2]; ist += S.get('is', [])[:1]
        if not tb and S.get('tb'): tb = S['tb'][0]['t']
    E = {"tip": "bilgi", "baslik": "Hatırla", "p": [S_(refs[0])['k'][0], 'Her paragrafın ayrıntılı şerhi ve örneklerin tam i‘râbı kitapta paragrafın altındaki **Şerh** kutusundadır.'], "kaide": kd[:7], "istisna": ist[:3]}
    ns = [n for r in refs for n in S_(r).get('ns', [])[:1]][:3]
    if ns: E["p"] = E["p"] + ['**İ‘râb yaparken nasıl söylenir?** ' + ' · '.join(ns)]
    if tb: E["tablo"] = tb
    return E
def serh_cumleleri(refs, kuran, S_):
    return [C for r in refs for C in S_(r).get('ir', []) if bool(C.get('q')) == kuran]
def mahal(L, baslik, yon, rnd):
    M = []
    for C, so, k, ac in L:
        o = k[:]; rnd.shuffle(o); kn = f' ({C["qa"]})' if C.get('qa') and C['qa'] != 'şâhid beyti' else ''
        M.append({"s": f'«{C["c"]}»{kn} – {so}', "k": o, "d": o.index(k[0]), "a": f'Doğrusu: {k[0]}.' + (f' {ac}' if ac else '')})
    return {"tip": "sec", "baslik": baslik, "yon": yon, "maddeler": M}
MH = ('Cümlenin mahallini bulun', 'Önce cümlenin görevini bulun (haber, hâl, sıfat, sıla…); mahalli ona göre belli olur.')
MT = ('Müteallakı ve mahalli bulun', '“Nerede, ne zaman, kime, neyle?” diye sorun; soruyu doğuran kelime müteallaktır. Söylenmemişse mahzûftur.')
ED = ('Edat hangi mânâda?', 'Edatın girdiği kelimeye, i‘râba ve cümlenin mânâsına bakın.')
def ARA(ad): return {"tip": "ara", "baslik": "Pekiştirme", "p": [f'Cümle i‘râbı (her kelimenin görevi, i‘râbı ve alâmeti), âmili bulma, doğru harekeyi seçme, âmil girince cümleyi dönüştürme, Kur’an’dan âyet i‘râbı ve {ad} metninden boşluk doldurma.']}


class Nahiv:
    def __init__(self, id_, ad):
        self.id, self.ad = id_, ad
        self.K = json.load(open(f'{D}/../../data/kitap/{id_}.json', encoding='utf8'))
        self.SR = json.load(open(f'{D}/../../data/kitap/serh/{id_}.json', encoding='utf8'))['b']
        self.BK = banka(f'{D}/banka_{id_}.txt')
    def S_(self, r): b, p = map(int, r.split('.')); return self.SR[b][p]
    def P_(self, r): b, p = map(int, r.split('.')); return self.K['bolumler'][b]['p'][p]
    def unite(self, i, ad, ar, refs, grup, hedef):
        rnd = random.Random(f'{self.id}{i}'); B = self.BK[str(i + 1)]
        yeni = [C for C in B['ir'] if not C['q']]; kq = [C for C in B['ir'] if C['q']]
        sk = serh_cumleleri(refs, False, self.S_); sq = serh_cumleleri(refs, True, self.S_)
        E = [hatirla(refs, self.S_), dy(B['dy'][:3]), ARA(self.ad)]
        for j, C in enumerate(yeni): E.append(tahlil(f'Cümle i‘râbı {j + 1}', C, rnd))
        if sk:
            C = rnd.choice([c for c in sk if 2 <= len(c['k']) <= 6] or sk); E.append(tahlil('Kitaptaki örneğin i‘râbı', C, rnd))
        tum = yeni + sk
        E.append(amil(tum, rnd, 6)); E.append(hareke(tum, rnd, 6))
        if B['dn']: E.append(donustur(B['dn'], rnd))
        for C in kq: E.append(tahlil('Kur’an’dan i‘râb', C, rnd))
        if sq:
            C = rnd.choice([c for c in sq if len(c['k']) <= 8] or sq); E.append(tahlil('Kur’an’dan i‘râb (şerhteki âyet)', C, rnd))
        if len(B['dy']) > 3: E.append(dy(B['dy'][3:], 'Doğru mu, yanlış mı? (pekiştirme)'))
        E.append(kloz(refs, 4, rnd, self.P_, self.ad))
        E = [e for e in E if e.get('tip') in ('bilgi', 'ara') or e.get('maddeler')]
        return {"ad": ad, "ar": ar, "grup": grup, "bolum": int(refs[0].split('.')[0]), "hedef": hedef, "etkinlik": E}
    def unite_ayetli(self, i, ad, ar, refs, grup, hedef, na=2, nh=2):
        """Katr'dan itibaren düzen: kâide → âyet şâhidi → âyet i‘râbı → hadis i‘râbı → cümle ve dönüştürme → kendin i‘râb et"""
        rnd = random.Random(f'{self.id}{i}'); B = self.BK[str(i + 1)]
        ara = lambda b, p: {"tip": "ara", "baslik": b, "p": [p]}
        tur = lambda C: 'a' if C.get('q') else 'h' if C.get('h') else 's' if C.get('s') else 'c'
        bk = {t: [C for C in B['ir'] if tur(C) == t] for t in 'ahsc'}; gor = {C['c'] for C in B['ir']}
        sr = {t: [] for t in 'ahsc'}
        for r in refs:
            for C in self.S_(r).get('ir', []):
                if C['c'] not in gor: gor.add(C['c']); sr[tur(C)].append(C)
        def sec_(L, n, enaz=3):
            L = [C for C in L if enaz <= len(C['k']) <= 10]; return rnd.sample(L, min(n, len(L)))
        E = [hatirla(refs, self.S_), dy(B['dy'][:3])]
        if B['mh']: E.append(mahal(B['mh'], *(MT if any('müteallak' in x[1] for x in B['mh']) else MH if any('mahal' in x[1] for x in B['mh']) else ('Cümleyi tanıyın', 'İsnâda, baştaki kelimeye ve sözün tamam olup olmadığına bakın.')), rnd))
        if B['ed']: E.append(mahal(B['ed'], *ED, rnd))
        E.append(ara('Âyetlerde nahiv', 'Önce âyetin hangi kâideye delil olduğunu bulun, sonra her kelimenin görevini, i‘râbını ve alâmetini seçin.'))
        E.append({"tip": "sec", "baslik": "Âyet hangi kâideye delildir?", "maddeler": []})
        for C, (d, *y) in B['sh']:
            o = [d] + y; rnd.shuffle(o); E[-1]["maddeler"].append({"s": f'«{C["c"]}» ({C["qa"]})', "k": o, "d": o.index(d), "a": f'Doğrusu: {d}.'})
        ay = sec_(sr['a'], na + 1); kendi = ay[na:] or ay[:1]
        for j, C in enumerate(bk['a'] + ay[:na]): E.append(tahlil(f'Âyet i‘râbı {j + 1}', C, rnd))
        hd = bk['h'] + sec_(sr['h'], nh - 1, 2)
        if hd: E.append(ara('Hadislerde nahiv', 'Aynı kâideleri hadis-i şeriflerde uygulayın. Künyedeki sayı, hadisin uygulamadaki kitapta sırasıdır.'))
        for j, C in enumerate(hd): E.append(tahlil(f'Hadis i‘râbı {j + 1}', C, rnd))
        E.append(ara('Cümle ve dönüştürme', 'Şimdi kâideyi kendiniz işletin: cümle i‘râbı, âmil, hareke ve âmil girince değişen kelimeler.'))
        for C in bk['c']: E.append(tahlil('Cümle i‘râbı', C, rnd))
        be = sec_(sr['s'], 1)
        for C in be: E.append(tahlil('Şâhid beyti', C, rnd))
        tum = bk['c'] + bk['h'] + sr['c'] + sr['h']
        E.append(amil(tum, rnd, 6)); E.append(hareke(tum, rnd, 6))
        if B['dn']: E.append(donustur(B['dn'], rnd))
        for C in kendi:
            E.append({"tip": "acik", "baslik": "Kendiniz i‘râb edin", "yon": "Seçenek yok: kelime kelime görevi, i‘râbı ve alâmeti yazın, sonra karşılaştırın.",
                      "maddeler": [{"s": f'«{C["c"].strip("﴿﴾")}» ({C["qa"]})', "c": ' · '.join(f'«{k[0]}»: {k[1]}, {k[2]}' + (f' ({k[3]})' if k[3] not in ('—', '') else '') for k in C['k'])}], "irab": C})
        if len(B['dy']) > 3: E.append(dy(B['dy'][3:], 'Doğru mu, yanlış mı? (pekiştirme)'))
        E.append(kloz(refs, 4, rnd, self.P_, self.ad))
        E = [e for e in E if e.get('tip') in ('bilgi', 'ara') or e.get('maddeler')]
        return {"ad": ad, "ar": ar, "grup": grup, "bolum": int(refs[0].split('.')[0]), "hedef": hedef, "etkinlik": E}
    def deneme(self, kloz_refs, metin, sonraki, ak='d', kume=None):
        """ak: bankadaki deneme anahtarı (d, d2 …); kume: dönüştürme ve karışık cümlelerin alınacağı ünite anahtarları (boşsa hepsi)"""
        rnd = random.Random(f'{self.id}-{ak}'); B = self.BK[ak]; BK = {k: U for k, U in self.BK.items() if k == ak or (k in kume if kume else k[0] != 'd')}
        E = [{"tip": "bilgi", "baslik": "Genel deneme", "p": [metin]}]
        for j, C in enumerate([c for c in B['ir'] if not c['q'] and not c.get('h')]): E.append(tahlil(f'Cümle i‘râbı {j + 1}', C, rnd))
        for C in [c for c in B['ir'] if c['q']]: E.append(tahlil('Kur’an’dan i‘râb', C, rnd))
        for C in [c for c in B['ir'] if c.get('h')]: E.append(tahlil('Hadisten i‘râb', C, rnd))
        if B['sh']:
            E.append({"tip": "sec", "baslik": "Âyet hangi kâideye delildir?", "maddeler": []})
            for C, (d, *y) in B['sh']:
                o = [d] + y; rnd.shuffle(o); E[-1]["maddeler"].append({"s": f'«{C["c"]}» ({C["qa"]})', "k": o, "d": o.index(d), "a": f'Doğrusu: {d}.'})
        for t, b in (('mh', MH), ('ed', ED)):
            hv = B[t] + [x for k, U in sorted(BK.items()) if k != ak for x in U[t]]
            if hv: E.append(mahal(rnd.sample(hv, min(12, len(hv))), *(MT if t == 'mh' and any('müteallak' in x[1] for x in B[t]) else b), rnd))
        tum = [C for k, U in BK.items() for C in U['ir'] if not C['q']]
        E.append(amil(rnd.sample(tum, min(20, len(tum))), rnd, 10)); E.append(hareke(rnd.sample(tum, min(30, len(tum))), rnd, 10))
        dn = B['dn'] + [rnd.choice(U['dn']) for k, U in sorted(BK.items()) if k != ak and U['dn']][:8]
        E.append(donustur(dn, rnd)); E.append(dy(B['dy'], 'Doğru mu, yanlış mı?'))
        E.append(kloz(kloz_refs, 6, rnd, self.P_, self.ad))
        return {"ad": f"Genel deneme ({self.ad}’in bitirişi)", "ar": "اختبار عام", "grup": "Genel deneme", "hedef": ['Kitabın bütün konularını karışık cümlelerde tanımak ve i‘râb etmek'], "etkinlik": E}
