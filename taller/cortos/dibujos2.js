// ===== dibujos de los cortos: mar, barcos, aviones
const bez=(x0,x1,f)=>{let s='';for(let x=x0;x<=x1;x+=40)s+=(s?'L':'M')+x+' '+f(x).toFixed(1);return s};
// banda de mar: y arriba, k profundidad
function ola(y,k,c,cr='rgba(255,255,255,.35)',a=14,v=1){capa(k,()=>{const f=x=>y+a*Math.sin(x*.011+t*1.6*v+y)+a*.5*Math.sin(x*.023-t*1.1*v);const b=bez(-700,1800,f);P(b+'V2900H-700Z',c,0);P(b,null,7,cr);for(let i=0;i<9;i++){const x=(rnd(i+y)*2300+t*30*v)%2300-600,yy=y+50+rnd(i+y+4)*150;P(`M${x} ${yy}q30 -16 60 0t60 0`,null,5,'rgba(255,255,255,.14)')}})}
const DIA=['#3f86a8','#2f7396','#245f80','#1c4c69'],NOC=['#28456b','#203a5c','#182d4b','#11223a'],GRI=['#5d7a8a','#4c6878','#3d5767','#2f4655'];
function cielo(m='dia'){if(m=='dia'){fondo('#5fb0dc','#bfe3ea','#f6e6c0');capa(.15,()=>{for(let i=0;i<6;i++)nube(i*280-200+t*12,240+260*rnd(i),1.1+.5*rnd(i+3),'rgba(255,255,255,.85)')})}
 else if(m=='gris'){fondo('#5f7284','#a3b0b6','#d3cdbd');capa(.15,()=>{for(let i=0;i<7;i++)nube(i*250-200+t*12,200+300*rnd(i),1.4+.5*rnd(i+3),i%2?'rgba(70,84,100,.45)':'rgba(230,232,230,.4)')})}
 else if(m=='tarde'){fondo('#53407a','#d8745a','#ffc777');capa(.15,()=>{glow(540,880,620,'#ffe0a0',.8);C(540,900,100,100,'#fff0c8',0);for(let i=0;i<6;i++)nube(i*280-200+t*10,260+300*rnd(i),1.2,'rgba(120,60,110,.4)')})}
 else{fondo('#0d1430','#1f2f5c','#3a5282');capa(.12,()=>{for(let i=0;i<70;i++){X.globalAlpha=.4+.6*Math.abs(Math.sin(t*1.5+i));C(rnd(i)*1300-100,rnd(i+7)*900,2+3*rnd(i+3),2+3*rnd(i+3),'#fff',0)}X.globalAlpha=1;glow(800,330,420,'#cfe0ff',.45);C(800,330,88,88,'#f3f0dc',0);C(775,310,16,14,'#ddd8c0',0);C(826,352,22,18,'#ddd8c0',0);for(let i=0;i<5;i++)nube(i*320-200+t*9,430+240*rnd(i),1.2,'rgba(30,44,84,.6)')})}}
