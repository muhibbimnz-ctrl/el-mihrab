# Ünite dosyası denetimi: sayılar, hikâye uzunluğu (seviyeye göre OLCU), hedef kelimelerin hikâyede geçmesi, şık/cevap tutarlılığı
import re
# seviye: (hikâye en az, en çok, okuma en az, diyalog satırı en az, diyalog sayısı en az)
OLCU = {"e": (110, 260, 50, 8, 1)}
VARSAYILAN = (450, 500, 170, 14, 1)
def denetle(U):
    h = []
    hmin, hmax, okmin, dymin, dysay = OLCU.get(U["id"].split("-")[0], VARSAYILAN)
    def say(ad, L, en):
        if len(L) < en: h.append(f"{ad}: {len(L)} (en az {en})")
    say("giriş", U["giris"]["cumleler"], 5); say("örnek", U["gramer"]["ornekler"], 10)
    say("boşluk", U["bosluk"], 6); say("seçim", U["secim"], 6); say("eşleştirme", U["esle"], 5)
    say("okuma paragraf", U["okuma"]["paragraflar"], 3); say("okuma soru", U["okuma"]["sorular"], 5)
    say("kurma", U["kur"], 4); say("kelime", U["kelimeler"], 20); say("hikâye soru", U["hikaye"]["sorular"], 6)
    say("diyalog", U["diyaloglar"], dysay)
    for d in U["diyaloglar"]:
        say("diyalog " + d["baslik"], d["satirlar"], dymin)
        for s in d["satirlar"]:
            if s[0] not in d["kisiler"]: h.append("diyalogda tanımsız kişi: " + s[0])
    for i, q in enumerate(U["bosluk"]):
        if q["s"].count("___") != 1: h.append(f"boşluk {i+1}: ___ yok/çok")
        if not 0 <= q["d"] < len(q["c"]) or len(set(q["c"])) != len(q["c"]): h.append(f"boşluk {i+1}: şık hatası")
    for ad, L in (("seçim", U["secim"]), ("okuma", U["okuma"]["sorular"]), ("hikâye", U["hikaye"]["sorular"])):
        for i, q in enumerate(L):
            if not 0 <= q["d"] < len(q["c"]) or len(set(q["c"])) != len(q["c"]): h.append(f"{ad} {i+1}: şık hatası")
    for i, k in enumerate(U["kur"]):
        b = k["parca"] + k.get("sahte", [])
        if len(set(b)) != len(b): h.append(f"kurma {i+1}: aynı blok iki kez")
    metin = " ".join(p[0] for p in U["hikaye"]["paragraflar"])
    n = len(metin.split())
    if not hmin <= n <= hmax: h.append(f"hikâye {n} kelime ({hmin}–{hmax} olmalı)")
    ws = set()
    for k in U["kelimeler"]:
        for f in ("k", "ipa", "t", "tr", "tanim", "ornek", "ornekTr"):
            if not k.get(f): h.append(f"kelime {k.get('k')}: {f} boş")
        if k["k"] in ws: h.append("tekrar kelime " + k["k"])
        ws.add(k["k"])
        bic = k.get("bicim", [k["k"]])
        if not any(re.search(r"(?<![\w-])" + re.escape(b) + r"(?![\w-])", metin, re.I) for b in bic):
            h.append(f"hikâyede yok: {k['k']}")
    ok = onceki_kelimeler(U["id"])
    for k in U["kelimeler"]:
        if k["k"].lower() in ok: h.append(f"kelime {k['k']} daha önce {ok[k['k'].lower()]} ünitesinde var")
    tan = [k["tanim"] for k in U["kelimeler"]]
    if len(set(tan)) != len(tan): h.append("aynı tanım iki kez")
    ok_n = len(' '.join(p[0] for p in U['okuma']['paragraflar']).split())
    if ok_n < okmin: h.append(f'okuma {ok_n} kelime (en az {okmin})')
    print(f"hikâye: {n} kelime · okuma: {len(' '.join(p[0] for p in U['okuma']['paragraflar']).split())} kelime")
    if h:
        print("\n".join("HATA: " + x for x in h)); raise SystemExit(1)
    print("denetim tamam")

def yaz(U):
    """Ünite dosyasını yazar ve harita.json'da üniteyi açar (dosya alanı)."""
    import json, os
    kok = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "ingilizce")
    with open(os.path.join(kok, U["id"] + ".json"), "w", encoding="utf-8") as f:
        json.dump(U, f, ensure_ascii=False, separators=(",", ":"))
    hp = os.path.join(kok, "harita.json")
    H = json.load(open(hp, encoding="utf-8"))
    for u in H["uniteler"]:
        if u["id"] == U["id"]: u["dosya"] = U["id"] + ".json"
    with open(hp, "w", encoding="utf-8") as f:
        f.write(json.dumps(H, ensure_ascii=False, indent=1))
    print("yazıldı:", U["id"])

def onceki_kelimeler(uid):
    """Diğer ünitelerdeki hedef kelimeler (tekrar etmesin diye)."""
    import json, os, glob
    kok = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "ingilizce")
    d = {}
    for f in glob.glob(os.path.join(kok, "*-*.json")):
        x = json.load(open(f, encoding="utf-8"))
        if x["id"] == uid: continue
        for k in x["kelimeler"]: d[k["k"].lower()] = x["id"]
    return d
