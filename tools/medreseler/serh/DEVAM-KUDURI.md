# Muhtasarü'l-Kudûrî: devam notu

Dal: `claude/sira-kuduri`. Kurallar: `KOMUT-RUMUZLU.md`, `KOMUT-FIKIH.md`, `SERH-DILI.md`. Bitmeden `main`'e konmaz.
Metin yaklaşık 42.300 kelimedir. 99'dan sonraki üniteler üç haneli adla (`100.txt`) yazılır, betik buna göre düzeltildi. Bölüm sınırı: `serh-kur.py` en çok 10 dosya yazar, `basi` 16 (160 üniteye yeter).

## Kaynakları yeniden kurmak (depoya konmaz, `KAY=/home/claude/kay`)
OpenITI (raw.githubusercontent.com, master): `kud` 0450AH …Quduri.Mukhtasar.Sham19Y0124336-ara1 · `lub` 1300AH …LubabFiSharhKitab.Shamela0021496-ara1 · `cev` 0800AH …JawharaNayyira.Shamela0021596-ara1 · `hid` 0600AH …HidayaFiSharhBidaya.Shamela0011820-ara1 · `rad` 1275AH …RaddMukhtar.Shamela0021613-ara1.
`tas`: Şâmile 985, `shamela_open_many` (beş sayfa, context 1, dosyaya kaydet), sonra `kuduri-tashih.py`. Bir çağrı en çok 15 sayfa verir.
Okuma: `kuduri-oku.py lub 1/20 1/30`. Nüsha farkı: `kuduri-nusha.py "başlık" "sonraki başlık" 1/5 1/30`.

## Derleme
`KAY=… python3 tools/medreseler/kaynak/serh-kur.py kuduri`, `python3 tools/medreseler/serh.py kuduri --fark`.
PDF: `python3 tools/medreseler/pdf_serh.py kuduri "Muhtasarü’l-Kudûrî" "مختصر القدوري" "Ebü’l-Hüseyn el-Kudûrî"`. Bunun için `medreseler.js` > `RUMUZLU` ve `KELSIZ`'e `kuduri` geçici eklenir, kayıttan önce geri alınır (yayında kalıcı eklenecek).

## Durum
| Bahis | Ünite | Yazıldı | Arapça–tercüme okuması | Türkçe okuma |
|---|---|---|---|---|
| Abdest, gusül | 1–5 | evet | yazarken yapıldı | hayır |
| Sular, kuyu, artık | 6–10 | evet | yazarken yapıldı | hayır |
| Teyemmüm, mest | 11–14 | evet | yazarken yapıldı | hayır |
| Hayız, nifas, necâset, istincâ | 15–22 | evet | yazarken yapıldı | hayır |
| Vakitler, ezan, şartlar | 23–30 | evet | yazarken yapıldı | hayır |
| Sıfatü's-salât, cemaat, hades | 31–45 | evet | yazarken yapıldı | hayır |
| Kazâ, mekruh vakitler, nâfile, sehiv, hasta, tilâvet | 46–57 | evet | yazarken yapıldı | hayır |
| Yolcu, cuma, bayram, küsûf, istiskā, terâvih, havf, cenaze, şehîd, Kâbe | 58–73 | evet | yazarken yapıldı | hayır |
| Zekât, öşür, fitre | 74–84 | evet | yazarken yapıldı | hayır |
| Oruç, itikâf | 85–92 | evet | yazarken yapıldı | hayır |
| Hac (bütünü) | 93–115 | evet | yazarken yapıldı | hayır |

**Hac kitabının sonuna gelindi (Lübâb 1/227).** Sıradaki: Kitâbü'l-Büyû' (Lübâb 2/3'ten, Tashîh s. 219). Tashîh'in alınmayan sayfaları `shamela_open_many` ile alınır (sayfa numarası − 15 = Şâmile sayfası). Metin `kaynak/kuduri.txt`'ye bâb bâb eklenir.
Mukaddime (`00.txt`) taslaktır; kitap bitince yazılacak. Notlar ve hocaya sorulacaklar: `kaynak/kuduri-notlar.txt`.
Kayıt, KELSIZ, RUMUZLU, PDF, README, yayın: yapılmadı.

## Mizanpaj notu
Metin öbeği en çok 60–65 kelime olsun; uzunu PDF'te kutuyu sayfaya böler ve boşluk bırakır. Her `bs:` öbeğinin kendi `p:` ve `t:` satırı olmalıdır; aynı öbekte bir sayfa için tek `N` satırı yazılır. `hd:` için adı `medreseler.js` > `HDA`'da bulunan kitap seçilir.

## Boy (kullanıcı kararı, 26 Aralık 2026)
Kitabın TAMAMI ilk 14 ünitenin genişliğinde yazılır; muamelât ve ukûbât bahisleri dahil hiçbir yer kısaltılmaz. Boy tekrar sorulmaz. Ünite sayısı artınca `kaynak.json` > `basi` büyütülür (en çok 10 dosya; 450 ünite için 50).
