/* Emsile motorunun (medrese.js) çıktısını döker: node emsile_dok.js  →  {model:{kök:{bab,mana,sec,mh}}, cekim:{"kök|bâb|bölüm":satırlar}} */
const fs=require('fs'),vm=require('vm'),path=require('path'),K=path.join(__dirname,'../../../');
const s=fs.readFileSync(K+'medrese.js','utf8'),a=s.indexOf("const F = '"),b=s.indexOf('ARALIKLI TEKRAR (SM-2');
const c={};vm.createContext(c);vm.runInContext(s.slice(a,s.lastIndexOf('/* ====',b))+';this.o={emsile,muhtelife,MODEL,SIGA,BAB}',c);
const {emsile,muhtelife,MODEL,SIGA,BAB}=c.o,O={model:{},cekim:{},siga:SIGA};
for(const r in MODEL){const x=emsile(r,MODEL[r].bab);O.model[r]={bab:MODEL[r].bab,mana:MODEL[r].mana,babAr:BAB[MODEL[r].bab].ar,babAd:BAB[MODEL[r].bab].ad,sec:x,mh:muhtelife(r,MODEL[r].bab,x)}}
for(const f of fs.readdirSync(K+'data/kitap/calisma')){if(!f.endsWith('.json'))continue;for(const u of JSON.parse(fs.readFileSync(K+'data/kitap/calisma/'+f)).uniteler)for(const e of u.etkinlik)if(e.tip==='cekim'){const x=emsile(e.kok,e.bab).find(q=>q.key===e.bolum);if(!x)throw f+' '+e.kok+e.bolum;O.cekim[[e.kok,e.bab,e.bolum].join('|')]={tr:x.tr,bab:BAB[e.bab].ar,rows:x.rows}}}
{const i=s.indexOf('const BOOKS = [');const d={};vm.createContext(d);vm.runInContext(s.slice(i,s.indexOf('\n];',i)+3)+';this.o=BOOKS',d);O.tan={};for(const b of d.o)O.tan[b.id]=b.tanitim}
console.log(JSON.stringify(O));
