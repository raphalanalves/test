// node render.js [prova] → quadros-sobre/*.png (transparente) e quadros-fim/*.jpg
const { chromium } = require('playwright'); const path=require('path'); const fs=require('fs');
const PROVA=process.argv[2]==='prova';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.log('ERR',e.message));
 for(const [m,dir,fmt] of [['video','quadros-sobre','png'],['fim','quadros-fim','jpeg']]){
  if(PROVA&&m==='fim')continue;
  const d=path.join(__dirname,dir);fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d);
  await p.goto('file://'+path.join(__dirname,'overlay.html')+'?m='+m);await p.waitForTimeout(1500);
  const n=Math.round(await p.evaluate(()=>window.DUR)*30);
  const lista=PROVA?[2,5,7,9.5,12.5,15,17.5,19.2,20.9,23.6,26.3,29].map(s=>Math.round(s*30)):[...Array(n).keys()];
  for(const i of lista){await p.evaluate(t=>render(t),i/30);
   await p.screenshot({path:path.join(d,String(i).padStart(4,'0')+(fmt==='png'?'.png':'.jpg')),type:fmt,omitBackground:m==='video',...(fmt==='jpeg'?{quality:90}:{})});}
  if(m==='video')fs.writeFileSync(path.join(__dirname,'sons.json'),JSON.stringify(await p.evaluate(()=>SONS)));
  console.log(m,lista.length);}
 await b.close();})();
