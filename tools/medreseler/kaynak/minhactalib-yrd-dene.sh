cd /home/user/el-mihrab
python3 - "$@" <<'P'
import sys,runpy,playwright.sync_api as p
o=p.BrowserType.launch
p.BrowserType.launch=lambda s,**k:o(s,**{**k,'executable_path':'/opt/pw-browsers/chromium'})
sys.argv=['tools/medreseler/dene.py']+sys.argv[1:]
runpy.run_path('tools/medreseler/dene.py',run_name='__main__')
P
