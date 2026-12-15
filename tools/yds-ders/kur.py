#!/usr/bin/env python3
"""İngilizce ve Farsça C2 (YDS hazırlık) ünitelerini düz metin kaynaktan kurar, denetler, yazar.
Kullanım: python3 tools/yds-ders/kur.py en 01 [02 …]   ·   python3 tools/yds-ders/kur.py fa 01
Kaynak: tools/yds-ders/<dil>/c2-NN.txt — biçim için README.md'ye bak. Doğru şık her zaman İLK yazılır (sayfa karıştırır)."""
import sys, os, re, json, glob
B = os.path.dirname(os.path.abspath(__file__)); KOK = os.path.join(B, "..", "..")
VERI = {"en": os.path.join(KOK, "data", "ingilizce"), "fa": os.path.join(KOK, "data", "farsca-ders")}
HARF = "ؐ-ؚؠ-ٰٟ-ۓە-ۿ‌‍"
TIP = {"Kelime", "Edat", "Gramer", "Cloze", "Cümle tamamlama", "En→Tr çeviri", "Tr→En çeviri", "Fa→Tr çeviri", "Tr→Fa çeviri", "Paragraf", "Diyalog", "Yakın anlam", "Paragrafta boşluk", "Anlamı bozan cümle"}
def bol(s, a="|"): return [x.strip() for x in s.split(a)]
def oku(yol, dil):
    t = open(yol, encoding="utf-8").read()
    if dil == "fa": t = t.replace("~", "‌").replace("ي", "ی").replace("ك", "ک")
    U = {"tip": "yds", "giris": {"cumleler": []}, "gramer": {"tablolar": [], "kartlar": [], "notlar": [], "ornekler": []}, "bosluk": [], "secim": [], "deneme": [], "diyaloglar": [], "esle": [],
         "okuma": {"paragraflar": [], "sorular": []}, "esdizim": [], "esdizimSoru": [], "kur": [], "kelimeler": [], "hikaye": {"paragraflar": [], "sorular": []}}
    M, b, ek = {}, None, None
    cift = (lambda e, tr: [e, tr]) if dil == "en" else (lambda e, tr: [e, "", tr])
    g = U["gramer"]
    for no, s in enumerate(t.split("\n"), 1):
        s = s.strip()
        if not s: continue
        try:
            if s[0] == "#":
                b, _, ek = s[1:].partition(" "); ek = ek.strip()
                if b == "giris": U["giris"]["baslik"] = ek
                elif b == "gramer": g["baslik"] = ek; A = []
                elif b == "tablo": g["tablolar"].append({"baslik": ek, "satirlar": [], "renk": ["o", "s", ""]})
                elif b == "kart": g["kartBaslik"] = ek
                elif b in ("okuma", "parca"):
                    x = U["okuma" if b == "okuma" else "hikaye"]; x["baslik"], x["baslikTr"] = bol(ek)
                elif b == "metin": M[ek] = ""
                elif b == "not" and ek: g["notlar"].append(ek)
                continue
            if b == "giris": U["giris"]["cumleler"].append(cift(*bol(s)))
            elif b == "gramer": A.append(s); g["aciklama"] = "<br><br>".join(A)
            elif b == "tablo": g["tablolar"][-1]["satirlar"].append(bol(s))
            elif b == "kart": a = bol(s); g["kartlar"].append([a[0], a[1], a[2] if len(a) > 2 else a[0]])
            elif b == "not": g["notlar"].append(s)
            elif b == "ornek": g["ornekler"].append(cift(*bol(s)))
            elif b in ("bosluk", "esdizims"):
                x, tr = bol(s, "||"); x = bol(x); U["bosluk" if b == "bosluk" else "esdizimSoru"].append({"s": x[0], "c": x[1:], "d": 0, "tr": tr})
            elif b == "secim":
                x, n, tr = bol(s, "||"); U["secim"].append({"c": bol(x), "d": 0, "neden": n, "tr": tr})
            elif b == "esle": U["esle"].append(bol(s))
            elif b == "metin": M[ek] += ("\n" if M[ek] else "") + s
            elif b == "deneme":
                if s[0] == "=": U["deneme"][-1]["c"] = bol(s[1:])
                elif s[0] == ">": U["deneme"][-1]["aciklama"] = s[1:].strip()
                elif s[0] == "@": U["deneme"][-1]["metin"] = M[s[1:].strip()]
                elif s[0] == "%": U["deneme"][-1]["metin"] = (U["deneme"][-1].get("metin", "") + "\n" + s[1:].strip()).strip()
                else:
                    tip, _, q = s.partition(": "); assert tip in TIP, "tip: " + tip
                    U["deneme"].append({"tip": tip, "s": q.strip(), "c": [], "d": 0, "aciklama": ""})
            elif b in ("okuma", "parca"): U["okuma" if b == "okuma" else "hikaye"]["paragraflar"].append(bol(s, "||"))
            elif b in ("okumas", "parcas"):
                q, tr, c = bol(s, "||"); U["okuma" if b == "okumas" else "hikaye"]["sorular"].append({"s": q, "tr": tr, "c": bol(c), "d": 0})
            elif b == "esdizim": U["esdizim"].append(bol(s))
            elif b == "kelime":
                a = bol(s)
                if dil == "en": k = dict(zip(("k", "ipa", "t", "tr", "tanim", "ornek", "ornekTr"), a)); bi = a[7:]
                else: k = dict(zip(("k", "t", "tr", "tanim", "tanimTr", "ornek", "ornekTr"), a)); k["ok"] = k["ornekOk"] = ""; bi = a[7:]
                if bi: k["bicim"] = [k["k"]] + bol(bi[0], ",")
                U["kelimeler"].append(k)
            else: raise ValueError("bilinmeyen bölüm " + str(b))
        except Exception as e: raise SystemExit(f"{yol}:{no}: {e!r}\n  {s[:120]}")
    return U
