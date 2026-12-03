"""Avâmil-i Cürcânî çalışma kitabı: 21 ünite + genel deneme.
Çalıştır: cd tools/calisma && python3 cal_avamil.py   (sonra: python3 irab.py --json ../../data/kitap/calisma/avamil.json)
Kaynaklar: data/kitap/avamil.json (metin), data/kitap/serh/avamil.json (şerh), banka_avamil.txt (yeni cümleler, elle i‘râb)."""
import json, random, re, os
from ortak import yaz
import kuran as Q
import irab

D = os.path.dirname(os.path.abspath(__file__))
K = json.load(open(f'{D}/../../data/kitap/avamil.json', encoding='utf8'))
SR = json.load(open(f'{D}/../../data/kitap/serh/avamil.json', encoding='utf8'))['b']
def S_(r): b, p = map(int, r.split('.')); return SR[b][p]
def P_(r): b, p = map(int, r.split('.')); return K['bolumler'][b]['p'][p]

# ---- banka ----
def banka(yol):
    B, cur = {}, None
    for n, sat in enumerate(open(yol, encoding='utf8'), 1):
        s = sat.strip()
        if not s or s.startswith('#'): continue
        if s.startswith('@@'): cur = B.setdefault(s[2:].strip(), {'ir': [], 'dn': [], 'dy': []}); continue
        t, v = s.split(':', 1); v = v.strip()
        if t == 'ir':
            q = re.match(r'(\d+:\d+)\s*\|\s*(.*)', v)
            cur['ir'].append({'c': q.group(2) if q else v, 'q': q.group(1) if q else None, 'k': []})
        elif t == 'i':
            p = [x.strip() for x in v.split('|')]
            if len(p) < 5: raise SystemExit(f'{yol}:{n}: i: 5 alan')
            cur['ir'][-1]['k'].append(p[:6])
        elif t == 'dn':
            p = [x.strip() for x in v.split('|')]; cur['dn'].append(p)
        elif t == 'dy':
            d = v[0] == '+'; p = [x.strip() for x in v[1:].split('|')]; cur['dy'].append((p[0], d, p[1] if len(p) > 1 else ''))
        else: raise SystemExit(f'{yol}:{n}: tanınmayan {t}')
    for k, U in B.items():
        for C in U['ir']:
            if C['q']: a, b = map(int, C['q'].split(':')); C['qa'] = f'{Q.SURE[a]} {a}/{b}'
    return B
BK = banka(f'{D}/banka_avamil.txt')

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
    E = {"tip": "tahlil", "baslik": baslik, "yon": yon or f'«{C["c"]}»' + (f' ({C["qa"]})' if C.get('qa') else ''), "maddeler": M, "irab": C}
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
def kloz(refs, n, rnd):
    out = []
    for r in refs:
        toks = P_(r).split(' '); idx = [i for i, t in enumerate(toks) if len(Q.yalin(t.strip('،.؛:()«»﴿﴾'))) >= 3 and Q.yalin(t.strip('،.؛:()«»﴿﴾')) not in STOP]
        rnd.shuffle(idx)
        for i in sorted(idx[:2]):
            w = toks[i].strip('،.؛:()«»﴿﴾'); a = max(0, i - 6); b = min(len(toks), i + 7)
            out.append({"s": ('… ' if a else '') + ' '.join(toks[a:b]).replace(w, '___', 1) + (' …' if b < len(toks) else ''), "c": w})
    rnd.shuffle(out)
    return {"tip": "bosluk", "baslik": "Avâmil metninden boşluk doldurma", "ar": True, "kay": 'Avâmil, ' + ', '.join(refs[:3]), "maddeler": out[:n]}
def hatirla(refs):
    kd, ist, tb = [], [], None
    for r in refs:
        S = S_(r); kd += S.get('kd', [])[:2]; ist += S.get('is', [])[:1]
        if not tb and S.get('tb'): tb = S['tb'][0]['t']
    E = {"tip": "bilgi", "baslik": "Hatırla", "p": [S_(refs[0])['k'][0], 'Her paragrafın ayrıntılı şerhi ve örneklerin tam i‘râbı kitapta paragrafın altındaki **Şerh** kutusundadır.'], "kaide": kd[:7], "istisna": ist[:3]}
    if tb: E["tablo"] = tb
    return E
def serh_cumleleri(refs, kuran):
    return [C for r in refs for C in S_(r).get('ir', []) if bool(C.get('q')) == kuran]
ARA = {"tip": "ara", "baslik": "Pekiştirme", "p": ['Cümle i‘râbı (her kelimenin görevi, i‘râbı ve alâmeti), âmili bulma, doğru harekeyi seçme, âmil girince cümleyi dönüştürme, Kur’an’dan âyet i‘râbı ve Avâmil metninden boşluk doldurma.']}

