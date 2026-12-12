# Selîka (Arapça) ünite denetimi ve yazımı. Farsça denetimin (tools/farsca/denetle.py) Arapça uyarlaması.
# Biçim: her Arapça cümle [arapça, okunuş, türkçe]. Okunuş Elifbâ–B1 arasında dolu; B2'den sonra "" olmalı.
#  giris.cumleler [ar,ok,tr] · gramer.ornekler [ar,ok,tr] · gramer.kartlar [ar,tr,seslendirilecek]
#  bosluk {s,c,d,tr} · secim {c,d,neden,tr} · diyaloglar[].satirlar [kişi,ar,ok,tr] · esle [ar,ar]
#  okuma {baslik,baslikTr,paragraflar[[ar,tr]],sorular[{s,tr,c,d}]} · kur [{tr,parca,sahte}]
#  kelimeler [{k,kok,ok,t,tr,tanim,tanimTr,ornek,ornekOk,ornekTr,bicim?}] · hikaye {baslik,baslikTr,paragraflar,sorular,ozet}
#  tip "edebi" (B2+, Arap Edebiyatından Seçmeler): diyalog yok; metinler [{tur?,ar,tr,kaynak,serh}] ≥4; yorum [{s,metin?,c(4),d,neden}] ≥8
# Kurallar: doğru şık her zaman ilk şıktır (d = 0; sayfa karıştırır). Elifbâ–B1'de her Arapça kelime harekeli olmalı.
# Hikâyede hedef kelimeler harekesiz aranır; önekler (و ف ب ل ك س ال لل) ve zamir sonekleri tanınır.
import re, json, os, glob

KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
VERI = os.path.join(KOK, "data", "arapca-ders")
HAREKE = "ً-ْٰـ"  # tenvin, fetha, damme, kesra, şedde, sükûn, hançer elif, tatvil
HARF = "ء-غف-يٱ"
ARAP = re.compile("[" + HARF + "]")

# seviye: (hikâye en az, en çok, okuma en az, diyalog satırı en az, diyalog sayısı)
OLCU = {"e": (90, 230, 45, 8, 1), "a1": (330, 450, 70, 12, 2), "a2": (380, 500, 100, 14, 2), "b1": (430, 560, 130, 14, 2),
        "b2": (470, 620, 150, 14, 2), "b2p": (500, 650, 170, 14, 2), "c1": (250, 400, 230, 0, 0), "c2": (550, 750, 210, 14, 2)}
# 2026-12-09: kullanıcı isteğiyle A1'den itibaren hikâye uzunluğu Farsça ünitelerle aynı tutuldu (kısa olmasın).
# Not: Arapça kelime zamir, harf-i cer ve bağlaç eklerini bünyesinde taşır; aynı içerik Farsçadan ~%30 daha az "kelime" sayılır.
OKUNUSLU = ("e", "a1", "a2", "b1")  # 2026-12-09: kullanıcı isteğiyle okunuş B1 sonuna kadar
SERBEST = {"لا", "ال", "لل", "الله"}  # harf/yazım gösterimi için harekesiz bırakılabilir
HAREKELI = ("e", "a1", "a2", "b1")
ONEK = ["وَال", "فَال", "بِال", "كَال", "وَلِل", "لِل", "ال", "وَسَ", "فَسَ", "وَبِ", "وَلِ", "فَلِ", "فَبِ", "وَكَ", "وَ", "فَ", "بِ", "لِ", "كَ", "سَ"]
SONEK = ["كُمَا", "هُمَا", "تُمَا", "كُمْ", "كُنَّ", "هُمْ", "هُنَّ", "نَا", "نِي", "هَا", "هُ", "هِ", "كَ", "كِ", "ي"]

def sade(s):
    s = re.sub("[" + HAREKE + "]", "", s)
    return s.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ٱ", "ا")

ONEK_S = sorted({sade(x) for x in ONEK}, key=len, reverse=True)
SONEK_S = sorted({sade(x) for x in SONEK}, key=len, reverse=True)

def adaylar(kelime):
    """Harekesiz bir metin kelimesinden olası gövdeler (önek ve sonekler soyulmuş)."""
    w = sade(kelime)
    out = {w}
    gov = [w]
    if w.endswith("ا") and len(w) > 2: gov.append(w[:-1])   # tenvinli elif: كِتَابًا
    for g in list(gov):
        for o in ONEK_S:
            if g.startswith(o) and len(g) - len(o) >= 2: gov.append(g[len(o):])
    for g in gov:
        out.add(g)
        for s in SONEK_S:
            if g.endswith(s) and len(g) - len(s) >= 2:
                k = g[:-len(s)]
                out.add(k)
                if k.endswith("ت"): out.add(k[:-1] + "ة")   # مَدْرَسَتُهُ → مدرسة
                if k.endswith("ا"): out.add(k[:-1] + "ى")   # مُسْتَشْفَاهُ
                if k.endswith("و"): out.add(k[:-1])          # كَتَبُوهُ
    for x in list(out):
        if x.startswith("ال") and len(x) > 3: out.add(x[2:])
    return out

