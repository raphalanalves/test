const { chromium } = require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(__dirname,process.argv[2]||'capa.html'));await p.waitForTimeout(1500);
await p.screenshot({path:path.join(__dirname,'../capa-instagram.jpg'),type:'jpeg',quality:93});await b.close();})();
