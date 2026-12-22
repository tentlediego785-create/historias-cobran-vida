# escenas2.py CARPETA escena[,escena] [muestra] : «El marinero que perdió los calzoncillos»
from lib3d2 import *
import time,inspect,escenas1 as E1
from PIL import Image,ImageDraw,ImageFont
def mapa2_img():
    P=SKY+'/mapa2.png';W,H=3000,1500;im=Image.new('RGB',(W,H),(150,168,160));d=ImageDraw.Draw(im);pj=lambda a,b:((a+98)/46*W,(33-b)/23*H)
    A=dict(NA=[(-104,40),(-104,18),(-97.8,22.3),(-97.2,25.8),(-97,28),(-94.7,29.4),(-91.5,29.4),(-89.3,29.1),(-89,30.3),(-85.5,30),(-84,30),(-82.8,28.6),(-82.7,27.5),(-81.8,26),(-81.1,25.2),(-80.3,25.4),(-80.1,27),(-81.3,29.8),(-81,31.6),(-79,33.5),(-75,40)],CA=[(-104,18.5),(-97.8,22.2),(-96.2,19.2),(-94.5,18.2),(-91.8,18.6),(-90.6,19.6),(-90.3,21),(-87,21.5),(-87.5,19.5),(-88.3,18.4),(-88.3,16),(-86,15.9),(-83.3,15),(-83.6,12.5),(-83.6,11),(-82.2,9.2),(-80,9.3),(-77.4,8.6),(-76.8,8),(-75.5,10.6),(-74.8,11.1),(-73,11.4),(-71.7,12.4),(-71.4,11),(-71.6,9.5),(-70.8,10),(-70,12.1),(-68.3,10.8),(-66,10.6),(-64,10.3),(-62,10.7),(-60.8,9.2),(-57,6),(-57,4),(-104,4)],CU=[(-84.9,21.9),(-83,23),(-81,23.1),(-79.3,22.4),(-77,21.6),(-75.6,21),(-74.2,20.2),(-77.5,19.9),(-77.1,20.6),(-78.5,21),(-80.5,21.9),(-82.3,22.5),(-84,22)],HI=[(-74.4,18.4),(-72.7,18.4),(-72.8,19),(-73.4,19.8),(-71,19.9),(-69.8,19.6),(-68.4,18.7),(-70.2,18.3),(-71.4,17.7),(-72,18.2)],JA=[(-78.3,18.3),(-77.2,18.4),(-76.3,18),(-77.2,17.8)],PR=[(-67.2,18.4),(-65.7,18.4),(-65.8,18),(-67.2,18)],BA=[(-78.3,25.1),(-77.8,25.1),(-77.7,24),(-78.2,24.3)],BB=[(-78.9,26.7),(-77.2,26.8),(-77.2,26.1),(-77.9,26.6)])
    for lon in range(-95,-52,5):d.line([pj(lon,40),pj(lon,0)],fill=(128,146,140),width=2)
    for lat in range(10,35,5):d.line([pj(-104,lat),pj(-50,lat)],fill=(128,146,140),width=2)
    for q in A.values():
        q=[pj(*z) for z in q]
        for w,c in((26,(136,156,150)),(12,(118,140,136))):d.line(q+[q[0]],fill=c,width=w,joint='curve')
        d.polygon(q,fill=(205,184,140));d.line(q+[q[0]],fill=(70,52,38),width=5,joint='curve')
    for a,b in((-61.7,16.2),(-61.3,15.4),(-61,14.6),(-61,13.9),(-61.2,13.2),(-61.7,12.1),(-62.8,17.3),(-61.8,17.1)):x,y=pj(a,b);d.ellipse((x-10,y-14,x+10,y+14),fill=(205,184,140),outline=(70,52,38),width=3)
    def tx(s,a,b,z,c=(60,42,30)):
        f=ImageFont.truetype(AQUI+'/../mont.ttf',z);f.set_variation_by_axes([800]);x,y=pj(a,b);d.text((x,y),s,font=f,fill=c,anchor='mm')
    tx('CUBA',-80.2,24.3,60);tx('HAITÍ',-73,21,46);tx('M A R   C A R I B E',-74.5,14.8,72,(84,104,100));tx('FLORIDA',-86,31.4,50);tx('VENEZUELA',-67,9,50)
    a=np.asarray(im).astype(np.float32)/255;g=np.random.default_rng(3).normal(size=(12,24));g=np.asarray(Image.fromarray(((g-g.min())/(g.max()-g.min())*255).astype('uint8')).resize((W,H),3)).astype(np.float32)/255;n=np.random.default_rng(1).random((H//5,W//5));n=np.asarray(Image.fromarray((n*255).astype('uint8')).resize((W,H),3)).astype(np.float32)/255;a*=(.86+.18*n+.22*(g-.5))[...,None];a*=np.array([1,.94,.80]);yy,xx=np.mgrid[0:H,0:W]
    for u in(.25,.5,.75):a*=(1-.22*np.exp(-((xx/W-u)*600)**2))[...,None]
    a*=(1-.22*np.exp(-((yy/H-.5)*400)**2))[...,None];Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(P);return P
exec(inspect.getsource(E1.mesa_mapa).replace('mapa_img()','mapa2_img()').replace('-95)/160*LX','-262)/46*LX').replace('(68-b)/76*-LY','(33-b)/23*-LY').replace('def mesa_mapa','def mesa2'))
Z=1.45 # altura de la cubierta del submarino
def vaiven(a=.35):return lambda t:(V((0,0,a*math.sin(t*1.1))),(.03*math.sin(t*.9),.012*math.sin(t*1.2),0))
def en(p,h,x,y=0,z=Z,r=0):h.parent=p;h.location=(x,y,z);h.rotation_euler=(0,0,r);return h
def corre(p,h,T,x0,v,y=0,z=Z,r=0):
    h.parent=p
    for f in range(-1,int(T*G.fps)+3):t=f/G.fps;h.location=(x0+v*t*math.cos(r),y,z+.05*abs(math.sin(t*9)));h.rotation_euler=(.04*math.sin(t*9),.06,r);h.keyframe_insert('location',frame=f);h.keyframe_insert('rotation_euler',frame=f)
def vuelo(o,T,fn,gir=(2,3,1)):anim(o,lambda t:(fn(t),(gir[0]*t+.3,gir[1]*t,gir[2]*t+.4)),T)
def corb_mov(T,x0,y0,v,ang=0,cab=1.,ref=None,prof=0):
    c=corbeta();d=V((math.cos(ang),math.sin(ang),0));f=lambda t:V((x0,y0,0))+d*v*t+V((0,0,.55*cab*math.sin(t*1.5)));anim(c,lambda t:(f(t),(.05*math.sin(t*1.1),-.04*cab*math.sin(t*1.5+.6),ang)),T);e=estela(120,6,-28);e.parent=c;return c,f,d
from proa import ola_proa
def proa(T,f,d,n=14,r=4,alto=8):ola_proa(T,f,d,28.2,5,30,1.5 if alto<9 else 1.9,(.62,.69,.74),70,.6,11)
def contraluz(e=5,az=0,el=.35,col=(.55,.68,1)):
    l=bpy.data.lights.new('cl','SUN');l.energy=e;l.color=col;l.angle=.03;o=link(bpy.data.objects.new('cl',l));o.rotation_euler=V((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el))).to_track_quat('Z','Y').to_euler()
def e01(T):
    noche(T,0,.9);contraluz(3,.5,.5);s=submarino();anim(s,vaiven(),T);h=gente('art',0,'corre');corre(s,h,T,17,-2.2,-.35,r=pi);h.location;h=gente('hal',1.6,'corre')
    corre(s,h,T,19.6,2.6,.45,r=pi);camara(lambda t:((21.8-1.7*t,-2.3,3.0),(12-2*t,.1,2.7)),T,30,.4);rocio(T,(15,-3,.2),10,2,3,(.35,.4,.45))
def e02(T):
    noche(T,.2,.9);contraluz(4,.6,.5);s=submarino();anim(s,vaiven(),T);h=gente('hal2',.3,'brazos');en(s,h,11,0,r=0)
    c=calzones(1.05);t0=.95;vuelo(c,T,lambda t:V((11.1,0,2.35)) if t<t0 else V((11.1+2.75*(t-t0),-.62*(t-t0),2.35+1.5*(t-t0)-.55*(t-t0)**2+.3*math.sin(t*1.2))),(1.1,.8,1.6));camara(lambda t:((17.4-.25*t,-1.9,2.9),(11.8,-.1,2.75+.05*t)),T,33,.15)
def e03(T):mesa2(T,[((-65,24.5),(-74.6,17.6),.8,2.2,.08)],lambda t,P:(P(-73+1.2*t,7.6+.6*t,2.35-.3*t),P(-74.3,18.4)),42,2.6)
def e04(T):
    noche(T,-.4,1.1,1.75,n=11,centro=(200,0));contraluz(2.4,.3,.35);c=carguero();P=[(120,0),(330,40),(260,-160),(520,120),(470,-90),(160,190)]
    for i,(x,y) in enumerate(P):o=c if i==0 else copia(c);anim(o,lambda t,x=x,y=y,i=i:(V((x+5*t,y,.6*math.sin(t+i))),(.02*math.sin(t*.8+i),0,0)),T)
    camara(lambda t:((-15+6*t,-120+3*t,14),(170+5*t,0,12)),T,40,.12)
def e05(T):
    noche(T,-.2,.8,1.75);contraluz(3.4,.4,.35);s=submarino();e=estela(60,3,-28);e.parent=s;f=lambda t:V((7*t,0,.25*math.sin(t*1.1)));anim(s,lambda t:(f(t),(.03*math.sin(t),-.012*math.sin(t*1.1+.5),0)),T);h=gente('cap',0,'pie');en(s,h,.9,0,3.72);persona_b=persona(4,0,'binos');en(s,persona_b,-.6,.5,3.72,-.2);c=carguero()
    for i,(x,y) in enumerate(((620,250),(760,60),(900,330))):o=c if i==0 else copia(c);o.location=(x,y,0)
    rocio(T,(29,0,.4),14,2.2,4,(.38,.43,.48),mueve=lambda t:V((7*t,0,0)));camara(lambda t:((-27+8.5*t,-13+.5*t,6.5),(16+7*t,2,3.6)),T,33,.2)
def e06(T):
    noche(T,0,.9,1.75,niebla=3500);contraluz(3.4,.5,.45);s=submarino();s.location=(120,0,-.3);p=hidro();fp=lambda t:V((-8+58*t,4,46-9*t+4.2*max(0,t-1.1)**2));anim(p,lambda t:(fp(t),(-.08,.16-.13*min(1,t/1.6),0)),T);m=mat('carga',(.07,.075,.06),.5);q=M();q.tube((-.7,0,0),(.7,0,0),.28,m,n=16);b=q.obj()
    for i in range(4):
        o=b if i==0 else copia(b);t0=.85+i*.14;pi0=fp(t0)+V((0,(-1)**i*4,1.5));fz=lambda t,t0=t0,p0=pi0:p0+V((58*(t-t0),0,-6*(t-t0)-4.9*(t-t0)**2));anim(o,lambda t,t0=t0,fz=fz,i=i:(fp(t)+V((0,(-1)**i*4,1.5)) if t<t0 else (fz(t) if fz(t).z>-1 else V((0,0,-50))),(0,.3*max(0,t-t0),0)),T);tromba(T,2.25+i*.16,(104+i*11,(-1)**i*8,0),30,6)
    camara(lambda t:((38+26*t,-46+3*t,14+1.5*t),(64+34*t,2,30-9*t)),T,33,.35)
def e07(T):
    noche(T,-.2,1.1,1.75);contraluz(4,.5,.4);s=submarino();k=lambda t:eo(min(1,max(0,(t-.1)/1.7)));anim(s,lambda t:(V((4*t,0,-7.5+7.5*k(t)+.3*math.sin(t*2)*k(t))),(.04*math.sin(t),-.20*(1-k(t))**.7-.02,0)),T);rocio(T,(6,0,.3),44,7,11,(.38,.44,.5),dirx=-.4);rocio(T,(24,0,.3),24,4,9,(.38,.44,.5));camara(lambda t:((44-1.5*t,-25+1*t,5.5),(9,0,3.4)),T,34,.4)
def eo(k):return 1-(1-k)**3
def e08(T):
    noche(T,-.3,1.7,1.7,esp=1);contraluz(4.5,.5,.4);c,f,d=corb_mov(T,0,0,9);proa(T,f,d,20,5,11);camara(lambda t:((49+10.5*t,-17+.6*t,5+.4*t),(14+9*t,0,8.2)),T,34,.4);reflector(None,None,T,40000,.05,150,lambda t:(f(t)+V((4.2,-3,11.6)),f(t)+V((90,34-6*t,2))))
def e09(T):
    noche(T,-.1,1.4,1.7,esp=1);contraluz(4,.5,.4);s=submarino();anim(s,lambda t:(V((5*t,8.4+1.2*t,.2*math.sin(t))),(.05,0,.10)),T);c,f,d=corb_mov(T,-62,-1.5,27,0);proa(T,f,d,22,5,11);camara(lambda t:((44-1*t,-13,10-.5*t),(-10+17*t,3,4.4)),T,31,.5)
def e10(T):
    noche(T,.4,1.,1.6);contraluz(3,.8,.7);s=submarino();s.rotation_euler=(0,0,.5);c=corbeta();w=.62;R=62;a=lambda t:-2.2+w*t;fa=lambda t:V((R*math.cos(a(t)),R*math.sin(a(t)),0));anim(c,lambda t:(fa(t),(.13,0,a(t)+pi/2+.12)),T)
    for i in range(70):
        b=a(0)+(-1.05+i*(1.05+w*T)/70);z=random.uniform(3,6.5);q=V((R*math.cos(b)*random.uniform(.96,1.04),R*math.sin(b)*random.uniform(.96,1.04),.8));puff(T,lambda t,b=b,z=z,q=q:(q,z*(1+.25*max(0,a(t)-.42-b)),0 if b>a(t)-.42 else .55*max(0,1-(a(t)-.42-b)/1.3)),'espuma',(.36,.42,.47))
    camara(lambda t:((-20+4*t,-34,150-8*t),(6,-4,0)),T,38,.15);reflector(None,None,T,90000,.09,110,lambda t:(fa(t)+V((0,0,12)),V((0,0,2))))
def lados(T,sep=11):
    s=submarino();anim(s,lambda t:(V((2*t,sep,.25*math.sin(t*1.1))),(.03,0,0)),T);c=corbeta();anim(c,lambda t:(V((1.2*t,0,.35*math.sin(t*1.3))),(.035*math.sin(t),0,0)),T);return s,c
def e11(T):
    noche(T,-.2,1.1,1.75);contraluz(4,1.1,.5);s,c=lados(T);sep=11
    for i,x in enumerate((-13.4,-12.2,-10.8,-9.2)):h=gente('marino',i,'brazos' if i%2 else 'pie');en(c,h,x,3.95,3.5,pi/2-.2+.1*i)
    for i,x in enumerate((-1.2,.2,1.1)):h=gente(['ale','cap','ale'][i],i,'brazos' if i!=1 else 'pie');en(s,h,x,(-1)**i*.4,3.72,-pi/2)
    b=botella()
    for i in range(8):
        o=b if i==0 else copia(b);t0=.1+i*.36;p0=V((-13+1.4*(i%4),4.4,5.5));p1=V((-.8+.5*(i%4)+2*t0,sep-.4,4.6));D=1.05;fz=lambda t,t0=t0,p0=p0,p1=p1:p0.lerp(p1,(t-t0)/D)+V((0,0,13*((t-t0)/D)*(1-(t-t0)/D)*.8));anim(o,lambda t,t0=t0,fz=fz,i=i:(fz(t) if t0<=t<t0+D else V((0,0,-60)),(5*t+i,2*t,i),4.2),T)
    reflector(None,None,T,30000,.07,60,lambda t:(V((4+1.2*t,3,11)),V((2*t,sep,3.4))));camara(lambda t:((-20.5+.9*t,6.1,5.9),(-6+.6*t,7.6,4.35)),T,30,.35)
def e12(T):
    noche(T,-.2,1.,1.75);contraluz(4,1.0,.5);s=submarino();anim(s,vaiven(.2),T);b=botella();r=random.Random(3)
    for i in range(12):
        o=b if i==0 else copia(b);p0=V((8+r.uniform(-1,3),-9+r.uniform(-1,1),4.6+r.random()));p1=V((r.uniform(-1,2),r.uniform(-1.3,0),r.uniform(2.6,5)));t0=-.5+i*.24;D=1.5;fz=lambda t,t0=t0,p0=p0,p1=p1:p0.lerp(p1,(t-t0)/D)+V((0,0,3.2*((t-t0)/D)*(1-(t-t0)/D)));anim(o,lambda t,t0=t0,fz=fz,i=i:(fz(t) if t0<=t<t0+D else V((0,0,-60)),(1.9*t+i,.8*t+i*.3,i),2.1),T)
    for i,x in enumerate((-1,.3,1.2)):h=gente(['ale','cap','ale'][i],i,'brazos');en(s,h,x,(-1)**i*.3,3.72,-pi/2+.6)
    l=bpy.data.lights.new('l','SPOT');l.energy=9000;l.spot_size=.5;l.color=(.9,.95,1);o=link(bpy.data.objects.new('l',l));o.location=(16,-22,12);o.rotation_euler=(V((1,0,4))-o.location).to_track_quat('-Z','Y').to_euler();camara(lambda t:((9.3-.35*t,-9.6+.35*t,5.3),(1,-.6,4.5)),T,42,.25,7.5,2.2)
def e13(T):
    noche(T,-.2,1.3,1.75,esp=1);contraluz(4,.6,.4);t0=1.36;s=submarino();anim(s,lambda t:(V((0,-.0+3.4*eo(max(0,min(1,(t-t0)/1.6))),.2*math.sin(t))),(-.38*math.exp(-max(0,t-t0)*.7)*min(1,max(0,t-t0)*5),0,pi/2 if 0 else .06*max(0,min(1,t-t0)))),T)
    c=corbeta();y=lambda t:-32.5-2.6+(0 if t>t0 else (t-t0)*17)+2.2*eo(max(0,min(1,(t-t0)/1.2)));fc=lambda t:V((-9,y(t),.35*math.sin(t*1.4)+.9*math.exp(-max(0,t-t0)*1.2)*(t>t0)));anim(c,lambda t:(fc(t),(0,-.075*math.exp(-max(0,t-t0)*1.1)*(t>t0),pi/2)),T);e=estela(110,6,-28);e.parent=c;proa(T,fc,V((0,1,0)),16,4,8)
    for i in range(3):tromba(T,t0+i*.05,(-9+i*3-3,-1.5,0),17,5,(.42,.47,.52))
    explosion(T,t0,(-9,-1.8,1.6),3.6,False,8);camara(lambda t:((23-1.2*t,-19+.8*t,6),(-4,-6+3*min(1,t/t0),3.8)),T,32,.25+0);sh=[random.uniform(-1,1) for _ in range(9)]
def e14(T):
    noche(T,-.2,1.,1.8);contraluz(4.5,2.2,.45);c=corbeta();anim(c,lambda t:(V((0,0,.2*math.sin(t*1.2))),(.02*math.sin(t),0,0)),T)
    for i in range(12):h=gente('hal' if i==1 else 'art',i,'pie');en(c,h,-13.5+i*1.15,-3.95,3.5,-pi/2+random.uniform(-.25,.25))
    l=bpy.data.lights.new('l','SPOT');l.energy=5200;l.spot_size=.9;l.color=(1,.86,.66);o=link(bpy.data.objects.new('l',l));o.location=(-14,-15,10);o.rotation_euler=(V((-8,-4,4))-o.location).to_track_quat('-Z','Y').to_euler();camara(lambda t:((-18.2+2.1*t,-7.9,5.0),(-10.5+1.9*t,-3.9,4.55)),T,33,.12)
def e15(T):
    noche(T,-.2,.9,1.8);contraluz(4,2.3,.45);s=submarino();anim(s,vaiven(),T);h=gente('hal',.3,'pie');en(s,h,11.4,-.5,r=-.5);h=gente('art',1.2,'pie');en(s,h,10.8,.75,r=-.35);l=bpy.data.lights.new('l','SPOT');l.energy=2600;l.spot_size=.5;l.color=(1,.9,.76);o=link(bpy.data.objects.new('l',l));o.location=(24,-8,7);o.rotation_euler=(V((11,0,2.5))-o.location).to_track_quat('-Z','Y').to_euler();camara(lambda t:((16.2-.35*t,-2.4+.2*t,2.75),(11,.1,2.5)),T,38,.1,5,2.5)
def e16(T):
    noche(T,-.2,.9,1.8);contraluz(4,2.3,.45);s=submarino();anim(s,vaiven(.2),T);t0=.75;h=gente('hal',.9,'brazos');h.parent=s
    for f in range(-1,int(T*G.fps)+3):
        t=f/G.fps;z=Z+(3.6*(1-(t/t0)**2) if t<t0 else -.0);h.location=(11-1.6*max(0,t0-t),-1.9*max(0,(t0-t)/t0),z);h.rotation_euler=(0,.12*(t<t0),-.6);sq=1-.16*math.exp(-abs(t-t0-.06)*14)*(t>=t0);h.scale=(1,1,sq)
        for d in('location','rotation_euler','scale'):h.keyframe_insert(d,frame=f)
    l=bpy.data.lights.new('l','SPOT');l.energy=2600;l.spot_size=.6;l.color=(1,.9,.76);o=link(bpy.data.objects.new('l',l));o.location=(24,-8,7);o.rotation_euler=(V((11,0,3))-o.location).to_track_quat('-Z','Y').to_euler();rocio(T,(9,-3,.2),10,2,3,(.35,.4,.45));camara(lambda t:((16.4-.9*max(0,t-.8),-2.9+.4*max(0,t-.8),2.5),(11,-.3,3.1-.65*min(1,t/t0))),T,33,.35)
def e17(T):
    noche(T,.1,.9,1.8);contraluz(5,.5,.45);c=calzones(2.2);vuelo(c,T,lambda t:V((.5*math.sin(t*1.4),1.4*t,5.4+.35*math.sin(t*2.2)-.12*t)),(.5,.7,.9));l=bpy.data.lights.new('l','SPOT');l.energy=1500;l.spot_size=.6;l.color=(1,.92,.8);o=link(bpy.data.objects.new('l',l));o.location=(-4,-7,8);o.rotation_euler=(V((0,1,5.3))-o.location).to_track_quat('-Z','Y').to_euler();camara(lambda t:((.4,-5.2+1.1*t,4.9),(.25*math.sin(t*1.4),1.4*t,5.15)),T,40,.12)
def e18(T):
    noche(T,-.1,.9,1.8);contraluz(4,.4,.45);s=submarino();anim(s,vaiven(),T);h=gente('hal2',1.5,'corre');corre(s,h,T,16.8,-0 if 0 else 2.7,-.1,r=pi);c=calzones(1.05);vuelo(c,T,lambda t:V((15.6+1.2*t,-.9-1.5*t,2.4+2.2*t-2.1*t*t)) if t<1.75 else V((0,0,-40)),(3,2,2));l=bpy.data.lights.new('l','SPOT');l.energy=3000;l.spot_size=.6;l.color=(1,.9,.76);o=link(bpy.data.objects.new('l',l));o.location=(28,-9,8);o.rotation_euler=(V((12,0,2.5))-o.location).to_track_quat('-Z','Y').to_euler();camara(lambda t:((21-1.8*t,-1.6,3.),(12.5-1.8*t,-.2,2.75)),T,32,.4)
def e19(T):
    noche(T,-.2,1.3,1.8,esp=1);contraluz(4,2.4,.45);s=submarino();anim(s,lambda t:(V((0,0,-.35*math.sin(min(pi,t*1.6)))),(.14*math.sin(min(pi,t*1.5)),0,0)),T);k=lambda t:min(1,max(0,(t-.55)/.8));b=lambda t:min(1,max(0,(t-2.)/.9));h=gente('hal2',1.1,'brazos');h.parent=s;p=gente('art',.6,'corre');p.parent=s
    for f in range(-1,int(T*G.fps)+3):
        t=f/G.fps;y=-.5-2.9*k(t)+2.3*b(t);h.location=(10.8,y,Z-1.5*k(t)+1.35*b(t));h.rotation_euler=(.9*k(t)*(1-b(t)),0,-.4);p.location=(12.6-1.*min(1,max(0,t-.9)),.6-.75*min(1,max(0,t-1.)),Z);p.rotation_euler=(0,.15*min(1,max(0,t-1)),pi+.7*min(1,t))
        for o in(h,p):o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f)
    for i in range(60):
        a=random.random();x=random.uniform(4,18);z=random.uniform(.5,1.4);t0=.25+.25*random.random();puff(T,lambda t,a=a,x=x,z=z,t0=t0:(V((x,5-9.5*max(0,t-t0)*(.8+.4*a),1.5+3.6*a*math.sin(min(pi,max(0,t-t0)*2.4)))),z*(1+.5*max(0,t-t0)),0 if t<t0 else .7*max(0,1-(t-t0)/1.35)),'espuma',(.40,.46,.51))
    l=bpy.data.lights.new('l','SPOT');l.energy=3200;l.spot_size=.6;l.color=(1,.9,.76);o=link(bpy.data.objects.new('l',l));o.location=(24,-9,8);o.rotation_euler=(V((11,-1,2))-o.location).to_track_quat('-Z','Y').to_euler();camara(lambda t:((18.6-.3*t,-5.6+.2*t,3.7),(10.9,-1.7,1.5)),T,31,.45)
