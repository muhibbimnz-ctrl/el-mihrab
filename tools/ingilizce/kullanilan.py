# Kullanım: python3 tools/ingilizce/kullanilan.py kelime1 kelime2 ...  → daha önce kullanılanları gösterir
import json, glob, os, sys
kok = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "ingilizce")
d = {}
for f in glob.glob(os.path.join(kok, "[abc][0-9]*-*.json")):
    x = json.load(open(f, encoding="utf-8"))
    for k in x["kelimeler"]: d[k["k"].lower()] = x["id"]
print("toplam kelime:", len(d))
kul = [(w, d[w.lower()]) for w in sys.argv[1:] if w.lower() in d]
print("KULLANILMIŞ:", ", ".join(f"{w}({u})" for w, u in kul) or "yok")
print("BOŞ:", " ".join(w for w in sys.argv[1:] if w.lower() not in d))
