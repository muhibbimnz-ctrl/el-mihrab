"""Maksûd çalışma kitabı: 28 fasıl + genel deneme. Çalıştır: cd tools/calisma && python3 cal_maksud.py"""
import json, random, re
from ortak import *
from kokler import KOK
import sarf, mutel
from cal_bina import kseg, kalip, vf_of, root_seg, kisim_of, alt_tur, ALTLAR, YEDI, VFAD, BINAAD, KALIPLAR, kok_alan, kuran_vf, kuran_kisim, ADI, cekB, model, MEZ, bilgi

K = json.load(open('../../data/kitap/maksud.json', encoding='utf8'))
SR = json.load(open('../../data/kitap/serh/maksud.json', encoding='utf8'))['b']
def S_(r): b, p = map(int, r.split('.')); return SR[b][p]
def P_(r): b, p = map(int, r.split('.')); return K['bolumler'][b]['p'][p]
MANA = {k: m for k, b, m, l in KOK}; BABI = {k: b for k, b, m, l in KOK}; LZ = {k for k, b, m, l in KOK if l}
LZM = {'nakis_w': {'نجو'}, 'ecvef_a': {'نوم'}, 'ecvef_y': {'سير', 'طير', 'عيش', 'ميل', 'غيب'}, 'ecvef_w': {'كون', 'قوم', 'عود', 'فوز'}, 'muzaaf_i': {'فرر', 'خفف', 'عزز', 'قلل', 'ضلل', 'حقق'}, 'muzaaf_a': {'ظلل'}, 'nakis_a': {'بقي', 'عمي'}, 'misal_a': {'وجل', 'وجع'}, 'mehmuz_a': {'جأر'}, 'mehmuz_l': {'نشأ'}, 'misal_w': {'وقف'}, 'lefif_m': {'هوي'}}
def eng(k, key): b = BABI.get(k, 1); return motor([(k, b)])[(k, b)]['sec'].get(key)

def hatirla(refs, tablo=None):
    kd, ist = [], []
    for r in refs: kd += S_(r).get('kd', [])[:2]; ist += S_(r).get('is', [])[:1]
    E = {"tip": "bilgi", "baslik": "Hatırla", "p": [S_(refs[0])['k'][0], 'Ayrıntılı şerh (kâideler, istisnalar, kelime tahlilleri) Maksûd’da ilgili paragrafın altındaki **Şerh** kutusundadır.'], "kaide": kd[:6], "istisna": ist[:2]}
    tb = tablo or (S_(refs[-1]).get('tb') or [{}])[0].get('t')
    if tb: E["tablo"] = tb
    return E
def T(baslik, hd, rows, yon=None, rtl=False):
    e = {"tip": "tablo", "baslik": baslik, "rtl": rtl, "satirlar": [hd] + rows}
    if yon: e["yon"] = yon
    return e
def cek_tab(baslik, lst, n, rnd, yon=None):
    ks = [si for si, _ in lst]; bos = set(rnd.sample(ks[1:], min(n, len(ks) - 1)))
    return T(baslik, ["Sîga", "Şekil"], [[SIGA[si], ('?' + f) if si in bos else f] for si, f in lst], yon)
STOP = set('في من على إلى عن مع أن إن ما لا لم لن أو ثم كان يكون هو هي هذا ذلك التي الذي كل بين نحو مثل غير إلا وهو وهي فإن'.split())
def kloz_m(refs, n, rnd):
    out = []
    for r in refs:
        toks = P_(r).split(' '); idx = [i for i, t in enumerate(toks) if len(Q.yalin(t.strip('،.؛:()«»'))) >= 4 and Q.yalin(t.strip('،.؛:()«»')) not in STOP and not re.search(r'[\d]', t)]
        rnd.shuffle(idx)
        for i in sorted(idx[:2]):
            w = toks[i].strip('،.؛:()«»'); a = max(0, i - 6); b = min(len(toks), i + 7)
            out.append({"s": ('… ' if a else '') + ' '.join(toks[a:b]).replace(w, '___', 1) + (' …' if b < len(toks) else ''), "c": w})
    rnd.shuffle(out)
    return {"tip": "bosluk", "baslik": "Maksûd metninden boşluk doldurma", "ar": True, "kay": 'Maksûd, ' + ', '.join(refs[:2]), "maddeler": out[:n]}
def kur_tahlil(baslik, ws, rnd, alanlar_fn, yon=None):
    if not ws: return None
    mad = []
    for w in ws:
        s = kseg(w); r = root_seg(s) if s else ''
        al, ek = alanlar_fn(w, s, r, rnd)
        mad.append({"k": w[3], "alan": al, "a": f'{Q.kunye(w)}: {anlam(w)}' + (f'; kök «{" ".join(r)}»' if r else '') + (f'; {ek}' if ek else '') + '.'})
    e = {"tip": "tahlil", "baslik": baslik, "maddeler": mad}
    if yon: e["yon"] = yon
    return e
def f_kalip_kok(w, s, r, rnd): return [alan('Kalıp', kalip(s), KALIPLAR, rnd), kok_alan(r, rnd)], kalip(s).lower()
def f_bab_kalip(w, s, r, rnd):
    v = vf_of(s); b = VFAD.get(v) if len(r) == 3 and v > 1 else ('Sülâsî mücerred' if len(r) == 3 else 'Rubâî')
    return [alan('Bâb', b, list(VFAD.values()) + ['Sülâsî mücerred', 'Rubâî'], rnd), alan('Kalıp', kalip(s), KALIPLAR, rnd)], f'{b}, {kalip(s).lower()}'
def f_kisim(w, s, r, rnd):
    k = kisim_of(r); return [alan('Kısım', k, YEDI, rnd), alan('Alt tür', alt_tur(k, r), sum(ALTLAR.values(), []), rnd), kok_alan(r, rnd)], alt_tur(k, r)
def f_kisim_kalip(w, s, r, rnd):
    k = kisim_of(r); return [alan('Kalıp', kalip(s), KALIPLAR, rnd), alan('Alt tür', alt_tur(k, r), sum(ALTLAR.values(), []), rnd), kok_alan(r, rnd)], f'{alt_tur(k, r)}, {kalip(s).lower()}'
def Qp(pred, n, atla=(), kok_tekil=True):
    out, gw, gr = [], set(atla), set()
    for w in Q.yukle():
        s = kseg(w)
        if not s: continue
        r = root_seg(s)
        try: ok = pred(w, s, r)
        except Exception: ok = False
        if not ok or Q.yalin(w[3]) in gw or (kok_tekil and r in gr): continue
        gw.add(Q.yalin(w[3])); gr.add(r); out.append(w)
        if len(out) >= n: break
    return out
def is_tip(r, tip):
    """kök bu mu‘tel tipine uyuyor mu (yalnız kök harflerine bakarak)"""
    k = kisim_of(r)
    return {'ecvef': k == 'Ecvef', 'nakis': k == 'Nâkıs', 'misal': k == 'Misâl', 'lefif': k == 'Lefîf', 'muzaaf': k == 'Muzâ‘af', 'mehmuz': k == 'Mehmûz', 'sahih': k == 'Sahih'}[tip]
def dy(*m): return {"tip": "dy", "maddeler": [{"s": s, "d": d, "a": a} for s, d, a in m]}
def sec(baslik, items, yon=None):
    e = {"tip": "sec", "baslik": baslik, "maddeler": [{"s": s, "k": k, "d": d, "a": a} for s, k, d, a in items]}
    if yon: e["yon"] = yon
    return e
def ilal(baslik, adimlar): return {"tip": "ilal", "baslik": baslik, "adimlar": adimlar}
ARA = {"tip": "ara", "baslik": "Pekiştirme", "p": ['Yeni köklerle türetme ve çekim, Kur’an’dan kelimeler, adım adım i‘lâl ve Maksûd metninden boşluk doldurma.']}
def mkok(tip, n, rnd, lz_ok=True):
    L_ = [k for k, m in mutel.KOKM[tip] if lz_ok or k not in LZM.get(tip, set())]; L_ = L_[:]; rnd.shuffle(L_); return L_[:n]
def mm(tip, k): return dict(mutel.KOKM[tip]).get(k, '')

UNITS = []
def unit(ad, ar, refs, grup, hedef):
    def deco(fn): UNITS.append((ad, ar, refs, grup, hedef, fn)); return fn
    return deco

@unit('Mukaddime ve sülâsî mücerred', 'المقدمة والثلاثي المجرد', ['0.0', '0.1', '0.2'], 'Mukaddime ve bâblar', ['Sarfın değerini ve konusunu söylemek', 'Altı bâbı ayn harekeleriyle saymak', 'Mâzî–muzâri‘ çiftinden bâbı bulmak'])
def u1(rnd):
    it = []
    for k, b, m, l in rnd.sample([x for x in KOK if x[1] in (1, 2, 3, 4, 6)], 9) + [('حسب', 5, 'sanmak', 0)]:
        sc = motor([(k, b)])[(k, b)]['sec']; d = {1: 0, 2: 1, 3: 2, 4: 3, 6: 4, 5: 5}[b]
        it.append((f'«{sc["mazi"]["rows"][0]["f"]} {sc["muz"]["rows"][0]["f"]}» ({m})', ['1. fe‘ale yef‘ulü', '2. fe‘ale yef‘ilü', '3. fe‘ale yef‘alü', '4. fe‘ile yef‘alü', '5. fe‘ule yef‘ulü', '6. fe‘ile yef‘ilü'], d, ''))
    E = [dy(('Maksûd’a göre beşinci bâb fe‘ule yef‘ulü’dür.', True, 'Kerume (hasune).'), ('Sülâsî mücerredin dokuz bâbı vardır.', False, 'Dokuz ihtimalden altısı kullanılır.'), ('“Gâbir” muzâri‘ demektir.', True, '')),
         ARA, sec('Hangi bâb? (Maksûd numarasıyla)', it)]
    for k in rnd.sample([x[0] for x in KOK if x[1] in (2, 3, 4)], 2):
        s = eng(k, 'muz'); ks = [r['si'] for r in s['rows']]; E.append(cekim(f'«{s["rows"][0]["f"]}» ({MANA[k]}) muzâri‘', k, BABI[k], 'muz', sorted(rnd.sample(ks, 6))))
    E.append(kloz_m(['0.2'], 3, rnd))
    return E

