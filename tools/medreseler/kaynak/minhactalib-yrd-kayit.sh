# kullanım: kayit.sh "mesaj" — DURUM satırı minhactalib-unite'den güncellenir
cd /home/user/el-mihrab
python3 - "$2" <<'P'
import re,glob,sys
p='tools/medreseler/serh/DEVAM-MINHACTALIB.md';s=open(p).read()
n=len(glob.glob('tools/medreseler/kaynak/minhactalib-unite/[0-9][0-9][0-9].txt'))
u=sorted(glob.glob('tools/medreseler/kaynak/minhactalib-unite/[0-9][0-9][0-9].txt'))[-1]
b=open(u).readline().split('|')[-1].strip()
d=f"<!--DURUM-->\n- Yazılan son ünite: {n:03d} ({b}). Sıradaki: {sys.argv[1]}\n- Denetim: `bash tools/medreseler/kaynak/minhactalib-dr.sh` → hata 0; metin farkı yalnız henüz yazılmayan kısımdır.\n- Kaynak metinler yeni kapta yoktur; önce `minhactalib-indir.py`, sonra `minhactalib-hazir.sh` çalıştırılır.\n<!--/DURUM-->"
s=re.sub(r'<!--DURUM-->.*?<!--/DURUM-->',lambda m:d,s,flags=re.S);open(p,'w').write(s)
P
git add -A tools/medreseler/kaynak/minhactalib* tools/medreseler/serh/*inhactalib* tools/medreseler/serh/DEVAM-MINHACTALIB*.md data/medreseler/metin/minhactalib.json data/medreseler/serh/minhactalib.json
git commit -qm "[CF-Pages-Skip] Minhâcü't-tâlibîn: $1

$IMZA" && git push -q origin HEAD 2>&1 | tail -1; git log --oneline | head -1
