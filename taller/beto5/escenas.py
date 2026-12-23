# tomas de la parte 5. Usa el motor, los personajes y los lugares de ../beto, ../beto2, ../beto3 y ../beto4
import sys,os,importlib.util
AQ=os.path.dirname(os.path.abspath(__file__));V1,V2,V3,V4=[os.path.join(AQ,'..',x) for x in('beto','beto2','beto3','beto4')];sys.path[:0]=[AQ];sys.path+=[V4,V3,V2,V1]
import tomas
sp=importlib.util.spec_from_file_location('escenas4',os.path.join(V4,'escenas.py'));E4=importlib.util.module_from_spec(sp);sp.loader.exec_module(E4)
globals().update({k:v for k,v in vars(E4).items() if not k.startswith('__')})
sys.path.insert(0,AQ)
from extra5 import *
hacer5(A,B,J);E1.TODAS[:]=list(COL)
SOMB=[o for o in J.H.children if o.location.z>=.9] # sombrero de chef de Bruno
ROJO=[(m,tuple(m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value),tuple(m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value)) for m,e_ in C.brillo]
def rojo(k):
    r=rgb('d00a04')
    for m,a,b in ROJO:
        i=m.node_tree.nodes['Principled BSDF'].inputs;i['Base Color'].default_value=[x*(1-.94*k)+y*.94*k for x,y in zip(a,r)];i['Emission Color'].default_value=[x*(1-.97*k)+y*.97*k for x,y in zip(b,r)]
JE=.95
def jefe(t,x=0,y=-1.6,z=0,g=pi,gorra=False,rod=True,**k):
    k={'cad':.012*sin(t*2.7),**k};J.pon((x,y,z),g,esc=JE,**k);visible(J.rod,rod);[visible(o,not gorra) for o in SOMB]
    if gorra:COL['gorra5'].hide_render=False
def sudor(t):
    COL['sudor'].hide_render=False;A['sudor'].parent=J.H
    for i,(g,z) in enumerate(A['gotas']):q=(t*.8+i*.37)%1;g.location.z=z-.30*q*q;s_=min(1,q*5)*(1-max(0,q-.8)*4);g.scale=(s_,)*3