def kelimeler_metin(t):
    return [x for x in re.split("[^" + HARF + HAREKE + "]+", t) if x]

def harekesiz_kelimeler(t):
    """Harekesi hiç olmayan (2+ harfli) kelimeler."""
    k = []
    for w in kelimeler_metin(t):
        if w in SERBEST: continue
        if len(ARAP.findall(w)) >= 2 and not re.search("[ً-ْٰ]", w): k.append(w)
    return k

def onceki_kelimeler(uid):
    d = {}
    for f in glob.glob(os.path.join(VERI, "*-*.json")):
        x = json.load(open(f, encoding="utf-8"))
        if x["id"] == uid: continue
        for k in x["kelimeler"]: d[sade(k["k"])] = x["id"]
    return d

def arapca_metinler(U):
    """Harekesi denetlenecek bütün Arapça metinler: (yer, metin)."""
    L = []
    for c in U["giris"]["cumleler"]: L.append(("giriş", c[0]))
    for c in U["gramer"]["ornekler"]: L.append(("örnek", c[0]))
    for d in U["diyaloglar"]:
        for s in d["satirlar"]: L.append(("diyalog", s[1]))
    for p in U["okuma"]["paragraflar"]: L.append(("okuma", p[0]))
    for p in U["hikaye"]["paragraflar"]: L.append(("hikâye", p[0]))
    for k in U["kelimeler"]:
        L.append(("kelime", k["k"])); L.append(("kelime örneği", k["ornek"])); L.append(("tanım", k["tanim"]))
    for q in U["bosluk"]: L.append(("boşluk", q["s"] + " " + " ".join(q["c"])))
    for q in U["secim"]: L.append(("seçim", " ".join(q["c"])))
    for q in U["okuma"]["sorular"] + U["hikaye"]["sorular"]: L.append(("soru", q["s"] + " " + " ".join(q["c"])))
    for k in U["kur"] + [U["hikaye"]["ozet"]]: L.append(("kurma", " ".join(k["parca"] + k.get("sahte", []))))
    for e in U["esle"]: L.append(("eşleştirme", " ".join(e)))
    for x in U.get("metinler", []): L.append(("metin", x["ar"]))
    return L

