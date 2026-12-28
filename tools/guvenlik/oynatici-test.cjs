/* Ana ekran: "Kur’an Dinle" kutusu, alt oynatıcının yalnız çalarken görünmesi, × ile kapanması; başlık ortada mı */
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const K=path.resolve(process.env.KOK||'.'),R=process.env.RESIM;let bozuk=0;const bak=(a,ok,x)=>{if(!ok)bozuk++;console.log((ok?'✓ ':'✗ ')+a+(ok?'':' → '+JSON.stringify(x)))};
const T={'.html':'text/html','.js':'text/javascript','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.png':'image/png','.webp':'image/webp','.woff2':'font/woff2'};
(async()=>{const s=http.createServer((q,r)=>{let f=path.join(K,decodeURIComponent(q.url.split('?')[0]));if(f.endsWith('/'))f+='index.html';fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0);await new Promise(r=>s.once('listening',r));
const b=await chromium.launch(),c=await b.newContext({viewport:{width:390,height:844},hasTouch:true,isMobile:true,deviceScaleFactor:R?2:1,serviceWorkers:'block',locale:'tr-TR'});
await c.route(u=>u.hostname!=='localhost',r=>r.abort());await c.route(/hesap(-ayar)?\.js/,r=>r.fulfill({contentType:'text/javascript',body:''}));
await c.addInitScript(()=>{localStorage.setItem('mihrab.tanitim','1');localStorage.setItem('mihrab.nasil.app','1');sessionStorage.setItem('mihrab.salavat','1');HTMLMediaElement.prototype.play=function(){return Promise.resolve()}});
const p=await c.newPage(),hata=[];p.on('pageerror',e=>hata.push(e.message));await p.goto('http://localhost:'+s.address().port+'/index.html');await p.waitForSelector('#hDinle.mx-tile');await p.waitForTimeout(1200);
const g=()=>p.evaluate(()=>{const f=document.querySelector('footer.player'),k=f.getBoundingClientRect(),t=[...document.querySelectorAll('.hmgrid .tile')].map(x=>x.getBoundingClientRect());return{gor:getComputedStyle(f).display!=='none',ust:k.top,kutuAlt:Math.max(...t.map(x=>x.bottom)),sayi:t.length,esit:new Set(t.map(x=>Math.round(x.width)+'x'+Math.round(x.height))).size}});
let o=await g();bak('ses çalmıyorken oynatıcı yok',!o.gor,o);bak('sekiz eşit kutu',o.sayi===8&&o.esit===1,o);
o=await p.evaluate(()=>{const a=document.querySelector('.mh-lg').getBoundingClientRect(),b=document.querySelector('.mx-ad-t b').getBoundingClientRect();return Math.abs((a.left+b.right)/2-innerWidth/2)});bak('başlık tam ortada',o<2,o);
await p.evaluate(()=>{st.s=st.s||1;st.ay=[{numberInSurah:1,number:1,n:1},{numberInSurah:2,number:2,n:2}];playAyah(1)});await p.waitForTimeout(600);o=await g();bak('çalarken oynatıcı görünür ve kutulara binmez',o.gor&&o.ust>=o.kutuAlt,o);if(R)await p.screenshot({path:R+'/oynatici.png'});
await p.tap('#aPlay');await p.waitForTimeout(200);o=await g();bak('duraklatınca oynatıcı kalır',o.gor,o);
await p.tap('#aKpt');await p.waitForTimeout(300);o=await g();bak('× ile kapanır',!o.gor,o);
await p.evaluate(()=>{playAyah(2)});await p.waitForTimeout(400);o=await g();bak('yeniden çalınca geri gelir',o.gor,o);await p.tap('#aKpt');await p.waitForTimeout(200);
await p.tap('#hDinle');await p.waitForTimeout(1200);if(R)await p.screenshot({path:R+'/dinle.png'});
o=await p.evaluate(()=>({ev:document.documentElement.classList.contains('mx-evde'),fat:/Fâtiha/.test(document.body.innerText)}));bak('Kur’an Dinle sûre listesini açar',o.fat,o);
bak('sayfa hatası yok',!hata.length,hata);console.log(bozuk+' bozuk');await b.close();s.close();process.exit(bozuk?1:0)})().catch(e=>{console.error(e);process.exit(1)});
