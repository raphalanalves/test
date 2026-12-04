const {chromium}=require('playwright');
const [dir,...nomes]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();
for(const n of nomes){const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
const erros=[];p.on('console',m=>{if(m.type()==='error')erros.push(m.text())});p.on('requestfailed',r=>erros.push('falhou '+r.url()));
await p.goto('file://'+dir+'/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const med=await p.evaluate(()=>{const o={};const q=s=>document.querySelector(s);const r=e=>e&&e.getBoundingClientRect();
o.fontes=[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+f.weight).join(',');
const f=q('.integra');o.integraTop=Math.round(r(f).top);
const conteudo=[...document.querySelectorAll('.peca > *:not(.integra):not(.grao)')].map(e=>r(e).bottom);o.conteudoFim=Math.round(Math.max(...conteudo));
o.lateral=document.documentElement.scrollWidth-1080;
const ul=q('.integra ul');o.integraLargura=Math.round(ul.scrollWidth)+'/'+Math.round(ul.clientWidth);return o});
console.log(n,JSON.stringify(med),erros.join('|'));
await p.screenshot({path:dir+'/../out/'+n+'.png'});await p.close();}
await b.close();})();