def e20(T):
    noche(T,-.2,.9,1.8);contraluz(4.5,2.2,.5);s=submarino();anim(s,vaiven(.2),T);h=gente('hal2',.7,'brazos');h.parent=s
    for f in range(-1,int(T*G.fps)+3):t=f/G.fps;h.location=(2.98,0,1.9+.75*t+.06*math.sin(t*10));h.rotation_euler=(0,0,pi);h.keyframe_insert('location',frame=f);h.keyframe_insert('rotation_euler',frame=f)
    h=gente('art',.3,'pie');en(s,h,4.6,-.7,r=pi-.2);camara(lambda t:((9.4,-3.4,2.3+.2*t),(2.6,0,3.3+.2*t)),T,32,.3)
def e21(T):
    noche(T,-.2,.9,1.8);contraluz(4,2.4,.5);s=submarino();anim(s,vaiven(.2),T)
    for i,(x,y) in enumerate(((3.9,-.7),(4.5,.75))):h=gente('ale',i*2,'corre');corre(s,h,T if 0 else 1.,x,1.1,y);[h.keyframe_insert('location',frame=int(T*G.fps)+4)]
    for i,(x,y,k) in enumerate(((11.6,-.75,'art'),(12.4,.65,'hal2'))):h=gente(k,.5,'pie');en(s,h,x,y,r=pi);q=M();q.box((.52,-.24,1.02),(.2,.03,.05),negro());q.box((.45,-.24,.96),(.05,.03,.13),negro());g=q.obj();g.parent=h
    for i,t0 in enumerate((2.12,2.38,2.66)):fogonazo(T,t0,(11.6-.72 if i%2==0 else 12.4-.72,-.5 if i%2==0 else .9,Z+1.05))
    camara(lambda t:((15.4-.35*t,-1.7,3.25),(6.2,.1,2.5)),T,33,.25)
