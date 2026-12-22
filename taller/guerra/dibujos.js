// ===== cámara con profundidad: capa(k) k<1 lejos, k>1 cerca
let CM={x:0,y:0,z:1,r:0};
function capa(k,fn){X.save();X.translate(540,960);X.rotate(CM.r);const z=1+(CM.z-1)*k;X.scale(z,z);X.translate(-540-CM.x*k,-960-CM.y*k);fn();X.restore()}
const camara=(k,a,b)=>{const e=k<.5?2*k*k:1-2*(1-k)*(1-k),q=lerp(k,e,.5);CM={x:lerp(a[0],b[0],q)+5*Math.sin(t*1.3),y:lerp(a[1],b[1],q)+5*Math.sin(t*1.7+1),z:lerp(a[2],b[2],q),r:lerp(a[3]||0,b[3]||0,q)}};
const fondo=(...c)=>{X.fillStyle=lin(0,1920,...c);X.fillRect(0,0,1080,1920)};
function haz(x,y,w,h,inc,c='#ffe9b0',a=.25){X.save();X.globalCompositeOperation='screen';X.globalAlpha=a;const g=X.createLinearGradient(x,y,x+inc,y+h);g.addColorStop(0,c);g.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=g;X.beginPath();X.moveTo(x,y);X.lineTo(x+w,y);X.lineTo(x+w*1.7+inc,y+h);X.lineTo(x+inc-w*.4,y+h);X.fill();X.restore()}
function polvo(n=22,c='#fff3cf',a=.5){for(let i=0;i<n;i++){const x=(rnd(i)*1200+t*14*(rnd(i+2)-.3)+1200)%1200-60,y=(rnd(i+9)*1900-t*22*(.4+rnd(i+4))+4000)%1950;X.globalAlpha=a*(.4+.6*Math.abs(Math.sin(t+i)));C(x,y,3+3*rnd(i+1),3+3*rnd(i+1),c,0)}X.globalAlpha=1}
function nieve(n=60,v=170){for(let i=0;i<n;i++){const s=.5+rnd(i+3);C((rnd(i)*1200+30*Math.sin(t+i)+t*30*s)%1200-60,(rnd(i+8)*2000+t*v*s)%2000-40,4+5*s*rnd(i+5),4+5*s*rnd(i+5),'rgba(255,255,255,.85)',0)}}
function llovizna(n=70,a=.35){for(let i=0;i<n;i++){const y=(rnd(i)*2100+t*1500*(.8+rnd(i+3)*.4))%2100-90,x=rnd(i+8)*1200;L([x,y,x-14,y+62],`rgba(220,232,245,${a})`,4)}}
function ladrillos(x,y,w,h,c1,c2,n=60,seed=0){R(x,y,w,h,0,c1,0);for(let i=0;i<n;i++){const a=x+rnd(i+seed)*(w-60),b=y+Math.floor(rnd(i+seed+50)*(h-24)/30)*30;R(a,b+4,44+14*rnd(i),22,5,c2,0)}}
function nube(x,y,s,c){G(x,y,s,()=>{C(-90,10,90,50,c,0);C(0,-30,110,80,c,0);C(100,6,100,56,c,0);C(20,30,190,40,c,0)})}
function humo(x,y,s,c='#7d7a86',n=6,v=.22){for(let i=0;i<n;i++){const k=(t*v+i/n)%1;X.globalAlpha=.75*(1-k);C(x+k*150*s+16*Math.sin(i*3+t),y-k*420*s,(34+90*k)*s,(30+76*k)*s,c,0)}X.globalAlpha=1}
// ===== muñeco: pies en 0,0; alto ~520
function mu(o={}){o={piel:'#f4d3b4',ropa:'#5b6b8c',pant:'#3b3340',cara:'n',m:0,lx:0,b1:[-104,-150],b2:[104,-150],paso:null,bot:3,ancho:1,ini:0,gira:0,...o};
 const T0=t+o.ini,res=5*Math.sin(T0*2.6),pa=o.paso==null?0:Math.sin(o.paso)*40,sal=o.paso==null?0:-Math.abs(Math.sin(o.paso))*9,w=74*o.ancho;
 X.save();X.globalAlpha*=.3;C(0,4,118,18,'#000',0);X.restore();
 for(const s of[-1,1]){const q=[s*28,-118+sal,s*30+s*pa*.3,-60,s*28+s*pa,-14];L(q,INK,30);L(q,o.pant,15);C(s*36+s*pa,-8,32,15,o.zap||'#2a1c18',8)}
 X.save();X.translate(0,sal);if(o.atras)o.atras();
 P(`M-44 -272C-${w} -262 -${w+10} -124 -${w-10} -106Q0 -88 ${w-10} -106C${w+10} -124 ${w} -262 44 -272Z`,o.ropa,10);
 X.save();X.clip(new Path2D(`M-44 -272C-${w} -262 -${w+10} -124 -${w-10} -106Q0 -88 ${w-10} -106C${w+10} -124 ${w} -262 44 -272Z`));P(`M${w*.35} -290Q${w*.6} -170 ${w*.2} -80H120V-290Z`,'rgba(20,8,40,.18)',0);if(o.det)o.det();X.restore();
 for(let i=0;i<o.bot;i++)C(0,-222+i*36,6,6,'#ffd98a',4);
 if(o.cuello)o.cuello();
 for(const[b,s]of[[o.b1,-1],[o.b2,1]]){const q=[s*48,-238,(s*48+b[0])/2+s*26,(b[1]-238)/2+26,b[0],b[1]];L(q,INK,32);L(q,o.manga||o.ropa,17);C(b[0],b[1],18,18,o.piel,8)}
 G(0,-368+res*.6,1,()=>{const c=o.cara;C(0,0,116,108,o.piel,11);
  X.save();const e=new Path2D();e.ellipse(0,0,111,103,0,0,TAU);X.clip(e);P('M40 -120Q150 0 20 120H140V-120Z','rgba(60,20,50,.13)',0);X.restore();
  if(!o.serio){C(-64,30,20,13,'rgba(235,90,80,.35)',0);C(64,30,20,13,'rgba(235,90,80,.35)',0)}
  const par=((T0*1.01)%3.3)<.12,l=o.lx*14;
  for(const s of[-1,1]){const x=s*42+l;
   if(c=='feliz')P(`M${x-19} 2Q${x} -22 ${x+19} 2`,null,9);else if(par||c=='duerme')L([x-17,0,x+17,0],INK,9);
   else if(c=='susto'){C(x,-6,27,30,'#fff',8);C(x+l*.4,-4,8,8,INK,0)}else{C(x,-4,11,15,INK,0);C(x+4,-9,4,5,'#fff',0)}
   const d=c=='enojo'?[-14,10]:c=='triste'||c=='susto'?[12,-10]:[0,0],yb=c=='susto'?-58:-40-(o.ceja||0)*10;L([x+s*24,yb+d[0],x-s*20,yb+d[1]],o.pelo||INK,10)}
  const m=o.m;
  if(m>.14)P(`M${l-26} 46Q${l} ${42} ${l+26} 46Q${l+24} ${54+42*m} ${l} ${56+44*m}Q${l-24} ${54+42*m} ${l-26} 46Z`,'#7a1f2b',8);
  else if(c=='feliz')P(`M${l-36} 38Q${l} 50 ${l+36} 38Q${l+26} 78 ${l} 78Q${l-26} 78 ${l-36} 38Z`,'#7a1f2b',8);
  else if(c=='susto')C(l,58,17,20,'#7a1f2b',8);else if(c=='triste'||c=='enojo')P(`M${l-28} 62Q${l} 40 ${l+28} 62`,null,9);else P(`M${l-24} 52Q${l} 62 ${l+24} 52`,null,9);
  if(o.bigote)o.bigote(l);if(o.cabeza)o.cabeza(l)},o.gira+.02*Math.sin(T0*1.9));X.restore()}
