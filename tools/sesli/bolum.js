/* Sesli Kitaplık: archive.org kitaplarının bölüm listelerini önceden çıkarır → data/sesli/bolum/<0-63>.json
   Böylece kitaba dokununca archive.org/metadata beklenmez. Kullanım: node tools/sesli/bolum.js [önbellek klasörü]
   Bölüm adları ve sırası sesli.js'teki kodla (iaArHazir, arsivKitap) birebir aynıdır: o işlevler buradan çalıştırılır.
   ia-ar.json ya da librivox.json değişince yeniden çalıştırın ve sesli.js'teki BOLUM_V'yi artırın. */
const fs=require('fs'),path=require('path'),cr=require('crypto'),{execFile}=require('child_process');
const R=path.join(__dirname,'../..'),OB=process.argv[2]||path.join(require('os').tmpdir(),'sesli-ob');fs.mkdirSync(OB,{recursive:true});
const S=fs.readFileSync(R+'/sesli.js','utf8'),L=S.split('\n');
const al=(bas,son)=>{const i=L.findIndex(x=>x.startsWith(bas)),j=L.findIndex((x,n)=>n>=i&&x.startsWith(son));if(i<0||j<0)throw Error(bas);return L.slice(i,j).join('\n')};
const getJ=async u=>{const f=OB+'/'+cr.createHash('md5').update(u).digest('hex');
  for(let n=0;n<4;n++){if(!(fs.existsSync(f)&&fs.statSync(f).size))await new Promise(r=>execFile('curl',['-sSL','-m','60','-o',f,u],()=>r()));
    try{return JSON.parse(fs.readFileSync(f,'utf8'))}catch(e){try{fs.unlinkSync(f)}catch(x){}await new Promise(r=>setTimeout(r,1500*(n+1)))}}
  throw Error('inmedi '+u)};
const norm0=(S.match(/^function normA\(.*$/m)||[''])[0];
const kod=`var IA='https://archive.org/';${norm0}\n${al('function ilk(','/* 22. tur')}\n${al('function kisaH(','/* data/sesli/librivox.json')}\nreturn{iaArHazir:iaArHazir,arsivKitap:arsivKitap,kisaH:kisaH}`;
const F=new Function('getJ',kod)(getJ);
(async()=>{const A=JSON.parse(fs.readFileSync(R+'/data/sesli/ia-ar.json')).kitaplar.map(e=>({id:'ia-'+e.ia.split('|')[0]+(e.sec?'-'+F.kisaH(e.sec.join('|')):''),ia:e.ia,f:e.f,sec:e.sec,haric:e.haric,tur:e.tur,t:e.t,ar:1,p:[],lz:1}));
 const E=JSON.parse(fs.readFileSync(R+'/data/sesli/librivox.json')).kitaplar.map(e=>({id:'ia-'+e[0],ia:e[0],t:e[2],r:[],p:[]}));
 const IS=A.concat(E),C=Array.from({length:64},()=>({})),yok=[];let i=0,b=0;
 const bir=async()=>{while(i<IS.length){const k=IS[i++];let P=null,d='';try{if(k.ar){await F.iaArHazir(k);if(!k.lz)P=k.p}else{const x=await F.arsivKitap({ia:k.ia,r:[],t:k.t});if(x){P=x.p;d=x.d}}}catch(e){}
   if(!P||!P.length){yok.push(k.id);continue}
   C[parseInt(F.kisaH(k.id),36)%64][k.id]=[P.map(p=>[p.d,decodeURIComponent(p.u.split('/download/')[1]),p.s||0,p.sn||0]),d];if(++b%200===0)console.log(b)}};
 await Promise.all(Array.from({length:10},bir));
 fs.mkdirSync(R+'/data/sesli/bolum',{recursive:true});C.forEach((x,n)=>{const y={};Object.keys(x).sort().forEach(k=>y[k]=x[k]);fs.writeFileSync(R+'/data/sesli/bolum/'+n+'.json',JSON.stringify(y))});
 console.log('kitap',b,'yok',yok.length,yok.slice(0,20))})();
