const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));
for (const [ad,ts] of Object.entries({a:[4.5,10,12.8,15,19.5,26],b:[3.5,9.5,16,24],c:[2.5,8.5,11,14,22]})){
 await p.goto('file://'+path.join(__dirname,'anuncio.html')+'?ad='+ad);await p.waitForTimeout(1500);
 for(const t of ts){await p.evaluate(t=>render(t),t);
  const r=await p.evaluate(()=>{let maxB=0,maxR=0;document.querySelectorAll('.cena').forEach(s=>{if(+s.style.opacity<0.5)return;s.querySelectorAll('*:not(.ass)').forEach(e=>{const q=e.getBoundingClientRect();if(q.width&&getComputedStyle(e).opacity>0.1){maxB=Math.max(maxB,q.bottom);maxR=Math.max(maxR,q.right)}})});return [Math.round(maxB),Math.round(maxR)]});
  console.log(ad,t,'bottom',r[0],'right',r[1]);
  await p.screenshot({path:`/tmp/claude-0/s/066056584582/scratchpad/${ad}-${t}.jpg`,type:'jpeg',quality:70});}}
await b.close();})();
