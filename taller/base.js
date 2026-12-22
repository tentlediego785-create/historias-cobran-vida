const w0=(s,n=0)=>{const l=W.filter(w=>w[0].toLowerCase().replace(/[.,!?¡¿…]/g,'')==s);return l[n][1]};
const at=(s,a)=>{const w=W.find(w=>w[1]>=a&&w[0].toLowerCase().replace(/[.,!?¡¿…:]/g,'')==s);if(!w)throw Error('falta '+s+a);return w[1]};
const FINH=W.find(w=>w[0]=='Sígueme')[1];
let t=0,m=0;const env=t=>{const i=Math.floor(t*30);return ((ENV[i-1]||0)+(ENV[i]||0)*2+(ENV[i+1]||0))/4};
function cam(x,y,z,r,fn){X.save();X.translate(540,960);X.rotate(r||0);X.scale(z,z);X.translate(-x,-y);fn();X.restore()}
function noche(a=.55,luces=[]){X.save();X.globalCompositeOperation='multiply';X.globalAlpha=a*.75;X.fillStyle='#2a2f7a';X.fillRect(0,0,1080,1920);X.restore();luces.forEach(l=>glow(...l))}
function rayos(c1,c2,cx=540,cy=860){X.fillStyle=c1;X.fillRect(0,0,1080,1920);X.save();X.translate(cx,cy);X.rotate(t*.12);X.fillStyle=c2;for(let i=0;i<14;i++){X.rotate(TAU/14);X.beginPath();X.moveTo(0,0);X.lineTo(1700,-190);X.lineTo(1700,190);X.fill()}X.restore();glow(cx,cy,900,'#fff',.25)}
function pop(s,x,y,z,a,c='#ffd23f',r=-.05){const k=back(pr(t,a,.3));if(k>0)G(x,y,k,()=>T(s,0,0,z,c),r+.012*Math.sin(t*4))}
function piso(u){X.fillStyle='#4a4f9c';X.fillRect(0,0,1080,1920);X.strokeStyle='#2c306f';X.lineWidth=10;X.save();X.translate(0,u*46);for(let i=-1;i<9;i++){X.beginPath();X.moveTo(0,i*270);X.lineTo(1080,i*270);X.stroke()}for(const x of[0,270,540,810,1080]){X.beginPath();X.moveTo(x,-100);X.lineTo(x,2100);X.stroke()}X.restore()}
function luz(x,y,r,a=.78){X.save();const g=X.createRadialGradient(x,y,r*.55,x,y,r);g.addColorStop(0,'rgba(6,6,34,0)');g.addColorStop(1,`rgba(6,6,34,${a})`);X.fillStyle=g;X.fillRect(0,0,1080,1920);X.restore();glow(x,y,r,'#ffe9a0',.35)}
const FIN=W[W.length-1][2]+.35;
const CLAVE=/3|mil|callada|robó|hablar|piedra|ronca|chicle|profesional|doce|luces|pasos|fría|clic|puertita|jaguar|jade|abuela|nietos|voz|huellas|mojadas|ninguna|salía|Sígueme|ladrón|valiente|Mentira|discoteca|toneladas|momia|agua|gritó|silencio|Nahil|secreto|pueblo|promesa|romper|lluvia|miedo|pescado|barro|río|siglos|raro|Beto|nariz|barriga|chisme|familia|patitos|boca|cuídala|saltó|pared|cara|queda|vergüenza|café|ojos/i;
function cuadroEn(tt){t=tt;m=env(t);X=document.getElementById('c').getContext('2d');X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.globalCompositeOperation='source-over';
 let i=SC.length-1;while(i>0&&SC[i][0]-.04>t)i--;const a=i?SC[i][0]-.04:0,b=i<SC.length-1?SC[i+1][0]-.04:FIN;X.save();SC[i][1](t-a,b-a);X.restore();
 const g=X.createRadialGradient(540,900,700,540,960,1250);g.addColorStop(0,'rgba(10,5,40,0)');g.addColorStop(1,'rgba(10,5,40,.45)');X.fillStyle=g;X.fillRect(0,0,1080,1920);
 if(t<3.2){X.globalAlpha=1-pr(t,2.9,.3);R(330,120,420,84,42,'#ffd23f',12);T(`CAPÍTULO ${CAP}`,540,164,50,INK,INK,0);X.globalAlpha=1}
 const s=SUB.find(s=>t>=s[1]-.03&&t<s[2]-.03);if(s){const k=.8+.2*back(pr(t,s[1]-.03,.14));X.font='900 92px Mont';const z=Math.min(92,92*900/X.measureText(s[0]).width);G(520,1430,k,()=>T(s[0],0,0,z,CLAVE.test(s[0])?'#ffd23f':'#fff',INK,.24))}
}
const FINAL=[FINH,(u,d)=>{rayos('#ff5a5f','#ff7a59');cam(540,960,1.02+u*.02,.02*Math.sin(t*3),()=>G(540,1010,1.02,()=>cabeza(t,{m,ceja:.5+.3*Math.sin(t*4),lx:.2*Math.sin(t*2)})));G(540,300,back(pr(u,.02,.3)),()=>{const z=1+.03*Math.sin(t*7);X.scale(z,z);R(-330,-86,660,172,86,'#fff',18);T('SÍGUEME',56,4,92,'#e2304a',INK,0);C(-256,0,42,42,'#e2304a',12);L([-276,0,-236,0],'#fff',12);L([-256,-20,-256,20],'#fff',12)});if(u>1)G(540,455,back(pr(u,1,.3)),()=>T(CAP<5?`Capítulo ${CAP+1}, muy pronto`:'¡Fin de la historia!',0,0,62,'#ffd23f'))}];
