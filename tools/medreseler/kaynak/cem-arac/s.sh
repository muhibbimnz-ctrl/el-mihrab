# s.sh "anahtar c/s[-s2]" … : sayfa oku;  a.sh gibi arama: "anahtar|ibare|adet|önce|sonra"
cd /home/user/el-mihrab; export KAY=/home/claude/kay
for q in "$@"; do case "$q" in *"|"*) python3 tools/medreseler/kaynak/cem-ara.py "$q";; *) k=${q%% *}; r=${q#* }; v=${r%%/*}; p=${r#*/}; a=${p%-*}; b=${p#*-}; for i in $(seq $a $b); do echo "[$k $v/$i]"; python3 tools/medreseler/kaynak/cem-ara.py "$k|s $v/$i" | tail -n +2; done;; esac; done