function rayo(x,y){P(`M${x} ${y}l-60 190h50l-50 200l150 -240h-56l66 -150Z`,'#fff6c0',9)}
function boom(x,y,s,k){if(k<=0||k>=1)return;X.save();X.globalAlpha=1-k*k;const r=s*(60+200*eo(k));glow(x,y,r*2.1,'#ffb03a',1-k);let p='';for(let i=0;i<22;i++){const a=i*TAU/22,q=i%2?r:r*.62;p+=(i?'L':'M')+(x+Math.cos(a)*q)+' '+(y+Math.sin(a)*q)}P(p+'Z','#ff8a2e',10);C(x,y,r*.48,r*.48,'#fff0a8',0);X.restore()}
function columna(x,y,s,k){if(k<=0||k>=1)return;const h=s*560*Math.sin(Math.PI*Math.min(1,k*1.05)),w=s*70;X.save();X.globalAlpha=1-Math.max(0,k-.7)/.3;P(`M${x-w} ${y}Q${x-w*.5} ${y-h*.6} ${x-w*1.1} ${y-h}Q${x} ${y-h*1.2} ${x+w*1.1} ${y-h}Q${x+w*.5} ${y-h*.6} ${x+w} ${y}Z`,'#e6f3f7',9);for(let i=0;i<9;i++)C(x+(i-4)*w*.55,y-h*(.8+.4*rnd(i)),14*s+8,14*s+8,'#fff',6);X.restore()}
function salpica(x,y,s,n=7){for(let i=0;i<n;i++){const k=(t*1.8+i/n)%1;C(x+(i-(n-1)/2)*34*s*(1+k),y-Math.sin(k*Math.PI)*110*s,17*s*(1-k)+5,17*s*(1-k)+5,'#eef8fb',6)}}
const estrella=(x,y,r,c='#fff')=>{let p='';for(let i=0;i<10;i++){const a=-Math.PI/2+i*TAU/10,q=i%2?r*.42:r;p+=(i?'L':'M')+(x+Math.cos(a)*q)+' '+(y+Math.sin(a)*q)}P(p+'Z',c,0)};
function helice(x,y,r){X.save();X.globalAlpha*=.45;C(x,y,16,r,'#dfe6e8',0);X.restore();const q=Math.sin(t*55);L([x,y-r*q,x,y+r*q],INK,13);C(x,y,15,13,'#c9a03a',7)}
// bombardero de lado, mira a la derecha; ~640 de largo, centro 0,0
function bomb(o={}){const c=o.c||'#7c8458',d='#5e6642',g='#bcd9e2';
 P('M-300 -34L-332 -170H-262L-214 -40Z',d,11);
 P('M-318 -22Q-160 -66 60 -72Q250 -74 316 -8Q322 34 250 48Q0 66 -318 6Z',lin(-74,60,c,c,'#a9ab8b'),12);
 P('M206 -62Q300 -52 316 -8L312 18L236 26Q214 -20 206 -62Z',g,9);P('M250 -52L262 22M214 -20H314',null,6);
 P('M86 -72Q100 -118 168 -112Q200 -104 206 -64Z',g,9);L([140,-112,140,-70],INK,6);
 P('M-120 -66Q-116 -104 -84 -104Q-50 -104 -48 -68Z',g,8);
 for(const x of[-196,-150])C(x,-12,13,13,g,6);C(-60,0,36,36,'#2c4a7a',7);estrella(-60,0,30);
 P('M-340 -30L-352 -190Q-330 -206 -292 -186L-246 -28Z',c,11);
 P('M-30 26L-130 96Q-70 118 40 74L120 34Z',c,11);
 P('M-20 34Q-14 0 80 2L176 10Q196 34 176 62L70 78Q-16 74 -20 34Z',d,11);P('M176 10Q196 34 176 62',null,16,'#2f3324');helice(204,36,o.ap?0:96);
 if(o.ruedas){L([40,76,40,130],INK,20);C(40,140,32,32,'#26232c',9);C(40,140,10,10,'#aaa',0);L([240,46,240,132],INK,16);C(240,144,26,26,'#26232c',9)}}
// de frente o de atras; ancho ~900
function bombF(o={}){const c='#7c8458',d='#5e6642';
 P('M-450 -30L-60 6V44L-450 -6Z',c,11);P('M450 -30L60 6V44L450 -6Z',c,11);
 if(o.atras){for(const s of[-1,1]){R(s*150-18,-150,36,150,14,d,10)}R(-160,-92,320,24,8,c,10)}
 for(const s of[-1,1]){L([s*170,30,s*170,130],INK,18);if(o.ruedas)R(s*170-20,90,40,74,16,'#26232c',9);C(s*170,20,62,62,d,11);C(s*170,20,36,36,'#2f3324',7);X.save();X.globalAlpha*=.32;C(s*170,20,132,132,'#e8edf0',0);X.restore();const a=t*38+s;L([s*170-128*Math.cos(a),20-128*Math.sin(a),s*170+128*Math.cos(a),20+128*Math.sin(a)],'rgba(26,19,48,.7)',11);C(s*170,20,14,14,'#c9a03a',7)}
 C(0,0,82,90,c,12);if(o.atras){C(0,-4,38,40,'#bcd9e2',9);L([0,-4,0,-54],INK,10)}else{C(0,16,56,54,'#bcd9e2',9);P('M0 -38V70M-56 16H56',null,6);P('M-52 -62Q0 -112 52 -62L40 -36H-40Z','#bcd9e2',9)}
 if(o.ruedas&&!o.atras)R(-16,86,32,76,14,'#26232c',9)}
