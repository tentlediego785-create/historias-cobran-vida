const w0=(s,n=0)=>W.filter(w=>w[0].toLowerCase().replace(/[.,!?¡¿…:]/g,'')==s)[n][1];
const at=(s,a=0)=>{const w=W.find(w=>w[1]>=a-.02&&w[0].toLowerCase().replace(/[.,!?¡¿…:]/g,'')==s);if(!w)throw Error('falta '+s+a);return w[1]};
let t=0,m=0;const env=t=>{const i=Math.floor(t*30);return ((ENV[i-1]||0)+(ENV[i]||0)*2+(ENV[i+1]||0))/4};
const FIN=W[W.length-1][2]+.38;
function pop(s,x,y,z,a,c='#fff',r=-.05){const k=back(pr(t,a,.28));if(k>0)G(x,y,k,()=>T(s,0,0,z,c),r+.012*Math.sin(t*4))}
let B2;
function escena(i){const a=i?SC[i][0]-.05:0,b=i<SC.length-1?SC[i+1][0]-.05:FIN;CM={x:0,y:0,z:1,r:0};X.save();SC[i][1](t-a,(t-a)/(b-a),b-a);X.restore();
 const g=X.createRadialGradient(540,880,640,540,960,1240);g.addColorStop(0,'rgba(20,8,20,0)');g.addColorStop(1,'rgba(20,8,20,.55)');X.fillStyle=g;X.fillRect(0,0,1080,1920)}
function cuadroEn(tt){t=tt;m=env(t);const cv=document.getElementById('c');X=cv.getContext('2d');X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.globalCompositeOperation='source-over';
 let i=SC.length-1;while(i>0&&SC[i][0]-.05>t)i--;escena(i);
 // barrido con desenfoque en los cortes
 const D=.15,e0=i?t-(SC[i][0]-.05):9,e1=i<SC.length-1?SC[i+1][0]-.05-t:9;let q=0,s=i%2?1:-1;if(e0<D)q=1-e0/D;else if(e1<.1){q=-(1-e1/.1);s=(i+1)%2?1:-1}
 if(q&&!(SC[i][2]&&q>0)&&!(q<0&&SC[i+1][2])){B2=B2||Object.assign(document.createElement('canvas'),{width:540,height:960});const b=B2.getContext('2d');b.drawImage(cv,0,0,540,960);const A=q*q*(q>0?1:-1)*620*s,n=12;for(let j=0;j<n;j++){X.globalAlpha=1/(j+1);const d=A*(1+(j/n-.5)*.5);X.drawImage(B2,d,0,1080,1920);X.drawImage(B2,d-1080*Math.sign(A),0,1080,1920)}X.globalAlpha=1}
 if(CAP&&t<3){X.globalAlpha=1-pr(t,2.7,.3);R(355,170,370,74,37,'rgba(26,19,48,.85)',0);T(`CAPÍTULO ${CAP}`,540,209,44,'#ffe2a0',INK,0);X.globalAlpha=1}
 const u=SUB.find(s=>t>=s[1]-.03&&t<s[2]-.03);if(u){const k=.82+.18*back(pr(t,u[1]-.03,.13));X.font='900 88px Mont';const z=Math.min(88,88*900/X.measureText(u[0]).width);G(540,1390,k,()=>T(u[0],0,0,z,typeof colSub=='function'?colSub(t):'#fff',INK,.24))}}
const sigue=(lugar,quien,final)=>[w0('sígueme'),(u,k)=>{lugar();camara(k,[0,0,1.02],[0,-10,1.1]);capa(1,()=>G(540,1800,1.65,()=>quien({m,b1:[-120,-420+8*Math.sin(t*5)],b2:[120,-420+8*Math.sin(t*5)],cara:'n'})));G(540,430,back(pr(u,.02,.3)),()=>{const z=1+.03*Math.sin(t*7);X.scale(z,z);R(-370,-105,740,210,34,'#b3261e',15);R(-350,-85,700,170,22,null,6,'#ffd98a');T('SÍGUEME',0,-14,124,'#fff',INK,0);T(final?'para más historias':'para el capítulo '+(CAP+1),0,60,42,'#ffe2a0',INK,0)})}];
