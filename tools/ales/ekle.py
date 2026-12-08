"""Kullanım: python3 ekle.py REPO taslak.txt [--yaz] [--osym]
Taslağı kontrol eder; --yaz ile repoya ekler.
--osym: ÖSYM tarzı deneme (NO 101, 102, ...; kimlikler o1-01 biçiminde; listede "ÖSYM Tarzı 1")."""
import json, sys
from collections import Counter

repo, dosya = sys.argv[1], sys.argv[2]
yaz = "--yaz" in sys.argv
osym = "--osym" in sys.argv
import random
def oku(yol):
    # Metin biçimi: ilk satır "NO: n"; her soru "## konu zorluk" ile başlar.
    # M: metin (çok satır olabilir), S: soru, + doğru şık, - yanlış şık (4), A: açıklama
    satir = open(yol, encoding="utf-8").read().split("\n")
    no = int(satir[0].split(":")[1]); qs = []; q = None; alan = None
    for l in satir[1:]:
        if l.startswith("## "):
            konu, zor = l[3:].split(); q = {"konu": konu, "zorluk": zor, "metin": "", "dogruS": None, "yanlis": []}; qs.append(q); alan = None
        elif l.startswith("M: "): q["metin"] = l[3:]; alan = "metin"
        elif l.startswith("S: "): q["soru"] = l[3:]; alan = "soru"
        elif l.startswith("+ "): q["dogruS"] = l[2:]; alan = None
        elif l.startswith("- "): q["yanlis"].append(l[2:]); alan = None
        elif l.startswith("A: "): q["aciklama"] = l[3:]; alan = "aciklama"
        elif l.strip() and alan: q[alan] += "\n" + l
        elif l.strip() and q is not None: q.setdefault("yetim", []).append(l)
    rnd = random.Random(no * 7919)
    sira = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5}
    kalan = {i: 10 for i in range(5)}
    for q in qs:  # Romen rakamı / sayı şıkları sıralı kalır
        tum = [q["dogruS"]] + q["yanlis"]
        kanon = ["Yalnız I", "Yalnız II", "Yalnız III", "I ve II", "I ve III", "II ve III", "I, II ve III"]
        if all(x in kanon for x in tum):  # "Yalnız I / I ve II" şıkları ÖSYM düzeninde kalır
            tum.sort(key=kanon.index); q["siklar"] = tum; q["dogru"] = tum.index(q["dogruS"]); kalan[q["dogru"]] -= 1
        elif all(x in sira or x.isdigit() for x in tum):
            tum.sort(key=lambda x: sira.get(x) or int(x)); q["siklar"] = tum; q["dogru"] = tum.index(q["dogruS"]); kalan[q["dogru"]] -= 1
    yer = [i for i in range(5) for _ in range(kalan[i])]; rnd.shuffle(yer)
    for q in qs:
        if "siklar" in q: del q["dogruS"], q["yanlis"]; continue
        y = yer.pop(); s = list(q.pop("yanlis")); s.insert(y, q.pop("dogruS")); q["siklar"] = s; q["dogru"] = y
    return no, qs
no, qs = oku(dosya)
hata = []
if len(qs) != 50: hata.append(f"soru sayısı {len(qs)}")
if osym and no < 101: hata.append("ÖSYM tarzı denemelerde NO 101 ve üstü olmalı")
if not osym and no > 100: hata.append("NO 100'ü aşıyorsa --osym ile çalıştır")
beklenen = {"sozcuk": 8, "cumle": 12, "paragraf": 20, "mantik": 10}
k = Counter(q["konu"] for q in qs)
if dict(k) != beklenen: hata.append(f"konu dağılımı {dict(k)}")
c = Counter(q["dogru"] for q in qs)
if any(c[i] != 10 for i in range(5)): hata.append(f"doğru dağılımı {sorted(c.items())}")
for i, q in enumerate(qs, 1):
    q["id"] = f"o{no-100}-{i:02d}" if osym else f"d{no}-{i:02d}"
    for alan in ["konu", "zorluk", "soru", "siklar", "dogru", "aciklama"]:
        if alan not in q: hata.append(f"{q['id']} {alan} yok")
    q.setdefault("metin", "")
    if len(q["siklar"]) != 5 or len(set(q["siklar"])) != 5: hata.append(f"{q['id']} şık sorunu")
    if q["zorluk"] not in ("kolay", "orta", "zor"): hata.append(f"{q['id']} zorluk")
    if q.get("yetim"): hata.append(f"{q['id']} metne bağlanmayan satır: {q['yetim'][0][:30]}")
    if "ukarıdaki" in q["soru"] and "I." not in q["metin"]: hata.append(f"{q['id']} numaralı cümleler metinde yok")
    if "____" in q["metin"] and "----" not in q["metin"]: pass
p = f"{repo}/data/ales/sorular.json"
banka = json.load(open(p, encoding="utf-8"))
var = {q["id"] for q in banka["sorular"]}
cak = [q["id"] for q in qs if q["id"] in var]
if cak: hata.append(f"zaten var: {cak[:3]}")
metinler = {q["metin"][:60] for q in banka["sorular"] if q["metin"]}
for q in qs:
    if q["metin"] and q["metin"][:60] in metinler and not q["metin"].startswith(("Bir ", "Altı ")):
        hata.append(f"{q['id']} metin tekrar olabilir")
print(f"Deneme {no}:", "TAMAM" if not hata else hata, dict(k), sorted(c.items()), Counter(q['zorluk'] for q in qs))
if hata or not yaz: sys.exit(1 if hata else 0)
alanlar = ["id", "konu", "zorluk", "metin", "soru", "siklar", "dogru", "aciklama"]
banka["sorular"] += [{a: q[a] for a in alanlar} for q in qs]
json.dump(banka, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(p, "a").write("\n")
dp = f"{repo}/data/ales/denemeler.json"
den = json.load(open(dp, encoding="utf-8"))
den["denemeler"] = [x for x in den["denemeler"] if x["no"] != no]
yeni = {"no": no, "ad": f"ÖSYM Tarzı {no-100}" if osym else f"Deneme {no}", "sure": 75, "sorular": [q["id"] for q in qs]}
if osym: yeni["tur"] = "osym"
den["denemeler"].append(yeni)
den["denemeler"].sort(key=lambda x: x["no"])
json.dump(den, open(dp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(dp, "a").write("\n")
print("yazıldı")
