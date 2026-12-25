"""Bölüm kısayol ikonlarını SVG'den üretir (rsvg-convert + Pillow).
Kullanım: python3 tools/kisayol/ikon.py medrese [diraset ...]   (depo kökünden)
Üretilenler:
  img/ks/<b>-96|192|512.png      köşeleri yuvarlatılmış (manifest "any")
  img/ks/<b>-maskable-512.png    tam zemin (manifest "maskable")
  img/ks/<b>-180.png             tam zemin (iPhone apple-touch-icon)
  android/.../drawable-nodpi/ks_<b>_zemin.png   432 px tam zemin (uyarlanabilir ikon + requestPinShortcut)
  android/.../drawable-xxxhdpi/ks_<b>.png       192 px yuvarlak (Android 7.1 eski ikon)
SVG 108x108; işaret ortadaki 66 birimlik güvenli dairenin içinde kalmalı."""
import subprocess, sys, io
from pathlib import Path
from PIL import Image, ImageDraw
K = Path(__file__).resolve().parents[2]
RES = K / 'android/app/src/main/res'
def ciz(svg, n):
    return Image.open(io.BytesIO(subprocess.run(['rsvg-convert', '-w', str(n), '-h', str(n), str(svg)], check=True, capture_output=True).stdout)).convert('RGBA')
def maske(im, yuvarlak):
    n = im.size[0]; m = Image.new('L', (n * 4, n * 4), 0); d = ImageDraw.Draw(m)
    if yuvarlak: d.ellipse((0, 0, n * 4 - 1, n * 4 - 1), fill=255)
    else: d.rounded_rectangle((0, 0, n * 4 - 1, n * 4 - 1), radius=int(n * 4 * .22), fill=255)
    im.putalpha(m.resize((n, n), Image.LANCZOS)); return im
WEB = '--web' in sys.argv      # --web: Android kaynaklarına yazma (uygulamada kısayolu olmayan bölümler)
for b in [x for x in sys.argv[1:] if x != '--web']:
    svg = Path(__file__).with_name(b + '.svg')
    (K / 'img/ks').mkdir(parents=True, exist_ok=True)
    for n in (96, 192, 512): maske(ciz(svg, n), False).save(K / f'img/ks/{b}-{n}.png')
    ciz(svg, 512).save(K / f'img/ks/{b}-maskable-512.png')
    ciz(svg, 180).save(K / f'img/ks/{b}-180.png')
    if WEB: print(b, 'tamam (yalnız site)'); continue
    for d in ('drawable-nodpi', 'drawable-xxxhdpi'): (RES / d).mkdir(parents=True, exist_ok=True)
    ciz(svg, 432).save(RES / f'drawable-nodpi/ks_{b}_zemin.png')
    maske(ciz(svg, 192), True).save(RES / f'drawable-xxxhdpi/ks_{b}.png')
    print(b, 'tamam')