// portaaviones de lado; origen en la linea de agua, largo ~1300
function porta(o={}){P('M-640 -170H650L560 40H-560Z',lin(-170,40,'#8794a0','#566472'),13);for(let i=0;i<14;i++)C(-540+i*84,-60,10,10,'#2c3642',0);P('M-600 -110H606',null,6,'rgba(20,24,40,.4)');
 R(-680,-206,1370,40,8,'#9a7a55',12);
 P('M70 -206V-330H110V-420H250V-330H300V-206Z','#76848f',11);R(126,-396,108,30,4,'#cfe4ea',7);R(150,-480,46,62,4,'#5b6873',9);L([215,-420,215,-590],INK,12);L([180,-540,250,-540],INK,9);P(`M215 -586q46 ${-14+8*Math.sin(t*7)} 84 0v44q-40 ${14+8*Math.sin(t*7)} -84 0Z`,'#f3efe4',7);
 for(let i=0;i<(o.n??5);i++)G(-560+i*118,-262,.24,()=>bomb({ruedas:1,ap:1}))}
function acoraz(){P('M-420 -80H430L360 50H-370Z',lin(-80,50,'#808c98','#566472'),12);R(-120,-170,250,92,6,'#76848f',11);R(-50,-270,110,104,6,'#8794a0',11);L([10,-270,10,-420],INK,14);L([-30,-360,50,-360],INK,9);R(70,-240,50,80,4,'#5b6873',9);for(const[x,s]of[[-250,-1],[260,1]]){R(x-60,-126,120,50,12,'#6b7884',10);L([x+s*40,-112,x+s*170,-130],INK,16)}}
function pesq(){P('M-300 -90Q-150 -50 80 -60L320 -130L250 40H-250Z',lin(-120,40,'#a9713f','#6b4226'),12);R(-120,-190,170,130,8,'#d9cfb4',11);R(-96,-168,120,44,4,'#9fc0cc',7);L([120,-70,120,-360],INK,13);L([-180,-80,-180,-300],INK,11);P(`M-180 -300q60 ${-12+8*Math.sin(t*6)} 110 0v70q-50 12 -110 0Z`,'#fff',8);C(-126,-262,20,20,'#c8382c',0)}
// corbeta canadiense y submarino, miran a la derecha
function corb(o={}){P('M-420 -110L-400 -70Q0 -40 250 -90L440 -190L350 50H-370Z',lin(-190,50,'#cbd5da','#7f909c'),13);P('M330 -120l80 -36l-54 140Z','#6fa0b8',0);T('K178',215,-28,56,'#25304a',INK,0);
 R(-60,-210,230,140,8,'#b6c2c9',11);R(20,-310,140,104,8,'#d5dde0',11);R(36,-288,108,34,4,'#4f6d80',7);R(-160,-300,74,214,8,'#8fa0ab',11);R(-160,-270,74,26,0,'#a83a34',5);humo(-122,-310,.5,'#6a7078');L([60,-310,60,-520],INK,12);L([20,-450,100,-450],INK,8);P(`M60 -516q-60 ${-12+8*Math.sin(t*7)} -110 0v50q50 ${10+8*Math.sin(t*7)} 110 0Z`,'#e9eef0',7);L([60,-516,60,-470],INK,4);R(230,-176,90,54,14,'#94a4ae',10);L([300,-160,420,-206],INK,17);for(let i=0;i<4;i++)R(-370+i*42,-128,34,40,10,'#6e7a55',7)}
