/* el-Mihrâb · Medrese › Dünya Medreseleri
   Görünümler (#): medreseler · m-<medrese>-<sınıf> · k-<kitap>-<medrese> · o|e|s-<kitap>-<bölüm> (oku/ezberle/sına) · oku · calismam · karsilastir · kelime
   Veri: medreseler-veri.js; metinler data/medreseler/metin/<kitap>.json (bölüm: [başlık, paragraflar]; "~a~b" beyit; büyük kitaplarda [başlık, parça no]).
   Kayıt: localStorage "medreseler" — d:{kitap:1 okuyor|2 bitti} n:{kitap:{y,n}} b:{kitap:son bölüm} t:{kitap:{bölüm:1}} s:{kitap:{bölüm:%}} i:[işaret] w:[kelime] g:{gün:1} */
'use strict';
{
const $=id=>document.getElementById(id),e=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const AN='medreseler';let D={};try{D=JSON.parse(localStorage.getItem(AN))||{}}catch(x){}
for(const k of['d','n','b','t','s','g'])D[k]=D[k]||{};for(const k of['i','w'])D[k]=D[k]||[];D.pt=D.pt||25;D.m=D.m||'dogu';
const yaz=()=>{try{localStorage.setItem(AN,JSON.stringify(D))}catch(x){}};
const gun=t=>{const d=new Date(t||Date.now());return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')};
const bugun=()=>{if(!D.g[gun()]){D.g[gun()]=1;yaz()}};
const seri=()=>{let n=0,t=new Date();if(!D.g[gun(t)])t.setDate(t.getDate()-1);while(D.g[gun(t)]){n++;t.setDate(t.getDate()-1)}return n};
const ts=m=>{const t=$('ts');t.textContent=m;t.classList.add('on');clearTimeout(ts.z);ts.z=setTimeout(()=>t.classList.remove('on'),2200)};
const TUR={resmi:'Resmî müfredat',kurum:'Kurum müfredatı',sira:'Geleneksel sıra',taslak:'Taslak'},KISA={resmi:'Resmî',kurum:'Kurum',sira:'Geleneksel',taslak:'Taslak'};
const CAL=window.MEDRESE_CAL||['emsile','bina','maksud','izzi','avamil','birgivi','izhar','zuruf','kavaid','ajurrumiyye','katr','kafiye'],SIRA=Object.keys(ILIM),DERS=['kuran','amme','meal'];
M.forEach(m=>{if(m.ek){m.eki=m.s.length;m.s.push([m.ek,''])}});
/* Basamak sayısı medreseye göre değişir; ek varsa son sekme "Ek kitaplar"dır */
const yl=m=>m.s.map((x,i)=>i),sad=(m,n)=>m.eki===n-1?'Ek kitaplar':n+'. '+(m.brm||'sınıf'),yer1=(m,L)=>{const a=L.filter(n=>m.eki!==n-1);return [a.length&&a.join(', ')+'. '+(m.brm||'sınıf'),a.length<L.length&&'ek kitap'].filter(Boolean).join(', ')};
const kl=(m,i)=>m.s[i][0].split(' ').filter(Boolean),tum=m=>[...new Set(yl(m).flatMap(i=>kl(m,i)))],Mb=id=>M.find(m=>m.id===id);
const nerede={};M.forEach(m=>yl(m).forEach(i=>kl(m,i).forEach(k=>{const n=nerede[k]=nerede[k]||{};(n[m.id]=n[m.id]||[]).push(i+1)})));
const nz=s=>s.toLocaleLowerCase('tr').normalize('NFD').replace(/[\u0300-\u036f\u064b-\u0652‘’'\-]/g,'').replace(/ı/g,'i').replace(/[أإآ]/g,'ا');
const bag=k=>K[k][6]||{},okur=k=>{const g=bag(k);return OKU[k]||g.c||g.f||g.u||g.p?1:DIS[k]?2:0};
const yuzde=k=>OKU[k]?Math.round(Object.keys(D.t[k]||{}).length/OKU[k]*100):D.d[k]===2?100:0;
const use=(id,c)=>`<svg class="${c||''}" aria-hidden="true"><use href="#s-${id}"/></svg>`,kose=[1,2,3,4].map(i=>use('ko','ks ks'+i)).join(''),ayr=`<div class="ayr" aria-hidden="true">${use('ay')}</div>`;
const etiket=k=>{const g=bag(k),r=[];if(D.d[k]===2)r.push('✓ Bitti');else if(yuzde(k))r.push('%'+yuzde(k)+' okundu');else if(D.d[k]===1)r.push('Okuyorum');if(CAL.includes(g.c))r.push('Çalışma kitabı var');else if(okur(k)===1)r.push('Metni var');else if(okur(k)===2)r.push('Baskısı var');return r.join(' · ')};
const kart=(k,ek,m)=>{const b=K[k],t=etiket(k);return `<a class="kr" href="#k-${k}${m?'-'+m:''}"><b>${b[0]}</b>${b[1]!==b[0]?`<span class="ar">${b[1]}</span>`:'<span></span>'}<small>${[ek||b[2],t&&`<em>${t}</em>`].filter(Boolean).join(' · ')||ILIM[b[4]]}</small></a>`};
const ust=h=>{$('ust').innerHTML=h},ana=h=>{$('ana').innerHTML=h},q=(s,f)=>$('ana').querySelectorAll(s).forEach(f);
const kz='<svg class="kz" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="M1 99.300V37C1 24 11 18 26 13.500 37 10 45 5.500 50 .8 55 5.500 63 10 74 13.500 89 18 99 24 99 37V99.300Z" fill="#fdf7ea" stroke="#c39a4e" stroke-width="2" vector-effect="non-scaling-stroke"/><path d="M5.500 96V38C5.500 26.500 15 21 29 16.500 39 13 46 9 50 5.500 54 9 61 13 71 16.500 85 21 94.500 26.500 94.500 38V96Z" fill="none" stroke="#d0ac68" stroke-width="1.100" vector-effect="non-scaling-stroke"/></svg>';
const sonK=()=>D.son&&OKU[D.son[0]]?D.son:null,devam=()=>{const s=sonK();return s?`<a class="dv" href="#o-${s[0]}-${s[1]}">${use('i1')}<span><b>${K[s[0]][0]}</b><small>Kaldığın yer: ${s[1]+1}. bölüm</small></span><span class="et">Devam</span></a>`:''};

function medreseler(){
 ust(`<div class="ys rv"><div class="w">${use('ta','tac')}<h1>Dünya medreseleri</h1><p>Bir kapı seç, sınıfını aç, sıradaki kitabı gör.</p>${devam()}<div class="kp">${M.map(m=>{const t=tum(m),n=t.filter(k=>D.d[k]===2).length;return `<a class="kapi" href="#m-${m.id}-1">${kz}${use('yk','yk')}${use('yk','yk')}${use('tm','tm')}<span class="ar${m.ar.length>9?' uz':''}">${m.ar}</span><b>${m.ad}</b><small>${m.yer}</small><i>${n?n+' / '+t.length+' bitti':m.yil}</i></a>`}).join('')}</div></div></div>`);
 ana(`${ayr}<h2>Etiketler ne demek?</h2><dl><dt>Resmî</dt><dd>Kurumun resmî kitaplığından</dd><dt>Kurum</dt><dd>Bir medresenin yayımladığı programdan</dd><dt>Geleneksel</dt><dd>Kitapların okunma sırası; yıl yoksa basamak yazılır</dd><dt>Taslak</dt><dd>Kaynakla henüz doğrulanmadı</dd></dl>`);
}
function medrese(id,s){const m=Mb(id);if(!m)return medreseler();s=Math.min(m.s.length,Math.max(1,+s||1));const L=kl(m,s-1),g=SIRA.filter(i=>L.some(k=>K[k][4]===i)),bit=L.filter(k=>D.d[k]===2).length;
 ust(`<div class="ys cr bs">${kose}<div class="w"><img class="rh" src="img/medreseler/rahle.webp" width="364" height="336" alt=""><div class="ar">${m.ar}</div><h1>${m.ad}</h1><div class="alt">${m.yer} · ${m.mez}<br>${TUR[m.tur]} · ${m.yil}</div><p>${m.not}</p></div></div>`);
 ana(`<div class="sn" style="margin-inline:-16px"><div class="w${m.s.length>4?' cok':''}">${yl(m).map(j=>j+1).map(i=>`<a href="#m-${id}-${i}"${i===s?' class="on" aria-current="page"':''}><b>${m.eki===i-1?'+':i}</b>${m.eki===i-1?'Ek':m.sad?m.sad[i-1]:m.brm||'sınıf'}</a>`).join('')}</div></div>
 ${L.length?`<div class="il" style="margin-top:14px"><b>${sad(m,s)}</b><span>${bit} / ${L.length} kitap bitti</span><div class="cz"><i style="width:${bit/L.length*100}%"></i></div></div>`:''}
 ${m.eki===s-1?'<p class="nt">Programda geçmeyen, bu gelenekte ayrıca okunan yardımcı kitaplar.</p>':''}${g.map(i=>`<h2>${ILIM[i]}</h2><div class="kt">${L.filter(k=>K[k][4]===i).map(k=>kart(k,'',id)).join('')}</div>`).join('')}
 ${m.s[s-1][1]?(L.length?`<p class="nt"><b>Ayrıca:</b> ${m.s[s-1][1]}.</p>`:`<div class="bh">${m.s[s-1][1]}</div>`):''}${m.src?`<p class="nt">Kaynak: <a href="${m.src[1]}" target="_blank" rel="noopener">${m.src[0]}</a></p>`:''}
 <div class="dg">${s>1?`<a href="#m-${id}-${s-1}">‹ ${sad(m,s-1)}</a>`:''}${s<m.s.length?`<a class="ana" href="#m-${id}-${s+1}">${sad(m,s+1)} ›</a>`:''}</div>`);
 const on=$('ana').querySelector('.sn .on'),sr=on.parentNode;sr.scrollLeft=on.offsetLeft-(sr.clientWidth-on.offsetWidth)/2;
}
/* ——— kitap sayfası ——— */
let pdfP;const pdfler=()=>pdfP||(pdfP=fetch('data/ihtisas/kitap-pdf.json?v=6',{cache:'no-cache'}).then(r=>r.json()).then(j=>j.k).catch(x=>{pdfP=null;throw x}));
let okP;const okuyucuJs=()=>window.Kitaplik?Promise.resolve():okP||(okP=new Promise((o,n)=>{const s=document.createElement('script');s.src='kitaplik.js?v=9';s.onload=o;s.onerror=()=>{okP=null;n()};document.head.appendChild(s)}));
const APIK=/(^|\.)el-mihrab\.(com|pages\.dev)$/.test(location.hostname)?'':'https://el-mihrab.com';
async function pdfAc(k,i,indir){try{const A=await pdfler();let P=A[bag(k).p];while(P&&P.r)P=A[P.r];const c=P.c[i];await okuyucuJs();const il=/^mds:/.test(bag(k).p)?K[k][4]:bag(k).p.replace(/^kut:/,'').replace(/[:\d].*$/,'').replace('usul','fikih');
 Kitaplik[indir?'acUrl':'acCanli'](P.k==='ia'?APIK+'/api/pdf?ia='+encodeURIComponent(c[3]||P.ia)+'&f='+encodeURIComponent(c[1]):c[1],{id:'ihk-'+bag(k).p+'-'+i,ad:K[k][0]+(c[0]?' — '+c[0]:''),ilim:il,ilimAd:ILIM[K[k][4]],boyut:c[2]*1024});bugun()}catch(x){ts('Kitap açılamadı; internet bağlantını kontrol et')}}
const satir=(ik,ad,alt,et,href,ek)=>`<${href?`a href="${e(href)}"${/^http/.test(href)?' target="_blank" rel="noopener"':''}`:`button type="button" ${ek}`} class="kr is">${use(ik)}<b>${ad}</b><small>${alt}</small><span class="et">${et}</span></${href?'a':'button'}>`;
function kitap(k,mid){const b=K[k];if(!b)return okuSek();const g=bag(k),m=Mb(mid),bl=D.b[k]||0,r=[],T=TELIF.has(k);
 ust(`<div class="ys cr bs">${kose}<div class="w">${b[1]!==b[0]?`<div class="ar">${b[1]}</div>`:''}<h1>${b[0]}</h1>${b[2]?`<div class="alt">${b[2]}${b[3]?' · '+(/^\d/.test(b[3])?'ö. ':'')+b[3]:''}</div>`:''}<p>${b[5]}</p></div></div>`);
 if(OKU[k]){r.push(satir('i1','Metin',(ACIK[k]?ACIK[k]+'; ':'')+OKU[k]+' bölüm, kelimeye dokununca anlamı',D.b[k]!=null?'Devam':'Oku',`#o-${k}-${bl}`));r.push(satir('i3','Ezberle ve sına','Kelimeler gizlenir, sorular metinden çıkar','Başla',`#e-${k}-${bl}`))}
 if(g.c)r.push(satir('i1','Metin','Tercümesiyle, Medrese bölümünde','Oku','medrese.html#/kitap/'+g.c));
 if(CAL.includes(g.c)){r.push(satir('i2','Şerh','Metnin altında, paragraf paragraf','Aç','medrese.html#/'+(g.c==='emsile'?'emsile':'oku/'+g.c)));r.push(satir('i3','Çalışma kitabı','Üniteler, temrinler, program','Başla','medrese.html#/calisma/'+g.c))}
 if(g.f)r.push(satir('i1',OKU[k]?'Fıkıh kütüphanesi':'Metin','Fıkıh kütüphanesinde, Arapça','Oku','fikih.html#kt='+g.f));
 if(g.u)r.push(satir('i1',DERS.includes(k)?'Çalışma':'Metin',g.u[1],'Aç',g.u[0]));
 if(g.p)r.push(`<div id="pdf" class="kt tek"></div>`);
 (DIS[k]||[]).forEach(x=>r.push(satir('i2',x[0],x[1]+'; site dışında açılır','Aç',x[2])));
 let sr='';if(m){const z=[...new Set(yl(m).flatMap(i=>kl(m,i).filter(x=>K[x][4]===b[4])))],i=z.indexOf(k),o=z[i-1],n=z[i+1];if(o||n)sr=`<h2>${m.ad}: ${ILIM[b[4]]} sırası</h2><div class="kt">${o?kart(o,'Önceki kitap',mid):''}${n?kart(n,'Sonraki kitap',mid):''}</div>`}
 const N=D.n[k]||{},IS=D.i.filter(x=>x.k===k);
 ana(`<h2>Çalışma alanı</h2>${OKU[k]?`<div class="il" style="margin-bottom:10px"><b>İlerlemen</b><span>${Object.keys(D.t[k]||{}).length} / ${OKU[k]} bölüm</span><div class="cz"><i style="width:${yuzde(k)}%"></i></div></div>`:''}
 <div class="kt tek">${r.join('')}</div>${r.length?'':`<div class="bh">${T?'Bu kitap telifli veya ders notudur; metni konmaz, künyesi burada durur.':'Bu kitabın metni henüz bulunamadı.'} Dersini başka baskıdan takip ediyorsan durumunu ve notlarını buraya yazabilirsin.</div>`}
 <div class="dg" role="group" aria-label="Okuma durumu"><button data-d="1" aria-pressed="${D.d[k]===1}">Okuyorum</button><button data-d="2" aria-pressed="${D.d[k]===2}">Bitirdim</button></div>
 ${OKU[k]?'':`<label class="lb" for="kal">Kaldığım yer</label><input class="gr" id="kal" placeholder="Bâb, sayfa veya beyit" value="${e(N.y||'')}">`}
 <label class="lb" for="not">Notlarım</label><textarea class="gr" id="not" placeholder="Ezber, müşkil, hocaya sorulacaklar">${e(N.n||'')}</textarea>
 ${IS.length?`<h2>İşaretlediklerim</h2><div class="kt tek">${IS.map(isKart).join('')}</div>`:''}${sr}
 <h2>Okutulduğu medreseler</h2><div class="cp">${M.filter(x=>nerede[k]&&nerede[k][x.id]).map(x=>`<a href="#m-${x.id}-${nerede[k][x.id][0]}">${x.ad} · ${yer1(x,nerede[k][x.id])}</a>`).join('')}</div>${g.t?'<p class="nt">Bu kitabın künyesi teyit bekliyor.</p>':''}${ayr}`);
 q('[data-d]',x=>x.onclick=()=>{const v=+x.dataset.d;if(D.d[k]===v)delete D.d[k];else D.d[k]=v;yaz();q('[data-d]',y=>y.setAttribute('aria-pressed',D.d[k]===+y.dataset.d))});
 const nk=()=>{const y=$('kal')?$('kal').value:'',n=$('not').value;if(y||n)D.n[k]={y,n};else delete D.n[k];yaz()};$('not').oninput=nk;if($('kal'))$('kal').oninput=nk;
 if(g.p)pdfler().then(A=>{let P=A[g.p];while(P&&P.r)P=A[P.r];const y=$('pdf');if(!P||!y)return;y.innerHTML=P.c.map((c,i)=>satir('i2','PDF'+(P.c.length>1||c[0]?' · '+e(c[0]||(i+1)+'. cilt'):''),'Taranmış baskı · '+(c[2]/1024).toFixed(1).replace('.',',')+' MB · kalemle not alınır','Aç','',`data-p="${i}"`)).join('');y.querySelectorAll('[data-p]').forEach(x=>x.onclick=()=>pdfAc(k,+x.dataset.p))}).catch(()=>{});
}
const isKart=x=>`<a class="kr" href="#o-${x.k}-${x.n}"><b class="ar" lang="ar" style="font:400 20px/1.7 Amiri,serif;grid-column:1/-1;text-align:right">${e(x.x.slice(0,110))}${x.x.length>110?'…':''}</b><small>${K[x.k][0]}, ${x.n+1}. bölüm</small></a>`;
/* ——— oku sekmesi ——— */
let ilim='',ara='',dal='',hepsi=false;
function okuSek(){const S=Object.keys(K).filter(k=>nerede[k]);ust('');
 ana(`<label class="giz" for="ara">Kitap ara</label><input class="gr" id="ara" type="search" enterkeyhint="search" placeholder="Kitap veya müellif ara" value="${e(ara)}" style="margin:16px 0 10px"><label class="giz" for="dal">Medrese</label><select class="gr" id="dal"><option value="">Bütün medreseler</option>${M.map(m=>`<option value="${m.id}"${m.id===dal?' selected':''}>${m.ad} (${m.yer})</option>`).join('')}</select>
 <div class="cp ky" id="ilm" style="margin-top:12px">${[['','Bütün ilimler'],...Object.entries(ILIM)].map(x=>`<button data-i="${x[0]}">${x[1]}</button>`).join('')}</div><div class="md" style="grid-template-columns:1fr 1fr;margin-top:12px"><a href="#" data-h="0">Okunabilenler</a><a href="#" data-h="1">Hepsi</a></div><p class="nt" id="say" aria-live="polite"></p><div id="snc"></div>`);
 const ciz=()=>{const Q=nz(ara),T=S.filter(k=>(!ilim||K[k][4]===ilim)&&(!dal||nerede[k][dal])&&(!Q||nz(K[k].slice(0,3).join(' ')).includes(Q))),L=hepsi?T:T.filter(okur);
  $('say').textContent=L.length?`${L.length} kitap${hepsi?'':' okunabiliyor'}`:'Bu aramayla kitap bulunamadı.';$('snc').innerHTML=SIRA.filter(i=>L.some(k=>K[k][4]===i)).map(i=>`<h2>${ILIM[i]}</h2><div class="kt">${L.filter(k=>K[k][4]===i).map(k=>kart(k,'',dal)).join('')}</div>`).join('');
  $('ilm').querySelectorAll('button').forEach(b=>b.classList.toggle('on',b.dataset.i===ilim));q('[data-h]',b=>b.classList.toggle('on',!!+b.dataset.h===hepsi))};
 $('ara').oninput=x=>{ara=x.target.value;ciz()};$('dal').onchange=x=>{dal=x.target.value;ciz()};$('ilm').onclick=x=>{const b=x.target.closest('button');if(b){ilim=b.dataset.i;ciz()}};q('[data-h]',b=>b.onclick=x=>{x.preventDefault();hepsi=!!+b.dataset.h;ciz()});ciz()}
/* ——— okuyucu: oku · ezberle · sına ——— */
const ON={},al=u=>ON[u]||(ON[u]=fetch('data/medreseler/metin/'+u+'.json').then(r=>{if(!r.ok)throw 0;return r.json()}).catch(x=>{delete ON[u];throw x}));
const parca=async(k,n)=>{const A=await al(k),c=A[n][1];return Array.isArray(c)?c:(await al(k+'-'+c))[n]};
const KL=/[\u0621-\u064a\u064b-\u0652\u0670]+/g,sozc=x=>e(x).replace(KL,w=>w.length>1?`<u>${w}</u>`:w);
const bicim=p=>p.map((x,i)=>x[0]==='~'?`<p class="by" data-x="${i}">${x.slice(1).split('~').map(y=>`<span>${sozc(y)}</span>`).join('')}</p>`:`<p data-x="${i}">${sozc(x)}</p>`).join('');
let gizle=25;
async function okuyucu(mod,k,n){if(!OKU[k])return kitap(k);n=Math.max(0,Math.min(OKU[k]-1,+n||0));const h0=location.hash;ust('');if(!$('ana').querySelector('.ob'))ana('<p class="nt" role="status">Metin yükleniyor…</p>');
 let A,p;try{A=await al(k);p=await parca(k,n)}catch(x){if(location.hash===h0){ana('<div class="bh">Metin yüklenemedi. İnternet bağlantını kontrol et.</div><div class="dg"><button id="yn" class="ana">Tekrar dene</button></div>');$('yn').onclick=()=>okuyucu(mod,k,n)}return}
 if(location.hash!==h0)return;D.b[k]=n;D.son=[k,n];if(!D.d[k])D.d[k]=1;yaz();bugun();
 const ok=()=>(D.t[k]||{})[n];
 ana(`<div class="ob" style="margin-inline:-16px"><div class="w"><div class="md" role="tablist">${[['o','Oku'],['e','Ezberle'],['s','Sına']].map(x=>`<a role="tab" aria-selected="${x[0]===mod}" class="${x[0]===mod?'on':''}" href="#${x[0]}-${k}-${n}">${x[1]}</a>`).join('')}</div>
 <div class="st"><label class="giz" for="blm">Bölüm</label><select id="blm" class="gr ar">${A.map((d,i)=>`<option value="${i}"${i===n?' selected':''}>${(D.t[k]||{})[i]?'✓ ':''}${i+1}. ${e(d[0])}</option>`).join('')}</select><button id="kc" aria-label="Yazıyı küçült">A−</button><button id="by" aria-label="Yazıyı büyüt">A+</button></div></div></div><div id="ic"></div>
 <div class="ab"><a class="${n?'':'bos'}" href="#${mod}-${k}-${n-1}" aria-label="Önceki bölüm">‹</a><button id="bt" class="ok${ok()?' tm':''}">${ok()?'✓ Bölüm okundu':'Bu bölümü bitirdim'}</button><a class="${n<A.length-1?'':'bos'}" href="#${mod}-${k}-${n+1}" aria-label="Sonraki bölüm">›</a></div>`);
 $('blm').onchange=x=>location.hash=`${mod}-${k}-${x.target.value}`;
 const pt=f=>{D.pt=Math.max(18,Math.min(40,D.pt+f));yaz();q('.mt',m=>m.style.setProperty('--pt',D.pt+'px'))};$('kc').onclick=()=>pt(-2);$('by').onclick=()=>pt(2);
 $('bt').onclick=()=>{const t=D.t[k]=D.t[k]||{};if(t[n]){delete t[n]}else{t[n]=1;bugun();if(Object.keys(t).length===A.length){D.d[k]=2;ts('Kitabı bitirdin, mübarek olsun!')}else if(n<A.length-1){yaz();location.hash=`${mod}-${k}-${n+1}`;return}}yaz();$('bt').textContent=t[n]?'✓ Bölüm okundu':'Bu bölümü bitirdim';$('bt').classList.toggle('tm',!!t[n])};
 const metin=ek=>`<article class="mt ar" lang="ar" style="--pt:${D.pt}px"><h2>${e(A[n][0])}</h2>${bicim(p)}</article>${ek||''}`;
 if(mod==='o'){$('ic').innerHTML=metin(`<p class="nt">${ACIK[k]?ACIK[k]+'. ':''}Metin OpenITI açık arşivinden alındı; harekesizdir ve yazım hatası olabilir.</p>`);isaretle(k,n);q('.mt u',u=>u.onclick=()=>kelime(u,k,n,p))}
 else if(mod==='e'){const ciz=()=>{$('ic').innerHTML=`<div class="md d4" role="group" aria-label="Ne kadarı gizlensin">${[25,50,75,100].map(x=>`<button data-g="${x}" class="${x===gizle?'on':''}">%${x}</button>`).join('')}</div><p class="nt">Gizli kelimeyi içinden söyle, sonra dokunup kontrol et.</p>${metin()}`;let i=0;q('.mt u',u=>{let z=7;for(const c of u.textContent)z=(z*31+c.charCodeAt(0))%997;if((z+i++*37)%100<gizle)u.classList.add('gz');u.onclick=()=>u.classList.toggle('gz')});q('[data-g]',b=>b.onclick=()=>{gizle=+b.dataset.g;ciz()})};ciz()}
 else sina(k,n,p,A);
}
const isaretle=(k,n)=>q('.mt p',p=>p.classList.toggle('im',D.i.some(x=>x.k===k&&x.n===n&&x.p===+p.dataset.x)));
/* sınama: metnin kendisinden soru */
const kar=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a},yalin=w=>w.replace(/[\u064b-\u0652\u0670]/g,'');
const DUR=new Set('في من على إلى عن مع أن إن ما لا لم لن أو ثم كان هو هي هذا هذه ذلك التي الذي كل نحو مثل غير إلا وهو وهي قال بعد قبل بين فلا ولا وإن فإن وقد لأن عند'.split(' '));
async function sina(k,n,p,A){const h0=location.hash;let H=p.slice();for(let i=n+1;H.join(' ').length<900&&i<A.length&&i<n+4;i++)try{H=H.concat(await parca(k,i))}catch(x){break}if(location.hash!==h0)return;
 const S=[],by=H.filter(x=>x[0]==='~').map(x=>x.slice(1).split('~')).filter(x=>x[1]);
 if(by.length>=4)kar(p.filter(x=>x[0]==='~').map(x=>x.slice(1).split('~')).filter(x=>x[1])).slice(0,8).forEach(b=>{const y=kar([...new Set(by.map(x=>x[1]).filter(x=>x!==b[1]))]).slice(0,3);if(y.length===3)S.push({b:'Beytin devamı hangisi?',s:e(b[0]),d:b[1],o:kar([b[1],...y])})});
 const kel=[...new Set(H.join(' ').replace(/~/g,' ').match(KL)||[])].filter(w=>yalin(w).length>=4&&!DUR.has(yalin(w)));
 const yr=[];p.forEach(x=>{const T=x.replace(/^~/,'').replace(/~/g,' ').split(' ');T.forEach((w,i)=>{const c=(w.match(KL)||[])[0];if(c&&yalin(c).length>=4&&!DUR.has(yalin(c))&&T.length>3)yr.push([T,i,c])})});
 const gor=new Set;for(const [T,i,c] of kar(yr)){if(S.length>=8)break;if(gor.has(c))continue;gor.add(c);const y=kar(kel.filter(w=>w!==c&&Math.abs(w.length-c.length)<3)).slice(0,3);if(y.length<3)continue;const a=Math.max(0,i-7),z=Math.min(T.length,i+7);S.push({b:'Boşluğa hangi kelime gelir?',s:e((a?'… ':'')+T.slice(a,i).join(' ')+' ')+'<b>____</b>'+e(' '+T.slice(i+1,z).join(' ')+(z<T.length?' …':'')),d:c,o:kar([c,...y])})}
 if(S.length<3){$('ic').innerHTML='<div class="bh">Bu bölüm soru çıkarmak için çok kısa. Sonraki bölümü dene.</div>';return}
 let i=0,dg=0;const en=(D.s[k]||{})[n];
 const sor=()=>{const x=S[i];$('ic').innerHTML=`<div class="so"><p class="nt" style="margin:0">${i+1} / ${S.length} · ${x.b}</p><div class="ar" lang="ar">${x.s}</div><div class="sc">${x.o.map(o=>`<button class="ar" lang="ar">${e(o)}</button>`).join('')}</div><div class="dg" id="ile" hidden><button class="ana">${i<S.length-1?'Sonraki soru':'Sonucu gör'}</button></div></div>`;
  const B=[...$('ic').querySelectorAll('.sc button')];B.forEach((b,j)=>b.onclick=()=>{B.forEach((z,t)=>{z.disabled=true;if(x.o[t]===x.d)z.classList.add('dgr')});if(x.o[j]===x.d)dg++;else b.classList.add('yns');$('ile').hidden=false;$('ile').firstChild.focus({preventScroll:true})});
  $('ile').firstChild.onclick=()=>{if(++i<S.length)return sor();const y=Math.round(dg/S.length*100),s=D.s[k]=D.s[k]||{};s[n]=Math.max(s[n]||0,y);yaz();bugun();$('ic').innerHTML=`<div class="so"><div class="pu">%${y}</div><p style="text-align:center;margin-top:8px">${S.length} sorudan ${dg} doğru${en?`. Önceki en iyin: %${en}`:''}</p><div class="dg"><button id="tk">Yeni sorular</button><a class="ana" href="#o-${k}-${n}">Metne dön</a></div></div>`;$('tk').onclick=()=>sina(k,n,p,A)}};
 $('ic').innerHTML='';sor()}
/* kelime penceresi */
let SZ;const sozluk=()=>SZ||(SZ=fetch('data/roman/sozluk_ar.json').then(r=>r.json()).then(j=>{const h={};for(const a in j){const b=nzA(a);if(!h[b])h[b]=j[a]}return h}).catch(x=>{SZ=null;throw x}));
const nzA=w=>yalin(w).replace(/[أإآٱ]/g,'ا').replace(/ى$/,'ي');
async function anlam(w){const h=await sozluk(),n=yalin(w);if(h[nzA(n)])return[h[nzA(n)],n,1];for(const a of(window.arAday?arAday(n):[])){const z=nzA(a);if(h[z])return[h[z],a,0]}return null}
const kapa=()=>{$('pn').hidden=true;document.querySelectorAll('u.sc').forEach(x=>x.classList.remove('sc'))};
async function kelime(u,k,n,p){const w=u.textContent,x=+u.closest('p').dataset.x,P=$('pn');kapa();u.classList.add('sc');let r=null,ht='';try{r=await anlam(w)}catch(z){ht='Sözlük yüklenemedi; internet bağlantını kontrol et.'}if(!u.classList.contains('sc'))return;
 const im=()=>D.i.findIndex(z=>z.k===k&&z.n===n&&z.p===x),va=()=>D.w.some(z=>z.w===w);
 P.innerHTML=`<div class="ar" lang="ar">${e(w)}</div><div class="an">${r?e(r[0]):ht||'Kısa sözlükte bulunamadı'}</div>${r&&!r[2]?`<small>Köküne göre: <span class="ar">${e(r[1])}</span>. Bağlama göre değişebilir.</small>`:''}<div class="dg">${r?`<button id="ke">${va()?'✓ Kelimelerimde':'Kelimelerime ekle'}</button>`:''}<a href="sozluk.html?dil=ar&q=${encodeURIComponent(yalin(w))}">Sözlükte ara</a><button id="im">${im()<0?'Bu yeri işaretle':'İşareti kaldır'}</button><button id="kpt">Kapat</button></div>`;P.hidden=false;
 const s=u.getBoundingClientRect(),ph=P.offsetHeight;if(s.bottom>innerHeight-ph-20)scrollBy({top:s.bottom-(innerHeight-ph-60)});
 if($('ke'))$('ke').onclick=()=>{if(va())D.w=D.w.filter(z=>z.w!==w);else D.w.push({w,m:r[0],k,n,g:gun(),z:0});yaz();$('ke').textContent=va()?'✓ Kelimelerimde':'Kelimelerime ekle'};
 $('im').onclick=()=>{const j=im();if(j<0)D.i.push({k,n,p:x,x:p[x].replace(/~/g,' ').trim().slice(0,160)});else D.i.splice(j,1);yaz();isaretle(k,n);kapa();ts(j<0?'İşaretlendi; Çalışmam sekmesinde duruyor':'İşaret kaldırıldı')};$('kpt').onclick=kapa}
document.addEventListener('click',x=>{if(!$('pn').hidden&&!x.target.closest('#pn')&&x.target.tagName!=='U')kapa()});document.addEventListener('keydown',x=>{if(x.key==='Escape')kapa()});
/* kelime tekrarı (aralıklı: 1, 3, 7, 16, 35 gün) */
const ARALIK=[0,1,3,7,16,35],tekrar=()=>D.w.filter(z=>z.g<=gun());
function kelimeler(){ust('');const L=kar(tekrar());let i=0;const ciz=()=>{const x=L[i];if(!x){ana(`<h2>Kelimelerim</h2>${D.w.length?`<div class="bh">Bugünün tekrarı tamam.</div><div class="kt" style="margin-top:14px">${D.w.map((z,j)=>`<div class="kr"><b class="ar" lang="ar" style="font:700 22px/1.4 Amiri,serif">${e(z.w)}</b><button class="et" data-s="${j}" aria-label="${e(z.w)} kelimesini sil">Sil</button><small>${e(z.m)} · ${K[z.k][0]}</small></div>`).join('')}</div>`:'<div class="bh">Metin okurken bir kelimeye dokunup “Kelimelerime ekle” dersen burada tekrar edersin.</div><div class="dg"><a class="ana" href="#oku">Kitap seç</a></div>'}`);q('[data-s]',b=>b.onclick=()=>{D.w.splice(+b.dataset.s,1);yaz();ciz()});return}
 ana(`<h2>Kelime tekrarı</h2><p class="nt" style="margin:0">${i+1} / ${L.length}</p><div class="so" style="padding-block:34px"><div class="ar" lang="ar" style="font-size:46px;line-height:1.5">${e(x.w)}</div><p id="cv" style="text-align:center;font-weight:700;font-size:20px;visibility:hidden">${e(x.m)}</p></div><div class="dg" id="dgm"><button class="ana">Anlamını göster</button></div>`);
 $('dgm').firstChild.onclick=()=>{$('cv').style.visibility='visible';$('dgm').innerHTML='<button>Bilemedim</button><button class="ana">Bildim</button>';const s=b=>{x.z=b?Math.min(5,x.z+1):0;const t=new Date();t.setDate(t.getDate()+(b?ARALIK[x.z]:1));x.g=gun(t);yaz();bugun();i++;ciz()};$('dgm').children[0].onclick=()=>s(0);$('dgm').children[1].onclick=()=>s(1)}};ciz()}
/* ——— çalışmam ——— */
function calismam(){const m=Mb(D.m)||M[0],t=tum(m),bit=t.filter(k=>D.d[k]===2).length,tk=t.filter(k=>!DERS.includes(k)),su=tk.find(k=>D.d[k]===1)||tk.find(k=>!D.d[k]),dg=Object.keys(D.d).filter(k=>D.d[k]===1&&k!==su&&K[k]);ust('');
 ana(`<label class="lb" for="sm">Takip ettiğim medrese</label><select id="sm" class="gr">${M.map(x=>`<option value="${x.id}"${x===m?' selected':''}>${x.ad} (${x.yer})</option>`).join('')}</select>
 ${su?`<div class="ys cr sk">${kose}<p>${D.d[su]===1?'Şu an okuduğun':'Sıradaki kitap'} · ${sad(m,nerede[su][m.id][0])} · ${ILIM[K[su][4]]}</p>${use('du','du')}${K[su][1]!==K[su][0]?`<div class="ar">${K[su][1]}</div>`:''}<h2>${K[su][0]}</h2><p>${OKU[su]&&yuzde(su)?`%${yuzde(su)} okundu`:K[su][5]}</p><a class="et" href="#k-${su}-${m.id}">Çalışma alanını aç</a></div>`:'<div class="bh">Bu medresenin bütün kitaplarını bitirdin.</div>'}
 <h2>Bugün</h2><div class="oz"><div><b>${seri()}</b>günlük seri</div><a href="#kelime"><b>${tekrar().length}</b>kelime tekrarı</a><a href="#kelime"><b>${D.w.length}</b>kelimelerim</a></div>${sonK()?`<div style="margin-top:12px">${devam()}</div>`:''}
 ${ayr}<h2>${m.ad}: ${bit} / ${t.length} kitap</h2><div class="kt">${yl(m).map(j=>j+1).filter(i=>kl(m,i-1).length).map(i=>{const l=kl(m,i-1),n=l.filter(k=>D.d[k]===2).length;return `<a class="il" href="#m-${m.id}-${i}"><b>${sad(m,i)}</b><span>${n}/${l.length}</span><div class="cz"><i style="width:${n/l.length*100}%"></i></div></a>`}).join('')}</div>
 ${dg.length?`<h2>Okuduğum diğer kitaplar</h2><div class="kt">${dg.map(k=>kart(k)).join('')}</div>`:''}${D.i.length?`<h2>İşaretlediklerim</h2><div class="kt tek">${D.i.slice(-12).reverse().map(isKart).join('')}</div>`:''}`);
 $('sm').onchange=x=>{D.m=x.target.value;yaz();calismam()}}
let kA='dogu',kB='pakistan';
function karsilastir(){ust('');const op=v=>M.map(m=>`<option value="${m.id}"${m.id===v?' selected':''}>${m.ad}</option>`).join(''),or=Object.keys(nerede).map(k=>[k,Object.keys(nerede[k]).length]).filter(x=>x[1]>3).sort((a,b)=>b[1]-a[1]);
 ana(`<h2>İki medreseyi yan yana koy</h2><div class="ik"><label><small>Birinci</small><select id="sA" class="gr">${op(kA)}</select></label><label><small>İkinci</small><select id="sB" class="gr">${op(kB)}</select></label></div><div id="fk"></div>${ayr}<h2>En çok ortak okutulan kitaplar</h2><p class="nt" style="margin:0">${M.length} medreseden kaçında okutuluyor</p>${or.map(x=>`<a class="ot" href="#k-${x[0]}"><b>${K[x[0]][0]}</b><div class="cz"><i style="width:${x[1]/M.length*100}%"></i></div>${x[1]}</a>`).join('')}`);
 const ciz=()=>{const a=Mb(kA),b=Mb(kB),o=tum(a).filter(k=>nerede[k][kB]);$('fk').innerHTML=`<div class="ik" style="margin-top:12px">${[a,b].map(m=>`<div><small>İlk yıllar</small><p>${m.ilk}</p><small>İleri yıllar</small><p>${m.ileri}</p></div>`).join('')}</div>`+(kA===kB?'<p class="nt">İki farklı medrese seç.</p>':o.length?`<p class="nt" style="margin-bottom:8px">Ortak ${o.length} kitap</p><div class="kt">${o.map(k=>kart(k,`${a.ad} ${yer1(a,nerede[k][kA])}; ${b.ad} ${yer1(b,nerede[k][kB])}`)).join('')}</div>`:'<p class="nt">Bu iki listede ortak kitap yok.</p>')};
 $('sA').onchange=x=>{kA=x.target.value;ciz()};$('sB').onchange=x=>{kB=x.target.value;ciz()};ciz()}
/* ——— yönlendirme ——— */
const yer={};let son=null;
function git(){const h=location.hash.slice(1)||'medreseler',p=h.split('-');kapa();if(son!==null)yer[son]=scrollY;const mt=['o','e','s'].includes(p[0]),eski=son&&son.split('-');
 const sek=p[0]==='kelime'||p[0]==='calismam'?'calismam':p[0]==='karsilastir'?p[0]:p[0]==='oku'||mt||(p[0]==='k'&&!p[2])?'oku':'medreseler';
 document.querySelectorAll('nav a:not(#geri)').forEach(a=>a.classList.toggle('on',a.hash==='#'+sek));
 $('geri').href=mt?'#k-'+p[1]:p[0]==='k'?(p[2]&&Mb(p[2])?`#m-${p[2]}-${(nerede[p[1]]||{})[p[2]]?nerede[p[1]][p[2]][0]:1}`:'#oku'):p[0]==='m'?'#medreseler':p[0]==='kelime'?'#calismam':p[0]==='medreseler'?'medrese.html':'#medreseler';
 mt?okuyucu(p[0],p[1],p[2]):p[0]==='m'?medrese(p[1],p[2]):p[0]==='k'?kitap(p[1],p[2]):p[0]==='oku'?okuSek():p[0]==='calismam'?calismam():p[0]==='kelime'?kelimeler():p[0]==='karsilastir'?karsilastir():medreseler();
 const ayni=eski&&p[0]==='m'&&eski[0]==='m'&&eski[1]===p[1];son=h;scrollTo(0,ayni?Math.min(scrollY,$('ust').offsetHeight):mt||p[0]==='k'?0:yer[h]||0)}
addEventListener('hashchange',git);git();
}
