// node render-capa.js <tipo> <fundo> <saida.jpg> → capa 1080x1920 (texto dentro do recorte 3:4 da grade)
const { chromium } = require('playwright'); const path=require('path');
(async()=>{const [t,bg,out,pos]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+path.join(__dirname,'capa.html')+'?t='+t+'&pos='+(pos||'')+'&bg='+encodeURIComponent('file://'+path.resolve(bg)));await p.waitForTimeout(1500);
 await p.screenshot({path:out,type:'jpeg',quality:92});await b.close();})();
