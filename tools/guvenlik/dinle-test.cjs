/* Kur'an Dinle (dinle.html): liste, arama, kârî seçimi, çalma, kaldığın yer, listeler, cüz cüz hafız, metin, uyku, geri tuşu; ses dosyaları yerine kısa sahte ses verilir */
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const K=path.resolve(process.env.KOK||'.'),R=process.env.RESIM;let bozuk=0;const bak=(a,ok,x)=>{if(!ok)bozuk++;console.log((ok?'✓ ':'✗ ')+a+(ok?'':' → '+JSON.stringify(x)))};
const T={'.html':'text/html','.js':'text/javascript','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.png':'image/png','.webmanifest':'application/json','.woff2':'font/woff2'};
const wav=sn=>{const n=8000*sn,b=Buffer.alloc(44+n,128);b.write('RIFF',0);b.writeUInt32LE(36+n,4);b.write('WAVEfmt ',8);b.writeUInt32LE(16,16);b.writeUInt16LE(1,20);b.writeUInt16LE(1,22);b.writeUInt32LE(8000,24);b.writeUInt32LE(8000,28);b.writeUInt16LE(1,32);b.writeUInt16LE(8,34);b.write('data',36);b.writeUInt32LE(n,40);return b};
const SES=wav(60);
(async()=>{const s=http.createServer((q,r)=>{let f=path.join(K,decodeURIComponent(q.url.split('?')[0]));if(f.endsWith('/'))f+='index.html';fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0);await new Promise(r=>s.once('listening',r));
const U='http://localhost:'+s.address().port,b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
const ac=async(w,h,on)=>{const c=await b.newContext({viewport:{width:w,height:h},hasTouch:true,isMobile:w<900,deviceScaleFactor:R?2:1,serviceWorkers:'block',locale:'tr-TR'});c.sesler=[];
 await c.route(u=>u.hostname!=='localhost',r=>r.abort());await c.route(/hesap(-ayar)?\.js/,r=>r.fulfill({contentType:'text/javascript',body:''}));
 await c.route('https://archive.org/download/**',r=>{c.sesler.push(decodeURIComponent(new URL(r.request().url()).pathname));if(c.kir)return r.abort();const g=/bytes=(\d+)-(\d*)/.exec(r.request().headers().range||''),a=g?+g[1]:0,z=g&&g[2]?+g[2]:SES.length-1;r.fulfill({status:206,headers:{'content-type':'audio/wav','accept-ranges':'bytes','content-range':`bytes ${a}-${z}/${SES.length}`},body:SES.subarray(a,z+1)})});
 if(on)await c.addInitScript(on);const p=await c.newPage();p.hata=[];p.on('pageerror',e=>p.hata.push(e.message));await p.goto(U+'/dinle.html');await p.waitForSelector('.k-r');return{c,p}};
const tas=p=>p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
const kay=p=>p.evaluate(()=>JSON.parse(localStorage.getItem('mihrab.dinle')));
const res=(p,a)=>R?p.waitForTimeout(250).then(()=>p.screenshot({path:R+'/dinle-'+a+'.png'})):0;
await Promise.all([
(async()=>{const{c,p}=await ac(390,844);let o=await p.evaluate(()=>({n:document.querySelectorAll('.k-r').length,k:KARILER.length,b:KARILER.filter(k=>k.s.split(' ').length!==(k.c?30:114)||k.f&&k.f.length!==(k.c?30:114)||k.s.split(' ').some(x=>!(parseInt(x,36)>0))).map(k=>k.id),c:new Set(KARILER.map(k=>k.id)).size,m:new Set(KARILER.map(k=>k.k)).size}));
 bak('114 sûre, kârî verisi tam',o.n===114&&o.k>=70&&!o.b.length&&o.c===o.k&&o.m===o.k,o);await res(p,'1');
 await p.fill('.k-ara','yasin');bak('arama: yasin',(await p.locator('.k-r').count())===1&&/Yâsîn/.test(await p.innerText('.lst')));await p.fill('.k-ara','');
 await p.tap('[data-s=kari]');bak('kârî sayısı',(await p.locator('.k-r').count())===o.k);await res(p,'2');
 await p.fill('.k-ara','collak');await p.tap('[data-d=collak]');await p.waitForTimeout(400);bak('kısaca dinleme',c.sesler.at(-1)==='/download/fatihcollakk/001_Fatiha.mp3',c.sesler);
 await p.tap('[data-fk=collak]');await p.tap('[data-k=collak]');bak('kârî seçildi',/Fatih Çollak/.test(await p.innerText('#kim')));
 await p.tap('[data-n="2"]');await p.waitForTimeout(700);bak('Bakara çalıyor',c.sesler.at(-1)==='/download/fatihcollakk/002_Bakara.mp3'&&/Bakara/.test(await p.innerText('.o-c')),c.sesler);await res(p,'3');
 await p.tap('.o-c .y');await p.waitForSelector('.o-t');await p.tap('[data-i]');await p.waitForTimeout(500);bak('15 sn ileri',(await kay(p))!==null&&await p.evaluate(()=>+document.querySelector('.o-r').value>=15));await res(p,'4');
 await p.tap('[data-hiz]');await p.tap('.o-p [data-i="2"]');await p.waitForTimeout(200);bak('hız 1,25',/1,25/.test(await p.innerText('[data-hiz]')));
 await p.tap('[data-uyku]');await res(p,'5');await p.tap('.o-p [data-i="1"]');await p.waitForTimeout(200);bak('uyku 15 dk',/15 dk/.test(await p.innerText('[data-uyku]')));
 await p.tap('[data-metin]');await p.waitForSelector('.o-m .q');bak('metin ve meal',(await p.locator('.o-m .q').count())===287&&!/بِسْمِ/.test(await p.locator('.o-m div .q:not(.bs)').first().innerText()));await res(p,'6');
 await p.goBack();await p.waitForTimeout(200);bak('geri: metin kapanır, oynatıcı durur',!(await p.locator('.o-m').count())&&(await p.locator('.o-t').count())===1);
 await p.goBack();await p.waitForTimeout(200);bak('geri: oynatıcı küçülür',!(await p.locator('.o-t').count())&&await p.isVisible('.o-c'));
 await p.tap('.o-c .p');await p.waitForTimeout(200);const k=await kay(p);bak('yer kaydedildi',k.son.k==='collak'&&k.son.n===2&&k.son.t>=15,k.son);
 await p.reload();await p.waitForSelector('#dev:not([hidden])');await p.tap('#dev');await p.waitForTimeout(700);const t=await p.evaluate(()=>document.querySelector('.o-c .z').style.width);const k2=await kay(p);bak('kaldığın yerden devam',k2.son.n===2&&k2.son.t>=15,[k2.son,t]);
 await p.tap('.o-c .x');bak('kapatınca devam kartı',await p.isVisible('#dev')&&!(await p.locator('.o-c').count()));bak('sayfa hatası yok',!p.hata.length,p.hata);await c.close()})(),
(async()=>{const{c,p}=await ac(360,640);await p.tap('[data-s=liste]');await res(p,'7');await p.tap('[data-l="0"]');await p.waitForTimeout(500);bak('liste Secde ile başlar',/\/032\.mp3$/.test(c.sesler.at(-1)),c.sesler);
 await p.tap('.o-c .n');await p.waitForTimeout(400);bak('listede sonraki Mülk',/\/067\.mp3$/.test(c.sesler.at(-1)),c.sesler);
 await p.tap('.o-c .x');await p.tap('[data-l=h]');await p.waitForTimeout(500);await p.tap('.o-c .n');await p.waitForTimeout(400);let k=await kay(p);bak('hatim 2. sûrede',k.hat.s&&k.hat.s.n===2,k);await p.tap('.o-c .x');bak('hatme devam et',/Hatme devam et/.test(await p.innerText('#ic')));
 /* sûre bitince sıradaki */
 await p.tap('[data-l="0"]');await p.waitForTimeout(500);await p.tap('.o-c .y');await p.waitForSelector('.o-r');await p.evaluate(()=>{const r=document.querySelector('.o-r');r.value=59;r.dispatchEvent(new Event('input'));r.dispatchEvent(new Event('change'))});await p.waitForTimeout(2600);bak('bitince sıradakine geçer',/Mülk/.test(await p.innerText('.o-ad')),await p.innerText('.o-ad'));
 bak('oynatıcı 360x640 sığar',await p.evaluate(()=>{const e=document.querySelector('.o-t');return e.scrollHeight-e.clientHeight<=2}),await p.evaluate(()=>{const e=document.querySelector('.o-t');return[e.scrollHeight,e.clientHeight]}));await res(p,'8');
 await p.goBack();await p.tap('[data-s=kari]');await p.fill('.k-ara','emin ay');await p.tap('[data-k=eminay]');await p.waitForTimeout(200);bak('cüz cüz hafız: 30 cüz',(await p.locator('.k-r').count())===30,await p.locator('.k-r').count());
 await p.tap('[data-n="3"]');await p.waitForTimeout(500);bak('3. cüz çalıyor',/cuz03\.mp3$/.test(c.sesler.at(-1)),c.sesler.at(-1));bak('sağa taşma yok 360',await tas(p)<=0);bak('sayfa hatası yok (2)',!p.hata.length,p.hata);
 c.kir=1;const n=c.sesler.length;await p.tap('.o-c .n');await p.waitForTimeout(2600);bak('ses gelmezse bir kez daha dener ve söyler',c.sesler.length>=n+2&&/açılamadı/.test(await p.innerText('.o-b')),c.sesler.length-n);await c.close()})(),
(async()=>{for(const[w,h]of[[320,568],[1280,800]]){const{c,p}=await ac(w,h,()=>localStorage.setItem('mihrab.dinle','{"k":"yok","fk":5,"son":{"k":"afasy","n":999}}'));bak(w+': bozuk kayıtla açılır, taşma yok',await tas(p)<=0&&!p.hata.length,p.hata);await p.tap('[data-n="36"]');await p.waitForTimeout(400);await p.tap('.o-c .y');await p.waitForTimeout(300);await res(p,String(w));bak(w+': oynatıcıda yatay taşma yok',await p.evaluate(()=>{const e=document.querySelector('.o-t');return e.scrollWidth<=e.clientWidth}));await c.close()}})()
]);
console.log(bozuk+' bozuk');await b.close();s.close();process.exit(bozuk?1:0)})().catch(e=>{console.error(e);process.exit(1)});
