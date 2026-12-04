const {chromium}=require('playwright');const fs=require('fs');
const [dir,out,...nomes]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const {PDFDocument}=require('pdf-lib');
const partes=[];
for(const n of nomes){const p=await b.newPage();await p.goto('file://'+dir+'/'+n+'.html');await p.evaluate(()=>document.fonts.ready);
partes.push(await p.pdf({width:'1080px',height:'1350px',printBackground:true,preferCSSPageSize:true}));await p.close();}
await b.close();
if(partes.length===1){fs.writeFileSync(out,partes[0]);return}
const doc=await PDFDocument.create();for(const buf of partes){const d=await PDFDocument.load(buf);const pg=await doc.copyPages(d,d.getPageIndices());pg.forEach(x=>doc.addPage(x));}
fs.writeFileSync(out,await doc.save());})();
