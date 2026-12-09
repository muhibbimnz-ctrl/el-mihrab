"""Mezîd, rubâî ve mülhak bâbların sâlim kökten çekimi (çalışma kitapları için).
Şablonlarda 1 2 3 4 kökün harfleridir. U ile biten anahtarlar, son iki harf aynı olan (idgâmlı) bâbların
çözülmüş (fekk) şeklidir: «اِحْمَرَّ» → «اِحْمَرَرْتُ»."""
F, Ki, D, S, SH = 'َ', 'ِ', 'ُ', 'ْ', 'ّ'
MAZI = [None, F, F+'ا', D+'وا', F+'تْ', F+'تَا', S+'نَ', S+'تَ', S+'تُمَا', S+'تُمْ', S+'تِ', S+'تُمَا', S+'تُنَّ', S+'تُ', S+'نَا']
PRE = [None, 'ي','ي','ي','ت','ت','ي','ت','ت','ت','ت','ت','ت','أ','ن']
MERFU = [None, D, F+'انِ', D+'ونَ', D, F+'انِ', S+'نَ', D, F+'انِ', D+'ونَ', Ki+'ينَ', F+'انِ', S+'نَ', D, D]
MANSUB = [None, F, F+'ا', D+'وا', F, F+'ا', S+'نَ', F, F+'ا', D+'وا', Ki+'ي', F+'ا', S+'نَ', F, F]
MECZUM = [None, S, F+'ا', D+'وا', S, F+'ا', S+'نَ', S, F+'ا', D+'وا', Ki+'ي', F+'ا', S+'نَ', S, S]
EMR = {7: S, 8: F+'ا', 9: D+'وا', 10: Ki+'ي', 11: F+'ا', 12: S+'نَ'}
ALL = list(range(1, 15)); HAZIR = [7, 8, 9, 10, 11, 12]

B = {}
def bab(k, ad, ar, mz, mu, pv, masdar, fail, meful, emr, mzM=None, muM=None, mzU=None, muU=None, emrU=None, lazim=False, model='', mana='', nevi=''):
    B[k] = dict(k=k, ad=ad, ar=ar, mz=mz, mu=mu, pv=pv, masdar=masdar, fail=fail, meful=meful, emr=emr, mzM=mzM, muM=muM, mzU=mzU, muU=muU, emrU=emrU, lazim=lazim, model=model, mana=mana, nevi=nevi)
