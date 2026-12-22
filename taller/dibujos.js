const INK='#1a1330',TAU=Math.PI*2;let X;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lerp=(a,b,k)=>a+(b-a)*k;
const pr=(t,a,d)=>cl((t-a)/d),eo=k=>1-Math.pow(1-k,3),eio=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;
const back=k=>k<=0?0:k>=1?1:1+2.7*Math.pow(k-1,3)+1.7*Math.pow(k-1,2);
const rnd=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)};
function P(d,f,w=14,s=INK){const p=d instanceof Path2D?d:new Path2D(d);if(f){X.fillStyle=f;X.fill(p)}if(w){X.lineWidth=w;X.strokeStyle=s;X.lineJoin=X.lineCap='round';X.stroke(p)}}
function C(x,y,rx,ry,f,w=14,s=INK){const p=new Path2D();p.ellipse(x,y,Math.max(0,rx),Math.max(0,ry),0,0,TAU);P(p,f,w,s)}
function R(x,y,w,h,r,f,lw=14,s=INK){const p=new Path2D();p.roundRect(x,y,w,h,r);P(p,f,lw,s)}
function L(pts,c,w){const p=new Path2D();pts.length==6?(p.moveTo(pts[0],pts[1]),p.quadraticCurveTo(pts[2],pts[3],pts[4],pts[5])):(p.moveTo(pts[0],pts[1]),p.lineTo(pts[2],pts[3]));P(p,null,w,c)}
function G(x,y,s,fn,rot=0,sx=1){X.save();X.translate(x,y);X.rotate(rot);X.scale(s*sx,s);fn();X.restore()}
function lin(y0,y1,...c){const g=X.createLinearGradient(0,y0,0,y1);c.forEach((k,i)=>g.addColorStop(i/(c.length-1),k));return g}
function glow(x,y,r,c,a=1,op='screen'){X.save();X.globalCompositeOperation=op;X.globalAlpha=a;const g=X.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,c);g.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=g;X.fillRect(x-r,y-r,2*r,2*r);X.restore()}
function T(s,x,y,z,f='#fff',o=INK,w=.2,al='center'){X.font=`900 ${z}px Mont`;X.textAlign=al;X.textBaseline='middle';X.lineJoin='round';X.lineWidth=z*w;X.strokeStyle=o;if(w>0)X.strokeText(s,x,y);X.fillStyle=f;X.fillText(s,x,y)}
// ---- la abuela de piedra: centro de la cara en 0,0; barbilla en y=376
const FACE='M-322 -30C-340 176 -250 376 0 376C250 376 340 176 322 -30C310 -200 190 -290 0 -290C-190 -290 -310 -200 -322 -30Z';
function cabeza(t,o={}){o={m:0,lx:0,ly:0,ceja:0,abre:0,parp:1,chicle:0,cara:'n',ojo:1,...o};
 X.save();X.translate(-0,0);
 for(const s of[-1,1])G(0,0,1,()=>{P('M316 -30C380 -50 390 100 314 110Z','#6fae99');R(308,100,76,80,20,'#f0b52e')},0,s);
 P(FACE,lin(-290,376,'#a5dcc6','#8ccbb2','#6aa894'),0);
 X.save();X.clip(new Path2D(FACE));
 X.fillStyle='rgba(30,70,65,.28)';for(let i=0;i<70;i++){const x=-320+640*rnd(i),y=-60+430*rnd(i+99);X.beginPath();X.ellipse(x,y,2+5*rnd(i+7),2+3*rnd(i+3),0,0,TAU);X.fill()}
 P('M-330 120Q-200 420 60 390L-330 420Z','rgba(30,70,80,.22)',0);P('M330 -40Q340 260 90 380Q400 400 360 0Z','rgba(30,70,80,.3)',0);
 C(-218,140,62,38,'rgba(255,127,142,.45)',0);C(218,140,62,38,'rgba(255,127,142,.45)',0);
 P('M150 250l-26 34 22 20-18 40',null,7,'#3f7768');P('M-280 30l30 26-10 30 26 18',null,7,'#3f7768');X.restore();
 P(FACE,null,24);
 // casco
 P('M-334 -68C-344 -270 -200 -384 0 -384C200 -384 344 -270 334 -68C230 -120 -230 -120 -334 -68Z','#17907c',24);
 P('M-160 -350C-200 -280 -214 -214 -214 -120M160 -350C200 -280 214 -214 214 -120',null,14);
 P('M-350 -116C-220 -170 220 -170 350 -116L340 -34C220 -86 -220 -86 -340 -34Z','#f3b431',22);
 for(const[a,b]of[[-250,-106],[-168,-122],[168,-122],[250,-106]])C(a,b,13,13,INK,0);
 // puertita
 const D='M-78 -254H78L100 -170L52 -70H-52L-100 -170Z';
 if(o.abre>0){P(D,'#120b26',20);X.save();X.clip(new Path2D(D));glow(0,-150,170,'#4dffb0',.9*o.abre);X.restore();P(D,null,20)}
 X.save();X.translate(-100,0);X.scale(Math.max(-.62,Math.cos(o.abre*2.25)),1);X.translate(100,0);
 P(D,Math.cos(o.abre*2.25)<0?'#b67a14':'#ffc83e',20);if(Math.cos(o.abre*2.25)>=0){C(0,-166,42,42,'#f0304a',16);C(-14,-180,11,11,'#ffc2c2',0)}X.restore();
 // ojos
 const bl=(((t+.3)%3.7)<.13)?.08:1,k=Math.min(o.parp,bl),r=78*o.ojo;
 for(const s of[-1,1]){const cx=s*128,cy=50;X.save();const e=new Path2D();e.ellipse(cx,cy,r,r,0,0,TAU);P(e,'#fff',0);X.save();X.clip(e);C(cx+o.lx*34,cy+o.ly*34,34/Math.sqrt(o.ojo),34/Math.sqrt(o.ojo),INK,0);C(cx+o.lx*34+12,cy+o.ly*34-13,10,10,'#fff',0);
  if(k<1){X.fillStyle='#6fae99';X.fillRect(cx-90,cy-100,180,100-r+2*r*(1-k))}X.restore();
  if(k<1){const y=cy-r+2*r*(1-k);if(k>.02)L([cx-r*.9,y,cx+r*.9,y],INK,14)}P(e,null,20);X.restore();
  const by=cy-r-22-o.ceja*24,tl=o.cara=='enojo'?-26:o.cara=='pena'?24:0;L([cx-s*70,by-tl*-1,cx,by-20,cx+s*70,by-tl],INK,24)}
 P('M-34 100C-70 140 -88 180 -46 182C-24 183 -18 190 0 190C18 190 24 183 46 182C88 180 70 140 34 100','#6fae99',18);
 if(o.chicle>0)G(24,150,o.chicle,()=>{P('M-60 0C-80 -50 -20 -70 0 -50C40 -80 80 -30 60 10C80 50 20 60 0 44C-40 70 -80 40 -60 0Z','#ff7ac0',14);C(-18,-22,14,9,'#ffd0ea',0);P('M-30 40Q-26 80 -34 104',null,14,'#ff7ac0')});
 // boca
 const m=o.m;if(o.cara=='risa'){P('M-120 236Q0 260 120 236Q110 350 0 350Q-110 350 -120 236Z','#7a1730',20);P('M-104 246Q0 266 104 246L98 270Q0 288 -98 270Z','#fff',0)}
 else if(m>.12){const h=20+78*m;P(`M-${100-m*14} 262Q0 ${250-m*10} ${100-m*14} 262Q${84} ${262+h} 0 ${264+h}Q-84 ${262+h} -${100-m*14} 262Z`,'#7a1730',20);if(m>.4){X.save();C(0,250+h,38,14*m,'#ff6b81',0);X.restore()}}
 else if(o.cara=='o')C(0,282,34,40,'#7a1730',18);
 else if(o.cara=='enojo'||o.cara=='seria')P('M-92 280Q0 262 92 280',null,24);else if(o.cara=='pena')P('M-80 292Q0 248 80 292',null,24);else P('M-96 268Q0 304 96 268',null,24);
 X.restore()}
