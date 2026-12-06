# Farsça ünite denetimi ve yazımı.
# Ünite dosyalarında yarım boşluk (ZWNJ) yerine "~" yazılır (می~روم → می‌روم); Arapça ي/ك otomatik Farsça ی/ک olur.
# Biçim (İngilizceden farkı: her Farsça cümle [farsça, okunuş, türkçe]):
#  giris.cumleler [fa,ok,tr] · gramer.ornekler [fa,ok,tr] · gramer.kartlar [fa,tr,seslendirilecek]
#  bosluk {s,c,d,tr} · secim {c,d,neden,tr} · diyaloglar[].satirlar [kişi,fa,ok,tr] · esle [fa,fa]
#  okuma {baslik,baslikTr,paragraflar[[fa,tr]],sorular[{s,tr,c,d}]} · kur [{tr,parca,sahte}]
#  kelimeler [{k,ok,t,tr,tanim,tanimTr,ornek,ornekOk,ornekTr,bicim?}] · hikaye {baslik,baslikTr,paragraflar,sorular,ozet{tr,parca,sahte}}
import re, json, os, glob

KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
VERI = os.path.join(KOK, "data", "farsca-ders")
HARF = "\u0610-\u061A\u0620-\u065F\u0670-\u06D3\u06D5-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF\u200C\u200D"  # Farsça harfler + yarım boşluk; noktalama (، ؛ ؟) hariç

# seviye: (hikâye en az, en çok, okuma en az, diyalog satırı en az, diyalog sayısı)
OLCU = {"e": (110, 260, 50, 8, 1), "a1": (330, 450, 140, 14, 2), "a2": (380, 500, 170, 14, 2), "b1": (430, 560, 200, 14, 2),
        "b2": (470, 620, 220, 14, 2), "b2p": (500, 650, 240, 14, 2), "c1": (520, 700, 260, 14, 2), "c2": (550, 750, 280, 14, 2)}

def duzelt(x):
    if isinstance(x, str): return x.replace("~", "‌").replace("ي", "ی").replace("ك", "ک")
    if isinstance(x, list): return [duzelt(i) for i in x]
    if isinstance(x, dict): return {k: duzelt(v) for k, v in x.items()}
    return x

def sinir(b):
    return re.compile("(?:^|(?<=[^" + HARF + "]))" + re.escape(b) + "(?=$|[^" + HARF + "])")

def onceki_kelimeler(uid):
    d = {}
    for f in glob.glob(os.path.join(VERI, "*-*.json")):
        x = json.load(open(f, encoding="utf-8"))
        if x["id"] == uid: continue
        for k in x["kelimeler"]: d[k["k"]] = x["id"]
    return d

def denetle(U):
    U = duzelt(U)
    h = []
    sev = U["id"].split("-")[0]
    hmin, hmax, okmin, dymin, dysay = OLCU[sev]
    def say(ad, L, en):
        if len(L) < en: h.append(f"{ad}: {len(L)} (en az {en})")
    say("giriş", U["giris"]["cumleler"], 5); say("örnek", U["gramer"]["ornekler"], 10)
    say("boşluk", U["bosluk"], 6); say("seçim", U["secim"], 6); say("eşleştirme", U["esle"], 5)
    say("okuma paragraf", U["okuma"]["paragraflar"], 3); say("okuma soru", U["okuma"]["sorular"], 5)
    say("kurma", U["kur"], 4); say("kelime", U["kelimeler"], 8 if sev == "e" else 20); say("hikâye soru", U["hikaye"]["sorular"], 6)
    say("diyalog", U["diyaloglar"], dysay)
    for ad, L in (("giriş", U["giris"]["cumleler"]), ("örnek", U["gramer"]["ornekler"])):
        for c in L:
            if len(c) != 3 or not all(c): h.append(f"{ad} üçlü değil: {c}")
    for d in U["diyaloglar"]:
        say("diyalog " + d["baslik"], d["satirlar"], dymin)
        for s in d["satirlar"]:
            if len(s) != 4 or not all(s): h.append(f"diyalog satırı eksik: {s}")
            if s[0] not in d["kisiler"]: h.append("diyalogda tanımsız kişi: " + s[0])
    for i, q in enumerate(U["bosluk"]):
        if q["s"].count("___") != 1: h.append(f"boşluk {i+1}: ___ yok/çok")
        if not 0 <= q["d"] < len(q["c"]) or len(set(q["c"])) != len(q["c"]): h.append(f"boşluk {i+1}: şık hatası")
    for ad, L in (("seçim", U["secim"]), ("okuma", U["okuma"]["sorular"]), ("hikâye", U["hikaye"]["sorular"])):
        for i, q in enumerate(L):
            if not 0 <= q["d"] < len(q["c"]) or len(set(q["c"])) != len(q["c"]): h.append(f"{ad} {i+1}: şık hatası")
    kurlar = U["kur"] + ([U["hikaye"]["ozet"]] if U["hikaye"].get("ozet") else [])
    for i, k in enumerate(kurlar):
        b = k["parca"] + k.get("sahte", [])
        if len(set(b)) != len(b): h.append(f"kurma {i+1}: aynı blok iki kez")
    metin = " ".join(p[0] for p in U["hikaye"]["paragraflar"])
    n = len(metin.split())
    if not hmin <= n <= hmax: h.append(f"hikâye {n} kelime ({hmin}–{hmax} olmalı)")
    ws, tan = set(), []
    for k in U["kelimeler"]:
        for f in ("k", "ok", "t", "tr", "tanim", "ornek", "ornekOk", "ornekTr"):
            if not k.get(f): h.append(f"kelime {k.get('k')}: {f} boş")
        if k["k"] in ws: h.append("tekrar kelime " + k["k"])
        ws.add(k["k"]); tan.append(k["tanim"])
        if not any(sinir(b).search(metin) for b in k.get("bicim", [k["k"]])):
            h.append(f"hikâyede yok: {k['k']} ({k['tr']})")
    if len(set(tan)) != len(tan): h.append("aynı tanım iki kez")
    ok = onceki_kelimeler(U["id"])
    for k in U["kelimeler"]:
        if k["k"] in ok: h.append(f"kelime {k['k']} daha önce {ok[k['k']]} ünitesinde var")
    ok_n = len(" ".join(p[0] for p in U["okuma"]["paragraflar"]).split())
    if ok_n < okmin: h.append(f"okuma {ok_n} kelime (en az {okmin})")
    tum = json.dumps(U, ensure_ascii=False)
    if re.search("[يك]", tum): h.append("Arapça ي/ك kaldı")
    print(f"{U['id']}: hikâye {n} kelime · okuma {ok_n} kelime")
    if h:
        print("\n".join("HATA: " + x for x in h)); raise SystemExit(1)
    print("denetim tamam")
    return U

def yaz(U):
    U = denetle(U)
    with open(os.path.join(VERI, U["id"] + ".json"), "w", encoding="utf-8") as f:
        json.dump(U, f, ensure_ascii=False, separators=(",", ":"))
    hp = os.path.join(VERI, "harita.json")
    H = json.load(open(hp, encoding="utf-8"))
    for u in H["uniteler"]:
        if u["id"] == U["id"]: u["dosya"] = U["id"] + ".json"
    with open(hp, "w", encoding="utf-8") as f:
        f.write(json.dumps(H, ensure_ascii=False, indent=1))
    print("yazıldı:", U["id"])
