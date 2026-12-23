# Devam notu: kalan 27 ünite (C1 14–40)

Hedef: hepsini durmadan yazmak; 3–4 ünitede bir işle ve çalışma dalına gönder.

## Yazma yolu
1. Örnek: `ornek-c1.txt` (C1 12–13'ün tam metni, kısa biçim). Yeni üniteler aynı biçimde bir metin dosyasına yazılır.
2. `python3 yazim/plan.py plan.txt` → düşünülen kelimeler önceki ünitelerde var mı (`c1-14: kelime، kelime`). C1 14–20 adayları: `plan-c1-14-20.txt`.
3. `bash yazim/d.sh dosya.txt "c1-14 c1-15"` → kaynak/*.py üretir, derler, hataları yazar.
4. `python3 yazim/deg.py dosya.txt duzelt.txt` → düzeltme: `~kelime=>yeni kelime satırı` · `>>paragraf başı` + 2 satır (araya paragraf) · `+paragraf başı=>Arapça ek|Türkçe ek` · `!eski=>yeni`.
5. Âyet için `﴿36:40﴾` ya da `﴿2:255#1-7﴾` (kelime aralığı) yazılır, Kur'an metni kendiliğinden konur. `python3 yazim/ayet.py 2:255` kelimeleri numaralar.

## Ölçüler
30 kelime (seride tekrar yok), 5 mini metin (65–130 kelime; kısa çıkıyor, baştan 80 yaz), tahlil 80–150 kelime (Şâmile'den harfi harfine; 5 irab, 3 belâgat, 5 soru), uzun metin en az 420 kelime (önceki üniteler ~700; C1 11–13 420–490'da kaldı), 8 soru. Doğru şık hep ilk.

## Konular ve Şâmile'de bulunmuş metinler (https://shamela.ws/book/KİTAP/SAYFA)
Şâmile araması aynı anda en çok 2 istek kaldırıyor; `shamela_find_scoped` + kitap adı + limit 1 yeterli.
- 14 diplomasi: Hudeybiye antlaşması, İbn Hişâm II, 317 → 23833/1054
- 15 hitabet, kamuoyu: Hz. Ebû Bekir'in ilk hutbesi, İbn Hişâm II, 661 → 23833/1398
- 16 yargı: Hz. Ömer'in Ebû Mûsâ'ya mektubu, Dârekutnî V, 369–370, nr. 4472 → 9771/4194
- 17 fetva: İbn Kayyim, A'lâmü'l-muvakkıîn III, 429 → 29911/1596
- 18 makâsıd: Gazâlî, el-Mustasfâ, s. 174 → 5459/172
- 19 kamu görevi, vergi: Ebû Yûsuf, el-Harâc, s. 13 → 26333/12
- 20 ihtilaf âdâbı: Şâfiî, er-Risâle, s. 560 (md. 1671–1675) → 8180/645
- 21 tarih ilmi: İbn Haldûn I, 6 → 12320/4
- 23 Endülüs: Ebü'l-Bekā er-Rundî'nin mersiyesi, Nefhu't-tîb IV, 487 → 1002/2509
- 24 Moğol istilası: İbnü'l-Esîr, el-Kâmil X, 333 → 21712/6043
Aranacaklar: 22 İbn Battûta ya da İbn Cübeyr · 25 İbn Haldûn, "الظلم مؤذن بخراب العمران" · 26 Gazâlî, el-Münkız (şüphe) · 27 İbn Rüşd, Faslü'l-makâl · 28 Tahâvî (kader) · 29 Râgıb ya da İbn Miskeveyh (ahlâk) · 30 İbn Tufeyl ya da Câhiz (tefekkür) · 31 Gazâlî, İhyâ (para) · 32 İhyâ ya da Dımaşkî (ticaret) · 33 Câhiz, el-Buhalâ · 34 İbn Haldûn (iş bölümü) · 35 Makrîzî, İğâsetü'l-ümme (pahalılık) · 36–40 modern edebiyat: Menfalûtî, Râfiî, Hâfız İbrâhîm, Muveylihî, Şevkî.

## Sonda
README "Durum" satırı · `sw.js` sürümü +1 (`mihrab-v1082` yayımlanmadı) · sayfaya tarayıcıda bak · main'e yayın kullanıcının izniyle (`tools/arapca/yayin.sh` olduğu gibi kullanılmaz) · Arapça Ders Kitabı okunuşları kaldırılsın mı, bir kez sor.