@unit('Fetaha şartı, rubâî ve mülhakları', 'الرباعي وملحقاته', ['0.3', '0.4'], 'Mukaddime ve bâblar', ['Fetaha bâbının halk harfi şartını uygulamak', 'Rubâî mücerredi tanımak', 'Altı mülhak bâbı misalleriyle saymak'])
def u2(rnd):
    it = []
    for k in ['فتح', 'ذهب', 'سأل', 'جمع', 'منع', 'نفع', 'رفع', 'بعث']:
        sc = motor([(k, 3)])[(k, 3)]['sec'] if k != 'سأل' else None; mz = sc['mazi']['rows'][0]['f'] if sc else 'سَأَلَ'
        yer = 'ayn' if k[1] in 'حخعغهأ' else 'lâm'
        it.append((f'«{mz}» fiilinde halk harfi nerededir?', ['fâ', 'ayn', 'lâm'], ['fâ', 'ayn', 'lâm'].index(yer), f'«{k[1] if yer == "ayn" else k[2]}» {yer}da.'))
    rows = []
    for bk in ['fevale', 'favele', 'feyale', 'fayele', 'selka', 'celbebe']:
        c = cekB(bk, model(bk)); rows.append([ADI[bk], c['mazi'][0][1], '?' + c['muz'][0][1], '?' + '|'.join(c['masdar'])])
    c = sarf.cek2('falele', 'زلزل')
    E = [dy(('«أَبَى يَأْبَى» şâzdır.', True, 'Halk harfi fâda.'), ('Halk harfli her fiil fetaha bâbındandır.', False, '«دَخَلَ يَدْخُلُ».'), ('Mülhak bâblar rubâînin bütün tasrîfini alır.', True, '')),
         ARA, sec('Halk harfi nerede?', it), T('Mülhak bâbların tasrîfi', ["Bâb", "Mâzî", "Muzâri‘", "Masdar"], rows, 'Muzâri‘ ve masdarı yazın (masdarlardan biri yeter).'),
         cek_tab(f'Rubâî mâzî: «{c["mazi"][0][1]}»', c['mazi'], 6, rnd),
         kur_tahlil('Kur’an’dan rubâî fiiller', kuran_vf('R4', 5), rnd, f_kalip_kok), kloz_m(['0.3', '0.4'], 3, rnd)]
    return E

@unit('Mezîd bâbları: rubâî, humâsî, südâsî', 'أبواب المزيد', ['0.5'], 'Mukaddime ve bâblar', ['Maksûd’un mezîd tasnifini (harf sayısına göre) bilmek', 'Binâ ile tasnif farkını söylemek', 'Mâzîsinden bâbı ve grubunu bulmak'])
def u3(rnd):
    grp = {'ifal': 'rubâî', 'tefil': 'rubâî', 'mufaale': 'rubâî', 'infial': 'humâsî', 'iftial': 'humâsî', 'ifilal': 'humâsî', 'tefaul': 'humâsî', 'tefaaul': 'humâsî', 'istifal': 'südâsî', 'ifiial': 'südâsî', 'ifivval': 'südâsî', 'ifilal2': 'südâsî', 'ifinlal2': 'südâsî', 'islenka': 'südâsî'}
    it = []
    for bk in rnd.sample(list(grp), 12):
        c = cekB(bk, model(bk)); it.append((f'«{c["mazi"][0][1]}» hangi gruptandır?', ['rubâî (4 harfli)', 'humâsî (5 harfli)', 'südâsî (6 harfli)'], ['rubâî', 'humâsî', 'südâsî'].index(grp[bk]), f'{ADI[bk]}.'))
    rows = []
    for bk in ['ifal', 'tefaul', 'istifal', 'iftial', 'mufaale', 'infial']:
        r = [x for x in kuran_lem(bk) if x][0:1] or [model(bk)]; c = cekB(bk, r[0]); rows.append([c['mazi'][0][1], '?' + c['muz'][0][1], '?' + '|'.join(c['masdar'])])
    E = [dy(('Maksûd sülâsî mezîdi on dört bâb sayar.', True, ''), ('«اِقْعَنْسَسَ» Maksûd’a göre rubâî mezîddir.', False, 'Kökü üç harfli; südâsî sülâsî mezîd.'), ('Rubâî mezîd üç bâbdır.', True, '')),
         ARA, sec('Mâzînin grubu', it), T('Tasrîf-i sağîr', ["Mâzî", "Muzâri‘", "Masdar"], rows, 'Muzâri‘ ve masdarı yazın.'),
         {"tip": "eslestir", "baslik": "Vezin ve misal", "ciftler": [["أَفْعَلَ", "أَكْرَمَ"], ["فَعَّلَ", "فَرَّحَ"], ["اِنْفَعَلَ", "اِنْكَسَرَ"], ["اِفْتَعَلَ", "اِجْتَمَعَ"], ["تَفَعَّلَ", "تَكَلَّمَ"], ["اِسْتَفْعَلَ", "اِسْتَخْرَجَ"], ["اِفْعَنْلَى", "اِسْلَنْقَى"], ["اِفْعَلَلَّ", "اِقْشَعَرَّ"]]},
         kloz_m(['0.5'], 3, rnd)]
    return E
def kuran_lem(bk):
    vf = {b: v for b, v, *_ in MEZ}.get(bk)
    if not isinstance(vf, int): return []
    from cal_bina import kur_lemleri
    return [r for r, m in kur_lemleri(vf, 6)]

@unit('Masdar: semâî ve kıyâsî', 'المصدر', ['1.0', '1.1'], 'Türetme', ['Masdarın türetmedeki yerini (Basra–Kûfe) söylemek', 'Sülâsî masdarın semâî, mezîdinkinin kıyâsî olduğunu uygulamak', 'Gâlib masdar vezinlerini tanımak'])
def u4(rnd):
    rows = []
    for bk in ['ifal', 'tefil', 'mufaale', 'infial', 'iftial', 'tefaul', 'tefaaul', 'istifal', 'falele', 'ifilal']:
        r = (kuran_lem(bk) or [model(bk)])[rnd.randrange(len(kuran_lem(bk) or [1]))] if kuran_lem(bk) else model(bk); c = cekB(bk, r)
        rows.append([c['mazi'][0][1], '?' + '|'.join(c['masdar'])])
    it = [('«كِتَابَةٌ، زِرَاعَةٌ, خِلَافَةٌ»', ['meslek/görev', 'hareket', 'hastalık', 'renk'], 0, '«فِعَالَةٌ»'), ('«جَوَلَانٌ، غَلَيَانٌ»', ['meslek/görev', 'hareket', 'hastalık', 'renk'], 1, '«فَعَلَانٌ»'),
          ('«سُعَالٌ، زُكَامٌ»', ['ses', 'hareket', 'hastalık', 'renk'], 2, '«فُعَالٌ»'), ('«حُمْرَةٌ، زُرْقَةٌ»', ['meslek/görev', 'hareket', 'hastalık', 'renk'], 3, '«فُعْلَةٌ»'),
          ('«قُعُودٌ، جُلُوسٌ» hangi fiillerin masdarıdır?', ['müteaddî fe‘ale', 'lâzım fe‘ale', 'fe‘ule', 'mezîd'], 1, '«فُعُولٌ»'), ('«نَصْرٌ، ضَرْبٌ»', ['müteaddî fe‘ale', 'lâzım fe‘ale', 'fe‘ule', 'mezîd'], 0, '«فَعْلٌ»'),
          ('«صُرَاخٌ، صَهِيلٌ»', ['ses', 'hareket', 'hastalık', 'renk'], 0, '')]
    E = [dy(('Maksûd’a göre türetmenin kaynağı masdardır.', True, 'Basra görüşü.'), ('Sülâsî masdarı kıyâsîdir.', False, 'Semâîdir.'), ('«إِكْرَامٌ» kıyâsî masdardır.', True, '')),
         ARA, T('Mezîd masdarları', ["Mâzî", "Masdar"], rows, 'Kıyâsî masdarı yazın.'), sec('Gâlib masdar vezinleri', it),
         kur_tahlil('Kur’an’dan masdarlar', Qp(lambda w, s, r: s[1] == 'N' and 'VN' in s[2] and sound(r), 6), rnd, f_bab_kalip), kloz_m(['1.1'], 3, rnd)]
    return E

