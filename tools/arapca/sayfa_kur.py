# arapca-unite.html'i (Selîka) kurar: ingilizce-unite.html'in CSS'i (ortak görünüm) + Arapça ekleri + tools/arapca/_govde.html
# Kullanım: python3 tools/arapca/sayfa_kur.py   (İngilizce sayfanın görünümü değişirse yeniden çalıştır)
import os, re
KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
en = open(os.path.join(KOK, "ingilizce-unite.html"), encoding="utf-8").read()
css = re.search(r"<style>(.*?)</style>", en, re.S).group(1)
govde = open(os.path.join(KOK, "tools/arapca/_govde.html"), encoding="utf-8").read().split("\n", 1)[1]

BAS = """<!DOCTYPE html>
<html lang="tr"><head>
<meta http-equiv="Content-Security-Policy" content="object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<script src="kalkan.js"></script><script src="olay.js"></script><script src="dil-ders.js?v=3"></script><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Arapça Ders Kitabı (Elifbâ–C2) · el-Mihrâb</title>
<meta name="description" content="Sıfırdan C2'ye fasîh Arapça: alfabe, dilbilgisi, sesli diyaloglar, okuma, sıfır klavye cümle kurma, her ünitede 20 kelime ve uzun hikâye.">
<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#F4F1EA" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#141B1D" media="(prefers-color-scheme: dark)">
<link rel="icon" href="icon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Naskh+Arabic:wght@400;600;700&family=Amiri:wght@400;700&display=swap" rel="stylesheet" media="print" data-yazi>
<style>"""

EK = """
/* ---- Arapça ekleri ---- */
.fa{font-family:"Noto Naskh Arabic",Amiri,"Traditional Arabic","Segoe UI",Tahoma,serif;direction:rtl;unicode-bidi:isolate}
.kok{font-size:14px;color:var(--ink2);font-weight:400}
div.fa,p.fa{text-align:right}
.en.fa{font-size:21px;line-height:1.75;font-weight:600}
.okn{display:block;font-size:14px;color:var(--ind);font-style:italic;margin-top:2px;letter-spacing:.01em}
body.okk .okn{display:none!important}
.cum .no{float:left;margin-top:4px}
.soru .k.fa{font-size:20px;line-height:1.9;justify-content:flex-start}
.sec.fa button,.opt.fa{font-size:18px;line-height:1.6}
.opt.fa{text-align:right}
.esl button.fa{font-size:17px;text-align:right;line-height:1.6}
.par p.fa{font-size:21px;line-height:2.15;text-align:justify}
.alan.fa,.sec.fa{direction:rtl}
.alan.fa:empty::before{direction:ltr}
.blok{font-family:"Noto Naskh Arabic",Amiri,Tahoma,serif;font-size:18px}
.kel .w{font-size:25px}
.kel .no{font-size:14px}
.ornk .e.fa{font-size:19px;line-height:1.8}
.ykart b.fa{font-size:19px}
.wk .w{font-size:30px}
.tan .fa{font-size:16px;color:var(--ink2)}
.hk{padding:0 5px}
@media(min-width:900px){.en.fa{font-size:22px}.par p.fa{font-size:22.5px}}
/* ---- sade görünüm (2026-12) ---- */
body{font-size:15px}
main,.ic,.sek .ib{max-width:1200px}
main{padding:10px 6px calc(30px + env(safe-area-inset-bottom,0px))}
.kart{padding:12px 12px!important;border-radius:14px;margin-bottom:10px}
.par{padding:10px;border-radius:12px}
.ic{padding:6px 8px 4px}
.r2,.mrk p,.rozet,.xp{display:none!important}
.mrk h1{font-size:17px}
.sek{padding-top:4px;padding-bottom:4px}
.sek button{font-size:12.5px!important;padding:6px 10px!important}
.db{font-size:12px}
.en.fa{font-size:20px;line-height:1.9}
.okn{font-size:12.5px}
.soru .k.fa{font-size:17px}
.sec.fa button,.opt.fa{font-size:16px}
.esl button.fa{font-size:15px}
.par p.fa{font-size:20px;line-height:2.2}
.blok{font-size:16px}
.kel .w{font-size:24px}
.svb{display:flex;justify-content:space-between;align-items:center;width:100%;text-align:left;padding:11px 12px;margin-top:6px;border-radius:12px;border:1px solid var(--cizgi);background:var(--alt);font-weight:800;font-size:14px;color:var(--ink)}
.svb.on{background:var(--ind);color:var(--uz)}
.svl{display:none;padding:4px 0 6px}.svl.on{display:block}
.svl .ul p{display:none}
"""
out = BAS + css + EK + "</style>\n" + govde
open(os.path.join(KOK, "arapca-unite.html"), "w", encoding="utf-8").write(out)
print("arapca-unite.html yazıldı:", len(out), "bayt")