// ----- pelos y gorros
const pelo=(c,f)=>()=>{P('M-116 -8C-134 -128 -60 -140 0 -134C70 -142 134 -120 116 -8C100 -60 70 -78 20 -76C-40 -62 -96 -70 -116 -8Z',c,10);if(f)f()};
const chistera=(c='#2c2f3d',b='#8a2b34')=>()=>{P('M-76 -76L-84 -236Q0 -254 84 -236L76 -76Z',c,10);P('M-80 -112Q0 -94 80 -112L77 -78Q0 -60 -77 -78Z',b,8);P('M-138 -72Q0 -34 138 -72Q120 -104 0 -92Q-120 -104 -138 -72Z',c,10)};
const gorra=(c='#7a5a3c')=>()=>{P('M-122 -44C-140 -150 130 -160 122 -48Q0 -84 -122 -44Z',c,10);P('M-126 -40Q-20 -84 66 -58Q10 -20 -120 -24Z',c,10);C(0,-126,10,7,c,6)};
const casco=c=>()=>{P('M-104 -44C-104 -160 104 -160 104 -44L142 -14Q120 -2 98 -26Q0 -60 -98 -26Q-120 -2 -142 -14Z',c,10);P('M-60 -112Q-30 -132 10 -128',null,8,'rgba(255,255,255,.35)')};
const cascoF=c=>()=>{P('M-104 -40C-104 -156 104 -156 104 -40Z',c,10);P('M-26 -124Q0 -166 26 -124Q14 -90 0 -86Q-14 -90 -26 -124Z',c,8);P('M-140 -28Q0 -72 140 -28Q120 -52 100 -58Q0 -84 -100 -58Q-120 -52 -140 -28Z',c,10)};
const panuelo=c=>()=>{P('M-112 40C-150 -120 -60 -138 0 -136C60 -138 150 -120 112 40C104 -40 60 -72 0 -72C-60 -72 -104 -40 -112 40Z',c,10)};
const mostacho=(c='#4a3020')=>l=>P(`M${l} 26C${l-24} 12 ${l-52} 24 ${l-62} 44C${l-36} 48 ${l-14} 48 ${l} 38C${l+14} 48 ${l+36} 48 ${l+62} 44C${l+52} 24 ${l+24} 12 ${l} 26Z`,c,7);
const delantal=()=>{P('M-50 -230H50L64 -90H-64Z','#fbf3e2',7)};
const correas=()=>{P('M-60 -272L60 -120M-90 -130H90',null,14,'#5c3f28')};
const corbata=(c='#8a2b34')=>()=>{P('M-30 -276L0 -250L30 -276L20 -262L0 -236L-20 -262Z','#fff',7);P('M0 -252L-13 -238L0 -180L13 -238Z',c,6)};
const aleman=o=>mu({ropa:'#7f8a74',pant:'#666f5e',bot:3,det:correas,cabeza:casco('#5e6a5c'),...o});
const frances=o=>mu({ropa:'#6f93bd',pant:'#5c7ca3',det:correas,cabeza:cascoF('#5f86b3'),bigote:mostacho(),...o});
const belga=o=>mu({ropa:'#b09a63',pant:'#947f4e',det:correas,cabeza:cascoF('#9c8650'),...o});
const panadero=o=>mu({ropa:'#e9e2d2',pant:'#6b5a4a',bot:0,ancho:1.25,det:delantal,bigote:mostacho('#6b4326'),cabeza(){P('M-84 -66C-150 -130 -90 -210 -34 -176C-10 -226 60 -216 60 -172C120 -200 150 -110 84 -66Z','#fff',10);P('M-88 -84Q0 -56 88 -84L84 -48Q0 -24 -84 -48Z','#f1ead9',9)},...o});
const senor=o=>mu({ropa:'#6b4a3a',pant:'#3f3a48',cuello:corbata('#2e6b62'),cabeza:gorra(),...o});
const senora=o=>mu({ropa:'#a0506a',pant:'#f4d3b4',bot:0,det(){P('M-90 -150H90V-60H-90Z','#f2e6d2',7)},cabeza:panuelo('#d9a441'),...o});
const jefe=(c,h,b)=>o=>mu({ropa:c,pant:'#25232e',cuello:corbata('#25232e'),cabeza:h,bigote:b,ancho:1.1,...o});
const jefe1=jefe('#3a3d52',pelo('#e9e6e0'),mostacho('#f1efe9')),jefe2=jefe('#4a3b46',chistera(),null),jefe3=jefe('#3e4d49',pelo('#8d8a88'),mostacho('#8d8a88'));
const nino=(c,h)=>o=>mu({ropa:c,pant:'#5a4634',bot:2,cabeza:h,...o});
const nin1=nino('#c8503c',pelo('#7a4a24')),nin2=nino('#3f7f8c',gorra('#4c5a78')),nin3=nino('#d79a3a',()=>{pelo('#c98a3a')();P('M-112 0Q-160 40 -130 90M112 0Q160 40 130 90',null,30);P('M-112 0Q-160 40 -130 90M112 0Q160 40 130 90',null,16,'#c98a3a')});
// el orador: siempre serio, sin símbolos
const orador=o=>mu({serio:1,piel:'#e9cdb5',ropa:'#3a332e',pant:'#26221f',cuello:corbata('#1c1a1a'),bot:2,cara:'enojo',bigote:l=>R(l-15,16,30,24,5,'#1d1512',4),cabeza(){P('M-114 6C-136 -120 -50 -142 30 -132C120 -128 132 -60 114 0C104 -40 92 -66 66 -80C40 -30 -40 -18 -96 -34Q-110 -20 -114 6Z','#1d1512',10)},...o});
function sombra(){const g=X.createRadialGradient(540,880,120,540,880,620);g.addColorStop(0,'rgba(24,14,34,.95)');g.addColorStop(.55,'rgba(24,14,34,.8)');g.addColorStop(1,'rgba(24,14,34,0)');X.fillStyle=g;X.fillRect(-200,200,1500,1400)}
// ===== objetos
function pan(s=1,mecha=-1){G(0,0,s,()=>{X.save();X.globalAlpha*=.3;C(0,96,230,20,'#000',0);X.restore();P('M-230 40C-250 -90 -120 -120 0 -120C120 -120 250 -90 230 40Q220 92 140 92H-140Q-220 92 -230 40Z',lin(-120,92,'#f0ac55','#c9762f','#96501f'),13);
 for(const x of[-120,-20,80])P(`M${x-20} 10Q${x-10} -70 ${x+52} -88Q${x+48} -20 ${x-20} 10Z`,'#ffdf9c',7,'#8a4a1c');P('M-190 -20Q-170 -70 -120 -90',null,10,'rgba(255,255,255,.45)');
 if(mecha>=0){const p=[210,-60,300,-190,lerp(330,240,mecha),lerp(-230,-90,mecha)];L(p,INK,20);L(p,'#d9c7a0',9);const x=p[4],y=p[5];glow(x,y,200,'#ffb53d',.9);for(let i=0;i<9;i++){const a=i*TAU/9+t*9,r=44+34*Math.abs(Math.sin(t*17+i*2));L([x,y,x+Math.cos(a)*r,y+Math.sin(a)*r],i%2?'#fff2a8':'#ff9a2e',9)}C(x,y,17,17,'#fff',0)}})}