function pedestal(){R(-300,360,600,70,14,'#d9c7a4',20);R(-250,430,500,520,0,lin(430,950,'#c9b48c','#8f7a5c'),20);R(-150,500,300,110,12,'#f3b431',14);T('LA ABUELA',0,540,38,INK,INK,0);T('3.000 años',0,582,26,INK,INK,0)}
// ---- persona: pies en 0,0; alto ~640
function persona(t,o){o={piel:'#e8b088',ropa:'#e2574c',pant:'#3a4a7a',pelo:'#3a2418',barr:0,cara:'n',b1:[-130,-230],b2:[130,-230],lx:0,ly:0,m:0,paso:null,...o};
 const w=110+o.barr*46,pa=o.paso==null?0:Math.sin(o.paso)*46;
 L([-46,-150,-46-pa*.4,-70,-46-pa,-12],INK,50);L([-46,-150,-46-pa*.4,-70,-46-pa,-12],o.pant,26);L([46,-150,46+pa*.4,-70,46+pa,-12],INK,50);L([46,-150,46+pa*.4,-70,46+pa,-12],o.pant,26);
 C(-56-pa,-6,46,20,INK,0);C(56+pa,-6,46,20,INK,0);
 if(o.trenza)P('M70 -520Q170 -430 118 -270Q100 -240 84 -270Q110 -400 40 -480Z',o.pelo,14);
 P(`M-70 -350C-${w} -300 -${w+14} -130 -${w-16} -120H${w-16}C${w+14} -130 ${w} -300 70 -350Z`,o.ropa,16);if(o.extra)o.extra();
 for(const[b,s]of[[o.b1,-1],[o.b2,1]]){const q=[s*78,-320,(s*78+b[0])/2+s*46,(b[1]-320)/2+40,b[0],b[1]];L(q,INK,54);L(q,o.manga||o.ropa,28);C(b[0],b[1],30,30,o.piel,12)}
 G(0,-460,1,()=>{if(o.peloAtras)o.peloAtras();C(0,0,132,126,o.piel,18);if(o.sombra){for(const q of[-1,1])P(`M${q*22} -2L${q*84} -28Q${q*80} 24 ${q*40} 20Z`,'#ff4d5e',0);if(o.arriba)o.arriba();return}C(-72,34,24,14,'rgba(240,90,90,.4)',0);C(72,34,24,14,'rgba(240,90,90,.4)',0);
  if(o.cara=='duerme'){P('M-74 0Q-48 22 -22 0M22 0Q48 22 74 0',null,12);C(0,60,18,12+10*Math.abs(Math.sin(t*2)),'#7a1730',10)}
  else{const r=o.cara=='susto'?40:26;for(const s of[-1,1]){C(s*48,-4,r,r+4,'#fff',10);C(s*48+o.lx*12,-4+o.ly*14,o.cara=='susto'?10:13,o.cara=='susto'?10:13,INK,0)}
   if(o.cara=='susto')C(0,66,30,26,'#7a1730',12);else if(o.m>.12)C(0,64,26,8+24*o.m,'#7a1730',12);else if(o.cara=='pena')P('M-30 74Q0 50 30 74',null,12);else if(o.cara=='enojo')P('M-34 66Q0 56 34 66',null,12);else if(o.cara=='risa')P('M-46 44Q0 60 46 44Q36 92 0 92Q-36 92 -46 44Z','#7a1730',12);else P('M-34 58Q0 76 34 58',null,12)}
  if(o.cara=='enojo'||o.cara=='pena'||o.cara=='susto')for(const q of[-1,1])L([q*74,-52-(o.cara=='enojo'?16:0),q*24,-52-(o.cara=='enojo'?-8:18)],INK,13);if(o.arriba)o.arriba();else P('M-138 -6C-150 -160 150 -160 138 -6C110 -70 40 -90 -20 -84C-80 -80 -120 -50 -138 -6Z',o.pelo,16)},o.gira||0);if(o.dedo>0){const y=lerp(-230,-372,o.dedo);L([-78,-320,-150,-250,-14,y],INK,54);L([-78,-320,-150,-250,-14,y],o.manga||o.ropa,28);L([-4,y,-2,y-66*o.dedo],INK,38);L([-4,y,-2,y-66*o.dedo],o.piel,18);C(-8,y+10,34,32,o.piel,12);L([-4,y,-2,y-60*o.dedo],o.piel,18)}}
