cd /home/claude/el-mihrab; export CHROME=$(which google-chrome || ls /opt/pw-browsers/chromium*/chrome-linux/chrome | head -1)
python3 tools/medreseler/pdf_serh.py meani "Muhtasaru’l-Meânî" "مختصر المعاني" "Sa‘düddîn et-Teftâzânî" 2>&1 | grep -v proxy; pdfinfo data/medreseler/pdf/meani.pdf | grep Pages; python3 /tmp/bos.py data/medreseler/pdf/meani.pdf $1
