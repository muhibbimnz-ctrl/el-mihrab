"""Kısaltmalı i‘râb kaynağını (acur*.kisa) serh.py/banka biçimine açar:  python3 kisa.py girdi.kisa cikti.txt
Satır:  i: kelime KOD[:alâmet] [@âmil] [#not]   (boşluklu alâmet/âmilde _ kullanılır)
Âmil yazılmazsa: fâil/mef‘ûl → son fiil, mecrûr → son harf-i cer, muzâfun ileyh → önceki kelime, tâbi → tâbi."""
import sys, re
M = 'mebnî, mahallen '
KOD = {'M': ('fiil-i mâzî', 'mebnî', 0, '—'), 'MM': ('fiil-i mâzî (meçhûl)', 'mebnî', 0, '—'), 'E': ('fiil-i emir', 'mebnî', 0, '—'),
 'Z': ('fiil-i muzâri‘', 'merfû‘', 'damme', 'tecerrüd'), 'ZM': ('fiil-i muzâri‘ (meçhûl)', 'merfû‘', 'damme', 'tecerrüd'), 'ZN': ('fiil-i muzâri‘', 'mansûb', 'fetha', 'H'), 'ZJ': ('fiil-i muzâri‘', 'meczûm', 'sükûn', 'H'), 'ZJM': ('fiil-i muzâri‘ (meçhûl)', 'meczûm', 'sükûn', 'H'),
 'F': ('fâil', 'merfû‘', 'damme', 'V'), 'FZ': ('fâil', M + 'merfû‘', 0, 'V'), 'NF': ('nâib-i fâil', 'merfû‘', 'damme', 'V'),
 'MB': ('mef‘ûlün bih', 'mansûb', 'fetha', 'V'), 'MBZ': ('mef‘ûlün bih', M + 'mansûb', 0, 'V'), 'B1Z': ('birinci mef‘ûl', M + 'mansûb', 0, 'V'), 'B2': ('ikinci mef‘ûl', 'mansûb', 'fetha', 'V'), 'MT': ('mef‘ûl-i mutlak', 'mansûb', 'fetha', 'V'),
 'C': ('mecrûr', 'mecrûr', 'kesra', 'C'), 'CZ': ('mecrûr', M + 'mecrûr', 0, 'C'), 'I': ('muzâfun ileyh', 'mecrûr', 'kesra', 'P'), 'IZ': ('muzâfun ileyh', M + 'mecrûr', 0, 'P'),
 'MU': ('mübtedâ', 'merfû‘', 'damme', 'ibtidâ'), 'MUZ': ('mübtedâ', M + 'merfû‘', 0, 'ibtidâ'), 'H': ('haber', 'merfû‘', 'damme', 'ibtidâ'),
 'II': ('inne’nin ismi', 'mansûb', 'fetha', 'إِنَّ'), 'IH': ('inne’nin haberi', 'merfû‘', 'damme', 'إِنَّ'),
 'HC': ('harf-i cer', 'mebnî', 0, '—'), 'A': ('harf-i atf', 'mebnî', 0, '—'),
 'SR': ('sıfat', 'merfû‘', 'damme', 'tâbi'), 'SN': ('sıfat', 'mansûb', 'fetha', 'tâbi'), 'SC': ('sıfat', 'mecrûr', 'kesra', 'tâbi'),
 'TR': ('ma‘tûf', 'merfû‘', 'damme', 'tâbi'), 'TN': ('ma‘tûf', 'mansûb', 'fetha', 'tâbi'), 'TC': ('ma‘tûf', 'mecrûr', 'kesra', 'tâbi'), 'NK': ('nâkıs fiil (mâzî)', 'mebnî', 0, '—'), 'KI': ('kâne’nin ismi', 'merfû‘', 'damme', 'V'), 'KIZ': ('kâne’nin ismi', M + 'merfû‘', 0, 'V'), 'KH': ('kâne’nin haberi', 'mansûb', 'fetha', 'V'), 'HZ': ('haber', M + 'merfû‘', 0, 'ibtidâ'),
 'TY': ('temyîz', 'mansûb', 'fetha', 'V'), 'MS': ('müstesnâ', 'mansûb', 'fetha', 'إِلَّا'), 'ZR': ('zarf (mef‘ûlün fîh)', 'mansûb', 'fetha', 'V'), 'ML': ('mef‘ûlün leh', 'mansûb', 'fetha', 'V'), 'NZ': ('nâib-i fâil', M + 'merfû‘', 0, 'V'), 'HN': ('hâl', 'mansûb', 'fetha', 'V')}