def e22(T):
    noche(T,-.2,.9,1.8);contraluz(4,2.4,.5);s=submarino();anim(s,vaiven(.2),T)
    for i in range(9):h=gente('cap' if i==2 else 'ale',i,'brazos');en(s,h,4.2+i*.62,(-1)**i*.75+random.uniform(-.2,.2),r=random.uniform(-.3,.3))
    h=gente('art',.5,'pie');en(s,h,12.4,.5,r=pi);l=bpy.data.lights.new('l','SPOT');l.energy=5200;l.spot_size=.6;l.color=(1,.92,.8);o=link(bpy.data.objects.new('l',l));o.location=(26,-14,9);o.rotation_euler=(V((7,0,2.5))-o.location).to_track_quat('-Z','Y').to_euler();camara(lambda t:((15.8-.4*t,-2.2+.2*t,3.35),(6.5,0,2.65)),T,34,.15)
def linterna(h,T):
    l=bpy.data.lights.new('li','SPOT');l.energy=260;l.spot_size=.62;l.spot_blend=.6;l.color=(1,.95,.82);l.shadow_soft_size=.03;o=link(bpy.data.objects.new('li',l));o.parent=h
    for f in range(-1,int(T*G.fps)+3):t=f/G.fps;o.location=(.45,-.24,1.1);o.rotation_euler=V((-1,-.35*math.sin(t*1.9),-.05+.22*math.sin(t*1.3))).to_track_quat('Z','Y').to_euler();o.keyframe_insert('rotation_euler',frame=f)
