/* Google'da görünen tanıtım sayfaları: ders/*.html (medrese kitapları + dil dersleri), dersler.html (hepsinin listesi) ve sitemap.xml.
   Kaynak: medreseler-veri.js, data/medreseler, data/<dil>/harita.json. Yeni kitap ya da ünite eklenince depo kökünde çalıştırın:
     node tools/arama/uret.js
   Metnin kendisi buraya konmaz; yalnız künye, tanıtım ve konu başlıkları yazılır, sayfa uygulamadaki kitaba bağlanır. */
const fs=require('fs'),vm=require('vm'),SITE='https://el-mihrab.com';
const c={window:{}};vm.createContext(c);
vm.runInContext(fs.readFileSync('medreseler-veri.js','utf8').replace("'use strict';",'')+';this.X={ILIM,K,M,OKU,SERH,TEF}',c);
const {ILIM,K,M,OKU,SERH,TEF}=c.X,oku=f=>JSON.parse(fs.readFileSync(f,'utf8'));
const e=s=>String(s==null?'':s).replace(/[&<>"]/g,x=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[x])),arapca=s=>/[\u0600-\u06ff]/.test(s);
const slug=s=>s.toLocaleLowerCase('tr').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ı/g,'i').replace(/[’‘'`]/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
const CSS=`:root{--bg:#f7f1e3;--kart:#fffaf0;--yazi:#2b2418;--soluk:#655b49;--yesil:#1f5f4f;--cizgi:#e0d2b0}
@media(prefers-color-scheme:dark){:root{--bg:#15130f;--kart:#1f1c16;--yazi:#efe7d6;--soluk:#b1a792;--yesil:#6cc5a8;--cizgi:#3a342a}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--yazi);font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.kap{max-width:1080px;margin:0 auto;padding:0 18px}header{border-bottom:1px solid var(--cizgi)}header .kap{display:flex;align-items:center;gap:12px;min-height:62px}header img{border-radius:9px;display:block}header a{color:var(--yesil);font-weight:700;text-decoration:none}header a:last-child{margin-left:auto}
h1{font-size:clamp(27px,4.6vw,42px);line-height:1.2;margin:32px 0 6px}h2{font-size:23px;margin:34px 0 10px;color:var(--yesil)}h3{font-size:18px;margin:22px 0 6px}
.ar{font-family:Amiri,"Traditional Arabic","Noto Naskh Arabic",serif}.buyuk{font-size:34px;line-height:1.5;color:var(--yesil);margin:0}.kunye{color:var(--soluk);margin:4px 0 16px}
.btn{display:inline-block;background:#1f5f4f;color:#fff;border-radius:14px;padding:13px 24px;font-weight:700;text-decoration:none;margin:8px 0}
.liste{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:8px}.liste li{background:var(--kart);border:1px solid var(--cizgi);border-radius:12px;padding:10px 14px}.liste .ar{font-size:20px}.liste a{color:var(--yesil);font-weight:700;text-decoration:none}.liste small{display:block;color:var(--soluk);font-size:15px;line-height:1.4}
.ikili{display:flex;flex-wrap:wrap;gap:12px;margin:14px 0;max-width:660px}
.ind2{flex:1 1 260px;display:flex;align-items:center;gap:14px;min-height:76px;padding:12px 20px;border-radius:18px;border:2px solid #1f5f4f;background:#1f5f4f;color:#fff;font:inherit;text-align:left;cursor:pointer;box-shadow:0 12px 24px -14px rgba(31,95,79,.9)}
.ind2:hover{filter:brightness(1.1)}.ind2 svg{flex:0 0 36px;width:36px;height:36px}.ind2 b{display:block;font-size:20px;line-height:1.2}.ind2 small{display:block;font-size:14px;opacity:.9;line-height:1.4}
.cih-ios .iph,.cih-android .and{order:-1;flex-basis:100%;min-height:86px}.cih-ios .and,.cih-android .iph{background:transparent;color:var(--yesil);border-color:var(--yesil);box-shadow:none;min-height:60px}
footer{color:var(--soluk);border-top:1px solid var(--cizgi);margin-top:44px;padding:20px 0 44px;font-size:15px}footer a{color:inherit}`;
const IND=`<h2>Uygulamayı ücretsiz indir</h2><div class="ikili" id="ikili">
      <button type="button" class="ind2 and" data-indir="android"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6" y="2.500" width="12" height="19" rx="2.500"/><path d="M12 7v7M9 11.500l3 3 3-3M10.500 18.500h3"/></svg><span><b>Android’e indir</b><small>Ücretsiz, birkaç saniyede</small></span></button>
      <button type="button" class="ind2 iph" data-indir="ios"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6" y="2.500" width="12" height="19" rx="2.500"/><path d="M12 7v7M9 11.500l3 3 3-3M10.500 18.500h3"/></svg><span><b>iPhone’a indir</b><small>Ücretsiz, üç adımda</small></span></button>
    </div>`;
const kes=(s,n)=>s.length<=n?s:s.slice(0,n).replace(/\s+\S*$/,'')+'…';
function sayfa({yol,baslik,tanim,govde,ld,kok}){const url=SITE+'/'+yol;tanim=kes(tanim,160);
 return `<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${e(baslik)}</title><meta name="description" content="${e(tanim)}"><link rel="canonical" href="${url}">
<meta property="og:type" content="article"><meta property="og:title" content="${e(baslik)}"><meta property="og:description" content="${e(tanim)}"><meta property="og:url" content="${url}"><meta property="og:image" content="${SITE}/play/one-cikan-gorsel-1024x500.png"><meta property="og:locale" content="tr_TR">
<link rel="icon" href="${kok}icon-192.png"><link rel="apple-touch-icon" href="${kok}apple-touch-icon.png"><link rel="manifest" href="${kok}manifest.webmanifest"><meta name="theme-color" content="#1f5f4f"><script type="application/ld+json">${JSON.stringify(ld).replace(/</g,'\\u003c')}</script>
<style>${CSS}</style></head><body>
<header><div class="kap"><img src="${kok}icon-192.png" alt="" width="38" height="38"><a href="${kok}tanitim">el-Mihrâb</a><a href="${kok}dersler">Bütün dersler</a></div></header>
<main class="kap">${govde.replace(/(<a class="btn"[^]*?<\/a>)/,"$1"+IND)}${govde.includes('class="btn"')?'':IND}</main>
<footer><div class="kap"><a href="${kok}tanitim">el-Mihrâb nedir?</a> · <a href="${kok}indir">Uygulamayı indir</a> · <a href="${kok}dersler">Bütün dersler ve kitaplar</a><br>© el-Mihrâb · Hakları mahfuzdur. Okumak herkese serbesttir; izinsiz basılamaz, çoğaltılamaz, satılamaz, başka uygulamaya veya siteye konulamaz.</div></footer>
<script src="${kok}indir.js?v=2" defer></script></body></html>
`}
const YOL=[],yayinci={'@type':'Organization',name:'el-Mihrâb',url:SITE};
fs.rmSync('ders',{recursive:true,force:true});fs.mkdirSync('ders');
const yaz=(o)=>{const f=o.yol+'.html';if(fs.existsSync(f)&&o.yol.startsWith('ders/'))throw Error('aynı ad: '+f);fs.writeFileSync(f,sayfa(o));YOL.push(o.yol)};
/* Medrese kitapları */
const RAF={};
for(const k of Object.keys(OKU)){const [ad,ar,mu,vf,il,tan]=K[k],yol='ders/'+slug(ad);
 let B;if(SERH[k])B=oku(`data/medreseler/serh/${k}.json`).map(u=>[u.t,u.gr]);else B=oku(`data/medreseler/metin/${k}.json`).map(b=>[b[0]]);
 B=B.filter(b=>b[0]);
 const med=M.filter(m=>m.s.some(s=>s[0].split(' ').includes(k))).map(m=>m.ad),kisi=mu&&!/bilinmiyor|nisbet/.test(mu);
 const govde=`<h1>${e(ad)}</h1><p class="ar buyuk" lang="ar" dir="rtl" style="text-align:left">${e(ar)}</p><p class="kunye">${e([mu,vf&&(/yy/.test(vf)?vf:'ö. '+vf),ILIM[il]].filter(Boolean).join(' · '))}</p>
<p>${e(tan)}</p><p>${k==='mihrab'?`El-Mihrâb’da ${OKU[k]} ünite hâlinde okunur: âyet, Elmalılı meali, lügat, tefsir ve belâgat; her bilginin kaynağı dipnotta.`:k==='fethbab'?`El-Mihrâb’da ${OKU[k]} ünite hâlinde Arapça metin ve şerh, tam Türkçe tercüme ve kaynaklı izahla okunur.`:k==='ukudcuman'?`El-Mihrâb’da ${OKU[k]} ünite hâlinde okunur: harekeli nazım, Süyûtî’nin kendi şerhi, tam Türkçe tercümeleri ve kaynaklı izah.`:k==='sullem'?`El-Mihrâb’da ${OKU[k]} ünite hâlinde okunur: harekeli nazım, Ahdarî’nin kendi şerhi, tam Türkçe tercümeleri ve kaynaklı izah.`:k==='sakaid'?`El-Mihrâb’da ${OKU[k]} ünite hâlinde okunur: Nesefî’nin metni ile Teftâzânî’nin şerhi iki renk, bütünüyle harekeli; tam Türkçe tercüme, adım adım kaynaklı izah; sonunda terimler sözlüğü ve fırkalar cetveli.`:k==='hikem'?`El-Mihrâb’da ${OKU[k]} ünite hâlinde okunur: harekeli Arapça metin, tam Türkçe tercüme, kaynaklı kısa şerh; mektuplar ve münâcât; sonunda konu fihristi.`:k==='siir'?`El-Mihrâb’da ${OKU[k]} ünite hâlinde okunur: bütünüyle harekeli beyitler ve Zevzenî’nin şerhi, ikisinin tam Türkçe tercümesi; her beyitte kelime mânâları, i‘râb ve belâgat izahı.`:k==='telhis'?`El-Mihrâb’da ${OKU[k]} ünite hâlinde okunur: bütünüyle harekeli metin, tam Türkçe tercüme, kaynaklı kısa izah; beyitlerin sahibi ve neye şahit olduğu, fen sonlarında şema ve terim cetveli.`:k==='varakat'?`El-Mihrâb’da ${OKU[k]} ünite hâlinde okunur: Cüveynî’nin metni ve Mahallî’nin şerhi harekeli Arapça, tam Türkçe tercüme ve kaynaklı izahla.`:k==='fevzkebir'?`El-Mihrâb’da ${OKU[k]} ünite hâlinde okunur: harekeli Arapça metin, müellifin Fethu’l-habîr’i, tam Türkçe tercüme ve kaynaklı izah.`:TEF[k]?`El-Mihrâb’da ${OKU[k]} ünite hâlinde âyet, meal, Arapça metin, tam tercüme ve izahla okunur.`:SERH[k]?`El-Mihrâb’da ${OKU[k]} ünite hâlinde Arapça metni, Türkçe tercümesi ve geniş açıklamasıyla okunur; her ünitede kelime, alıştırma ve ezber çalışması vardır.`:`El-Mihrâb’da Arapça metni ${OKU[k]} bölüm hâlinde okunur.`}</p>
<a class="btn" href="../medreseler.html#k-${k}">Kitabı aç ve oku</a>
${med.length?`<h2>Okutulduğu medreseler</h2><p>${e(med.join(', '))}</p>`:''}
<h2>${SERH[k]?'Üniteler':'Bölümler'}</h2><ul class="liste">${B.slice(0,150).map((b,i)=>`<li${arapca(b[0])&&!/[a-zçğıöşü]/i.test(b[0])?' class="ar" lang="ar" dir="rtl"':''}>${e(b[0])}${b[1]?`<small>${e(b[1])}</small>`:''}</li>`).join('')}</ul>${B.length>150?`<p>…ve ${B.length-150} bölüm daha.</p>`:''}`;
 yaz({yol,kok:'../',baslik:`${ad} (${ar}) ${k==='mihrab'?'– Türkçe tefsir':SERH[k]?'– Arapça metin, tercüme ve şerh':'– Arapça metin'} | el-Mihrâb`,tanim:`${ad}: ${tan} ${k==='mihrab'?'':k==='sullem'?'Arapça metin, nâzımın şerhi, Türkçe tercüme ve izah':k==='fevzkebir'?'Arapça metin, Türkçe tercüme ve izah':k==='sakaid'?'Harekeli metin ve şerh, Türkçe tercüme ve geniş izah':k==='hikem'?'Harekeli metin, Türkçe tercüme ve kısa şerh':k==='siir'?'Harekeli beyitler ve Zevzenî şerhi, Türkçe tercüme, i‘râb ve belâgat izahı':k==='telhis'?'Harekeli metin, Türkçe tercüme ve kısa izah':k==='varakat'?'Arapça metin ve şerh, Türkçe tercüme ve izah':SERH[k]?'Arapça metin, Türkçe tercüme, açıklama ve alıştırmalar':'Arapça metni'} el-Mihrâb Medrese bölümünde ücretsiz.`,govde,
  ld:Object.assign({'@context':'https://schema.org','@type':'Book',name:ad,alternateName:ar,about:ILIM[il],url:SITE+'/'+yol,isAccessibleForFree:true,publisher:yayinci},kisi?{author:{'@type':'Person',name:mu}}:{})});
 (RAF[il]=RAF[il]||[]).push([yol,ad,ar,k==='mihrab'?'Türkçe tefsir':SERH[k]?'Metin, tercüme ve şerh':'Arapça metin'])}
/* Dil dersleri */
const DIL=[['arapca-ders','arapca-dersleri','Arapça Dersleri','Sıfırdan C2’ye Arapça ders kitabı','arapca-unite.html','Arapça'],['arapca-kelime','arapca-kelime-ogren','Arapça Kelime Öğren','Hikâyelerle Arapça kelime hazinesi','arapca-kelime.html','Arapça'],
['farsca-ders','farsca-dersleri','Farsça Dersleri','Sıfırdan C2’ye Farsça ders kitabı','farsca-unite.html','Farsça'],['farsca-kelime','farsca-kelime-ogren','Farsça Kelime Öğren','Hikâyelerle Farsça kelime hazinesi','farsca-kelime.html','Farsça'],
['ingilizce','ingilizce-dersleri','İngilizce Dersleri','Sıfırdan C2’ye İngilizce ders kitabı','ingilizce-unite.html','İngilizce'],['ingilizce-kelime','ingilizce-4000-kelime','İngilizce 4000 Kelime','Hikâyelerle İngilizce kelime çalışması','ingilizce-kelime.html','İngilizce'],
['osmanlica-ders','osmanlica-dersleri','Osmanlıca Dersleri','Harflerden rik‘aya Osmanlıca ders kitabı','osmanlica-unite.html','Osmanlıca']],DL=[];
for(const [d,s,ad,alt,uy,dil] of DIL){const h=oku(`data/${d}/harita.json`),U=h.uniteler.filter(u=>u.hazir!==false),SV=h.seviyeler||[...new Set(U.map(u=>u.seviye))].map(id=>({id})),yol='ders/'+s;
 const govde=`<h1>${e(ad)}</h1><p class="kunye">${e(alt)} · ${U.length} ünite · ücretsiz</p><p>El-Mihrâb’ın ${e(dil)} bölümünde ${U.length} ünite sırayla açılır. Seviyeni seç, istediğin üniteden başla.</p><a class="btn" href="../${uy}">Derse başla</a>
${SV.map(v=>{const L=U.filter(u=>u.seviye===v.id);return L.length?`<h2>${e(v.id)}${v.ad?' · '+e(v.ad):''}</h2>${v.aciklama?`<p>${e(v.aciklama)}</p>`:''}<ul class="liste">${L.map(u=>`<li>${u.no}. ${e(u.tr||u.ad)}<small>${e(u.konu||u.alan||'')}</small></li>`).join('')}</ul>`:''}).join('')}`;
 yaz({yol,kok:'../',baslik:`${ad}: ${alt} (${U.length} ünite) | el-Mihrâb`,tanim:`${alt}: ${U.length} ünite, Türkçe açıklamalı ve ücretsiz. ${SV.map(v=>v.ad||v.id).slice(0,5).join(', ')}.`,govde,
  ld:{'@context':'https://schema.org','@type':'Course',name:ad,description:`${alt}, ${U.length} ünite.`,url:SITE+'/'+yol,inLanguage:'tr',isAccessibleForFree:true,provider:yayinci}});
 DL.push([yol,ad,'',`${alt} · ${U.length} ünite`])}
/* Hepsinin listesi */
const li=([y,a,r,t])=>`<li><a href="${y}">${e(a)}</a>${r?` <span class="ar" lang="ar">${e(r)}</span>`:''}<small>${e(t)}</small></li>`,n=Object.keys(OKU).length;
const BOL=[['medrese.html','Medrese'],['medreseler.html','Dünya Medreseleri'],['diraset.html','Dirâset'],['hadis.html','Hadis Dirâsesi'],['fikih.html','Fıkıh Dirâsesi'],['siyer.html','Siyer Dirâsesi'],['ahlak.html','Ahlak Dirâsesi'],['akaid.html','Akaid Dirâsesi'],['safvet.html','Safvetü’t-Tefâsîr'],['ihtisas.html','İhtisas'],['kadem.html','Kadem: Diyanet sınavları'],['sesli.html','Sesli Kitaplık'],['sozluk.html','Sözlük'],['vaaz.html','Vaazlar'],['ales.html','ALES Sözel'],['farsca-yds.html','Farsça YDS'],['ingilizce-yds.html','İngilizce YDS']];
yaz({yol:'dersler',kok:'',baslik:'Medrese kitapları, Arapça, Farsça, İngilizce ve Osmanlıca dersleri | el-Mihrâb',tanim:`${n} medrese kitabı ile Arapça, Farsça, İngilizce ve Osmanlıca dersleri: sarf, nahiv, fıkıh, akaid, hadis ve belâgat. Hepsi ücretsiz.`,
 govde:`<h1>Medrese kitapları ve dil dersleri</h1><p class="kunye">${n} medrese kitabı, 4 dil · ücretsiz</p><h2>Dil dersleri</h2><ul class="liste">${DL.map(li).join('')}</ul>${Object.keys(ILIM).filter(i=>RAF[i]).map(i=>`<h2>${e(ILIM[i])}</h2><ul class="liste">${RAF[i].map(li).join('')}</ul>`).join('')}<h2>Uygulamanın bölümleri</h2><ul class="liste">${BOL.map(([y,a])=>`<li><a href="${y}">${e(a)}</a></li>`).join('')}</ul>`,
 ld:{'@context':'https://schema.org','@type':'CollectionPage',name:'Medrese kitapları ve dil dersleri',url:SITE+'/dersler',publisher:yayinci}});
/* Site haritası: tanıtım sayfaları + kendi adresi (canonical) olan bölümler */
const G=fs.readdirSync('.').filter(f=>f.endsWith('.html')&&f!=='dersler.html').filter(f=>{const s=fs.readFileSync(f,'utf8');return s.includes('rel="canonical"')&&!/name="robots" content="noindex/.test(s)}).map(f=>f.slice(0,-5));
const hep=['tanitim','dersler',...G.filter(x=>x!=='tanitim'),...YOL.filter(y=>y!=='dersler')];
fs.writeFileSync('sitemap.xml',`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${hep.map(y=>`<url><loc>${SITE}/${y}</loc></url>`).join('\n')}\n</urlset>\n`);
fs.writeFileSync('robots.txt',`User-agent: *\nDisallow: /api/\nDisallow: /yonetim\n\nSitemap: ${SITE}/sitemap.xml\n`);
console.log(YOL.length,'sayfa,',hep.length,'adres');
