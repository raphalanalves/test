const {chromium}=require('playwright');const fs=require('fs');
const [arq,out]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+arq);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
fs.writeFileSync(out,await p.pdf({width:'1080px',height:'1350px',printBackground:true,preferCSSPageSize:true}));await b.close();})();
