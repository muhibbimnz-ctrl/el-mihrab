# İngilizce 4000 Kelime (eski adı 4000 Words)
Sayfa: `ingilizce-kelime.html` · veri: `data/ingilizce-kelime/` · ilerleme anahtarı: `ingk.v1`.
- Plan: A1 30, A2 40, B1 50, B2 50, C1 30 ünite; ünite başına 20 kelime = 4000. Seçim çizgisi "4000 Essential English Words"; tanım, cümle, diyalog ve metinlerin hepsi özgün.
- Kelime dağılımı `kelimeler.py` (P), alan ve başlıklar `alanlar.json`, Türkçe ünite adları `adlar_tr.json`. Her alandan 5 ünite; hikâyeler hep kişiler üzerinden dönmez.
- Yeni ünite: `kaynak/NN.txt` yaz (biçim için `kaynak/10.txt`) → `python3 tools/ingilizce-kelime/derle.py` (kapsamı denetler) → `diller.html`'de ünite sayısını ve `sw.js` sürümünü artır.
- Hikâye: 450-600 kelime, tek olay (başlangıç, sorun, deneme, çözüm, sonuç), en çok 3-4 kişi; ilk üç cümlede kim, nerede, ne istiyor belli. İma, kelime oyunu, şiirsel kapanış yok.
- Ünitede tek konu: 1. diyalog hikâyeye hazırlar, 2. diyalog aynı kişilerle sürer, bilgi metni konuyu açıklar; diyaloglar 18+ satır. 20 kelimenin her biri bu metinlerin en az birinde geçer, hikâyede en az 4'ü bulunur, doğal durmayan kelime hikâyeye zorlanmaz. Dil bilgisi yok; alıştırma anlam değil kullanım sorar. Şimdiki zaman, A1 cümleleri.
- Yalnız metinleri değiştirmek için: `degistir.py NN "Yeni ad" yeni.txt` (kelime kartları ve alıştırmaları kalır).
- `#Q`, `#B` ve sorularda ilk seçenek doğrudur; sayfa karıştırır.
- Sayfa değişirse: `_sekmeler.js` → `python3 tools/ingilizce-kelime/sayfa_kur.py`.
- `#G` her kelimeye günlük dilden 3 tam cümle (`kelime|cümle=çeviri;…`), `#S` 8 durum ("Bu durumda ne dersin?": `durum|doğru=çeviri|yanlış|yanlış`); kalıplar sekmesinde çıkar.
- **A2** (`kaynak/a2-NN.txt` → `a2-NN.json`): kelimeler ve sıra `kelimeler.py` içindeki `A2`, Türkçe adlar `adlar_tr.json` içindeki `A2`. Biçim örneği `kaynak/a2-01.txt`.
  - Önce 20 kelimeye bak, hikâyeyi onlarla kur: kitaptaki konu, geçmiş zaman, 550-700 kelime, 20 kelimenin en az 18'i HİKÂYEDE (kalanı diyalogda ya da bilgi metninde), diyaloglar 20+ satır. `#K` son sütununa geçmiş zaman biçimlerini de yaz.
  - `derle.py` bunları ve bölüm sayılarını denetler; bir hata varsa hiçbir dosya yazmaz, `yayin.sh` de göndermez.
  - 31-40: 3. kitabın ilk 10 ünitesi; hepsi yazıldı, **A2 40 ünitesiyle bitti**. A1 ile A2'de geçmiş kelime B1'de tekrar kullanılmasın (35'te "scare" yerine "pumpkin" kondu).
- **B1** (`kaynak/b1-NN.txt` → `b1-NN.json`): kelimeler `kelimeler.py` içindeki `B1`, Türkçe adlar `adlar_tr.json` içindeki `B1`. Biçim örneği `kaynak/b1-01.txt`. Hikâye 650-850 kelime, geçmiş zaman, 20 kelimenin en az 18'i hikâyede, diyaloglar 20+ satır.
  - 1-20: 3. kitabın 11-30. üniteleri; 21-50: 4. kitabın 30 ünitesi. 1-50'nin kelimeleri ve adları sözlükte hazır, 1-50 yazıldı, **B1 50 ünitesiyle bitti**. `derle.py` A1, A2, B1 arasında tekrar eden kelimeyi de yakalar.
  - Kitabın konusu esas alınır, cümleleri kopyalanmaz.
- Alıştırmaları denemek için: `python3 -m http.server 8123` → `python3 tools/ingilizce-kelime/dene.py [a2-01]`.