function cartel(txt,sub,w=560,c='#fff8e6',tc='#b3261e'){R(-w/2,-100,w,200,18,c,13);X.strokeStyle='#d8c398';X.lineWidth=5;X.strokeRect(-w/2+18,-82,w-36,164);X.font='900 100px Mont';const z=Math.min(110,100*(w-80)/X.measureText(txt).width);T(txt,0,sub?-18:4,z,tc,INK,0);if(sub)T(sub,0,52,38,INK,INK,0)}
function anio(s,a,y=300){const k=back(pr(t,a,.3));if(k>0)G(540,y,k,()=>{R(-190,-80,380,160,16,'#7a2a2a',12);R(-172,-62,344,124,8,null,5,'#f0cf8a');X.font='900 112px Mont';T(s,0,4,Math.min(112,112*318/X.measureText(s).width),'#ffe9b8',INK,.08)},-.03+.012*Math.sin(t*3))}
function billete(s=1,v='1000',c='#c7d3a6'){G(0,0,s,()=>{R(-110,-58,220,116,8,c,8);R(-96,-44,192,88,5,null,4,'#6d7d52');C(-52,0,28,33,'#e7edcf',4,'#6d7d52');P('M-66 24Q-52 0 -38 24M-52 -16v.1',null,16,'#6d7d52');T(v,34,-4,42,'#3e4b2b',INK,0);T('MARK',34,28,20,'#3e4b2b',INK,0)})}
function fajo(c='#c7d3a6'){R(-64,-20,128,40,5,c,7);P('M-58 -6H58M-58 7H58',null,3,'#7d8c60');R(-16,-20,32,40,0,'#d9694a',5)}
function volando(n,a,sp=1,s=.55){for(let i=0;i<n;i++){const k=((t-a)*.42*sp*(.7+.6*rnd(i))+rnd(i+20));if(k<0)continue;const q=k%1;G(rnd(i+4)*1160-40+70*Math.sin(t*2+i),lerp(-120,2050,q),s*(.7+.7*rnd(i+7)),()=>billete(1,['100','1000','1 000 000'][i%3].length>4?'1 Mio':['100','1000'][i%2],i%2?'#c7d3a6':'#d9c49c'),t*1.5*(rnd(i)-.5)+i,Math.cos(t*4+i*2))}}
const cuento=(v,d=0)=>Math.round(v).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.');
function moneda(x,y,s=1){G(x,y,s,()=>{C(0,0,70,24,'#b9811c',8);C(0,-10,70,24,'#ffcf4a',8);C(0,-10,48,14,null,4,'#c78f22')})}
function carretilla(){L([-150,-90,150,-70],INK,20);P('M-120 -210L-70 -80H110L160 -210Z','#a9713f',11);P('M-104 -170H146M-90 -130H130',null,5,'#7a4d28');L([-120,-190,-270,-240],INK,24);L([-120,-190,-270,-240],'#a9713f',11);C(120,-46,48,48,'#5c3f28',11);C(120,-46,12,12,'#d9c49c',6);for(let i=0;i<4;i++)L([120,-46,120+40*Math.cos(t*7+i*TAU/4),-46+40*Math.sin(t*7+i*TAU/4)],INK,6);L([-70,-80,-90,-6],INK,16);
 for(let r=0;r<4;r++)for(let i=0;i<5-r;i++)G(-90+i*58+r*29,-222-r*38,.62,()=>fajo(i%2?'#c7d3a6':'#d9c49c'),(rnd(i+r*7)-.5)*.3)}