# ---- üniteler ----
UNITS = [  # ad, ar, paragraflar, grup, hedef
 ('Âmil, ma‘mûl ve i‘râb', 'العامل والمعمول والإعراب', ['0.0', '0.1', '0.2', '0.3', '0.4'], 'Giriş', ['Âmil, ma‘mûl, mu‘reb ve mebnîyi tanımak', 'Dört i‘râbı ve alâmetlerini söylemek', 'Sayı-temyîz kâidesini uygulamak']),
 ('Harf-i cer (1): bâ', 'حروف الجر: الباء', ['1.0', '1.1', '1.2', '1.3', '1.4', '1.5', '1.6', '1.7', '1.8'], '1. çeşit: harf-i cerler', ['Bâ’nın sekiz mânâsını ayırmak', 'Zâid bâ’nın mecrûrunu lafzen ve mahallen i‘râb etmek', 'Câr-mecrûrun müteallakını bulmak']),
 ('Harf-i cer (2): min, ilâ, fî, hattâ', 'من، إلى، في، حتى', ['1.9', '1.10', '1.11', '1.12', '1.13', '1.14', '1.15', '1.16', '1.17'], '1. çeşit: harf-i cerler', ['«مِنْ»in dört mânâsını ayırmak', 'Zâid «مِنْ»in şartlarını bilmek', '«حَتَّى»den sonraki üç okuyuşu açıklamak']),
 ('Harf-i cer (3): lâm, rubbe, alâ, an, kâf', 'اللام، رب، على، عن، الكاف', ['1.18', '1.19', '1.20', '1.21', '1.22', '1.23', '1.24', '1.25', '1.26'], '1. çeşit: harf-i cerler', ['Lâmın temlîk, tahsîs, kasem ve zâid mânâlarını ayırmak', '«رُبَّ»nin şartlarını ve mecrûrunun i‘râbını bilmek', '«عَلَى»nın harf, fiil ve isim kullanımını ayırmak']),
 ('Harf-i cer (4): müz, münzü, kasem, istisnâ', 'مذ، منذ، واو القسم وتاؤه، حاشا، عدا، خلا', ['1.27', '1.28', '1.29', '1.30'], '1. çeşit: harf-i cerler', ['Kasem harflerinin farkını bilmek', '«عَدَا، خَلَا، حَاشَا»nın harf ve fiil hâllerini ayırmak']),
 ('Fiile benzeyen harfler', 'الحروف المشبهة بالفعل', ['2.0', '2.1', '2.2', '2.3', '2.4', '2.5'], '2–4. çeşitler', ['«إِنَّ» ailesinin amelini uygulamak', '«إِنَّ» ile «أَنَّ»yi ayırmak', 'Temennî fâsından sonra nasbı tanımak']),
 ('Leyse’ye benzeyen mâ ve lâ', 'ما ولا المشبهتان بليس', ['3.0', '3.1', '3.2'], '2–4. çeşitler', ['Hicazî «مَا»nın şartlarını bilmek', 'Temîm lehçesini ve «لَاتَ»i tanımak']),
 ('Me‘a vâvı ve istisnâ', 'واو المعية والاستثناء', ['4.0', '4.1', '4.2'], '2–4. çeşitler', ['Mef‘ûlün me‘ahı tanımak', 'Müstesnânın i‘râbını kelâm türüne göre vermek']),
 ('Nidâ harfleri', 'حروف النداء', ['4.3', '4.4'], '2–4. çeşitler', ['Münâdânın beş türünü ve hükmünü bilmek', '«يَا أَيُّهَا» yapısını i‘râb etmek']),
 ('Muzâri‘i nasbedenler', 'نواصب المضارع', ['5.0', '5.1', '5.2', '5.3', '5.4'], '5–7. çeşitler', ['Dört nasb harfini ve alâmetlerini uygulamak', '«إِذَنْ»in şartlarını bilmek']),
 ('Muzâri‘i cezmeden harfler', 'الحروف الجازمة', ['6.0', '6.1', '6.2', '6.3', '6.4', '6.5'], '5–7. çeşitler', ['Cezmin üç alâmetini uygulamak', '«لَمْ» ile «لَمَّا»yı ayırmak']),
 ('Şart isimleri', 'أسماء الشرط الجازمة', ['7.0', '7.1', '7.2', '7.3', '7.4', '7.5', '7.6', '7.7', '7.8', '7.9'], '5–7. çeşitler', ['Şart isminin cümledeki yerini bulmak', 'Şart ve cevabı cezmetmek']),
 ('Temyîz nasbeden isimler', 'الأسماء الناصبة على التمييز', ['8.0', '8.1', '8.2', '8.3', '8.4'], '8–9. çeşitler', ['Mürekkeb sayı ve «كَمْ»in temyîzini vermek', 'İki «كَمْ»i ayırmak']),
 ('Fiil isimleri', 'أسماء الأفعال', ['9.0', '9.1', '9.2', '9.3', '9.4', '9.5', '9.6', '9.7', '9.8', '9.9'], '8–9. çeşitler', ['Emir ve mâzî fiil isimlerini ayırmak', 'Fiil isminin ma‘mûlünü i‘râb etmek']),
 ('Nâkıs fiiller (1): kâne ve kardeşleri', 'كان وأخواتها', ['10.0', '10.1', '10.2', '10.3', '10.4', '10.5', '10.6', '10.7'], '10–13. çeşitler', ['«كَانَ»nın dört kullanımını ayırmak', 'Nâkıs ve tâmme fiili ayırmak']),
 ('Nâkıs fiiller (2): mâ zâle, mâ dâme, leyse', 'ما زال، ما دام، ليس', ['10.8', '10.9', '10.10', '10.11'], '10–13. çeşitler', ['Nefy şartlı nâkıs fiilleri tanımak', '«مَا دَامَ» ve «لَيْسَ»i i‘râb etmek']),
 ('Mukârebe fiilleri', 'أفعال المقاربة', ['11.0', '11.1', '11.2', '11.3', '11.4'], '10–13. çeşitler', ['Haberde «أَنْ»in durumunu bilmek', 'Tâmme «عَسَى، أَوْشَكَ»yi i‘râb etmek']),
 ('Medih ve zem fiilleri', 'أفعال المدح والذم', ['12.0', '12.1', '12.2', '12.3', '12.4'], '10–13. çeşitler', ['Fâil ve mahsûsu ayırmak', 'Temyîzli kullanımı tanımak']),
 ('Kalbî fiiller', 'أفعال القلوب', ['13.0', '13.1', '13.2', '13.3', '13.4', '13.5', '13.6', '13.7'], '10–13. çeşitler', ['İki mef‘ûlü nasbetmek', 'Tek mef‘ûl aldıkları mânâları bilmek']),
 ('Kıyâsî âmiller', 'العوامل القياسية', ['14.0', '14.1', '14.2', '14.3', '14.4', '14.5', '14.6', '14.7'], 'Kıyâsî ve ma‘nevî âmiller', ['Masdar, ism-i fâil, ism-i mef‘ûl ve sıfat-ı müşebbehenin amelini göstermek', 'İzâfet ve tam ismin temyîzini i‘râb etmek']),
 ('Ma‘nevî âmiller', 'العوامل المعنوية', ['15.0', '15.1', '15.2'], 'Kıyâsî ve ma‘nevî âmiller', ['İbtidâyı ve muzâri‘in ref‘ âmilini açıklamak', 'Lafzî âmil gelince ma‘nevînin düştüğünü göstermek']),
]