def denetle(U):
    h = []
    sev = U["id"].split("-")[0]
    hmin, hmax, okmin, dymin, dysay = OLCU[sev]
    def say(ad, L, en):
        if len(L) < en: h.append(f"{ad}: {len(L)} (en az {en})")
    say("giriş", U["giris"]["cumleler"], 5); say("örnek", U["gramer"]["ornekler"], 10)
    say("boşluk", U["bosluk"], 6); say("seçim", U["secim"], 6); say("eşleştirme", U["esle"], 5)
    say("okuma paragraf", U["okuma"]["paragraflar"], 3); say("okuma soru", U["okuma"]["sorular"], 5)
    if U.get("tip") != "yds": say("kurma", U["kur"], 4)
    say("kelime", U["kelimeler"], 20); say("hikâye soru", U["hikaye"]["sorular"], 6)
    if U.get("tip") != "edebi": say("diyalog", U["diyaloglar"], dysay)
    if U.get("tip") == "edebi":  # 2026-12-12: B2+ = Arap Edebiyatından Seçmeler (metin + şerh + yorum)
        say("asıl metin", U.get("metinler", []), 4); say("yorum sorusu", U.get("yorum", []), 8)
        say("okuma paragraf (edebî)", U["okuma"]["paragraflar"], 4)
        say("boşluk (edebî)", U["bosluk"], 8); say("seçim (edebî)", U["secim"], 8); say("eşleştirme (edebî)", U["esle"], 6)
        for i, x in enumerate(U.get("metinler", [])):
            for f in ("ar", "tr", "kaynak", "serh"):
                if not x.get(f): h.append(f"metin {i+1}: {f} boş")
        for i, q in enumerate(U.get("yorum", [])):
            if not q.get("s") or not q.get("neden"): h.append(f"yorum {i+1}: soru ya da neden boş")
            if len(q["c"]) != 4 or len(set(q["c"])) != 4: h.append(f"yorum {i+1}: 4 farklı şık olmalı")
            if q["d"] != 0: h.append(f"yorum {i+1}: doğru cevap ilk şık olmalı (d=0)")
    if U.get("tip") == "yds":  # 2026-12-11: C1 = YDS hazırlık (hikâye yerine akademik okuma parçası + mini deneme)
        say("deneme", U.get("deneme", []), 20)
        # 2026-12-11: kullanıcı isteğiyle YDS'de cümle kurma yerine eşdizim/harf-i cer bölümü; okuma en az 5 paragraf
        say("okuma paragraf (YDS)", U["okuma"]["paragraflar"], 5)
        say("eşdizim", U.get("esdizim", []), 10); say("eşdizim alıştırması", U.get("esdizimSoru", []), 8)
        for e in U.get("esdizim", []):
            if len(e) != 4 or not all(e): h.append(f"eşdizim eksik: {e}")
        for i, q in enumerate(U.get("esdizimSoru", [])):
            if q["s"].count("___") != 1: h.append(f"eşdizim alıştırması {i+1}: ___ yok/çok")
            if q["d"] != 0 or len(set(q["c"])) != len(q["c"]) or len(q["c"]) < 3: h.append(f"eşdizim alıştırması {i+1}: şık hatası")
        for i, q in enumerate(U.get("deneme", [])):
            for f in ("tip", "s", "aciklama"):
                if not q.get(f): h.append(f"deneme {i+1}: {f} boş")
            if len(q["c"]) != 5 or len(set(q["c"])) != 5: h.append(f"deneme {i+1}: 5 farklı şık olmalı")
            if q["d"] != 0: h.append(f"deneme {i+1}: doğru cevap ilk şık olmalı (d=0)")
    okl = sev in OKUNUSLU
    def okn(yer, v):
        if okl and not v: h.append(f"{yer}: okunuş boş")
        if not okl and v: h.append(f"{yer}: bu seviyede okunuş olmamalı")
    for ad, L in (("giriş", U["giris"]["cumleler"]), ("örnek", U["gramer"]["ornekler"])):
        for c in L:
            if len(c) != 3 or not c[0] or not c[2]: h.append(f"{ad} üçlü değil: {c}")
            else: okn(f"{ad} «{c[0][:20]}»", c[1])
    for d in U["diyaloglar"]:
        say("diyalog " + d["baslik"], d["satirlar"], dymin)
        for s in d["satirlar"]:
            if len(s) != 4 or not s[0] or not s[1] or not s[3]: h.append(f"diyalog satırı eksik: {s}")
            else: okn(f"diyalog «{s[1][:20]}»", s[2])
            if s[0] not in d["kisiler"]: h.append("diyalogda tanımsız kişi: " + s[0])
    for i, q in enumerate(U["bosluk"]):
        if q["s"].count("___") != 1: h.append(f"boşluk {i+1}: ___ yok/çok")
    for ad, L in (("boşluk", U["bosluk"]), ("seçim", U["secim"]), ("okuma", U["okuma"]["sorular"]), ("hikâye", U["hikaye"]["sorular"])):
        for i, q in enumerate(L):
            if q["d"] != 0: h.append(f"{ad} {i+1}: doğru cevap ilk şık olmalı (d=0)")
            if len(set(q["c"])) != len(q["c"]) or len(q["c"]) < 2: h.append(f"{ad} {i+1}: şık hatası")
    for q in U["secim"]:
        if not q.get("neden"): h.append("seçim: neden boş")
    kurlar = U["kur"] + ([U["hikaye"]["ozet"]] if U["hikaye"].get("ozet") else [])
    for i, k in enumerate(kurlar):
        b = k["parca"] + k.get("sahte", [])
        if len(set(b)) != len(b): h.append(f"kurma {i+1}: aynı blok iki kez")
    metin = " ".join(p[0] for p in U["hikaye"]["paragraflar"])
    n = len(kelimeler_metin(metin))
    if not hmin <= n <= hmax: h.append(f"hikâye {n} kelime ({hmin}–{hmax} olmalı)")
    tokens = set()
    for w in kelimeler_metin(metin): tokens |= adaylar(w)
    ws, tan = set(), []
    for k in U["kelimeler"]:
        for f in ("k", "kok", "t", "tr", "tanim", "ornek", "ornekTr"):
            if not k.get(f): h.append(f"kelime {k.get('k')}: {f} boş")
        okn(f"kelime {k['k']}", k.get("ok")); okn(f"kelime örneği {k['k']}", k.get("ornekOk"))
        if sade(k["k"]) in ws: h.append("tekrar kelime " + k["k"])
        ws.add(sade(k["k"])); tan.append(k["tanim"])
        bic = [sade(b) for b in k.get("bicim", [k["k"]])]
        if not any((b in tokens) or (b.startswith("ال") and b[2:] in tokens) for b in bic):
            h.append(f"hikâyede yok: {k['k']} ({k['tr']})")
    if len(set(tan)) != len(tan): h.append("aynı tanım iki kez")
    ok = onceki_kelimeler(U["id"])
    for k in U["kelimeler"]:
        if sade(k["k"]) in ok: h.append(f"kelime {k['k']} daha önce {ok[sade(k['k'])]} ünitesinde var")
    ok_n = len(kelimeler_metin(" ".join(p[0] for p in U["okuma"]["paragraflar"])))
    if ok_n < okmin: h.append(f"okuma {ok_n} kelime (en az {okmin})")
    if sev in HAREKELI:
        for yer, t in arapca_metinler(U):
            hk = harekesiz_kelimeler(t)
            if hk: h.append(f"{yer}: harekesiz kelime: {' '.join(hk[:6])}")
    tum = json.dumps(U, ensure_ascii=False)
    if re.search("[یک]", tum): h.append("Farsça ی/ک var (Arapça ي/ك olmalı)")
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
