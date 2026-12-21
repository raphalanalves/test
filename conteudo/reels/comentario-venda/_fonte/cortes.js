// node cortes.js → ../cortes/NN-nome.mp4: só os clipes de conteúdo, na duração de cada espaço do modelo do Edits
// (lida na gravação de tela do Rapha, 21/12). Sem som, sem pausas (o preto é o espaço vazio do modelo). +0,4 s de sobra.
const { chromium } = require('playwright'); const path=require('path'); const fs=require('fs'); const {execSync}=require('child_process');
// [cena, início local, duração do espaço, nome]
const SLOTS=[['s1',0,1.1,'comentario'],['s2',0,1.1,'resposta-no-comentario'],
 ['s3a',0,0.3,'direct-preco'],['s3a',0.3,0.2,'direct-preco-continua'],['s3b',0,1.1,'direct-foto'],
 ['s4',0,1.1,'direct-pronta-entrega'],['s5',0,1.1,'whatsapp-parcelamento'],['s6',0,1.1,'whatsapp-vendedora-e-link'],
 ['m1',0,0.3,'rapido-toque-no-link'],['m2',0,0.2,'rapido-flash'],['s7',0,1.1,'rapido-pagamento-aprovado'],['s8',0,1.0,'rapido-venda-no-portal'],
 ['m3',0,0.5,'rapido-bolsa'],['s9',0,0.5,'rapido-vendida'],['m4',0,0.4,'rapido-bolsa-zoom'],['m5',0,0.3,'rapido-chegou-amei'],['m6',0,0.3,'rapido-coracao']];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.log('ERR',e.message));
 const out=path.join(__dirname,'..','cortes');fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out);
 const tmp=path.join(__dirname,'quadros-corte');let n=0;
 const grava=async(nome,nf,fn,info)=>{fs.rmSync(tmp,{recursive:true,force:true});fs.mkdirSync(tmp);
  for(let i=0;i<nf;i++){await fn(i/30);await p.screenshot({path:path.join(tmp,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:92})}
  n++;const f=path.join(out,String(n).padStart(2,'0')+'-'+nome+'.mp4');
  execSync(`ffmpeg -v error -y -framerate 30 -i ${tmp}/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart ${f}`);console.log(path.basename(f),info)};
 await p.goto('file://'+path.join(__dirname,'cenas.html')+'?limpo=1');await p.waitForTimeout(1500);
 const SEG=await p.evaluate(()=>SEG);
 for(const [id,off,dur,nome] of SLOTS){const g=SEG.find(s=>s[2]===id),len=g[1]-g[0];
  await grava(nome,Math.round((dur+0.4)*30),tl=>p.evaluate(([g,t])=>{window.FORCE=g;render(g[0]+t)},[g,Math.min(off+tl,len-0.001)]),`espaço ${dur.toFixed(1).replace('.',',')} s`)}
 // tela final curta (cabe nos últimos espaços do modelo, ~1,6 s): sem oferta, só a frase e a marca
 await p.goto('file://'+path.join(__dirname,'cenas.html')+'?limpo=1&fimcurto=1');await p.waitForTimeout(1200);
 await grava('final-do-comentario-a-venda',Math.round(2.0*30),tl=>p.evaluate(t=>{window.FORCE=null;render(t)},18.37+tl),'últimos espaços, ~1,6 s');
 fs.rmSync(tmp,{recursive:true,force:true});await b.close();})();
