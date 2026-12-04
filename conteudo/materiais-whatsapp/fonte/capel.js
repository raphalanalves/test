// uso: node capel.js S jobs.json  — cada job: {pagina, sel, w, out, clipH, css}
const {chromium}=require('playwright');const fs=require('fs');
const [S,jobs]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();
for(const j of JSON.parse(fs.readFileSync(jobs))){
 const p=await b.newPage({viewport:{width:j.w,height:1400},deviceScaleFactor:3,colorScheme:'dark'});
 await p.goto('file://'+S+'/mat/dump/'+j.pagina+'-local.html');
 await p.evaluate(()=>document.documentElement.setAttribute('data-tema','escuro'));
 await p.addStyleTag({content:'*{animation:none!important;transition:none!important} .tela-entra{opacity:1!important;transform:none!important} '+(j.css||'')});
 await p.waitForTimeout(800);
 const el=p.locator(j.sel).first();await el.scrollIntoViewIfNeeded();
 const bb=await el.boundingBox();
 const clip={x:bb.x,y:bb.y,width:j.clipW||bb.width,height:j.clipH?Math.min(j.clipH,bb.height):bb.height};
 await p.screenshot({path:S+'/mat/src/'+j.out+'.png',clip});
 console.log(j.out,Math.round(clip.width),Math.round(clip.height));await p.close();}
await b.close();})();