@unit('Mîmî masdar, zaman ve mekân', 'المصدر الميمي واسما الزمان والمكان', ['1.2', '1.3'], 'Türetme', ['Muzâri‘ ayn harekesinden «مَفْعَلٌ / مَفْعِلٌ» seçmek', 'Şâz kesreli kelimeleri bilmek', 'Kısımlara göre (nâkıs, misâl, lefîf) kalıbı uygulamak'])
def u5(rnd):
    rows = []
    for k in rnd.sample([x[0] for x in KOK if x[1] in (1, 2, 3, 4)], 8):
        sc = motor([(k, BABI[k])])[(k, BABI[k])]['sec']; z = sc['zaman']['rows'][0]['f']; a, b, c = k
        rows.append([f'{sc["muz"]["rows"][0]["f"]} ({MANA[k]})', '?' + 'مَ' + a + 'ْ' + b + 'َ' + c + 'ٌ', '?' + z])
    rows2 = [['يَرْمِي', '?مَرْمًى', '?مَرْمًى'], ['يَعِدُ', '?مَوْعِدٌ', '?مَوْعِدٌ'], ['يَهْدِي', '?مَهْدًى', '?مَهْدًى'], ['يَقِفُ', '?مَوْقِفٌ', '?مَوْقِفٌ'], ['يَدْعُو', '?مَدْعًى', '?مَدْعًى'], ['يَطْوِي', '?مَطْوًى', '?مَطْوًى']]
    it = [(f'«{w}» kıyasa uygun mu?', ['kıyâsî', 'şâz'], d, a) for w, d, a in [('مَسْجِدٌ', 1, 'Kıyas «مَسْجَدٌ».'), ('مَجْلِسٌ', 0, '«يَجْلِسُ» kesreli → «مَفْعِلٌ».'), ('مَشْرِقٌ', 1, ''), ('مَقْعَدٌ', 0, ''), ('مَسْكِنٌ', 1, ''), ('مَدْخَلٌ', 0, ''), ('مَرْجِعٌ (masdar)', 1, 'Masdar olarak kesreli şâz.')]]
    E = [dy(('Muzâri‘nin ayn’ı kesreli ise zaman-mekân «مَفْعِلٌ»dir.', True, ''), ('Nâkısta zaman-mekân «مَفْعِلٌ»dir.', False, 'Daima «مَفْعَلٌ».'), ('Misâlde mîmî masdar da kesrelidir.', True, '«مَوْعِدٌ».')),
         ARA, T('Sahih fiillerde mîmî kalıplar', ["Muzâri‘", "Mîmî masdar", "Zaman-mekân"], rows, 'Mîmî masdar ve ism-i zaman-mekânı yazın.'),
         T('Mu‘tel fiillerde mîmî kalıplar', ["Muzâri‘", "Mîmî masdar", "Zaman-mekân"], rows2), sec('Kıyâsî mi, şâz mı?', it),
         kur_tahlil('Kur’an’dan zaman-mekân isimleri', Qp(lambda w, s, r: s[1] == 'N' and bool(re.search(r'LEM:مَ.ْ.[َِ].(\||$)', s[2])) and sound(r), 5), rnd, lambda w, s, r, rnd: ([kok_alan(r, rnd)], 'mîmî kalıp')), kloz_m(['1.2'], 2, rnd)]
    return E

@unit('Mezîdde mîmî kalıplar, fâil ve mef‘ûl', 'المزيد: الميمي والفاعل والمفعول', ['1.4'], 'Türetme', ['Mezîdde mef‘ûl = mîmî masdar = zaman = mekân olduğunu uygulamak', 'Fâili sondan önceki kesreyle ayırmak', 'Kur’an’da mezîd fâil ve mef‘ûlleri tanımak'])
def u6(rnd):
    rows = []
    for bk in ['ifal', 'tefil', 'mufaale', 'iftial', 'tefaul', 'istifal', 'falele', 'tefaaul']:
        r = (kuran_lem(bk) or [model(bk)])[0]; c = cekB(bk, r)
        if not c.get('muzM'): continue
        rows.append([c['muzM'][0][1], '?' + (c['meful'] or ''), '?' + c['fail']])
    def f(w, s, r, rnd):
        k = kalip(s); b = VFAD.get(vf_of(s), 'Rubâî'); return [alan('Fâil mi, mef‘ûl mü?', k, ['İsm-i fâil', 'İsm-i mef‘ûl'], rnd, 2), alan('Bâb', b, list(VFAD.values()), rnd)], f'{b}, {k.lower()}'
    ws = Qp(lambda w, s, r: s[1] == 'N' and ('ACT_PCPL' in s[2] or 'PASS_PCPL' in s[2]) and vf_of(s) > 1 and sound(r), 10)
    E = [dy(('Mezîdde ism-i mef‘ûl ile mîmî masdar aynı lafızdır.', True, ''), ('«مُدْخَلَ صِدْقٍ» âyetinde kelime ism-i fâildir.', False, 'Mîmî masdar / mekân; mef‘ûl kalıbında.'), ('Mezîdde fâilin sondan önceki harfi kesrelidir.', True, '')),
         ARA, T('Meçhûl muzâri‘den türet', ["Meçhûl muzâri‘", "Mef‘ûl / mîmî masdar / zaman / mekân", "İsm-i fâil"], rows, 'Muzâraat harfini dammeli mîme çevirin.'),
         kur_tahlil('Kur’an’dan mezîd fâil ve mef‘ûller', ws, rnd, f), kloz_m(['1.4'], 3, rnd)]
    return E

@unit('Mâzî ve vasl hemzesi', 'الماضي وهمزة الوصل', ['1.5', '1.6'], 'Türetme', ['Mâzînin son harfinin mebnîliğini söylemek', 'Vasl hemzesinin yerlerini ve harekesini bilmek', 'Vasl ve kat‘ hemzesini ayırmak'])
def u7(rnd):
    k = rnd.choice([x[0] for x in KOK if x[1] == 4]); s = eng(k, 'mazi')
    c = cekB('istifal', (kuran_lem('istifal') or ['خرج'])[1])
    it = [(f'«{w}» kelimesinin başındaki hemze', ['vasl', 'kat‘'], d, a) for w, d, a in [('اِسْتَخْرَجَ', 0, ''), ('أَكْرَمَ', 1, 'If‘âl hemzesi'), ('اِبْنٌ', 0, ''), ('أَنْصُرُ', 1, 'Muzâraat hemzesi'), ('اَلْكِتَابُ', 0, 'Harf-i tarif'), ('أَكْبَرُ', 1, 'Tafdîl'), ('اُنْصُرْ', 0, ''), ('أَكْرِمْ', 1, 'If‘âl emri'), ('اِنْكِسَارٌ', 0, 'Humâsî masdar'), ('إِكْرَامٌ', 1, 'If‘âl masdarı')]]
    E = [dy(('Mâzînin ilk harfi bütün bâblarda fethalıdır.', False, 'Vasl hemzeliler hariç.'), ('Harf-i tarifin vasl hemzesi başlangıçta fethalıdır.', True, ''), ('Humâsî meçhûl mâzîde vasl hemzesi dammelidir.', True, '«اُنْكُسِرَ».')),
         ARA, cekim(f'«{s["rows"][0]["f"]}» ({MANA[k]}) mâzî', k, BABI[k], 'mazi', sorted(rnd.sample(range(2, 15), 6))), cek_tab(f'İstif‘âl mâzî: «{c["mazi"][0][1]}»', c['mazi'], 6, rnd),
         sec('Vasl mı, kat‘ mı?', it), kur_tahlil('Kur’an’dan mâzîler', Qp(lambda w, s, r: s[1] == 'V' and 'PERF' in s[2] and sound(r) and 'PASS' not in s[2], 5), rnd, f_bab_kalip), kloz_m(['1.6'], 2, rnd)]
    return E

@unit('Meçhûl mâzî ve muzâri‘', 'المجهول والمضارع', ['1.7', '1.8'], 'Türetme', ['Meçhûl mâzî kâidesini bütün bâblara uygulamak', 'Muzâraat harfinin ve lâmdan önceki harfin harekesini söylemek', 'Ma‘lûm–meçhûl muzâri‘yi ayırmak'])
def u8(rnd):
    r1, r2 = [], []
    for bk in ['ifal', 'tefil', 'mufaale', 'iftial', 'tefaul', 'tefaaul', 'istifal', 'falele']:
        r = (kuran_lem(bk) or [model(bk)])[-1]; c = cekB(bk, r)
        if c.get('maziM'): r1.append([c['mazi'][0][1], '?' + c['maziM'][0][1]]); r2.append([c['muz'][0][1], '?' + c['muzM'][0][1]])
    E = [dy(('Meçhûl mâzîde sâkin harfler sâkin kalır.', True, ''), ('«يَتَكَلَّمُ»de lâmdan önceki harf kesrelidir.', False, 'Fethalıdır.'), ('Mâzîsi dört harfli fiilde muzâraat harfi dammelidir.', True, '')),
         ARA, T('Meçhûl mâzî', ["Ma‘lûm", "Meçhûl"], r1), T('Meçhûl muzâri‘', ["Ma‘lûm", "Meçhûl"], r2),
         kur_tahlil('Kur’an’dan meçhûller', Qp(lambda w, s, r: s[1] == 'V' and 'PASS' in s[2] and sound(r), 6), rnd, f_bab_kalip), kloz_m(['1.7', '1.8'], 3, rnd)]
    return E

