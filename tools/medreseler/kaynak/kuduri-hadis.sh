cd /home/claude/el-mihrab; python3 tools/medreseler/kaynak/hadis-ara.py "$@" 2>/dev/null | awk '/^##/{print;n=0;next} n<2{print;n++}' | cut -c1-330
