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
HARF = {'tahkik': 'tahkik harfi', 'soru': 'istifhâm harfi', 'cezm': 'cezm harfi', 'nasb': 'nasb harfi', 'nehiy': 'nehiy lâ’sı', 'şart': 'şart harfi', 'red': 'red‘ harfi', 'istikbal': 'istikbâl harfi', 'inne': 'inne (tekîd ve nasb harfi)', 'nida': 'nidâ harfi', 'emir': 'emir lâmı', 'cevap': 'cevap fâ’sı', 'istinaf': 'isti’nâf harfi', 'nefiy': 'nefiy harfi', 'hasr': 'istisnâ edatı (hasr için; amel etmez)', 'istisna': 'istisnâ edatı', 'cins': 'lâ-yı nefy-i cins', 'idrab': 'idrâb harfi'}
def ses(w):
    s = w[-2:] if w[-1] == 'ّ' else w[-1:]
    return 'damm üzere' if 'ُ' in s else 'feth üzere' if 'َ' in s else 'kesr üzere' if 'ِ' in s else 'sükûn üzere'
def ac(s, D):
    m = re.match(r'(\S+) (\S+?)(?::(\S+))?(?: @(\S+))?(?: #(.*))?$', s)
    if not m: raise SystemExit('anlaşılmadı: ' + s)
    w, k, al, am, nt = m.groups(); w = w.replace('_', ' '); al = (al or '').replace('_', ' '); nt = nt or ''
    if k.startswith('='):
        g, i = k[1:].replace('_', ' ').split('/'); am = am or '—'; al = al or ses(w)
    elif k.startswith('X='): g, i = HARF[k[2:]], 'mebnî'; al = al or ses(w); am = '—'
    else:
        g, i, a0, a = KOD[k]; al = al or a0 or ses(w)
        am = am or {'V': D.get('V', '?'), 'C': D.get('C', '?'), 'P': D.get('P', '?'), 'H': D.get('H', '?')}.get(a, a)
    if am == '?': raise SystemExit('âmil yok: ' + s)
    if k in ('M', 'MM', 'E', 'Z', 'ZN', 'ZJ', 'ZJM', 'ZM', 'NK'): D['V'] = w
    if k == 'HC': D['C'] = w
    if k in ('X=cezm', 'X=nasb', 'X=nehiy', 'X=şart', 'X=emir'): D['H'] = w
    D['P'] = w
    return f'i: {w} | {g} | {i} | {al} | {am.replace("_", " ")} | {nt}'.rstrip(' |')+(' |' if not nt else '')
if __name__ == '__main__':
    O, D = [], {}
    for n, l in enumerate(open(sys.argv[1], encoding='utf8'), 1):
        l = l.rstrip('\n')
        if l.startswith('ir:'): D = {}
        try: O.append(ac(l[3:].strip(), D) if l.startswith('i: ') else l)
        except (KeyError, ValueError) as x: raise SystemExit(f'{n}: {l}: {x!r}')
    open(sys.argv[2], 'w', encoding='utf8').write('\n'.join(O) + '\n')