# --- sülâsî mezîd: bir harf
bab('ifal', 'İf‘âl', 'أَفْعَلَ يُفْعِلُ إِفْعَالًا', 'أَ1ْ2َ3', '1ْ2ِ3', D, ['إِ1ْ2َا3ًا'], 'مُ1ْ2ِ3ٌ', 'مُ1ْ2َ3ٌ', 'أَ1ْ2ِ3', mzM='أُ1ْ2ِ3', muM='1ْ2َ3', model='كرم', nevi='Sülâsî mezîd — bir harf')
bab('tefil', 'Tef‘îl', 'فَعَّلَ يُفَعِّلُ تَفْعِيلًا', '1َ2َّ3', '1َ2ِّ3', D, ['تَ1ْ2ِي3ًا'], 'مُ1َ2ِّ3ٌ', 'مُ1َ2َّ3ٌ', '1َ2ِّ3', mzM='1ُ2ِّ3', muM='1َ2َّ3', model='فرح', nevi='Sülâsî mezîd — bir harf')
bab('mufaale', 'Mufâ‘ale', 'فَاعَلَ يُفَاعِلُ مُفَاعَلَةً وَفِعَالًا', '1َا2َ3', '1َا2ِ3', D, ['مُ1َا2َ3َةً', '1ِ2َا3ًا'], 'مُ1َا2ِ3ٌ', 'مُ1َا2َ3ٌ', '1َا2ِ3', mzM='1ُو2ِ3', muM='1َا2َ3', model='قتل', nevi='Sülâsî mezîd — bir harf')
# --- iki harf
bab('infial', 'İnfi‘âl', 'اِنْفَعَلَ يَنْفَعِلُ اِنْفِعَالًا', 'اِنْ1َ2َ3', 'نْ1َ2ِ3', F, ['اِنْ1ِ2َا3ًا'], 'مُنْ1َ2ِ3ٌ', 'مُنْ1َ2َ3ٌ', 'اِنْ1َ2ِ3', mzM='اُنْ1ُ2ِ3', muM='نْ1َ2َ3', lazim=True, model='كسر', nevi='Sülâsî mezîd — iki harf')
bab('iftial', 'İfti‘âl', 'اِفْتَعَلَ يَفْتَعِلُ اِفْتِعَالًا', 'اِ1ْتَ2َ3', '1ْتَ2ِ3', F, ['اِ1ْتِ2َا3ًا'], 'مُ1ْتَ2ِ3ٌ', 'مُ1ْتَ2َ3ٌ', 'اِ1ْتَ2ِ3', mzM='اُ1ْتُ2ِ3', muM='1ْتَ2َ3', model='جمع', nevi='Sülâsî mezîd — iki harf')
bab('ifilal', 'İf‘ilâl', 'اِفْعَلَّ يَفْعَلُّ اِفْعِلَالًا', 'اِ1ْ2َ3ّ', '1ْ2َ3ّ', F, ['اِ1ْ2ِ3َا3ًا'], 'مُ1ْ2َ3ٌّ', None, 'اِ1ْ2َ3ّ', mzU='اِ1ْ2َ3َ3', muU='1ْ2َ3ِ3', emrU='اِ1ْ2َ3ِ3', lazim=True, model='حمر', nevi='Sülâsî mezîd — iki harf')
bab('tefaul', 'Tefa‘‘ul', 'تَفَعَّلَ يَتَفَعَّلُ تَفَعُّلًا', 'تَ1َ2َّ3', 'تَ1َ2َّ3', F, ['تَ1َ2ُّ3ًا'], 'مُتَ1َ2ِّ3ٌ', 'مُتَ1َ2َّ3ٌ', 'تَ1َ2َّ3', mzM='تُ1ُ2ِّ3', muM='تَ1َ2َّ3', model='كلم', nevi='Sülâsî mezîd — iki harf')
bab('tefaaul', 'Tefâ‘ul', 'تَفَاعَلَ يَتَفَاعَلُ تَفَاعُلًا', 'تَ1َا2َ3', 'تَ1َا2َ3', F, ['تَ1َا2ُ3ًا'], 'مُتَ1َا2ِ3ٌ', 'مُتَ1َا2َ3ٌ', 'تَ1َا2َ3', mzM='تُ1ُو2ِ3', muM='تَ1َا2َ3', model='بعد', nevi='Sülâsî mezîd — iki harf')
# --- üç harf
bab('istifal', 'İstif‘âl', 'اِسْتَفْعَلَ يَسْتَفْعِلُ اِسْتِفْعَالًا', 'اِسْتَ1ْ2َ3', 'سْتَ1ْ2ِ3', F, ['اِسْتِ1ْ2َا3ًا'], 'مُسْتَ1ْ2ِ3ٌ', 'مُسْتَ1ْ2َ3ٌ', 'اِسْتَ1ْ2ِ3', mzM='اُسْتُ1ْ2ِ3', muM='سْتَ1ْ2َ3', model='خرج', nevi='Sülâsî mezîd — üç harf')
bab('ifiial', 'İf‘î‘âl', 'اِفْعَوْعَلَ يَفْعَوْعِلُ اِفْعِيعَالًا', 'اِ1ْ2َوْ2َ3', '1ْ2َوْ2ِ3', F, ['اِ1ْ2ِي2َا3ًا'], 'مُ1ْ2َوْ2ِ3ٌ', None, 'اِ1ْ2َوْ2ِ3', lazim=True, model='عشب', nevi='Sülâsî mezîd — üç harf')
bab('ifivval', 'İf‘ivvâl', 'اِفْعَوَّلَ يَفْعَوِّلُ اِفْعِوَّالًا', 'اِ1ْ2َوَّ3', '1ْ2َوِّ3', F, ['اِ1ْ2ِوَّا3ًا'], 'مُ1ْ2َوِّ3ٌ', None, 'اِ1ْ2َوِّ3', lazim=True, model='جلذ', nevi='Sülâsî mezîd — üç harf')
bab('ifilal2', 'İf‘îlâl', 'اِفْعَالَّ يَفْعَالُّ اِفْعِيلَالًا', 'اِ1ْ2َا3ّ', '1ْ2َا3ّ', F, ['اِ1ْ2ِي3َا3ًا'], 'مُ1ْ2َا3ٌّ', None, 'اِ1ْ2َا3ّ', mzU='اِ1ْ2َا3َ3', muU='1ْ2َا3ِ3', emrU='اِ1ْ2َا3ِ3', lazim=True, model='حمر', nevi='Sülâsî mezîd — üç harf')
# --- rubâî mücerred ve mülhakları (4 harf; 1 2 3 4)
R4 = dict(pv=D)
bab('falele', 'Fa‘lele (rubâî mücerred)', 'فَعْلَلَ يُفَعْلِلُ فَعْلَلَةً وَفِعْلَالًا', '1َ2ْ3َ4', '1َ2ْ3ِ4', D, ['1َ2ْ3َ4َةً', '1ِ2ْ3َا4ًا'], 'مُ1َ2ْ3ِ4ٌ', 'مُ1َ2ْ3َ4ٌ', '1َ2ْ3ِ4', mzM='1ُ2ْ3ِ4', muM='1َ2ْ3َ4', model='دحرج', nevi='Rubâî mücerred')
bab('fevale', 'Fev‘ale', 'فَوْعَلَ يُفَوْعِلُ فَوْعَلَةً وَفِيعَالًا', '1َوْ2َ3', '1َوْ2ِ3', D, ['1َوْ2َ3َةً', '1ِي2َا3ًا'], 'مُ1َوْ2ِ3ٌ', None, '1َوْ2ِ3', lazim=True, model='حقل', nevi='Mülhak bi-dahrece')
bab('feyale', 'Fey‘ale', 'فَيْعَلَ يُفَيْعِلُ فَيْعَلَةً وَفِيعَالًا', '1َيْ2َ3', '1َيْ2ِ3', D, ['1َيْ2َ3َةً', '1ِي2َا3ًا'], 'مُ1َيْ2ِ3ٌ', 'مُ1َيْ2َ3ٌ', '1َيْ2ِ3', mzM='1ُيْ2ِ3', muM='1َيْ2َ3', model='بطر', nevi='Mülhak bi-dahrece')
bab('favele', 'Fa‘vele', 'فَعْوَلَ يُفَعْوِلُ فَعْوَلَةً وَفِعْوَالًا', '1َ2ْوَ3', '1َ2ْوِ3', D, ['1َ2ْوَ3َةً', '1ِ2ْوَا3ًا'], 'مُ1َ2ْوِ3ٌ', 'مُ1َ2ْوَ3ٌ', '1َ2ْوِ3', mzM='1ُ2ْوِ3', muM='1َ2ْوَ3', model='جهر', nevi='Mülhak bi-dahrece')
bab('fayele', 'Fa‘yele', 'فَعْيَلَ يُفَعْيِلُ فَعْيَلَةً وَفِعْيَالًا', '1َ2ْيَ3', '1َ2ْيِ3', D, ['1َ2ْيَ3َةً', '1ِ2ْيَا3ًا'], 'مُ1َ2ْيِ3ٌ', None, '1َ2ْيِ3', lazim=True, model='عثر', nevi='Mülhak bi-dahrece')
bab('celbebe', 'Fa‘lele (celbebe)', 'فَعْلَلَ يُفَعْلِلُ فَعْلَلَةً وَفِعْلَالًا', '1َ2ْ3َ3', '1َ2ْ3ِ3', D, ['1َ2ْ3َ3َةً', '1ِ2ْ3َا3ًا'], 'مُ1َ2ْ3ِ3ٌ', 'مُ1َ2ْ3َ3ٌ', '1َ2ْ3ِ3', mzM='1ُ2ْ3ِ3', muM='1َ2ْ3َ3', model='جلب', nevi='Mülhak bi-dahrece')
# --- rubâî mezîd ve mülhakları
bab('tefalul', 'Tefa‘lül', 'تَفَعْلَلَ يَتَفَعْلَلُ تَفَعْلُلًا', 'تَ1َ2ْ3َ4', 'تَ1َ2ْ3َ4', F, ['تَ1َ2ْ3ُ4ًا'], 'مُتَ1َ2ْ3ِ4ٌ', None, 'تَ1َ2ْ3َ4', lazim=True, model='دحرج', nevi='Rubâî mezîd — bir harf')
bab('ifinlal', 'İf‘inlâl', 'اِفْعَنْلَلَ يَفْعَنْلِلُ اِفْعِنْلَالًا', 'اِ1ْ2َنْ3َ4', '1ْ2َنْ3ِ4', F, ['اِ1ْ2ِنْ3َا4ًا'], 'مُ1ْ2َنْ3ِ4ٌ', None, 'اِ1ْ2َنْ3ِ4', lazim=True, model='حرجم', nevi='Rubâî mezîd — iki harf')
bab('ifillal', 'İf‘illâl', 'اِفْعَلَلَّ يَفْعَلِلُّ اِفْعِلَّالًا', 'اِ1ْ2َ3َ4ّ', '1ْ2َ3ِ4ّ', F, ['اِ1ْ2ِ3ْ4َا4ًا'], 'مُ1ْ2َ3ِ4ٌّ', None, 'اِ1ْ2َ3ِ4ّ', mzU='اِ1ْ2َ3ْ4َ4', muU='1ْ2َ3ْ4ِ4', emrU='اِ1ْ2َ3ْ4ِ4', lazim=True, model='قشعر', nevi='Rubâî mezîd — iki harf')
bab('tecelbebe', 'Tefa‘lül (tecelbebe)', 'تَفَعْلَلَ يَتَفَعْلَلُ تَفَعْلُلًا', 'تَ1َ2ْ3َ3', 'تَ1َ2ْ3َ3', F, ['تَ1َ2ْ3ُ3ًا'], 'مُتَ1َ2ْ3ِ3ٌ', None, 'تَ1َ2ْ3َ3', lazim=True, model='جلب', nevi='Mülhak bi-tedahrece')
bab('tefevul', 'Tefev‘ul', 'تَفَوْعَلَ يَتَفَوْعَلُ تَفَوْعُلًا', 'تَ1َوْ2َ3', 'تَ1َوْ2َ3', F, ['تَ1َوْ2ُ3ًا'], 'مُتَ1َوْ2ِ3ٌ', None, 'تَ1َوْ2َ3', lazim=True, model='جرب', nevi='Mülhak bi-tedahrece')
bab('tefeyul', 'Tefey‘ul', 'تَفَيْعَلَ يَتَفَيْعَلُ تَفَيْعُلًا', 'تَ1َيْ2َ3', 'تَ1َيْ2َ3', F, ['تَ1َيْ2ُ3ًا'], 'مُتَ1َيْ2ِ3ٌ', None, 'تَ1َيْ2َ3', lazim=True, model='شطن', nevi='Mülhak bi-tedahrece')
bab('tefavul', 'Tefa‘vul', 'تَفَعْوَلَ يَتَفَعْوَلُ تَفَعْوُلًا', 'تَ1َ2ْوَ3', 'تَ1َ2ْوَ3', F, ['تَ1َ2ْوُ3ًا'], 'مُتَ1َ2ْوِ3ٌ', None, 'تَ1َ2ْوَ3', lazim=True, model='رهك', nevi='Mülhak bi-tedahrece')
bab('ifinlal2', 'İf‘inlâl (ik‘ansese)', 'اِفْعَنْلَلَ يَفْعَنْلِلُ اِفْعِنْلَالًا', 'اِ1ْ2َنْ3َ3', '1ْ2َنْ3ِ3', F, ['اِ1ْ2ِنْ3َا3ًا'], 'مُ1ْ2َنْ3ِ3ٌ', None, 'اِ1ْ2َنْ3ِ3', lazim=True, model='قعس', nevi='Mülhak bi-ihrancema')