const beto=(t,o)=>persona(t,{piel:'#d99a6c',ropa:'#3f63b8',pant:'#27365f',barr:1.1,extra(){P('M0 -345V-125',null,8);C(46,-280,18,18,'#ffc83e',8);R(-140,-160,280,34,6,'#27202e',10);R(-24,-164,48,42,6,'#ffc83e',8)},arriba(){if(!o.sombra)P('M-62 34Q-30 14 0 32Q30 14 62 34Q40 56 0 46Q-40 56 -62 34Z','#3a2418',8);P('M-140 -46C-140 -170 140 -170 140 -46Z','#2f4c94',16);P('M-150 -50Q0 -90 150 -50Q120 -16 0 -30Q-120 -16 -150 -50Z','#1b2c5a',14);C(0,-100,20,20,'#ffc83e',8)},...o});
// ladrona: sombra con capucha y trenza
function ladrona(t,o={}){persona(t,{piel:'#5a6fb0',ropa:'#232752',pant:'#1a1d40',pelo:'#141433',trenza:1,...o,arriba(){P('M-150 120C-190 -60 -110 -190 0 -190C110 -190 190 -60 150 120C120 60 120 -20 90 -64C40 -100 -40 -100 -90 -64C-120 -20 -120 60 -150 120Z','#232752',16);if(!o.cara2){P('M-100 -58C-40 -100 40 -100 100 -58C124 10 100 100 0 122C-100 100 -124 10 -100 -58Z','#0d0e26',0);for(const s of[-1,1]){C(s*42,-2,20,o.cierra?3:17,'#bff',0);C(s*42+(o.lx||0)*8,-2,8,o.cierra?0:9,'#0d0e26',0)}}}})}
function jaguar(t,ojos='#ffe37a',cerr=0){G(0,0,1,()=>{glow(0,0,330,'#3dffab',.55+.1*Math.sin(t*5));
 P('M150 60C230 60 240 -40 190 -60',null,44);P('M150 60C230 60 240 -40 190 -60',null,20,'#2fc98a');
 P('M-110 -30C-40 -60 90 -70 160 -10C190 40 170 100 160 140H104L96 96H-30L-40 140H-96L-110 60Z','#3ddc97',16);
 P('M-196 -110L-176 -164L-134 -132H-86L-44 -164L-24 -110C0 -40 -40 30 -110 30C-180 30 -220 -40 -196 -110Z','#5cf0b0',16);
 if(cerr){P('M-162 -74Q-146 -60 -130 -74M-90 -74Q-74 -60 -58 -74',null,9)}else{C(-146,-74,16,18,ojos,8);C(-74,-74,16,18,ojos,8);C(-146,-72,5,11,INK,0);C(-74,-72,5,11,INK,0)}P('M-126 -36H-94L-110 -20ZM-110 -20Q-124 0 -146 -8M-110 -20Q-96 0 -74 -8',INK,8);
 for(const[a,b]of[[0,-10],[60,-14],[110,20],[40,40],[-20,50],[90,68]])C(a,b,15,12,null,8,'#127a55');C(-60,-20,60,0,null,0)})}