def e23(T):
    sala();lamina(T,lambda t:.14+.05*t);h=gente('hal2',.8,'pie');linterna(h,T);anim(h,lambda t:(V((.5+.55*t,.25,.02+.03*abs(math.sin(t*5)))),(0,.03,.12*math.sin(t*1.4))),T);G.s.view_settings.exposure=1.;camara(lambda t:((-2.2+.45*t,-.75,1.9),(3.,.2,1.35)),T,28,.2)
def e24(T):
    noche(T,-.2,1.2,1.75,esp=1);contraluz(4,.6,.4);s=submarino();anim(s,lambda t:(V((-2,0,-.7-.62*t)),(.10+.05*t,-.06-.022*t,0)),T)
    for x in(-24,-12,0):burbujas(T,(x,0,-.3),14,2.6,3,(.5,1.5),2.6)
    rocio(T,(-16,0,.2),26,5,6,(.38,.44,.5),dirx=.3);camara(lambda t:((25-1*t,-21,7.5),(3,0,2.)),T,36,.3)
def e25(T):
    sala();lamina(T,lambda t:.55+.42*t);h=gente('hal2',.8,'brazos');anim(h,lambda t:(V((3.6-.35*t,.1,.02+.1*t)),(.05*math.sin(t*3),0,pi)),T);G.s.view_settings.exposure=1.
    for y,z,s in((-2.,2.7,1),(1.9,2.3,-1)):
        for i in range(26):a=random.random();q=random.uniform(.08,.2);puff(T,lambda t,a=a,y=y,z=z,s=s,q=q:(V((5.4,y+s*1.3*((a+t*1.9)%1),z-2.3*((a+t*1.9)%1)**2)),q*(1+1.4*((a+t*1.9)%1)),.6),'espuma',(.30,.36,.36))
    camara(lambda t:((-.9+.2*t,-.6,1.75+.25*t),(4,.1,1.45+.15*t)),T,28,.45)
