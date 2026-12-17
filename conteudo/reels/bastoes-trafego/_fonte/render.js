// node render.js → quadros-sobre/ (camada transparente, 0–26,8 s) e quadros-fim/ (tela final, 5 s)
const { chromium } = require('playwright'); const path=require('path'); const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.log('ERR',e.message));
 for(const [m,dir,fmt] of [['video','quadros-sobre','png'],['fim','quadros-fim','jpeg']]){
  const d=path.join(__dirname,dir);fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d);
  await p.goto('file://'+path.join(__dirname,'overlay.html')+'?m='+m);await p.waitForTimeout(1500);
  const n=Math.round(await p.evaluate(()=>window.DUR)*30);
  for(let i=0;i<n;i++){await p.evaluate(t=>render(t),i/30);
   await p.screenshot({path:path.join(d,String(i).padStart(4,'0')+(fmt==='png'?'.png':'.jpg')),type:fmt,omitBackground:m==='video',...(fmt==='jpeg'?{quality:90}:{})});}
  console.log(m,n);}
 await b.close();})();
