/* el-Mihrâb · Yarışma
   Puan telefondaki ilerlemeden hesaplanır. Panolar (alan kısaltması):
     kur  Kur'an      okunan mushaf sayfası 2 (günde en çok 40 sayfa) · tamamlanan hatim 100
     kit  Kitap       sesli kitapta biten bölüm 3 · PDF okuyucuda okunan sayfa 1 (günde en çok 60)
     dil  Diller      Arapça/Farsça/İngilizce/Osmanlıca ünitesi 20 (günde en çok 10 ünite)
     med  Medrese     "Okundu" işaretlenen bölüm 10 · çözülen alıştırma 5
     iht  İhtisas     okuma defterine yazılan sayfa 1 (günde en çok 100) · okundu işaretlenen bölüm 10
     kad  Kadem · YDS konu testi 5 · deneme (Kadem, YDS Arapça/Farsça/İngilizce) 15
     puan Genel       hepsinin toplamı + çalışma günü 5 (bir çalışma sayfasında 2 dakika ya da bir okuma)
   Hafta (pazartesi başlar, Türkiye saati) ve ay panoları: dönem başındaki toplamdan bu yana kazanılan.
   Bulut kaydı (Firestore siralama/{uid}) yalnız takma ad seçen, giriş yapmış kullanıcı içindir; firestore.rules ile aynı alanlar. */