def e26(T):
    bajo_agua((.012,.085,.13),11,.75);h=gente('hal2',2,'brazos');anim(h,lambda t:(V((.12*math.sin(t*4),0,-3.6+1.75*t)),(.14*math.sin(t*5),.22+.08*math.sin(t*4),.5+.2*math.sin(t*2))),T);k=mat('tubo',(.05,.07,.08),.7,0,.4,3);q=M();N=30;q.loft([[(1.35*math.cos(a*2*pi/N),1.35*math.sin(a*2*pi/N)+.6,z) for a in range(N)] for z in(-7,5.5)],k,False)
    for i in range(24):q.tube((-.28,1.72,-6.5+i*.38),(.28,1.72,-6.5+i*.38),.025,mat('metal',(.35,.35,.36),.35,.9))
    f=[p for p in range(len(q.f))];o=q.obj();o.location=(0,0,0);bo=o.modifiers.new('b','BOOLEAN');cu=M();cu.box((0,-2.2,-2),(6,4.2,20),k);cb=cu.obj();cb.hide_render=True;cb.display_type='WIRE';bo.object=cb;bo.operation='DIFFERENCE';bo.solver='EXACT'
    dq=M();n=40;dq.add([(1.33*math.cos(a*2*pi/n),1.33*math.sin(a*2*pi/n)+.6,5.6) for a in range(n)],[tuple(range(n))],mat('luzagua',(.55,.85,1),.5,emi=5));dq.obj();l=bpy.data.lights.new('l','SPOT');l.energy=3800;l.spot_size=1.1;l.color=(.6,.88,1);l.shadow_soft_size=.4;ob=link(bpy.data.objects.new('l',l));ob.location=(0,.2,5.2);burbujas(T,(0,.1,-4.5),60,.7,1.6,(.02,.10),7);camara(lambda t:((.5,-4.4,-3.6+1.2*t),(0,.2,-1.6+1.6*t)),T,32,.25)
