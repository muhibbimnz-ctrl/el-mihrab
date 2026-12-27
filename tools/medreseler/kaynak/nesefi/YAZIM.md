# Nesefî (Medârikü't-tenzîl) tam tercüme ve izah: yazım kılavuzu

Kitabın tamamı, hiçbir cümle atlanmadan ve özetlenmeden Türkçeye çevrilir. Müellifin sözüne ekleme yapılmaz; ek bilgi yalnız `k:` satırına, kaynağıyla yazılır.
Önce oku: `tools/medreseler/serh/SERH-DILI.md`, `terimler.txt`, örnek olarak `unite/002-034.txt`, `002-142.txt`, `002-146.txt`.

## Komutlar (depo kökünden; `export KAY=<kaynak klasörü>`)
- `python3 tools/medreseler/kaynak/nesefi/oku.py 3 1 20`: metin satırları (dosya satır no ile) ve öbür nüshaların farkları. Bir defada ~1.300 Arapça kelime okunur (çıktı kesilir).
- `python3 tools/medreseler/kaynak/nesefi/yama.py 3 <<'X'`: metin düzeltmesi. `no§eski§yeni` (`\n` satır böler) · `no§=§yeni satır` · `no§-` siler · `no§<` satırı öncekine ekler. Numaralar oku.py çıktısındakidir; bir çağrıdaki bütün yamalar aynı numaralara göredir, sonra numaralar değişir.
- `python3 tools/medreseler/kaynak/nesefi-ara.py "ksf|ibare|adet|önce|sonra" …`, sayfa: `"ksf|s 1/199"`. Harekesiz, hemzesiz (أإآ→ا, ى→ي, ة→ه, ؤ→و, ئ→ي; sondaki ء kalır), noktalama yok. Kaynaklar: ksf Keşşâf, byz Beyzâvî, ebs Ebüssuûd, tib Tîbî, raz Râzî, krt Kurtubî, slb Sa‘lebî, bhm Ebû Hayyân, zky Zeylaî Tahrîcü ehâdîsi'l-Keşşâf (hadislerin kaynağı; Keşşâf sırasıyla numaralı), nsb Nasbü'r-râye (dosyası `nasb`), nsr en-Neşr (kıraat), hid Hidâye, mbs Mebsût, bed Bedâi‘, red Reddü'l-muhtâr, itk İtkān, lis Lisân.
- `python3 tools/medreseler/kaynak/nesefi/ikl.py <cilt 1-7> "ibare"`: el-İklîl (Medârik'in şerhi; metindeki şüpheli kelime buradan sorulur). Sayfa numarası bilinmediği için dipnotta gösterilmez.
- `python3 tools/medreseler/kaynak/nesefi/kur.py 3`: yalnız 3. sûreyi denetler (`003-001` ünite adı da olur). **0 hata** olmalı. Argümansız çalıştırma; o, ana oturumun işidir.

## Metin (`metin/SSS.txt`)
Önce tashih, sonra tercüme. `{…}` tefsir edilen âyetin lafzı, `﴿…﴾` başka yerden iktibas yahut i‘râb için anılan söz, `¦a … b¦` beyit, `«…»` alıntı. Bakılacaklar:
- fark listesindeki anlamlı kelime farkları (dizgi hatası olanlar alınmaz) · noktalama kaynaklı bozukluk · `{…}` yahut `@s:a` yanlış yerdeyse düzeltilir (yeni âyet `@s:a` satırıyla başlar) · âyet lafzı olup `﴿…﴾` kalmışsa `{…}` yapılır, i‘râb için anılan `{…}` ise `﴿…﴾` olur · şiirler `¦…¦`.
- Anlamı değiştiren her tashih `notlar/SSS.txt`'ye bir satır: `3:7 eski → yeni (dayanak)`. Hocaya sorulacak şüphe varsa aynı dosyaya `SORU: …`.

## Ünite (`unite/SSS-NNN.txt`; NNN ilk âyet)
```
# 3:1-9 | Muhkem ve müteşâbih          (başlık konuyu söyler; ünite ~700-1.300 Arapça kelime)
b: Sûre bilgisi                          (yalnız sûrenin ilk ünitesinde, 2-3 cümle: adın mânâsı, konusu)
@1-2                                     (metindeki @3:1-2 öbeğiyle aynı; sûre adı satırı varsa @0)
Her düz satır metindeki sıradaki bir satırın tam tercümesidir; satır sayısı eşit olmalı.
k: önceki satırın izahı … [[ksf 1/335|sayfadaki en az üç dört kelimelik ibare]]
```
- `{…}` âyetin mânâsıdır, müellifin sözü dışında kalır; metindeki her `{…}` için tercümede de olur. Âyetin parçaları okununca düzgün bir meal çıksın; meal müellifin verdiği mânâya uysun.
- Başka âyetlerden iktibasların mânâsı tırnak içinde, ardından yeri: "…" (A‘râf 7/12). Yanlış numara varsa mushaftan (`data/q/quran-uthmani/<s>.json`) düzelt.
- Nahiv bahsinde Arapça kelime Arapça harfle bırakılır, hükmü Türkçe söylenir. Beyit: `¦Türkçe mânâ¦`; gerekirse izahta açıklanır.
- Dua cümleleri terimler.txt'deki gibi iki çizgi arasında: —Allah ondan razı olsun—.
- Kārîler: مكي Mekkeli kārî (İbn Kesîr) · شامي Şamlı kārî (İbn Âmir) · مدني Medineliler (Nâfi‘, Ebû Ca‘fer) · بصري Basralılar (Ebû Amr, Ya‘kūb) · كوفي Kûfeliler · حجازي Hicazlılar · عراقي Iraklılar · **علي Kisâî'dir** (Hz. Ali değil; sahâbî ise siyaktan anlaşılır) · يزيد Ebû Ca‘fer · سهل Sehl · أبو بكر (Âsım'ın râvisi) Ebû Bekir · الشيخ أبو منصور Mâtürîdî (metinde: Şeyh Ebû Mansûr) · صاحب الكشاف Keşşâf sahibi.
- Dil: açık, ağırbaşlı, kısa cümleli Türkçe; Arapçanın cümle kuruluşu taklit edilmez. "Yani" ve ";" ile şişirilmez. Uydurma, tahmin, emin olunmayan söz yazılmaz.

## İzah (`k:`)
Her satıra değil, okurun gerçekten ihtiyaç duyduğu yere: hadisin kaynağı ve derecesi (zky), Hanefî hükmü ve öbür mezheplerin görüşü, Mu‘tezile'ye cevap, müellifin Keşşâf'tan ayrıldığı yer, kapalı kalan nahiv veya kıraat meselesi, İsrâiliyat'a dair uyarı. 1-3 cümle. ~150-200 Arapça kelimeye bir izah yeter.
Dipnotsuz izah olmaz. Söylenen şey gösterilen sayfada gerçekten yazıyor olmalı: önce ara ve oku, sonra yaz. İbare arama çıktısındaki yazımla kopyalanır.
Müellifin sözü Ehl-i sünnet'e veya Hanefîlere aykırı bir görüş naklediyorsa kimin görüşü olduğu belli edilir. Peygamberler hakkında edep dili korunur.

## İki okuma
1. Yazım bitince her ünite Arapçasıyla cümle cümle karşılaştırılır: atlanan cümle, yanlış zamir, ters çevrilen hüküm, yanlış nispet, yanlış sûre numarası.
2. Sonra yalnız Türkçesi okunur: anlaşılmayan cümle, tutarsız terim, yazım.
Yapılmayan okuma yapıldı diye yazılmaz.
