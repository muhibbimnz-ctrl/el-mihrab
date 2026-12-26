# Muhtasarü'l-Kudûrî: devam notu

Dal: `claude/sira-kuduri`. Kurallar: `KOMUT-RUMUZLU.md`, `KOMUT-FIKIH.md`, `SERH-DILI.md`. Bitmeden `main`'e konmaz.
Metin yaklaşık 42.300 kelimedir. Bölüm sınırı: `serh-kur.py` en çok 10 dosya yazar, `basi` 16 (160 üniteye yeter).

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

**Kitâbü't-Tahâret bitti.** Sıradaki: Kitâbü's-Salât (Lübâb 1/55'ten, Cevhere 1/41, Hidâye 1/40, Tashîh s. 153). Tashîh'in alınmayan sayfaları `shamela_open_many` ile alınır (sayfa numarası − 15 = Şâmile sayfası). Metin `kaynak/kuduri.txt`'ye bâb bâb eklenir.
Mukaddime (`00.txt`) taslaktır; kitap bitince yazılacak. Notlar ve hocaya sorulacaklar: `kaynak/kuduri-notlar.txt`.
Kayıt, KELSIZ, RUMUZLU, PDF, README, yayın: yapılmadı.

## Mizanpaj notu
Metin öbeği en çok 60–65 kelime olsun; uzunu PDF'te kutuyu sayfaya böler ve boşluk bırakır. `hd:` için adı `medreseler.js` > `HDA`'da bulunan kitap seçilir.

## Boy (kullanıcı kararı, 26 Aralık 2026)
Kitabın TAMAMI ilk 14 ünitenin genişliğinde yazılır; muamelât ve ukûbât bahisleri dahil hiçbir yer kısaltılmaz. Boy tekrar sorulmaz. Ünite sayısı artınca `kaynak.json` > `basi` büyütülür (en çok 10 dosya; 450 ünite için 50).