@unit('Emir ve nehiy', 'الأمر والنهي', ['1.9', '1.10'], 'Türetme', ['Cezm alâmetlerini söylemek', 'Muhâtab emrini muzâri‘den yapmak', 'Hemzeli ve hemzesiz emirleri ayırmak'])
def u9(rnd):
    rows = []
    for bk in ['ifal', 'tefil', 'mufaale', 'infial', 'iftial', 'tefaul', 'istifal', 'falele']:
        r = (kuran_lem(bk) or [model(bk)])[0]; c = cekB(bk, r); rows.append([dict(c['muz'])[7], '?' + dict(c['emr'])[7]])
    for k in rnd.sample([x[0] for x in KOK if x[1] in (1, 2, 4)], 3): rows.append([eng(k, 'muz')['rows'][6]['f'], '?' + eng(k, 'emr')['rows'][0]['f']])
    it = [(f'«{w}» – cezm alâmeti', ['sükûn', 'nûnun düşmesi', 'illet harfinin düşmesi', 'mebnî (nûn sâbit)'], d, '') for w, d in [('لَا تَنْصُرْ', 0), ('لَا تَنْصُرُوا', 1), ('لَا تَدْعُ', 2), ('لَا تَنْصُرْنَ', 3), ('لَمْ تَرْمِي', 1), ('لَمْ يَخْشَ', 2)]]
    k = rnd.choice([x[0] for x in KOK if x[1] == 3]); s = eng(k, 'nehy')
    E = [dy(('Cem‘-i müennes nûnu cezmde düşer.', False, 'Sâbittir.'), ('Emir, Basra’ya göre vakf üzere mebnîdir.', True, ''), ('«تَكَلَّمْ» emrinde vasl hemzesi vardır.', False, 'Kalan harekeli; hemze yok.')),
         ARA, T('Muzâri‘den emir', ["Muzâri‘ (muhâtab)", "Emir"], rows), sec('Cezm alâmeti', it),
         cekim(f'«{eng(k, "mazi")["rows"][0]["f"]}» nehiy', k, 3, 'nehy', sorted(rnd.sample(range(1, 15), 5))),
         kur_tahlil('Kur’an’dan emirler', Qp(lambda w, s, r: s[1] == 'V' and 'IMPV' in s[2] and sound(r), 5), rnd, f_bab_kalip)]
    return E

@unit('İsm-i fâil ve sıfat-ı müşebbehe', 'اسم الفاعل والصفة المشبهة', ['1.11'], 'Türetme', ['Mâzî ayn harekesinden fâil veznini seçmek', 'Renk-ayıp ve dolu-boş sıfatlarını çekmek', 'Fâil ile sıfat-ı müşebbeheyi ayırmak'])
def u10(rnd):
    it = [(f'«{m}» fiilinin vasfı hangi veznde?', ['فَاعِلٌ', 'فَعِيلٌ', 'فَعِلٌ', 'أَفْعَلُ', 'فَعْلَانُ'], d, a) for m, d, a in
          [('نَصَرَ', 0, 'نَاصِرٌ'), ('كَرُمَ', 1, 'كَرِيمٌ'), ('عَلِمَ', 0, 'Müteaddî: عَالِمٌ'), ('مَرِضَ', 1, 'مَرِيضٌ'), ('فَرِحَ', 2, 'فَرِحٌ'), ('حَمِرَ', 3, 'أَحْمَرُ'), ('عَطِشَ', 4, 'عَطْشَانُ'), ('عَظُمَ', 1, 'عَظِيمٌ'), ('عَوِرَ', 3, 'أَعْوَرُ'), ('شَبِعَ', 4, 'شَبْعَانُ'), ('ضَرَبَ', 0, 'ضَارِبٌ'), ('حَزِنَ', 2, 'حَزِنٌ / حَزِينٌ')]]
    rows = [['أَحْمَرُ', '?حَمْرَاءُ', '?حُمْرٌ'], ['أَبْيَضُ', '?بَيْضَاءُ', '?بِيضٌ'], ['أَسْوَدُ', '?سَوْدَاءُ', '?سُودٌ'], ['أَخْضَرُ', '?خَضْرَاءُ', '?خُضْرٌ'], ['أَعْرَجُ', '?عَرْجَاءُ', '?عُرْجٌ'], ['عَطْشَانُ', '?عَطْشَى', '?عِطَاشٌ']]
    E = [dy(('Mâzîsi fe‘ule olan fiilin vasfı «فَاعِلٌ» veznindedir.', False, '«فَعِيلٌ / فَعْلٌ».'), ('«حَمْرَاءُ»nın tesniyesi «حَمْرَاوَانِ»dir.', True, ''), ('«عَطْشَانُ» gayr-i munsariftir.', True, '')),
         ARA, sec('Vasfın vezni', it), T('Müzekker → müennes ve cem‘', ["Müzekker", "Müennes", "Cem‘"], rows),
         kur_tahlil('Kur’an’dan ism-i fâiller', Qp(lambda w, s, r: s[1] == 'N' and 'ACT_PCPL' in s[2] and vf_of(s) == 1 and sound(r), 5), rnd, f_kalip_kok), kloz_m(['1.11'], 2, rnd)]
    return E

@unit('İsm-i mef‘ûl ve mübalağa', 'اسم المفعول والمبالغة', ['1.12', '1.13'], 'Türetme', ['Sülâsîden ism-i mef‘ûl yapmak', 'Mef‘ûl mânâsındaki «فَعِيلٌ»u tanımak', 'Mübalağa vezinlerini ve «فُعَلَةٌ / فُعْلَةٌ» farkını bilmek'])
def u11(rnd):
    rows = [[eng(k, 'mazi')['rows'][0]['f'] + f' ({MANA[k]})', '?' + eng(k, 'meful')['rows'][0]['f']] for k in rnd.sample([x[0] for x in KOK if not x[3] and x[1] != 6], 8)]
    it = [(f'«{w}»', ['فَعَّالٌ', 'فَعُولٌ', 'فِعِّيلٌ', 'مِفْعَالٌ', 'فَعِيلٌ'], d, '') for w, d in [('غَفَّارٌ', 0), ('شَكُورٌ', 1), ('صِدِّيقٌ', 2), ('مِدْرَارٌ', 3), ('عَلِيمٌ', 4), ('وَهَّابٌ', 0), ('ظَلُومٌ', 1), ('سِكِّيتٌ', 2)]]
    E = [dy(('«قَتِيلٌ» mef‘ûl mânâsındadır ve müennesi de «قَتِيلٌ»dir.', True, ''), ('«لُعْنَةٌ» çok lanet eden demektir.', False, '«لُعَنَةٌ» çok lanet eden; «لُعْنَةٌ» çok lanetlenen.'), ('Mübalağa vezinleri kıyâsîdir.', False, 'Çoğu semâîdir.')),
         ARA, T('İsm-i mef‘ûl', ["Mâzî", "İsm-i mef‘ûl"], rows), sec('Mübalağa vezni', it),
         kur_tahlil('Kur’an’dan ism-i mef‘ûller', Qp(lambda w, s, r: s[1] == 'N' and 'PASS_PCPL' in s[2] and vf_of(s) == 1 and sound(r), 5), rnd, f_kalip_kok), kloz_m(['1.13'], 2, rnd)]
    return E

@unit('Sahih fiilin tasrîfi: on dört vecih', 'تصريف الصحيح', ['2.0', '2.2', '2.4'], 'Sahih fiilin tasrîfi', ['Mâzî, müstakbel, emir ve nehyi on dört vecihle çekmek', 'Fâilin on, mef‘ûlün yedi vechini saymak', 'Cem‘-i mükesser vezinlerini tanımak'])
def u12(rnd):
    E = [dy(('Maksûd’a göre fâil on vecih üzere çekilir.', True, ''), ('Mef‘ûlün cem‘-i müennesi iki lafızdır.', False, 'Bir lafız: «مَنْصُورَاتٌ».'), ('Ma‘lûm emir ve nehiyde (Maksûd’a göre) mütekellim yoktur.', True, '')), ARA]
    for key, k in zip(['mazi', 'muz', 'emrG'], rnd.sample([x[0] for x in KOK if x[1] in (1, 2, 3, 4)], 3)):
        s = eng(k, key); ks = [r['si'] for r in s['rows']]; E.append(cekim(f'«{eng(k, "mazi")["rows"][0]["f"]}» ({MANA[k]}) — {s["tr"]}', k, BABI[k], key, sorted(rnd.sample(ks, min(6, len(ks))))))
    k = rnd.choice([x[0] for x in KOK if x[1] == 1 and not x[3]]); fa = eng(k, 'fail')['rows']; me = eng(k, 'meful')['rows']
    E.append(T(f'«{eng(k, "mazi")["rows"][0]["f"]}» fâil ve mef‘ûl (sâlim şekiller)', ["Şekil", "Fâil", "Mef‘ûl"], [[a['lbl'], '?' + a['f'], '?' + b['f']] for a, b in zip(fa, me)]))
    E.append({"tip": "eslestir", "baslik": "Cem‘ vezinleri", "ciftler": [["نُصَّارٌ", "فُعَّالٌ"], ["نُصَّرٌ", "فُعَّلٌ"], ["نَصَرَةٌ", "فَعَلَةٌ"], ["نَوَاصِرُ", "فَوَاعِلُ"], ["مَنَاصِيرُ", "مَفَاعِيلُ"], ["نَاصِرُونَ", "cem‘-i müzekker sâlim"]]})
    E.append(kloz_m(['2.2', '2.4'], 2, rnd))
    return E

