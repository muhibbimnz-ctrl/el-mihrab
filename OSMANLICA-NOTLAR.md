# Osmanlıca dersleri — çalışma notları
Çalışıyor: yok. Sayfa `osmanlica-unite.html` (Diller › Osmanlıca). Üretmek için `python3 tools/osmanlica/kur.py`.

## 2026-12-15: baştan kuruldu
Eski A1 üniteleri (a1-01…03, Sonnet ile yazılmıştı) kullanıcı isteğiyle tamamen silindi. Yeni düzen A1/A2 değil, **sıfırdan metin okumaya 5 bölüm, 46 ünite** (harita: `tools/osmanlica/harita.py`):
I Harfler ve Yazı (1–9) · II Türkçe Ekler (10–22) · III Arapça Unsurlar (23–33) · IV Farsça Unsurlar (34–38) · V Metin Okuma (39–46).
Sıra: MEB Osmanlı Türkçesi programı ve İÜ AUZEF «Osmanlı Türkçesi» ders kitabının düzeni (yazı → Türkçe ekler → Arapça → Farsça → ebced/metin).

## Biçim (Selîka ile aynı sayfa, aynı veri)
- Ünite betiği `tools/osmanlica/u_NN.py` → `data/osmanlica-ders/u-NN.json`. Yardımcılar ve denetim `ortak.py` (satır biçimleri dosyanın başında).
- Cümle = `[osmanlıca, okunuş, bugünkü Türkçesi]`; Türkçesi okunuşla aynıysa boş bırakılır. Ses: okunuş tarayıcının Türkçe sesiyle okunur, bu yüzden **okunuştaki kelime sayısı Osmanlıca ile aynı olmalı** (denetim yakalar).
- Her ünite: giriş 5+, kaide açıklaması + 1–3 tablo + kartlar + notlar + 10 örnek, boşluk 8, seçim 8, diyalog 1–2 (12 satır), eşleştirme 6, okuma 3 paragraf + 5 soru, kurma 4, 20 kelime (köken: Türkçe/Arapça/Farsça), hikâye 7 paragraf + 7 soru + özet. Doğru şık hep ilk.
- Yazım usulü: ye `ی`, kef `ك`; sağır kef `ڭ` metinlerde gösterilir, gef `گ` gösterilmez (ك). Soru eki şimdilik ayrı (`وار می`); 9. ünitede bitişik yazılışı da (`وارمی`) öğretilecek — tanıklarda ikisi de var.
- Hikâye kadrosu: Sahaf Ahmed Efendi (İstanbul), eşi Fatma Hanım, oğlu Ali (7 yaşında, mektebe yeni başladı), kızı Ayşe, Dede (köyde), Nine (tepedeki evde), Hoca Efendi (mektep).

## Doğrulama (kullanıcı kuralı: hiçbir şey hafızadan yazılmaz)
- Kaideler her ünitenin başındaki yorumda adı geçen kaynaktan alındı: İÜ AUZEF ders kitabı (kevserhavuzu.com/documents/1-osmanli-turkcesi-185.pdf), Ankara Üniv. açık ders «Osmanlı Alfabesi» (acikders.ankara.edu.tr/mod/resource/view.php?id=88514, 88515, 88544), Anadolu Üniv. «Osmanlı Türkçesi» 1. ünite.
- **Yazım tanığı:** `tools/osmanlica/kaynak/tanik.json` — gerçek Osmanlıca metinlerde geçen ~33.000 yazım (UD_Ottoman_Turkish-BOUN iki yazılı treebank + OpenITI Osmanlıca baskı satırları). `python3 tools/osmanlica/ara.py kelime` Latin okunuştan tanıklı yazımı, `ara.py -o یازیم` bir yazımın tanığını gösterir. Yeniden kurmak: `kaynak/kur_tanik.py`.
- Her ünite çalışınca `tools/osmanlica/kontrol/u-NN.txt` yazılır: tanıklarda **geçmeyen** yazımlar (yanlış şıklar hariç). Bunların çoğu tanıklı bir köke düzenli ek almış biçimlerdir; geri kalanı **kontrol edilecek** (ör. قیز، قارداش، ننه، ایپ، شیشه).

## Durum
- Açık: Ünite 1–9 = **Bölüm I tamam** (alfabe, bitişme, elif, he, vav, ye, kalın-ince ünsüzler, kef çeşitleri, kalıp yazılışlar + sayılar + soru eki).
  - 7 kaynak: Ankara 88544 (ق/ك، غ/ك، ط/ت çiftleri, طاغ، صرچه/سرچه) + AUZEF (ص، ط، h=ه). 8 kaynak: Keleş, «Osmanlı Türkçesinde Kâf Harfi» (dergipark cuid 865033) — 5 çeşit. 9 kaynak: AUZEF (ناصل، نیچون، كبی، آرتق، قوزی/قوری، sayılar, bitişik soru eki آزمی).
  - Soru eki metinlerde hâlâ ayrı yazılıyor (okunuş kelime sayısı denetimi yüzünden); bitişik biçim 9. ünitede tablo ve okumada öğretildi.
- Sıradaki: **Bölüm II, Ünite 10 «Çokluk Eki»**.
- Yeni ünite: `u_NN.py` yaz → `python3 tools/osmanlica/kur.py` → `diller.html`'deki «N ünite açık» yazısını ve `sw.js` sürümünü artır. Mevcut ünite değişirse `kur.py` içindeki `SURUM`'a o ünitenin sayısını artır.
- Kullanılmış 120 kelimenin listesi ünite JSON'larında; denetim önceki ünitelerde geçen kelimeyi yeniden «20 kelime»ye almaz.