// ===== lugares
function panaderia(o={}){fondo('#6e3f27','#a8683d','#5a3321');
 capa(.5,()=>{X.fillStyle=lin(-200,1500,'#8a5430','#d59a5c','#a3683c');X.fillRect(-500,-400,2100,2100);for(let i=-3;i<12;i++)L([i*150,-400,i*150,1500],'rgba(70,35,15,.3)',7);
  // ventana
  R(660,220,330,480,10,'#5a3420',14);R(690,250,270,420,4,lin(250,670,'#cfe4ea','#f4dcae'),8);P('M825 250V670M690 450H960',null,12,'#5a3420');nube(780,360,.4,'#fff');
  // estantes con panes
  for(let r=0;r<3;r++){const y=420+r*230;for(let i=0;i<4;i++)G(80+i*145,y-44,.27,()=>pan(1));R(-60,y,660,26,4,'#6b3f22',9);P(`M20 ${y+26}v44M500 ${y+26}v44`,null,12,'#4b2a16')}
  G(300,210,1,()=>{R(-230,-56,460,112,12,'#3c5a4a',11);T('BÄCKEREI',0,3,68,'#ffe2a0',INK,0)})});
 capa(.7,()=>{L([540,-400,540,60],INK,8);P('M450 130Q460 40 540 40Q620 40 630 130Z','#2f4a40',11);glow(540,150,520,'#ffd58a',.6)});haz(690,250,270,1300,-520,'#ffe9b0',.3);
 capa(.85,()=>{X.fillStyle=lin(1250,1900,'#7a4a2a','#4a2a18');X.fillRect(-500,1260,2100,1200);L([-500,1260,1600,1260],INK,9);for(let i=-6;i<16;i++)L([540+(i-4)*150,1260,540+(i-4)*330,2300],'rgba(40,18,8,.45)',6)})}
