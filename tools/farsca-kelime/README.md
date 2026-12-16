# Farsça Kelime Hazinesi
Sayfa: `farsca-kelime.html` · veri: `data/farsca-kelime/` · ilerleme anahtarı: `fark.v1`. İngilizce kelime serisinin (tools/ingilizce-kelime) Farsçası; yapı, sekmeler ve alıştırmalar aynı. Adında "4000" geçmez.
- Plan: A1 30, A2 40, B1 50, B2 50, C1 30 ünite; ünite başına 20 yeni kelime. **Sıra: önce B1, sonra B2**, ardından A1, A2, C1.
- Konular beşerli bloklarla gider: 1-5 Fars edebiyatı, 6-10 Tarih, 11-15 Din, 16-20 Hikmet ve ahlak, 21-25 Bilim ve tabiat, 26-30 Şehirler ve seyahat, 31-35 Günlük hayat, 36-40 Sağlık, 41-45 Sanat ve meslekler, 46-50 yeniden Fars edebiyatı.
- Önce hikâyenin konusu, sonra kelimeler seçilir. Aynı kelime iki ünitede hedef olamaz (`derle.py` yakalar).
- Dinî ve tarihî bilgi doğrulanmadan yazılmaz; rivayet olan "rivayet" diye belirtilir. Metinler özgündür.
- Yeni ünite: `kaynak/b1-NN.txt` (örnek `kaynak/b1-01.txt`) → `python3 tools/farsca-kelime/derle.py` → `tools/farsca-kelime/yayin.sh "mesaj"`. Diller sayfasındaki ünite sayısını `derle.py` günceller.
- Sınırlar (B1): hikâye 650-850 kelime, 20 kelimenin en az 18'i hikâyede; iki diyalog 20+ satır; bilgi metni 3 paragraf, 170+ kelime. Ünitede tek konu: 1. diyalog hazırlar, 2. diyalog aynı kişilerle sürer, bilgi metni konuyu açıklar.
- Biçim:
  - `#U no|Farsça ad|alan|Türkçe ad`
  - `#K` `kelime|tür(i/f/s/z/e/b/d)|tr|Farsça tanım|örnek|tr|kalıp=tr;kalıp=tr|biçim|not`. Biçim boşsa kelimenin kendisi çekilir; fiil için `mastar:geçmiş/geniş` (جویدن:جوید/جو), birden çok gövde boşlukla, gövde içindeki boşluk `+` ile. Not: Türkçede anlamı farklı ortak kelimeler (yalancı eş).
  - `#G` kelimeye 3 günlük cümle; `#S` durum|doğru|yanlış|yanlış, cümleler `kelime1` biçiminde `#G`'den çağrılır (1-3).
  - `#D Farsça başlık|Türkçe başlık|durum|Ad=k,Ad=e` (k kadın, e erkek sesi); `#Q`, `#B`, `#R` İngilizcedeki gibi, ilk seçenek doğrudur.
  - Soru işareti ve virgül iki türlü de yazılabilir, sayfaya Farsçası gider. Yarım boşluk `~` ya da ZWNJ.
- Okunuş elle yazılmaz: `okunus.py` üretir (kaynak: ders kitabındaki okunuşlar + `fiil.txt` + `sozluk_ek.json`). `#K`, `#G`, `#D` içinde **izafe esreyle (ِ) yazılır**, sayfada görünmez. Bilinmeyen kelime `#O kelime=okunuş;…` satırında verilir; tek yerlik düzeltme `kelime{okunuş}`.
- Denemek için: `python3 -m http.server 8123` → `python3 tools/farsca-kelime/dene.py [b1-05]`.