function sub(o={}){P('M-560 -56Q-300 -96 0 -96H330Q520 -90 590 -30Q560 40 420 60H-430Q-540 40 -600 0Z',lin(-96,60,'#6e7882','#3a424e'),13);P('M-540 -40Q0 -72 560 -30',null,6,'rgba(20,24,40,.5)');for(let i=0;i<14;i++)R(-430+i*58,-24,28,9,4,'#262d38',0);P('M-110 -94L-90 -236H110L140 -94Z','#59636e',12);R(-104,-254,226,26,8,'#6e7882',9);L([10,-250,10,-370],INK,14);L([46,-250,46,-330],INK,10);L([230,-96,230,-130],INK,24);L([200,-138,370,-164],INK,20);P('M590 -30L10 -360L-560 -56',null,4)}
function hidro(){const c='#8fa3b0';P('M-330 -20Q-200 -10 40 -40Q190 -60 230 -4Q210 44 60 54L-60 46Q-220 20 -330 -20Z',lin(-50,54,'#8fa3b0','#dfe6ea'),12);P('M-330 -20L-370 -150H-300L-240 -14Z',c,11);C(-140,-16,42,26,'#bcd9e2',8);P('M130 -46Q150 -84 196 -46Z','#bcd9e2',8);L([20,-50,20,-130],INK,34);P('M-90 -150Q50 -176 130 -146Q60 -118 -90 -128Z',c,11);R(20,-184,110,56,22,'#6f828f',10);helice(142,-156,88);C(-30,8,26,26,'#2c4a7a',6);estrella(-30,8,21)}
// pista del portaaviones vista desde atras
function pista(v=0,sube=0){const h=860+sube;for(let i=0;i<3;i++)ola(h+20+i*60,.35+.1*i,GRI[i],undefined,18);
 capa(1,()=>{P(`M330 ${h+130}H750L1500 2300H-420Z`,lin(h+130,1900,'#b08d63','#7d5f40'),13);for(let i=0;i<11;i++){const k=((i+v*1.4%1)/11),q=k*k,y=lerp(h+130,2100,q),w=lerp(210,830,q);L([540-w,y,540+w,y],'rgba(50,28,16,.4)',3+7*q)}for(const s of[-1,1])P(`M${540+s*24} ${h+134}L${540+s*150} 2300L${540+s*200} 2300L${540+s*36} ${h+134}Z`,'#f3ead2',0);
 P(`M770 ${h+170}V${h-250}H880V${h-90}H1080V${h+640}Z`,'#76848f',12);R(792,h-226,70,40,4,'#cfe4ea',8);R(900,h-30,140,60,4,'#cfe4ea',8);L([830,h-250,830,h-430],INK,13)})}