function mostrador(y=1330){R(-500,y,2100,70,8,lin(y,y+70,'#c98a4e','#a0683a'),12);R(-460,y+70,2020,900,0,lin(y+70,y+600,'#8a5430','#5a331d'),12);for(let i=0;i<6;i++)R(-420+i*340,y+120,290,380,10,null,9,'#4b2a16')}
function trinchera(o={}){fondo('#4d5468','#a98a80','#d9a67a');capa(.2,()=>{glow(760,640,560,'#ffd9a0',.75);C(760,640,84,84,'#ffe9c4',0);for(let i=0;i<6;i++)nube(i*300-200+t*7,220+130*rnd(i),1.1+.6*rnd(i+3),i%2?'rgba(70,70,92,.5)':'rgba(205,160,150,.4)')});
 capa(.45,()=>{P('M-600 1000Q-200 860 160 930T800 880T1700 960V2400H-600Z','#7a6a66',0);for(let i=0;i<8;i++){const x=i*210-250,h=170+120*rnd(i);L([x,960,x+14,960-h],'#4b3f42',18);L([x+8,960-h*.5,x+60,960-h*.8],'#4b3f42',9);L([x+8,960-h*.65,x-46,960-h*.95],'#4b3f42',8)}humo(180,930,1,'#6a6470');humo(930,920,.8,'#6a6470')});
 capa(.75,()=>{P('M-600 1130Q0 1030 540 1110T1700 1080V2500H-600Z',lin(1080,1700,'#6e5a48','#463629'),9);for(let i=0;i<9;i++){const x=i*180-340;L([x,1160,x+20,1010],INK,18);L([x,1160,x+20,1010],'#6b4a30',8)}for(const y of[1036,1080,1120]){const p=new Path2D();for(let x=-400;x<1500;x+=26)p[x==-400?'moveTo':'lineTo'](x,y+10*Math.sin(x*.09+y));P(p,null,6,'#2b2630')}for(let i=0;i<26;i++){const x=i*70-350,y=1080+8*Math.sin(i);P(`M${x-10} ${y-10}l20 20M${x+10} ${y-10}l-20 20`,null,5,'#2b2630')}});
 capa(.95,()=>{P('M-600 1330Q300 1280 1700 1330V2600H-600Z',lin(1300,1900,'#54422f','#2e2219'),10)})}
function sacos(y=1720){for(let r=0;r<3;r++)for(let i=-3;i<9;i++)G(i*190+(r%2)*95,y+r*82,1,()=>{P('M-92 30Q-104 -36 -60 -40H60Q104 -36 92 30Q0 48 -92 30Z',(i+r)%2?'#a58f64':'#97815a',10);P('M-50 -26Q0 -16 50 -26',null,5,'#6d5a3a')})}
function versalles(){fondo('#e8d3a0','#c99f5a','#8a5f36');
 capa(.6,()=>{const V=[540,860];const q=(x,y,k)=>[lerp(x,V[0],k),lerp(y,V[1],k)],Q=(a,b,c,d,f,w=9)=>P(`M${a}L${b}L${c}L${d}Z`,f,w);
  // techo
  Q([-600,-700],[1680,-700],q(1680,-300,.86),q(-600,-300,.86),lin(-700,800,'#7d5a86','#d9a27a'),0);for(let i=0;i<5;i++){const k=.12+i*.17;const a=q(-600,-250,k),b=q(1680,-250,k);P(`M${a[0]} ${a[1]}Q540 ${a[1]-520*(1-k)} ${b[0]} ${b[1]}`,null,34*(1-k)+6,INK);P(`M${a[0]} ${a[1]}Q540 ${a[1]-520*(1-k)} ${b[0]} ${b[1]}`,null,22*(1-k)+3,'#f0c65e')}
  // paredes
  Q([-600,-260],q(-600,-260,.86),q(-600,1500,.86),[-600,1500],lin(-200,1500,'#f3e2ba','#d8b478'));Q([1680,-260],q(1680,-260,.86),q(1680,1500,.86),[1680,1500],lin(-200,1500,'#ecd6a6','#c99f62'));
  // suelo
  Q([-600,1500],q(-600,1500,.86),q(1680,1500,.86),[1680,1500],'#a86a3a');P('M-600 1500H1680V2600H-600Z','#a86a3a',0);for(let i=0;i<13;i++){const a=[-1100+i*270,2500],b=q(-600+i*190,1500,.86);L([...a,...b],'rgba(70,30,10,.45)',7)}for(let i=0;i<9;i++){const y=lerp(960,2500,Math.pow(i/9,2.2));L([-900,y,2000,y],'rgba(70,30,10,.35)',6)}
  // fondo de la sala
  R(q(-600,0,.86)[0],620,q(1680,0,.86)[0]-q(-600,0,.86)[0],330,0,'#e6c98a',8);P('M490 945V770Q540 700 590 770V945Z','#fdf4d8',8);
  for(let i=0;i<4;i++){const k0=.1+i*.2,k1=k0+.13;for(const[s,f]of[[-600,'#cdeaf5'],[1680,'#bcd3d6']]){const a=q(s,1240,k0),b=q(s,150,k0),c=q(s,150,k1),d=q(s,1240,k1),mx=(b[0]+c[0])/2,my=Math.min(b[1],c[1]);P(`M${a}L${b}Q${mx} ${my-240*(1-k0)} ${c}L${d}Z`,INK,26*(1-k0));P(`M${a}L${b}Q${mx} ${my-240*(1-k0)} ${c}L${d}Z`,f,14*(1-k0),'#e9bd52');L([(a[0]+d[0])/2,(a[1]+d[1])/2,mx,my-90*(1-k0)],'#e9bd52',7*(1-k0))}}
 });
 for(let i=0;i<4;i++)haz(-160+i*70,420+i*60,130-i*20,1200-i*160,420,'#fff6cf',.22);
 capa(.75,()=>{for(const[x,y,s]of[[540,560,.45],[250,400,.8],[830,400,.8]])G(x,y,s,()=>{L([0,-900,0,-100],INK,8);P('M-130 0Q0 100 130 0L90 -30H-90Z','#f0c65e',9);P('M-80 -70Q0 -20 80 -70L50 -96H-50Z','#f0c65e',9);for(let j=-2;j<3;j++){R(j*56-7,-44-(j%2?0:10),14,40,3,'#fff8e0',5);glow(j*56,-60,70,'#ffdf8a',.9)}for(let j=-3;j<4;j++)P(`M${j*34} ${46-Math.abs(j)*10}l-9 24l9 14l9 -14Z`,'#d6f0ff',4)})})}
