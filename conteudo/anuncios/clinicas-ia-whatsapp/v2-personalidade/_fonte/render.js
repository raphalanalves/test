// node render.js → quadros de cada trecho animado em quadros-<trecho>/
const { chromium } = require('playwright'); const path=require('path'); const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.log('ERR',e.message));
 for(const s of (process.argv[2]?process.argv[2].split(','):['h1','h3','corpo','ponte1','ponte2','cta2','fecho'])){
  const d=path.join(__dirname,'quadros-'+s);fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d);
  await p.goto('file://'+path.join(__dirname,'cenas.html')+'?s='+s);await p.waitForTimeout(1500);
  const n=Math.round(await p.evaluate(()=>window.DUR)*30);
  for(let i=0;i<n;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:path.join(d,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:90});}
  console.log(s,n);}
 await b.close();})();
