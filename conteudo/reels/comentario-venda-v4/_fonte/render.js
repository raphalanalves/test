// node render.js → thumbs/*.png e quadros/*.jpg (30 fps)
const { chromium } = require('playwright'); const path=require('path'); const fs=require('fs'); const {execSync}=require('child_process');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.log('ERR',e.message));
 const url='file://'+path.join(__dirname,'cenas.html');
 const th=path.join(__dirname,'thumbs');fs.mkdirSync(th,{recursive:true});
 await p.goto(url+'?thumb=1');await p.waitForTimeout(1200);
 for(const [id,t] of await p.evaluate(()=>SEG.filter(g=>g[2]).map(g=>[g[2],g[1]-0.03]))){await p.evaluate(t=>render(t),t);await p.screenshot({path:path.join(th,id+'-g.png')});
  execSync(`python3 -c "from PIL import Image;Image.open('${th}/${id}-g.png').resize((106,188),Image.LANCZOS).save('${th}/${id}.png')"`);fs.rmSync(path.join(th,id+'-g.png'))}
 const d=path.join(__dirname,'quadros');fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d);
 await p.goto(url);await p.waitForTimeout(1500);const n=Math.round(await p.evaluate(()=>DUR)*30);
 for(let i=0;i<n;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:path.join(d,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:92})}
 console.log('quadros',n);await b.close();})();
