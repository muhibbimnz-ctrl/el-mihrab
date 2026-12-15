# 4000 Words · İngilizce kelime serisi
Sayfa: `ingilizce-kelime.html` · veri: `data/ingilizce-kelime/` · ilerleme anahtarı: `ingk.v1`.
- Plan: A1 30, A2 40, B1 50, B2 50, C1 30 ünite; ünite başına 20 kelime = 4000. Seçim çizgisi "4000 Essential English Words"; tanım, cümle, diyalog ve metinlerin hepsi özgün.
- Kelime dağılımı `kelimeler.py` (P), alan ve başlıklar `alanlar.json`. Her alandan 5 ünite; hikâyeler hep kişiler üzerinden dönmez.
- Yeni ünite: `kaynak/NN.txt` yaz (biçim için `kaynak/10.txt`) → `python3 tools/ingilizce-kelime/derle.py` (kapsamı denetler) → `diller.html`'de ünite sayısını ve `sw.js` sürümünü artır.
- Hikâye 430+ kelime, iki diyalog 18+ satır; 20 kelimenin hepsi hem hikâyede hem diyaloglarda geçer. Dil bilgisi yok; alıştırma anlam değil kullanım sorar. Şimdiki zaman, A1 cümleleri.
- `#Q`, `#B` ve sorularda ilk seçenek doğrudur; sayfa karıştırır.
- Sayfa değişirse: `_sekmeler.js` → `python3 tools/ingilizce-kelime/sayfa_kur.py`.