def doldur(t, kok):
    for i, h in enumerate(kok, 1): t = t.replace(str(i), h)
    return t
def ek(stem, suf, U=None):
    """idgâmlı köklerde sâkinle başlayan ek gelince çözülmüş (fekk) şekil kullanılır"""
    if stem.endswith(SH):
        if suf and suf[0] == S: return U + suf
        if suf == '': return stem
        return stem + suf
    if suf[:1] == S and suf[1:2] == stem[-1:] and stem[-1] in 'نت': return stem + SH + suf[2:]
    return stem + suf
def cek(bk, kok):
    b = B[bk]; d = lambda t: doldur(t, kok) if t else None
    mz, mu, mzU, muU = d(b['mz']), d(b['mu']), d(b['mzU']), d(b['muU'])
    mzM, muM = d(b['mzM']), d(b['muM'])
    out = {}
    out['mazi'] = [(si, ek(mz, MAZI[si], mzU)) for si in ALL]
    out['muz'] = [(si, PRE[si] + b['pv'] + ek(mu, MERFU[si], muU)) for si in ALL]
    out['lan'] = [(si, 'لَنْ ' + PRE[si] + b['pv'] + ek(mu, MANSUB[si], muU)) for si in ALL]
    cz = lambda si, st, U, pv: PRE[si] + pv + (st + F if st.endswith(SH) and MECZUM[si] == S else ek(st, MECZUM[si], U))
    out['lam'] = [(si, 'لَمْ ' + cz(si, mu, muU, b['pv'])) for si in ALL]
    out['nehy'] = [(si, 'لَا ' + cz(si, mu, muU, b['pv'])) for si in ALL]
    em, emU = d(b['emr']), d(b['emrU'])
    out['emr'] = [(si, (em + F) if em.endswith(SH) and EMR[si] == S else ek(em, EMR[si], emU)) for si in HAZIR]
    if mzM and not b['lazim']:
        out['maziM'] = [(si, ek(mzM, MAZI[si])) for si in ALL]
        out['muzM'] = [(si, PRE[si] + D + ek(muM, MERFU[si])) for si in ALL]
    out['masdar'] = [d(x) for x in b['masdar']]
    out['fail'] = d(b['fail']); out['meful'] = d(b['meful']) if not b['lazim'] and b['meful'] else None
    return out