function cubierta(y=1500){capa(.9,()=>{R(-600,y,2400,60,0,'#c49b6b',12);R(-600,y+56,2400,1200,0,'#a27c52',0);for(let i=0;i<9;i++)L([-600,y+110+i*i*9+i*30,1800,y+110+i*i*9+i*30],'rgba(60,34,18,.35)',6)})}
// mapa del pacifico
const pj=(a,b)=>[540+((a<0?a+360:a)-160)*10.4,840-(b-32)*13.5];
const pol=(p,c,w=9)=>P('M'+p.map(q=>pj(...q).map(v=>v.toFixed(1)).join(' ')).join('L')+'Z',c,w,'#7d6a44');
const ASIA=[[60,85],[180,69],[178,64],[163,60],[156,51],[155,58],[143,59],[135,54],[141,51],[140,48],[132,43],[128,41],[129,36],[126,34],[125,39],[121,40],[118,39],[122,37],[119,35],[122,31],[120,26],[114,22],[108,21],[106,18],[109,12],[105,9],[101,13],[99,8],[103,2],[95,16],[60,20]];
const JAP=[[130,33],[131,31],[132,33],[136,33.5],[139,35],[141,36],[142,39.5],[141,41],[145,43.5],[142,45.4],[140,42],[139.5,38.5],[136.5,37],[133,35.5]],AMER=[[-168,66],[-166,60],[-158,57],[-150,60],[-140,59.5],[-130,54],[-124,47],[-124,40],[-117,32],[-100,16],[-60,20],[-60,85],[-168,72]];
function pacif(){fondo('#2f6b8a','#3f87a3','#24546f');capa(.6,()=>{for(let i=0;i<40;i++)P(`M${rnd(i)*1500-200} ${rnd(i+7)*2100}q26 -18 52 0t52 0`,null,6,'rgba(255,255,255,.13)')});capa(1,()=>{for(const[p,c]of[[ASIA,'#e8d9b0'],[AMER,'#cddba6'],[JAP,'#e2694e'],[[[120,24],[121,25.4],[122,25],[121,22]],'#e8d9b0'],[[[120,18],[122,18],[124,13],[121,13.5]],'#e8d9b0'],[[[131,-1],[141,-2.5],[150,-10],[141,-9],[133,-4]],'#e8d9b0'],[[[113,-22],[122,-17],[130,-12],[142,-11],[153,-25],[150,-38],[136,-35],[115,-34]],'#e8d9b0']])pol(p,c);for(const q of[[-155.5,19.5],[-157,21],[-159,22]]){const z=pj(...q);C(z[0],z[1],10,8,'#cddba6',5,'#7d6a44')}})}
function ruta(a,b,k,arco=-120,c='#ffd766'){const p=pj(...a),q=pj(...b);X.save();X.setLineDash([26,22]);const n=40;for(const[w,cc]of[[22,INK],[11,c]]){X.beginPath();for(let i=0;i<=n*k;i++){const u=i/n;X[i?'lineTo':'moveTo'](lerp(p[0],q[0],u),lerp(p[1],q[1],u)+arco*4*u*(1-u))}X.lineWidth=w;X.strokeStyle=cc;X.lineCap='butt';X.stroke()}X.restore();return[lerp(p[0],q[0],k),lerp(p[1],q[1],k)+arco*4*k*(1-k)]}
const marca=(a,s,dy=-50,c='#fff',z=40)=>{const p=pj(...a);C(p[0],p[1],15,15,'#b3261e',7);T(s,p[0],p[1]+dy,z,c,INK,.22)};
// tokio de los 40
function tokio(o={}){fondo(...(o.gris?['#6d7480','#a8a4a0','#c9b79c']:['#6fb4da','#cfe4e4','#f5dfb8']));capa(.15,()=>{P('M120 960L440 520L500 545L560 520L620 548L680 520L1010 960Z',o.gris?'#7f8796':'#7d9cc0',8);P('M362 628L440 520L500 545L560 520L620 548L680 520L764 632L700 610L640 660L570 610L500 660L430 612Z','#fff',6);for(let i=0;i<4;i++)nube(i*360-150+t*10,300+140*rnd(i),1,'rgba(255,255,255,.7)')});
 const teja=(x,y,w,h,c)=>{R(x+18,y,w-36,h,0,'#e6d8b8',9);R(x+w/2-24,y+h-80,48,80,0,'#5a4030',7);P(`M${x+34} ${y+20}h${w/2-80}v50h${-(w/2-80)}Z`,'#8a6a4a',6);P(`M${x-24} ${y+10}Q${x+30} ${y-10} ${x+56} ${y-74}H${x+w-56}Q${x+w-30} ${y-10} ${x+w+24} ${y+10}Z`,c,10)};
 capa(.4,()=>{for(let i=0;i<9;i++){const h=150+190*rnd(i+3);R(i*165-250,1080-h,130,h+200,0,['#b7a68c','#a3968a','#c4b394'][i%3],8);for(let r=0;r<h/60-1;r++)for(let c=0;c<3;c++)R(i*165-234+c*38,1100-h+r*56,22,30,2,'#5d6b7c',0)}G(860,1090,1,()=>{for(let r=0;r<4;r++){const w=120-r*20,y=-r*95;R(-w*.6,y-90,w*1.2,92,0,'#b5473a',8);P(`M${-w-24} ${y-80}Q${-w*.5} ${y-100} ${-w*.4} ${y-130}H${w*.4}Q${w*.5} ${y-100} ${w+24} ${y-80}Z`,'#3f5560',9)}L([0,-410,0,-510],INK,11)})});
 capa(.7,()=>{for(let i=0;i<8;i++)teja(i*215-420,1130+20*(i%2),220,170,i%2?'#4a5f6e':'#5a5568')});capa(.95,()=>{R(-600,1290,2400,1400,0,lin(1290,1900,'#c2a97e','#8d7450'),10);for(let i=0;i<6;i++)teja(i*330-560,1560+20*(i%2),330,300,i%2?'#3f5560':'#54506a')})}
