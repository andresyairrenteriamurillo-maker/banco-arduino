// Imagen «Así queda armado» de cada proyecto para el libro: node cap_armado.js  (primero export.py y embed_armado.py)
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const D=__dirname,P=['proyectos_libro.json','proyectos_sin_arduino.json'].flatMap(f=>JSON.parse(fs.readFileSync(path.join(D,f),'utf8')));
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();
await p.goto('file://'+(process.argv[2]||path.join(D,'..','index.html')));await p.waitForTimeout(2500);
for(let i=0;i<P.length;i++){const u=await p.evaluate(t=>{const u=window.__bancoArm.image(t,1000,620);if(!u.startsWith('data:'))return u;return new Promise(ok=>{const m=new Image();m.onload=()=>{const c=document.createElement('canvas');c.width=m.width;c.height=m.height;const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);x.drawImage(m,0,0);ok(c.toDataURL('image/png'))};m.src=u})},P[i].titulo);
if(!u.startsWith('data:')){console.log('MAL',i,P[i].titulo,u);continue}fs.writeFileSync(path.join(D,'img',`p${i}_arm.png`),Buffer.from(u.split(',')[1],'base64'));}
console.log('armados',P.length);await b.close()})();