function vasija(){P('M-90 0C-190 -90 -150 -220 -70 -250L-76 -310L-30 -286L-6 -320L26 -290L66 -318L70 -250C150 -220 190 -90 90 0Z','#d9743c',16);P('M-140 -150L-112 -178L-84 -150L-56 -178L-28 -150L0 -178L28 -150L56 -178L84 -150L112 -178L140 -150',null,14,'#ffe0a3');P('M30 -290L4 -226L36 -196L10 -120',null,9)}
function huella(x,y,s,a,k=1){X.save();X.globalAlpha=k;G(x,y,s,()=>{C(0,0,34,52,'#7fd4ff',7,'#2c6fb0');C(0,74,26,28,'#7fd4ff',7,'#2c6fb0');C(-12,-16,8,16,'rgba(255,255,255,.8)',0);for(let i=0;i<5;i++)C(-32+i*16,-66-(i==1||i==2?6:0)+(i==4?8:0),9,11,'#7fd4ff',5,'#2c6fb0')},a);X.restore()}
// ---- lugares
function museo(cx=0,o={}){const n=o.noche,p1=cx*.35,p2=cx*.6;X.fillStyle=n?lin(-200,1400,'#23306e','#3c4c98','#51509a'):lin(-200,1400,'#f2c58a','#f7dcae','#eec28e');X.fillRect(-1400,-1200,4200,3200);
 X.save();X.translate(p1,0);for(let i=-3;i<6;i++){const x=i*560;P(`M${x+130} 900V260Q${x+280} 60 ${x+430} 260V900Z`,n?'#131b4d':'#8fd6ee',16,n?'#0e1238':'#a7703f');if(n&&i%2==0){C(x+330,340,52,52,'#fff3c4',0);glow(x+330,340,220,'#8fa8ff',.6)}else if(!n){C(x+240,400,60,24,'#fff',0);C(x+290,390,60,34,'#fff',0)}P(`M${x+280} 150V900M${x+130} 560H${x+430}`,null,12,n?'#0e1238':'#a7703f')}X.restore();
 X.save();X.translate(p2,0);for(let i=-3;i<7;i++){const x=i*620-90;R(x,-900,120,1960,0,n?'#5361b0':'#e6a868',14);R(x-34,-10,188,60,8,n?'#6573c4':'#f3c383',14);R(x-30,1000,180,70,8,n?'#6573c4':'#f3c383',14);P(`M${x+40} 60V990M${x+80} 60V990`,null,6,n?'#3c478e':'#c98748')}X.restore();
 X.fillStyle=n?lin(1060,1900,'#3a3f86','#1c1f52'):lin(1060,1900,'#c97c4a','#8f4e33');X.fillRect(-1400,1060,4200,1500);P('M-1400 1060H2800',null,14);X.strokeStyle=n?'rgba(20,20,70,.6)':'rgba(90,40,20,.45)';X.lineWidth=7;for(let i=-14;i<16;i++){X.beginPath();X.moveTo(540+cx*.8+i*150,1060);X.lineTo(540+cx+i*420,2300);X.stroke()}for(const y of[1130,1240,1400,1640]){X.beginPath();X.moveTo(-1400,y);X.lineTo(2800,y);X.stroke()}}
