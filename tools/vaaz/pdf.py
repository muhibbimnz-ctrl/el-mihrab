# data/vaaz/<id>.html -> data/vaaz/pdf/<id>.pdf (Chrome headless ile)
# Kullanım: FONT_DIR=/yol/fontlar python3 tools/vaaz/pdf.py [id ...]
# FONT_DIR içinde Amiri-Regular.ttf, Amiri-Bold.ttf, SourceSerif4-Regular.otf, SourceSerif4-Semibold.otf, SourceSerif4-It.otf aranır.
import os, sys, json, glob, subprocess, tempfile, pathlib
KOK = pathlib.Path(__file__).resolve().parents[2]
VD = KOK / 'data' / 'vaaz'; PD = VD / 'pdf'; PD.mkdir(exist_ok=True)
FD = pathlib.Path(os.environ.get('FONT_DIR', '/home/claude/font'))
def f(ad):
    r = glob.glob(str(FD / '**' / ad), recursive=True)
    return pathlib.Path(r[0]).as_uri() if r else ''
CSS = f"""
@font-face{{font-family:Amiri;src:url({f('Amiri-Regular.ttf')})}}
@font-face{{font-family:Amiri;font-weight:700;src:url({f('Amiri-Bold.ttf')})}}
@font-face{{font-family:SS;src:url({f('SourceSerif4-Regular.otf')})}}
@font-face{{font-family:SS;font-weight:700;src:url({f('SourceSerif4-Semibold.otf')})}}
@font-face{{font-family:SS;font-style:italic;src:url({f('SourceSerif4-It.otf')})}}
@page{{size:A4;margin:16mm 17mm 16mm 17mm}}
body{{font-family:SS,serif;font-size:11pt;line-height:1.5;color:#1b1b1b}}
.vz-bas{{text-align:center;margin-bottom:8pt}}.vz-et{{font-size:8.5pt;letter-spacing:.15em;text-transform:uppercase;color:#8C6F2A;font-weight:700}}
h1{{font-size:19pt;margin:3pt 0 0}}h2{{font-size:14pt;color:#1F4D3F;border-bottom:.6pt solid #bfae86;padding-bottom:2pt;margin:14pt 0 6pt;page-break-after:avoid}}
h3{{font-size:10pt;letter-spacing:.06em;text-transform:uppercase;color:#8C6F2A;margin:11pt 0 4pt;page-break-after:avoid}}
p{{margin:0 0 6pt}}ul,ol{{margin:0 0 6pt;padding-left:16pt}}li i{{color:#6d6555;font-size:9.5pt}}li{{margin:0 0 3pt}}
.ar{{font-family:Amiri,serif;direction:rtl;text-align:right;font-size:15pt;line-height:1.85;margin:3pt 0 4pt}}
.ar.ayet{{text-align:center;background:#f6f0e1;padding:5pt 8pt;border-radius:5pt}}.ar-i{{font-family:Amiri,serif;font-size:13pt}}
.fa{{font-family:Amiri,serif;direction:rtl;text-align:center;font-size:14pt;line-height:1.8}}.fa p{{margin:0 0 4pt}}
.mt{{font-style:italic}}.ky{{font-size:8.5pt;color:#6d6555;margin:-3pt 0 7pt}}
.vz-ozet{{border:.6pt solid #d9cba8;border-radius:5pt;padding:5pt 8pt}}
.vz-ders{{border-left:2pt solid #b8963e;background:#f8f3e6;padding:4pt 7pt;margin:-2pt 0 8pt;font-size:10pt}}.vz-ders b{{color:#8C6F2A}}.vz-ders i{{color:#6d6555;font-size:8.5pt;font-style:normal}}
.alt{{margin-top:14pt;font-size:8pt;color:#888;text-align:center}}
"""
CH = os.environ.get('CHROME') or next((c for c in ['google-chrome', 'chromium', 'chromium-browser'] if subprocess.run(['which', c], capture_output=True).returncode == 0), None)
ids = sys.argv[1:] or [v['id'] for v in json.load(open(VD / 'liste.json', encoding='utf-8'))['vaazlar']]
for i in ids:
    gov = (VD / f'{i}.html').read_text(encoding='utf-8')
    html = f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{gov}<p class="alt">el-Mihrâb · el-mihrab.com</p></body></html>'
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8') as t: t.write(html)
    out = PD / f'{i}.pdf'
    subprocess.run([CH, '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={out}', 'file://' + t.name], capture_output=True, timeout=120)
    os.unlink(t.name); print(i, out.stat().st_size if out.exists() else 'HATA')