(function(){
'use strict';
var LS;try{LS=window.localStorage;LS.getItem('x')}catch(e){return}
function J(k,d){try{var v=LS.getItem(k);return v?(function(v,d){return d&&typeof d==='object'&&(!v||typeof v!=='object')?d:v})(JSON.parse(v),d):d}catch(e){return d}}
function Y(k,v){try{LS.setItem(k,JSON.stringify(v))}catch(e){}}
function gunAd(t){var d=new Date(t+108e5);return d.toISOString().slice(0,10)}
var KAT=[['kur','Kur’an'],['kit','Kitap'],['dil','Diller'],['med','Medrese'],['iht','İhtisas'],['kad','Kadem · YDS']];
var KISA={kur:'q',kit:'t',dil:'d',med:'m',iht:'i',kad:'k'};
var DILLER=[['ar','ar.ders.v1'],['fa','fa.ders.v1'],['ing','ing.v1'],['os','os.ders.v2']];
var SINIR={kuran:40,kitap:60};

/* Sayfa sayfa okuma kaydı: aynı gün aynı sayfa bir kez, günlük sınırla */
function isle(tur,anahtar){
  var S=J('yarisma.k',{})||{},o=S[tur]||{n:0,g:'',b:[]},bg=gunAd(Date.now());
  if(o.g!==bg){o.g=bg;o.b=[]}
  anahtar=String(anahtar);
  if(o.b.indexOf(anahtar)>=0||o.b.length>=(SINIR[tur]||50))return;
  o.b.push(anahtar);o.n++;S[tur]=o;Y('yarisma.k',S);bugunIsle()}

function uniteSay(key){var S=J(key,{})||{},d=S.d||{},g={},n=0;
  Object.keys(d).forEach(function(id){var b=d[id]&&d[id]._bitti;if(!b)return;if(b<1e12){n++;return}var k=gunAd(b);g[k]=(g[k]||0)+1});
  Object.keys(g).forEach(function(k){n+=Math.min(g[k],10)});return n}
function say(o){return o&&typeof o==='object'?Object.keys(o).filter(function(k){return o[k]}).length:0}

function hesapla(){
  var r={},K=J('yarisma.k',{})||{};
  var H=J('mihrab.hatim',null)||{},hat=Array.isArray(H.biten)?H.biten.length:0,ks=(K.kuran&&K.kuran.n)||0;
  r.kuranSayfa=ks;r.hatim=hat;r.kur=ks*2+hat*100;
  var SV=J('sesli.v1',{})||{},bol=0;Object.keys(SV.k||{}).forEach(function(id){var b=SV.k[id]&&SV.k[id].b;if(Array.isArray(b))bol+=b.length});
  var ps=(K.kitap&&K.kitap.n)||0;r.sesliBolum=bol;r.pdfSayfa=ps;r.kit=bol*3+ps;
  r.unite=0;DILLER.forEach(function(x){r[x[0]]=uniteSay(x[1]);r.unite+=r[x[0]]});r.dil=r.unite*20;
  var mo=say(J('medrese.okundu',{})),mc=say(J('medrese.calisma',{}));
  /* Dünya Medreseleri: eski çalışma kayıtları oraya da taşındığı için toplanmaz, büyük olan alınır */
  var DM=J('medreseler',{})||{},mt=0,ma=0;['t','a','s'].forEach(function(b){var X=DM[b]||{};Object.keys(X).forEach(function(k){var n=say(X[k]);if(b==='t')mt+=n;else ma+=n})});mo=Math.max(mo,mt);mc=Math.max(mc,ma);r.medOkundu=mo;r.medAlistirma=mc;r.med=mo*10+mc*5;
  var D=J('ihtisas.defter.v1',{})||{},gs={};Object.keys(D).forEach(function(a){(Array.isArray(D[a])?D[a]:[]).forEach(function(x){var s=Math.max(0,+x.s||0),t=x.t||'';gs[t]=(gs[t]||0)+s})});
  var dp=0;Object.keys(gs).forEach(function(t){dp+=Math.min(gs[t],100)});var io=say(J('ihtisas.okudum.v1',{}));
  r.defterSayfa=dp;r.ihtOkundu=io;r.iht=dp+io*10;
  var o=J('kadem.v1',{})||{},konu=0,den=0;
  Object.keys(o).forEach(function(k){if(/^p\./.test(k)&&o[k]!=null)konu++;else if(/^dn\./.test(k)&&Array.isArray(o[k]))den+=o[k].length});
  ['medrese.ydsSonlar','fyds.sonlar','eyds.sonlar'].forEach(function(k){den+=say(J(k,{}))});
  r.konu=konu;r.deneme=den;r.kadem=konu+den;r.kad=konu*5+den*15;
  var G=J('yarisma.gunler',[]);r.gun=Array.isArray(G)?G.length:0;
  r.puan=r.kur+r.kit+r.dil+r.med+r.iht+r.kad+r.gun*5;
  donem(r);return r}

function haftaNo(t){return Math.floor((t+108e5-3456e5)/6048e5)}
function ayNo(t){var d=new Date(t+108e5);return d.getUTCFullYear()*100+d.getUTCMonth()+1}
function haftaSonu(t){return (haftaNo(t)+1)*6048e5+3456e5-108e5}
function aySonu(t){var d=new Date(t+108e5);return Date.UTC(d.getUTCFullYear(),d.getUTCMonth()+1,1)-108e5}
var ALANLAR=['puan'].concat(KAT.map(function(x){return x[0]}));
function donem(r){var t=Date.now(),W=haftaNo(t),M=ayNo(t),D=J('yarisma.donem',{})||{},deg=false,su=ALANLAR.map(function(a){return r[a]});
  if(D.W!==W||!Array.isArray(D.h)||D.h.length!==su.length){D.W=W;D.h=su;deg=true}
  if(D.M!==M||!Array.isArray(D.a)||D.a.length!==su.length){D.M=M;D.a=su;deg=true}
  if(deg)Y('yarisma.donem',D);
  r.W=W;r.M=M;r.h={};r.a={};ALANLAR.forEach(function(a,i){r.h[a]=Math.max(0,r[a]-(D.h[i]||0));r.a[a]=Math.max(0,r[a]-(D.a[i]||0))})}
/* Firestore alan adı: tüm zamanlar puan/kur/kit/dil/med/iht/kad · hafta hf<k><W> · ay ay<k><M> (genel için k boş) */
function alan(don,tur,r){r=r||{W:haftaNo(Date.now()),M:ayNo(Date.now())};if(don==='tum')return tur;var k=tur==='puan'?'':KISA[tur];return don==='hafta'?'hf'+k+r.W:'ay'+k+r.M}
var UNVAN=[[0,'Mübtedî'],[500,'Tâlib'],[2000,'Mütefennin'],[5000,'Müderris'],[12000,'Allâme']];
function unvan(p){var i=0;while(i+1<UNVAN.length&&p>=UNVAN[i+1][0])i++;return {ad:UNVAN[i][1],sonraki:UNVAN[i+1]||null,alt:UNVAN[i][0]}}

function bugunIsle(){var G=J('yarisma.gunler',[]);if(!Array.isArray(G))G=[];var b=gunAd(Date.now());if(G.indexOf(b)<0){G.push(b);Y('yarisma.gunler',G);gonder()}}
/* Çalışma günü: çalışma sayfasında ekran açıkken 2 dakika (ana sayfa ve yarışma sayfası sayılmaz; Kur'an sayfası okumak sayılır) */
if(!document.documentElement.hasAttribute('data-yarisma-sayfa')&&!/\/(index(\.html)?)?$/.test(location.pathname)){
  var kalan=120000,son=Date.now(),zam=null;
  var bas=function(){if(zam||document.visibilityState!=='visible')return;son=Date.now();zam=setTimeout(function(){zam=null;kalan=0;bugunIsle()},kalan)};
  var dur=function(){if(!zam)return;clearTimeout(zam);zam=null;kalan=Math.max(0,kalan-(Date.now()-son))};
  document.addEventListener('visibilitychange',function(){if(kalan<=0)return;document.visibilityState==='visible'?bas():dur()});bas();
}

/* BAKIM: puanı telefon gönderdiği için kodla istenen puan yazılabiliyordu. Puanı sunucu hesaplayana kadar buluta yazılmaz
   (firestore.rules de kapalı). Puan telefonda birikmeye devam eder. */
var BAKIM=true;
var gidiyor=null,sonAn=0;
function kayit(ad,r,f){var k={ad:ad,guncel:f.fs.serverTimestamp(),unite:r.unite,kadem:r.kadem,gun:r.gun};
  ALANLAR.forEach(function(a){var e=a==='puan'?'':KISA[a];k[a]=r[a];k['hf'+e+r.W]=r.h[a];k['ay'+e+r.M]=r.a[a]});return k}
function gonder(zorla){
  if(BAKIM)return Promise.resolve(false);
  if(gidiyor)return gidiyor;
  var ad=J('yarisma.ad','');if(!ad||!window.Hesap||!Hesap.kullanici())return Promise.resolve(false);
  var r=hesapla(),imza=ad+'|'+ALANLAR.map(function(a){return r[a]}).join(',')+'|'+r.W+'|'+r.M;
  if(!zorla&&(imza===J('yarisma.son','')||Date.now()-sonAn<60000))return Promise.resolve(false);
  gidiyor=Hesap.firebase().then(function(f){var u=f.auth.currentUser;if(!u)return false;r=hesapla();
    return f.fs.setDoc(f.fs.doc(f.db,'siralama',u.uid),kayit(ad,r,f)).then(function(){sonAn=Date.now();Y('yarisma.son',imza);return true})})
    .catch(function(e){console.warn('Yarışma',e);return false}).then(function(x){gidiyor=null;return x});
  return gidiyor}
function ayril(){return Hesap.firebase().then(function(f){var u=f.auth.currentUser;if(!u)return;return f.fs.deleteDoc(f.fs.doc(f.db,'siralama',u.uid))})
  .then(function(){try{LS.removeItem('yarisma.ad');LS.removeItem('yarisma.son')}catch(e){}})}
function bagla(){if(window.Hesap&&Hesap.dinle){Hesap.dinle(function(u){if(u)setTimeout(function(){gonder()},4000)});return true}return false}
if(!bagla())document.addEventListener('DOMContentLoaded',bagla);
document.addEventListener('visibilitychange',function(){if(document.visibilityState==='hidden')gonder()});

var YASAK=['amk','orospu','yarrak','yarak','siktir','sikerim','sikik','pezevenk','kahpe','gavat','ibne','piç','pickurusu','göt','gotveren','fuck','shit','bitch','admin','yonetici','yönetici','mihrab','moderat'];
function adSorun(ad){ad=String(ad||'').trim().replace(/\s+/g,' ');
  if(ad.length<2||ad.length>20)return 'Takma ad 2 ile 20 harf arasında olmalı.';
  if(!/^[\p{L}\p{N} ._\-]+$/u.test(ad))return 'Takma adda yalnız harf, rakam, boşluk, nokta, tire ve alt çizgi olabilir.';
  var k=ad.toLocaleLowerCase('tr').replace(/[._\-\s]/g,'');
  if(YASAK.some(function(y){return k.indexOf(y)>=0}))return 'Bu takma ad kullanılamaz; başka bir ad seç.';
  return ''}

window.Yarisma={BAKIM:BAKIM,isle:isle,hesapla:hesapla,gonder:gonder,ayril:ayril,adSorun:adSorun,alan:alan,unvan:unvan,UNVAN:UNVAN,KAT:KAT,haftaSonu:haftaSonu,aySonu:aySonu};
})();