def sinir(b, dil):
    return re.compile(r"(?<![\w-])" + re.escape(b) + r"(?![\w-])", re.I) if dil == "en" else re.compile("(?<![" + HARF + "])" + re.escape(b) + "(?![" + HARF + "])")
def onceki(uid, dil):
    d = {}
    for f in glob.glob(os.path.join(VERI[dil], "*-*.json")):
        x = json.load(open(f, encoding="utf-8"))
        if x["id"] != uid:
            for k in x["kelimeler"]: d[k["k"].lower()] = x["id"]
    return d
def denetle(U, dil):
    h = []
    def say(ad, L, en):
        if len(L) < en: h.append(f"{ad}: {len(L)} (en az {en})")
    g = U["gramer"]
    say("giriş", U["giris"]["cumleler"], 5); say("örnek", g["ornekler"], 10); say("tablo", g["tablolar"], 1); say("not", g["notlar"], 2)
    say("boşluk", U["bosluk"], 8); say("seçim", U["secim"], 8); say("eşleştirme", U["esle"], 6); say("deneme", U["deneme"], 20)
    say("okuma paragraf", U["okuma"]["paragraflar"], 5); say("okuma soru", U["okuma"]["sorular"], 5)
    say("eşdizim", U["esdizim"], 10); say("eşdizim alıştırması", U["esdizimSoru"], 8)
    say("kelime", U["kelimeler"], 20); say("parça paragraf", U["hikaye"]["paragraflar"], 4); say("parça soru", U["hikaye"]["sorular"], 6)
    for t in g["tablolar"]:
        if len({len(r) for r in t["satirlar"]}) != 1: h.append("tablo sütunları eşit değil: " + t["baslik"])
    for ad, L, en in (("boşluk", U["bosluk"], 4), ("seçim", U["secim"], 2), ("eşdizim sorusu", U["esdizimSoru"], 4), ("okuma", U["okuma"]["sorular"], 3), ("parça", U["hikaye"]["sorular"], 3), ("deneme", U["deneme"], 5)):
        for i, q in enumerate(L, 1):
            if len(q["c"]) < en or len(set(q["c"])) != len(q["c"]) or not all(q["c"]): h.append(f"{ad} {i}: şık hatası {len(q['c'])}")
            if ad in ("boşluk", "eşdizim sorusu") and q["s"].count("___") != 1: h.append(f"{ad} {i}: ___ yok/çok")
            if ad in ("deneme", "parça", "okuma") and not q.get("s"): h.append(f"{ad} {i}: soru boş")
    for i, q in enumerate(U["deneme"], 1):
        if len(q["c"]) != 5: h.append(f"deneme {i}: 5 şık olmalı")
        if not q["aciklama"]: h.append(f"deneme {i}: açıklama boş")
        if re.search(r"(?<![A-Za-z'’])[A-E] (şıkkı|seçeneği)", q["aciklama"]): h.append(f"deneme {i}: açıklamada şık harfi var (şıklar karışıyor)")
        if q["tip"] in ("Kelime", "Edat", "Gramer", "Cümle tamamlama") and "___" not in q["s"]: h.append(f"deneme {i}: ___ yok")
        if q["tip"] in ("Cloze", "Paragraf", "Paragrafta boşluk", "Anlamı bozan cümle", "Yakın anlam", "Diyalog") and not q.get("metin"): h.append(f"deneme {i}: metin yok")
    for L in (U["esdizim"], U["esle"], U["okuma"]["paragraflar"], U["hikaye"]["paragraflar"]):
        for x in L:
            if not all(x) or len(x) != (4 if L is U["esdizim"] else 2): h.append("eksik: " + str(x)[:80])
    metin = " ".join(p[0] for p in U["hikaye"]["paragraflar"]); n = len(metin.split()); on = len(" ".join(p[0] for p in U["okuma"]["paragraflar"]).split())
    if not 330 <= n <= 520: h.append(f"akademik parça {n} kelime (330–520 olmalı)")
    if on < 260: h.append(f"okuma {on} kelime (en az 260)")
    ok, ws = onceki(U["id"], dil), set()
    for k in U["kelimeler"]:
        for f in ("k", "t", "tr", "tanim", "ornek", "ornekTr") + (("ipa",) if dil == "en" else ("tanimTr",)):
            if not k.get(f): h.append(f"kelime {k['k']}: {f} boş")
        if k["k"].lower() in ws: h.append("tekrar kelime " + k["k"])
        ws.add(k["k"].lower())
        if k["k"].lower() in ok: h.append(f"kelime {k['k']} daha önce {ok[k['k'].lower()]}")
        if not any(sinir(b, dil).search(metin) for b in k.get("bicim", [k["k"]])): h.append("parçada yok: " + k["k"])
    if dil == "fa" and re.search("[يك]", json.dumps(U, ensure_ascii=False)): h.append("Arapça ي/ك")
    print(f"{dil} {U['id']}: parça {n} · okuma {on} · deneme {len(U['deneme'])}", "" if h else "· TAMAM")
    if h: print("\n".join("  HATA: " + x for x in h))
    return not h
def yaz(U, dil):
    U = dict([("id", U["id"])] + [x for x in U.items() if x[0] != "id"])
    json.dump(U, open(os.path.join(VERI[dil], U["id"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    hp = os.path.join(VERI[dil], "harita.json"); H = json.load(open(hp, encoding="utf-8"))
    for u in H["uniteler"]:
        if u["id"] == U["id"]: u["dosya"] = U["id"] + ".json"
    open(hp, "w", encoding="utf-8").write(json.dumps(H, ensure_ascii=False, indent=1))
if __name__ == "__main__":
    dil = sys.argv[1]; hata = 0
    if sys.argv[2] == "bos":   # kelime ön denetimi: kur.py en bos kelime1 kelime2 …
        ok = onceki("", dil); print("BOŞ:", " · ".join(w for w in sys.argv[3:] if w.replace("~", "‌").lower() not in ok)); print("DOLU:", " · ".join(w for w in sys.argv[3:] if w.replace("~", "‌").lower() in ok)); sys.exit()
    for n in sys.argv[2:]:
        U = oku(os.path.join(B, dil, f"c2-{n}.txt"), dil); U["id"] = f"c2-{n}"
        if denetle(U, dil): yaz(U, dil)
        else: hata = 1
    sys.exit(hata)