function mesa(y=1420){P(`M60 ${y}H1020L1110 ${y+110}H-30Z`,'#2f5a4a',12);P(`M-30 ${y+110}H1110V${y+430}Q1000 ${y+380} 890 ${y+430}T660 ${y+430}T430 ${y+430}T200 ${y+430}T-30 ${y+430}Z`,'#274c3f',12);P(`M-30 ${y+400}Q90 ${y+360} 200 ${y+410}T430 ${y+410}T660 ${y+410}T890 ${y+410}T1110 ${y+400}`,null,10,'#f0c65e')}
function palacio(){fondo('#7fb9dc','#cfe6e8','#f3e2bd');capa(.2,()=>{for(let i=0;i<5;i++)nube(i*330-200+t*9,260+140*rnd(i),1.2,'rgba(255,255,255,.85)')});
 capa(.5,()=>{R(-500,640,2100,520,0,lin(640,1160,'#f1dcae','#d6b27a'),11);P('M-500 640L-460 560H1560L1600 640Z','#6b7f94',11);R(300,520,480,640,0,'#f6e5bd',11);P('M280 520L540 400L800 520Z','#efd6a0',11);C(540,474,26,26,'#e9bd52',7);for(let i=-3;i<11;i++){const x=i*140+10;if(x>230&&x<760)continue;for(const y of[700,930])P(`M${x} ${y+170}V${y+40}Q${x+40} ${y-20} ${x+80} ${y+40}V${y+170}Z`,'#54748f',8)}for(let i=0;i<3;i++)for(const y of[600,860])P(`M${345+i*140} ${y+210}V${y+50}Q${395+i*140} ${y-20} ${445+i*140} ${y+50}V${y+210}Z`,'#54748f',8);R(-500,1140,2100,30,0,'#e9bd52',8)});
 capa(.75,()=>{X.fillStyle=lin(1160,1900,'#d9c08c','#a9854f');X.fillRect(-500,1165,2100,1200);for(let i=0;i<4;i++)for(const s of[-1,1])G(540+s*(330+i*90),1260+i*130,.8+i*.3,()=>P('M0 -190L70 0H-70Z','#3f7a4c',9))});
 capa(1.3,()=>{for(const s of[-1,1]){for(let i=0;i<5;i++){const x=540+s*(250+i*80);L([x,1130,x,2000],INK,22);L([x,1130,x,2000],'#e0ae3e',11);P(`M${x} 1070L${x+18} 1130H${x-18}Z`,'#ffd766',7)}L([540+s*230,1230,540+s*900,1230],INK,24);L([540+s*230,1230,540+s*900,1230],'#e0ae3e',12)}})}
function mapa(o={}){fondo('#2f6b8a','#3f87a3','#24546f');const q=o.q||0;
 capa(.5,()=>{for(let i=0;i<40;i++)P(`M${rnd(i)*1500-200} ${rnd(i+7)*2100}q26 -18 52 0t52 0`,null,6,'rgba(255,255,255,.13)')});
 capa(1,()=>{X.save();X.translate(540,820);X.scale(1.05,1.05);const M=MAPA[1914];const g=n=>P(MAPA[1920][n],'#f2b83a',0);X.lineJoin='round';
  for(const k in M)if(k!='German Empire'){P(M[k],'#e8d9b0',7,'#8c7448')}
  X.save();X.translate(0,16);P(M['German Empire'],'#1a2c3a',0);X.restore();P(M['German Empire'],q>0?`rgb(${lerp(242,196,q)},${lerp(184,48,q)},${lerp(58,44,q)})`:'#f2b83a',9);
  if(q>0){X.save();X.clip(new Path2D(M['German Empire']));const s=1;g('Germany');g('East Prussia');P(MAPA[1920]['Germany'],null,6);P(MAPA[1920]['East Prussia'],null,6);X.restore();P(M['German Empire'],null,9)}
  T('ALEMANIA',-10,-20,66,'#fff',INK,.2);T('FRANCIA',-292,292,31,'#6b5630',INK,0);if(q>.3)T('POLONIA',440,40,38,'#fff',INK,.2);X.restore()})}
function fabrica(){fondo('#5d6675','#98a0a8','#c9c6bf');capa(.2,()=>{for(let i=0;i<6;i++)nube(i*280-200+t*8,180+190*rnd(i),1.4,'rgba(80,84,98,.45)')});
 capa(.4,()=>{for(let i=0;i<6;i++){const x=i*230-150;P(`M${x} 1000L${x+20} ${470+90*rnd(i)}H${x+70}L${x+90} 1000Z`,'#7d7378',8);humo(x+45,450+90*rnd(i),.7,'#54525e')}});
 capa(.6,()=>{ladrillos(-400,720,1900,460,'#8f4f3e','#a5614c',90);P('M-400 720L-260 600L-120 720L20 600L160 720L300 600L440 720L580 600L720 720L860 600L1000 720L1140 600L1280 720L1420 600L1500 720',null,20);P('M-400 720L-260 600L-120 720L20 600L160 720L300 600L440 720L580 600L720 720L860 600L1000 720L1140 600L1280 720L1420 600L1500 720Z','#6d3c30',9);for(let i=0;i<9;i++){R(i*210-340,820,140,190,6,'#ffdf9a',10);P(`M${i*210-270} 820V1010M${i*210-340} 915H${i*210-200}`,null,7)}for(const x of[140,880]){P(`M${x} 760L${x+26} 180H${x+114}L${x+140} 760Z`,lin(180,760,'#a5614c','#6d3c30'),11);R(x+16,170,108,40,4,'#d9d2c4',9);humo(x+70,150,1.3,'#4b4955')}});
 capa(.85,()=>{X.fillStyle=lin(1170,1900,'#e6e9ee','#a9b3c2');X.fillRect(-500,1175,2200,1300);L([-500,1175,1700,1175],INK,9);for(let i=0;i<9;i++)P(`M${i*220-300} ${1300+60*(i%3)*2}q70 -22 140 0`,null,8,'rgba(120,135,160,.5)')})}