function cuadro(t,w=360,h=280){R(-w/2-34,-h/2-34,w+68,h+68,10,'#f0b52e',16);X.save();const p=new Path2D();p.rect(-w/2,-h/2,w,h);X.clip(p);X.fillStyle=lin(-h/2,h/2,'#ffb36b','#ff8f7a','#1f7d6a');X.fillRect(-w/2,-h/2,w,h);for(let i=0;i<9;i++)C(-w/2+i*w/8,-h*.02+20*rnd(i),w*.1,h*.22,i%2?'#1b6b50':'#25835e',0);P(`M${-w*.12} ${h*.1}Q${w*.1} ${h*.3} ${-w*.4} ${h*.6}H${w*.4}Q${w*.3} ${h*.25} ${w*.06} ${h*.1}Z`,'#4fc3f0',0);for(let i=0;i<4;i++)L([-w*.1+i*18,h*(.2+.08*i)+4*Math.sin(t*3+i),w*.12+i*14,h*(.2+.08*i)+4*Math.sin(t*3+i+1)],'#c9f1ff',5);X.restore();R(-w/2,-h/2,w,h,0,null,12)}

const nahil=(t,o={})=>persona(t,{piel:'#b97848',ropa:'#f3e3c2',pant:'#b97848',pelo:'#1d1220',trenza:1,extra(){P('M-104 -190Q0 -160 104 -190',null,14,'#e2574c');P('M-46 -344Q0 -300 46 -344',null,12,'#2fc98a')},...o,arriba(){P('M-138 -6C-150 -160 150 -160 138 -6C110 -70 40 -90 -20 -84C-80 -80 -120 -50 -138 -6Z','#1d1220',16);P('M-134 -40Q0 -110 134 -40',null,22);P('M-134 -40Q0 -110 134 -40',null,10,'#2fc98a')}});
const hermano=(t,o={})=>persona(t,{piel:'#d99a6c',ropa:'#8c2f3f',pant:'#d99a6c',barr:1.1,manga:'#d99a6c',cara:'enojo',extra(){P('M-60 -346Q0 -270 60 -346',null,30);P('M-60 -346Q0 -270 60 -346',null,16,'#ffc83e');R(-140,-160,280,38,6,'#ffc83e',10)},...o,arriba(){if(!o.sombra)P('M-62 34Q-30 14 0 32Q30 14 62 34Q40 56 0 46Q-40 56 -62 34Z','#3a2418',8);['#e2574c','#2fc98a','#ffc83e','#2fc98a','#e2574c'].forEach((c,i)=>G(0,-60,1,()=>P('M-24 0C-40 -90 -20 -170 0 -190C20 -170 40 -90 24 0Z',c,11),(i-2)*.42));P('M-142 -20C-150 -110 150 -110 142 -20C80 -66 -80 -66 -142 -20Z','#ffc83e',16);C(0,-66,18,18,'#e2304a',8)}});
function lluvia(t,n=60,a=.5){for(let i=0;i<n;i++){const y=(rnd(i)*2100+t*1700*(.8+rnd(i+3)*.4))%2100-90,x=rnd(i+8)*1150;L([x,y,x-16,y+76],`rgba(225,242,255,${a})`,5)}}
function selva(t,o={}){const n=o.noche;X.fillStyle=n?lin(-100,1300,'#1a2058','#2f3f86','#2c5a6a'):o.tarde?lin(-100,1300,'#f08a5b','#f8bf7a','#a9b97c'):lin(-100,1300,'#8fdcf0','#c9f0d8','#8fce8a');X.fillRect(-900,-700,3000,3600);
 C(800,380,n?80:120,n?80:120,'#fff1c0',0);glow(800,380,460,n?'#9db8ff':'#ffe09a',.5);
 if(o.piramide!==0)P('M-100 1040L80 800H170L250 680H430L510 800H600L820 1040Z',n?'#3b4680':'#cf9c6a',14);
 for(let i=0;i<10;i++){const x=i*210-420,c=n?(i%2?'#123f4a':'#175058'):(i%2?'#1f7a54':'#2a9164'),y0=560+90*rnd(i);P(`M${x} 1260Q${x+10} 850 ${x+30} ${y0}`,null,38,n?'#2b2446':'#5a3a22');for(let j=0;j<6;j++){const a=-2.9+j*.54+.05*Math.sin(t*1.5+i),xx=x+30,ex=xx+Math.cos(a)*250,ey=y0+Math.sin(a)*110+90;P(`M${xx} ${y0}Q${xx+Math.cos(a)*130} ${y0+Math.sin(a)*190} ${ex} ${ey}Q${xx+Math.cos(a)*120} ${y0+Math.sin(a)*90+30} ${xx} ${y0}Z`,c,9)}}
 X.fillStyle=n?lin(1180,1900,'#1f5a55','#123a44'):lin(1180,1900,'#4aa565','#2f8050');X.fillRect(-900,1200,3000,1800);P('M-900 1200H2200',null,12);
 if(o.rio!==0){const y=o.rio||1560;P(`M-900 ${y}Q-200 ${y-50} 300 ${y}T1300 ${y-10}T2200 ${y}V2900H-900Z`,n?'#2b62b8':'#4fc3f0',14);for(let i=0;i<9;i++){const x=((i*330+t*120)%2700)-700,yy=y+60+(i%4)*80;P(`M${x} ${yy}q40 -26 80 0t80 0`,null,9,n?'#7fb4ff':'#d6f5ff')}}
 for(let i=0;i<11;i++){const x=i*230-500;P(`M${x} 1290q-34 -90 -56 -112M${x} 1290q0 -96 10 -140M${x} 1290q34 -84 66 -104`,null,13,n?'#15484a':'#1f7a54')}}