@unit('Te’kîd nûnu', 'نون التوكيد', ['2.1', '2.3'], 'Sahih fiilin tasrîfi', ['Sakîle ve hafîfeyi emir ve nehye eklemek', 'Nûndan önceki harfin harekesini söylemek', 'Kur’an’da te’kîd nûnunu tanımak'])
def u13(rnd):
    k1, k2 = rnd.sample([x[0] for x in KOK if x[1] in (1, 2, 3)], 2)
    s1, s2, s3 = eng(k1, 'tekS'), eng(k2, 'emrT'), eng(k1, 'tekH')
    it = [(f'«{w}» – nûndan önceki harf', ['fetha', 'damme', 'kesre'], d, '') for w, d in [('لِيَنْصُرَنَّ', 0), ('لِيَنْصُرُنَّ', 1), ('اُنْصُرِنَّ', 2), ('لَا تَضْرِبُنَّ', 1), ('اِفْتَحَنَّ', 0), ('لَا تَجْلِسِنَّ', 2)]]
    def f(w, s, r, rnd):
        si = None
        for kk, v in KISI.items():
            if kk in s[2]: si = v
        return [alan('Sîga', SIGA[si] if si else 'Müfred müzekker gâib', SIGA[1:], rnd), kok_alan(r, rnd)], (SIGA[si].lower() if si else '')
    E = [dy(('Hafîfe tesniyeye girer.', False, ''), ('Sakîle tesniye ve cem‘-i müennesde kesrelidir.', True, ''), ('Maksûd te’kîd nûnunu emir ve nehiy üzerinden anlatır.', True, '')),
         ARA, cekim(f'Sakîle: «{s1["rows"][0]["f"]}»', k1, BABI[k1], 'tekS', sorted(rnd.sample(range(2, 15), 6))),
         cekim(f'Te’kîdli emir: «{s2["rows"][0]["f"]}»', k2, BABI[k2], 'emrT', [8, 9, 10, 12]), cekim(f'Hafîfe: «{s3["rows"][0]["f"]}»', k1, BABI[k1], 'tekH', [3, 10, 13]),
         sec('Nûndan önceki harf', it), kur_tahlil('Kur’an’dan te’kîdli fiiller', Qp(lambda w, s, r: s[1] == 'V' and any('EMPH|SUFF' in x[2] for x in w[5]) and sound(r) and vf_of(s) == 1, 6), rnd, f)]
    return E

def tasrif(bks, n, rnd):
    rows = []
    for bk in bks:
        for r in (kuran_lem(bk) or [model(bk)])[:n]:
            c = cekB(bk, r); rows.append([ADI[bk], c['mazi'][0][1], '?' + c['muz'][0][1], '?' + '|'.join(c['masdar']), '?' + c['fail'], '?' + (c['meful'] or '—'), '?' + c['emr'][0][1]])
    return T('Tasrîf-i sağîr', ["Bâb", "Mâzî", "Muzâri‘", "Masdar", "Fâil", "Mef‘ûl", "Emir"], rows, 'Mâzîsi verilen fiili tasrîf edin; lâzımda mef‘ûl için «—» yazın.')
def kur_vf_list(vfs, n): return [w for v in vfs for w in kuran_vf(v, n)]

@unit('Rubâî ve dört harfli mezîdlerin tasrîfi', 'تصريف الرباعي وأفعل وفعّل وفاعل', ['2.5', '2.6'], 'Sahih fiilin tasrîfi', ['Rubâî ve mülhaklarını tasrîf etmek', 'If‘âl muzâri‘sinde hemzenin düşüşünü açıklamak', 'Tef‘îl ve mufâ‘ale masdarlarını kullanmak'])
def u14(rnd):
    c1 = cekB('ifal', (kuran_lem('ifal') or ['خرج'])[2]); c2 = cekB('mufaale', (kuran_lem('mufaale') or ['خصم'])[1])
    E = [dy(('«يُكْرِمُ» kelimesinin aslı «يُؤَكْرِمُ»dir.', True, ''), ('Hemze yalnız mütekellimde düşer.', False, 'Bâbın tutarlılığı için hepsinden.'), ('Mufâ‘ale meçhûlünde elif vâva döner.', True, '«خُوصِمَ».')),
         ARA, tasrif(['falele', 'ifal', 'tefil', 'mufaale'], 2, rnd), cek_tab(f'If‘âl mâzî: «{c1["mazi"][0][1]}»', c1['mazi'], 6, rnd), cek_tab(f'Mufâ‘ale muzâri‘: «{c2["muz"][0][1]}»', c2['muz'], 6, rnd),
         kur_tahlil('Kur’an’dan', rnd.sample(kur_vf_list([2, 3, 4], 3), 6), rnd, f_bab_kalip)]
    return E

@unit('Humâsî tasrîfi ve tâ idgâmı', 'تصريف الخماسي والإدغام', ['2.7', '2.8'], 'Sahih fiilin tasrîfi', ['Beş harfli bâbları tasrîf etmek', 'Tâlı bâblarda tânın idgâmını ve vasl hemzesini açıklamak', 'Kur’an’daki «الْمُدَّثِّرُ، اِثَّاقَلْتُمْ» gibi kelimeleri çözmek'])
def u15(rnd):
    rows = [['تَدَثَّرَ', '?اِدَّثَّرَ', '?يَدَّثَّرُ'], ['تَزَمَّلَ', '?اِزَّمَّلَ', '?يَزَّمَّلُ'], ['تَثَاقَلَ', '?اِثَّاقَلَ', '?يَثَّاقَلُ'], ['تَذَكَّرَ', '?اِذَّكَّرَ', '?يَذَّكَّرُ'], ['تَدَبَّرَ', '?اِدَّبَّرَ', '?يَدَّبَّرُ'], ['تَدَارَكَ', '?اِدَّارَكَ', '?يَدَّارَكُ']]
    E = [dy(('«اِدَّثَّرَ»nin aslı «تَدَثَّرَ»dir.', True, ''), ('Tâ idgâmı vâciptir.', False, 'Caizdir.'), ('«اِصْفَرَّ»nin ism-i mef‘ûlü yoktur.', True, 'Lâzım.')),
         ARA, tasrif(['infial', 'iftial', 'tefaul', 'tefaaul'], 2, rnd), T('Tâ idgâmı', ["Asıl", "İdgâmlı mâzî", "Muzâri‘"], rows),
         ilal('Adım adım: «الْمُدَّثِّرُ»', [['الْمُتَدَثِّرُ', 'Tefa‘‘ul ism-i fâili', 'الْمُتَدَثِّرُ'], ['الْمُتَدَثِّرُ', 'Tâ, dâle çevrilip dâle idgâm edilir', '?الْمُدَّثِّرُ']]),
         kur_tahlil('Kur’an’dan', rnd.sample(kur_vf_list([5, 6, 7, 8], 2), 6), rnd, f_bab_kalip)]
    return E

@unit('Südâsî ve rubâî mezîd tasrîfi', 'تصريف السداسي والرباعي المزيد', ['2.9'], 'Sahih fiilin tasrîfi', ['Altı harfli bâbları tasrîf etmek', 'İdgâmın masdarda çözüldüğünü görmek', 'Rubâî mezîdi tanımak'])
def u16(rnd):
    c = cekB('istifal', (kuran_lem('istifal') or ['غفر'])[3])
    it = []
    for bk in ['istifal', 'ifilal2', 'ifiial', 'ifivval', 'ifinlal2', 'islenka', 'ifillal', 'ifinlal']:
        cc = cekB(bk, model(bk)); it.append((f'«{cc["masdar"][0]}» hangi bâbın masdarı?', [ADI[x] for x in ['istifal', 'ifilal2', 'ifiial', 'ifivval', 'ifinlal2', 'islenka', 'ifillal', 'ifinlal']][:8], ['istifal', 'ifilal2', 'ifiial', 'ifivval', 'ifinlal2', 'islenka', 'ifillal', 'ifinlal'].index(bk), ''))
    E = [dy(('«اِشْهَابَّ»nin masdarında idgâm çözülür.', True, '«اِشْهِيبَابٌ».'), ('«اِجْلِوَّاذٌ»da vâv yâya döner.', False, 'Şeddeli olduğu için kalır.'), ('«اِقْشَعَرَّ» rubâî mezîddir.', True, '')),
         ARA, tasrif(['istifal', 'ifiial', 'ifilal2', 'ifillal'], 1, rnd), cek_tab(f'İstif‘âl muzâri‘: «{c["muz"][0][1]}»', c['muz'], 6, rnd), sec('Masdardan bâbı bulun', it),
         kur_tahlil('Kur’an’dan', kuran_vf(10, 3) + kuran_vf('R4f', 3), rnd, f_bab_kalip)]
    return E

@unit('Ta‘diye, lüzûm ve müşâreket', 'التعدية واللزوم والمشاركة', ['3.0', '3.1'], 'Faydalar', ['Lâzımı müteaddî yapmanın yollarını uygulamak', 'Müteaddîyi lâzım yapmak', 'Mufâ‘ale ile tefâ‘ul’ü ayırmak'])
def u17(rnd):
    rows = []
    for k in rnd.sample([x[0] for x in KOK if x[3] and x[1] in (1, 2, 3, 4)], 6):
        a = sarf.cek2('ifal', k); b = sarf.cek2('tefil', k); rows.append([eng(k, 'mazi')['rows'][0]['f'] + f' ({MANA[k]})', '?' + a['mazi'][0][1], '?' + b['mazi'][0][1]])
    it = [(s, ['müşâreket (iki taraf)', 'müşâreket (çok taraf)', 'tezâhür', 'tek taraflı'], d, a) for s, d, a in [('«قَاتَلَ زَيْدٌ عَمْرًا»', 0, ''), ('«تَصَالَحَ الْقَوْمُ»', 1, ''), ('«تَمَارَضَ»', 2, ''), ('«عَاقَبْتُ اللِّصَّ»', 3, ''), ('«تَجَاهَلَ»', 2, ''), ('«تَدَافَعْنَا»', 1, ''), ('«نَاضَلْتُهُ»', 0, ''), ('«سَافَرَ»', 3, '')]]
    E = [dy(('Lâzımdan mef‘ûlün bih ve meçhûl gelmez.', True, ''), ('Müteaddî fiil infi‘âl bâbına nakledilince lâzım olur.', True, ''), ('Tefâ‘ul’de bir fâil bir mef‘ûl vardır.', False, 'Hepsi fâildir.')),
         ARA, T('Lâzımı müteaddî yapın', ["Lâzım", "If‘âl ile", "Tef‘îl ile"], rows), sec('Hangi mânâ?', it),
         kur_tahlil('Kur’an’dan mufâ‘ale ve tefâ‘ul', kuran_vf(3, 3) + kuran_vf(6, 3), rnd, f_bab_kalip), kloz_m(['3.0'], 2, rnd)]
    return E

