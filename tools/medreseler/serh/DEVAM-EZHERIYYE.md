# Şerhu'l-Ezheriyye (dal: `claude/1sinif-ezheriyye`)
Metin: `kaynak/ezheriyye.txt` (harekeli, parantezler asıl metin) · üniteler: `kaynak/ezheriyye-unite/NN.txt` · nüsha farkları: `kaynak/ezheriyye-notlar.txt`.
`serh/ezheriyye0..8.txt` ve `data/medreseler/{serh,metin}/ezheriyye.json` derlemedir, elle değiştirilmez.
Derleme (depo kökünden): `KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/serh-kur.py ezheriyye` → hata 0; `python3 tools/medreseler/serh.py ezheriyye --fark` → fark 0.

## Ünite planı (Bulak sayfası)
1 hutbe (2) · 2 kelâm, lafız (2–3) · 3 ifade, kasıt (3–4) · 4 kelâmın cüzleri (4–5) · 5 ismin alâmetleri (5) · 6 fiil ve harfin alâmetleri (5) · 7 müfred ve kısımları (6) · 8 mürekkeb; mu‘reb (6–7) · 9 isimde takdirî i‘râb (7–8) · 10 mebnî isim; mu‘reb/mebnî fiil (8) · 11 fiilin i‘râbı, harflerin binâsı (8–10) · 12 binâ ve i‘râbın tarifi (10) · 13 i‘râbın nevileri (10–12) · 14 aslî alâmetlerin yerleri (12–13) · 15–16 fer‘î alâmetler (13–14) · 17–19 gayr-i munsarif (14–16) · 20 hazif (16–18) · 21 özet (18–19) · 22 fiillerin hükümleri (19–20) · 23–24 fâil (20–22) · 25 nâib-i fâil (22–23) · 26–27 mübteda, haber (23–25) · 28–29 kâne (25–27) · 30 inne · 31 zanne · 32–35 na‘t · 36–37 te’kid · 38–40 atıf · 41 bedel · 42 mansûblar, mef‘ûlün bih · 43 mef‘ûl-i mutlak, li-eclih · 44 fîh, maah · 45–46 hâl · 47 temyiz · 48–49 istisnâ · 50 lâ · 51 münâdâ · 52 kâde · 53 Hicâzî mâ, mansûbun tâbi‘i · 54–56 nevâsıb · 57–61 cevâzim · 62 mecrûrlar · 63 cümlenin kısımları · 64 mahalsiz 7 cümle · 65 mahalli olan 7 cümle · 66 ma‘rife ve nekreden sonra cümle, zarf · 67 müteallak · 68 istiâze, besmele, Fâtiha · 69 Kureyş, Mâûn · 70 Kevser, Kâfirûn, Nasr · 71 Tebbet, İhlâs · 72 Felak, Nâs, hatime (27–62)

## Durum
Metin, tercüme ve şerh tamam: 72 ünite. 575 dipnot, 253 öbek, 300 soru, 220 temrin. İki okuma yapıldı (Arapça–tercüme; Türkçe şerh, sorular, temrinler). `kaynak.json`da `basi` 8 → 9 derleme dosyası (0..8). Sayı değişirse artan eski `serh/ezheriyyeN.txt` silinmelidir, yoksa `serh.py` onu da okur.
Kelime listeleri (`w:`) kullanıcının kararıyla kaldırıldı; `w:` satırı yeniden eklenmez. Ayrı bir oturum kitabın Türkçe metnini baştan sona bir kez daha okudu, terim ve yazım birliğini sağladı (26 Aralık 2026).
Kalan (ana oturumda): kitaplığa kayıt, PDF, yayın. Ortak dosyalara dokunulmadı; onlarda hata görülmedi.

## Hocaya sorulacaklar
1. s. 10 binânın lafzî tarifi: «لغير عامل» mi, «لغير اعتلال» mi? (Attâr birinciye göre yazar.)
2. s. 20 tâbi‘lerin sırası: müellifin sırası (sıfat, te’kid, bedel, atf-ı beyân, nesak) Teshîl’dekinden ayrılır.
3. «المنصرف» kaydı yalnız Bulak’tadır; kalsın mı?
4. s. 17 cezmde harekenin hazfi: Sîbeveyhi’ye nisbeti (itiraz: Şenevânî).
5. s. 23 «قتيل عمرو»: nâib-i fâil mi, muahhar mübteda mı okutulsun?
6. «صمت يوما»nın mübhem zaman misali verilmesi (Attâr: sebk-i kalem).
7. s. 48 şart edatlarında «الأقسام الخمسة / الأربعة».
8. «لكيلا تأسوا»nın masdarı: isâe mi, esâ mı?
9. s. 55 na‘t cümlesi misallerinin tamamlanışı uygun mu?
10. «وعاد سلوانا» / «وزاد سلوانا».
11. s. 50 «أنى» misali; «كيفما» ile cezm.
12. «بل»in yalnız icab ve emirden sonra anılması (nefy ve nehiy nasıl gösterilsin?).