function agua(y,t,a=.72){X.save();X.globalAlpha=a;const p=new Path2D();p.moveTo(-1200,3200);for(let x=-1200;x<=2400;x+=30)p.lineTo(x,y+16*Math.sin(x*.011+t*3)+9*Math.sin(x*.027-t*4));p.lineTo(2400,3200);p.closePath();X.fillStyle=lin(y,y+900,'#58c8ff','#1d5fc0');X.fill(p);X.restore();const q=new Path2D();for(let x=-1200;x<=2400;x+=30)q[x==-1200?'moveTo':'lineTo'](x,y+16*Math.sin(x*.011+t*3)+9*Math.sin(x*.027-t*4));P(q,null,16);P(q,null,6,'#d6f5ff')}
function aldea(t){X.fillStyle=lin(0,1400,'#f6a55b','#f7c887');X.fillRect(-900,-700,3000,3600);C(820,380,110,110,'#fff1c0',0);X.fillStyle='#4aa565';X.fillRect(-900,1160,3000,1800);P('M-900 1160H2200',null,12);[[160,1180,1],[560,1140,.85],[900,1220,1.1],[340,1370,1.2],[760,1400,1.15]].forEach(([x,y,s])=>G(x,y,s,()=>{R(-120,-130,240,150,8,'#e8c48a',14);R(-34,-90,68,110,8,'#5a3a22',12);P('M-170 -120L0 -300L170 -120Q0 -80 -170 -120Z','#c98748',14);P('M-90 -150L-20 -260M0 -140V-270M90 -150L20 -260',null,8,'#8b5a2b')}))}
function ola(x,t,s=1){G(x,1500,s,()=>{P('M-1500 900V-300Q-900 -900 -300 -1000Q80 -1040 160 -760Q40 -860 -90 -760Q-230 -600 -120 -300Q0 -40 420 0V900Z','#2f8fe0',22);P('M-1300 700V-260Q-800 -760 -320 -860M-1000 700V-160Q-700 -560 -400 -640M-700 700V-60Q-560 -330 -380 -420',null,20,'#8fdcff');for(let i=0;i<9;i++)C(-330+i*62,-1010+Math.abs(i-4)*24+12*Math.sin(t*8+i),58,52,'#fff',13)})}
function marco(fn,t,o={}){const x=o.x||110,y=o.y||330,w=o.w||860,h=o.h||900;R(x-56,y-56,w+112,h+112,14,'#f0b52e',22);R(x-26,y-26,w+52,h+52,8,'#c98420',12);X.save();const p=new Path2D();p.rect(x,y,w,h);X.clip(p);fn();X.restore();R(x,y,w,h,0,null,16)}
function globo(lin1,lin2,x,y,k=1,dir=1){G(x,y,k,()=>{P(`M-420 -130Q-440 -170 -390 -170H390Q440 -170 440 -120V90Q440 140 390 140H${dir>0?'330L380 260L190 140':'-190L-380 260L-330 140'}H-390Q-440 140 -440 90V-130Z`,'#fff',18);const z=s=>{X.font='900 92px Mont';return Math.min(92,92*760/X.measureText(s).width)};if(lin2){T(lin1,0,-66,z(lin1),INK,INK,0);T(lin2,0,46,z(lin2),'#e2304a',INK,0)}else T(lin1,0,-14,z(lin1),INK,INK,0)})}
function momia(t){R(-190,-760,380,790,150,'#d79a2b',20);R(-150,-720,300,710,120,'#1d2a5e',14);G(0,0,1,()=>{R(-96,-520,192,520,60,'#e9dfc4',14);C(0,-560,100,110,'#e9dfc4',16);for(let i=0;i<9;i++)P(`M-90 ${-480+i*56}L90 ${-510+i*56}`,null,8,'#b5a783');R(-82,-596,164,50,10,INK,0);for(const s of[-1,1])C(s*36+8*Math.sin(t*2),-571,15,15,'#ffe37a',0)})}
function mascara(c1,c2,t){P('M-110 -140Q0 -190 110 -140Q130 40 0 160Q-130 40 -110 -140Z',c1,16);C(-44,-50,28,22,'#fff',10);C(44,-50,28,22,'#fff',10);C(-44+8*Math.sin(t*2),-50,9,9,INK,0);C(44+8*Math.sin(t*2),-50,9,9,INK,0);P('M0 -40L-20 30H20Z',c2,10);R(-46,56,92,36,10,'#7a1730',10);P('M-110 -110H110M-60 -170L-90 -250M0 -176V-270M60 -170L90 -250',null,14,c2)}
function chispas(t,c='#fff7c2',n=8,x0=100,y0=380,w=880,h=900){for(let i=0;i<n;i++){const k=(t*1.1+i*.37)%1;G(x0+rnd(i)*w,y0+rnd(i+5)*h,Math.sin(k*Math.PI)*.8,()=>P('M0 -60L14 -14L60 0L14 14L0 60L-14 14L-60 0L-14 -14Z',c,0),k)}}
function corazon(s=1,c='#ff5a70'){G(0,0,s,()=>P('M0 90C-160 -10 -110 -120 -50 -116C-20 -114 0 -90 0 -70C0 -90 20 -114 50 -116C110 -120 160 -10 0 90Z',c,16))}
function rocas(){P('M-60 1500L20 1040L170 900L330 1010L420 1240L560 1500Z','#6d7590',18);P('M170 900L200 1120L120 1300M330 1010L300 1200',null,10,'#474e68')}
