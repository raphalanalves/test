const {chromium}=require('playwright');
const [dir,...nomes]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();
for(const n of nomes){const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1.5});
await p.goto('file://'+dir+'/'+n+'.html');
await p.addStyleTag({content:'.peca > *:not(.grao){visibility:hidden!important}'});
await p.waitForTimeout(200);
await p.screenshot({path:dir+'/fundo/'+n+'.jpg',type:'jpeg',quality:80});await p.close();}
await b.close();})();