@unit('İfti‘âlde ibdâl', 'الإبدال في الافتعال', ['3.2'], 'Faydalar', ['İtbâk harflerinde tânın tı olduğunu uygulamak', 'Dâl-zâl-zâda tânın dâl olduğunu uygulamak', 'Vâv-yâ-se’de idgâmı yapmak'])
def u18(rnd):
    rows = [[a, '?' + b] for a, b in [('صبر', 'اِصْطَبَرَ'), ('ضرب', 'اِضْطَرَبَ'), ('طلع', 'اِطَّلَعَ'), ('طرد', 'اِطَّرَدَ'), ('دعو', 'اِدَّعَى'), ('ذكر', 'اِدَّكَرَ|اِذَّكَرَ|اِذْدَكَرَ'), ('زجر', 'اِزْدَجَرَ'), ('وصل', 'اِتَّصَلَ'), ('وقي', 'اِتَّقَى'), ('تبع', 'اِتَّبَعَ'), ('صلح', 'اِصْطَلَحَ'), ('زحم', 'اِزْدَحَمَ')]]
    ws = kuran_vf(8, 8, ibdal_haric=False)
    ws = Qp(lambda w, s, r: vf_of(s) == 8 and r[:1] in 'صضطظدذزوت' and len(r) == 3, 8)
    E = [dy(('Fâ «ص» olunca ifti‘âlin tâsı «ط» olur.', True, ''), ('Fâ «ز» olunca tâ «ط» olur.', False, '«د» olur: اِزْدَجَرَ.'), ('«اِتَّقَى»nın aslı «اِوْتَقَى»dir.', True, '')),
         ARA, T('Kökten ifti‘âl mâzîsi', ["Kök", "İfti‘âl mâzîsi"], rows, 'İbdâl ve idgâmı uygulayarak yazın.', rtl=False),
         ilal('Adım adım: «اِصْطَبَرَ»', [['اِصْتَبَرَ', 'Kıyâsî ifti‘âl', 'اِصْتَبَرَ'], ['اِصْتَبَرَ', 'Tâ, itbâk harfi sâddan sonra tı’ya döner', '?اِصْطَبَرَ']]),
         ilal('Adım adım: «مُدَّكِرٌ»', [['مُذْتَكِرٌ', 'İfti‘âl ism-i fâili', 'مُذْتَكِرٌ'], ['مُذْتَكِرٌ', 'Tâ, zâlden sonra dâle döner', '?مُذْدَكِرٌ'], ['مُذْدَكِرٌ', 'Zâl dâle çevrilip idgâm edilir', '?مُدَّكِرٌ']]),
         kur_tahlil('Kur’an’dan ibdâllı ifti‘âller', ws, rnd, f_kalip_kok)]
    return E

@unit('Zâid harfler ve bâbların lüzûmu', 'حروف الزيادة ولزوم الأبواب', ['3.3', '3.4'], 'Faydalar', ['On zâid harfi saymak', 'İştikâkla zâid harfi bulmak', 'Bâbların lüzûm–taaddî hükmünü bilmek'])
def u19(rnd):
    rows = []
    for bk in ['ifal', 'tefil', 'mufaale', 'infial', 'iftial', 'tefaul', 'tefaaul', 'istifal']:
        r = (kuran_lem(bk) or [model(bk)])[rnd.randrange(3)] if kuran_lem(bk) else model(bk); c = cekB(bk, r)
        for f in [c['fail'], c['muz'][rnd.randrange(14)][1]][:1 if bk in ('tefaul', 'tefaaul') else 2]:
            rows.append([f, '?' + ' '.join(r) + '|' + r])
    it = [(f'«{b}» bâbı', ['müteaddî', 'lâzım', 'müşterek'], d, '') for b, d in [('أَفْعَلَ', 0), ('اِنْفَعَلَ', 1), ('اِفْتَعَلَ', 2), ('تَفَعَّلَ', 2), ('اِسْتَفْعَلَ', 2), ('اِفْعَلَّ', 1), ('فَاعَلَ', 0), ('اِفْعَوْعَلَ', 1)]]
    E = [dy(('Zâid harfler «الْيَوْمَ تَنْسَاهُ» sözünde toplanır.', True, ''), ('Bu on harf her geçtiği yerde zâiddir.', False, 'Yalnız zâid olabilecek harflerdir.'), ('«وَسْوَسَ»deki vâvlar aslîdir.', True, '')),
         ARA, T('Kökü bulun', ["Kelime", "Kök"], rows[:12]), sec('Bâbın hükmü', it), kloz_m(['3.3', '3.4'], 3, rnd)]
    return E

@unit('Ef‘ale ve istef‘ale mânâları', 'معاني أفعل واستفعل', ['3.5', '3.6'], 'Faydalar', ['If‘âl hemzesinin yedi mânâsını tanımak', 'İstif‘âl sîninin mânâlarını tanımak', 'Kur’an’daki if‘âl ve istif‘âl fiillerini tahlil etmek'])
def u20(rnd):
    E = [dy(('«أَصْبَحَ» bir zamana girme mânâsındadır.', True, ''), ('«اِسْتَحْجَرَ» talep bildirir.', False, 'Tahavvül.'), ('«أَشْكَيْتُهُ» izâle mânâsındadır.', True, '')),
         ARA, {"tip": "eslestir", "baslik": "If‘âl hemzesinin mânâları", "ciftler": [["أَكْرَمْتُهُ", "ta‘diye"], ["أَمْشَى", "sayrûret"], ["أَبْخَلْتُهُ", "vicdân"], ["أَحْصَدَ الزَّرْعُ", "haynûnet"], ["أَشْكَيْتُهُ", "izâle"], ["أَصْبَحَ", "bir vakte girmek"], ["أَلْبَنَ", "kesret"]]},
         {"tip": "eslestir", "baslik": "İstif‘âl sîninin mânâları", "ciftler": [["اِسْتَغْفَرَ", "talep"], ["اِسْتَخْبَرَ", "sual"], ["اِسْتَحْجَرَ", "tahavvül"], ["اِسْتَكْرَمَهُ", "itikad"], ["اِسْتَجَادَهُ", "vicdân"], ["اِسْتَرْجَعَ", "söz kısaltma"]]},
         kur_tahlil('Kur’an’dan if‘âl ve istif‘âl', kuran_vf(4, 4) + kuran_vf(10, 4), rnd, f_bab_kalip), kloz_m(['3.5', '3.6'], 3, rnd)]
    return E

@unit('Mu‘tel, muzâ‘af ve mehmûz: tarifler', 'المعتل والمضاعف والمهموز', ['4.0', '4.1'], 'Mu‘tel fiiller', ['Med, lîn, illet terimlerini ayırmak', 'Yedi kısmı tarif etmek', 'Kur’an kelimelerinde kısım ve alt türü bulmak'])
def u21(rnd):
    ws = []
    for k in YEDI + ['Ecvef', 'Nâkıs', 'Mehmûz', 'Misâl', 'Muzâ‘af']: ws += kuran_kisim(k, 1, atla=[Q.yalin(w[3]) for w in ws])
    rows = [[w[3], '?' + ' '.join(root_seg(kseg(w))) + '|' + root_seg(kseg(w))] for w in rnd.sample(ws, 8)]
    E = [dy(('Med, lîn ve illet harfleri aynı üç harftir.', True, ''), ('Elif fiilde aslî harf olabilir.', False, 'Vâv veya yâdan döner.'), ('Fâ ve lâmı illetli fiile lefîf-i mefrûk denir.', True, '')),
         ARA, kur_tahlil('Kısım ve alt tür', ws[:12], rnd, f_kisim), T('Kökü bulun', ["Kelime", "Kök"], rows), kloz_m(['4.0', '4.1'], 3, rnd)]
    return E

@unit('Elife çevirme ve nâkıs mâzî', 'قلب الواو والياء ألفا', ['4.2', '4.3'], 'Mu‘tel fiiller', ['Harekeli vâv/yâyı fethadan sonra elife çevirmek', 'Tesniye ve harekeli zamirde çevirmemek', 'Nâkıs mâzîyi on dört sîga çekmek'])
def u22(rnd):
    E = [dy(('«غَزَوَا» tesniyesinde vâv elife çevrilir.', False, 'Çevrilmez.'), ('«غَزَتَا»da tâ’nın harekesi ârızîdir.', True, ''), ('«رَضُوا»nın aslı «رَضِيُوا»dır.', True, '')), ARA]
    for tip in ['nakis_w', 'nakis_y', 'nakis_a']:
        k = mkok(tip, 1, rnd)[0]; c = mutel.cekM(tip, k); E.append(cek_tab(f'Mâzî: «{dict(c["mazi"])[1]}» ({mm(tip, k)})', c['mazi'], 7, rnd))
    E += [ilal('Adım adım: «غَزَوْا»', [['غَزَوُوا', 'Aslı', 'غَزَوُوا'], ['غَزَوُوا', 'Harekeli vâv fethadan sonra elife döner', '?غَزَاوْا'], ['غَزَاوْا', 'Elif ve cem‘ vâvı sâkin birleşti; elif düşer', '?غَزَوْا']]),
          ilal('Adım adım: «رَمَتَا»', [['رَمَيَتَا', 'Aslı', 'رَمَيَتَا'], ['رَمَيَتَا', 'Yâ elife döner', '?رَمَاتَا'], ['رَمَاتَا', 'Elif ile tâ’nın aslî sükûnu → elif düşer', '?رَمَتَا']]),
          kur_tahlil('Kur’an’dan nâkıs mâzîler', Qp(lambda w, s, r: s[1] == 'V' and 'PERF' in s[2] and kisim_of(r) == 'Nâkıs' and vf_of(s) == 1, 5), rnd, f_kisim_kalip)]
    return E

