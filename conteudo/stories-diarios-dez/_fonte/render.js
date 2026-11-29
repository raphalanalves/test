const { chromium } = require('playwright');const path=require('path');const C=require('./dias.json');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(__dirname,'stories.html'));await p.waitForTimeout(2500);
for(const c of C){await (await p.$('#d'+c[0])).screenshot({path:path.join(__dirname,'..',`story-${c[0]}-12-${c[1]}.jpg`),type:'jpeg',quality:92})}
await b.close()})();