function montes(m){fondo(...(m=='noche'?['#0c1228','#1d2a4a','#33425e']:['#7fa3b0','#c4cfb8','#e8d9ae']));for(let r=0;r<4;r++)capa(.2+r*.2,()=>{const c=(m=='noche'?['#24345a','#1d2b4b','#17223d','#10192e']:['#8fae9d','#6f967c','#547c60','#3f6248'])[r];let s='M-700 2800';for(let i=0;i<9;i++){const x=-700+i*300;s+=`L${x} ${1080+r*170}Q${x+90} ${760+r*190-170*rnd(i+r*7)} ${x+150} ${800+r*180-130*rnd(i+r*7)}Q${x+220} ${860+r*180} ${x+300} ${1080+r*170}`}P(s+'V2800Z',c,8)})}
function indicador(v){C(0,0,330,330,'#2a2f3a',18);C(0,0,286,286,'#f4ecd6',8);for(let i=0;i<11;i++)G(0,0,1,()=>L([0,-262,0,-220],i<3?'#c0271c':INK,i%5?8:15),(-120+24*i)*Math.PI/180);T('0',-150,150,70,'#c0271c',INK,0);T('LLENO',140,150,44,INK,INK,0);T('GASOLINA',0,66,46,INK,INK,0);G(0,0,1,()=>P('M-14 40L0 -215L14 40Z','#c0271c',9),(-120+240*v+1.5*Math.sin(t*22))*Math.PI/180);C(0,0,28,28,INK,0)}
function medalla(){P('M-120 -420H-20L40 -120H-40Z','#6fa8dc',11);P('M120 -420H20L-40 -120H40Z','#86b9e6',11);let p='';for(let i=0;i<10;i++){const a=Math.PI/2+i*TAU/10,q=i%2?82:190;p+=(i?'L':'M')+Math.cos(a)*q+' '+(60+Math.sin(a)*q)}C(0,60,196,196,null,30,'#4f8a54');P(p+'Z','#ffcf4a',13);C(0,60,58,58,'#ffe59a',9)}
const equis=(s,c='#e23b2e')=>{for(const[w,q]of[[74,INK],[46,c]]){L([-s,-s,s,s],q,w);L([s,-s,-s,s],q,w)}};
// ===== gente
const gafas=()=>{P('M-118 0C-134 -130 -60 -142 0 -138C60 -142 134 -130 118 0C104 -56 60 -72 0 -72C-60 -72 -104 -56 -118 0Z','#7a4a2a',10);P('M-116 40Q-134 -10 -112 -40M116 40Q134 -10 112 -40',null,24);P('M-116 40Q-134 -10 -112 -40M116 40Q134 -10 112 -40',null,12,'#7a4a2a');for(const s of[-1,1])C(s*42,-96,38,26,'#bcd9e2',9)};
const plato=(c,v='#1c1a22',b)=>()=>{P('M-150 -98Q-120 -170 0 -166Q120 -170 150 -98Q0 -70 -150 -98Z',c,10);P('M-106 -100Q0 -78 106 -100L104 -56Q0 -34 -104 -56Z',b||c,8);P('M-100 -58Q0 -30 100 -58Q70 -18 0 -16Q-70 -18 -100 -58Z',v,9);C(0,-92,16,14,'#ffcf4a',6)};
const redonda=(c='#fff')=>()=>{P('M-122 -92Q-110 -150 0 -150Q110 -150 122 -92Z',c,10);P('M-108 -94Q0 -76 108 -94V-58Q0 -40 -108 -58Z','#26304a',9)};
const paja=()=>{P('M-190 -40Q-60 -90 0 -186Q60 -90 190 -40Q0 -4 -190 -40Z','#dcb868',11);P('M-120 -52Q-30 -90 0 -170M120 -52Q30 -90 0 -170',null,5,'#a9843f')};
const ushanka=()=>{P('M-116 -30C-130 -150 130 -150 116 -30Z','#6b5a4a',10);R(-122,-86,244,52,24,'#8f7a64',10);for(const s of[-1,1])R(s*118-24,-60,48,120,22,'#8f7a64',9)};
const avia=o=>mu({ropa:'#7a5236',pant:'#6e6a4e',bot:2,cuello(){P('M-52 -282Q0 -230 52 -282L64 -254Q0 -206 -64 -254Z','#efe2c4',9)},cabeza:gafas,...o});
const general=o=>mu({ropa:'#8a7f58',pant:'#7b7150',cuello:corbata('#5b5236'),cabeza:plato('#8a7f58','#4a2f1e'),...o});
const doo=o=>mu({ropa:'#7a5236',pant:'#6e6a4e',bot:2,cuello(){P('M-52 -282Q0 -230 52 -282L64 -254Q0 -206 -64 -254Z','#efe2c4',9)},cabeza:plato('#8a7f58','#4a2f1e'),...o});
const marj=o=>mu({ropa:'#e9e6da',pant:'#e9e6da',bot:0,cuello(){P('M-60 -276L0 -206L60 -276L40 -284L0 -240L-40 -284Z','#2c3f66',8)},cabeza:redonda('#f6f3ea'),...o});
const marc=o=>mu({ropa:'#33466e',pant:'#2b3a5c',bot:0,cuello(){P('M-60 -276L0 -206L60 -276L40 -284L0 -240L-40 -284Z','#e9eef0',8)},cabeza:redonda(),...o});
const alesub=o=>mu({ropa:'#6b7278',pant:'#3a3f48',bot:3,cabeza:gorra('#2f3640'),...o});
const capsub=o=>mu({ropa:'#4b535c',pant:'#3a3f48',bot:3,cabeza:plato('#f0ede2','#1c1a22'),...o});
const campe=(c)=>o=>mu({ropa:c,pant:'#4a4a5a',bot:3,cabeza:paja,...o});
const chi1=campe('#5a7a92'),chi2=o=>mu({ropa:'#a8584e',pant:'#4a4a5a',bot:3,cabeza:pelo('#241c22',()=>C(0,-150,38,30,'#241c22',9)),...o}),chin=o=>mu({ropa:'#d79a3a',pant:'#4a4a5a',bot:2,cabeza:pelo('#241c22'),...o});
// chaleco salvavidas siempre puesto; o.cal: con calzoncillos de corazones
function hal(o={}){const p=o.piel||'#f4d3b4';mu({pant:p,ropa:'#f0a63a',manga:p,bot:0,zap:'#2a1c18',cabeza:pelo('#6b4022'),det(){P('M-90 -220H90M-90 -170H90',null,9,'#b8701c')},...o});const s=o.paso==null?0:-Math.abs(Math.sin(o.paso))*9;X.save();X.translate(0,s);
 if(o.cal){calz()}R(-96,-146,192,o.cal?44:78,26,'#f0a63a',11);for(let i=-2;i<3;i++)L([i*38,-140,i*38,o.cal?-108:-74],'#b8701c',7);X.restore()}
