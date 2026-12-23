# tomas de la parte 3. Usa el motor, los personajes y los lugares de ../beto y ../beto2
import sys,os,importlib.util
AQ=os.path.dirname(os.path.abspath(__file__));V1=os.path.join(AQ,'..','beto');V2=os.path.join(AQ,'..','beto2');sys.path[:0]=[AQ];sys.path+=[V2,V1]
import tomas
sp=importlib.util.spec_from_file_location('escenas2',os.path.join(V2,'escenas.py'));E2=importlib.util.module_from_spec(sp);sp.loader.exec_module(E2)
globals().update({k:v for k,v in vars(E2).items() if not k.startswith('__')})
sys.path.insert(0,AQ)
from extra3 import *
E1=E2.E1;hacer3(A);M=Michi();P['michi']=M;E2.QUIEN['m']='michi';E1.TODAS[:]=list(COL)
DES=[A[f'd{i}'] for i in(1,2,3,4)]
b_=M.cara.data.materials[0].node_tree.nodes['Principled BSDF'];b_.inputs['Specular IOR Level'].default_value=.2
AFUERA={'inicio','escalera','valiente','subo','escalon','rentaban','vivo'} # tomas en la sala
MY=-1.9;MZ=.59;ME=.68
def michi(t,x=0,y=MY,z=MZ,g=pi,**k):
    k={'cad':.012*sin(t*2.4),**k};M.pon((x,y,z),g,esc=ME,**k);M.cola.rotation_euler=(.12*sin(t*1.7),.25*sin(t*2.3),.35*sin(t*1.9));M.corb.rotation_euler=(-.03,.04*sin(t*3),0)
def desvan(luz=1):
    BG.inputs[1].default_value=.42 if luz else .16;em(A['vid'],1.4 if luz else 2.2);em(A['lun'],2.4 if luz else 3.6);A['dl'].data.energy=330 if luz else 560;A['dn'].data.energy=62 if luz else 24;A['dw'].data.energy=75 if luz else 8;em(A['hued'],.9)