if __name__ == '__main__':
    import sys
    for k, kok in [('ifal', 'كرم'), ('tefil', 'فرح'), ('mufaale', 'قتل'), ('infial', 'كسر'), ('iftial', 'جمع'), ('ifilal', 'حمر'), ('tefaul', 'كلم'), ('tefaaul', 'بعد'),
                   ('istifal', 'خرج'), ('ifiial', 'عشب'), ('ifivval', 'جلذ'), ('ifilal2', 'حمر'), ('falele', 'دحرج'), ('fevale', 'حقل'), ('feyale', 'بطر'), ('favele', 'جهر'),
                   ('fayele', 'عثر'), ('celbebe', 'جلب'), ('tefalul', 'دحرج'), ('ifinlal', 'حرجم'), ('ifillal', 'قشعر'), ('tecelbebe', 'جلب'), ('tefevul', 'جرب'), ('tefeyul', 'شطن'),
                   ('tefavul', 'رهك'), ('ifinlal2', 'قعس')]:
        c = cek(k, kok)
        print(k, c['mazi'][0][1], c['muz'][0][1], '/'.join(c['masdar']), c['fail'], c['meful'] or '-', c['emr'][0][1], '|', c['mazi'][12][1], c['muz'][5][1], c['emr'][5][1], c['lam'][0][1], (c.get('maziM') or [[0, '-']])[0][1], (c.get('muzM') or [[0, '-']])[0][1])

