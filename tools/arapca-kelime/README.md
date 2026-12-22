# Arapça Kelime Hazinesi
Sayfa: `arapca-kelime.html` (Diller › Arapça). Kaynak: `kaynak/<id>.py` → `python3 tools/arapca-kelime/derle.py` (denetler, JSON + harita yazar). Sayfa: `sayfa_kur.py` (farsca-kelime.html ve arapca-unite.html'den kurar). Metinler **tam harekeli** olmalı.

## Kullanıcının kararları (2026-12-22)
- 4 kutucuk: 30 kelime (altında testi) · mini metinler (3–4, her ünitede şart değil) · diyalog · hikâye.
- Kelimelerin hepsi diyalogda/hikâyede geçmek zorunda değil; metne zorla sokma.
- **Diyalog kısa olmasın, güzel olsun:** en az 30 satır, küçük bir olay, nükte, sıcak bir son; hikâyeden ayrı konu. Soru-cevap pinponu yapma.
- Hikâye: tek olay, açık, A1'de 260–350 Arapça kelime.
- A1 40 ünite (20 A1 + 20 A2), B1 40 ünite (20 B1 + 20 B2), C1 40 ünite. Her 5 ünitede konu değişir.
- **Okunuş (Latin harfli) yazılmaz**, hiçbir seviyede (2026-12-22, «kaldır onu, bunları yazma»). `okunus.py`den yalnız `ciplak` kullanılır.
- Kelime seride tekrar etmez (derle.py yakalar).

## C1 düzeni (diyalog yok; derle.py sayıları denetler, örnek: kaynak/c1_01.py)
- 30 kelime + test: mücerret kavram, ıstılah, edebî fiil, deyim (tür `deyim`).
- `pasaj`: 5 mini metin, 90–130 kelime; makale, tenkit, mektup, ilmî açıklama, hikmetli nesir. Her birinde çıkarım sorusu.
- `tahlil` (3. kutucuk, Metin Tahlili): gerçek klasik eserden 80–150 kelime. `ham` = Şâmile'den kopyalanan metin; harekeli metin harfi harfine aynı olmalı (denetlenir). `kaynak` cilt/sayfa, `url` Şâmile sayfası; lügat, 5 irab, 3 belâgat, 5 soru.
- `hikaye`: uzun metin, 700–900 kelime, 8 soru. Sorular metinde yazanı değil maksadı ve çıkarımı sorar; yanlış şıklar makul olur.
- Âyetler ﴿…﴾ içinde `data/q/quran-simple` yazımıyla (denetlenir). Hadis ve alıntı asıl kaynağından doğrulanır, yeri Türkçe çeviride yazılır; doğrulanamayan yazılmaz.
- Uzun metin 1–10'da 665–725 kelime. 7–10'un mini metinleri 65–80 kelime (hedef 90–130), derle.py'de alt sınır bu yüzden düşük.

## Konular
A1: 1–5 günlük hayat · 6–10 aile ve ev · 11–15 çarşı ve yemek · 16–20 dinî hayat · 21–25 tabiat ve hayvanlar · 26–30 kolay masallar · 31–35 peygamber kıssaları · 36–40 kolay edebiyat
B1: 1–5 şehir ve yolculuk · 6–10 siyer · 11–15 iş ve meslek · 16–20 edebiyat · 21–25 sağlık · 26–30 İslam tarihi · 31–35 ahlak ve toplum · 36–40 bilim ve teknoloji
C1: 1–5 klasik nesir (Câhiz, İbnü'l-Mukaffa', Tevhîdî, Hemedânî, İbn Hazm) · 6–10 tefsir ve Kur'an ilimleri · 11–15 basın ve siyaset · 16–20 fıkıh ve hukuk · 21–25 tarih ve medeniyet · 26–30 felsefe ve kelâm · 31–35 ekonomi ve toplum · 36–40 modern edebiyat

## Durum
A1 1–40 (bitti), B1 1–12, C1 1–10 yazıldı. Sıradaki: B1-13 (küçük işletme), 14 (öğretmenlik), 15 (emeklilik). Kullanıcı kota için bir oturumda 2–3 ünite istiyor (2026-12-22).
