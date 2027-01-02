# el-Muallakāt (`siir`) — devam notu
- Esas metin: OpenITI Shamela0011253 (Zevzenî, Dâru İhyâi't-türâs 1423/2002). `siir-ham.py` → `siir-ham.txt` (`[kaside.beyit|sayfa]`); baskı hataları `siir-duzelt.txt`.
- Ünite: `siir-unite/N.txt`. `p:` harekeli metnin kendisidir, derleyici ham nüshayla harf harf karşılaştırır. Parça ≤45 kelime (uzunsa `siir-bol.py`; `-l 45` listeler); yoksa PDF'te boşluk kalır.
- Beyit sırası: `bs: N. beyit: konu` → p/t beyit → `k: **Kelimeler.**` → Zevzenî p/t → `k: **İ‘râb.**` → `k: **Belâgat.**` → gerekirse `dk:`.
- Nâşir eki şerhler (“هذا الشرح ليس للزوزني”) `atla:` ile alınmaz; izah Enbârî ve Tebrîzî'den, `dk:` ile söylenir.
- Derleme `siir-kur.py siir --ara` · vezin `siir-vezin.py hepsi` · PDF `siir-pdf.py siir "el-Muallakāt" "الْمُعَلَّقَاتُ السَّبْعُ" "Şerh: Zevzenî"`. Kaynaklar `KAY=/home/claude/kay`: zvz, enb, tbz, lsn, hzn, sua, cmh, rvd, edk, ket, isl (OpenITI, `.txt`).
- Kalan: üniteler, 00.txt (mukaddime, kaynaklı), site (`telhis-site.py` uyarlanacak), denetim, PDF, rapor, yayın onayı.
- Durum: 1–75. üniteler bitti (Amr b. Külsûm’un sonuna kadar). Sıradaki 7.1 (Antere; Şâmile page_id = basılı sayfa + 23), ardından Hâris b. Hillize.
