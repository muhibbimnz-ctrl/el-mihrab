/* el-Mihrâb · Yarışma (tüm zamanlar sıralaması)
   - Puan telefondaki ilerlemeden hesaplanır, hiç sıfırlanmaz:
       dil ünitesi (Arapça, Farsça, İngilizce, Osmanlıca) 20 · Kadem konu testi 5 · Kadem/YDS denemesi 15 · çalışma günü 5
   - Hile sınırı: aynı gün en çok 10 ünite sayılır; çalışma günü, bir çalışma sayfasında 2 dakika kalınca sayılır.
   - Katılım isteğe bağlıdır: takma ad ("yarisma.ad") seçen ve Google ile giriş yapmış kullanıcının puanı
     Firestore "siralama/{uid}" belgesine yazılır (firestore.rules). Ad ve puandan başka bir şey gönderilmez.
   - Bu dosyayı içeren çalışma sayfaları: dil üniteleri, Kadem, YDS sayfaları (Arapça YDS medrese.html'de), Dirâset. yarisma.html de kullanır. */
(function(){
'use strict';
var LS;try{LS=window.localStorage;LS.getItem('x')}catch(e){return}
function J(k,d){try{var v=LS.getItem(k);return v?JSON.parse(v):d}catch(e){return d}}
function Y(k,v){try{LS.setItem(k,JSON.stringify(v))}catch(e){}}
var DILLER=[['ar','ar.ders.v1','Arapça'],['fa','fa.ders.v1','Farsça'],['ing','ing.v1','İngilizce'],['os','os.ders.v2','Osmanlıca']];
var P={unite:20,konu:5,deneme:15,gun:5},GUNLUK_UNITE=10;
function gunAd(t){var d=new Date(t);return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
function uniteSay(key){
  var S=J(key,{})||{},d=S.d||{},g={},n=0;
  Object.keys(d).forEach(function(id){var b=d[id]&&d[id]._bitti;if(!b)return;if(b<1e12){n++;return}var k=gunAd(b);g[k]=(g[k]||0)+1});
  Object.keys(g).forEach(function(k){n+=Math.min(g[k],GUNLUK_UNITE)});return n}
function hesapla(){
  var r={};DILLER.forEach(function(x){r[x[0]]=uniteSay(x[1])});
  var o=J('kadem.v1',{})||{},konu=0,den=0;
  Object.keys(o).forEach(function(k){if(/^p\./.test(k)&&o[k]!=null)konu++;else if(/^dn\./.test(k)&&Array.isArray(o[k]))den+=o[k].length});
  ['medrese.ydsSonlar','fyds.sonlar','eyds.sonlar'].forEach(function(k){var v=J(k,null);if(v&&typeof v==='object')den+=Object.keys(v).length});
  var G=J('yarisma.gunler',[]);r.gun=Array.isArray(G)?G.length:0;r.konu=konu;r.deneme=den;r.kadem=konu+den;
  r.unite=r.ar+r.fa+r.ing+r.os;r.dil=r.unite*P.unite;r.kad=konu*P.konu+den*P.deneme;
  r.puan=r.dil+r.kad+r.gun*P.gun;donem(r);return r}
/* Dönemler (Türkiye saati): hafta pazartesi başlar; ay takvim ayı. Anahtarlar firestore.rules ile aynı hesaplanır. */
function haftaNo(t){return Math.floor((t+108e5-3456e5)/6048e5)}
function ayNo(t){var d=new Date(t+108e5);return d.getUTCFullYear()*100+d.getUTCMonth()+1}
function haftaSonu(t){return (haftaNo(t)+1)*6048e5+3456e5-108e5}
function aySonu(t){var d=new Date(t+108e5);return Date.UTC(d.getUTCFullYear(),d.getUTCMonth()+1,1)-108e5}
/* Dönem puanı = şimdiki toplam − dönemin başındaki toplam (dönem başı ilk açılışta kaydedilir) */
function donem(r){var t=Date.now(),W=haftaNo(t),M=ayNo(t),D=J('yarisma.donem',null)||{},deg=false;
  if(D.W!==W){D.W=W;D.h=[r.puan,r.dil,r.kad];deg=true}
  if(D.M!==M){D.M=M;D.a=[r.puan,r.dil,r.kad];deg=true}
  if(deg)Y('yarisma.donem',D);
  function f(b,i,v){return Math.max(0,v-(b&&b[i]||0))}
  r.W=W;r.M=M;r.h={puan:f(D.h,0,r.puan),dil:f(D.h,1,r.dil),kad:f(D.h,2,r.kad)};r.a={puan:f(D.a,0,r.puan),dil:f(D.a,1,r.dil),kad:f(D.a,2,r.kad)}}
/* Pano alanları: tüm zamanlar puan/dil/kad · hafta hf<W>/hfd<W>/hfk<W> · ay ay<M>/ayd<M>/ayk<M> */
function alan(donemAd,tur,r){r=r||{W:haftaNo(Date.now()),M:ayNo(Date.now())};var e={genel:'',dil:'d',kadem:'k'}[tur];
  if(donemAd==='tum')return {genel:'puan',dil:'dil',kadem:'kad'}[tur];
  return donemAd==='hafta'?'hf'+e+r.W:'ay'+e+r.M}
var UNVAN=[[0,'Mübtedî'],[500,'Tâlib'],[2000,'Mütefennin'],[5000,'Müderris'],[12000,'Allâme']];
function unvan(p){var i=0;while(i+1<UNVAN.length&&p>=UNVAN[i+1][0])i++;return {ad:UNVAN[i][1],sonraki:UNVAN[i+1]||null,alt:UNVAN[i][0]}}
function bugunIsle(){var G=J('yarisma.gunler',[]);if(!Array.isArray(G))G=[];var b=gunAd(Date.now());if(G.indexOf(b)<0){G.push(b);Y('yarisma.gunler',G);gonder()}}

/* Çalışma günü: sayfa ekrandayken 2 dakika geçince */
if(!document.documentElement.hasAttribute('data-yarisma-sayfa')){
  var kalan=120000,son=Date.now(),zam=null;
  function bas(){if(zam||document.visibilityState!=='visible')return;son=Date.now();zam=setTimeout(function(){zam=null;kalan=0;bugunIsle()},kalan)}
  function dur(){if(!zam)return;clearTimeout(zam);zam=null;kalan=Math.max(0,kalan-(Date.now()-son))}
  document.addEventListener('visibilitychange',function(){if(kalan<=0)return;document.visibilityState==='visible'?bas():dur()});bas();
}

/* Bulut: yalnız katılan (takma adı olan) ve giriş yapmış kullanıcı */
var gidiyor=null,sonAn=0;
function gonder(zorla){
  if(gidiyor)return gidiyor;
  var ad=J('yarisma.ad','');if(!ad||!window.Hesap||!Hesap.kullanici())return Promise.resolve(false);
  var r=hesapla(),imza=ad+'|'+r.puan+'|'+r.W+'|'+r.M;
  if(!zorla&&(imza===J('yarisma.son','')||Date.now()-sonAn<60000))return Promise.resolve(false);
  gidiyor=Hesap.firebase().then(function(f){var u=f.auth.currentUser;if(!u)return false;r=hesapla();
    return f.fs.setDoc(f.fs.doc(f.db,'siralama',u.uid),kayit(ad,r,f))
      .then(function(){sonAn=Date.now();Y('yarisma.son',imza);return true})})
    .catch(function(e){console.warn('Yarışma',e);return false}).then(function(x){gidiyor=null;return x});
  return gidiyor}
function kayit(ad,r,f){var k={ad:ad,puan:r.puan,dil:r.dil,kad:r.kad,ar:r.ar,fa:r.fa,ing:r.ing,os:r.os,kadem:r.kadem,gun:r.gun,guncel:f.fs.serverTimestamp()};
  k['hf'+r.W]=r.h.puan;k['hfd'+r.W]=r.h.dil;k['hfk'+r.W]=r.h.kad;k['ay'+r.M]=r.a.puan;k['ayd'+r.M]=r.a.dil;k['ayk'+r.M]=r.a.kad;return k}
function ayril(){return Hesap.firebase().then(function(f){var u=f.auth.currentUser;if(!u)return;return f.fs.deleteDoc(f.fs.doc(f.db,'siralama',u.uid))})
  .then(function(){try{LS.removeItem('yarisma.ad');LS.removeItem('yarisma.son')}catch(e){}})}

if(window.Hesap&&Hesap.dinle)Hesap.dinle(function(u){if(u)setTimeout(function(){gonder()},4000)});
else document.addEventListener('DOMContentLoaded',function(){if(window.Hesap&&Hesap.dinle)Hesap.dinle(function(u){if(u)setTimeout(function(){gonder()},4000)})});
document.addEventListener('visibilitychange',function(){if(document.visibilityState==='hidden')gonder()});

/* Uygunsuz takma ad süzgeci */
var YASAK=['amk','orospu','yarrak','yarak','siktir','sikerim','sikik','pezevenk','kahpe','gavat','ibne','piç','pic kurusu','göt','got veren','fuck','shit','bitch','admin','yonetici','yönetici','mihrab','moderat'];
function adSorun(ad){ad=String(ad||'').trim().replace(/\s+/g,' ');
  if(ad.length<2||ad.length>20)return 'Takma ad 2 ile 20 harf arasında olmalı.';
  if(!/^[\p{L}\p{N} ._\-]+$/u.test(ad))return 'Takma adda yalnız harf, rakam, boşluk, nokta, tire ve alt çizgi olabilir.';
  var k=ad.toLocaleLowerCase('tr').replace(/[._\-\s]/g,'');
  if(YASAK.some(function(y){return k.indexOf(y.replace(/\s/g,''))>=0}))return 'Bu takma ad kullanılamaz; başka bir ad seç.';
  return ''}

window.Yarisma={alan:alan,unvan:unvan,UNVAN:UNVAN,haftaSonu:haftaSonu,aySonu:aySonu,hesapla:hesapla,gonder:gonder,ayril:ayril,adSorun:adSorun,puanlar:P,diller:DILLER};
})();
