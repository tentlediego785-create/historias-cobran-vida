# tomas de la parte 2. Usa el motor, los personajes y los lugares de ../beto
import sys,os,importlib.util
AQ=os.path.dirname(os.path.abspath(__file__));V1=os.path.join(AQ,'..','beto');sys.path[:0]=[AQ];sys.path.append(V1)
import tomas
sp=importlib.util.spec_from_file_location('escenas1',os.path.join(V1,'escenas.py'));E1=importlib.util.module_from_spec(sp);sp.loader.exec_module(E1)
from extra import *
globals().update({k:v for k,v in vars(E1).items() if not k.startswith('__')})
hacer2(A);L=Lola();P['lola']=L;E1.TODAS[:]=list(COL)
for m in(L.piel,L.cara.data.materials[0]):
    b=m.node_tree.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.55;b.inputs['Specular IOR Level'].default_value=.18
SALA=[A[f's{i}'] for i in(1,2,3,4)];BOD=[A[f'b{i}'] for i in(1,2,3,4)]
QUIEN={'a':'beto','j':'jefe','f':'chuy','d':'lola'}
def boca(quien,T_,quieta):
    for s in D['seg']:
        if QUIEN[s['id'][0]]==quien and s['t']<=T_<=s['t']+s['d']+.05:
            x=T_-s['t'];b=None
            for c,a,e in s['ch']:
                if a-.02<=x<max(e,a+.05)+.03:b=VOC.get(c,'c' if c.isalpha() else b)
            if b:return b
    return quieta
E1.boca=boca
def em(m,v):m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v
def lola(t,x=0,y=-1.5,z=.33,g=pi,e4=70,**k):
    f=z+.06*sin(t*2.8+1);L.pon((x,y,f),g,**k)
    for i,c in enumerate(L.chan):c.rotation_euler=(.3+.12*sin(t*2.4+i),0,0)
    A['s4'].location=(x,y+.4*(-1 if abs(g)<1 else 1),f+.4);A['s4'].data.energy=e4;A['s4'].data.color=rgb('ff8fd0')[:3]
def chan(p,rot,pa=None,esc=1.):
    h=A['chancla'];h.parent=pa;h.location=p;h.rotation_euler=rot;h.scale=(esc,)*3
def brilloL(k):
    for m,e in L.brillo:m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=e*k
def bodega(luz=1):
    em(A['foco'],14 if luz else .05);A['bf'].data.energy=210*luz;A['bn'].data.energy=26 if luz else 62;A['bp'].data.energy=60 if luz else 260;em(A['hueco'],1. if luz else 1.8);BG.inputs[1].default_value=.35 if luz else .16
BO={'baja','pies','huele','ojos','lola1','lola2','susto','curlers','chancla','quien','dondechuy','soy','morido','muerto','yotambien','cuenta','propio','bajo','cerro','prende','quesos','feet','grita','regresa','tiembla','amor','veinte','vuela','agacha','pega','nohice','pone','comen','hug','brillan','gracias','comete','forty'}
OSC={'baja','pies','huele','ojos','lola1','lola2','susto','curlers','chancla','quien','dondechuy','soy','morido','muerto','yotambien','cuenta'}
def puerta_sot(a):
    "abre la puerta del sotano de la sala, con la bisagra a la izquierda"
    s=A['sotano'];s.rotation_euler=(0,0,-a);s.location=(-.6+.6*cos(a),4.38-.6*sin(a),0)
