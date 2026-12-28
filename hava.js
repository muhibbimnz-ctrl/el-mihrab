/* el-Mihrâb › Hava Durumu (hava.html)
   Tahmin: /api/hava (functions/api/hava.js → MET Norway). Yer listesi: data/hava (tools/hava/yer_uret.py).
   Kayıt (localStorage): mihrab.hava {L:[yer], s:seçili}  ·  mihrab.hava.v {yer anahtarı: {z:alındığı an, d:cevap}}
   yer: {ad, ust, lat, lon, tr:1, not?}. Buradaki seçim ezan vakti yerini değiştirmez; hiç seçim yoksa ezan vaktinin yeri açılır. */
(function(){'use strict';
var $=function(q,e){return(e||document).querySelector(q)},$$=function(q,e){return[].slice.call((e||document).querySelectorAll(q))};
var LS={al:function(k,d){try{var v=JSON.parse(localStorage.getItem(k));return v&&typeof v==='object'?v:d}catch(e){return d}},yaz:function(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
var KAT={'ç':'c','ğ':'g','ı':'i','ö':'o','ş':'s','ü':'u','â':'a','î':'i','û':'u'};
function nz(s){return String(s||'').replace(/İ/g,'i').replace(/I/g,'ı').toLowerCase().replace(/[çğıöşüâîû]/g,function(c){return KAT[c]}).replace(/[’'‘.\-]/g,' ')}
function sik(s){return nz(s).replace(/[^a-z0-9]/g,'')}
function p2(n){return String(n).padStart(2,'0')}
function iki(n){n=Math.round(n);return(n<0?'−'+(-n):n===0?'0':n)+'°'}
function on(n){return String(Math.round(n*10)/10).replace('.',',')}

/* ---------- Zaman: Türkiye'deki yerler hep Türkiye saatiyle ---------- */
var AY=['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'],GUN=['Pazar','Pazartesi','Salı','Çarşamba','Perşembe','Cuma','Cumartesi'];
function yerel(z,y){return new Date((z+(y.tr?10800:-new Date(z*1000).getTimezoneOffset()*60))*1000)}
function gunNo(z,y){return Math.floor(yerel(z,y).getTime()/864e5)}
function saat(z,y){return yerel(z,y).getUTCHours()}
function sd(z,y){var t=yerel(z,y);return p2(t.getUTCHours())+':'+p2(t.getUTCMinutes())}
/* Güneşin doğuşu ve batışı (ufuk −0,833°); kutupta null */
function gunes(z,y){var r=Math.PI/180,s=gunNo(z,y)+2440588-2451545-y.lon/360,M=(357.5291+.98560028*s)%360,C=1.9148*Math.sin(M*r)+.02*Math.sin(2*M*r)+.0003*Math.sin(3*M*r),l=(M+C+282.9372)%360,
  T=2451545+s+.0053*Math.sin(M*r)-.0069*Math.sin(2*l*r),d=Math.asin(Math.sin(l*r)*Math.sin(23.4397*r)),c=(Math.sin(-.833*r)-Math.sin(y.lat*r)*Math.sin(d))/(Math.cos(y.lat*r)*Math.cos(d));
  if(c<-1||c>1)return null;var w=Math.acos(c)/r/360,f=function(j){return Math.round((j-2440587.5)*86400)};return[f(T-w),f(T+w)]}

/* ---------- İşaretler ---------- */
function coz(k){k=k||'';var g=/_night|_polar/.test(k),b=k.replace(/_.*$/,''),s=/andthunder/.test(b),h=/^light/.test(b)?1:/^heavy/.test(b)?3:2,sg=/showers/.test(b),t=/sleet/.test(b)?'sulu':/snow/.test(b)?'kar':/rain/.test(b)?'yag':b==='fog'?'sis':b==='clearsky'?'acik':b==='fair'?'az':b==='partlycloudy'?'parca':'bulut';
  return{t:t,g:g,s:s,h:h,sg:sg}}
function sozle(k){var c=coz(k),a={acik:'Açık',az:'Az bulutlu',parca:'Parçalı bulutlu',bulut:'Çok bulutlu',sis:'Sisli'}[c.t];
  if(!a){var n={yag:'yağmur',kar:'kar',sulu:'karla karışık yağmur'}[c.t];
    a=c.sg?(c.t==='yag'?['Hafif sağanak yağmur','Sağanak yağmur','Kuvvetli sağanak yağmur'][c.h-1]:['Aralıklı hafif ','Aralıklı ','Aralıklı yoğun '][c.h-1]+n):c.t==='yag'?['Hafif yağmur','Yağmur','Kuvvetli yağmur'][c.h-1]:c.t==='kar'?['Hafif kar','Kar','Yoğun kar'][c.h-1]:['Hafif k','K','Yoğun k'][c.h-1]+'arla karışık yağmur'}
  return a+(c.s?', gök gürültülü':'')}
var BUL='M15 47a10 10 0 0 1-1-19.9A14 14 0 0 1 40.6 23 11.5 11.5 0 0 1 48 47z';
function ikon(k){var c=coz(k),v='',gun='<g class="dn">'+[0,45,90,135,180,225,270,315].map(function(a){return'<path d="M23 5.5v4.6" transform="rotate('+a+' 23 23)"/>'}).join('')+'</g>',
  gu=function(tam){return tam?'<g transform="translate(9 9)" stroke="#F6B73C" stroke-width="3" stroke-linecap="round">'+gun+'<circle cx="23" cy="23" r="10" fill="#FFC94D" stroke="none"/></g>':'<g transform="translate(17 1)" stroke="#F6B73C" stroke-width="2.6" stroke-linecap="round">'+gun+'<circle cx="23" cy="23" r="9" fill="#FFC94D" stroke="none"/></g>'},
  ay=function(tam){return'<path transform="'+(tam?'translate(8 8)':'translate(21 2) scale(.8)')+'" d="M39 29.5A17 17 0 0 1 19.5 8 17.3 17.3 0 1 0 39 29.5z" fill="#F3DC98" stroke="#D9B65C" stroke-width="1"/>'},
  bu=function(renk,kenar,t){return'<path d="'+BUL+'" fill="'+renk+'" stroke="'+kenar+'" stroke-width="1.4"'+(t?' transform="'+t+'"':'')+'/>'};
  if(c.t==='acik')v=c.g?ay(1):gu(1);
  else if(c.t==='az')v=(c.g?ay():gu())+bu('#F4F8FB','#AFC0CE','translate(3 21) scale(.72)');
  else if(c.t==='parca')v=(c.g?ay():gu())+bu('#EDF3F7','#A5B7C6','translate(1 9)');
  else if(c.t==='bulut')v=bu('#B9C8D4','#93A6B5','translate(16 1) scale(.78)')+bu('#E6EDF2','#A2B4C2','translate(0 8)');
  else if(c.t==='sis')v=bu('#DDE5EA','#A2B4C2','translate(1 -5)')+'<g stroke="#9FB0BC" stroke-width="3.2" stroke-linecap="round"><path d="M11 48h42M17 55h30"/></g>';
  else{v=(c.sg?(c.g?ay():gu()):'')+bu(c.h>2||c.s?'#AEBDCA':'#D3DDE5',c.h>2||c.s?'#8396A6':'#9DB0BF','translate(1 -4)');
    var X=c.h===1?[24,40]:c.h===2?[19,32,45]:[15,25.5,36,46.5];if(c.s)X=X.filter(function(x){return x<27||x>38});
    X.forEach(function(x,i){var y=49+(i%2)*3.5,kr=c.t==='kar'||c.t==='sulu'&&i%2;
      v+=kr?'<g class="dm" stroke="#7FB4DE" stroke-width="1.9" stroke-linecap="round"><path d="M'+x+' '+(y-1.5)+'v8M'+(x-3.5)+' '+(y+.5)+'l7 4M'+(x+3.5)+' '+(y+.5)+'l-7 4"/></g>':'<path class="dm" d="M'+(x+1.6)+' '+(y-1)+'l-2.8 7.6" stroke="#4E9BD6" stroke-width="3" stroke-linecap="round"/>'});
    if(c.s)v+='<path d="M34.5 41l-7.5 11h6l-2.6 10 9.6-13h-6.2l3.7-8z" fill="#FFC23C" stroke="#D99A1C" stroke-width=".8" stroke-linejoin="round"/>'}
  return'<svg class="w" viewBox="0 0 64 64" fill="none" aria-hidden="true">'+v+'</svg>'}
function gok(k){var c=coz(k);if(c.t==='kar')return'g-kar';if(c.t==='yag'||c.t==='sulu')return'g-yag';if(c.t==='sis')return'g-sis';if(c.t==='bulut')return c.g?'g-bgece':'g-bulut';return c.g?'g-gece':''}
/* Rüzgâr: estiği yön; halk arasındaki adı */
var YON=[['kuzeyden','Yıldız'],['kuzeydoğudan','Poyraz'],['doğudan','Gündoğusu'],['güneydoğudan','Keşişleme'],['güneyden','Kıble'],['güneybatıdan','Lodos'],['batıdan','Günbatısı'],['kuzeybatıdan','Karayel']];
function yon(a){return YON[Math.round(a/45)%8]}
function kmh(v){return Math.round(v*3.6)}
function okYon(a){return'<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M6 1v10M6 11L2.6 7M6 11l3.4-4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" transform="rotate('+Math.round(a)+' 6 6)"/></svg>'}
/* Hissedilen sıcaklık: Steadman (sıcaklık, nem, rüzgâr) */
function his(r){if(r[3]==null||r[4]==null)return null;return r[2]+.33*(r[3]/100*6.105*Math.exp(17.27*r[2]/(237.7+r[2])))-.7*r[4]-4}
function renk(t){var P=[[-15,'#5B6FC7'],[-5,'#4C8FD6'],[5,'#49B0C4'],[14,'#6DB86B'],[22,'#E5B93B'],[30,'#E8853A'],[38,'#D5452F']],i=0;while(i<P.length-1&&t>=(P[i][0]+P[i+1][0])/2)i++;return P[i][1]}

/* ---------- Kayıt ---------- */
function K(){var k=LS.al('mihrab.hava',{});if(!Array.isArray(k.L))k.L=[];k.L=k.L.filter(function(y){return y&&isFinite(y.lat)&&isFinite(y.lon)&&y.ad});if(!(k.s>=0&&k.s<k.L.length))k.s=0;return k}
function anah(y){return y.lat.toFixed(3)+','+y.lon.toFixed(3)}
function sakliYaz(y,d){var V=LS.al('mihrab.hava.v',{}),G={},L=K().L.map(anah).concat(anah(y));Object.keys(V).forEach(function(k){if(L.indexOf(k)>=0)G[k]=V[k]});G[anah(y)]={z:Math.round(Date.now()/1000),d:d};LS.yaz('mihrab.hava.v',G)}

/* ---------- Yer listesi ---------- */
var ilceP=null,tumP=null,ilP={};
function getir(u){return fetch(u).then(function(r){if(!r.ok)throw new Error(r.status);return r.json()})}
function iller(){return ilceP||(ilceP=getir('data/hava/ilce.json').catch(function(e){ilceP=null;throw e}))}
function ilYer(p){return ilP[p]||(ilP[p]=getir('data/hava/il/'+p+'.json').catch(function(e){delete ilP[p];throw e}))}
function tum(){return tumP||(tumP=Promise.all([iller(),getir('data/hava/tum.json')]).then(function(R){var A=[];
  R[0].forEach(function(il,i){il[4].forEach(function(c,j){var S=R[1][i][j],N=nz(S).split('\n'),ek=' '+nz(c[0])+' '+nz(il[1]);if(S)S.split('\n').forEach(function(s,n){A.push([N[n].split('|')[0],ek,s,i,j])})})});return{C:R[0],A:A}}).catch(function(e){tumP=null;throw e}))}
var TUR={k:'köyü',m:'mahallesi',b:'beldesi',y:''};
/* satır: "Ad|tür|enlem,boylam|bağlı olduğu köy" */
function satirYer(s,il,c){var a=s.split('|'),k=(a[2]||'').split(','),ust=(a[3]?a[3]+', ':'')+c[0]+', '+il[1];
  return{ad:a[0],tur:a[1],bag:a[3]||'',ust:ust,lat:k[1]?+k[0]:null,lon:k[1]?+k[1]:null,tr:1,ilce:c,il:il}}
function ilceYer(il,c){var m=nz(c[0])==='merkez';return{ad:m?il[1]:c[0],ust:m?'İl merkezi':il[1],lat:c[1]||il[2],lon:c[2]||il[3],tr:1}}
/* Listede konumu olmayan yer için OpenStreetMap'e bir kez sorulur; il ve ilçesi tutmayan sonuç alınmaz */
function zamanli(u,ms){var a=new AbortController(),t=setTimeout(function(){a.abort()},ms);return fetch(u,{signal:a.signal}).then(function(r){if(!r.ok)throw new Error(r.status);return r.json()}).finally(function(){clearTimeout(t)})}
function osm(y,ust){var ada=ust?y.bag:y.ad;return zamanli('https://nominatim.openstreetmap.org/search?format=json&limit=5&addressdetails=1&countrycodes=tr&accept-language=tr&q='+encodeURIComponent([ada,ust?'':y.bag,nz(y.ilce[0])==='merkez'?'':y.ilce[0],y.il[1]].filter(Boolean).join(', ')),7000).then(function(L){
  var ad=sik(ada),il=sik(y.il[1]),ic=sik(y.ilce[0]);
  return(L||[]).filter(function(x){var a=x.address||{},T=Object.keys(a).map(function(k){return sik(a[k])}),n=sik((x.display_name||'').split(',')[0]);
    return n.indexOf(ad)===0&&T.some(function(t){return t===il})&&(ic==='merkez'||T.some(function(t){return t===ic}))})[0]||null})}
function kur(y){var s={ad:y.ad+(y.tur&&TUR[y.tur]&&y.tur!=='y'?' '+TUR[y.tur].replace(/^./,function(c){return c.toLocaleUpperCase('tr')}):''),ust:y.ust,lat:y.lat,lon:y.lon,tr:1};
  if(y.lat!=null)return Promise.resolve(s);
  var ilceden=function(){var c=ilceYer(y.il,y.ilce);s.lat=c.lat;s.lon=c.lon;s.not='Bu yerin haritadaki konumu bulunamadı; '+(nz(y.ilce[0])==='merkez'?y.il[1]:y.ilce[0])+' merkezinin havası gösteriliyor.';return s};
  var koy=0;return osm(y).then(function(x){if(x||!y.bag)return x;koy=1;return osm(y,1)}).then(function(x){if(!x)return ilceden();if(koy)s.not=y.ad+' mahallesinin haritadaki konumu bulunamadı; bağlı olduğu '+y.bag+' köyünün havası gösteriliyor.';s.lat=+(+x.lat).toFixed(4);s.lon=+(+x.lon).toFixed(4);return s},ilceden)}
/* Ezan vakti yerinden ilk yer. Elle seçilen ilçede kayıtlı koordinat eski konumdan kalmış olabilir; o zaman ilçe merkezi kullanılır. */
function vakitYeri(){var l=LS.al('mihrab.loc',null);if(!l)return Promise.resolve(null);
  var tr=!l.ulke||String(l.ulke)==='2',lat=+l.lat,lon=+l.lng,var_=l.lat!=null&&isFinite(lat)&&isFinite(lon);
  if(var_&&!l.elle)return Promise.resolve({ad:l.yer||l.osmIlce||l.ilceAd||(l.name||'').split(',')[0]||'Bulunduğum yer',ust:[l.yer?(l.osmIlce||l.ilceAd):'',l.il].filter(function(x,i,A){return x&&A.indexOf(x)===i}).join(', '),lat:+lat.toFixed(4),lon:+lon.toFixed(4),tr:tr?1:0});
  if(!tr)return Promise.resolve(null);
  return iller().then(function(C){var il=C.filter(function(c){return sik(c[1])===sik(l.il||l.name)})[0];if(!il)return null;
    var c=il[4].filter(function(x){return sik(x[0])===sik(l.ilceAd)})[0];if(c)return ilceYer(il,c);return il[2]?{ad:il[1],ust:sik(l.ilceAd)===sik(il[1])?'İl merkezi':l.ilceAd||'',lat:il[2],lon:il[3],tr:1}:null})}

/* ---------- Çizim ---------- */
var Y=null,D=null,acik=null,istek=0,simdiZ=function(){return Date.now()/1000};
function yerler(){var k=K(),h='';k.L.forEach(function(y,i){h+='<button type="button" data-i="'+i+'"'+(Y&&anah(y)===anah(Y)?' class="on" aria-pressed="true"':'')+'>'+esc(y.ad)+'</button>'});
  $('#yl').innerHTML=h+'<button type="button" class="ek" data-ek>'+(k.L.length?'+ Yer ekle':'Şehir, ilçe, köy seç')+'</button>';var o=$('#yl .on');if(o)$('#yl').scrollLeft=Math.max(0,o.offsetLeft-60)}
function gunler(S){var G=[],B={};S.forEach(function(r){var g=gunNo(r[0],Y);if(!B[g])G.push(B[g]={g:g,S:[]});B[g].S.push(r)});
  G.forEach(function(x){var mn=99,mx=-99,yg=0,ol=null,rz=0;x.S.forEach(function(r){mn=Math.min(mn,r[2]);mx=Math.max(mx,r[2]);if(r[1]===6&&saat(r[0],Y)<=18){if(r[15]!=null)mn=Math.min(mn,r[15]);if(r[16]!=null)mx=Math.max(mx,r[16])}yg+=r[13]||0;if(r[14]!=null)ol=Math.max(ol||0,r[14]);rz=Math.max(rz,r[4]||0)});
    var o=x.S.slice().sort(function(a,b){return Math.abs(saat(a[0],Y)-9)-Math.abs(saat(b[0],Y)-9)})[0];x.mn=mn;x.mx=mx;x.yg=yg;x.ol=ol;x.rz=rz;x.k=(o[17]||o[12]||'').replace(/_night|_polartwilight/,'_day')});
  /* öğleden sonrası henüz tahmin edilmemiş son gün gösterilmez */
  return G.filter(function(x,i){return i===0||x.S.some(function(r){return saat(r[0],Y)>=12})})}
function yagis(r){return r[13]?on(r[13])+' mm':''}
function ozet(S){var n=S[0],c=coz(n[12]),yag=/yag|kar|sulu/,ad={yag:'yağmur',kar:'kar',sulu:'karla karışık yağmur'},i,B=S.filter(function(r){return r[1]===1}).slice(0,24),z=function(r){var g=gunNo(r[0],Y)-gunNo(n[0],Y);return(g?'yarın ':'bugün ')+'saat '+sd(r[0],Y)};
  if(B.length<6)return'';var h='';
  if(yag.test(c.t)){for(i=1;i<B.length;i++)if(!yag.test(coz(B[i][12]).t)){h='Yağış '+z(B[i])+' civarında kesiliyor.';break}if(!h)h='Yağışın önümüzdeki saatlerde sürmesi bekleniyor.'}
  else{for(i=1;i<B.length;i++){var t=coz(B[i][12]).t;if(yag.test(t)){h=z(B[i])+' civarında '+ad[t]+' bekleniyor.';h=h[0].toLocaleUpperCase('tr')+h.slice(1);break}}if(!h)h='Önümüzdeki '+B.length+' saatte yağış beklenmiyor.'}
  return h}
function saatler(S){var L=S.filter(function(r){return r[1]===1}),W=58,H=74,mn=99,mx=-99;if(L.length<2)return'';L.forEach(function(r){mn=Math.min(mn,r[2]);mx=Math.max(mx,r[2])});var f=Math.max(4,mx-mn),yy=function(t){return 26+(mx-t)/f*40},
  P=L.map(function(r,i){return[W*i+W/2,yy(r[2])]}),d='M'+P[0].join(' ');for(var i=1;i<P.length;i++){var o=(P[i-1][0]+P[i][0])/2;d+='C'+o+' '+P[i-1][1].toFixed(1)+' '+o+' '+P[i][1].toFixed(1)+' '+P[i][0]+' '+P[i][1].toFixed(1)}
  var h=L.map(function(r,i){var s=saat(r[0],Y),gb=i&&s===0,t=yerel(r[0],Y);return'<div class="st'+(i?'':' sm')+(gb?' gb':'')+'" title="'+esc(sozle(r[12]))+'"><div class="z">'+(i?(gb?GUN[t.getUTCDay()].slice(0,3)+' 00':p2(s)+':00'):'Şimdi')+'</div>'+ikon(r[12])+'<div class="eg"></div><div class="yg">'+(yagis(r)||(r[14]>=10?'%'+Math.round(r[14]):''))+'</div><div class="rz">'+(r[5]!=null?okYon(r[5]):'')+(r[4]!=null?kmh(r[4]):'–')+'</div></div>'}).join('');
  return'<h2>Saat saat</h2><div class="kt ss" tabindex="0" role="region" aria-label="Saat saat tahmin"><div class="ss-i" style="width:'+(W*L.length+12)+'px">'+h+'<svg class="ss-c" width="'+W*L.length+'" height="'+H+'"><defs><linearGradient id="sg" x1="0" x2="1">'+L.map(function(r,i){return i%3?'':'<stop offset="'+(i/(L.length-1)).toFixed(3)+'" stop-color="'+renk(r[2])+'"/>'}).join('')+'</linearGradient></defs><path d="'+d+'" fill="none" stroke="url(#sg)" stroke-width="3" stroke-linecap="round"/>'+L.map(function(r,i){return'<text x="'+P[i][0]+'" y="'+(P[i][1]-9).toFixed(1)+'">'+iki(r[2])+'</text>'}).join('')+'</svg></div></div>'}
function gunListe(G){var mn=99,mx=-99,bg=gunNo(simdiZ(),Y);G.forEach(function(x){mn=Math.min(mn,x.mn);mx=Math.max(mx,x.mx)});var f=Math.max(1,mx-mn);
  return'<h2>'+G.length+' günlük tahmin</h2><div class="kt">'+G.map(function(x){var t=new Date(x.g*864e5),q=x.g-bg,ac=acik===x.g;
    return'<div class="gn'+(ac?' ac':'')+'"><button type="button" data-g="'+x.g+'" aria-expanded="'+ac+'"><span class="g"><b>'+(q===0?'Bugün':q===1?'Yarın':GUN[t.getUTCDay()])+'</b><small>'+t.getUTCDate()+' '+AY[t.getUTCMonth()]+'</small></span>'+ikon(x.k)+'<span class="y">'+(x.yg>=.1?on(x.yg>=10?Math.round(x.yg):x.yg)+' mm':'')+'</span><span class="n">'+iki(x.mn)+'</span><span class="cb"><i style="left:'+((x.mn-mn)/f*100).toFixed(1)+'%;right:'+((mx-x.mx)/f*100).toFixed(1)+'%;--c1:'+renk(x.mn)+';--c2:'+renk(x.mx)+'"></i></span><span class="x">'+iki(x.mx)+'</span><svg class="ok" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg></button>'+(ac?gunAc(x):'')+'</div>'}).join('')+'</div>'}
function gunAc(x){var g=gunes(x.g*86400+(Y.tr?-10800:new Date().getTimezoneOffset()*60)+43200,Y);
  return'<div class="gd"><p>'+esc(sozle(x.k))+' · en kuvvetli rüzgâr '+kmh(x.rz)+' km/sa'+(g?' · güneş '+sd(g[0],Y)+' – '+sd(g[1],Y):'')+'</p><table>'+x.S.map(function(r){return'<tr><td>'+sd(r[0],Y)+(r[1]===6?' – '+sd(r[0]+21600,Y):'')+'</td><td>'+ikon(r[12])+'</td><td class="s">'+iki(r[2])+'</td><td class="yy">'+yagis(r)+'</td><td>'+(r[5]!=null?yon(r[5])[1]+' ':'')+(r[4]!=null?kmh(r[4])+' km/sa':'')+'</td></tr>'}).join('')+'</table></div>'}
function ayrinti(S){var n=S[0],g=gunes(simdiZ(),Y),B=[],h24=S.filter(function(r){return r[0]<simdiZ()+82800}),yg=0,k=function(a,b,c){B.push('<div><small>'+a+'</small><b>'+b+'</b>'+(c?'<em>'+c+'</em>':'')+'</div>')};h24.forEach(function(r){yg+=r[13]||0});
  if(n[4]!=null)k('Rüzgâr',kmh(n[4])+' km/sa',(n[5]!=null?yon(n[5])[1]+' ('+yon(n[5])[0]+')':'')+(n[6]!=null?'<br>hamlesi '+kmh(n[6])+' km/sa':''));
  k('Yağış, 24 saat',yg?on(yg)+' mm':'Yok',n[14]!=null?'Şu saat ihtimali %'+Math.round(n[14]):'');
  if(n[3]!=null)k('Nem','%'+Math.round(n[3]),n[9]!=null?'Çiy noktası '+iki(n[9]):'');
  if(g)k('Güneş',sd(g[0],Y)+' – '+sd(g[1],Y),'Doğuş ve batış');
  if(n[10]!=null)k('UV (güneş ışını)',on(Math.round(n[10])),n[10]<3?'Düşük':n[10]<6?'Orta':n[10]<8?'Yüksek':'Çok yüksek');
  if(n[8]!=null)k('Basınç',Math.round(n[8])+' hPa','Deniz seviyesine göre');
  if(n[7]!=null)k('Bulut','%'+Math.round(n[7]),n[11]>5?'Sis %'+Math.round(n[11]):'');
  return'<h2>Şu anki ayrıntılar</h2><div class="ay">'+B.join('')+'</div>'}
function ciz(){yerler();var I=$('#ic');if(!Y)return;if(!D){I.innerHTML='<div class="isk"></div><div class="isk"></div>';return}
  var z=simdiZ(),S=D.d.r.filter(function(r){return r[0]+r[1]*3600>z});
  if(S.length<4){D=null;I.innerHTML='<div class="isk"></div>';return}
  var n=S[0],G=gunler(S),h=his(n),s24=S.filter(function(r){return r[0]<z+82800}),lo=99,hi=-99;s24.forEach(function(r){lo=Math.min(lo,r[2],r[1]===6&&r[15]!=null?r[15]:99);hi=Math.max(hi,r[2],r[1]===6&&r[16]!=null?r[16]:-99)});
  var eski=z-D.z,sl=$('.ss'),kay=sl?sl.scrollLeft:0;
  I.innerHTML='<div class="ik"><section><div class="gk '+gok(n[12])+'"><button type="button" class="yr" data-ek aria-label="Yer değiştir"><b>'+esc(Y.ad)+'</b><small>'+esc(Y.ust||'')+(D.d.h!=null&&!Y.not?(Y.ust?' · ':'')+'rakım '+Math.round(D.d.h)+' m':'')+'</small></button><div class="or"><div class="sc">'+iki(n[2]).replace('°','<sup>°</sup>')+'</div>'+ikon(n[12])+'</div><div class="du">'+esc(sozle(n[12]))+'</div><div class="al">'+(h!=null?'<span>Hissedilen '+iki(h)+'</span>':'')+'<span>24 saatte en düşük '+iki(lo)+', en yüksek '+iki(hi)+'</span></div>'+(ozet(S)?'<div class="oz">'+esc(ozet(S))+'</div>':'')+'</div>'+
    (Y.not?'<p class="uy">'+esc(Y.not)+'</p>':'')+(eski>5400?'<p class="uy">İnternet yok ya da tahmin alınamadı. Görünen tahmin '+(eski>=86400?Math.round(eski/86400)+' gün':Math.round(eski/3600)+' saat')+' önce alındı.</p>':'')+
    saatler(S)+ayrinti(S)+'</section><section class="sg">'+gunListe(G)+
    '<p class="ky">'+(D.d.t?'Tahminin güncellendiği saat: '+sd(D.d.t,Y)+'. ':'')+'İlk günler saat saat, sonraki günler altı saatlik aralıklarla verilir. Veri: <a href="https://www.met.no/en" target="_blank" rel="noopener">MET Norway</a> (<a href="https://creativecommons.org/licenses/by/4.0/deed.tr" target="_blank" rel="noopener">CC BY 4.0</a>). Yer konumları: GeoNames ve © OpenStreetMap.</p></section></div>';
  if(kay&&$('.ss'))$('.ss').scrollLeft=kay}
function hata(){if(D)return ciz();$('#ic').innerHTML='<div class="bs">Hava durumu alınamadı. İnternet bağlantını kontrol et.<button type="button" class="dg" data-tek>Tekrar dene</button></div>'}
function yukle(zorla){if(!Y)return;var y=Y,no=++istek,V=LS.al('mihrab.hava.v',{})[anah(y)];D=V&&V.d&&Array.isArray(V.d.r)?V:null;ciz();
  if(D&&!zorla&&simdiZ()-D.z<1500)return;
  zamanli('/api/hava?lat='+y.lat.toFixed(3)+'&lon='+y.lon.toFixed(3),14000).then(function(d){if(!d||!Array.isArray(d.r)||!d.r.length)throw new Error('bos');sakliYaz(y,d);if(no!==istek)return;D={z:Math.round(simdiZ()),d:d};ciz()}).catch(function(){if(no===istek)hata()})}
function sec(y){var k=K(),i=-1;k.L.forEach(function(x,j){if(anah(x)===anah(y)&&x.ad===y.ad)i=j});if(i<0){k.L.push(y);if(k.L.length>8)k.L.shift();i=k.L.length-1}k.s=i;LS.yaz('mihrab.hava',k);Y=k.L[i];acik=null;yukle();scrollTo(0,0)}

/* ---------- Yer seçimi ---------- */
var GERI='<svg viewBox="0 0 24 24"><path d="M14.5 5.5L8 12l6.5 6.5"/></svg>',SAG='<svg viewBox="0 0 24 24"><path d="M9.5 5.5L16 12l-6.5 6.5"/></svg>',P=null;
function pencere(){if(P)return;var o=document.createElement('div');o.className='ys';o.setAttribute('role','dialog');o.setAttribute('aria-label','Yer seç');
  o.innerHTML='<div class="ys-u"><div class="ys-b"><button type="button" class="gr" aria-label="Geri" hidden>'+GERI+'</button><b></b><button type="button" class="kp">Kapat</button></div><input type="search" autocomplete="off" autocapitalize="words" spellcheck="false" enterkeyhint="search"><button type="button" class="dg gps"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="6.5"/><circle cx="12" cy="12" r="1.6" fill="currentColor"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3"/></svg><span>Bulunduğum yer</span></button></div><div class="ys-l"><div class="ys-i"></div></div>';
  document.body.appendChild(o);document.documentElement.style.overflow='hidden';P={o:o,il:null,c:null,no:0};try{history.pushState({hv:1},'')}catch(e){}
  $('.kp',o).onclick=kapat;$('.gr',o).onclick=function(){if(P.c)P.c=null;else P.il=null;$('input',o).value='';liste()};$('input',o).oninput=function(){clearTimeout(P.t);P.t=setTimeout(liste,110)};$('.gps',o).onclick=gps;$('.ys-i',o).onclick=dokun;liste()}
function kapat(){if(!P)return;P.o.remove();P=null;document.documentElement.style.overflow='';if(history.state&&history.state.hv)try{history.back()}catch(e){}}
addEventListener('popstate',function(){if(P){P.o.remove();P=null;document.documentElement.style.overflow=''}});
addEventListener('keydown',function(e){if(e.key==='Escape')kapat()});
function sat(a,b,v,ok){return'<div class="sr"><button type="button" class="a" '+v+'><span><b>'+esc(a)+'</b>'+(b?'<small>'+esc(b)+'</small>':'')+'</span>'+(ok?SAG:'')+'</button></div>'}
function adTur(y){return y.ad+(TUR[y.tur]?' '+TUR[y.tur]:'')}
function ilceAdi(il,c){return nz(c[0])==='merkez'?il[1]+' merkez':c[0]}
function bekle(){$('.ys-i',P.o).innerHTML='<div class="ys-n">Yükleniyor…</div>'}
function olmadi(){if(P)$('.ys-i',P.o).innerHTML='<div class="ys-n">Liste alınamadı. İnternet bağlantını kontrol et.</div>'}
function liste(){if(!P)return;var o=P.o,I=$('.ys-i',o),q=$('input',o).value.trim(),no=++P.no,il=P.il,c=P.c;P.S=[];
  $('.gr',o).hidden=!il;$('.ys-b b',o).textContent=c?ilceAdi(il,c):il?il[1]:'Yer seç';$('input',o).placeholder=c?'Köy ya da mahalle ara':il?il[1]+' içinde ara':'Şehir, ilçe, köy ya da mahalle ara';$('.gps',o).hidden=!!il||!!q;
  var ek=function(y){P.S.push(y);return'data-n="'+(P.S.length-1)+'"'};
  if(q)return ara(q,no,ek);
  if(c){bekle();return ilYer(il[0]).then(function(J){if(!P||no!==P.no)return;var s=J[il[4].indexOf(c)],L=s?s.split('\n').map(function(x){return satirYer(x,il,c)}):[];
    I.innerHTML='<div class="kt">'+sat(ilceAdi(il,c),'Merkez',ek(ilceYer(il,c)))+'</div><h3>'+L.length+' köy ve mahalle</h3><div class="kt">'+L.map(function(y){return sat(adTur(y),y.bag?y.bag+' içinde':'',ek(y))}).join('')+'</div>';$('.ys-l',o).scrollTop=0},olmadi)}
  bekle();iller().then(function(C){if(!P||no!==P.no)return;var h='';
    if(il)h='<div class="kt">'+il[4].map(function(x,i){return sat(ilceAdi(il,x),'','data-c="'+i+'"',1)}).join('')+'</div>';
    else{var k=K();if(k.L.length)h='<h3>Yerlerim</h3><div class="kt">'+k.L.map(function(y,i){return'<div class="sr"><button type="button" class="a" data-k="'+i+'"><span><b>'+esc(y.ad)+'</b><small>'+esc(y.ust||'')+'</small></span></button><button type="button" class="sl" data-sil="'+i+'" aria-label="'+esc(y.ad)+' yerini sil">Sil</button></div>'}).join('')+'</div>';
      h+='<h3>İller</h3><div class="kt">'+C.map(function(x,i){return[x,i]}).sort(function(a,b){return a[0][1].localeCompare(b[0][1],'tr')}).map(function(x){return sat(x[0][1],'','data-il="'+x[1]+'"',1)}).join('')+'</div>'}
    I.innerHTML=h;$('.ys-l',o).scrollTop=0},olmadi)}
/* Arama: kelimelerin hepsi "ad ilçe il" içinde bir kelime başında geçmeli; adın kendisiyle başlayanlar önce */
function ara(q,no,ek){var W=nz(q).split(/[^a-z0-9]+/).filter(Boolean),I=$('.ys-i',P.o),il=P.il,c=P.c;if(!W.length)return;
  if(!tumP)bekle();return tum().then(function(T){if(!P||no!==P.no)return;var R=[],ilk=W[0],tek=W.join(' ');
    var uy=function(m){m=' '+m;for(var i=0;i<W.length;i++)if(m.indexOf(' '+W[i])<0)return false;return true},puan=function(a,t){return a===tek?0:a===ilk?1:a.indexOf(tek)===0?2:a.indexOf(ilk)===0?3:(' '+a).indexOf(' '+ilk)>=0?4:t};
    T.C.forEach(function(x){if(il&&x!==il&&x[0]!==il[0])return;var a=nz(x[1]);if(!il&&(a.indexOf(tek)===0))R.push([-2+(a===tek?-1:0),{d:'data-il="'+T.C.indexOf(x)+'"',a:x[1],b:'İl',ok:1}]);
      if(!c)x[4].forEach(function(y){var b=nz(y[0]);if(b!=='merkez'&&uy(b+' '+a)&&(' '+b).indexOf(' '+ilk)>=0)R.push([puan(b,5)-.5,{y:ilceYer(x,y),a:y[0],b:x[1]+' ilçesi'}])})});
    var n=0;for(var i=0;i<T.A.length;i++){var A=T.A[i];if(il&&T.C[A[3]][0]!==il[0]||c&&T.C[A[3]][4][A[4]][0]!==c[0])continue;if((' '+A[0]).indexOf(' '+ilk)<0||!uy(A[0]+A[1]))continue;n++;R.push([puan(A[0],5),{s:A}])}
    R.sort(function(a,b){return a[0]-b[0]});var top=R.length;R=R.slice(0,60);
    I.innerHTML=R.length?'<div class="kt">'+R.map(function(r){var x=r[1];if(x.s){var y=satirYer(x.s[2],T.C[x.s[3]],T.C[x.s[3]][4][x.s[4]]);return sat(adTur(y),y.ust,ek(y))}return sat(x.a,x.b,x.d||ek(x.y),x.ok)}).join('')+'</div>'+(top>60?'<div class="ys-n">'+top+' sonuçtan ilk 60’ı. Yanına ilçe ya da il adını da yaz: “'+esc(q)+' '+(il?'…':'Trabzon')+'”</div>':''):'<div class="ys-n">Bu adda bir yer bulunamadı.</div>';$('.ys-l',P.o).scrollTop=0},olmadi)}
function dokun(e){var b=e.target.closest('button');if(!b)return;var d=b.dataset,k;
  if(d.sil!=null){k=K();k.L.splice(+d.sil,1);if(k.s>=+d.sil&&k.s)k.s--;LS.yaz('mihrab.hava',k);if(k.L.length){Y=k.L[k.s];yukle()}else yerler();return liste()}
  if(d.k!=null){k=K();k.s=+d.k;LS.yaz('mihrab.hava',k);Y=k.L[k.s];acik=null;kapat();return yukle()}
  if(d.il!=null)return iller().then(function(C){P.il=C[+d.il];P.c=null;$('input',P.o).value='';liste()});
  if(d.c!=null){P.c=P.il[4][+d.c];$('input',P.o).value='';return liste()}
  if(d.n!=null){var y=P.S[+d.n];if(!y.ilce){kapat();return sec(y)}if(y.lat==null)b.querySelector('span').insertAdjacentHTML('beforeend','<small>Haritadan konumu alınıyor…</small>');var p=P;kur(y).then(function(s){if(P!==p)return;kapat();sec(s)})}}
function gps(){var b=$('.gps span',P.o),p=P,geri=function(m){if(P!==p)return;b.textContent='Bulunduğum yer';$('.ys-i',p.o).insertAdjacentHTML('afterbegin','<p class="uy">'+esc(m)+'</p>')};if(!navigator.geolocation)return geri('Bu cihaz konum bilgisi vermiyor. Yerini listeden seç.');b.textContent='Konum alınıyor…';
  navigator.geolocation.getCurrentPosition(function(g){var y={ad:'Bulunduğum yer',ust:'',lat:+g.coords.latitude.toFixed(4),lon:+g.coords.longitude.toFixed(4),tr:0};
    var bit=function(){if(P!==p)return;kapat();sec(y)};
    zamanli('https://nominatim.openstreetmap.org/reverse?format=json&zoom=14&addressdetails=1&accept-language=tr&lat='+y.lat+'&lon='+y.lon,7000).then(function(j){var a=j&&j.address||{},ilce=a.county||a.town||a.district||a.city_district||'',il=a.province||a.state||a.city||'',ad=a.village||a.hamlet||a.suburb||a.neighbourhood||a.quarter||ilce||il;y.tr=a.country_code==='tr'?1:0;if(ad){y.ad=ad;y.ust=[ilce,il].filter(function(x,i,A){return x&&x!==ad&&A.indexOf(x)===i}).join(', ')}}).catch(function(){y.tr=y.lat>35.8&&y.lat<42.2&&y.lon>25.6&&y.lon<44.9&&new Date().getTimezoneOffset()===-180?1:0}).then(bit)},
    function(e){geri(e&&e.code===1?'Konum izni kapalı. İzin verebilir ya da yerini listeden seçebilirsin.':'Konum bulunamadı. Telefonda konum açık mı? Yerini listeden de seçebilirsin.')},{enableHighAccuracy:true,timeout:12000,maximumAge:300000})}

/* ---------- Başlangıç ---------- */
document.addEventListener('click',function(e){var b=e.target.closest('#m button');if(!b)return;if(b.dataset.ek!=null)return pencere();if(b.dataset.tek!=null)return yukle(1);
  if(b.dataset.i!=null){var k=K();k.s=+b.dataset.i;LS.yaz('mihrab.hava',k);Y=k.L[k.s];acik=null;return yukle()}
  if(b.dataset.g!=null){acik=acik===+b.dataset.g?null:+b.dataset.g;ciz()}});
if(window.MX&&MX.ust&&!$('#mxUst')){var u=MX.ust({});u.id='mxUst';$('#m').before(u)}
function tazele(){if(!document.hidden&&Y&&!P){if(!D||simdiZ()-D.z>1500)yukle();else ciz()}}
document.addEventListener('visibilitychange',tazele);addEventListener('online',tazele);setInterval(tazele,300000);
var k0=K();if(k0.L.length){Y=k0.L[k0.s];yukle()}
else{yerler();$('#ic').innerHTML='<div class="isk"></div>';vakitYeri().catch(function(){return null}).then(function(y){if(Y)return;if(y){Y=y;yukle()}else{$('#ic').innerHTML='<div class="bs">Havasını görmek istediğin yeri seç: şehir, ilçe, köy ya da mahalle.<button type="button" class="dg" data-ek>Yer seç</button></div>'}})}
})();
