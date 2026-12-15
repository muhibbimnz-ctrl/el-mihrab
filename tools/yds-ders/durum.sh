#!/bin/bash
# Kalan C2 (YDS) üniteleri
cd "$(dirname "$0")/../.." && python3 - <<'P'
import json
for ad,d in (("en","ingilizce"),("fa","farsca-ders")):
    L=[u for u in json.load(open(f"data/{d}/harita.json",encoding="utf-8"))["uniteler"] if u["seviye"]=="C2"]
    print(ad,"açık:",sum(1 for u in L if u.get("dosya")),"/ 24 · kalan:"," ".join(u["id"][3:] for u in L if not u.get("dosya")) or "yok")
P