@unit('Ecvef mâzîsi ve meçhûlü', 'الأجوف الماضي والمجهول', ['4.4', '4.5', '4.6'], 'Mu‘tel fiiller', ['Ecvefte harekeli zamirle elifin düştüğünü ve fâ’nın harekesini söylemek', 'Dammeden sonra yânın vâva döndüğünü uygulamak', 'Meçhûl ecvefi («قِيلَ») kurmak'])
def u23(rnd):
    E = [dy(('«بِعْتُ»te fâ’nın kesresi düşen yâya delâlet eder.', True, ''), ('«خِفْتُ»te fâ dammelidir.', False, 'Alime ecvefinde kesreli.'), ('«يُوقِنُ»nün aslı «يُيْقِنُ»dur.', True, '')), ARA]
    for tip in ['ecvef_w', 'ecvef_y', 'ecvef_a']:
        k = mkok(tip, 1, rnd)[0]; c = mutel.cekM(tip, k); E.append(cek_tab(f'Mâzî: «{dict(c["mazi"])[1]}» ({mm(tip, k)})', c['mazi'], 7 if tip != 'ecvef_a' else 6, rnd))
    rows = []
    for tip in ['ecvef_w', 'ecvef_y', 'nakis_w', 'nakis_y']:
        for k in mkok(tip, 2, rnd, False): c = mutel.cekM(tip, k); rows.append([dict(c['mazi'])[1], '?' + dict(c['maziM'])[1]])
    E += [T('Meçhûl mâzî', ["Ma‘lûm", "Meçhûl"], rows[:7]),
          ilal('Adım adım: «قِيلَ»', [['قُوِلَ', 'Meçhûlün aslı', 'قُوِلَ'], ['قُوِلَ', 'Vâvın kesresi kâfa nakledilir', '?قِوْلَ'], ['قِوْلَ', 'Kesreden sonra sâkin vâv yâya döner', '?قِيلَ']]),
          kur_tahlil('Kur’an’dan ecvef fiiller', Qp(lambda w, s, r: s[1] == 'V' and kisim_of(r) == 'Ecvef' and vf_of(s) == 1, 5), rnd, f_kisim_kalip)]
    return E

@unit('Nakil ve nâkıs muzâri‘', 'النقل والناقص المضارع', ['4.7', '4.8', '4.9', '4.10', '4.11'], 'Mu‘tel fiiller', ['Nakil kâidesini ecvef muzâri‘ye uygulamak', 'Nâkıs muzâri‘nin merfû, mansûb, meczûm hâllerini kurmak', 'Tesniye, cem‘ ve muhâtabayı çekmek'])
def u24(rnd):
    E = [dy(('«يَخَافُ»da vâv elife de çevrilmiştir.', True, ''), ('«لَنْ يَرْمِيَ»de fetha takdîrîdir.', False, 'Zâhirdir; elifte takdîrî.'), ('«يَرْمُونَ»da mîm dammelenmiştir.', True, '')), ARA]
    for tip in ['ecvef_w', 'nakis_w', 'nakis_y', 'nakis_a']:
        k = mkok(tip, 1, rnd)[0]; c = mutel.cekM(tip, k); E.append(cek_tab(f'Muzâri‘: «{dict(c["muz"])[1]}» ({mm(tip, k)})', c['muz'], 6, rnd))
    rows = []
    for tip in ['nakis_w', 'nakis_y', 'nakis_a']:
        k = mkok(tip, 1, rnd)[0]; c = mutel.cekM(tip, k); rows.append([dict(c['muz'])[1], '?' + dict(c['lan'])[1], '?' + dict(c['lam'])[1], '?' + dict(c['lam'])[3]])
    E += [T('Nasb ve cezm', ["Merfû", "Lenli", "Lemli", "Lemli (cem‘)"], rows),
          ilal('Adım adım: «تَغْزِينَ»', [['تَغْزُوِينَ', 'Aslı', 'تَغْزُوِينَ'], ['تَغْزُوِينَ', 'Vâvın kesresi zâya nakledilir', '?تَغْزِوْينَ'], ['تَغْزِوْينَ', 'Vâv ile yâ sâkin birleşir, vâv düşer', '?تَغْزِينَ']])]
    return E

@unit('Mu‘tel fiilde ism-i fâil ve mef‘ûl', 'اسم الفاعل والمفعول من المعتل', ['4.12', '4.13', '4.14', '4.15', '4.16'], 'Mu‘tel fiiller', ['Ecvef ism-i fâilinde hemzeyi açıklamak', 'Menkûs ismin i‘râbını yapmak', 'Ecvef ve nâkıs ism-i mef‘ûlünü kurmak'])
def u25(rnd):
    rows = []
    for tip in ['ecvef_w', 'ecvef_y', 'nakis_w', 'nakis_y', 'nakis_a', 'lefif_m', 'misal_w']:
        for k in mkok(tip, 1, rnd, False): c = mutel.cekM(tip, k); rows.append([dict(c['mazi'])[1] + f' ({mm(tip, k)})', '?' + c['fail'], '?' + c['meful']])
    E = [dy(('«قَائِلٌ»da hemze ayn’dan dönmüş elifin yerine gelmiştir.', True, ''), ('«رَأَيْتُ غَازٍ» doğrudur.', False, 'Nasbte «غَازِيًا».'), ('«مَرْمِيٌّ»nin aslı «مَرْمُويٌ»dir.', True, '')),
         ARA, T('Fâil ve mef‘ûl', ["Mâzî", "İsm-i fâil", "İsm-i mef‘ûl"], rows),
         T('Menkûs ismin i‘râbı', ["Hâl", "Nekre", "«ال»li"], [['Ref‘', '?غَازٍ', '?الْغَازِي'], ['Nasb', '?غَازِيًا', '?الْغَازِيَ'], ['Cer', '?غَازٍ', '?الْغَازِي']]),
         ilal('Adım adım: «مَقُولٌ»', [['مَقْوُولٌ', 'Aslı', 'مَقْوُولٌ'], ['مَقْوُولٌ', 'Vâvın dammesi kâfa nakledilir; iki vâv sâkin', '?مَقُوْوْلٌ'], ['مَقُوْوْلٌ', 'Biri düşer', '?مَقُولٌ']]),
         kur_tahlil('Kur’an’dan mu‘tel fâil ve mef‘ûller', Qp(lambda w, s, r: s[1] == 'N' and ('ACT_PCPL' in s[2] and (r[0] + 'ا') in Q.yalin(w[3]) or 'PASS_PCPL' in s[2] and Q.yalin(w[3]).lstrip('وفبل').replace('ال', '', 1).startswith('م')) and kisim_of(r) in ('Ecvef', 'Nâkıs') and vf_of(s) == 1 and r != 'حيض', 6), rnd, f_kisim_kalip)]
    return E

@unit('Mu‘tel emir ve misâl', 'الأمر من المعتل والمثال', ['4.17', '4.18', '4.19'], 'Mu‘tel fiiller', ['Ecvef ve nâkıs emrini kurmak', 'Vâvî nâkısın meçhûlünde yâyı açıklamak', 'Misâl-i vâvînin düşen vâvını göstermek'])
def u26(rnd):
    E = [dy(('«قُولَا»da vâv, lâm harekelendiği için geri dönmüştür.', True, ''), ('«يُدْعَى»nın aslı «يُدْعَوُ»dur.', True, ''), ('«وَجِلَ»nin muzâri‘sinde vâv düşer.', False, '«يَوْجَلُ».')), ARA]
    for tip in ['ecvef_w', 'ecvef_y', 'nakis_w', 'nakis_y', 'misal_w']:
        k = mkok(tip, 1, rnd)[0]; c = mutel.cekM(tip, k); E.append(cek_tab(f'Emir: «{dict(c["emr"])[7]}» ({mm(tip, k)})', c['emr'], 4, rnd))
    rows = []
    for k in mkok('misal_w', 6, rnd): c = mutel.cekM('misal_w', k); rows.append([dict(c['mazi'])[1] + f' ({mm("misal_w", k)})', '?' + dict(c['muz'])[1], '?' + dict(c['emr'])[7]])
    E += [T('Misâl-i vâvî', ["Mâzî", "Muzâri‘", "Emir"], rows), kur_tahlil('Kur’an’dan mu‘tel emirler', Qp(lambda w, s, r: s[1] == 'V' and 'IMPV' in s[2] and kisim_of(r) in ('Ecvef', 'Nâkıs', 'Misâl') and vf_of(s) == 1, 5), rnd, f_kisim_kalip)]
    return E

