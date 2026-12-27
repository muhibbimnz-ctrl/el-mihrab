cd /home/user/el-mihrab; export KAY=/home/claude/kay
python3 tools/medreseler/kaynak/cem-metin.py && python3 tools/medreseler/kaynak/cem-kur.py cem && python3 tools/medreseler/cem-serh.py cem 2>&1 | tail -3
