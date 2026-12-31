// ceu-final.jpg (cena da capa sem texto) → insumo de final.html
const { chromium } = require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(__dirname,'capa-real.html'));await p.waitForTimeout(1200);
await p.evaluate(()=>document.querySelectorAll('.t,.v').forEach(e=>e.remove()));
await p.screenshot({path:path.join(__dirname,'ceu-final.jpg'),type:'jpeg',quality:96});await b.close();})();
