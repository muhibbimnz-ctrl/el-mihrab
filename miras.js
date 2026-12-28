/* el-Mihrâb · Miras (ferâiz) hesabı, Hanefî mezhebine göre. Kesirler tam sayıyla hesaplanır, yuvarlama yoktur.
   mirasHesap({olen:'e'|'k', es, ogul, kiz, oo, ok, baba, anne, dede, an, bn, ozE, ozK, bbE, bbK, ab, ozY, bbY, ozA, bbA, ozAo, bbAo})
   Kısaltmalar: oo/ok oğlun oğlu/kızı · an/bn anneanne/babaanne · oz öz · bb baba bir · ab ana bir · Y yeğen · A amca · Ao amca oğlu
   Kaynak: el-Fetâva'l-Hindiyye VI, 447-470 (Ferâiz); ed-Dürrü'l-muhtâr, Ferâiz; Meydânî, el-Lübâb IV. Sınama: tools/guvenlik/miras-test.cjs */
(function(g){'use strict';
function ebob(a,b){while(b){var t=a%b;a=b;b=t}return a<0n?-a:a}
function K(p,q){p=BigInt(p);q=BigInt(q==null?1:q);var e=ebob(p,q)||1n;return{p:p/e,q:q/e}}
function top(a,b){return K(a.p*b.q+b.p*a.q,a.q*b.q)}function cik(a,b){return K(a.p*b.q-b.p*a.q,a.q*b.q)}
function car(a,b){return K(a.p*b.p,a.q*b.q)}function bol(a,b){return K(a.p*b.q,a.q*b.p)}
function buyuk(a,b){return a.p*b.q>b.p*a.q}
function ekok(a,b){return a/ebob(a,b)*b}
var SIF=K(0),BIR=K(1);
var AD={es:'Karı',koca:'Koca',ogul:'Oğul',kiz:'Kız',oo:'Oğlun oğlu',ok:'Oğlun kızı',baba:'Baba',anne:'Anne',dede:'Dede (babanın babası)',an:'Anneanne',bn:'Babaanne',ozE:'Öz erkek kardeş',ozK:'Öz kız kardeş',bbE:'Baba bir erkek kardeş',bbK:'Baba bir kız kardeş',ab:'Ana bir kardeş',ozY:'Öz erkek kardeşin oğlu',bbY:'Baba bir erkek kardeşin oğlu',ozA:'Öz amca',bbA:'Baba bir amca',ozAo:'Öz amcanın oğlu',bbAo:'Baba bir amcanın oğlu'};
var SIRA=['es','ogul','kiz','oo','ok','baba','anne','dede','an','bn','ozE','ozK','bbE','bbK','ab','ozY','bbY','ozA','bbA','ozAo','bbAo'];
var TEK={baba:1,anne:1,dede:1,an:1,bn:1};
function mirasHesap(h){
 var n={},P={},M={},F=[];
 SIRA.forEach(function(k){var v=Math.max(0,Math.floor(+h[k]||0));if(TEK[k])v=Math.min(1,v);if(k==='es')v=Math.min(h.olen==='k'?1:4,v);n[k]=v});
 function far(k,p,q,s){F.push(k);P[k]={k:k,pay:K(p.p!=null?p.p:p,p.q!=null?p.q:q),far:true,seb:s}}
 function mah(k,s){if(n[k])M[k]=s}
 var cocuk=n.ogul+n.kiz+n.oo+n.ok>0,erkek=n.ogul+n.oo>0,ata=n.baba||n.dede,kar=n.ozE+n.ozK+n.bbE+n.bbK+n.ab;
 /* Eş */
 var es=SIF;
 if(n.es){es=h.olen==='k'?K(1,cocuk?4:2):K(1,cocuk?8:4);far('es',es,null,cocuk?'Ölenin çocuğu ya da oğlunun çocuğu bulunduğu için':'Ölenin çocuğu ve oğlunun çocuğu bulunmadığı için')}
 /* Anne ve nineler */
 if(n.anne){
  if(cocuk)far('anne',1,6,'Ölenin çocuğu ya da oğlunun çocuğu bulunduğu için');
  else if(kar>=2)far('anne',1,6,'Ölenin birden fazla kardeşi olduğu için (kardeşler pay almasa da)');
  else if(n.baba&&n.es)far('anne',car(cik(BIR,es),K(1,3)),null,'Eş payını aldıktan sonra kalanın üçte biri (ömereyn meselesi)');
  else far('anne',1,3,'Çocuk ve birden fazla kardeş bulunmadığı için')}
 if(n.anne){mah('an','Anne varken nine mirasçı olmaz');mah('bn','Anne varken nine mirasçı olmaz')}
 else{if(n.baba)mah('bn','Baba, kendi annesini mirastan düşürür');
  var bn=n.bn&&!n.baba?1:0,nn=n.an+bn;['an','bn'].forEach(function(k){if(k==='an'?n.an:bn)far(k,1,6*nn,nn>1?'Nineler altıda biri aralarında eşit bölüşür':'Anne bulunmadığı için ninenin payı altıda birdir')})}
 /* Kızlar ve oğlun kızları */
 if(n.kiz&&!n.ogul)far('kiz',n.kiz>1?2:1,n.kiz>1?3:2,n.kiz>1?'Oğul yok; birden fazla kız üçte ikiyi eşit bölüşür':'Oğul yok ve kız tek');
 if(n.ogul){mah('oo','Oğul, torunları mirastan düşürür');mah('ok','Oğul, torunları mirastan düşürür')}
 else if(n.ok&&!n.oo){if(n.kiz>1)mah('ok','İki ya da daha çok kız üçte ikiyi tamamladığı için');else if(n.kiz)far('ok',1,6,'Kızın yarımına altıda bir eklenir, üçte iki tamamlanır');else far('ok',n.ok>1?2:1,n.ok>1?3:2,n.ok>1?'Ölenin çocuğu yok; üçte ikiyi eşit bölüşürler':'Ölenin çocuğu yok ve oğlun kızı tek')}
 /* Baba ve dede */
 function atala(k){if(cocuk)far(k,1,6,erkek?'Ölenin oğlu ya da oğlunun oğlu bulunduğu için':'Altıda bir; ayrıca kalan olursa onu da alır')}
 if(n.baba){atala('baba');mah('dede','Baba, dedeyi mirastan düşürür')}else if(n.dede)atala('dede');
 /* Kardeşler */
 var ab=cocuk?'Ölenin çocuğu ya da oğlunun çocuğu varken ana bir kardeş mirasçı olmaz':n.baba?'Baba, kardeşleri mirastan düşürür':n.dede?'Dede, kardeşleri mirastan düşürür (Ebû Hanîfe)':'';
 if(n.ab){if(ab)mah('ab',ab);else far('ab',1,n.ab>1?3:6,n.ab>1?'Erkek kız ayrımı olmadan üçte biri eşit bölüşürler':'Ana bir kardeş tek olduğu için')}
 var dus=n.ogul?'Oğul, kardeşleri mirastan düşürür':n.oo?'Oğlun oğlu, kardeşleri mirastan düşürür':n.baba?'Baba, kardeşleri mirastan düşürür':n.dede?'Dede, kardeşleri mirastan düşürür (Ebû Hanîfe)':'',kizli=n.kiz+n.ok>0,ozMag=0,bbMag=0;
 if(dus)['ozE','ozK','bbE','bbK'].forEach(function(k){mah(k,dus)});
 else{
  if(n.ozK&&!n.ozE){if(kizli)ozMag=1;else far('ozK',n.ozK>1?2:1,n.ozK>1?3:2,n.ozK>1?'Öz erkek kardeş yok; üçte ikiyi eşit bölüşürler':'Öz erkek kardeş yok ve öz kız kardeş tek')}
  if(n.ozE||ozMag){var s=n.ozE?'Öz erkek kardeş, baba bir kardeşi mirastan düşürür':'Kızla birlikte kalanı alan öz kız kardeş, baba bir kardeşi düşürür';mah('bbE',s);mah('bbK',s)}
  else if(n.bbK&&!n.bbE){if(kizli)bbMag=1;else if(n.ozK>1)mah('bbK','İki ya da daha çok öz kız kardeş üçte ikiyi tamamladığı için');else if(n.ozK)far('bbK',1,6,'Öz kız kardeşin yarımına altıda bir eklenir, üçte iki tamamlanır');else far('bbK',n.bbK>1?2:1,n.bbK>1?3:2,n.bbK>1?'Üçte ikiyi eşit bölüşürler':'Baba bir kız kardeş tek olduğu için')}}
 /* Asabe: kalanı alacak en yakın erkek tarafı akraba */
 var A=null,kim='';
 function asabe(L,s){if(!A){A=L;kim=s}}
 if(n.ogul)asabe(['ogul','kiz'],n.kiz?'Payı belli olanlardan kalanı, oğul iki kız bir pay olmak üzere bölüşürler':'Payı belli olanlardan kalanı alır');
 else if(n.oo)asabe(['oo','ok'],n.ok?'Payı belli olanlardan kalanı, erkek iki kız bir pay olmak üzere bölüşürler':'Payı belli olanlardan kalanı alır');
 else if(n.baba)asabe(['baba'],'Payı belli olanlardan kalanı alır');
 else if(n.dede)asabe(['dede'],'Payı belli olanlardan kalanı alır');
 else if(n.ozE)asabe(['ozE','ozK'],n.ozK?'Payı belli olanlardan kalanı, erkek iki kız bir pay olmak üzere bölüşürler':'Payı belli olanlardan kalanı alır');
 else if(ozMag)asabe(['ozK'],'Ölenin kızı ya da oğlunun kızıyla birlikte kalanı alır');
 else if(n.bbE)asabe(['bbE','bbK'],n.bbK?'Payı belli olanlardan kalanı, erkek iki kız bir pay olmak üzere bölüşürler':'Payı belli olanlardan kalanı alır');
 else if(bbMag)asabe(['bbK'],'Ölenin kızı ya da oğlunun kızıyla birlikte kalanı alır');
 ['ozY','bbY','ozA','bbA','ozAo','bbAo'].forEach(function(k){if(!n[k])return;if(A)mah(k,AD[A[0]]+' daha yakın olduğu için');else asabe([k],'Daha yakın erkek akraba bulunmadığı için kalanı alır')});
 /* Mesele, avl, kalan, redd */
 var mes=1n,t=SIF;F.forEach(function(k){mes=ekok(mes,P[k].pay.q);t=top(t,P[k].pay)});
 var R={mesele:mes,avl:null,redd:false,ertelenen:null,uyari:[]};
 if(buyuk(t,BIR)){R.avl=t.p*(mes/t.q);F.forEach(function(k){P[k].asil=P[k].pay;P[k].pay=bol(P[k].pay,t)})}
 var kalan=buyuk(t,BIR)?SIF:cik(BIR,t);
 if(A){var y={};A.forEach(function(k){if(n[k])y[k]=BigInt(n[k])*(/^(kiz|ok|ozK|bbK)$/.test(k)&&A.length>1?1n:2n)});var ty=0n;for(var k in y)ty+=y[k];
  for(k in y){var x=car(kalan,K(y[k],ty));if(P[k]){if(kalan.p>0n){P[k].pay=top(P[k].pay,x);P[k].seb='Altıda bir payı ve ayrıca kalanı alır';P[k].ikili=true}}else if(kalan.p===0n)M[k]='Paylar malı bitirdiği için kalan olmadı';else P[k]={k:k,pay:x,far:false,seb:(F.length?kim:kim.replace('Payı belli olanlardan kalanı','Bütün malı'))}}}
 else if(kalan.p>0n){var L=F.filter(function(k){return k!=='es'});
  if(L.length){var tl=SIF;R.redd=true;L.forEach(function(k){tl=top(tl,P[k].pay)});L.forEach(function(k){P[k].asil=P[k].pay;P[k].pay=top(P[k].pay,car(kalan,bol(P[k].pay,tl)))})}
  else R.ertelenen=kalan}
 /* Ortak payda: kişi başına tam hisse */
 var ort=1n,out=[];SIRA.forEach(function(k){var p=P[k];if(!p)return;p.n=n[k];p.ad=k==='es'&&h.olen==='k'?AD.koca:AD[k];p.kisi=K(p.pay.p,p.pay.q*BigInt(n[k]));ort=ekok(ort,p.kisi.q);out.push(p)});
 if(R.ertelenen)ort=ekok(ort,R.ertelenen.q);
 out.forEach(function(p){p.hisse=p.kisi.p*(ort/p.kisi.q)});
 R.toplam=ort;R.pay=out;R.dusen=SIRA.filter(function(k){return M[k]}).map(function(k){return{k:k,ad:AD[k],n:n[k],seb:M[k]}});
 R.musterek=!!(n.ozE&&M.ozE&&P.ab&&n.ab>1&&n.es&&h.olen==='k'&&(P.anne||P.an||P.bn));
 return R}
/* Tutarı kuruş (tam sayı) olarak böler */
function payTutar(kurus,k){return Number((BigInt(Math.round(kurus))*k.p*2n+k.q)/(2n*k.q))}
g.mirasHesap=mirasHesap;g.mirasTutar=payTutar;g.mirasAd=AD;
if(typeof module!=='undefined')module.exports={mirasHesap:mirasHesap,mirasTutar:payTutar};
})(typeof window!=='undefined'?window:globalThis);
