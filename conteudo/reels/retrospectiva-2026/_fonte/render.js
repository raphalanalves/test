// node render.js [prova] → quadros/*.png (transparente) a partir de overlay.html
const { chromium } = require('playwright'); const path=require('path'); const fs=require('fs');
const PROVA=process.argv[2]==='prova';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.log('ERR',e.message));
 const d=path.join(__dirname,PROVA?'prova':'quadros');const DE=Math.round((+process.argv[2]||0)*30); // opcional: refaz só a partir deste segundo
 if(!DE)fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d,{recursive:true});
 await p.goto('file://'+path.join(__dirname,'overlay.html'));await p.waitForTimeout(1500);
 const n=Math.round(await p.evaluate(()=>window.DUR)*30);
 const lista=PROVA?[0.8,2.4,4.3,7,10,11.5,13,15.5,19,20.5,21.5,22.5,23.2,24,25,26,27,28.5,29.5,31,31.8,32.6,33.3,33.8,34.6,35.5,36.5,37.5,38.1,39.5,40.9,41.5,42.9,43.6,44.6,45.4,47,50.5,52.5,55,56.8,59].map(s=>Math.round(s*30)):[...Array(n).keys()].filter(i=>i>=DE);
 for(const i of lista){await p.evaluate(t=>render(t),i/30);
  await p.screenshot({path:path.join(d,String(i).padStart(4,'0')+'.png'),omitBackground:true});}
 console.log('quadros',lista.length);await b.close();})();
