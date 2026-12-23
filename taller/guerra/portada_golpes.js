// node portada.js : portadas de los cortos a partir de una escena sin rótulos. [obra, segundos, línea 1, línea 2, franja, color]
const{chromium}=require('playwright');
const L=[['bancorio','X:at("juguete")+.1','ROBÓ UN BANCO','CON JUGUETES','¡Y ESCAPÓ EN BOTE!','#36d0ff'],
['tren','X:at("en",tI("dete"))+.25','LOS ATRAPÓ','EL MONOPOLY','ROBARON UN TREN','#ffd766']];
(async()=>{const b=await chromium.launch();await Promise.all(L.map(async([o,q,a,z,f,col])=>{const p=await b.newPage();p.on('pageerror',e=>console.log(o,e.message));await p.goto('file:///home/user/mis-videos/corto-'+o+'/obra/index.html');await p.evaluate(()=>document.fonts.load('900 90px Mont'));
const d=await p.evaluate(([q,a,z,f,col])=>{window.PORT=1;const tt=(0,eval)(q.slice(2));let i=SC.length-1;while(i>0&&SC[i][0]-.05>tt)i--;const s=SC[i][1].toString();SC[i][1]=(0,eval)('((tit,sello,flash,golpeC,alarma)=>('+s+'))(()=>{},()=>{},()=>{},()=>{},()=>{})');
t=tt;m=0;const cv=document.getElementById('c');X=cv.getContext('2d');escena(i);
const g=X.createLinearGradient(0,0,0,900);g.addColorStop(0,'rgba(6,6,20,.82)');g.addColorStop(.7,'rgba(6,6,20,.45)');g.addColorStop(1,'rgba(6,6,20,0)');X.fillStyle=g;X.fillRect(0,0,1080,900);
const w=(s,y,M,c)=>{X.font='900 100px Mont';const k=Math.min(M,100*920/X.measureText(s).width);T(s,540,y,k,c,'#0b0714',.24)};w(a,390,190,'#fff');w(z,590,230,col);
G(540,1610,1,()=>{X.font='900 72px Mont';const k=X.measureText(f).width+90;R(-k/2,-66,k,132,26,'#c8281e',12);T(f,0,4,72,'#fff',INK,0)},-.03);
return cv.toDataURL('image/jpeg',.95).slice(23)},[q,a,z,f,col]);require('fs').writeFileSync('/home/user/mis-videos/portadas/'+o+'.jpg',Buffer.from(d,'base64'))}));await b.close()})()