function calz(){P('M-82 -134H82L96 -44H14L0 -76L-14 -44H-96Z','#fff',11);for(const[x,y]of[[-54,-98],[-58,-62],[52,-98],[58,-62],[0,-106]])P(`M${x} ${y+12}C${x-24} ${y-6} ${x-10} ${y-20} ${x} ${y-7}C${x+10} ${y-20} ${x+24} ${y-6} ${x} ${y+12}Z`,'#e2463c',0)}
const pawl=o=>marc({ropa:'#f0a63a',manga:'#33466e',cuello:null,det(){P('M-90 -220H90M-90 -170H90',null,9,'#b8701c')},pelo:'#2a1c18',...o});
function botella(){P('M-22 90Q-34 40 -24 10Q-34 -20 -14 -50V-92H14V-50Q34 -20 24 10Q34 40 22 90Z','rgba(150,205,180,.95)',9);R(-24,-6,48,40,4,'#d8402f',6);R(-17,-106,34,18,4,'#cfd5d8',6)}
function pistola(){P('M-20 -14H80V16H20L12 60H-20Z','#3a3f48',8)}
// cubierta del submarino de cerca
function cubSub(){cielo('noche');for(let i=0;i<3;i++)ola(1000+i*90,.4+.15*i,NOC[i],'rgba(200,225,255,.4)',18);
 capa(1,()=>{P('M700 1430V640Q720 590 780 590H1500V1430Z',lin(590,1430,'#6e7a88','#3f4a58'),14);R(680,560,900,56,14,'#7d8996',12);for(let i=0;i<7;i++)L([770,690+i*105,880,690+i*105],INK,16);L([770,660,770,1400],INK,15);L([880,660,880,1400],INK,15);T('U-94',1000,860,1,'#fff');
 P('M-600 1420H1700V2700H-600Z',lin(1420,1900,'#59646f','#2c343f'),14);for(let i=0;i<16;i++)R(-560+i*140,1470,90,24,10,'#2a323d',0);for(let i=0;i<16;i++)R(-600+i*170,1640,110,34,12,'#222a34',0)});}
