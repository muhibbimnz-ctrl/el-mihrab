"""Çıkarımları (dersler) ilgili âyet/hadisin altına dağıtır: kaynak numarası eşleşen metne, eşleşmeyen bir öncekinin yanına."""
import re
KIT = r'(?:Buhârî|Müslim|Tirmizî|Ebû Dâvûd|Nesâî|İbn Mâce|Ahmed|Mâlik|Dârimî)'
def tok_item(x):
    s = ' '.join(x.get(k, '') or '' for k in ('ref', 'sky', 'tky'))
    t = set(re.findall(r'\b\d+/\d+\b', s)) | set(re.findall(r'\((\d+)\)', s)) | set(re.findall(r'\b\d{3,5}\b', s))
    return t
def tok_ders(k):
    t = set(re.findall(r'\b\d+/\d+\b', k)) | set(re.findall(r'\b\d{3,5}\b', k))
    t |= set(re.findall(KIT + r',?\s+(\d{1,5})\b', k))
    return t
def dagit(v):
    its = [v['a1']] + v['h1'] + [v['a2']] + v['h2']
    T = [tok_item(x) for x in its]
    son = 0
    for d, k in v.pop('dersler', None) or []:
        kt = tok_ders(k); m = [i for i, t in enumerate(T) if kt & t]
        i = m[0] if m else son
        its[i].setdefault('ders', []).append((d, k)); son = i
