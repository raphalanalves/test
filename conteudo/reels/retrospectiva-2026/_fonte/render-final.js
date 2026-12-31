// node render-final.js [prova] → quadros-final/*.jpg (30 fps)
const { chromium } = require('playwright');const path=require('path'),fs=require('fs');const PROVA=process.argv[2]==='prova';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
const d=path.join(__dirname,PROVA?'prova':'quadros-final');fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d);
await p.goto('file://'+path.join(__dirname,'final.html'));await p.evaluate(()=>window.PRONTO);await p.waitForTimeout(800);
const n=Math.round(await p.evaluate(()=>window.DUR)*30);const l=PROVA?[.2,.45,.6,.8,1.05,1.3,1.6,1.9,2.2,2.5,2.9,3.3,3.8,4.6,5.5,6.2].map(s=>Math.round(s*30)):[...Array(n).keys()];
for(const i of l){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:path.join(d,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:95});}
console.log('quadros',l.length);await b.close();})();