def e27(T):
    noche(T,-.2,.8,1.8,esp=.5);contraluz(3,1.,.45);c=corbeta();anim(c,lambda t:(V((26+1*t,30,.3*math.sin(t))),(.02*math.sin(t),0,pi+.5)),T);Q=[(3,-1,'hal2'),(4.5,1.4,'art'),(7,-.6,'ale'),(8.6,2.4,'ale'),(6,4,'cap'),(10.4,.2,'ale'),(1.5,3.2,'ale')]
    for i,(x,y,k) in enumerate(Q):h=gente(k,i,'brazos');anim(h,lambda t,x=x,y=y,i=i:(V((x+.1*math.sin(t+i),y,-1.18+.22*math.sin(t*1.6+x*.5))),(.08*math.sin(t*1.3+i),.05,-2.6+.5*math.sin(i*2.))),T)
    reflector(None,None,T,26000,.10,60,lambda t:(V((22,27,11)),V((5+1.2*math.sin(t),1,.3))));camara(lambda t:((-3.6+.3*t,-6.2+.2*t,1.75),(9,8,2.3)),T,30,.3)
def e28(T):
    bajo_agua((.008,.055,.095),48,.9);s=submarino();anim(s,lambda t:(V((0,0,-1.8*t)),(.12+.03*t,.34+.05*t,0)),T)
    for x in(-20,-4,12):burbujas(T,(x,0,1),26,2.6,5,(.25,1.1),22,mueve=lambda t:V((0,0,-1.8*t)))
    for i in range(5):l=bpy.data.lights.new('h','SPOT');l.energy=26000;l.spot_size=.12;l.color=(.5,.85,1);o=link(bpy.data.objects.new('h',l));o.location=(-24+i*12,-6,50);o.rotation_euler=(.1,.1,0)
    camara(lambda t:((30-2*t,-46,-4),(0,0,1.5-.8*t)),T,40,.1)