def unite(i, ad, ar, refs, grup, hedef):
    rnd = random.Random(f'avamil{i}'); B = BK[str(i + 1)]
    yeni = [C for C in B['ir'] if not C['q']]; kq = [C for C in B['ir'] if C['q']]
    sk = serh_cumleleri(refs, False); sq = serh_cumleleri(refs, True)
    E = [hatirla(refs), dy(B['dy'][:3]), ARA]
    for j, C in enumerate(yeni): E.append(tahlil(f'Cümle i‘râbı {j + 1}', C, rnd))
    # kitaptan bir örnek (şerhte i‘râbı var)
    if sk:
        C = rnd.choice([c for c in sk if 2 <= len(c['k']) <= 6] or sk); E.append(tahlil('Kitaptaki örneğin i‘râbı', C, rnd))
    tum = yeni + sk
    E.append(amil(tum, rnd, 6))
    E.append(hareke(tum, rnd, 6))
    if B['dn']: E.append(donustur(B['dn'], rnd))
    for C in kq: E.append(tahlil('Kur’an’dan i‘râb', C, rnd))
    if sq:
        C = rnd.choice([c for c in sq if len(c['k']) <= 8] or sq); E.append(tahlil('Kur’an’dan i‘râb (şerhteki âyet)', C, rnd))
    if len(B['dy']) > 3: E.append(dy(B['dy'][3:], 'Doğru mu, yanlış mı? (pekiştirme)'))
    E.append(kloz(refs, 4, rnd))
    E = [e for e in E if e.get('tip') in ('bilgi', 'ara') or e.get('maddeler')]
    return {"ad": ad, "ar": ar, "grup": grup, "bolum": int(refs[0].split('.')[0]), "hedef": hedef, "etkinlik": E}

