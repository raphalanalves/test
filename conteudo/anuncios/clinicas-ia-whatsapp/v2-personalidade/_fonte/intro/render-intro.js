const { chromium } = require('playwright'); const path=require('path'); const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.log('ERR',e.message));
 const DONA=process.argv[2]==='dona';const d=path.join(__dirname,DONA?'quadros-dona':'quadros');fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d);
 await p.goto('file://'+path.join(__dirname,'intro.html')+(DONA?'?dona=1':''));await p.waitForTimeout(1500);
 const n=Math.round(await p.evaluate(()=>window.DUR)*30);
 for(let i=0;i<n;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:path.join(d,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:90});}
 const r=await p.evaluate(()=>{render(11.7);let maxB=0,minT=9e9,maxR=0,minL=9e9;document.querySelectorAll('.b,.rev').forEach(e=>{const q=e.getBoundingClientRect();maxB=Math.max(maxB,q.bottom);minT=Math.min(minT,q.top);maxR=Math.max(maxR,q.right);minL=Math.min(minL,q.left)});return {minT,maxB,minL,maxR,pops:window.POPS}});
 console.log(n,'quadros',JSON.stringify(r));await b.close();})();