def e29(T):
    w=bpy.data.worlds.new('w');G.s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.03,.035,.05,1);G.fog=(900,(0,0,0));pl=mat('plata',(.78,.79,.80),.2,1,.1,5);q=M();q.box((0,.45,0),(30,.1,30),mat('tercio2',(.012,.018,.035),.95,0,.4,.8,.05));q.obj();q=M()
    for a in range(4):
        an=a*pi/2;R=lambda r,s:(r*math.cos(an)-s*math.sin(an),r*math.sin(an)+s*math.cos(an));P=[R(.18,-.16),R(1.02,-.42),R(1.12,-.2),R(1.15,0),R(1.12,.2),R(1.02,.42),R(.18,.16)];n=len(P);q.add([(x,-.09,z) for x,z in P]+[(x,.05,z) for x,z in P]+[(x*.55,-.17,z*.55) for x,z in P],[(i,(i+1)%n,14+(i+1)%n,14+i) for i in range(n)]+[tuple(range(14,21))]+[(i,(i+1)%n,7+(i+1)%n,7+i) for i in range(n)],pl)
    q.tube((0,0,0),(0,-.24,0),.40,pl,.37,40);N=40;q.loft([[((.30+.035*math.cos(b))*math.cos(a*2*pi/N),-.24+.035*math.sin(b),(.30+.035*math.cos(b))*math.sin(a*2*pi/N)) for b in[c*pi/4 for c in range(8)]] for a in range(N+1)],pl,False)
    for a in range(24):q.tube((.31*math.cos(a*pi/12),0,1.38+.31*math.sin(a*pi/12)),(.31*math.cos((a+1)*pi/12),0,1.38+.31*math.sin((a+1)*pi/12)),.04,pl)
    for x,wd,c in((-.38,.38,(.02,.035,.12)),(0,.38,(.78,.78,.76)),(.38,.38,(.02,.035,.12))):q.loft([[(x-wd/2,-.05-.05*math.sin(k*5),1.62+k*2.7),(x+wd/2,-.05-.05*math.sin(k*5),1.62+k*2.7),(x+wd/2,-.02,1.62+k*2.7),(x-wd/2,-.02,1.62+k*2.7)] for k in[i/16 for i in range(17)]],mat(f'cinta{x}',c,.85,0,.06,40))
    o=q.obj();anim(o,lambda t:((0,0,0),(0,0,.42-.34*t)),T)
    for p,e,c in(((-3.5,-4,4),330,(1,.9,.76)),((4,-2.5,1),190,(.55,.7,1)),((0,-5,-3),80,(1,.75,.5))):l=bpy.data.lights.new('l','AREA');l.size=1.6;l.energy=e;l.color=c;ob=link(bpy.data.objects.new('l',l));ob.location=p;ob.rotation_euler=(-V(p)).to_track_quat('-Z','Y').to_euler()
    camara(lambda t:((.5-.3*t,-8.2+.5*t,.7),(0,0,.95)),T,54,.03,7.8,2)
