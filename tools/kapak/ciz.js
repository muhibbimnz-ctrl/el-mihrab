/* Kitap ciltleri: dört süsleme (a yan şeritli, b baklavalı çerçeve, c kartuşlu, d soğuk baskı) × deri renkleri → img/kapak/<süs>-<renk>.webp
   Süsler özgün çizimdir (klasik cilt üslubu). Çalıştırma: node tools/kapak/ciz.js [renk]  (playwright gerekir) */
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const O=path.join(__dirname,'../../img/kapak/');
/* deri, koyu deri, kartuş, yaldız, açık yaldız */
const R={siyah:['#25262c','#131418','#54201d','#c39a58','#ead7b4'],yesil:['#1b4a35','#0d2d1f','#74271c','#c99b49','#ecd49a'],lacivert:['#1d2f55','#0e1934','#5b1d24','#c69c54','#ead5a6'],bordo:['#561a26','#320d15','#1c1a1e','#cb9d52','#efd8a4'],kahve:['#4d2e1b','#2c190d','#173a2e','#cba05a','#efdab0'],petrol:['#17484f','#0b2a30','#5d2419','#c79d56','#ead7a9'],mor:['#3d2549','#23142c','#5c1f26','#c79c58','#ead5ac']};
const W=420,H=560;
const uc=(x,y,r,ic,s)=>`<path d="M${x} ${y-r}L${x+r*.72} ${y}L${x} ${y+r}L${x-r*.72} ${y}Z" fill="${ic}" stroke="${s}" stroke-width="1.3"/>`;
/* rûmî dal: bir karo içinde iki kıvrım ve palmet */
const rumi=(x,y,o,g)=>`<g transform="translate(${x} ${y}) scale(${o})" fill="none" stroke="${g}" stroke-width="${1.5/o}" stroke-linecap="round"><path d="M0-19c7 6 11 12 11 19S6 13 0 19c-6-6-11-12-11-19s4-13 11-19z"/><path d="M0-11c4 4 5 8 5 11S3 8 0 11C-3 8-5 3-5 0s1-7 5-11z" fill="${g}" fill-opacity=".55"/><path d="M11 0c5-9 13-11 17-6s-1 11-6 9-3-7 1-6M-11 0c-5-9-13-11-17-6s1 11 6 9 3-7-1-6M8 9c5 5 12 6 18 4M-8 9c-5 5-12 6-18 4M8-9c4-6 9-8 14-8M-8-9c-4-6-9-8-14-8"/></g>`;
/* köşe dalı */
const kose=(x,y,sx,sy,g,o=1)=>`<g transform="translate(${x} ${y}) scale(${sx*o} ${sy*o})" fill="none" stroke="${g}" stroke-width="1.5" stroke-linecap="round"><path d="M2 60C2 30 8 10 60 2"/><path d="M4 40c10 2 17-3 16-11s-10-8-11-1 7 7 8 3M40 4c2 10-3 17-11 16s-8-10-1-11 7 7 3 8"/><path d="M3 56c6-1 10-5 10-11M56 3c-1 6-5 10-11 10"/><path d="M6 6c9 1 14 6 15 15C12 20 7 15 6 6z" fill="${g}" fill-opacity=".7"/><circle cx="33" cy="33" r="2.400" fill="${g}"/><circle cx="27" cy="38" r="1.500" fill="${g}"/><circle cx="38" cy="27" r="1.500" fill="${g}"/></g>`;
/* baklava zinciri */
const zin=(x1,y1,x2,y2,ad,r,k,g,c)=>{let s='';const dx=(x2-x1)/ad,dy=(y2-y1)/ad,yt=Math.abs(dx)>Math.abs(dy);for(let i=0;i<=ad;i++){const x=x1+dx*i,y=y1+dy*i;s+=yt?`<g transform="rotate(90 ${x} ${y})">${uc(x,y,r,i%2?k:c,g)}</g>`:uc(x,y,r,i%2?k:c,g);s+=`<circle cx="${x}" cy="${y}" r="${r*.2}" fill="${i%2?c:k}"/>`;if(i<ad){const a=x+dx/2,b=y+dy/2,q=r*.72;s+=yt?`<circle cx="${a}" cy="${b-q}" r="1.700" fill="${c}"/><circle cx="${a}" cy="${b+q}" r="1.700" fill="${c}"/>`:`<circle cx="${a-q}" cy="${b}" r="1.700" fill="${c}"/><circle cx="${a+q}" cy="${b}" r="1.700" fill="${c}"/>`}}return s};
const cer=(x,y,w,h,s,k,f='none',r=0)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" stroke="${s}" stroke-width="${k}"/>`;
/* dilimli kartuş */
const kartus=(x,y,w,h,d)=>{const b=x+w,a=y+h,m=x+w/2;return`M${m} ${y}c${d*.5} ${d*.55} ${d*1.200} ${d*.6} ${d*1.900} ${d*.6}H${b-d*2}c${d*.2} ${d*.8} ${d*.8} ${d*1.200} ${d*1.300} ${d*1.300}c0 ${d*.7} ${d*.300} ${d*1.200} ${d*.700} ${d*1.500}V${a-d*3.400}c-${d*.400} ${d*.300}-${d*.700} ${d*.800}-${d*.700} ${d*1.500}c-${d*.500} ${d*.100}-${d*1.100} ${d*.500}-${d*1.300} ${d*1.300}H${m+d*1.900}c-${d*.700} 0-${d*1.400} ${d*.050}-${d*1.900} ${d*.6}c-${d*.5}-${d*.55}-${d*1.200}-${d*.6}-${d*1.900}-${d*.6}H${x+d*2}c-${d*.2}-${d*.8}-${d*.8}-${d*1.200}-${d*1.300}-${d*1.300}c0-${d*.7}-${d*.300}-${d*1.200}-${d*.700}-${d*1.500}V${y+d*3.400}c${d*.400}-${d*.300} ${d*.700}-${d*.800} ${d*.700}-${d*1.500}c${d*.500}-${d*.100} ${d*1.100}-${d*.500} ${d*1.300}-${d*1.300}H${m-d*1.900}c${d*.700} 0 ${d*1.400}-${d*.050} ${d*1.900}-${d*.6}z`};
const plaka=(x,y,w,h,k,g)=>`<path d="M${x+14} ${y}H${x+w-14}q2 12 14 14v${h-28}q-12 2-14 14H${x+14}q-2-12-14-14v-${h-28}q12-2 14-14z" fill="${k}" stroke="${g}" stroke-width="2"/>`;
/* yıldızsız geometrik ağ (altıgen örgü) */
const ag=(id,g,k)=>`<pattern id="${id}" width="22" height="38" patternUnits="userSpaceOnUse"><rect width="22" height="38" fill="${k}"/><path d="M11 0v7L0 13v12l11 6v7M11 7l11 6v12l-11 6" fill="none" stroke="${g}" stroke-width="1.500"/><circle cx="11" cy="19" r="2.600" fill="${g}"/></pattern>`;
const S={
a:([d,dk,k,g,c])=>{const zz=[];for(let i=0;i<11;i++){const x=52+i*22;zz.push(`<path d="M${x-11} 68L${x} 46L${x+11} 68" fill="none" stroke="${c}" stroke-width="1.800"/>`+uc(x,68,8,k,c)+(i<10?uc(x+11,50,6,c,g):''))}
 return cer(16,16,388,528,c,3)+cer(24,24,372,512,g,1.300)+cer(32,32,250,496,c,1.500)+cer(292,32,96,496,c,1.500)+`<g>${zz.join('')}</g>`+`<path d="M32 82H282" stroke="${c}" stroke-width="1.500"/>`+
 kose(38,88,1,1,c,.95)+kose(276,88,-1,1,c,.95)+kose(38,522,1,-1,c,.95)+kose(276,522,-1,-1,c,.95)+
 `<path d="${kartus(44,104,226,142,13)}" fill="${k}" stroke="${c}" stroke-width="4"/><path d="${kartus(52,112,210,126,12)}" fill="none" stroke="${g}" stroke-width="1"/>`+
 plaka(82,470,150,40,k,c)+
 zin(309,56,309,504,16,11,k,g,c)+zin(371,56,371,504,16,11,k,g,c)+`<rect x="326" y="78" width="28" height="404" fill="${k}" stroke="${g}" stroke-width="1.500"/>`+[...Array(11)].map((_,i)=>rumi(340,100+i*36,.46,c)).join('')+
 `<path d="M340 204L392 280L340 356L288 280Z" fill="${d}" stroke="${c}" stroke-width="3"/><path d="M340 218L382 280L340 342L298 280Z" fill="${k}" stroke="${g}" stroke-width="1.300"/>`+rumi(340,280,1.05,c)+
 [[340,176],[340,384]].map(([x,y])=>`<ellipse cx="${x}" cy="${y}" rx="17" ry="21" fill="${dk}" stroke="${c}" stroke-width="2"/>`+rumi(x,y,.5,c)).join('')},
b:([d,dk,k,g,c])=>{const kem='M96 176C100 118 150 88 210 78C270 88 320 118 324 176V400C320 446 270 474 210 484C150 474 100 446 96 400Z';
 return cer(14,14,392,532,k,5)+cer(20,20,380,520,c,1.300)+cer(28,28,364,504,g,1.500)+cer(74,74,272,412,g,1.500)+
 zin(51,51,369,51,14,13,k,g,c)+zin(51,509,369,509,14,13,k,g,c)+zin(51,51,51,509,20,13,k,g,c)+zin(369,51,369,509,20,13,k,g,c)+
 `<path d="M75 75H345V485H75Z${kem}" fill="url(#ag)" fill-rule="evenodd"/><path d="${kem}" fill="none" stroke="${c}" stroke-width="9"/><path d="${kem}" fill="none" stroke="${k}" stroke-width="6"/><path d="${kem}" fill="none" stroke="${g}" stroke-width="5" stroke-dasharray="1 10" stroke-linecap="round"/>`+
 `<g fill="none" stroke="${g}" stroke-width="1.800" stroke-linecap="round"><path d="M210 118c-6 6-6 12 0 17 6-5 6-11 0-17zM204 130c-10 8-24 6-26-2-1-6 7-8 10-3M216 130c10 8 24 6 26-2 1-6-7-8-10-3M176 136h-16M244 136h16"/></g>`+plaka(136,418,148,38,k,c)},
c:([d,dk,k,g,c])=>cer(14,14,392,532,k,6)+cer(18,18,384,524,g,1.500)+cer(26,26,368,508,g,1.300)+cer(32,32,258,496,g,1.300)+cer(298,32,90,496,g,1.300)+
 `<rect x="34" y="34" width="254" height="62" fill="${dk}"/><rect x="34" y="78" width="254" height="18" fill="url(#ag)"/>`+[0,1,2,3,4].map(i=>rumi(59+i*51,57,.86,g)).join('')+
 `<path d="M54 104H268q4 16 18 20v96q-14 4-18 20H54q-4-16-18-20v-96q14-4 18-20z" fill="${k}" stroke="${g}" stroke-width="3"/><path d="M61 111H261q5 13 17 17v88q-12 4-17 17H61q-5-13-17-17v-88q12-4 17-17z" fill="none" stroke="${c}" stroke-width="1"/>`+
 [44,278].map(x=>`<rect x="${x-9}" y="246" width="18" height="216" fill="${k}" stroke="${g}" stroke-width="1.300"/>`+[...Array(9)].map((_,i)=>uc(x,260+i*23.500,8,g,c)).join('')).join('')+
 `<rect x="34" y="466" width="254" height="60" fill="${dk}"/>`+[58,264].map(x=>rumi(x,496,.86,g)).join('')+plaka(88,474,146,44,k,g)+
 `<path d="M298 150a45 45 0 0 1 90 0V410a45 45 0 0 1-90 0Z" fill="none" stroke="${g}" stroke-width="1.500"/><path d="M308 152a35 35 0 0 1 70 0V408a35 35 0 0 1-70 0Z" fill="url(#ag)" stroke="${g}" stroke-width="2"/><ellipse cx="343" cy="280" rx="43" ry="56" fill="${k}" stroke="${g}" stroke-width="2.500"/>`+rumi(343,280,1.45,g)+`<circle cx="343" cy="74" r="30" fill="${k}" stroke="${g}" stroke-width="2"/>`+rumi(343,74,.95,g)+`<circle cx="343" cy="486" r="30" fill="${k}" stroke="${g}" stroke-width="2"/>`+rumi(343,486,.95,g),
d:([d,dk,k,g,c])=>{const em=(s)=>`<g transform="translate(1.300 1.600)" opacity=".5">${s('#fff')}</g><g opacity=".95">${s('#000')}</g>`;const kem='M70 170C74 110 140 92 210 62C280 92 346 110 350 170V392C346 452 280 470 210 500C140 470 74 452 70 392Z';
 const bz=z=>cer(26,26,368,508,z,3)+cer(36,36,348,488,z,1.500)+`<path d="${kem}" fill="none" stroke="${z}" stroke-width="2.500"/>`+[[62,78],[62,482],[358,78],[358,482],[104,58],[316,58],[104,502],[316,502],[58,122],[362,122],[58,438],[362,438],[146,56],[274,56],[146,504],[274,504]].map(([x,y])=>rumi(x,y,.62,z)).join('');
 return`<g opacity=".55">${em(bz)}</g>`+cer(17,17,386,526,g,2.200)+`<path d="${kem}" fill="none" stroke="${g}" stroke-width="1.600" transform="translate(210 281) scale(.93) translate(-210 -281)"/>`+rumi(210,118,.95,g)+`<path d="M124 398H296M124 436H296" stroke="${g}" stroke-width="2"/><path d="M124 403H296M124 431H296" stroke="${g}" stroke-width=".9"/>`}
};
(async()=>{fs.mkdirSync(O,{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:W,height:H}});let top=0;
for(const r of Object.keys(R)){if(process.argv[2]&&process.argv[2]!==r)continue;for(const s of Object.keys(S)){const C=R[r],[d,dk,k,g]=C;
 await p.setContent(`<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}"><defs>${ag('ag',g,dk)}<linearGradient id="z" x2="1" y2="1"><stop stop-color="${d}"/><stop offset="1" stop-color="${dk}"/></linearGradient>
 <filter id="deri" x="0" y="0" width="100%" height="100%"><feTurbulence type="turbulence" baseFrequency=".17 .13" numOctaves="4" seed="7" result="n"/><feDiffuseLighting in="n" surfaceScale="1.250" lighting-color="#969696" result="l"><feDistantLight azimuth="235" elevation="58"/></feDiffuseLighting></filter>
 <filter id="kab" x="-5%" y="-5%" width="110%" height="110%"><feDropShadow dx=".9" dy="1.200" stdDeviation=".6" flood-color="#000" flood-opacity=".7"/></filter>
 <linearGradient id="isik" x2="1" y2="1"><stop stop-color="#fff" stop-opacity=".1"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-opacity=".28"/></linearGradient></defs>
 <rect width="100%" height="100%" fill="url(#z)"/><g filter="url(#kab)">${S[s](C)}</g><rect width="100%" height="100%" filter="url(#deri)" style="mix-blend-mode:soft-light" opacity=".8"/><rect width="100%" height="100%" fill="url(#isik)"/></svg>`);
 const png=(await p.screenshot()).toString('base64');
 const w=await p.evaluate(async x=>{const i=new Image();i.src='data:image/png;base64,'+x;await i.decode();const c=document.createElement('canvas');c.width=i.width;c.height=i.height;c.getContext('2d').drawImage(i,0,0);return c.toDataURL('image/webp',.74).split(',')[1]},png);
 const o=Buffer.from(w,'base64');top+=o.length;fs.writeFileSync(O+s+'-'+r+'.webp',o)}}
await b.close();console.log('toplam',Math.round(top/1024)+' KB')})();
