// gera capa-guia.png: só o símbolo em fogos, sem texto, como guia de composição para a versão realista
const { chromium } = require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(__dirname,'capa.html'));await p.waitForTimeout(1200);
await p.evaluate(()=>document.querySelectorAll('.t').forEach(e=>e.remove()));
await p.screenshot({path:path.join(__dirname,'capa-guia.png')});await b.close();})();