KOD.update({
 'II': ('inne’nin ismi', 'mansûb', 'fetha', 'N'), 'IH': ('inne’nin haberi', 'merfû‘', 'damme', 'N'), 'IIZ': ('inne’nin ismi', M + 'mansûb', 0, 'N'), 'IHZ': ('inne’nin haberi', M + 'merfû‘', 0, 'N'),
 'B1': ('birinci mef‘ûl', 'mansûb', 'fetha', 'V'), 'B2Z': ('ikinci mef‘ûl', M + 'mansûb', 0, 'V'), 'KHZ': ('kâne’nin haberi', M + 'mansûb', 0, 'V'),
 'NAD': ('münâdâ', M + 'mansûb', 'damm üzere', 'nidâ'), 'NAM': ('münâdâ (muzâf)', 'mansûb', 'fetha', 'nidâ'),
 'TKR': ('te’kîd', 'merfû‘', 'damme', 'tâbi'), 'TKN': ('te’kîd', 'mansûb', 'fetha', 'tâbi'), 'TKC': ('te’kîd', 'mecrûr', 'kesra', 'tâbi'),
 'BR': ('bedel', 'merfû‘', 'damme', 'tâbi'), 'BN': ('bedel', 'mansûb', 'fetha', 'tâbi'), 'BC': ('bedel', 'mecrûr', 'kesra', 'tâbi'),
 'YR': ('atf-ı beyân', 'merfû‘', 'damme', 'tâbi'), 'YN': ('atf-ı beyân', 'mansûb', 'fetha', 'tâbi'), 'YC': ('atf-ı beyân', 'mecrûr', 'kesra', 'tâbi'),
 'LI': ('lâ-yı nefy-i cinsin ismi', M + 'mansûb', 'feth üzere', 'لَا'), 'MAH': ('mef‘ûlün maah', 'mansûb', 'fetha', 'V'), 'MTN': ('mef‘ûl-i mutlak nâibi', 'mansûb', 'fetha', 'V'),
 'ZRZ': ('zarf (mef‘ûlün fîh)', M + 'mansûb', 0, 'V'), 'ZS': ('fiil-i muzâri‘', 'mebnî', 0, '—'),
 'SF': ('fiil-i muzâri‘ (şart fiili)', 'meczûm', 'sükûn', 'H'), 'CF': ('fiil-i muzâri‘ (cevap fiili)', 'meczûm', 'sükûn', 'H'), 'SFM': ('fiil-i mâzî (şart fiili)', M + 'meczûm', 0, 'H'), 'CFM': ('fiil-i mâzî (cevap fiili)', M + 'meczûm', 0, 'H'),
 'HM': ('mukaddem haber', 'merfû‘', 'damme', 'ibtidâ'), 'HMZ': ('mukaddem haber', M + 'merfû‘', 0, 'ibtidâ'), 'MM2': ('muahhar mübtedâ', 'merfû‘', 'damme', 'ibtidâ'),
 'IF': ('ism-i fiil', 'mebnî', 0, '—'), 'NKZ': ('nâkıs fiil (muzâri‘)', 'merfû‘', 'damme', 'tecerrüd'), 'NKJ': ('nâkıs fiil (muzâri‘)', 'meczûm', 'sükûn', 'H'), 'NKN': ('nâkıs fiil (muzâri‘)', 'mansûb', 'fetha', 'H'), 'NKE': ('nâkıs fiil (emir)', 'mebnî', 0, '—')})
AL = {'v': 'vâv', 'e': 'elif', 'y': 'yâ', 'k': 'kesra', 'f': 'fetha', 'd': 'damme', 'ns': 'nûnun sübûtu', 'nh': 'nûnun hazfi', 'td': 'takdîrî damme', 'tf': 'takdîrî fetha', 'tk': 'takdîrî kesra', 'hz': 'illet harfinin hazfi', 'nhu': 'nûnun hazfi üzere', 'hzu': 'illet harfinin hazfi üzere', 'ku': 'kesr üzere', 'fu': 'feth üzere', 'du': 'damm üzere', 'su': 'sükûn üzere', 'mf': 'mukadder feth üzere'}
HARF = {'tahkik': 'tahkik harfi', 'soru': 'istifhâm harfi', 'cezm': 'cezm harfi', 'nasb': 'nasb harfi', 'nehiy': 'nehiy lâ’sı', 'şart': 'şart harfi', 'red': 'red‘ harfi', 'istikbal': 'istikbâl harfi', 'inne': 'inne (tekîd ve nasb harfi)', 'nida': 'nidâ harfi', 'emir': 'emir lâmı', 'cevap': 'cevap fâ’sı', 'istinaf': 'isti’nâf harfi', 'nefiy': 'nefiy harfi', 'hasr': 'istisnâ edatı (hasr için; amel etmez)', 'istisna': 'istisnâ edatı', 'cins': 'lâ-yı nefy-i cins', 'idrab': 'idrâb harfi',
 'lam': 'lâm-ı ibtidâ (te’kîd)', 'masdar': 'masdar harfi', 'nun': 'nûn-ı te’kîd', 'te': 'te’nîs tâ’sı', 'hitap': 'hitâb harfi', 'fasl': 'fasl zamiri (mahalli yok)', 'hal': 'vâv-ı hâliyye', 'fucae': 'müfâcee edatı', 'leyse': 'leyse’ye benzeyen harf', 'sebep': 'sebebiyye fâ’sı', 'maiyye': 'vâv-ı maiyye', 'tenbih': 'tenbîh harfi', 'tafsil': 'şart ve tafsîl harfi', 'kaffe': 'kâffe (ameli durduran) mâ', 'muhaffef': 'muhaffef inne (te’kîd harfi)', 'zaid': 'zâid harf', 'kasem': 'kasem cevabının lâmı', 'imtina': 'imtinâ‘ harfi', 'vikaye': 'nûn-ı vikâye', 'farika': 'lâm-ı fârika'}