OSC={'puerta','otravez','cajas','telas','sombra','horns','devil','escoba','cierra','cuidado','karate','sedice','abreojos','nodevil'}
def esco(p,rot,pa=B):h=A['escoba'];h.parent=pa.r if pa else None;h.location=p;h.rotation_euler=rot
def tel(p,rot,e=.55,pa=B):h=A['cel3'];h.parent=pa.r if pa else None;h.location=p;h.rotation_euler=rot;h.scale=(e,)*3
def toma(n,t,u,T_):
    for i in range(4):A[f's{i+1}']=(SALA if n in AFUERA else DES)[i]
    for x in SALA+BOD+DES:x.data.energy=0
    BG.inputs[1].default_value=.55;brilloC(1);brilloL(1);em(A['rend'],1.2);em(A['humo'],.35);A['luzesc'].data.energy=0;A['puerta2'].rotation_euler.z=1.75;A['sotano'].rotation_euler=(0,0,0);A['sotano'].location=(0,4.40,0);A['pd'].rotation_euler.z=0
    A['cpizza'].hide_render=True;llamitas(T_)
    for z,a in A['pizza']:z.location=(0,0,.03);visible(z,True)
    SALA[2].data.color=rgb('ff7a3a')[:3];SALA[3].data.color=rgb('7fc4ff')[:3]
    for o in('cel','llave','tajada','rueda','queso','escoba','cel3','tela','atun','abierta','caja'):A[o].parent=None;A[o].scale=(1,1,1);A[o].rotation_euler=(0,0,0);A[o].location=(0,0,0)
    w=.02*sin(T_*2.2);hx=.05*sin(T_*3.1);osc=n in OSC;Kb=.62 if osc else .85
    if n not in AFUERA:desvan(0 if osc else 1)
    BP=(.05,1.3,0)
    def cB(d=3.05,z=1.75,mz=1.68,l=47,dx=.1):cam((BP[0]+dx,BP[1]-d,z),(BP[0],BP[1],mz),l)
    def cM(d=2.45,z=1.85,mz=1.68,dx=.1,l=46):cam((dx,MY+d,z),(0,MY,mz),l)
    def lM(k=.8,r=.9):luces('sala',(0,MY,.25),pi,k,r)
    # ================= SALA
    if n in('inicio','valiente','subo'):
        ver('sala','beto','hueco');y=-.3;a,b=temblor(t,.005)
        if n=='inicio':kw=dict(cab=(.03*sin(t*7),.07*sin(t*2.6),hx),R=(-.42,-.42,1.25+.08*sin(t*7)),L=(.42,-.40,1.2),cara=car('beto',T_,1.2,'x',br=-.6,bh=.7))
        if n=='valiente':kw=dict(cab=(-.06,.08*sin(t*2),.15),R=(-.62,.0,1.72+.03*sin(t*9)),L=(.62,.0,1.72+.03*sin(t*9)),mR='puno',mL='puno',cara=car('beto',T_,.8,'chueca',br=.6,bh=.3))
        if n=='subo':kw=dict(cab=(b,.05,.35),L=(.5,-.35,1.62),mL='punta',R=(-.4,-.3,1.),cara=car('beto',T_,1.2,'x',br=-.8,gx=.7,gy=-.5,bh=.6))
        B.pon((a if n!='valiente' else 0,y,0),0,**{'cad':w,**kw});luces('sala',(0,y,0),0);cam((.12,y-(3.05 if n!='valiente' else 3.6),1.75),(0,y,1.68),47)
    elif n=='escalera':
        ver('sala','hueco');BG.inputs[1].default_value=.25;A['luzesc'].data.energy=(90 if int(T_*12)%7 else 25);luces('sala',(1.9,.4,0),0,.30,.25);cam((1.55-.1*u,-2.6+.5*u,1.05),(1.98,2.4,2.55),36,.05)
    elif n=='escalon':
        ver('sala','beto','hueco');k=t*1.05;fr=k%1;ba=math.floor(k);q=sv(.15,.9,fr);y=-.05+.34*(ba+q);z=.06+.3*(ba+q) # sube pegado a la escalera
        izq=ba%2;a=.13*sin(pi*q);pie={('R' if izq else 'L'):((-.15 if izq else .15),-.10+.1*q,-.02*q+a),('L' if izq else 'R'):((.15 if izq else -.15),.02*q,0)}
        BG.inputs[1].default_value=.4;A['luzesc'].data.energy=45;B.pon((1.98,y,z+.3),pi-.35,(-.12,.04*sin(t*4),.55*sin(t*1.9)),pie=pie,cad=-.03,R=(-.45,-.3,1.15),L=(.42,-.35,1.25),cara=car('beto',T_,1.3,'x',br=-.9,gx=.5*sin(t*2),bh=.5));luces('sala',(1.8,y,z),-1.2,.9,.8);cam((-1.2,-1.75,1.35),(1.75,.45,1.75),38,.04)
    elif n=='rentaban':
        y=-1.5;ver('sala','chuy','lola','queso','rueda');h=A['queso'];h.parent=C.r;h.location=(.0,-.62,1.18);h.rotation_euler=(1.2,0,0);h=A['rueda'];h.parent=L.r;h.location=(0,-.62,1.18);h.rotation_euler=(1.3,0,0)
        fant(t,.55,y,.35,pi+.2,cab=(.12,.06*sin(t*3),0),R=(-.30,-.52,1.15),L=(.30,-.52,1.15),cara=car('chuy',T_,.95,'triste',br=-.8));lola(t,-.55,y,.35,pi-.2,cab=(.10,.06*sin(t*3+1),0),R=(-.30,-.52,1.15),L=(.30,-.52,1.15),cara=car('lola',T_,.95,'chueca',br=-.5));e=70;luces('sala',(0,y,.35),pi,.7,1.,kc='ffe9f2');SALA[3].location=(0,y+.6,1.4);SALA[3].data.energy=e;cam((0,y+3.75,1.9),(0,y,1.95),34)
    elif n=='vivo':
        y=-.6;ver('sala','beto');q=abs(sin(t*4.2));B.pon((0,y,.0),.0,(-.08,.12*sin(t*4.2),0),cad=.04*q-.02,R=(-.68,-.25,1.5+.12*q),L=(.68,-.25,1.5+.12*q),cara=car('beto',T_,.9,'sonrie',bh=.7));luces('sala',(0,y,0),0,1.05);cam((0,y-3.6,1.7),(0,y,1.6),42)
    # ================= ATICO: lugares
    elif n=='puerta':
        a=1.5*sv(1.0,2.1,t);A['pd'].rotation_euler.z=-a;ver('desvan','beto');em(A['hued'],2.6);A['dl'].data.energy=140;A['dw'].data.energy=0;A['dn'].data.energy=30;lz(DES[2],(-1.05,3.85,1.9),(-.7,0,.3),90*sv(1.,2.,t))
        B.pon((-1.02,5.2-1.9*sv(1.45,2.3,t),0),0,(.03,.04*sin(t*3),.3*sin(t*1.8)),cad=w,R=(-.4,-.35,1.1),L=(.4,-.35,1.1),cara=car('beto',T_,1.3,'x',br=-.9,bh=.6,gx=.5*sin(t*2)));lz(DES[0],(.1,.5,2.2),(-1.05,3.4,1.5),42);lz(DES[1],(.8,2.8,2.4),(-1.05,3.4,1.5),40);cam((.35-.1*u,-1.1+.3*u,1.35),(-.95,3.9,1.45),40,-.03)
    elif n=='cajas':
        q=sv(0,1,u);ver('desvan','baul');desvan(1);A['dl'].data.energy=700;A['dn'].data.energy=210;A['dw'].data.energy=170;BG.inputs[1].default_value=.8;cam((-.9+1.8*q,3.1-.3*q,1.7),(.9-1.8*q,-3.4,1.55),29)
    elif n in('sombra','horns'):
        ver('desvan','silueta',*(['baul'] if n=='sombra' else []));h=A['sil'];h.rotation_euler=(0,.05*sin(t*3),0);em(A['vid'],2.6);A['dn'].data.energy=30
        if n=='sombra':cam((.7-.2*u,1.6-.5*u,1.45),(0,-3.9,2.05),40,.04)
        else:lz(DES[2],(0,-2.2,.6),(0,-3.9,2.2),60);DES[2].data.color=rgb('ff2a1a')[:3];em(A['vid'],2.);cam((.0,-1.2-.25*u,1.75),(0,-3.9,2.32),44,-.05)
    elif n=='sedice':
        ver('desvan','silueta','miradas');em(A['vid'],2.2);h=A['sil'];h.rotation_euler=(0,.03*sin(t*3),0);p=abs(sin(t*9))*.02 if .2<t<2.3 else 0;h.location.z=2.18+p;A['mir'].location=(0,-3.80,2.22+p);A['mir'].scale=(1,1,.08 if .55<t<.68 else .75);A['dn'].data.energy=26;cam((-.15,-.9-.2*u,1.95),(0,-3.9,2.25),44)
    elif n=='tuna':
        ver('desvan','baul','abierta','atun');A['abierta'].location=(0,MY,.60);A['abierta'].rotation_euler=(0,0,pi+.25*sin(t*1.5));A['atun'].parent=A['abierta'];lM(1.1,.7);cam((.0,MY+1.35,1.75),(0,MY-.02,.72),46)
    elif n=='missed':
        ver('desvan','cel3');k=1-sv(0,.22,t);A['dw'].data.energy=30;tel((.05,.6,1.6-k*.6),(-.05,.07*sin(t*38)*(int(t*2.4)%2==0)+k*.5,.12*cos(t*1.8)),1,None);luces('sala',(.05,.6,0),0,.35,.4);cam((.05,-1.0,1.6),(.05,.6,1.6),50)
    # ================= ATICO: los dos
    elif n in('deal','miran'):
        ver('desvan','baul','beto','michi');x=.30
        if n=='deal':
            s=.05*sin(t*11)*(t>.5);B.pon((.80,-1.15,0),1.05+pi/2-1.2,(.12,0,-.25),cad=w,R=(-.18,-.62,1.18+s),L=(.45,-.2,1.),cara=car('beto',T_,1.,'sonrie',bh=.5));michi(t,-.12,g=pi-.55,cab=(-.05,0,.2),L=(.05,-.66,1.10+s*1.4),R=(-.42,-.2,1.0),cara=car('michi',T_,.8,'sonrie'))
            luces('sala',(.2,MY+.4,.1),pi,.85,.9);cam((.30,2.25,1.75),(.42,-1.6,1.5),36)
        else:
            q=.55*sv(.1,.45,t);B.pon((.88,-1.75,0),pi,(.10*q,.0,q*1.1),cad=w,cara=car('beto',T_,1.25,'x',br=-.6,bh=.6,gx=.5));michi(t,-.22,cab=(-.15*q,0,-q*1.1),cara=car('michi',T_,1.25,'x',bh=.6,gx=-.5));luces('sala',(.3,MY,.1),pi,.85,.9);cam((.40,1.9,1.7),(.40,-1.85,1.55),37)
    # ================= ATICO: don Michi
    elif n in('gato','corbata','soymichi','dueno','sera','frase','sin','perdiste','mira','bien','lograste','suspira','come','nopedi','pulgares'):
        L_=['desvan','baul','michi'];kw={}
        if n=='gato':q=sv(0,.25,t);kw=dict(cab=(-.04,.08*sin(t*3),0),R=(-.10,-.44,1.18+.02*sin(t*10)),L=(.50,-.1,1.0),cara=car('michi',T_,.85,'sonrie',bh=.5));desvan(q>.3);cM(2.75,1.6,1.62)
        if n=='corbata':kw=dict(cab=(.14,.05*sin(t*3),0),R=(-.10,-.42,1.20+.03*sin(t*12)),L=(.12,-.42,1.08),cara=car('michi',T_,.6,'sonrie',bh=.4,gy=.5));cam((.3,MY+1.55,1.55),(0,MY,1.47),46)
        if n=='soymichi':kw=dict(cab=(.10*sv(.2,.6,t)-.1*sv(.9,1.2,t),.04,0),R=(-.08,-.42,1.12),L=(.55,-.1,1.05),cara=car('michi',T_,.8,'x',bh=.4))
        if n=='dueno':kw=dict(cab=(-.10,.08*sin(t*2),0),R=(-.62,-.22,1.42+.05*sin(t*4)),L=(.62,-.22,1.42+.05*sin(t*4)),cara=car('michi',T_,.75,'sonrie',bh=.5));cam((.25,MY+2.7,1.05),(0,MY,1.62),44)
        if n=='sera':kw=dict(cab=(.02,.13*sin(t*2),0),R=(-.10,-.46,1.42),L=(.35,-.36,1.12),cara=car('michi',T_,.62,'chueca',br=.3,bh=.2))
        if n=='frase':kw=dict(cab=(.05,.05*sin(t*3),0),inc=.10,R=(-.40,-.46,1.5+.05*sin(t*7)),L=(.35,-.3,1.),cara=car('michi',T_,.72,'x',br=.5));cM(1.95,1.8,1.72)
        if n=='sin':a=.16*sin(t*11);kw=dict(cab=(.03,.09*sin(t*11),0),R=(-.40+a,-.5,1.62),L=(.35,-.3,1.),cara=car('michi',T_,.8,'x',br=.7));cM(2.2,1.8,1.72)
        if n=='perdiste':kw=dict(cab=(.04,0,0),cara=car('michi',T_,.45,'chueca',br=.1));cM(1.7,1.78,1.78,.0)
        if n=='mira':kw=dict(cab=(.02,.05*sin(t*2),0),inc=.16*u,R=(-.16,-.46,1.2),L=(.16,-.46,1.2),cara=car('michi',T_,1.3,'x',bh=.8));cM(2.0,1.78,1.72)
        if n=='bien':c=.10*abs(sin(t*13));kw=dict(cab=(.0,.07*sin(t*4),0),R=(-.07-c,-.54,1.30),L=(.07+c,-.54,1.30),cara=car('michi',T_,1.05,'sonrie',bh=.8))
        if n=='lograste':kw=dict(cab=(.12*sin(t*7),0,0),R=(-.42,-.46,1.32),L=(.42,-.46,1.32),cara=car('michi',T_,.95,'feliz',bh=.7));cM(2.15,1.8,1.7)
        if n=='suspira':q=sv(.05,.5,t);kw=dict(cab=(.26*q,.06*q,0),R=(-.14-.2*(1-q),-.60,1.15+.40*q),L=(.45,-.15,1.),cad=-.03*q,cara=car('michi',T_,.5,'triste',br=-.4))
        if n=='come':m_=.05*abs(sin(t*9));L_+=['tajada'];h=A['tajada'];h.parent=M.r;h.location=(0,-.66,1.52+m_);h.rotation_euler=(-.95,0,0);h.scale=(1.4,)*3;kw=dict(cab=(.05,.06*sin(t*9),0),R=(-.14,-.50,1.34+m_),L=(.14,-.50,1.34+m_),cara=car('michi',T_,0 if t<.9 else .8,'x',fija=('A','m')[int(t*6)%2],bh=.5));cM(2.2,1.8,1.66)
        if n=='nopedi':kw=dict(cab=(.03,.12*sin(t*5),0),R=(-.5,-.36,1.2),L=(.5,-.36,1.2),cara=car('michi',T_,.85,'x',br=.3,bh=.3))
        if n=='pulgares':kw=dict(cab=(.05,.06*sin(t*3),0),R=(-.36,-.60,1.50+.03*sin(t*8)),L=(.36,-.60,1.50+.03*sin(t*8+1)),cara=car('michi',T_,1.1,'triste',bh=.6,br=-.4));cM(2.15,1.8,1.7)
        ver(*L_);michi(t,**kw);lM(.95 if n!='gato' or t>.1 else .3)
        if n in('soymichi','sera','bien','suspira','nopedi'):cM()
    # ================= ATICO: Beto
    elif n in('otravez','telas','devil','escoba','cierra','cuidado','karate','abreojos','nodevil','habla','but','easy','wait','concentra','esta','yes','thank','oye','dospizzas','quien','suena','worse','mama','cuatro','contesto','dormido','ustedes'):
        L_=['desvan','beto'];a,b=temblor(t,.015 if n in('devil','mama') else .006 if n in('otravez','cierra','worse','quien') else 0);kw={};y=BP[1];z=0;cc=lambda:cB()
        if n=='otravez':kw=dict(cab=(.02,.10,0),R=(-.45,-.4,1.15),L=(.45,-.4,1.15),cara=car('beto',T_,.6,'chueca',br=.1,bh=.1,gx=.0))
        if n=='telas':L_+=['tela'];A['tela'].parent=B.H;kw=dict(cab=(.05,.12*sin(t*4),0),R=(-.36,-.5,1.62+.05*sin(t*11)),L=(.42,-.35,1.1),cara=car('beto',T_,.8,'chueca',br=-.5,gx=-.7,gy=-.3))
        if n=='devil':kw=dict(cab=(-.10,b,0),R=(-.52,-.15,1.62),L=(.52,-.15,1.62),cara=car('beto',T_,1.45,'S',br=-1.,bh=1.1))
        if n in('escoba','cierra','cuidado','abreojos'):
            L_+=['escoba'];g=.9*sin(t*13) if n=='cuidado' else 0;q=sv(0,.3,t) if n=='escoba' else 1
            th=(.62+.38*sin(t*13)) if n=='cuidado' else .62+.02*sin(t*20);o=V((.24,-.60,1.20-.5*(1-q)+(.06*cos(t*13) if n=='cuidado' else 0)));d_=V((sin(th),0,cos(th)));R=tuple(o-d_*.24);Lp=tuple(o+d_*.20);esco(o,(0,th+pi,0))
            kw=dict(R=R,L=Lp,mR='puno',mL='puno',cab=(.0,.05*sin(t*3),.0))
            kw['cara']={'escoba':lambda:car('beto',T_,1.1,'x',br=.6,bh=.2),'cierra':lambda:car('beto',T_,0,'E',br=-1.,bh=.2),'cuidado':lambda:car('beto',T_,0,'S',br=.8,bh=.4),'abreojos':lambda:car('beto',T_,0 if t<.45 else .5 if t<.7 else 1.2,'x',br=-.7,bh=.4)}[n]()
            cc=lambda:cam((.28,y-3.5,1.7),(.17,y,1.65),44)
        if n=='karate':s_=sv(0,.18,t);h_=sv(.75,.85,t);kw=dict(cab=(0,-.08,.12),lado=.08,R=(-.30-.1*h_,-.45-.25*h_,1.75-.35*h_),L=(.55,-.38,1.45),pie={'L':(.30,-.35,.52*s_),'R':(-.08,0,0)},cara=car('beto',T_,.0 if t<.4 else .7,'S',br=1.));cc=lambda:cB(4.0,1.35,1.28,42,.2)
        if n=='nodevil':kw=dict(cab=(.03,.22*sv(.2,.7,t),0),R=(-.35,-.4,1.12),L=(.35,-.4,1.12),cara=car('beto',T_,1.1,'x',br=-.3,bh=.7,gx=.1))
        if n=='habla':kw=dict(cab=(-.04,.06*sin(t*5),0),R=(-.47,-.24,1.62),L=(.47,-.24,1.62),cara=car('beto',T_,1.35,'O',br=-.6,bh=1.))
        if n=='but':L_+=['llave'];h=A['llave'];h.parent=B.r;h.location=(.22,-.58,1.46);h.rotation_euler=(0,0,.4*sin(t*4));kw=dict(cab=(.05,.09*sin(t*2.4),0),L=(.22,-.5,1.24),mL='puno',R=(-.35,-.5,1.22+.03*sin(t*7)),mR='punta',cara=car('beto',T_,1.05,'triste',br=-.9,bh=.4))
        if n=='easy':kw=dict(cab=(-.08,.14,.0),R=(.12,-.36,1.16),L=(-.12,-.40,1.10),cara=car('beto',T_,.6,'chueca',br=.4,bh=.4));cc=lambda:cB(2.7,1.7,1.7)
        if n=='wait':kw=dict(cab=(.0,.06*sin(t*14),0),R=(-.30,-.62,1.45+.05*sin(t*14)),L=(.30,-.62,1.45-.05*sin(t*14)),cara=car('beto',T_,1.35,'O',br=-1.,bh=.9))
        if n in('concentra','esta'):q=u if n=='concentra' else 1;kw=dict(cab=(.05,.04*sin(t*17),0),R=(-.30,-.42,1.60),L=(.30,-.42,1.60),mR='punta',mL='punta',cara=car('beto',T_,0 if n=='concentra' and int(t*1.1)%2==0 else .7,'E',br=.9,bh=-.2,lag=.6 if n=='esta' else 0));cc=lambda:cB(2.75-.25*q,1.75,1.74)
        if n=='yes':q=abs(sin(t*6.5));z=.22*q;kw=dict(cab=(-.15,0,0),R=(-.66,-.22,1.82),L=(.66,-.22,1.82),mR='puno',mL='puno',cad=-.04*(1-q),cara=car('beto',T_,0,'feliz',bh=.9));cc=lambda:cB(3.7,1.65,1.72,44)
        if n=='thank':kw=dict(cab=(.08,.10*sin(t*5),0),R=(-.42,-.55,1.42),mR='punta',L=(.42,-.55,1.42),mL='punta',cara=car('beto',T_,.9,'feliz',bh=.8))
        if n=='oye':kw=dict(cab=(.04,.16,0),R=(-.16,-.50,1.44),mR='punta',L=(.35,-.36,1.08),cara=car('beto',T_,.85,'x',br=.2,bh=.4,gx=-.4,gy=-.4))
        if n=='dospizzas':L_+=['caja'];kw=dict(cab=(.03,.10*sin(t*3),0),cara=car('beto',T_,1.,'x',br=-.2,bh=.6),**cajita())
        if n=='quien':kw=dict(cab=(.03+b,0,.12*sin(t*2)),R=(-.4,-.4,1.1),L=(.4,-.4,1.1),cara=car('beto',T_,1.4,'x',br=-1.,bh=.8,gx=.7*sin(t*3)));cc=lambda:cB(2.8,1.75,1.72)
        if n in('suena','cuatro','contesto','ustedes'):
            L_+=['cel3'];tel((-.28,-.53,1.36+w),(-.15,.06*sin(t*40)*(int(t*2.4)%2==0),pi+.25));kw=dict(R=(-.30,-.46,1.17+w),mR='puno',L=(.42,-.36,1.02))
            if n=='suena':kw.update(cab=(.12,.03*sin(t*3),-.1),cara=car('beto',T_,1.2,'x',br=-.7,gx=-.5,gy=.6,bh=.5))
            if n=='cuatro':kw.update(cab=(.03,.08*sin(t*3),0),L=(.45,-.45,1.25+.04*sin(t*8)),cara=car('beto',T_,1.25,'x',br=-1.,bh=.7,lag=.4))
            if n=='contesto':kw.update(cab=(.08,.10,-.15),L=(.02,-.72,1.36+.03*sin(t*22)),mL='punta',cara=car('beto',T_,1.1,'x',br=-.8,gx=-.5,gy=.5,bh=.4))
            if n=='ustedes':kw.update(cab=(.03*sin(t*7),.07*sin(t*3),0),L=(.30,-.64,1.42+.04*sin(t*8)),mL='punta',cara=car('beto',T_,1.05,'chueca',br=-.3,bh=.5));cc=lambda:cB(3.65,1.75,1.55,42,.0)
        if n=='worse':kw=dict(cab=(.05,.05*sin(t*3),0),inc=.08,R=(-.30,-.55,1.40),mR='punta',L=(.4,-.35,1.05),cara=car('beto',T_,1.2,'x',br=-.9,bh=.5))
        if n=='mama':kw=dict(cab=(-.14,b,0),R=(-.47,-.22,1.66),L=(.47,-.22,1.66),cara=car('beto',T_,1.5,'S',br=-1.,bh=1.2,lag=.8));cc=lambda:cB(2.7,1.72,1.72)
        if n=='dormido':q=sv(.05,.35,t);kw=dict(cab=(.10*q,.42*q,0),R=(.20,-.30,1.50),L=(.34,-.26,1.56),cara=car('beto',T_,0,('O','m')[int(t*3)%2],fija=None,bh=.2))
        ver(*L_);B.pon((BP[0]+a,y,z),0,**{'cad':w,**kw});luces('sala',BP,0,Kb,.9);cc()
    else:raise SystemExit('falta la toma '+n)
E1.toma=toma;cuadro=E1.cuadro