function interior(ag){fondo('#1f2a30','#3f4f4c','#141d22');capa(.7,()=>{P('M-400 -300H1500V2300H-400Z',lin(0,1700,'#3a4a4c','#5e6e66','#2b3839'),0);for(let i=0;i<6;i++){R(-400,150+i*62,1900,34,14,['#8a5a3a','#6b7c78','#a9843f'][i%3],10)}for(let i=0;i<7;i++){const x=60+(i%4)*300,y=640+Math.floor(i/4)*260;C(x,y,92,92,'#d9d2bc',13);G(x,y,1,()=>L([0,16,0,-66],'#c0271c',10),Math.sin(t*3+i)*1.2);for(let j=0;j<8;j++)G(x,y,1,()=>L([0,-78,0,-62],INK,6),j*TAU/8)}for(const x of[180,900]){C(x,1120,110,110,null,34);C(x,1120,110,110,null,18,'#c8382c');for(let j=0;j<3;j++)G(x,1120,1,()=>L([0,-100,0,100],'#c8382c',15),j*Math.PI/3+t*.5)}});
 capa(.85,()=>{R(480,-200,120,2100,0,null,0);for(let i=0;i<13;i++)L([470,-100+i*120,610,-100+i*120],INK,17);L([470,-200,470,1500],INK,17);L([610,-200,610,1500],INK,17);C(540,60,150,60,'#1a2c50',14)});glow(850,200,700,'#ff5a3a',.35+.25*Math.sin(t*7));R(-100,1560,1300,600,0,'#39433f',12)}
function agua(y){const f=x=>y+16*Math.sin(x*.014+t*4)+8*Math.sin(x*.03-t*3);const b=bez(-80,1200,f);X.save();X.globalAlpha=.78;P(b+'V2100H-80Z',lin(y,1920,'#3f86a8','#173a56'),0);X.restore();P(b,null,10,'rgba(235,248,255,.8)')}