HV = 'َُِْ'
def hemze(s):
    """kelime ortasındaki hemzenin yazılışı: kesre → ئ, damme → ؤ, aksi hâlde أ"""
    out = list(s)
    for i, ch in enumerate(s):
        if ch != 'أ' or i == 0 or s[i - 1] == ' ': continue
        kendi = s[i + 1] if i + 1 < len(s) else ''
        j = i - 1
        while j >= 0 and s[j] not in HV: j -= 1
        onc = s[j] if j >= 0 else ''
        if kendi == Ki or onc == Ki: out[i] = 'ئ'
        elif kendi == D or onc == D: out[i] = 'ؤ'
    return ''.join(out)
def cek2(bk, kok):
    c = cek(bk, kok)
    f = lambda v: hemze(v) if isinstance(v, str) else v
    return {k: ([(a, f(b)) for a, b in v] if isinstance(v, list) and v and isinstance(v[0], tuple) else [f(x) for x in v] if isinstance(v, list) else f(v)) for k, v in c.items()}

# --- sonu yâ (elif-i maksûre) olan mülhaklar: سَلْقَى، تَسَلْقَى، اِسْلَنْقَى
NAKIS = {
 'selka': dict(ad='Fa‘lâ', ar='فَعْلَى يُفَعْلِي فَعْلَيَةً وَفِعْلَاءً', mz='1َ2ْ3َ', mu='1َ2ْ3ِ', pv=D, tip='i', masdar=['1َ2ْ3َيَةً', '1ِ2ْ3َاءً'], fail='مُ1َ2ْ3ٍ', emr='1َ2ْ3ِ', lazim=False, nevi='Mülhak bi-dahrece'),
 'teselka': dict(ad='Tefa‘lâ', ar='تَفَعْلَى يَتَفَعْلَى تَفَعْلِيًا', mz='تَ1َ2ْ3َ', mu='تَ1َ2ْ3َ', pv=F, tip='a', masdar=['تَ1َ2ْ3ِيًا'], fail='مُتَ1َ2ْ3ٍ', emr='تَ1َ2ْ3َ', lazim=True, nevi='Mülhak bi-tedahrece'),
 'islenka': dict(ad='İf‘inlâ', ar='اِفْعَنْلَى يَفْعَنْلِي اِفْعِنْلَاءً', mz='اِ1ْ2َنْ3َ', mu='1ْ2َنْ3ِ', pv=F, tip='i', masdar=['اِ1ْ2ِنْ3َاءً'], fail='مُ1ْ2َنْ3ٍ', emr='اِ1ْ2َنْ3ِ', lazim=True, nevi='Mülhak bi-ihrancema'),
}
MZN = [None, 'ى', 'يَا', 'وْا', 'تْ', 'تَا', 'يْنَ', 'يْتَ', 'يْتُمَا', 'يْتُمْ', 'يْتِ', 'يْتُمَا', 'يْتُنَّ', 'يْتُ', 'يْنَا']
MUI = [None, 'ي', 'يَانِ', '-ونَ', 'ي', 'يَانِ', 'ينَ', 'ي', 'يَانِ', '-ونَ', 'ينَ', 'يَانِ', 'ينَ', 'ي', 'ي']
MUA = [None, 'ى', 'يَانِ', 'وْنَ', 'ى', 'يَانِ', 'يْنَ', 'ى', 'يَانِ', 'وْنَ', 'يْنَ', 'يَانِ', 'يْنَ', 'ى', 'ى']
EMI = {7: '', 8: 'يَا', 9: '-وا', 10: 'ي', 11: 'يَا', 12: 'ينَ'}
EMA = {7: '', 8: 'يَا', 9: 'وْا', 10: 'يْ', 11: 'يَا', 12: 'يْنَ'}
def cekN(bk, kok):
    b = NAKIS[bk]; d = lambda t: doldur(t, kok)
    mz, mu, em = d(b['mz']), d(b['mu']), d(b['emr'])
    def eki(st, e):
        if e.startswith('-'): return st[:-1] + D + e[1:]   # kesre → damme (يُسَلْقُونَ)
        return st + e
    out = {'mazi': [(si, mz[:-1] + (F if si in (2, 5) else '') + MZN[si] if si in (3,) else (mz + MZN[si] if si != 1 else mz + 'ى')) for si in ALL]}
    out['mazi'] = [(si, mz + 'ى' if si == 1 else mz + MZN[si] if si != 4 and si != 5 else mz + MZN[si]) for si in ALL]
    out['muz'] = [(si, PRE[si] + b['pv'] + (eki(mu, MUI[si]) if b['tip'] == 'i' else mu + MUA[si])) for si in ALL]
    out['emr'] = [(si, eki(em, EMI[si]) if b['tip'] == 'i' else em + EMA[si]) for si in HAZIR]
    out['masdar'] = [d(x) for x in b['masdar']]; out['fail'] = d(b['fail']); out['meful'] = None
    return out
