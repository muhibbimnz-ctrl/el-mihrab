/* miras.js sınaması: kitaplardaki meşhur meseleler + bütün bileşimlerde genel kurallar. node tools/guvenlik/miras-test.cjs */
const {mirasHesap}=require('../../miras.js');let hata=0,say=0;
const y=h=>{const r=mirasHesap(h);return r.pay.map(p=>p.k+':'+p.pay.p+'/'+p.pay.q).join(' ')+(r.avl?' avl'+r.mesele+'>'+r.avl:'')+(r.redd?' redd':'')+(r.ertelenen?' kalan'+r.ertelenen.p+'/'+r.ertelenen.q:'')};
const S=[
 ['Minberiyye',{olen:'e',es:1,kiz:2,baba:1,anne:1},'es:1/9 kiz:16/27 baba:4/27 anne:4/27 avl24>27'],
 ['Avl 7',{olen:'k',es:1,ozK:2},'es:3/7 ozK:4/7 avl6>7'],
 ['Avl 8 (Mübâhele)',{olen:'k',es:1,anne:1,ozK:1},'es:3/8 anne:1/4 ozK:3/8 avl6>8'],
 ['Avl 9',{olen:'k',es:1,ozK:2,ab:2},'es:1/3 ozK:4/9 ab:2/9 avl6>9'],
 ['Avl 10 (Şüreyhiyye)',{olen:'k',es:1,anne:1,ozK:2,ab:2},'es:3/10 anne:1/10 ozK:2/5 ab:1/5 avl6>10'],
 ['Avl 13',{olen:'e',es:1,ozK:2,ab:1},'es:3/13 ozK:8/13 ab:2/13 avl12>13'],
 ['Avl 15',{olen:'e',es:1,ozK:2,ab:2},'es:1/5 ozK:8/15 ab:4/15 avl12>15'],
 ['Avl 17',{olen:'e',es:1,anne:1,ozK:2,ab:2},'es:3/17 anne:2/17 ozK:8/17 ab:4/17 avl12>17'],
 ['Ömereyn koca',{olen:'k',es:1,baba:1,anne:1},'es:1/2 baba:1/3 anne:1/6'],
 ['Ömereyn karı',{olen:'e',es:1,baba:1,anne:1},'es:1/4 baba:1/2 anne:1/4'],
 ['Dede ile anne tam üçte bir',{olen:'k',es:1,dede:1,anne:1},'es:1/2 anne:1/3 dede:1/6'],
 ['Müşterek',{olen:'k',es:1,anne:1,ab:2,ozE:1},'es:1/2 anne:1/6 ab:1/3'],
 ['Oğul ve kız',{olen:'e',ogul:1,kiz:2},'ogul:1/2 kiz:1/2'],
 ['Eş, oğul, kız',{olen:'e',es:1,ogul:2,kiz:1},'es:1/8 ogul:7/10 kiz:7/40'],
 ['Kız, oğul kızı, öz kız kardeş',{olen:'e',kiz:1,ok:1,ozK:1},'kiz:1/2 ok:1/6 ozK:1/3'],
 ['İki kız, oğul oğlu ve kızı',{olen:'e',kiz:2,oo:1,ok:1},'kiz:2/3 oo:2/9 ok:1/9'],
 ['Redd: anne ve kız',{olen:'e',anne:1,kiz:1},'kiz:3/4 anne:1/4 redd'],
 ['Redd eşe olmaz',{olen:'k',es:1,kiz:1},'es:1/4 kiz:3/4 redd'],
 ['Redd: karı, nine, ana bir iki',{olen:'e',es:1,an:1,ab:2},'es:1/4 an:1/4 ab:1/2 redd'],
 ['Tek kız',{olen:'e',kiz:1},'kiz:1/1 redd'],
 ['Kız ve baba',{olen:'e',kiz:1,baba:1},'kiz:1/2 baba:1/2'],
 ['Öz kız kardeş, baba bir kız kardeş',{olen:'e',ozK:1,bbK:1,ozA:1},'ozK:1/2 bbK:1/6 ozA:1/3'],
 ['İki öz kız kardeş, baba bir erkek ve kız',{olen:'e',ozK:2,bbE:1,bbK:1},'ozK:2/3 bbE:2/9 bbK:1/9'],
 ['Kardeşler anneyi indirir, baba alır',{olen:'e',anne:1,baba:1,ozE:2},'baba:5/6 anne:1/6'],
 ['Yalnız eş',{olen:'e',es:2},'es:1/4 kalan3/4'],
 ['İki nine',{olen:'e',an:1,bn:1,ogul:1},'ogul:5/6 an:1/12 bn:1/12'],
 ['Kızla öz kız kardeş amcayı düşürür',{olen:'e',kiz:1,ozK:1,bbE:1,ozA:1},'kiz:1/2 ozK:1/2'],
];
const sr=s=>s.split(' ').sort().join(' ');
for(const [ad,h,b] of S){const v=y(h);if(sr(v)!==sr(b)){hata++;console.log('✗',ad,'\n  çıkan   ',v,'\n  beklenen',b)}else console.log('✓',ad)}
/* Bağımsız ikinci hesap: aynı kurallar, ayrı kod, ondalık sayı */
function ikinci(h){const g=k=>h[k]||0,c=g('ogul')+g('kiz')+g('oo')+g('ok'),kd=g('ozE')+g('ozK')+g('bbE')+g('bbK')+g('ab'),f={},r={};
 const e=g('es')?(h.olen==='k'?(c?.25:.5):(c?.125:.25)):0;if(e)f.es=e;
 if(g('anne'))f.anne=c||kd>1?1/6:g('baba')&&e?(1-e)/3:1/3;else{const N=[g('an')&&'an',g('bn')&&!g('baba')&&'bn'].filter(Boolean);N.forEach(k=>f[k]=1/6/N.length)}
 const cift=(k,a,b)=>f[k]=g(k)>1?b:a;
 if(!g('ogul')){if(g('kiz'))cift('kiz',.5,2/3);if(g('ok')&&!g('oo')){if(!g('kiz'))cift('ok',.5,2/3);else if(g('kiz')===1)f.ok=1/6}}
 const ata=g('baba')?'baba':g('dede')?'dede':'';if(ata&&c)f[ata]=1/6;
 if(g('ab')&&!c&&!ata)cift('ab',1/6,1/3);
 let as='';if(g('ogul'))as='ogul,kiz';else if(g('oo'))as='oo,ok';else if(ata)as=ata;else{const kz=g('kiz')+g('ok');
  if(g('ozE'))as='ozE,ozK';else if(g('ozK')&&kz)as='ozK';else{if(g('ozK'))cift('ozK',.5,2/3);
   if(g('bbE'))as='bbE,bbK';else if(g('bbK')&&kz)as='bbK';else if(g('bbK')){if(!g('ozK'))cift('bbK',.5,2/3);else if(g('ozK')===1)f.bbK=1/6}}
  if(!as)as=['ozY','bbY','ozA','bbA','ozAo','bbAo'].find(g)||''}
 const t=Object.values(f).reduce((a,b)=>a+b,0);if(t>1+1e-12){for(const k in f)r[k]=f[k]/t;return r}
 Object.assign(r,f);const kal=1-t;if(as){const L=as.split(',').filter(g),w=k=>g(k)*(L.length>1&&k===as.split(',')[0]?2:1),T=L.reduce((a,k)=>a+w(k),0);if(kal>1e-12)L.forEach(k=>r[k]=(r[k]||0)+kal*w(k)/T)}
 else{const L=Object.keys(f).filter(k=>k!=='es'),T=L.reduce((a,k)=>a+f[k],0);L.forEach(k=>r[k]+=kal*f[k]/T)}return r}
