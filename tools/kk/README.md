# Kelime Kelime Kur'an — veri üretimi

`python3 tools/kk/build.py` → `data/kk/1.json … 114.json` ve `data/kk/lemma.json`

- `okunus.py` — `data/q/tr.transliteration` âyet okunuşunu QAC kelimelerine hizalar (`data/morph` `sm` eşlemesi),
  vasıl izlerini geri alıp kelimenin tek başına okunuşunu kurar; kolay (Diyanet usûlü) ve ilmî biçim üretir.
- `anlam.py` — QAC morfolojisinden kelime anlamı kurar: önekler (و ف ب ل ك س أ يا), fiil çekimi (zaman, kişi, meçhûl,
  olumsuzluk: لم/لن/لا/ما), zamir ekleri, izâfet (Rabbi … âlemlerin).
- `g_v*.txt` fiil, `g_n*.txt` isim, `g_pn.txt` özel isim sözlüğü: `sözlük şekli<TAB>Türkçe` (isimde `görünen|ek alan gövde`).
- `lemmas.json` — sözlük şekilleri, tür, kök, geçiş sayısı.

Anlamlar otomatiktir; düzeltme için ilgili `g_*.txt` satırını değiştirip `build.py`'yi yeniden çalıştırın.