def e30(T):
    cielo('tarde',.05,1,3,exp=.15,niebla=7000);mar(T,.45,6,espuma=.3,col=(.015,.05,.07));c=calzones(1.6);anim(c,lambda t:(V((.35*t,0,.16+.10*math.sin(t*1.5))),(1.35+.08*math.sin(t*1.4),.10*math.sin(t*1.8),.7+.12*t)),T);camara(lambda t:((-3.3+.45*t,-1.5+.1*t,1.05-.1*t),(1.4+.3*t,.1,.35)),T,36,.12)
def e31(T):
    cielo('tarde',.12,1,3.2,exp=.15,niebla=7000);mar(T,.9,9,espuma=.6,col=(.015,.05,.07));c,f,d=corb_mov(T,0,0,8);proa(T,f,d,14,4,6);camara(lambda t:((-46+9*t,-27,7.5),(12+8*t,2,8)),T,36,.15)
CORTES=[('01',0),('02',2.83),('03',6.11),('04',8.99),('05',11.31),('06',14.51),('07',17.79),('08',20.11),('09',22.75),('10',25.39),('11',27.95),('12',31.2),('13',33.71),('14',37.39),('15',41.5),('16',43.63),('17',46.67),('18',48.51),('19',50.91),('20',54.35),('21',55.79),('22',58.91),('23',61.39),('24',64.11),('25',66.35),('26',68.75),('27',71.55),('28',75.23),('29',77.31),('30',79.07),('31',82.23)];FIN=84.3
if __name__=='__main__':
    d,q=sys.argv[1:3];mu=len(sys.argv)>3;gr_=mu and sys.argv[3][0]=='g'
    if gr_:sys.argv[3]=sys.argv[3][1:] # g.5 : un cuadro a tamaño real
    for k in(q.split(',') if q!='todo' else [c[0] for c in CORTES]):
        i=[c[0] for c in CORTES].index(k);T=(CORTES[i+1][1] if i+1<len(CORTES) else FIN)-CORTES[i][1];t=time.time()
        try:
            escena(*((270,480,8) if mu and not gr_ else (1080,1920,8)),15);TI[0]=None;globals()['e'+k](T)
            if mu:f=int(T*G.fps*(float(sys.argv[3]) if sys.argv[3]!='m' else .6));render(f'{d}/{k}',T,[f]);os.replace(f'{d}/{k}/{f:04d}.jpg',f'{d}/m{k}.jpg')
            else:render(f'{d}/{k}',T)
            print('ok',k,round(T,2),round(time.time()-t,1),flush=True)
        except Exception as e:import traceback;traceback.print_exc();print('ERROR',k,e,flush=True)