def deneme():
    rnd = random.Random('avamil-d'); B = BK['d']
    E = [{"tip": "bilgi", "baslik": "Genel deneme", "p": ['Avâmil’in on üç semâî çeşidinden, kıyâsî ve ma‘nevî âmillerden karışık sorular. Kitaba bakmadan çözün; her etkinlikte hedef %80. Bu deneme Avâmil’in bitiriş sınavıdır; geçtikten sonra Birgivî’nin Avâmil’ine geçin.']}]
    for j, C in enumerate([c for c in B['ir'] if not c['q']]): E.append(tahlil(f'Cümle i‘râbı {j + 1}', C, rnd))
    for C in [c for c in B['ir'] if c['q']]: E.append(tahlil('Kur’an’dan i‘râb', C, rnd))
    tum = [C for k, U in BK.items() for C in U['ir'] if not C['q']]
    E.append(amil(rnd.sample(tum, 20), rnd, 10)); E.append(hareke(rnd.sample(tum, 30), rnd, 10))
    dn = B['dn'] + [rnd.choice(U['dn']) for k, U in sorted(BK.items()) if k != 'd' and U['dn']][:8]
    E.append(donustur(dn, rnd)); E.append(dy(B['dy'], 'Doğru mu, yanlış mı?'))
    E.append(kloz(['0.3', '2.0', '6.0', '10.0', '13.0', '14.0'], 6, rnd))
    return {"ad": "Genel deneme (Avâmil’in bitirişi)", "ar": "اختبار عام", "grup": "Genel deneme", "hedef": ['Bütün âmilleri karışık cümlelerde tanımak ve i‘râb etmek'], "etkinlik": E}

if __name__ == '__main__':
    UN = [unite(i, *u) for i, u in enumerate(UNITS)] + [deneme()]
    A = [U['ad'] for U in UN]
    def g(*ix): return [[f'Ünite {i + 1}: {A[i]}', f'#/calisma/avamil/{i}'] for i in ix]
    OKU = ['Avâmil’de ilgili bölümü şerhiyle okuyun', '#/oku/avamil']; TEK = [['Bugünün tekrarı', '#/tekrar'], ['Avâmil alıştırması', '#/oku/avamil/alistirma']]
    PROG = [{"ad": "Giriş: âmil ve i‘râb", "is": [OKU] + g(0)}, {"ad": "Bâ", "is": [OKU] + g(1)}, {"ad": "Min, ilâ, fî, hattâ", "is": [OKU] + g(2)},
            {"ad": "Lâm, rubbe, alâ, an, kâf", "is": [OKU] + g(3)}, {"ad": "Kasem ve istisnâ harfleri", "is": [OKU] + g(4)}, {"ad": "Tekrar: harf-i cerler", "is": TEK},
            {"ad": "İnne ailesi; mâ ve lâ", "is": [OKU] + g(5, 6)}, {"ad": "Me‘a vâvı, istisnâ, nidâ", "is": [OKU] + g(7, 8)}, {"ad": "Tekrar", "is": TEK + [['Yanlışlarım', '#/yanlislar']]},
            {"ad": "Nasb ve cezm harfleri", "is": [OKU] + g(9, 10)}, {"ad": "Şart isimleri", "is": [OKU] + g(11)}, {"ad": "Temyîz ve fiil isimleri", "is": [OKU] + g(12, 13)}, {"ad": "Tekrar", "is": TEK},
            {"ad": "Nâkıs fiiller", "is": [OKU] + g(14, 15)}, {"ad": "Mukârebe, medih-zem", "is": [OKU] + g(16, 17)}, {"ad": "Kalbî fiiller", "is": [OKU] + g(18)}, {"ad": "Tekrar", "is": TEK + [['Zayıf konularım', '#/rapor']]},
            {"ad": "Kıyâsî ve ma‘nevî âmiller", "is": [OKU] + g(19, 20)}, {"ad": "Genel deneme", "is": g(len(UN) - 1)},
            {"ad": "Bitiriş", "is": [['Avâmil alıştırması: %80 üstü', '#/oku/avamil/alistirma'], ['Zayıf ünitelere dönün; sonra Birgivî Avâmili', '#/kitap/birgivi']]}]
    yaz('avamil', {"id": "avamil", "baslik": "Avâmil-i Cürcânî Çalışma Kitabı",
      "giris": "Avâmil’in yüz âmili 21 üniteye bölündü; sonda bitiriş denemesi var. Her ünitede şerhten hatırlatma ve doğru-yanlış, ardından geniş Pekiştirme: kelime kelime cümle i‘râbı (görev, i‘râb, alâmet), âmili bulma, doğru harekeyi seçme, âmil girince cümleyi dönüştürme, künyeli Kur’an âyetlerinin i‘râbı ve Avâmil metninden boşluk doldurma. Kur’an i‘râbları Kur’an morfoloji verisindeki hâl ve kip etiketleriyle denetlenmiştir.",
      "uniteler": UN, "program": PROG})
