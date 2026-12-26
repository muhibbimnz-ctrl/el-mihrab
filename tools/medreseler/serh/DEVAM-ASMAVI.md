# el-Aşmâviyye: devam notu

Dal: `claude/1sinif-asmavi` (yalnız bu dal). Komut: `KOMUT-RUMUZLU.md`, `KOMUT-FIKIH.md`, `SERH-DILI.md`.
Metin: `kaynak/asmavi.txt` (hazır, harekeli). Nüsha farkları ve kaynakların adresleri: `kaynak/asmavi-notlar.txt`.
Üniteler: `kaynak/asmavi-unite/NN.txt`; derleme: `KAY=<klasör> python3 tools/medreseler/kaynak/serh-kur.py asmavi`, sonra `python3 tools/medreseler/serh.py asmavi --fark`.

## Ünite planı (28)
1 hadesler, uyku, akıl · 2 öbür bozucular, bozmayanlar · 3 sular · 4 abdestin farzları · 5 sünnet ve faziletleri · 6 gusül · 7 teyemmüm · 8 namazın şartları · 9 farzları · 10 sünnetleri · 11 faziletleri ve kunut · 12 teşehhüd · 13 mekruhlar · 14 mendup namazlar · 15 namazı bozanlar · 16 sehiv secdesi · 17 imamda aranan şartlar, mekruh ve câiz olanlar · 18 imam ile cemaatin yeri, niyet, öncelik · 19 cumanın şart ve rükünleri · 20 cumanın âdâbı ve özürleri · 21 cumada haram ve mekruh olanlar · 22 cenaze: rükünler ve dua · 23 cenaze: kadın, bilinmeyen ve çocuk · 24 orucun sübûtu ve şek günü · 25 orucun sıhhat şartları (niyet, temizlik, akıl) · 26 orucu bozanlar ve keffâret · 27 oruçta câiz olanlar ve fidye · 28 müstehap, mekruh ve ramazan gecesi namazı

## Durum
| İş | Durum |
|---|---|
| Metin | tamam (3203 kelime, fark 0) |
| Üniteler | 28 / 28 |
| Mukaddime (00.txt) | tamam |
| Arapça–tercüme okuması | yapıldı |
| Türkçe okuma | yapıldı |

Kayıt, PDF ve yayın yapıldı (26 Aralık 2026, sw v1156). `serh.py asmavi` çıktısı olan `data/medreseler/serh/asmavi.json` ve `data/medreseler/metin/asmavi.json` bu dalda commit edilmiştir; ünite değişirse yeniden üretilir.

## Hocaya sorulacaklar
1. Fevr: gücü yetmeyen kimse uzun ara verince kaldığı yerden mi tamamlar, baştan mı alır? Şernûbî ile Feyşî ayrılıyor (4. ünite).
2. Tuma’nîne: Sâvî meşhur görüşün sünnet olduğunu nakleder, eş-Şerhu'l-kebîr farz sayar. Ders kitabında hangisi esas alınsın? (9. ünite)
3. Rükûda imama yetişip tekbirin tamamını ayakta söylemeyen kimsenin o rek‘ati sayılır mı? (9. ünite)
4. Az sayılan geçmiş namaz dört mü, beş mi? Desûkî beş hakkında ihtilaf nakleder, Şernûbî beşi alır (15. ünite).
5. Şek gününü ihtiyaten tutmak: Şernûbî ve Sâvî mekruh der, haram diyen de vardır (24. ünite).

## Kaynağı bulunamayanlar
- Moritanya mahzarasında okutulması: el-Vasît s. 518 ilk basamakta Ahdarî, İbn Âşir, er-Risâle ve Halîl'i sayar, el-Aşmâviyye'yi anmaz. Mukaddimeye yazılmadı. `medreseler-veri.js` mahzara satırından da çıkarıldı.
- Müellifin doğum ve vefat yılı.
- İbn Türkî şerhinin temiz dijital metni (tarama okundu; bu yüzden dipnotların çoğu Feyşî, Şernûbî ve Sâvî'dendir).

Kelime listeleri (`w:`) kullanıcının kararıyla kaldırıldı, ikinci okuma yapıldı ve yazım birliği sağlandı (26 Aralık 2026). `w:` satırı yeniden eklenmez.
