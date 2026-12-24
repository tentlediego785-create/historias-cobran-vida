// portada.js : hace la portada de un video. Se corre en obra/ con: node portada.js dibujo.js salida.jpg
// dibujo.js define PORTADA=()=>{...} y puede usar tituloP(linea1,linea2) y etiquetaP(texto)
const{chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+process.cwd()+'/index.html');await p.evaluate(()=>document.fonts.load('900 90px Mont'));
await p.addScriptTag({content:`const lineaP=(s,y,max,c)=>{X.font='900 '+max+'px Mont';const z=Math.min(max,max*960/X.measureText(s).width);T(s,540,y,z,c,INK,.24)};
const tituloP=(a,b)=>{lineaP(a,400,190,'#fff');lineaP(b,590,230,'#ffd766')};
const etiquetaP=s=>{X.font='900 64px Mont';const w=X.measureText(s).width+90;R(540-w/2,1420,w,120,60,'#b3261e',13);T(s,540,1483,64,'#ffe2a0',INK,0)};`+fs.readFileSync(process.argv[2],'utf8')});
const r=await p.evaluate(()=>{t=1;m=0;const cv=document.getElementById('c');X=cv.getContext('2d');X.setTransform(1,0,0,1,0,0);CM={x:0,y:0,z:1,r:0};PORTADA();return cv.toDataURL('image/jpeg',.95)});fs.writeFileSync(process.argv[3],Buffer.from(r.split(',')[1],'base64'));await b.close()})()