def toma(n,t,u,T_):
    for i in range(4):A[f's{i+1}']=(BOD if n in BO else SALA)[i]
    BG.inputs[1].default_value=.55;brilloC(1);brilloL(1);em(A['luzv'],.001);em(A['rend'],1.2);em(A['lat'],.01);em(A['humo'],.35)
    A['puerta'].rotation_euler.z=0;A['puerta2'].rotation_euler.z=1.75;A['p3'].rotation_euler.z=1.7;A['sotano'].rotation_euler=(0,0,0);A['sotano'].location=(0,4.40,0)
    for h,s in A['hojas']:h.rotation_euler.z=-s*1.75
    A['cpizza'].hide_render=True;A['moto'].parent=None;A['moto'].rotation_euler=(0,0,0);A['moto'].scale=(1,1,1);A['faro'].data.energy=0;A['luzesc'].data.energy=0;llamitas(T_)
    for x in SALA+BOD:x.data.energy=0
    A['s3'].data.color=rgb('ff7a3a')[:3];A['s4'].data.color=rgb('7fc4ff')[:3]
    for o in('cel','cel2','llave','tajada','chancla','rueda','queso','taj1','taj2'):A[o].parent=None;A[o].scale=(1,1,1);A[o].rotation_euler=(0,0,0)
    w=.02*sin(T_*2.2);hx=.05*sin(T_*3.1);osc=n in OSC
    if n in BO:bodega(0 if osc else 1)
    Kb=.55 if osc else .8;BP=(.35,1.5,0)      # sitio de Beto en el sotano; mira hacia -y
    LP=dict(x=.62,y=-1.5)
    def cL(d=3.0,z=2.0,mz=2.05,dx=0,l=46):cam((LP['x']+dx,LP['y']+d,z),(LP['x'],LP['y'],mz),l)
    def lucL(k=.75,r=1.):e=A['s4'].data.energy;luces('sala',(LP['x'],LP['y'],.33),pi,k*(.75 if osc else 1),r,kc='ffd9ec');A['s4'].data.energy=e
    def cB(d=3.05,z=1.75,mz=1.68,l=47,dx=.1):cam((BP[0]+dx,BP[1]-d,z),(BP[0],BP[1],mz),l)
    # ================= SALA
    if n in('inicio','llave','picaro','arriba','suena'):
        N_=['sala','beto','hueco'];y=-.3;kw={}
        if n in('inicio','llave','picaro'):
            N_+=['llave'];h=A['llave'];h.parent=B.r;h.location=(.20,-.58,1.44);h.rotation_euler=(0,0,.5*sin(t*3))
        if n=='inicio':kw=dict(cab=(.03*sin(t*7),.08*sin(t*2.6),hx),R=(-.42,-.42,1.25+.08*sin(t*7)),L=(.20,-.5,1.22),mL='puno',cara=car('beto',T_,1.1,'sonrie',br=.1,bh=.7))
        if n=='llave':kw=dict(cab=(.05,.10*sin(t*2),.18),L=(.20,-.5,1.22+.03*sin(t*6)),mL='puno',R=(-.3,-.5,1.2),mR='punta',cara=car('beto',T_,1.,'chueca',br=.3,bh=.5,gx=.6,gy=.3))
        if n=='picaro':kw=dict(cab=(.05,.14*sv(.1,.5,t),0),L=(.20,-.5,1.22),mL='puno',R=(-.4,-.45,1.1),cara=car('beto',T_,.62,'chueca',br=.7,bh=.5,gx=.8*sin(t*2.5)))
        if n=='arriba':a,b=temblor(t,.008);kw=dict(cab=(-.22,b*2,.1),R=(-.3,-.4,1.15),L=(.3,-.4,1.15),mR='puno',mL='puno',cara=car('beto',T_,1.35,'x',br=-1.,bh=.9,gy=-.9,gx=.3))
        if n=='suena':
            N_=['bodega','beto','cel2'];A['s1'],A['s2'],A['s3'],A['s4']=BOD;bodega(1);y=1.5
            kw=dict(cab=(.12,.03*sin(t*3),-.1),R=(-.30,-.46,1.17+w),mR='puno',L=(.42,-.36,1.02),cara=car('beto',T_,1.2,'x',br=-.7,gx=-.5,gy=.6,bh=.5));h=A['cel2'];h.parent=B.r;h.location=(-.28,-.53,1.36+w);h.rotation_euler=(-.15,.05*sin(t*40)*(t<.6),pi+.25);h.scale=(.55,)*3
        ver(*N_);B.pon((0 if n!='suena' else BP[0],y,0),0,**{'cad':w,**kw});luces('sala',(B.r.location.x,y,0),0);x=B.r.location.x;cam((x+.12,y-3.05,1.75),(x,y,1.68),47)
    elif n=='tocan':
        ver('sala','hueco');g=0
        for x in(W('a1','toca'),W('a1','toca')+.3,W('a1','toca')+.6):
            if 0<=T_-x<.22:g=math.exp(-(T_-x)*14)
        A['sotano'].location=(.012*g*sin(t*90),4.40-.05*g,0);A['sotano'].rotation_euler=(0,.012*g,-.02*g);em(A['rend'],5+16*g);luces('sala',(0,3.2,0),0,.35,0);A['s2'].data.energy=0;lz(A['s3'],(0,3.6,.35),(0,4.4,.3),25+60*g);A['s3'].data.color=rgb('ff3b2a')[:3];cam((-.4,-.6,1.0),(0,4.4,1.3),40,.03)
    elif n in('recuerdo','pidio'):
        y=-1.6;ver('sala','chuy',*(['brillitos'] if n=='recuerdo' else ['cel']))
        if n=='recuerdo':brillos((0,y,.1),T_,.95);brilloC(1.6);fant(t,0,y,.38,cab=(.14,.05*sin(t*2),0),inc=.12,R=(-.3,-.55,1.35+.05*sin(t*8)),mR='punta',cara=car('chuy',T_,.75,('E','A','O','m')[int(T_*7)%4] if t>1.2 and t<2.5 else 'x',br=1.))
        else:h=A['cel'];h.parent=C.r;h.location=(-.36,-.42,1.42);h.rotation_euler=(.1,.1,pi+.5);h.scale=(.42,)*3;fant(t,0,y,.35,cab=(.03,.08*sin(t*2.4),.12),R=(-.42,-.36,1.24),mR='puno',L=(.42,-.42,1.15+.07*sin(t*6)),cara=car('chuy',T_,.9,('A','E','O','m','c')[int(T_*8)%5],bh=.5,br=-.2))
        e=130 if n=='recuerdo' else 70;luces('sala',(0,y,.35),pi,.75,.95,kc='cfe4ff');A['s4'].data.energy=e;cam((.0,1.25,1.95),(0,y,2.08),45)
    elif n=='abrepuerta':
        ver('sala','beto','hueco');a=1.45*sv(.05,.95,t);puerta_sot(a);em(A['humo'],.02);em(A['rend'],.6);B.pon((.95,2.85,0),pi-.3,(.0,.05,.0),L=(.4,-.25,.95),R=(-.25,-.6,1.1),cad=w,cara=car('beto',T_));luces('sala',(0,2.6,0),0,.5,.35);lz(A['s3'],(0,4.2,.5),(0,2.6,1.2),70);A['s3'].data.color=rgb('5f86ff')[:3];cam((-.75,-.9,1.75),(.05,4.1,1.28),38,-.03)
    elif n=='escalera':
        ver('sala','hueco');BG.inputs[1].default_value=.25;A['luzesc'].data.energy=(90 if int(T_*12)%7 else 25);luces('sala',(1.9,.4,0),0,.30,.25);cam((1.55-.1*u,-2.6+.5*u,1.05),(1.98,2.4,2.55),36,.05)
    elif n in('subo','ustedes'):
        y=-.3;ver('sala','beto','hueco');a,b=temblor(t,.006)
        if n=='subo':kw=dict(cab=(b,.05,.45),L=(.55,-.35,1.55),mL='punta',R=(-.4,-.3,1.),cara=car('beto',T_,1.3,'x',br=-.9,gx=.8,gy=-.5,bh=.6))
        else:kw=dict(cab=(.03*sin(t*7),.07*sin(t*3),0),R=(-.34,-.62,1.42+.04*sin(t*8)),mR='punta',L=(.5,-.3,1.0),cara=car('beto',T_,1.05,'chueca',br=.3,bh=.4))
        B.pon((a,y,0),0,**{'cad':w,**kw});luces('sala',(0,y,0),0);A['luzesc'].data.energy=60
        cam((.0,y-3.65,1.75),(0,y,1.55),42) if n=='ustedes' else cam((-.2,y-3.0,1.7),(.12,y,1.68),46)
    # ================= CALLE
    elif n in('estacasa','atico'):
        ver('calle',*(['atico'] if n=='atico' else []));luces('calle',(0,0,0),k=0,r=0);o=0 if n=='estacasa' else (0 if t<.3 or .83<t<.95 else 5 if t>.5 or int(t*12)%2 else .5);em(A['lat'],max(o,.01));A['sombra'].location.x=-.03;A['sombra'].location.z=6.70;A['sombra'].scale=(1.25,1,1.25);A['sombra'].hide_render=False
        for c in A['sombra'].children:c.hide_render=t<.95
        if n=='estacasa':cam((-1.6,-13.5,1.0),(0,2,4.3),33,-.03)
        else:cam((.5,-2.6,3.9),(0,3.9,6.6),46,.04)
    elif n=='duena':
        ver('calle','beto','llave');p=(-.1,-5.6,0);h=A['llave'];h.parent=B.r;h.location=(.42,-.40,1.86+.02*sin(t*7));h.rotation_euler=(0,0,.4*sin(t*5));B.pon(p,0,(-.05,.10*sin(t*4),0),L=(.42,-.32,1.64+.02*sin(t*7)),mL='puno',R=(-.62,-.15,1.05),cad=w,cara=car('beto',T_,.9,'sonrie',bh=.7,br=-.1));luces('calle',p);cam((.15,-9.3,1.35),(-.05,-5.6,1.95),42)
    elif n=='corro':
        ver('calle','beto','moto');x=1.0+t*1.5;y=-7.0;pi_,z=B.anda(t*15,.34);A['moto'].location=(3.7,-7.3,-.05);A['moto'].rotation_euler=(0,.09,pi/2);A['faro'].data.energy=60;f=sin(t*15)
        B.pon((x-1.6,y,0),.80,(-.05,.05*f,.15),inc=.2,R=(-.42,-.35*f-.1,1.1),L=(.42,.35*f-.1,1.1),mR='puno',mL='puno',pie=pi_,cad=z+.03,cara=car('beto',T_,1.4,'S',br=-1.,bh=1.));luces('calle',(x-1.6,y,0),.5,1.,1.);cam((1.5,-12.0,1.25),(.75,-7,1.5),44,.03)
    elif n=='cel2':
        ver('bodega','cel2');A['s1'],A['s2'],A['s3'],A['s4']=BOD;bodega(1);h=A['cel2'];k=1-sv(0,.25,t);h.location=(.3,.6,1.6-k*.7);h.rotation_euler=(-.05,.05*sin(t*3)+k*.6,.14*cos(t*1.8));luces('sala',(.3,.6,0),0,.4,.4);cam((.3,-1.05,1.6),(.3,.6,1.6),50)
    # ================= SOTANO: Beto
    elif n in('baja','pies'):
        ver('bodega','beto');s=t*1.75+(0 if n=='baja' else 3.4);k=5.6-s*.62 if n=='baja' else 3.6-t*1.75 # escalon
        def alt(q):return .27*max(0,min(8,q))
        fr=k%1;ba=math.floor(k);y=-.95-(k-1)*.375;p1,p2=(ba,ba+1-2*sv(.15,.95,1-fr)*.5);par=int(ba)%2
        zz=.27*(ba+fr);z=max(zz-.05,0);za=.27*(ba+1)-z;zb=.27*ba-z;sw=sv(0,1,1-fr)
        A1=(-.17 if par else .17);pis=(A1,.18-.05,max(za,0)) ;ap=(-A1,.20-.38*sw,za*(1-sw)+zb*sw+.10*sin(pi*sw))
        pie={('R' if par else 'L'):(A1,.02,min(za,.27)*0+max(za*(1-sw*.6),0)),('L' if par else 'R'):(-A1,.12-.36*sw,max(zb+.12*sin(pi*sw)+(1-sw)*.2,0))}
        B.pon((-1.3,y,z),pi,(.12,.03*sin(t*5),.35*sin(t*1.6)),pie=pie,cad=.03*sin(pi*fr)-.03,R=(-.5,-.2,1.12),L=(.5,-.2,1.12),cara=car('beto',T_,1.3,'x',br=-.9,gx=.7*sin(t*1.6),gy=.3,bh=.5));luces('sala',(-1.3,y,z),pi,.75,.7)
        if n=='baja':cam((.55,2.7,1.15),(-1.0,-2.2,2.05),36,.03)
        else:cam((-.55,y+1.55,z+.42),(-1.3,y+.1,z+.22),40,.05)
    elif n=='huele':
        ver('bodega','beto');q=sv(1.0,1.5,t);B.pon((-.6,.3,0),pi,(-.10*(1-q)+.04,.08*sin(t*3),.15*sin(t*2)),R=(-.1,-.5,1.52) if t>1.45 else (-.4,-.3,1.0),L=(.4,-.3,1.0),cad=w,cara=car('beto',T_,.62 if t>1. else 1.,'chueca',br=.4 if t>1. else -.4,gx=.5*sin(t*4)));luces('sala',(-.6,.3,0),pi,Kb*1.1,.9);cam((-.5,3.4,1.75),(-.6,.3,1.68),47)
    elif n=='ojos':
        ver('bodega','beto',*(['ojos'] if t>1.25 else []));BG.inputs[1].default_value=.10;A['bp'].data.energy=50;A['bn'].data.energy=22;em(A['hueco'],.4);o=A['ojos'];o.location=(.85,-2.2,2.0+.03*sin(t*4));o.scale=(1,1,.05 if 1.95<t<2.08 or t<1.35 else 1)
        B.pon((-.45,.4,0),0,(0,.05*sin(t*2),-.25*sin(t*2.2)),R=(-.5,-.3,1.1),L=(.5,-.3,1.1),cad=w,cara=car('beto',T_));luces('sala',(-.35,.4,0),pi,.12,.6);cam((.45,3.3,1.8),(.25,-.8,1.74),40)
    elif n in('susto','soy','morido','feet','pega','nohice','forty','prende'):
        L_=['bodega','beto']+(['foco'] if n=='prende' else []);A['cordon'].location=(BP[0]+.66,BP[1]-.12,2.72) if n=='prende' else (.62,.2,2.75);a,b=temblor(t,.02 if n=='susto' else .006 if n in('soy','morido') else 0);kw={}
        if n=='susto':kw=dict(cab=(-.10,b,0),R=(-.52,-.15,1.62),L=(.52,-.15,1.62),cara=car('beto',T_,1.45,'S',br=-1.,bh=1.1))
        if n=='soy':kw=dict(cab=(.02,.06*sin(t*3),0),R=(-.45,-.2,1.6+.10*sin(t*9)),L=(.4,-.3,1.0),cara=car('beto',T_,1.1,'chueca',br=-.8,bh=.5))
        if n=='morido':kw=dict(cab=(.10,.14*sv(.6,1.2,t),0),R=(-.5,-.42,1.2),L=(.5,-.42,1.2),cad=.03*sv(1.1,1.4,t),cara=car('beto',T_,.95,'chueca',br=-.9,gx=.8*sin(t*2.6),bh=.4))
        if n=='prende':
            p=sv(.25,.45,t);A['s1'].data.energy=0
            if t<.5:bodega(0)
            kw=dict(cab=(-.12,0,.05),L=(.66,-.12,1.95-.14*p),mL='puno',R=(-.4,-.3,1.0),cara=car('beto',T_,1.,'x',gy=-.7,bh=.5))
        if n=='feet':L_+=['rueda'];h=A['rueda'];h.parent=B.r;h.location=(.0,-.52,1.12);h.rotation_euler=(1.1,0,0);kw=dict(cab=(-.10,.12,.38*sv(.2,.6,t)),R=(-.30,-.48,1.12),L=(.30,-.48,1.12),cara=car('beto',T_,.55,'chueca',br=.5,gx=-.7,bh=.1))
        if n=='forty':L_+=['rueda'];h=A['rueda'];h.parent=B.r;h.location=(0,-.50,1.10+.02*sin(t*6));h.rotation_euler=(1.35,0,.0);h.scale=(1.25,)*3;kw=dict(cab=(.04,.12*sin(t*3.4),0),R=(-.34,-.47,1.08),L=(.34,-.47,1.08),cara=car('beto',T_,.85,'sonrie',bh=.6,br=-.2))
        if n in('pega','nohice'):
            L_+=['chancla'];hit=W('a10','me')+.12-W('a10','y')+.05
            if n=='pega':
                q=min(1,t/hit);im=max(0,t-hit)
                if t<hit:chan((BP[0]+.4*(1-q),BP[1]-.45-2.3*(1-q),1.85+.35*sin(pi*q)),(t*-19,.4,0))
                else:chan((.05,-.50,1.62-.0*im),(1.5,.35+.10*sin(im*30)*math.exp(-im*5),0),B.r)
                k=math.exp(-im*5) if t>=hit else 0
                kw=dict(cab=(-.32*k-(.05 if t>=hit else 0),0,0),inc=-.14*k,R=(-.5-.1*k,-.15,1.2+.3*k),L=(.5+.1*k,-.15,1.2+.3*k),cara=car('beto',T_,1.4 if t<hit else .0,fija='O' if t<hit else 'E',br=-1.))
            else:
                q=sv(.1,.5,t);chan((.05,-.50-.12*q,1.62-1.5*q*q),(1.5+q,.35,0),B.r)
                if t>.5:L_.remove('chancla')
                kw=dict(cab=(.10,.10*sin(t*2.5),0),R=(-.52,-.40,1.18+.05*sin(t*7)),L=(.52,-.40,1.18+.05*sin(t*7)),cad=.02,cara=car('beto',T_,.95,'triste',br=-1.,lag=.5,bh=.3))
        ver(*L_);g=0
        B.pon((BP[0]+a,BP[1],0),g,**{'cad':w,**kw});luces('sala',BP,0,Kb if not(n=='prende' and t<.5) else .3,.9);cB(l=47 if n!='prende' else 42,mz=1.68 if n!='prende' else 1.85)
    elif n=='quesos':
        ver('bodega','foco');A['cordon'].location=(.62,.2,2.75);q=sv(0,1,u);luces('sala',(0,-1,0),0,.0,.0);bodega(1);A['bf'].data.energy=430;A['bn'].data.energy=90;lz(A['s1'],(0,1.5,2.6),(1,-3.5,1.6),160);cam((-1.0+1.3*q,1.9-.5*q,1.6+.3*q),(2.7-2.0*q,-3.4,1.85+.1*q),31,.03*cos(t))
    elif n=='pone':
        ver('bodega','abierta','beto','queso');h=cajita(1.0,-.55,q='abierta');B.pon(BP,0,(.25,0,0),cara=car('beto',T_,1.1,br=-.2,gy=.8,bh=.5),**h);A['abierta'].rotation_euler=(0,0,0);q=sv(.95,1.35,t);z=A['queso'];z.parent=A['abierta'];z.location=(0,0,.072+(1-q)*.75);z.scale=(1+.05*q+.04*sin(t*18)*math.exp(-max(0,t-1.3)*6)*(t>1.3),)*2+(1.-.35*q,)
        luces('sala',(BP[0],BP[1]-.5,0),0,.9,.6);cam((BP[0],BP[1]-1.75,2.32),(BP[0],BP[1]-.5,1.05),45)
    # ================= SOTANO: Dona Lola
    elif n in('lola1','lola2','curlers','chancla','quien','dondechuy','muerto','yotambien','propio','grita','veinte','vuela','comete'):
        L_=['bodega','lola'];x=LP['x'];y=LP['y'];K=dict(k=.75,r=1.);ch=n in('lola1','lola2','chancla','quien','dondechuy','muerto','yotambien','veinte','grita')
        R=(-.46,-.38,1.42);kw=dict(mR='puno',L=(.44,-.28,1.0),mL='puno')
        if n=='lola1':q=sv(0,.22,t);a,b=temblor(t,.018);LP['y']=y=-2.6+1.7*q;kw.update(cab=(.10,b,0),inc=.10,cara=car('lola',T_,1.25,'S',br=1.2));R=(-.5,-.3,1.5)
        if n=='lola2':R=(-.56,-.2,1.72+.06*sin(t*13));kw.update(L=(.56,-.2,1.6),cab=(-.05,.08*sin(t*5),0),cara=car('lola',T_,1.1,'x',br=1.1))
        if n=='curlers':kw.update(cab=(.16,.07*sin(t*3),.22*sin(t*3)),cara=car('lola',T_,.8,'x',br=.9))
        if n=='chancla':R=(-.30,-.62,1.55+.04*sin(t*9));kw.update(cab=(.05,.05,0),cara=car('lola',T_,.7,'chueca',br=1.2))
        if n=='quien':R=(-.32,-.62,1.42+.03*sin(t*9));kw.update(inc=.12,cab=(.08,.10,0),cara=car('lola',T_,.75,'x',br=1.2))
        if n=='dondechuy':kw.update(cab=(.02,-.10*sin(t*3),.55*sin(t*3.2)),L=(.45,-.42,1.2),mL='abierta',cara=car('lola',T_,1.05,'x',br=.6,gx=.8*sin(t*3.2)))
        if n=='muerto':R=(-.52,-.42,1.45+.08*abs(sin(t*8)));kw.update(inc=.14,cab=(.10,.05*sin(t*8),0),cara=car('lola',T_,.8,'x',br=1.3))
        if n=='yotambien':kw.update(cab=(.03,.12*sin(t*2.4),0),L=(.10,-.36,1.02),mL='abierta',cara=car('lola',T_,.85,'chueca',br=.6,bh=.4))
        if n=='propio':L_+=['rueda'];h=A['rueda'];h.parent=L.r;h.location=(0,-.60,1.22+.02*sin(t*5));h.rotation_euler=(1.3,0,.0);h.scale=(1.15,)*3;R=(-.32,-.52,1.16);kw=dict(L=(.32,-.52,1.16),cab=(-.06,.12*sin(t*2.6),0),cara=car('lola',T_,.95,'sonrie',bh=.7,br=-.2))
        if n=='grita':a,b=temblor(t,.02);kw.update(cab=(-.14,b,0),L=(.30,-.42,1.55),mL='abierta',cara=car('lola',T_,1.2,'S',br=1.1,bh=.4))
        if n=='veinte':kw.update(cab=(.14,.05*sin(t*2),0),inc=.10,cara=car('lola',T_,.62,'x',br=1.4))
        if n=='comete':kw=dict(mR='punta',L=(.4,-.3,1.0),cab=(.03,.12*sin(t*3),0),cara=car('lola',T_,.8,'sonrie',bh=.6,br=0));R=(-.34,-.55,1.45+.05*sin(t*7));brilloL(1.4);L_+=['brillitos'];brillos((x,y,.1),T_,.95)
        if n=='vuela':
            s=W('a10','sale')-T[[z[1] for z in T].index('vuela')][0];q=sv(s-.15,s+.12,t);R=(-.45+.15*q,-.05-.6*q,1.85-.35*q);kw.update(cab=(.0,.05,0),inc=.18*q-.08,cara=car('lola',T_,1.1,'S',br=1.3));L_+=['chancla'];fl=t-s-.05
            if fl<0:chan((R[0],R[1]-.06,R[2]+.17),(1.2,0,.3),L.r)
            else:v=fl/.95;chan((x+.3-.35*v,y+.6+2.05*v,1.95+.18*sin(pi*v)),(fl*-15,.3,.2+fl),None,1.)
        if ch:L_+=['chancla'];chan((R[0]-.0,R[1]-.07,R[2]+.18),(1.35,.15*sin(t*8),.1),L.r)
        ver(*L_);lola(t,x,y,R=R,**kw);lucL(**K)
        if n=='lola1':cam((x,1.55,1.95),(x,y,2.18),44)
        elif n=='lola2':cL(3.7,1.45,1.95,.3,44)
        elif n=='curlers':cL(1.95,2.35,2.42,.35,46)
        elif n=='chancla':cL(2.3,1.95,2.12,-.0,50);CM.location.x+=.35;cam(CM.location,(x+.28,y+.4,1.95),50)
        elif n=='veinte':cL(2.5,1.95,2.18)
        elif n=='yotambien':cL(3.6,1.75,1.8,0,44)
        elif n=='vuela':cam((x-.05,y+3.3,1.85),(x,y,2.05),44)
        else:cL(3.1,2.0,2.1)
    elif n in('cuenta','agacha','regresa','tiembla','amor','comen','hug','brillan','gracias'):
        if n=='cuenta':
            ver('bodega','lola','beto','chancla','foco');R=(-.5,-.4,1.35+.12*sin(t*5));B.pon((-.42,.75,0),-.45,(-.08,.04*sin(t*2),-.1),cad=w,R=(-.35,-.3,1.),L=(.35,-.3,1.),cara=car('beto',T_));lola(t,.75,-1.6,.4,pi-.35,cab=(.03,.12*sin(t*3),.1),R=R,mR='puno',L=(.5,-.4,1.3-.12*sin(t*5)),cara=car('lola',T_,1.,('A','E','O','m','c')[int(T_*8)%5],br=.3,bh=.4));chan((R[0],R[1]-.07,R[2]+.18),(1.35,0,.1),L.r);e=A['s4'].data.energy;luces('sala',(.6,-.6,.3),pi,.7,.9,kc='ffd9ec');A['s4'].data.energy=e;cam((-.05,3.35,1.95),(.32,-1.0,1.78),36)
        elif n in('regresa','tiembla','amor'):
            y=-1.3;x=.5;q=sv(-.15,.95,t) if n=='regresa' else 1;a,b=temblor(t,.0 if n=='regresa' else .014);z=.38+3.6*(1-q)
            ver('bodega','chuy',*(['brillitos'] if n=='regresa' else []));brillos((x,y,.1),T_,.9);brilloC(1.3 if n=='regresa' else 1)
            kw={'regresa':dict(cab=(.05,.1*sin(t*5),0),R=(-.55,-.2,1.7-.4*q),L=(.55,-.2,1.7-.4*q),cara=car('chuy',T_,1.4,'S',br=-1.,bh=1.)),
             'tiembla':dict(cab=(b,.05*sin(t*20),0),R=(-.14,-.42,1.5),L=(.14,-.42,1.5),cara=car('chuy',T_,1.35,'E',br=-1.,bh=.8,gx=.6)),
             'amor':dict(cab=(.10+b,.10*sin(t*2),0),inc=.06,R=(-.16,-.46,1.2),L=(.16,-.46,1.2),cara=car('chuy',T_,1.15,'triste',br=-1.,bh=.5,gx=.5*sin(t*2.3)))}[n]
            fant(t,x+a,y,z,**kw);e=130;luces('sala',(x,y,.38),pi,.75,1.,kc='cfe4ff');A['s4'].data.energy=e;cam((x-.15,1.95 if n!='amor' else 1.65,1.9),(x,y,2.08),45)
        elif n=='agacha':
            y=-.9;x=.4;q=sv(.18,.42,t);ver('bodega','chuy','chancla');fant(t,x,y,.38-.78*q,cab=(.25*q,0,0),R=(-.30,-.35,1.55+.3*q),L=(.30,-.35,1.55+.3*q),cara=car('chuy',T_,1.4 if t<.35 else 0,'S',br=-1.,bh=1.));v=(t-.12)/.62;chan((x-1.9+3.8*v,y+.25,2.05+.12*sin(pi*v)),(.4,t*-17,.5));luces('sala',(x,y,.38),pi,.75,1.,kc='cfe4ff');A['s4'].data.energy=110;cam((x-.1,y+3.6,1.6),(x,y,1.7),44)
        else:
            y=-1.35;xs=.62;x=.45;L_=['bodega','chuy','lola'];d={'comen':.58,'hug':.47,'brillan':.47,'gracias':.55}[n];g={'comen':.25,'hug':.62,'brillan':.55,'gracias':.12}[n];f=1.3*sv(.2,1.4,t) if n=='brillan' else .5 if n=='gracias' else 0;up=.45*sv(.2,1.5,t) if n=='brillan' else 0
            # con giro pi, x local va al reves
            if n=='comen':
                m=.12*abs(sin(t*5));L_+=['taj1','taj2'];kc=dict(R=(-.17,-.58,1.24+m),mR='puno',L=(.4,-.35,1.));kl=dict(L=(.17,-.58,1.24+m),mL='puno',R=(-.4,-.35,1.));bo=('E','m')[int(t*5)%2]
                for h,p,o in((A['taj1'],C.r,-.05),(A['taj2'],L.r,.05)):h.parent=p;h.location=(o,-.70,1.40+m);h.rotation_euler=(-.9,0,0)
                cc=dict(ab=1.,fija=bo,bh=.6);cl=dict(ab=.9,fija=bo,bh=.6)
            elif n=='gracias':kc=dict(R=(-.45,-.25,1.5+.08*sin(t*7)),L=(.3,-.3,1.));kl=dict(L=(.12,-.42,1.2),R=(-.12,-.42,1.2));cc=dict(ab=.0,q='sonrie',bh=.4);cl=dict(ab=.85,q='sonrie',bh=.5,br=-.5)
            else:kc=dict(R=(.18,-.52,1.15),L=(.42,-.38,1.05));kl=dict(L=(-.18,-.52,1.15),R=(-.42,-.38,1.05));cc=dict(ab=0,fija='feliz' if n=='brillan' else 'sonrie',bh=.5);cl=dict(cc)
            fq=lambda q_,c:car(q_,T_,c.pop('ab'),c.pop('q','x'),**c)
            fant(t,x+d,y,.35+up,pi+g,cab=(.03,.10 if n in('hug','brillan') else .05*sin(t*3),0),cara=fq('chuy',cc),**kc);lola(t,x-d,y,.35+up,pi-g,cab=(.03,-.10 if n in('hug','brillan') else .05*sin(t*3+1),0),cara=fq('lola',cl),**kl)
            if n in('brillan','gracias'):L_+=['brillitos'];brillos((x,y,.2+up),T_,1.25,.8);brilloC(1+f);brilloL(1+f)
            ver(*L_);e=60+260*f*(n=='brillan');luces('sala',(x,y,.35),pi,.75,1.,kc='ffe9f2');lz(A['s1'],(x-.2,y+3.6,2.6),(x,y,1.9),60);A['s4'].location=(x,y+.6,1.4);A['s4'].data.energy=e;A['s4'].data.color=rgb('e8c0ff')[:3]
            cam((x,y+3.75,1.9),(x,y,2.0+up*.6),{'comen':33,'gracias':33,'hug':42,'brillan':35}[n])
    elif n in('bajo','cerro'):
        if n=='bajo':
            ver('bodega','lola');q=t/1.14;x=-1.3;y=-2.9+1.7*q;lola(t,x,y,1.95-1.35*q,cab=(.08,.10*sin(t*6),0),R=(-.5,-.25,1.35),L=(.5,-.25,1.35),cara=car('lola',T_,.95,'sonrie',bh=.6));e=80;luces('sala',(x,y,1.0),pi,.7,1.,kc='ffd9ec');A['s4'].data.energy=e;cam((-.2,2.6,1.7),(-1.2,-1.6,2.3),38)
        else:
            q=sv(.75,.92,t);g=math.exp(-max(0,t-.9)*9)*(t>.9);A['p3'].rotation_euler.z=1.7*(1-q)+.03*g*sin(t*80)
            bodega(1 if t<.88 else 0)
            if t>=.88:A['bp'].data.energy=8;em(A['hueco'],.6);A['bn'].data.energy=40
            ver('bodega','lola');lola(t,.62,-1.5,.3,.45,cab=(-.18,.05,0),R=(-.55,-.2,1.6 if t>.9 else 1.0),L=(.55,-.2,1.6 if t>.9 else 1.0),cara=car('lola',T_));e=60;luces('sala',(.6,-1.5,.3),0,.0,.45);A['s4'].data.energy=e;cam((.1,2.7,1.5),(-.45,-3.2,2.65),37,.03)
    else:raise SystemExit('falta la toma '+n)
E1.toma=toma;cuadro=E1.cuadro
