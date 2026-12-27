// 실행: node render.js  → ../images/*.png, ../카카오톡스토어_운영매뉴얼_노노스.pdf
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:900},deviceScaleFactor:+(process.env.S||2)});
await p.goto('file://'+path.join(__dirname,'manual.html'));await p.waitForFunction(()=>window.fit);
const bad=await p.evaluate(()=>{const o=[];document.querySelectorAll('.pg').forEach((g,i)=>{const G=g.getBoundingClientRect();const lim=G.top+900-44;
 g.querySelectorAll('.bd *').forEach(e=>{const r=e.getBoundingClientRect();if(r.height&&(r.bottom>lim+1||r.right>G.left+1553))o.push([i,g.dataset.name,e.className||e.tagName,Math.round(r.bottom-lim),Math.round(r.right-G.left-1552)])});
 g.querySelectorAll('.mk,.st,.cd,.mb,.r,.r>.ct,.in,h1').forEach(e=>{if(e.scrollHeight>e.clientHeight+2||e.scrollWidth>e.clientWidth+2)o.push([i,g.dataset.name,'CLIP '+(e.className||e.tagName),e.scrollHeight-e.clientHeight,e.scrollWidth-e.clientWidth,e.textContent.slice(0,20)])});
});const s={};return o.filter(x=>{const k=x[0]+x[2];if(s[k])return false;return s[k]=1})});
console.log(JSON.stringify(bad).replace(/\],\[/g,'],\n['));
const d=path.join(__dirname,'..','images');fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d);
const g=await p.$$('.pg');for(let i=0;i<g.length;i++){const n=await g[i].getAttribute('data-name');await g[i].screenshot({path:path.join(d,String(i).padStart(2,'0')+'_'+n+'.png')})}
await p.pdf({path:path.join(__dirname,'..','카카오톡스토어_운영매뉴얼_노노스.pdf'),width:'1600px',height:'900px',printBackground:true});await b.close()})()
