# Ukūdü’l-cümân: devam notu

Dal: `claude/sira-ukudcuman` (yalnız bu dal). Komut: `KOMUT-UKUDCUMAN.md`.
**Durum: örnek safhası bitti (üç ünite, nâzımın şerhiyle beraber yeni düzende), sahibinin “devam” sözü geldi (1 Ocak 2027); bütün üniteler ve mukaddime yazıldı; okumalar ve son denetimler bitti; yayın onayı bekleniyor.** “devam” denince kitap bitene kadar durmadan yazılır.

| İş | Durum |
|---|---|
| Metin | 1006 / 1006 beyit (1–1006) |
| Üniteler | 42 / 42 (1–42) |
| Mukaddime (00.txt) | yazıldı |
| İki okuma, hoca okuması | birinci okuma bitti (59 / 59 parça); ikinci okuma (yalnız Türkçe) bitti (26 / 26 parça) |
| Dikkat | 21. ünitenin şerh metni (`serhmetni`) elle düzeltildi; `hazir.py 21` çalıştırılmaz |
| Son denetim | nazım, şiir, âyet harekesi, vezin, Telhîs cetveli, PDF (1061 sayfa, 12,5 MB; her sayfasına bakıldı), 390/820/1440 ekran bitti |
| Yayın | yok; sahibinin onayı bekleniyor |

## Derleme
`KAY` klasöründeki kaynak kitaplar depoda değildir (`<anahtar>.jsonl`; anahtarlar `kaynak/ukudcuman-unite/kaynak.json`).
1. `KAY=<klasör> python3 tools/medreseler/kaynak/ukudcuman-kur.py`
2. `CIKTI=<deneme>/data/medreseler python3 tools/medreseler/kaynak/ukudcuman-serh.py --fark` ( `--fark`sız da çalıştırılır)
3. `CIKTI=… python3 tools/medreseler/kaynak/ukudcuman-site.py <deneme>`, sonra `ukudcuman-goruntu.py <deneme> <çıktı> 0 1 2`
4. `CHROME=… CIKTI=… python3 tools/medreseler/kaynak/ukudcuman-pdf.py ukudcuman "Ukūdü’l-cümân" "عقود الجمان" "Celâleddîn es-Süyûtî"`

Düzeltme `kaynak/ukudcuman-unite/NN.txt` içinde yapılır; `serh/ukudcumanN.txt` elle değiştirilmez.
`kur` bir öbekte aynı sayfaya verilen ikinci dipnotun ibaresini denetlemez; ayrıca hepsi tek tek aranır. Arapça «…» içinde `:` ve `…` kullanılmaz, telefonda sıra bozulur.

## Düzen (sahibinin sözü, 1 Ocak 2027)
Süyûtî'nin kendi şerhi baştan sona, harekeli Arapçası ve atlanmamış tercümesiyle verilir; el-Mihrâb'ın izahı kısaltılmıştır, şerhin söylediğini tekrar etmez.
Öbek: `bs:` `b:` `t:`, sonra `sm:` (Arapça paragraf) + `st:` (tercümesi) çiftleri, sonra `mh:` `tb:` `kd:` `dk:`. Ünite sonunda `oz:`. Yalnız şerhten ibaret öbekte `b:`/`t:` bulunmaz. `k:` kullanılmaz.
`sm` satırları harekesi atılınca `kaynak/ukudcuman-serhmetni.txt` ile kelimesi kelimesine aynı olmalıdır; `kur` bunu denetler. Yeni ünitenin esas metni önce oraya konur (`ukudcuman-serhmetni.py` yardım eder).
Mürşidî elden okunur; okunan satırlar `ukudcuman-el-kaynak.txt`'dedir.

## Ünite planı (42)
1 Hutbe 1–8 · 2 Mukaddime: fesâhat ve belâgat 9–42
**Meânî:** 3 tarif, bâblar, sıdk ve kizb 43–54 · 4 haberî isnad 55–71 · 5 aklî hakikat ve mecaz 72–95 · 6 müsnedün ileyh: hazif, zikir, marife 96–130 · 7 nekre, tâbiler, fasl zamiri 131–148 · 8 te’hir ve takdim 149–183 · 9 muktezâ-yı zâhirin hilâfı, iltifat 184–213 · 10 müsned: hazif, zikir, fiil ve isim, kayıt 214–227 · 11 şart ve nefiy edatları 228–255 · 12 müsnedin nekre, marife, cümle oluşu, takdimi 256–273 · 13 fiilin müteallakları 274–301 · 14 kasr 302–345 · 15 inşâ: temennî, istifham 346–397 · 16 emir, nehiy, nidâ 398–423 · 17 fasıl ve vasıl 424–478 · 18 hâl cümlesi 479–499 · 19 müsâvât, îcâz 500–521 · 20 ıtnâb 522–544
**Beyân:** 21 beyân, teşbihin tarifi ve iki tarafı 545–562 · 22 vech-i şebeh 563–609 · 23 edat ve garaz 610–625 · 24 teşbihin kısımları ve mertebeleri 626–650 · 25 hakikat, mecaz, mecâz-ı mürsel 651–662 · 26 istiare 663–689 · 27 meknî ve tahyîlî istiare, güzellik şartları 690–705 · 28 kinâye 706–733
**Bedî‘, mânevî:** 29 tarif, tıbâk, mukābele, mürâât-ı nazîr 734–749 · 30 irsâd, müşâkele, müzâvece, akis, rücû‘ 750–762 · 31 tevriye, istihdâm 763–777 · 32 leff ü neşr, cem‘, tefrik, taksim, tecrîd 778–795 · 33 mübalağa, mezheb-i kelâmî 796–806 · 34 hüsn-i ta‘lîl, te’kîdü’l-medh, idmâc 807–828 · 35 tevcîh, tecâhül, kavl bi’l-mûceb 829–852 · 36 ıttırâd, ihtibâk ve öbürleri 853–879
**Bedî‘, lafzî:** 37 cinas 880–901 · 38 reddü’l-acüz ve öbürleri 902–910 · 39 sec‘, tasrî‘, kalb, lüzûm 911–939
**Hâtime:** 40 serikat 940–964 · 41 iktibas, tazmin, akd, hall, telmîh 965–984 · 42 ibtidâ, tahallus, intihâ, hâtime 985–1006

## Sahibine sorulacak
1. 758. beyit yalnız bir yazmadadır ve 759’un başka söylenişidir; metinde mi kalsın, dipnota mı alınsın?