def ses(w):
    s = w[-2:] if w[-1] == 'ّ' else w[-1:]
    return 'damm üzere' if 'ُ' in s else 'feth üzere' if 'َ' in s else 'kesr üzere' if 'ِ' in s else 'sükûn üzere'
def mazi(w):
    """mâzînin binâ alâmeti: bitişik merfû‘ zamirle sükûn, vâvla damm, diğerlerinde feth"""
    if re.search(r'(ْ|تّ)(تُ|تَ|تِ|تُمْ|تُمُ|تُمَا|تُنَّ|نَا|نَ|ُ|َ)$', w): return 'sükûn üzere'
    if re.search(r'وْ?ا?$', w): return 'damm üzere'
    if re.search(r'َ(تْ|تِ|تَا)$', w): return 'feth üzere'
    if re.search(r'َ[اى]$', w): return 'mukadder feth üzere'
    return ses(w)
def ac(s, D):
    m = re.match(r'(\S+) (\S+?)(?::(\S+))?(?: @(\S+))?(?: #(.*))?$', s)
    if not m: raise SystemExit('anlaşılmadı: ' + s)
    w, k, al, am, nt = m.groups(); w = w.replace('_', ' '); al = AL.get(al, (al or '').replace('_', ' ')); nt = nt or ''
    if k.startswith('='):
        g, i = k[1:].replace('_', ' ').split('/'); am = am or '—'; al = al or ses(w)
    elif k.startswith('X='): g, i = HARF[k[2:]], 'mebnî'; al = al or ses(w); am = '—'
    else:
        g, i, a0, a = KOD[k]; al = al or a0 or (mazi(w) if k in ('M', 'MM', 'NK', 'SFM', 'CFM') else ses(w))
        am = am or {'V': D.get('V', '?'), 'C': D.get('C', '?'), 'P': D.get('P', '?'), 'H': D.get('H', '?'), 'N': D.get('N', 'إِنَّ')}.get(a, a)
    if am == '?': raise SystemExit('âmil yok: ' + s)
    if k in ('M', 'MM', 'E', 'Z', 'ZN', 'ZJ', 'ZJM', 'ZM', 'NK', 'ZS', 'SF', 'CF', 'SFM', 'CFM', 'IF', 'NKZ', 'NKJ', 'NKN', 'NKE'): D['V'] = w
    if k == 'X=inne': D['N'] = w
    if k[0] == '=' and re.match('fiil-i|tâm fiil|nâkıs fiil', g): D['V'] = w
    if k == 'HC': D['C'] = w
    if k in ('X=cezm', 'X=nasb', 'X=nehiy', 'X=şart', 'X=emir'): D['H'] = w
    D['P'] = w
    return f'i: {w} | {g} | {i} | {al} | {am.replace("_", " ")} | {nt}'.rstrip(' |')+(' |' if not nt else '')
def satir(l):
    """Tek satırlık cümle (Katr'dan itibaren):  a: 2:3 ~meâl | kelime KOD ; kelime+ KOD ; …
    a: âyet · h: hadis (kitap[:no]) · s: şâhid beyti · c: örnek cümle. Sonunda + olan parça sonrakine bitişik yazılır."""
    t, v = l.split(':', 1); b, g = v.split(' | ', 1); q, _, me = b.partition('~'); q = q.strip(); D, I, c = {}, [], ''
    for x in g.split(' ; '):
        x = x.strip(); w, r = x.split(' ', 1); bit = w.endswith('+'); w = w.rstrip('+')
        I.append(ac(w + ' ' + r, D)); w = w.replace('_', ' ')
        if len(c) > 1 and c[-1] == 'ْ' and w[0] == c[-2] == 'ن': c = c[:-1] + 'ّ' + w[1:]   # مِنْ+نَا → مِنَّا
        else: c += w
        c += '' if bit else ' '
    c = c.strip(); on = {'a': f'{q} | ﴿{c}﴾', 'h': f'h:{q} | {c}', 's': f'ş | {c}', 'c': c}[t]
    return ['ir: ' + on + (f' ~~ {me.strip()}' if me.strip() else '')] + I
if __name__ == '__main__':
    O, D = [], {}
    for n, l in enumerate(open(sys.argv[1], encoding='utf8'), 1):
        l = l.rstrip('\n')
        if l.startswith('ir:'): D = {}
        try:
          if re.match('[ahsc]: ', l): O += satir(l); continue
          O.append(ac(l[3:].strip(), D) if l.startswith('i: ') else l)
        except (KeyError, ValueError) as x: raise SystemExit(f'{n}: {l}: {x!r}')
    open(sys.argv[2], 'w', encoding='utf8').write('\n'.join(O) + '\n')
