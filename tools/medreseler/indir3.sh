while read k v; do u=$(awk -F'\t' -v v=$v '$1==v{print $16}' m.csv); curl -sSL -m 200 -o /tmp/ham/$k.txt -w "$k %{http_code} %{size_download}\n" "$u"; done <<X
mutenebbi 0354Mutanabbi.Diwan.JK007610-ara1
hamase 0502IbnCaliTabriziShaybani.DiwanHamasa.Shamela0006907-ara1
lubbusul 0926ZakariyyaAnsari.LubbUsul.ShamAY0037544-ara1
cezeriyye 0833IbnJazari.ManzumaJazariyya.Shamela0012093-ara1
kitabasar 0189MuhammadShaybani.Athar.JK011277-ara1
muvmuh 0179MalikIbnAnas.Muwatta.Shamela0016050-ara1
minhacabidin 0505Ghazali.MinhajCabidin.Kraken220414225509-ara1
takribnevevi 0676Nawawi.Taqrib.Shamela0005586-ara1
nehcbelaga 0406SharifRadi.NahjBalagha.Shia20200618-ara1
cevamicami 0548IbnHasanTabarsi.TafsirJawamicJamic.Shia002356Vols-ara1
itmam 0911Suyuti.ItmamDiraya.Shamela0010733-ara1
kelile 0139IbnMuqaffac.KalilaWaDimna.Shamela0026537-ara1
sssuzur 0761JamalDinIbnHisham.SharhShudhurDhahab.Shamela0006969-ara1
ezheriyye 0905IbnCabdAllahWaqqadAzhari.SharhAzhariyya.Shamela0096610-ara1
cevhermeknun 1190AhmadDamanhuri.LubbMasun.ShamAY0034541-ara1
telhis 0739JalalDinQazwini.TalkhisMiftah.Shamela0042822BK1-ara1
X
