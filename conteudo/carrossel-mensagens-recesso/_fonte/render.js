const { chromium } = require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+path.join(__dirname,'carrossel.html'));await p.waitForTimeout(2500);
for(const i of [1,2,3,4,5,6,7,8]){const el=await p.$('#c'+i);const bb=await el.boundingBox();if(bb.height!==1350)console.log('altura',i,bb.height);
const over=await el.evaluate(e=>e.scrollHeight>e.clientHeight);if(over)console.log('estoura',i);
await el.screenshot({path:path.join(__dirname,'..',`carrossel-${i}.jpg`),type:'jpeg',quality:92})}
await b.close()})();
