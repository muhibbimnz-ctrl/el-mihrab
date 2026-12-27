/* el-İklîl alâ Medâriki't-tenzîl (Dârü'l-kütübi'l-ilmiyye 2012, yedi cilt): archive.org/details/AlEkleel.n
   Bilgisayardaki dahili tarayıcıda https://archive.org/stream/AlEkleel.n/AlEkleel_<cilt>_djvu.txt açılır, bu dosya javascript_tool ile çalıştırılır (C = cilt).
   PG[sayfa] basılı sayfanın metnidir (yaprak numarası = basılı sayfa; 1. ciltte denendi, öbür ciltlerde page_numbers.json ile denetle). */
const C=1,B=`https://archive.org/download/AlEkleel.n/AlEkleel_${C}_`,gz=async u=>new Response((await fetch(u)).body.pipeThrough(new DecompressionStream('gzip'))).text();
const ix=JSON.parse(await gz(B+'hocr_pageindex.json.gz')),st=await gz(B+'hocr_searchtext.txt.gz');window.PG=ix.map(x=>st.slice(x[0],x[1]));
window.nzI=t=>t.normalize('NFKC').replace(/[\u064b-\u065f\u0670\u0640\u200e\u200f]/g,'').replace(/[أإآٱ]/g,'ا').replace(/[ىیئ]/g,'ي').replace(/ة/g,'ه').replace(/ؤ/g,'و').replace(/ک/g,'ك').replace(/ء/g,'').replace(/[^\u0621-\u064a ]+/g,' ');
/* dener(sayfa, ibare): 1 = aynen var; altında kelimelerin bulunma oranı (tarama harf hatası olabilir, sayfaya gözle bakılır) */
window.dener=(s,q)=>{const P=nzI(PG[s]).replace(/ /g,''),w=q.split(' ');return P.includes(w.join(''))?1:w.filter(x=>P.includes(x)).length/w.length};
PG.length
