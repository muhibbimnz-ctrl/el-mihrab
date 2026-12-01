# Bütün açık İngilizce ünitelerini Playwright'ta açar: 5 sekme, hata, hikâye vurguları.
# Kullanım: python3 tools/ingilizce/hepsi.py [a2-20 ...]   (boşsa hepsi)
import json, sys, threading, functools, http.server, socketserver, os
from playwright.sync_api import sync_playwright

KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
H = json.load(open(os.path.join(KOK, "data/ingilizce/harita.json"), encoding="utf-8"))
ids = sys.argv[1:] or [u["id"] for u in H["uniteler"] if u.get("dosya")]

class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Sessiz, directory=KOK))
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()

hata_say = 0
with sync_playwright() as p:
    b = p.chromium.launch()
    for uid in ids:
        pg = b.new_page(service_workers="block")
        hatalar = []
        pg.on("pageerror", lambda e: hatalar.append(str(e)))
        pg.goto(f"http://127.0.0.1:{port}/ingilizce-unite.html#{uid}")
        pg.wait_for_selector("#sek button", timeout=10000)
        pg.wait_for_function("document.querySelector('.yuk')===null", timeout=10000)
        sonuc = []
        for n in range(1, 6):
            pg.click(f"#sek button[data-s='{n}']")
            sonuc.append(pg.evaluate("document.querySelectorAll('#m section, main section').length"))
        hk = pg.evaluate("document.querySelectorAll('.hk').length")
        hkt = pg.evaluate("new Set([...document.querySelectorAll('.hk')].map(x=>x.dataset.hk)).size")
        ad = pg.evaluate("document.querySelector('#unAd').textContent")
        durum = "TAMAM" if not hatalar and all(sonuc) and hkt == 20 else "SORUN"
        if durum != "TAMAM": hata_say += 1
        print(f"{uid:7} {durum}  {ad}  sekme-bölüm:{sonuc}  vurgu:{hk} (farklı {hkt}/20)" + (f"  HATA:{hatalar}" if hatalar else ""))
        pg.close()
    b.close()
srv.shutdown()
print(f"\n{len(ids)} ünite, {hata_say} sorunlu")
sys.exit(1 if hata_say else 0)
