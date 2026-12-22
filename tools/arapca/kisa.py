"""C1 (edebî) üniteleri kısa metin biçiminden kurar: kaynak/c1-NN.txt → denetle.yaz.  Kullanım: python3 tools/arapca/kisa.py c1-01 [c1-02 …]
Bölümler (# ile başlar), sütunlar | ile ayrılır; ilk şık doğrudur, şıklar / ile ayrılır:
#U id|giriş başlığı            sonra giriş cümleleri: ar|tr
#G Arapça başlık               tek satır açıklama (HTML; ^kelime^ Arapça yazı biçimi alır)
#T tablo başlığı               satırlar hücre|hücre (ilki başlık)     #C kart başlığı: ar|tr     #N notlar     #O örnekler: ar|tr
#M metinler: tür|ar|tr|kaynak|şerh        #Y yorum: soru|4 şık|neden     #B boşluk: cümle ___|3 şık|tr
#S seçim: doğru/yanlış|tr|neden           #E eşleştirme: ar|ar           #K kurma: tr|parça/parça|sahte/sahte
#L okuma: baslik|baslikTr  sonra ar|tr ve ?soru|tr|3 şık                 #H ana metin: aynı; son satır =tr|parça/…|sahte/… (özet)
#W kelimeler: k|kök|tür|tr|tanım|tanımTr|örnek|örnekTr|biçim(boşlukla; + kelime içi boşluk)"""
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from denetle import yaz
def fa(s): return re.sub(r"\^(.+?)\^", r"<span class='fa'>\1</span>", s)
def bol(s): return [x.strip() for x in s.split("/")]
def sil(x):  # HTML'e çevrilmeyen alanlarda (neden, kaynak, kelime…) kalan ^ işaretlerini kaldırır
    if isinstance(x, str): return x.replace("^", "")
    if isinstance(x, list): return [sil(y) for y in x]
    return {k: sil(v) for k, v in x.items()} if isinstance(x, dict) else x
def oku(p):
    U = {"id": "", "tip": "edebi", "giris": {"baslik": "", "cumleler": []},
         "gramer": {"baslik": "", "aciklama": "", "tablolar": [], "kartBaslik": "", "kartlar": [], "notlar": [], "ornekler": []},
         "metinler": [], "yorum": [], "bosluk": [], "secim": [], "diyaloglar": [], "esle": [], "okuma": {}, "kur": [], "kelimeler": [], "hikaye": {}}
    G = U["gramer"]; b = None
    for no, l in enumerate(open(p, encoding="utf-8"), 1):
        l = l.strip()
        if not l: continue
        try:
            if l[0] == "#":
                b = l[1]; a = [x.strip() for x in l[2:].strip().split("|")]
                if b == "U": U["id"], U["giris"]["baslik"] = a
                elif b == "G": G["baslik"] = a[0]
                elif b == "T": G["tablolar"].append({"baslik": a[0], "satirlar": []})
                elif b == "C": G["kartBaslik"] = a[0]
                elif b in "LH":
                    U["okuma" if b == "L" else "hikaye"] = {"baslik": a[0], "baslikTr": a[1], "paragraflar": [], "sorular": []}
                continue
            x = [y.strip() for y in l.split("|")]
            if b == "U": U["giris"]["cumleler"].append([x[0], "", x[1]])
            elif b == "G": G["aciklama"] += fa(l)
            elif b == "T": G["tablolar"][-1]["satirlar"].append([fa(y) for y in x]); G["tablolar"][-1]["renk"] = (["o", "s", "", ""] * 2)[:len(x)]
            elif b == "C": G["kartlar"].append([x[0], x[1], x[0]])
            elif b == "N": G["notlar"].append(fa(l))
            elif b == "O": G["ornekler"].append([x[0], "", x[1]])
            elif b == "M": U["metinler"].append(dict(tur=x[0], ar=x[1], tr=x[2], kaynak=x[3], serh=fa(x[4])))
            elif b == "Y": U["yorum"].append(dict(s=x[0], c=bol(x[1]), d=0, neden=x[2]))
            elif b == "B": U["bosluk"].append(dict(s=x[0], c=bol(x[1]), d=0, tr=x[2]))
            elif b == "S": U["secim"].append(dict(c=bol(x[0]), d=0, tr=x[1], neden=x[2]))
            elif b == "E": U["esle"].append(x[:2])
            elif b == "K": U["kur"].append(dict(tr=x[0], parca=bol(x[1]), sahte=bol(x[2])))
            elif b in "LH":
                H = U["okuma" if b == "L" else "hikaye"]
                if l[0] == "?": H["sorular"].append(dict(s=x[0][1:], tr=x[1], c=bol(x[2]), d=0))
                elif l[0] == "=": H["ozet"] = dict(tr=x[0][1:], parca=bol(x[1]), sahte=bol(x[2]))
                else: assert len(x) == 2; H["paragraflar"].append(x)
            elif b == "W":
                k = dict(k=x[0], kok=x[1], ok="", t=x[2], tr=x[3], tanim=x[4], tanimTr=x[5], ornek=x[6], ornekOk="", ornekTr=x[7])
                if len(x) > 8 and x[8]: k["bicim"] = [x[0]] + [y.replace("+", " ") for y in x[8].split()]
                U["kelimeler"].append(k)
        except Exception as e: raise SystemExit(f"HATA {os.path.basename(p)} satır {no}: {e!r} {l[:90]}")
    return sil(U)
if __name__ == "__main__":
    kotu = 0
    for u in sys.argv[1:]:
        try: yaz(oku(os.path.join(D, "kaynak", u + ".txt")))
        except SystemExit as e: kotu += 1; print(e if e.code != 1 else "")
    sys.exit(1 if kotu else 0)