def ch2(p,rot,pa,esc=1.25):h=A['chancla2'];h.parent=pa;h.location=p;h.rotation_euler=rot;h.scale=(esc,)*3
CALLE5={'dosmil','comi','reparte'};PANT={'panteon','quien'}
def toma(n,t,u,T_):
    for i in range(4):A[f's{i+1}']=SALA[i]
    for x in SALA+BOD+DES:x.data.energy=0
    BG.inputs[1].default_value=.55;brilloC(1);brilloL(1);rojo(0);em(A['rend'],1.2);em(A['humo'],.35);em(A['luzv'],.001);em(A['lat'],.01);A['luzesc'].data.energy=0;A['puerta'].rotation_euler.z=0;A['puerta2'].rotation_euler.z=1.75;A['puerta2'].location=(-.57,-4.45,0);A['sotano'].rotation_euler=(0,0,0);A['sotano'].location=(0,4.40,0);A['pd'].rotation_euler.z=0;A['faro'].data.energy=0
    A['cpizza'].hide_render=True;llamitas(T_);A['baul'].location=(0,-1.9,0);A['baul'].rotation_euler=(0,0,0)
    for h,s in A['hojas']:h.rotation_euler.z=-s*1.75
    SALA[2].data.color=rgb('ff7a3a')[:3];SALA[3].data.color=rgb('7fc4ff')[:3];A['moto'].parent=None;A['moto'].rotation_euler=(0,0,0)
    for o in('cel','cel2','llave','tajada','rueda','queso','escoba','cel3','chancla','chancla2','billete','cobija','olla','plancha','cajagato','dospi','caja','peso','ticket'):A[o].parent=None;A[o].scale=(1,1,1);A[o].rotation_euler=(0,0,0);A[o].location=(0,0,0)
    w=.02*sin(T_*2.2);hx=.05*sin(T_*3.1)
    # ================= PANTEON
    if n in PANT:
        ver('panteon','ojos5') if n=='quien' else ver('panteon');BG.inputs[1].default_value=.5
        if n=='panteon':cam((.30-.2*u,-2.9+1.1*u,1.25),(0,9,2.1),27,.02)
        else:
            for i,v in enumerate(A['ojos5']):
                q=sv(.15+(i*7%30)*.045,.30+(i*7%30)*.045,t);b_=(t*1.0+i*.41)%2.3;v.scale=((q+.001)*1.7,)*2+((q+.001)*(.15 if b_<.1 else 1.7),);v.location.z=(1.26 if i%4!=2 else 1.5)-.25*(1-q)
            cam((-.25+.3*u,-1.9+.8*u,1.65),(0,7,1.45),27,-.03)
    # ================= CALLE
    elif n in('dosmil','comi'):
        ver('calle','jefe','caja') if n=='dosmil' else ver('calle','jefe','tajada');y=-5.6
        if n=='dosmil':jefe(t,0,y,0,0,True,False,cab=(.0,.10*sin(t*2.4),.1),cara=car('jefe',T_,.9,'sonrie',bh=.5),R=(-.37,-.54,1.02),L=(.37,-.54,1.02));A['caja'].parent=J.r;A['caja'].location=(0,-.58,1.02)
        else:
            m_=.05*abs(sin(t*8));h=A['tajada'];h.parent=J.r;h.location=(0,-.72,1.40+m_);h.rotation_euler=(-.95,0,0);h.scale=(1.5,)*3
            jefe(t,0,y,0,0,True,False,cab=(.04,.07*sin(t*8),.0),R=(-.15,-.56,1.22+m_),L=(.15,-.56,1.22+m_),cara=car('jefe',T_,0 if t<.7 else .8,'x',fija=('A','m')[int(t*6)%2],bh=.5,gx=.8 if t>.7 else 0))
        luces('calle',(0,y,0),0,1.,1.);cam((.1,y-3.1,1.72),(0,y,1.62),46)
    elif n=='reparte':
        ver('calle','jefe','moto');x=-17.5+t*7.5;y=-9.6;m=A['moto'];m.location=(x,y,.02*sin(t*21));m.rotation_euler=(0,.02*sin(t*3),pi/2)
        for z in A['ruedas']:z.rotation_euler=(t*-17,pi/2,0)
        A['faro'].data.energy=160
        jefe(t,x-.42,y,.17+.02*sin(t*21),pi/2,True,False,cab=(.0,.05*sin(t*3),.25+hx),R=(-.33,-.78,1.06),L=(.33,-.78,1.06),mR='puno',mL='puno',inc=.12,pie={'R':(-.17,-.42,.19),'L':(.17,-.42,.19)},cad=-.13,cara=car('jefe',T_,.7,'triste',br=-.8,gx=.3,lag=.5));luces('calle',(x,y,0),pi/2+.35,1.0,1.2);cam((x+4.9,y-1.7,1.15),(x,y,1.38),42,.03)
    # ================= PUERTA
    elif n in('patea','esboss'):
        if n=='patea':
            ver('sala');g=0
            for x in(.12,.62,1.12):
                if 0<=t-x<.25:g=math.exp(-(t-x)*12)
            A['puerta2'].rotation_euler.z=.10*g;A['puerta2'].location=(-.57+.01*g*sin(t*90),-4.45+.08*g,.02*g);luces('sala',(0,-3.4,0),pi,.8,.3);cam((.25,-.9,1.35),(0,-4.45,1.35+.03*g),40,.03)
        else:
            q=sv(0,.13,t);A['puerta2'].rotation_euler.z=1.9*q-.12*sin(t*22)*math.exp(-t*5)*(q>=1);ver('sala','jefe');y=-4.35+.25*sv(.1,.5,t);jefe(t,0,y,0,pi,cab=(.05,.04*sin(t*6),0),inc=.05,R=(-.62,-.1,1.05),mR='puno',L=(.62,-.1,1.05),mL='puno',cara=car('jefe',T_,.7,'E',br=1.4));luces('sala',(0,y,0),pi,.62,1.3);cam((.15,-.75,1.05),(0,-4.3,1.5),42,.03)
    # ================= SALA: Beto solo
    elif n in('inicio','perdon','pide','thank','repente','sorry','ghosts','what','sedice','lodije','bien','boss','easy','medianoche','bro','voy','ustedes'):
        L_=['sala','beto','hueco'];a,b=temblor(t,.016 if n=='what' else .006 if n in('sorry','bro','medianoche') else 0);x=0;y=-.3;z=0;d=3.05;l=47;mz=1.68;cz=1.75;kw={}
        if n=='inicio':q=abs(sin(t*5));kw=dict(cab=(-.04,.10*sin(t*5),0),cad=.03*q-.02,R=(-.5,-.42,1.45+.06*sin(t*9)),L=(.5,-.42,1.45+.06*sin(t*9+2)),cara=car('beto',T_,1.15,'sonrie',bh=.8))
        if n=='perdon':kw=dict(cab=(.14,.10,0),R=(-.05,-.50,1.24),L=(.05,-.50,1.24),cara=car('beto',T_,1.05,'triste',br=-1.,bh=.5,lag=.4))
        if n=='pide':kw=dict(cab=(-.02,-.14,0),L=(.20,-.70,1.20+.03*sin(t*10)),R=(-.42,-.2,1.05),cara=car('beto',T_,.65,'chueca',br=.4,bh=.5,gx=.3))
        if n=='thank':L_+=['peso'];h=A['peso'];h.parent=B.r;h.location=(-.27,-.62,1.42+w);h.rotation_euler=(-.1,0,.15*sin(t*3));h.scale=(.5,)*3;kw=dict(cab=(.03,.06,0),R=(-.27,-.52,1.22+w),mR='puno',L=(.45,-.2,.95),cara=car('beto',T_,.5,'x',br=.1,gx=0.));d=2.8
        if n=='repente':kw=dict(cab=(.0,.06,.35*sv(.3,.7,t)),R=(-.4,-.4,1.12),L=(.4,-.4,1.12),cara=car('beto',T_,1.25,'x',br=-.8,gx=.7*sv(.3,.7,t),bh=.6))
        if n=='sorry':kw=dict(cab=(.12,.06*sin(t*5),0),R=(-.10,-.46,1.10),L=(.12,-.46,1.08),cara=car('beto',T_,1.1,'sonrie',br=-1.,bh=.5,lag=.3))
        if n=='ghosts':kw=dict(cab=(.05,.12*sin(t*3),.10*sin(t*4)),inc=.08,R=(-.44,-.50,1.45),L=(.20,-.60,1.50),mL='punta',cara=car('beto',T_,1.2,'x',br=-.7,bh=.7,gx=.8*sin(t*4)))
        if n=='what':kw=dict(cab=(-.10,b,0),R=(-.47,-.22,1.66),L=(.47,-.22,1.66),cara=car('beto',T_,1.5,'S',br=-1.,bh=1.2));d=2.7
        if n=='sedice':kw=dict(cab=(.04,.05*sin(t*6),0),inc=.12,R=(-.26,-.72,1.42),mR='punta',L=(.52,.0,1.0),mL='puno',cara=car('beto',T_,.75,'S',br=1.2));d=2.75;x=.05
        if n=='lodije':q=sv(1.1,1.7,t);kw=dict(cab=(.05,.05*sin(t*2),0),R=(-.16,-.46,1.42),L=(.4,-.35,1.05),cara=car('beto',T_,1.1+.3*q,'x',br=-.5,bh=.5+.6*q));d=2.9-.35*u
        if n=='bien':q=abs(sin(t*6.5));z=.22*q;kw=dict(cab=(-.15,0,0),R=(-.66,-.22,1.82),L=(.66,-.22,1.82),mR='puno',mL='puno',cad=-.04*(1-q),cara=car('beto',T_,0,'feliz',bh=.9,lag=.5));d=3.7;l=44;cz=1.65;mz=1.72
        if n in('boss','easy','medianoche','bro','voy','ustedes'):L_+=['gorro']
        if n=='boss':kw=dict(cab=(-.06,.08*sin(t*2),.1),R=(-.12,-.40,1.22),L=(.12,-.42,1.14),cara=car('beto',T_,.7,'chueca',br=.4,bh=.4));cz=1.6;mz=1.86;d=3.4
        if n=='easy':kw=dict(cab=(-.04,.14,.0),R=(-.42,-.45,1.35),mR='punta',L=(.4,-.35,1.02),cara=car('beto',T_,.65,'chueca',br=.4,bh=.5));mz=1.80;d=3.2
        if n=='medianoche':L_+=['ticket'];h=A['ticket'];h.parent=B.r;h.location=(.0,-.64,1.02+w);h.rotation_euler=(.35,0,pi);h.scale=(.60,)*3;kw=dict(cab=(.10,b,0),R=(-.18,-.56,.96+w),L=(.18,-.56,.96+w),mR='puno',mL='puno',cara=car('beto',T_,1.35,'x',br=-1.,bh=.8,gy=.2));mz=1.78
        if n=='bro':kw=dict(cab=(.05+b,.08,0),inc=.07,R=(-.20,-.52,1.42),L=(.4,-.35,1.02),cara=car('beto',T_,1.3,'x',br=-1.,bh=.8,gx=.6*sin(t*4)));mz=1.80;d=2.95
        if n=='voy':kw=dict(cab=(.04,.16*sin(t*6),.0),R=(-.50,-.40,1.25+.18*sv(.0,.2,t)*(t<.38)),L=(.50,-.40,1.25+.18*sv(.38,.6,t)),cara=car('beto',T_,1.15,'x',br=-.8,bh=.5,gx=-.7 if t<.38 else .7));mz=1.80;d=3.1
        if n=='ustedes':kw=dict(cab=(.03*sin(t*7),.07*sin(t*3),0),R=(-.34,-.62,1.42+.04*sin(t*8)),mR='punta',L=(.5,-.3,1.0),cara=car('beto',T_,1.05,'chueca',br=-.2,bh=.5));d=3.9;l=42;mz=1.78
        ver(*L_);B.pon((x+a,y,z),0,**{'cad':w,**kw});luces('sala',(x,y,0),0);cam((x+.1,y-d,cz),(x,y,mz),l)
    elif n in('peso','ticket'):
        h=A[n];k=1-sv(0,.22,t);ver('sala',n);h.location=(0,-.3,1.6-k*.5)
        if n=='peso':h.rotation_euler=(-.05,0,.35*sin(t*2.2)+k*3);h.scale=(1.05,)*3;d=1.45
        else:h.rotation_euler=(-.05,.04*sin(t*2)+k*.4,.12*cos(t*1.8));d=1.55
        luces('sala',(0,-.3,0),0,.42 if n=='ticket' else .75,.6);cam((.05,-.3-d,1.62),(0,-.3,1.6),50)
    # ================= SALA: grupos
    elif n=='abuelo':
        y=-1.4;ver('sala','beto','chuy');B.pon((-.42,y+.10,0),pi-.30,(.04,.10,-.15),cad=w,R=(-.45,-.3,1.05),L=(.30,-.56,1.30),cara=car('beto',T_,1.,'sonrie',bh=.6));fant(t,.52,y-.05,.25,pi+.35,cab=(.05,-.08,0),R=(-.38,-.46,1.42),L=(.42,-.36,1.1),cara=car('chuy',T_,0 if t<1.0 else .9,'sonrie',fija='feliz',bh=.5));luces('sala',(0,y,.15),pi,.85,1.);SALA[3].location=(.4,y+.5,1.4);SALA[3].data.energy=60;cam((0,y+3.7,1.85),(0,y,1.72),35)
    elif n in('saleabu','salelola','salegato'):
        # Bruno adelante, aburrido; el fantasma se asoma atras
        y=-.9;q=sv(.0,.28,t);kj=dict(cab=(.02,.03*sin(t*2),0),R=(-.40,-.36,1.05),L=(.16,-.44,1.12),cara=car('jefe',T_,.5,'x',br=.2))
        if n=='saleabu':ver('sala','jefe','chuy');jefe(t,-.42,y,0,pi,**kj);fant(t,.70,y-1.1,-1.6+2.0*q,pi+.2,cab=(.05,.08*sin(t*16),0),R=(-.5,-.45,1.80),L=(.5,-.45,1.80),cara=car('chuy',T_,1.3,'S',br=1.,fija='S'));e=120
        if n=='salelola':ver('sala','jefe','lola','chancla');jefe(t,.42,y,0,pi,**kj);lola(t,-.72,y-1.1,-1.6+2.0*q,pi-.2,cab=(.05,.08*sin(t*16),0),R=(-.5,-.45,1.75),L=(.5,-.45,1.75),cara=car('lola',T_,1.3,'S',br=1.1,fija='S'));e=120
        if n=='salegato':ver('sala','jefe','michi','baul');A['baul'].location=(.72,y-.5,-.0);jefe(t,-.42,y,0,pi,**kj);michi(t,.72,y-.5,.59-.8*(1-q),pi+.2,cab=(.0,.10*sin(t*7),0),R=(-.5,-.40,1.5+.1*sin(t*11)),L=(.5,-.40,1.5+.1*sin(t*11+2)),cara=car('michi',T_,1.1,'S',bh=.5,fija=('A','c','E')[int(t*7)%3]));e=0
        luces('sala',(0,y,.1),pi,.9,1.);SALA[3].location=(.6 if n!='salelola' else -.6,y-.7,1.8);SALA[3].data.energy=e;SALA[3].data.color=rgb('b8c0ff' if n!='salelola' else 'ff8fd0')[:3];cam((0,y+3.7,1.75),(0,y,1.68),35)
    elif n=='mira':
        y=-1.3;ver('sala','jefe','chuy');jefe(t,-.50,y,0,pi-.50,cab=(-.05-.05*u,.03,.1),inc=-.05,R=(-.40,-.36,1.0),L=(.36,-.40,1.0),cara=car('jefe',T_,1.1,'x',br=-.5,gx=-.6));q=sv(.1,1.4,t);fant(t,.86-.26*q,y+.05,.20,pi+.62,cab=(.10,.05*sin(t*2),0),inc=.14*q,R=(-.36,-.36,1.0),L=(.42,-.30,1.0),cara=car('chuy',T_,.55+.1*sin(t*5),'x',br=.7,gx=.4));luces('sala',(0,y,.1),pi,.85,1.);SALA[3].location=(.5,y+.6,1.4);SALA[3].data.energy=50;cam((.06,y+4.1-.5*u,1.75),(.06,y,1.72),36)
    elif n=='gasp':
        y=-1.5;ver('sala','mama','lola','michi','baul');A['baul'].location=(.0,y+.15,-.25);a,b=temblor(t,.006);S_=dict(ab=1.45,q='O',br=-.8,bh=1.1,fija='O')
        mama(t,-.86,y,0,pi-.22,cab=(-.06+b,0,0),R=(-.30,-.50,1.42),L=(.30,-.50,1.42),cara=car('mama',T_,**S_));lola(t,.86,y-.1,.20,pi+.22,cab=(-.06-b,0,0),R=(-.30,-.50,1.42),L=(.30,-.50,1.42),cara=car('lola',T_,**S_));michi(t,0,y+.15,.34,pi,cab=(-.05,b,0),R=(-.30,-.46,1.45),L=(.30,-.46,1.45),cara=car('michi',T_,**S_))
        luces('sala',(0,y,.1),pi,.9,1.);SALA[3].data.energy=60;cam((0,y+4.3,1.75),(0,y,1.62),33)
    elif n=='pasmo':
        y=-1.5;ver('sala','mama','michi','baul');A['baul'].location=(.50,y+.05,0);mama(t,-.45,y,0,pi-.1,cab=(-.03,0,0),cara=car('mama',T_,1.45,'x',bh=1.));michi(t,.50,y+.05,.59,pi+.1,cab=(-.03,0,0),cara=car('michi',T_,1.45,'x',bh=1.));luces('sala',(0,y,.1),pi,.95);cam((0,y+3.4,1.75),(0,y,1.64),36)
    elif n=='aplaude':
        y=-1.5;c=.11*abs(sin(t*13));ver('sala','mama','michi','baul');A['baul'].location=(.50,y+.05,0);mama(t,-.45,y,0,pi-.1,cab=(.05,.10*sin(t*4),0),R=(-.08-c,-.54,1.30),L=(.08+c,-.54,1.30),cara=car('mama',T_,0,'feliz',bh=.8,lag=.8));michi(t,.50,y+.05,.59,pi+.1,cab=(.0,.08*sin(t*5),0),R=(-.08-c,-.54,1.30),L=(.08+c,-.54,1.30),cara=car('michi',T_,1.,'sonrie',bh=.8));luces('sala',(0,y,.1),pi,.95);cam((0,y+3.4,1.75),(0,y,1.64),36)
    elif n in('doble','corre'):
        if n=='doble':
            y=-1.4;ver('sala','mama','lola','chancla','chancla2');s_=.05*sin(t*14);mama(t,-.50,y+.05,0,pi-.18,cab=(.06,.05*sin(t*7),0),inc=.06,R=(-.50,.0,.98),mR='puno',L=(.50,-.40,1.62+s_),mL='puno',cara=car('mama',T_,.75,'E',br=1.4));lola(t,.56,y-.05,.14,pi+.18,cab=(.06,-.05*sin(t*7),0),inc=.06,L=(.50,-.1,1.0),mL='puno',R=(-.50,-.40,1.60-s_),mR='puno',cara=car('lola',T_,.75,'E',br=1.4))
            ch2((.50,-.48,1.84+s_),(1.35,.2,-.1),O.r);chan((-.50,-.48,1.82-s_),(1.35,-.2,.1),L.r,1.25);luces('sala',(0,y,.1),pi,.9,1.);SALA[3].data.energy=50;cam((.05,y+4.2,1.6),(.05,y,1.68),36)
        else:
            f=t*15;y=-1.0+t*.9;pi_,z_=J.anda(f,.30);s_=sin(f);ver('sala','jefe','mama','lola','chancla','chancla2');jefe(t,0,y,0,pi,cab=(-.08,.08*s_,0),inc=.12,pie=pi_,cad=z_+.03,R=(-.55,-.25,1.72),L=(.55,-.25,1.72),cara=car('jefe',T_,1.45,'S',fija='S',br=-1.,bh=1.));visible(J.rod,False);yb=y-1.35;p2,z2=O.anda(f+1,.28)
            mama(t,-.78,yb,0,pi-.1,pie=p2,cad=z2+.03,inc=.12,L=(.45,-.40,1.70+.08*s_),mL='puno',R=(-.5,-.1,1.05),mR='puno',cara=car('mama',T_,.8,'S',fija='A',br=1.4));lola(t,.84,yb,.25,pi+.1,inc=.12,R=(-.45,-.40,1.70-.08*s_),mR='puno',L=(.5,-.1,1.05),cara=car('lola',T_,.8,'S',fija='A',br=1.4));ch2((.45,-.48,1.92+.08*s_),(1.35,.2,-.1),O.r);chan((-.45,-.48,1.92-.08*s_),(1.35,-.2,.1),L.r,1.25);luces('sala',(0,y,.0),pi,.95,1.);cam((0,y+4.2,1.6),(0,y-.3,1.66),35,.04*s_)
    # ================= SALA: Bruno
    elif n in('grita','noche','risa','nada','nothing','este','nosabo','estabien','hambre','pedido'):
        y=-1.6;d=2.95;l=46;mz=1.68;cz=1.75;L_=['sala','jefe'];kw={};g=False;ja=lambda ab=1.,q='x',**k:car('jefe',T_,ab,q,**k)
        if n=='grita':kw=dict(cab=(.05+.05*sin(t*8),.05*sin(t*3),0),inc=.10,R=(-.55,-.30,1.38+.13*abs(sin(t*6))),mR='puno',L=(.22,-.62,1.22+.05*sin(t*9)),mL='punta',cara=ja(.75,br=1.4))
        if n=='noche':kw=dict(cab=(.06,.05*sin(t*7),0),inc=.14,R=(-.60,-.05,1.02),mR='puno',L=(.20,-.70,1.36+.04*sin(t*12)),mL='punta',cara=ja(.8,br=1.4));d=2.5
        if n=='risa':q=abs(sin(t*9));kw=dict(cab=(-.16+.05*q,.05*sin(t*4),0),cad=.02*q,R=(-.36,-.42,1.0),L=(.34,-.42,.98),cara=ja(0 if t<1. else .8,'feliz',bh=.5))
        if n=='nada':kw=dict(cab=(-.07,.10*sin(t*2),0),R=(-.16,-.42,1.18),L=(.18,-.46,1.10),cara=ja(.62,'chueca',br=.3,bh=.3));d=2.65
        if n=='nothing':kw=dict(cab=(.03,0,0),R=(-.40,-.40,1.02),L=(.16,-.46,1.12),cara=ja(.45,'x',br=.15));d=2.1;mz=1.72
        if n=='este':L_+=['sudor'];kw=dict(cab=(.05,.06*sin(t*7),0),R=(-.42,-.36,1.0),L=(.24,-.40,1.44),cara=ja(1.25,'sonrie',br=-1.,bh=.6,gx=.8*sin(t*5)))
        if n=='nosabo':L_+=['sudor'];kw=dict(cab=(.03,.14*sv(0,.3,t),0),R=(-.58,-.42,1.26),L=(.58,-.42,1.26),cad=.03*sv(0,.2,t),cara=ja(1.2,'chueca',br=-1.,bh=.7,gx=.5));d=2.4
        if n=='estabien':q=sv(0,.5,t);kw=dict(cab=(.22*q,.06*q,0),R=(-.30,-.46,1.0),L=(.24,-.46,1.0),cad=-.03*q,cara=ja(.6,'triste',br=-.9,gy=.4))
        if n=='hambre':kw=dict(cab=(.10,.08*sin(t*3),0),R=(-.14,-.44,.98),L=(.16,-.46,1.02+.03*sin(t*7)),cara=ja(1.,'triste',br=-1.,bh=.5,lag=.4));d=2.6
        if n=='pedido':g=True;L_+=['ticket'];h=A['ticket'];h.parent=J.r;h.location=(.28,-.64,1.32);h.rotation_euler=(-.05,0,-.1);h.scale=(.62,)*3;kw=dict(cab=(.10,.07,0),L=(.28,-.54,1.12),mL='puno',R=(-.46,-.1,.95),cara=ja(.55,'triste',br=-.8))
        ver(*L_);jefe(t,0,y,0,pi,g,n in('grita','noche','nada','nothing','risa'),**kw)
        if 'sudor' in L_:sudor(t)
        luces('sala',(0,y,0),pi,.9);cam((.1,y+d,cz),(0,y,mz),l)
    # ================= SALA: fantasmas, gato y mama
    elif n in('toma1','red','conozco','donde'):
        y=-1.4;d=3.1;z=.34;L_=['sala','chuy'];kw={};e=60;ca=lambda ab=1.,q='x',**k:car('chuy',T_,ab,q,**k)
        if n=='toma1':L_+=['peso'];h=A['peso'];h.parent=C.r;h.location=(.0,-.74,1.36);h.rotation_euler=(-.05,0,.5*sin(t*2.5));h.scale=(.62,)*3;kw=dict(cab=(.08,.06*sin(t*2),0),R=(-.02,-.64,1.10),mR='puno',L=(.42,-.36,1.0),cara=ca(.85,'sonrie',bh=.4))
        if n=='red':q=sv(.05,.65,t);a,b=temblor(t,.014*q);rojo(q);kw=dict(cab=(.05,b,0),lado=a,R=(-.52,-.2,1.05+.15*q),mR='puno',L=(.52,-.2,1.05+.15*q),mL='puno',cara=ca(.9-.2*q,'E',fija='E' if t>.4 else 'x',br=1.4*q));d=2.6;brilloC(1-.35*q)
        if n=='conozco':rojo(1);brilloC(.65);kw=dict(cab=(.08,.05*sin(t*2),0),inc=.10,R=(-.20,-.66,1.40),mR='punta',L=(.52,-.1,1.0),mL='puno',cara=ca(.7,br=1.3))
        if n=='donde':rojo(1);a,b=temblor(t,.010);d=3.1-.9*sv(.7,2.2,t);kw=dict(cab=(.10+b,0,0),inc=.12,R=(-.52,-.45,1.55),L=(.52,-.45,1.55),cara=ca(.85,br=1.5));brilloC(.65)
        ver(*L_);fant(t,0,y,z,**kw);luces('sala',(0,y,.35),pi,.75,1.,kc='cfe4ff' if n=='toma1' else 'ffd8cc');SALA[3].data.energy=e if n=='toma1' else 130;SALA[3].data.color=rgb('7fc4ff' if n=='toma1' else 'ff3a22')[:3];cam((-.1,y+d,1.95),(0,y,2.08),45)
    elif n in('veinte','lolachan'):
        y=-1.4;L_=['sala','lola'];d=2.7
        if n=='veinte':a,b=temblor(t,.010);kw=dict(cab=(.05,b,0),inc=.10,R=(-.52,-.35,1.55),mR='puno',L=(.52,-.35,1.55),mL='puno',cara=car('lola',T_,.72,'x',br=1.8))
        else:L_+=['chancla'];q=sv(.3,.7,t);p=V((.42,-.46,.95+.65*q));kw=dict(cab=(.03,.06*sin(t*4),0),L=tuple(p),mL='puno',R=(-.5,-.05,1.0),mR='puno',cara=car('lola',T_,.75,'chueca',br=1.2));chan((p.x,p.y-.08,p.z+.22),(1.35,.2,-.1),L.r,1.25);d=3.1
        ver(*L_);lola(t,0,y,.33,pi,**kw);k_=SALA[3].data.energy;luces('sala',(0,y,.33),pi,.75,1.);SALA[3].data.energy=k_;cam((.1,y+d,1.95),(0,y,2.02),45)
    elif n in('orgullo','mamachan'):
        y=-1.6;d=2.6;L_=['sala','mama']
        if n=='orgullo':kw=dict(cab=(.05,.08*sin(t*3),0),R=(-.12,-.46,1.42),L=(.14,-.46,1.38),cara=car('mama',T_,1.1,'triste',br=-1.,bh=.7,lag=.8))
        else:L_+=['chancla2'];q=sv(.3,.7,t);p=V((-.42,-.46,.95+.65*q));kw=dict(cab=(.03,.06*sin(t*4),0),R=tuple(p),mR='puno',L=(.5,.0,.98),mL='puno',cara=car('mama',T_,.7,'chueca',br=1.3));ch2((p.x,p.y-.08,p.z+.22),(1.35,-.2,.1),O.r);d=2.9
        ver(*L_);mama(t,0,y,**kw);luces('sala',(0,y,0),pi,.9);cam((.1,y+d,1.75),(0,y,1.58),46)
    elif n=='respeto':
        y=-1.6;ver('sala','michi','baul');A['baul'].location=(0,y,0);michi(t,0,y,cab=(-.10*sv(.2,.6,t),.05,.25*sv(.9,1.3,t)),R=(-.10,-.44,1.22+.02*sin(t*8)),L=(.50,-.1,1.0),cara=car('michi',T_,.55 if t<1.2 else 0,'triste',br=.6));luces('sala',(0,y,.25),pi,.95,.95);cam((.1,y+2.45,1.85),(0,y,1.68),46)
    else:raise SystemExit('falta la toma '+n)
E1.toma=toma;cuadro=E1.cuadro
