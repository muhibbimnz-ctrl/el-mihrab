#!/usr/bin/env python3
"""Farsça YDS uzun okuma metinlerini ekler/günceller: python3 tools/yds-fa/metin_ekle.py tools/yds-fa/metin/*.txt

Çıktı: data/yds-fa/metinler.json  {alanlar: [[id, Türkçe ad, Farsça ad]], metinler: [...]}
Dosya biçimi (YDS Arapça tools/yds/c1 ile aynı):
  @alan id | Türkçe ad | Farsça ad
  === id | alan | Türkçe başlık | Farsça başlık
  Farsça paragraflar (her satır bir paragraf)
  ---
  Türkçe paragraflar (Farsçayla aynı sayıda)
  ---
  کلمه = anlam
  ---
  ? Türkçe soru
  * doğru
  - yanlış (3 tane)
  = Farsça dayanak ifadesi (metinden)
Yazım: '¦' = nim-fasıla (ZWNJ); ي/ك/ى → ی/ک. Metin en az 250 kelime ve 4 paragraf; en az 10 sözlük maddesi ve 5 soru.
"""
import json, os, re, sys, random
KOK = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
MP = os.path.join(KOK, 'data', 'yds-fa', 'metinler.json')
def fa(x): return x.replace('¦', '‌').replace('ي', 'ی').replace('ك', 'ک').replace('ى', 'ی')
def kelime(t): return len([w for w in t.split() if re.search('[؀-ۿ]', w)])
def oku(yol):
    alanlar, metinler, hata, cur = [], [], [], None
    for no, s in enumerate(open(yol, encoding='utf-8').read().split('\n'), 1):
        s = s.strip()
        if s.startswith('@alan'): alanlar.append([fa(x.strip()) for x in s[5:].split('|')]); continue
        if s.startswith('==='):
            cur = {'h': [fa(x.strip()) for x in s[3:].split('|')], 'b': [[]], 'no': no}; metinler.append(cur); continue
        if cur is None or not s: continue
        if s == '---': cur['b'].append([]); continue
        cur['b'][-1].append(fa(s))
    out = []
    for m in metinler:
        yer = f"{yol}:{m['no']}"
        if len(m['h']) != 4 or len(m['b']) != 4: hata.append(yer + ': başlık ya da bölüm sayısı hatalı'); continue
        id_, alan, b, fb = m['h']; P, tr, sz, sr = m['b']
        if len(P) != len(tr): hata.append(f'{id_}: {len(P)} Farsça / {len(tr)} Türkçe paragraf')
        n = kelime(' '.join(P))
        if n < 250 or len(P) < 4: hata.append(f'{id_}: {n} kelime, {len(P)} paragraf')
        soz = []
        for x in sz:
            if '=' not in x: hata.append(f'{id_}: sözlük satırı: {x}'); continue
            k, v = x.split('=', 1); soz.append([k.strip(), v.strip()])
        sor, q = [], None
        for x in sr:
            if x.startswith('? '): q = {'s': x[2:], 'k': [], 'd': 0, 'a': ''}; sor.append(q)
            elif q is None: hata.append(f'{id_}: soru dışında satır')
            elif x.startswith('* '): q['k'].insert(0, x[2:])
            elif x.startswith('- '): q['k'].append(x[2:])
            elif x.startswith('= '): q['a'] = x[2:]
            else: hata.append(f'{id_}: tanınmayan satır: {x}')
        r = random.Random(id_)
        for i, q in enumerate(sor):
            if len(q['k']) != 4 or len(set(q['k'])) != 4: hata.append(f'{id_}: 4 farklı şık olmalı: {q["s"]}')
            if not q['a']: hata.append(f'{id_}: dayanak yok: {q["s"]}')
            o = list(range(4)); r.shuffle(o); q['k'] = [q['k'][j] for j in o]; q['d'] = o.index(0)
        if len(sor) < 5: hata.append(f'{id_}: en az 5 soru')
        if len(soz) < 10: hata.append(f'{id_}: en az 10 sözlük maddesi')
        out.append(dict(id=id_, alan=alan, baslik=b, fa_baslik=fb, seviye='C1', kelime=n, fa=P, tr=tr, sozluk=soz, sorular=sor))
    return alanlar, out, hata
def main():
    M = json.load(open(MP, encoding='utf-8')) if os.path.exists(MP) else {'alanlar': [], 'metinler': []}
    hata, yeni, an = [], [], []
    for f in sys.argv[1:]:
        a, m, h = oku(f); an += a; yeni += m; hata += h
    var = {a[0] for a in M['alanlar']}
    for a in an:
        if a[0] not in var: M['alanlar'].append(a); var.add(a[0])
    for m in yeni:
        if m['alan'] not in var: hata.append(f'{m["id"]}: alan yok {m["alan"]}')
    if len({m['id'] for m in yeni}) != len(yeni): hata.append('aynı id iki kez')
    if hata: sys.exit('\n'.join(hata))
    ids = {m['id'] for m in yeni}
    L = [x for x in M['metinler'] if x['id'] not in ids] + yeni
    sira = {a[0]: i for i, a in enumerate(M['alanlar'])}
    L.sort(key=lambda x: sira.get(x['alan'], 99))
    M['metinler'] = L
    json.dump(M, open(MP, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, separators=(',', ':'))
    from collections import Counter
    print(f'{len(yeni)} metin yazıldı; toplam {len(L)}:', dict(Counter(x['alan'] for x in L)))
    for m in yeni: print(f'  {m["id"]}: {m["kelime"]} kelime, {len(m["fa"])} paragraf, {len(m["sorular"])} soru, {len(m["sozluk"])} sözlük')
if __name__ == '__main__': main()