@unit('Lefîf ve muzâ‘af', 'اللفيف والمضاعف', ['4.20', '4.21', '4.22', '4.23', '4.24'], 'Mu‘tel fiiller', ['Lefîf-i makrûn ve mefrûku çekmek', 'Muzâ‘afta vâcip, câiz ve mümteni‘ idgâmı uygulamak', 'Muzâ‘af emrini bâblara göre kurmak'])
def u27(rnd):
    E = [dy(('Lefîf-i makrûnun ayn’ı i‘lâl edilmez.', True, ''), ('«مَدَدْنَ»de idgâm vâciptir.', False, 'İzhâr lâzım (mümteni‘).'), ('«أَحَبَّ»nin aslı «أَحْبَبَ»dir.', True, '')), ARA]
    k = mkok('lefif_m', 1, rnd)[0]; c = mutel.cekM('lefif_m', k); E.append(cek_tab(f'Lefîf-i makrûn muzâri‘: «{dict(c["muz"])[1]}» ({mm("lefif_m", k)})', c['muz'], 6, rnd))
    k = mkok('lefif_f', 1, rnd)[0]; c = mutel.cekM('lefif_f', k); E.append(cek_tab(f'Lefîf-i mefrûk emir: «{dict(c["emr"])[7]}» ({mm("lefif_f", k)})', c['emr'], 5, rnd))
    k = mkok('muzaaf_u', 1, rnd)[0]; c = mutel.cekM('muzaaf_u', k); E.append(cek_tab(f'Muzâ‘af mâzî: «{dict(c["mazi"])[1]}» ({mm("muzaaf_u", k)})', c['mazi'], 7, rnd))
    rows = []
    for tip in ['muzaaf_u', 'muzaaf_i', 'muzaaf_a']:
        for k in mkok(tip, 1, rnd): c = mutel.cekM(tip, k); e = dict(c['emr']); rows.append([dict(c['muz'])[1], '?' + e[7], '?' + dict(c['lam'])[1] + '|' + 'لَمْ ' + 'يَ' + k[0] + 'ْ' + k[1] + {'muzaaf_u': 'ُ', 'muzaaf_i': 'ِ', 'muzaaf_a': 'َ'}[tip] + k[2] + 'ْ'])
    E += [T('Muzâ‘afta emir ve cezm', ["Muzâri‘", "Emir (idgâmlı)", "Lemli (idgâmlı ya da izhârlı)"], rows),
          kur_tahlil('Kur’an’dan muzâ‘af ve lefîf', Qp(lambda w, s, r: s[1] == 'V' and kisim_of(r) in ('Muzâ‘af', 'Lefîf'), 6), rnd, f_kisim_kalip)]
    return E

@unit('Mehmûz ve genel kıyas', 'المهموز والقياس', ['4.25', '4.26', '4.27'], 'Mu‘tel fiiller', ['Sâkin ve harekeli hemzenin tahfîfini uygulamak', '«خُذْ، كُلْ، مُرْ» istisnasını bilmek', 'Hiç görmediğin bir mu‘tel fiili sahihe kıyasla çekmek'])
def u28(rnd):
    E = [dy(('Sâkin hemze, öncesi dammeli ise vâva çevrilebilir.', True, '«يُومِنُ».'), ('«خُذْ» kıyasa uygundur.', False, 'Kıyas dışıdır; çok kullanım.'), ('«اِسْتَحْوَذَ» i‘lâlsiz gelmiştir.', True, '')), ARA]
    for tip, key, n in [('mehmuz_f', 'muz', 6), ('mehmuz_a', 'emr', 4), ('mehmuz_l', 'mazi', 6)]:
        k = mkok(tip, 1, rnd)[0]; c = mutel.cekM(tip, k); E.append(cek_tab(f'{ {"muz": "Muzâri‘", "emr": "Emir", "mazi": "Mâzî"}[key]}: «{dict(c[key])[1 if key != "emr" else 7]}» ({mm(tip, k)})', c[key], n, rnd))
    E += [T('Hemzenin tahfîfi', ["Asıl", "Tahfîfli"], [['يَأْكُلُ', '?يَاكُلُ'], ['يُؤْمِنُ', '?يُومِنُ'], ['بِئْسَ', '?بِيسَ'], ['اِسْأَلْ', '?سَلْ'], ['أَأْكُلُ', '?آكُلُ'], ['اِئْذَنْ', '?إِيذَنْ']]),
          kur_tahlil('Kur’an’dan mehmûz fiiller', Qp(lambda w, s, r: s[1] == 'V' and kisim_of(r) == 'Mehmûz', 5), rnd, f_kisim_kalip), kloz_m(['4.27'], 2, rnd)]
    return E

def deneme(rnd):
    E = [{"tip": "bilgi", "baslik": "Genel deneme", "p": ['Maksûd’un bütün fasıllarından karışık sorular. Kitaba bakmadan çözün; hedef her etkinlikte %80.']}]
    rows = []
    for tip in rnd.sample(list(mutel.TIP), 10):
        k = mkok(tip, 1, rnd)[0]; c = mutel.cekM(tip, k); rows.append([dict(c['mazi'])[1], '?' + dict(c['muz'])[1], '?' + dict(c['emr'])[7], '?' + c['fail']])
    E.append(T('Mu‘tel tasrîf (10)', ["Mâzî", "Muzâri‘", "Emir", "İsm-i fâil"], rows))
    E.append(tasrif(['ifal', 'tefaul', 'istifal', 'iftial', 'mufaale'], 1, rnd))
    ws = []
    for k in ['Ecvef', 'Nâkıs', 'Misâl', 'Lefîf', 'Muzâ‘af', 'Mehmûz', 'Ecvef', 'Nâkıs']: ws += kuran_kisim(k, 3, atla=[Q.yalin(w[3]) for w in ws])[-1:]
    E.append(kur_tahlil('Kur’an’dan kelimeler (8)', ws, rnd, f_kisim_kalip))
    E.append(dy(('«مَرْجِعٌ» masdar olarak şâz kesrelidir.', True, ''), ('Mezîdde mîmî masdar ile ism-i fâil aynı lafızdır.', False, 'Mef‘ûl ile aynı.'), ('«اِصْطَبَرَ»de tâ «ط»ye dönmüştür.', True, ''), ('«قُلْنَ»de fâ’nın dammesi düşen vâva delâlet eder.', True, ''), ('«لَنْ يَخْشَى»de fetha zâhirdir.', False, 'Takdîrî.'), ('«قِ» emri vakıfta «قِهْ» olur.', True, ''), ('Muzâ‘afta «مَدَدْتُ» idgâmlı yazılır.', False, 'İzhâr lâzım.'), ('Maksûd’a göre rubâî bâbların hepsi müteaddîdir (دَرْبَخَ hariç).', True, '')))
    return E

if __name__ == '__main__':
    UN = []
    for i, (ad, ar, refs, grup, hedef, fn) in enumerate(UNITS):
        rnd = random.Random('maksud' + str(i))
        E = [hatirla(refs)] + [e for e in fn(rnd) if e and (e.get('maddeler', 1) or e.get('satirlar') or e.get('ciftler'))]
        UN.append({"ad": ad, "ar": ar, "grup": grup, "bolum": int(refs[0].split('.')[0]), "hedef": hedef, "etkinlik": E})
    UN.append({"ad": "Genel deneme", "ar": "اختبار عام", "grup": "Genel deneme", "hedef": ['Bütün fasılları karışık sorularda uygulamak'], "etkinlik": deneme(random.Random('maksud-d'))})
    A = [U['ad'] for U in UN]
    def g(*ix): return [[f'Ünite {i + 1}: {A[i]}', f'#/calisma/maksud/{i}'] for i in ix]
    OKU = ['Maksûd’da ilgili paragrafları ve şerhlerini okuyun', '#/oku/maksud']; TEK = [['Bugünün tekrarı', '#/tekrar'], ['Maksûd alıştırması', '#/oku/maksud/alistirma']]
    PROG = [{"ad": "Mukaddime ve bâblar", "is": [OKU] + g(0, 1, 2)}, {"ad": "Masdar ve mîmî kalıplar", "is": [OKU] + g(3, 4, 5)}, {"ad": "Tekrar", "is": TEK},
            {"ad": "Mâzî, meçhûl, emir", "is": [OKU] + g(6, 7, 8)}, {"ad": "Fâil, mef‘ûl, mübalağa", "is": [OKU] + g(9, 10)}, {"ad": "Tekrar", "is": TEK + [['Yanlışlarım', '#/yanlislar']]},
            {"ad": "Sahih tasrîf ve te’kîd", "is": [OKU] + g(11, 12)}, {"ad": "Mezîd tasrîfi", "is": [OKU] + g(13, 14, 15)}, {"ad": "Faydalar 1", "is": [OKU] + g(16, 17)},
            {"ad": "Faydalar 2", "is": [OKU] + g(18, 19)}, {"ad": "Tekrar", "is": TEK},
            {"ad": "Mu‘tel tarifleri, elife çevirme", "is": [OKU] + g(20, 21)}, {"ad": "Ecvef ve nakil", "is": [OKU] + g(22, 23)}, {"ad": "Mu‘tel fâil-mef‘ûl, emir", "is": [OKU] + g(24, 25)},
            {"ad": "Lefîf, muzâ‘af, mehmûz", "is": [OKU] + g(26, 27)}, {"ad": "Tekrar", "is": TEK + [['Zayıf konularım', '#/rapor']]},
            {"ad": "Genel deneme", "is": g(len(UN) - 1)}, {"ad": "Bitiriş", "is": [['Maksûd alıştırması: %80 üstü', '#/oku/maksud/alistirma'], ['Sıradaki kitap: İzzî', '#/kitap/izzi']]}]
    yaz('maksud', {"id": "maksud", "baslik": "Maksûd Çalışma Kitabı",
      "giris": "Maksûd’un fasılları 28 üniteye bölündü; sonda genel deneme var. Her ünitede şerhten hatırlatma ve doğru-yanlış, ardından geniş Pekiştirme: yeni köklerle türetme ve çekim (mezîd ve mu‘tel çekim tabloları), Kur’an’dan kelimeler, adım adım i‘lâl ve Maksûd metninden boşluk doldurma. Arapça cevaplarda hareke şart değildir.",
      "uniteler": UN, "program": PROG})
