// node render-fim.js → fim-feed/ (quadros), fim-ad/ (quadros da tela final do anúncio C) e lab.png
const { chromium } = require('playwright'); const path=require('path'); const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 const out=(d)=>{const x=path.join(__dirname,d);fs.rmSync(x,{recursive:true,force:true});fs.mkdirSync(x);return x};
 let d=out('fim-feed');await p.goto('file://'+path.join(__dirname,'fim.html')+'?v=feed');await p.waitForTimeout(1500);
 for(let i=0;i<165;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:path.join(d,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:90});}
 d=out('fim-ad');await p.goto('file://'+path.join(__dirname,'../../_fonte/anuncio.html')+'?ad=c');await p.waitForTimeout(2000);
 for(let i=0;i<180;i++){await p.evaluate(t=>render(t),11.61+i/30);await p.screenshot({path:path.join(d,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:90});}
 d=out('fim-org');await p.goto('file://'+path.join(__dirname,'fim.html')+'?v=org');await p.waitForTimeout(1200);
 for(let i=0;i<120;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:path.join(d,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:90});}
 await p.goto('file://'+path.join(__dirname,'fim.html')+'?v=lab');await p.waitForTimeout(1000);
 await p.screenshot({path:path.join(__dirname,'lab.png'),omitBackground:true});
 await b.close();console.log('ok');})();
