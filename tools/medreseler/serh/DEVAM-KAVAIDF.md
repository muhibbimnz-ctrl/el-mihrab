# el-Kavâidü'l-fıkhiyye (kavaidf): devam notu

Dal: `claude/sira-kavaidf`. **Durum: ilk ünite onaylandı ("Devam et. Onay veriyorum. Kitap bitene kadar durma."), üniteler yazılıyor.**  kitap bitene kadar durmadan yazılır, ara rapor verilmez; genişlik 1. ünite gibidir. Kitap bitince KOMUT-ISARAT.md listesi yapılır ve main'e yayınlanır (ocak beklenmez).

## Dosyalar
- Metin `kaynak/kavaidf.txt` (525 harekeli beyit), farklar `kaynak/kavaidf-notlar.txt`, vezin `kavaidf-vezin.py`.
- Üniteler `kaynak/kavaidf-unite/NN.txt`, mukaddime `00.txt` (şimdilik yalnız rumuzlar; en son yazılır), kaynaklar ve beyit planı `kaynak.json`.
- Kaynak: `kavaidf-ara.py` (arama, sayfa okuma), `kavaidf-samila.py`, `kavaidf-ocr.py`.

## Derleme (depo kökünden)
```
export KAY=/home/claude/kay CHROME=/opt/pw-browsers/chromium
python3 tools/medreseler/kaynak/kavaidf-kur.py        # hata 0
python3 tools/medreseler/kaynak/kavaidf-serh.py --fark # fark 0
python3 tools/medreseler/kavaidf-pdf.py kavaidf "el-Kavâidü’l-fıkhiyye" "الفرائد البهية في نظم القواعد الفقهية" "Ebû Bekir b. Ebi’l-Kāsım el-Ehdel (ö. 1035/1626)"
```
`kavaidf-serh.py` data/ altındaki canlı metnin üstüne yalnız yazılmış üniteleri yazar: kitap bitmeden data/ kaydedilmez, `git checkout data/medreseler/metin/kavaidf.json` ile geri alınır.
Telefon görüntüsü: `kaynak/isarat-yardim/tel.py` usulü; Amiri dış adresten geldiği için sayfaya elle verilir, yoksa mushaf harfleri eksik çizilir.

## Plan (31 ünite; beyit sırasıyla)
| Ünite | Beyit | Konu | Durum |
|---|---|---|---|
| 1 | 1–44 | Mukaddime, beş küllî kaide | yazıldı |
| 2 | 45–59 | 1. kaide: hadis, niyetin gayesi, temyiz, tayin | yazıldı |
| 3 | 60–70 | Tayinde hata, farz, vekâlet, ihlâs, vakit | yazıldı |
| 4 | 71–84 | Niyetin mahalli, şartları, yemin | yazıldı |
| 5 | 85–96 | 2. kaide: delil ve alt asıllar | yazıldı |
| 6 | 97–113 | Asıl–zâhir tearuzu, şek, istishâb | yazıldı |
| 7 | 114–122 | 3. kaide: kolaylık sebepleri | yazıldı |
| 8 | 123–129 | Tahfif çeşitleri, ruhsatlar | yazıldı |
| 9 | 130–138 | 4. kaide: zarar, zaruret | yazıldı |
| 10 | 139–145 | Zarar zararla giderilmez, mefsedet, hacet | yazıldı |
| 11 | 146–154 | 5. kaide: âdetin sübutu | yazıldı |
| 12 | 155–166 | Ittırad, örf ile şer‘ ve lugat | yazıldı |
| 13 | 167–184 | 2. bab girişi, 1. kaide | yazıldı |
| 14 | 185–198 | 2. kaide, ilk kısım | yazıldı |
| 15 | 199–215 | 2. kaide, kalanı | yazıldı |
| 16 | 216–237 | 3–4 | yazıldı |
| 17 | 238–250 | 5–7 | yazıldı |
| 18 | 251–262 | 8–9 | yazıldı |
| 19 | 263–273 | 10–12 | yazıldı |
| 20 | 274–292 | 13–18 | yazıldı |
| 21 | 293–318 | 19 | yazıldı |
| 22 | 319–336 | 20–22 | yazıldı |
| 23 | 337–351 | 23–24 | yazıldı |
| 24 | 352–372 | 25–29 | yazıldı |
| 25 | 373–391 | 30–32 | yazıldı |
| 26 | 392–409 | 33–37 | yazıldı |
| 27 | 410–434 | 38–40 | yazıldı |
| 28 | 435–456 | 3. bab girişi, ihtilaflı 1–5 | yazıldı |
| 29 | 457–469 | İhtilaflı 6–10 | yazıldı |
| 30 | 470–498 | İhtilaflı 11–15 | yazıldı |
| 31 | 499–525 | İhtilaflı 16–20, hâtime | yazıldı |