function imprenta(vel=1){fondo('#3c3a4a','#6a5a58','#3a2a2a');capa(.5,()=>{ladrillos(-400,-300,1900,1550,'#6d5049','#7f6057',120,9);for(let i=0;i<3;i++){R(i*430-100,240,260,360,8,'#2d3546',11);R(i*430-80,260,220,320,4,lin(260,580,'#7f9bb5','#c9d3cf'),7);P(`M${i*430+30} 260V580M${i*430-80} 420H${i*430+140}`,null,9)}L([-400,120,1500,120],INK,34);L([-400,120,1500,120],'#a9713f',18)});
 capa(.85,()=>{X.fillStyle=lin(1300,1900,'#54423f','#2e2224');X.fillRect(-500,1300,2200,1300)});
 capa(1,()=>{X.save();X.globalAlpha=.35;C(540,1440,500,44,'#000',0);X.restore();const j=4*Math.sin(t*40)*vel;X.translate(0,j);R(130,820,820,600,24,lin(820,1420,'#4f7f74','#2c4a48'),14);R(190,1400,120,60,6,'#2c4a48',11);R(770,1400,120,60,6,'#2c4a48',11);
  for(const[x,y,r,s]of[[330,1000,140,1],[600,980,120,-1],[820,1030,96,1]]){C(x,y,r,r,'#d9a441',13);for(let i=0;i<8;i++)G(x,y,1,()=>R(-14,-r-22,28,34,4,'#d9a441',9),i*TAU/8+t*6*vel*s);C(x,y,r*.72,r*.72,'#b9811c',9);for(let i=0;i<4;i++)L([x,y,x+Math.cos(i*TAU/4+t*6*vel*s)*r*.65,y+Math.sin(i*TAU/4+t*6*vel*s)*r*.65],INK,11);C(x,y,20,20,'#ffe9b8',9)}
  R(230,1180,620,130,10,'#1f2f30',12);for(let i=0;i<5;i++){const k=(t*1.5*vel+i/5)%1;G(300+k*500,1245,.62,()=>billete(1,'1000'))}R(170,700,300,130,12,'#3a625b',12);humo(320,690,.7,'#cfc9c4',5,.5);C(870,870,26,26,Math.sin(t*14)>0?'#ff5a3c':'#8a2b1c',9)})}
function calle(o={}){const f=o.frio;fondo(...(f?['#7f8fa6','#b9bfc4','#cdbfae']:['#8fb4c9','#dcd9c4','#e6c99a']));capa(.2,()=>{for(let i=0;i<5;i++)nube(i*300-150+t*8,170+110*rnd(i),1.1,'rgba(255,255,255,.55)')});
 capa(.35,()=>{for(let i=0;i<9;i++)R(i*170-260,520+80*rnd(i),170,700,0,i%2?'#8d8494':'#7f7a8c',6)});
 capa(.65,()=>{const cs=['#c98d5e','#b7a27a','#a86a5a','#8fa08a','#c2a05e'];for(let i=0;i<5;i++){const x=i*330-300,h=760+110*rnd(i+2),y=1200-h;R(x,y,330,h,0,cs[i],11);P(`M${x-10} ${y}L${x+60} ${y-130}H${x+270}L${x+340} ${y}Z`,'#6b4038',11);R(x+220,y-190,46,90,4,'#7a4a3c',9);for(let r=0;r<3;r++)for(let c=0;c<3;c++){R(x+34+c*96,y+50+r*170,66,108,5,rnd(i*9+r*3+c)>.55?'#ffdc8c':'#4c5b70',8);P(`M${x+67+c*96} ${y+50+r*170}v108`,null,5);R(x+28+c*96,y+160+r*170,78,12,2,'#e9d9b8',5)}R(x+20,1010,290,190,6,'#4a352c',9);R(x+36,1050,170,120,4,'#9fb8bd',7);P(`M${x+10} 1040L${x+30} 980H${x+300}L${x+320} 1040Z`,i%2?'#7a2a2a':'#2e5a50',9)}});
 capa(.85,()=>{X.fillStyle=lin(1200,1900,'#9a938c','#5f5856');X.fillRect(-600,1200,2400,1300);R(-600,1196,2400,34,0,'#c9c0b2',9);for(let r=0;r<9;r++)for(let i=0;i<14;i++){const y=1260+r*r*9+r*24,s=1+r*.26;P(`M${540+(i-7+(r%2)*.5)*120*s} ${y}q${34*s} ${-14*s} ${70*s} 0`,null,5+r*.5,'rgba(50,40,45,.4)')}
  for(const x of[60,960]){L([x,1300,x,700],INK,26);L([x,1300,x,700],'#3a4a48',12);P(`M${x-44} 700L${x-32} 600H${x+32}L${x+44} 700Z`,'#ffe9a8',10);P(`M${x-46} 600L${x} 550L${x+46} 600Z`,'#3a4a48',9);glow(x,650,170,'#ffd98a',.4)}})}
