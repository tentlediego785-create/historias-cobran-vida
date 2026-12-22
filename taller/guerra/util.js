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
