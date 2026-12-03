"""390px telefon testi: python3 tel.py <kitap_id> [ünite_sayısı]  (depo kökü 8765'te sunulur)"""
import sys, json, asyncio
from playwright.async_api import async_playwright
ID = sys.argv[1]; B = 'http://127.0.0.1:8765/medrese.html'
async def main():
    n = len(json.load(open(f'/home/claude/el-mihrab/data/kitap/calisma/{ID}.json'))['uniteler'])
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await br.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        await pg.add_init_script("for (const b of ['medrese','kadem','genel','ana','index']) localStorage.setItem('mihrab.nasil.'+b,'1')")
        hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)))
        pg.on('console', lambda m: m.type == 'error' and not any(x in m.text for x in ('ERR_TUNNEL','ERR_CONNECTION','net::','Failed to load resource')) and hata.append(m.text))
        async def git(h, bekle='.wrap'):
            await pg.goto(B + '#' + h); await pg.wait_for_timeout(900)
            w = await pg.evaluate('document.documentElement.scrollWidth')
            if w > 392: hata.append(f'{h}: yatay taşma {w}px')
        await git(f'/calisma/{ID}'); await pg.screenshot(path=f'/home/claude/test/{ID}_liste.png')
        for u in range(n):
            await git(f'/calisma/{ID}/{u}')
            s = await pg.locator('.cal-e').count()
            if s == 0: hata.append(f'ünite {u}: etkinlik yok')
            if u in (0, 1):
                btn = pg.locator('[data-g]').first
                if await btn.count(): await btn.click(); await pg.wait_for_timeout(200)
                await pg.screenshot(path=f'/home/claude/test/{ID}_u{u}.png', full_page=False)
        await git(f'/oku/{ID}')
        await pg.locator('details.serh').first.evaluate('d => d.open = true')
        await pg.locator('details.serh').first.scroll_into_view_if_needed()
        await pg.screenshot(path=f'/home/claude/test/{ID}_oku.png')
        print(f'{ID}: {n} ünite denendi; {await pg.locator("details.serh").count()} şerh kutusu')
        print('HATALAR:' if hata else 'hata yok', *hata[:20], sep='\n  ')
        await br.close()
asyncio.run(main())