function casa(){fondo('#3a3344','#5c4a4c','#2e2430');capa(.5,()=>{X.fillStyle=lin(0,1400,'#5f5160','#7b6560');X.fillRect(-500,-400,2100,1700);for(let i=-3;i<12;i++)for(let r=0;r<8;r++)C(i*130+(r%2)*65,r*170,9,9,'rgba(255,230,200,.09)',0);R(620,300,320,430,8,'#40302e',13);R(648,328,264,374,4,lin(328,702,'#1f2b4f','#4a5680'),8);P('M780 328V702M648 510H912',null,11,'#40302e');P('M610 280Q700 420 640 740H590V280Z','#8a4a44',9);P('M950 280Q860 420 920 740H970V280Z','#8a4a44',9);R(120,380,240,290,8,'#b08a4a',11);R(150,410,180,230,2,'#d9c9a4',6);C(240,500,42,46,'#a98a6a',6);P('M180 640Q240 550 300 640Z','#6b5a4a',6);P('M-20 760L60 700M20 860l60 -30M430 240l30 70l-24 50',null,5,'rgba(30,15,20,.5)')});
 capa(.85,()=>{X.fillStyle=lin(1230,1900,'#5a3f34','#30201e');X.fillRect(-500,1240,2100,1300);L([-500,1240,1600,1240],INK,9);for(let i=-6;i<16;i++)L([540+(i-4)*150,1240,540+(i-4)*330,2300],'rgba(20,8,8,.45)',6)});capa(.7,()=>{L([500,-400,500,150],INK,7);P('M440 210Q450 150 500 150Q550 150 560 210Z','#54605a',9);C(500,220,18,18,'#fff2b0',6);glow(500,240,620,'#ffbf6a',.55+.05*Math.sin(t*9))})}
function cerveceria(o={}){fondo('#2a1a18','#5a3420','#1e1110');capa(.5,()=>{X.fillStyle=lin(-200,1400,'#5a3422','#9a6236','#5e3822');X.fillRect(-500,-400,2100,1800);for(let i=0;i<4;i++){const x=i*340-60;P(`M${x} 900V420Q${x+100} 270 ${x+200} 420V900Z`,'#2e1c1a',12);P(`M${x+16} 890V430Q${x+100} 300 ${x+184} 430V890Z`,lin(300,890,'#33405e','#6b5a5a'),6);for(let j=1;j<4;j++)P(`M${x+16+j*42} 340V890`,null,5);P(`M${x+16} 560H${x+184}M${x+16} 720H${x+184}`,null,5)}for(let i=0;i<5;i++){const x=i*340-160;R(x,-400,70,1600,0,'#4a2a1a',11);L([x+35,300,x+190,110],INK,40);L([x+35,300,x+190,110],'#4a2a1a',24)}R(-500,80,2100,70,0,'#4a2a1a',11)});
 capa(.7,()=>{for(const x of[180,540,900]){L([x,-400,x,250],INK,7);C(x,280,90,20,'#3a2a1a',9);for(let j=-1;j<2;j++){C(x+j*60,262,15,22,'#fff2b0',6)}glow(x,280,330,'#ffb64a',.6+.05*Math.sin(t*8+x))}});
 capa(.85,()=>{X.fillStyle=lin(1240,1900,'#4a2c1e','#22120e');X.fillRect(-500,1240,2100,1300);L([-500,1240,1600,1240],INK,9)});for(let i=0;i<4;i++){X.globalAlpha=.1;nube((i*380+t*26)%1500-200,560+i*90,1.5,'#ffe9c8')}X.globalAlpha=1}
function jarra(){P('M52 -76C110 -86 110 6 52 -4',null,30);P('M52 -76C110 -86 110 6 52 -4',null,13,'#cfd8dc');R(-54,-110,108,130,10,'#e9a23a',10);P('M-30 -80v80M0 -80v80M30 -80v80',null,7,'#ffd98a');C(-34,-114,30,24,'#fff',8);C(6,-124,34,28,'#fff',8);C(40,-112,26,22,'#fff',8);R(-48,-112,96,20,6,'#fff',0)}
function nucas(y,n,s,o={}){for(let i=0;i<n;i++){const x=540+(i-(n-1)/2)*(1240/n)+20*rnd(i+3),b=Math.abs(Math.sin(t*(o.v||2)+i*1.7))*(o.salta||8);G(x,y-b+30*rnd(i),s*(.92+.16*rnd(i+1)),()=>{const c=['#2c2230','#33262a','#262a38','#3a2a24'][i%4];P('M-150 330C-160 150 -100 120 0 120C100 120 160 150 150 330Z',c,11);C(0,0,116,112,c,11);if(i%3==0)P('M-130 -20C-140 -130 140 -130 130 -20Q0 -50 -130 -20Z','#4a3a34',11);else if(i%3==1){P('M-90 -50L-84 -130Q0 -156 84 -130L90 -50Z','#1f1a22',11);C(0,-46,150,22,'#1f1a22',10)}if(o.puno&&i%2){L([110,190,190,60,170,-110-b],INK,56);L([110,190,190,60,170,-110-b],c,34);C(170,-124-b,36,36,'#d9b08e',10)}glow(0,-40,180,'#ff9a3c',.14)})}}
