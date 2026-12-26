# el-Fevâidü's-Samediyye: devam notu

Dal: `claude/sira-samediyye`. Komut: `KOMUT-RUMUZLU.md`. **Yazım bitti, kitap yayında (v1164; dipnot düzeltmesi v1165).**

## Durum
Mukaddime (00) ve 55 ünite yazıldı; metin tamdır, `samediyye-ham.txt`'te işlenmemiş yer kalmadı.
`serh-kur.py samediyye`: 55 ünite, 836 dipnot, hata 0. `serh.py samediyye --fark`: fark 0 (6353 kelime).
Sayılar: 301 âyet, 0 hadis kaydı, 274 soru, 216 temrin, 252 özet maddesi.
Metin nüshaları: C (ham metin) esas, H (şerhin içindeki metin) ikinci. Farklar ve H'nin tutulduğu yerler: `kaynak/samediyye-notlar.txt`.
Şerh: el-Hadâik'ten 1–55. ünitelerin sayfaları okundu (s. 32–930; s. 44–46, 48–50, 61, 70, 104 dışında).
İki okuma yapıldı: (1) Arapça–tercüme, (2) yalnız Türkçe. İkincisinde terim birliği sağlandı (mef‘ûl-i mutlak, lehçe, isim fiil, muhâtap, harf-i cer).

## Ünite planı
01 Dîbâce · 02 Nahiv, kelime, kelâm · 03 İsim, fiil, harf · 04 İsmin kısımları · 05 Fiilin kısımları · 06 İ‘râb ve binâ · 07 Ref‘ alâmetleri · 08 Nasb, cer, cezm alâmetleri · 09 Takdirî i‘râb
İkinci hadîka: 10 Fâil · 11 Nâib-i fâil · 12 Mübteda–haber · 13 Kâne · 14 İnne · 15 Mâ, lâ, cins lâsı · 16 Mukārebe · 17 Mef‘ûlün bih, mutlak · 18 Leh, maah, fîh, nez‘-i hâfız · 19 Hâl · 20 Temyiz · 21 İzâfet · 22 Harf-i cer · 23 Müstesnâ · 24 İştigāl · 25 Münâdâ · 26 Sayılar · 27 Zamir · 28 İşaret · 29 Mevsûl · 30 Mürekkeb · 31 Na‘t · 32 Atıf · 33 Te’kîd · 34 Bedel, atf-ı beyân · 35 Masdar · 36 İsm-i fâil, mef‘ûl · 37 Sıfat-ı müşebbehe · 38 İsm-i tafdîl · 39 Gayr-i munsarif
Üçüncü: 40 Nasb edenler · 41 Cezm edenler · 42 Medih ve zem, taaccüb · 43 Ef‘âl-i kulûb · 44 Tenâzu‘
Dördüncü: 45 Cümle · 46 Mahalli olanlar · 47 Mahalli olmayanlar · 48 Zarf ve câr-mecrûr
Beşinci: 49 Hemze, en, in · 50 Enne, inne, iz, izâ · 51 Em, emmâ, immâ · 52 Eyyü, bel, hâşâ, hattâ · 53 Fâ, kad, kat, kem, keyfe · 54 Lev, levlâ, lemmâ · 55 Mâ, hel, dua

## Kaynaklara erişim
Kabuktan (curl) shamela.ws, archive.org, rafed kapalıdır. Kullanıcının bilgisayarındaki dahili tarayıcı açıktır: sayfada `fetch` ile alınıp uzun dize döndürülür; araç uzun sonucu dosyaya yazar. Bir sonuç yaklaşık 300 KB'ı geçerse kesilir, parça parça alınır.
Kaynak dosyaları: `hada.txt`, `akil.txt`, `katr.txt` (her sayfanın sonunda PageV0NP0MM). Rafed'de aynı siteye ikinci sekme açmak ilk sekmeyi yeniler, toplanan veri gider.

## Hocaya sorulacaklar
1. Dîbâcedeki “nâsıbî” sözü ve Kâbe'deki put haberi Medenî'nin nakliyle verildi; haberin sıhhati ayrıca araştırılmadı. Bu ölçü yeterli mi?
2. Nahvi kuranın Hz. Ali olduğunda ittifak bulunduğu sözü Medenî'nindir; başka görüşler de yazılsın mı?
3. Sonu elif olan mâzînin binâsında (ünite 5) ders kitabında hangi görüş esas alınsın?
4. Ünite 38: mutlak üstünlük bildiren ism-i tafdîlde “her hâlde müfred ve müzekker” hükmü iki nüshada da vardır. Medenî (s. 615) bunu müstensih hatası sayar, uymanın gerekli olduğunu söyler. Metin bırakıldı, ihtilaf paragrafında yazıldı. Bu yeter mi?
5. Ünite 40: metinde «للبس عباءة» yazılıdır; Medenî doğrusunun «ولبس» olduğunu söyler. Metin bırakıldı, şerhte belirtildi. Metin düzeltilsin mi?
6. Ünite 32: C'de «إما» ile on atıf harfi vardır; Medenî'nin nüshasında dokuzdur. Hangisi tutulsun?
7. Ünite 55: hâtime duasındaki “ma‘sûm imamlar” ve tevessül ifadesi aynen tercüme edildi, İmâmiyye inancı olduğu tek cümleyle belirtildi. Not yeterli mi?
8. Ünite 50 ve 51'de Medenî'nin hadis olarak naklettiği iki söz (sûret yapanlar; «ليس من امبر…») yalnız onun nakliyle verildi, hadis kaynağından ayrıca bakılmadı.

Yayında: 26 Aralık 2026, sw v1164. Kayıt, PDF (483 sayfa) ve ekran denemesi yapıldı.

**Açık sorular araştırıldı:** sonuç `tools/medreseler/serh/SORULAR-COZUM.md` (sw v1168).
