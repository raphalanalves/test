// node render.js [prova] → thumbs/*.png e quadros/*.jpg (30 fps). "prova" só tira alguns quadros de conferência.
const { chromium } = require('playwright'); const path=require('path'); const fs=require('fs'); const {execSync}=require('child_process');
const PROVA=process.argv[2]==='prova';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.log('ERR',e.message));
 const url='file://'+path.join(__dirname,'cenas.html');
 // 1) miniaturas: cada cena no fim do seu trecho, sem legenda nem linha do tempo
 const th=path.join(__dirname,'thumbs');fs.mkdirSync(th,{recursive:true});
 await p.goto(url+'?thumb=1');await p.waitForTimeout(1200);
 const segs=await p.evaluate(()=>SEG.filter(g=>g[2]).map(g=>[g[2],(g[1]*B)-0.05]));
 for(const [id,t] of segs){await p.evaluate(t=>render(t),t);await p.screenshot({path:path.join(th,id+'-g.png')});
  execSync(`python3 -c "from PIL import Image;Image.open('${th}/${id}-g.png').resize((102,180),Image.LANCZOS).save('${th}/${id}.png')"`);fs.rmSync(path.join(th,id+'-g.png'))}
 // 2) quadros
 const d=path.join(__dirname,PROVA?'quadros-prova':'quadros');fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d);
 await p.goto(url);await p.waitForTimeout(1500);
 const dur=await p.evaluate(()=>DUR), n=Math.round(dur*30);
 const lista=PROVA?[0.4,1.6,2.4,3.9,6.9,10.5,13.5,16.3,17.2,17.7,18.3,20.5].map(s=>Math.round(s*30)):[...Array(n).keys()];
 for(const i of lista){await p.evaluate(t=>render(t),i/30);
  await p.screenshot({path:path.join(d,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:90});}
 fs.writeFileSync(path.join(__dirname,'sons.json'),JSON.stringify(await p.evaluate(()=>SONS)));
 console.log('quadros',lista.length,'dur',dur.toFixed(2));await b.close();})();