const D={olen:['e','k'],es:[0,1],ogul:[0,1],kiz:[0,1,2],oo:[0,1],ok:[0,1,2],baba:[0,1],anne:[0,1],dede:[0,1],an:[0,1],bn:[0,1],ozE:[0,1],ozK:[0,1,2],bbE:[0,1],bbK:[0,1,2],ab:[0,1,2],ozY:[0,1],ozAo:[0,1]},A=Object.keys(D);
let sd=7;const rs=n=>{sd=(sd*1103515245+12345)%2147483648;return Math.floor(sd/2147483648*n)};
for(let i=0;i<120000;i++){const h={};A.forEach(k=>h[k]=rs(10)<(k==='olen'?10:5)?D[k][rs(D[k].length)]:D[k][0]);const r=mirasHesap(h);let t=0,u=0n;r.pay.forEach(p=>{t+=Number(p.pay.p)/Number(p.pay.q);u+=p.hisse*BigInt(p.n)});if(r.ertelenen){t+=Number(r.ertelenen.p)/Number(r.ertelenen.q);u+=r.ertelenen.p*(r.toplam/r.ertelenen.q)}
 const b=ikinci(h),a={};r.pay.forEach(p=>a[p.k]=Number(p.pay.p)/Number(p.pay.q));
 const fark=[...new Set([...Object.keys(a),...Object.keys(b)])].some(k=>Math.abs((a[k]||0)-(b[k]||0))>1e-9);
 const kayip=A.filter(k=>k!=='olen'&&h[k]&&!a[k]&&!r.dusen.some(d=>d.k===k));
 say++;if((r.pay.length&&(Math.abs(t-1)>1e-9||u!==r.toplam))||fark||kayip.length){if(hata++<5)console.log('✗',JSON.stringify(h),JSON.stringify(a),JSON.stringify(b),kayip)}}
console.log(hata?hata+' hata':'Tamam: '+S.length+' meşhur mesele, '+say+' rastgele durum');process.exit(hata?1:0);
