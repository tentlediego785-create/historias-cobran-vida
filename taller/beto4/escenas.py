# tomas de la parte 4. Usa el motor, los personajes y los lugares de ../beto, ../beto2 y ../beto3
import sys,os,importlib.util
AQ=os.path.dirname(os.path.abspath(__file__));V1,V2,V3=[os.path.join(AQ,'..',x) for x in('beto','beto2','beto3')];sys.path[:0]=[AQ];sys.path+=[V3,V2,V1]
import tomas
sp=importlib.util.spec_from_file_location('escenas3',os.path.join(V3,'escenas.py'));E3=importlib.util.module_from_spec(sp);sp.loader.exec_module(E3)
globals().update({k:v for k,v in vars(E3).items() if not k.startswith('__')})
sys.path.insert(0,AQ)
from extra4 import *
hacer4(A);O=Mama();P['mama']=O;E2.QUIEN['n']='mama';E1.TODAS[:]=list(COL)
EM=.88;OY=-1.6
def mama(t,x=0,y=OY,z=0,g=pi,**k):k={'cad':.012*sin(t*2.6),**k};O.pon((x,y,z),g,esc=EM,**k)
AT={'inicio','dormido','mira1','silencio','phew','p48','p49'} # sigue en el atico
CALLE={'roberto','abreme','haunted'}
def toma(n,t,u,T_):
    for i in range(4):A[f's{i+1}']=(DES if n in AT else SALA)[i]
    for x in SALA+BOD+DES:x.data.energy=0
    BG.inputs[1].default_value=.55;brilloC(1);brilloL(1);em(A['rend'],1.2);em(A['humo'],.35);em(A['luzv'],.001);em(A['lat'],.01);A['luzesc'].data.energy=0;A['puerta'].rotation_euler.z=0;A['puerta2'].rotation_euler.z=1.75;A['sotano'].rotation_euler=(0,0,0);A['sotano'].location=(0,4.40,0);A['pd'].rotation_euler.z=0;A['faro'].data.energy=0
    A['cpizza'].hide_render=True;llamitas(T_);A['baul'].location=(0,-1.9,0);A['baul'].rotation_euler=(0,0,0)
    for h,s in A['hojas']:h.rotation_euler.z=-s*1.75
    SALA[2].data.color=rgb('ff7a3a')[:3];SALA[3].data.color=rgb('7fc4ff')[:3]
    for o in('cel','cel2','llave','tajada','rueda','queso','escoba','cel3','chancla','billete','cobija','olla','plancha','cajagato','p48','p49','dospi','caja'):A[o].parent=None;A[o].scale=(1,1,1);A[o].rotation_euler=(0,0,0);A[o].location=(0,0,0)
    w=.02*sin(T_*2.2);hx=.05*sin(T_*3.1)
    # ================= ATICO
    if n in AT:
        desvan(0 if n!='phew' else 1);BP=(.05,1.3,0)
        if n in('p48','p49'):
            ver('desvan',n);k=1-sv(0,.2,t);h=A[n];h.location=(.05,.6,1.6-k*.5);h.rotation_euler=(-.05,.07*sin(t*38)*(int(t*2.6)%2==0)+k*.4,.10*cos(t*1.8));luces('sala',(.05,.6,0),0,.35,.4);cam((.05,-1.0,1.6),(.05,.6,1.6),50);return
        L_=['desvan','beto'];l=47;d=3.05;kw={}
        if n=='inicio':kw=dict(cab=(.04,.05*sin(t*2),.22*sin(t*2)),R=(-.12,-.60,1.38),mR='punta',L=(.4,-.35,1.05),cara=car('beto',T_,1.1,'x',br=-.5,bh=.5,gx=.5*sin(t*2)))
        if n=='dormido':kw=dict(cab=(.10,.40+.03*sin(t*2.5),0),R=(.20,-.30,1.50),L=(.34,-.26,1.56),cara=car('beto',T_,0 if t<.9 else .45,'x',bh=.2,gx=-.8))
        if n in('mira1','silencio'):
            L_+=['cel3'];h=A['cel3'];h.parent=B.r;h.location=(-.28,-.53,1.36+w);h.rotation_euler=(-.15,.06*sin(t*40)*(n=='mira1' and int(t*2.4)%2==0),pi+.25);h.scale=(.55,)*3
            kw=dict(R=(-.30,-.46,1.17+w),mR='puno',L=(.42,-.36,1.02),cab=(.12,.03*sin(t*3),-.1),cara=car('beto',T_,1.2,'x',br=-.8,gx=-.5,gy=.6,bh=.5))
            if n=='silencio':kw.update(cab=(.06,.05,.30*sin(t*2.2)),cara=car('beto',T_,1.25,'x',br=-.6,gx=.8*sin(t*2.2),bh=.6))
        if n=='phew':q=sv(.0,.3,t);kw=dict(cab=(-.06+.10*q,.12*q,0),R=(-.16,-.46,1.86-.2*sv(.5,.9,t)),L=(.4,-.35,1.02),cad=-.04*q,cara=car('beto',T_,0 if t<.8 else .8,'sonrie',br=-.4,bh=.4))
        ver(*L_);B.pon(BP,0,**{'cad':w,**kw});luces('sala',BP,0,.66 if n!='phew' else .85,.9);cam((BP[0]+.1,BP[1]-d,1.75),(BP[0],BP[1],1.68),l)
    # ================= CALLE
    elif n in CALLE:
        ver('calle','mama')
        if n=='haunted':mama(t,.1,-2.7,.05,pi,cab=(-.22,0,0),inc=-.05,R=(-.62,-.1,1.75+.12*sin(t*12)),mR='puno',L=(.5,.0,1.0));luces('calle',(0,-2.7,0),0,.6,.6);em(A['luzv'],3.2);cam((-1.3,-11.2,1.0),(0,1.5,3.7),33,-.04)
        else:
            y=-1.6
            if n=='roberto':kw=dict(cab=(-.16,.04*sin(t*14),0),inc=-.05,R=(-.30,-.52,1.50),L=(.30,-.52,1.50),cara=car('mama',T_,.9,'S',br=1.1))
            else:kw=dict(cab=(-.04,.05*sin(t*6),0),inc=.08,R=(-.46,-.48,1.50+.10*abs(sin(t*9))),mR='punta',L=(.52,-.02,.98),mL='puno',cara=car('mama',T_,.75,'x',br=1.3))
            mama(t,0,y,.05,pi,**kw);luces('calle',(0,y,0),pi,1.,1.);cam((.12,y+3.0,1.35),(0,y,1.52),44 if n=='roberto' else 50)
    # ================= SALA: lugares
    elif n=='toca':
        ver('sala');A['puerta2'].rotation_euler.z=0;g=0
        for x in(.10,.30,.50):
            if 0<=t-x<.2:g=math.exp(-(t-x)*13)
        A['puerta2'].rotation_euler.z=.03*g*sin(t*90);A['puerta2'].location=(-.57,-4.45+.05*g,0);luces('sala',(0,-3.4,0),pi,.8,.3);cam((.25,-.4,1.35),(0,-4.45,1.35+.02*g),40,.03);return
    elif n in('corren','yoescondo','afuera','mom','workeando','butmom','como','fuistes','maestro','repente','wait','bro','cobre','sorry','domingo','ustedes'):
        L_=['sala','beto','hueco'];a,b=temblor(t,.016 if n in('afuera','fuistes','wait') else .006 if n in('mom','yoescondo','bro') else 0);x=0;y=-.3;z=0;d=3.05;l=47;mz=1.68;cz=1.75;kw={}
        if n=='corren':f=t*13;pi_,z_=B.anda(f,.30);x=-.75+t*.62;y=.5-t*.35;s_=sin(f);kw=dict(cab=(-.05,.06*s_,.1),inc=.14,R=(-.45,-.35*s_-.1,1.15),L=(.45,.35*s_-.1,1.15),mR='puno',mL='puno',pie=pi_,cad=z_+.03,cara=car('beto',T_,1.4,'S',br=-1.,bh=1.));d=0
        if n=='yoescondo':L_+=['rueda'];h=A['rueda'];h.parent=B.r;h.location=(.0,-.56,1.60-.10*sv(.0,.3,t));h.rotation_euler=(pi/2,0,0);h.scale=(1.25,)*3;kw=dict(cab=(b,.03,0),R=(-.30,-.52,1.42),L=(.30,-.52,1.42),cara=car('beto',T_,1.3,'x',br=-1.,bh=.8,gx=.6*sin(t*6)))
        if n=='afuera':kw=dict(cab=(-.10,b,0),R=(-.50,-.18,1.62),L=(.50,-.18,1.62),cara=car('beto',T_,1.45,'S',br=-1.,bh=1.1))
        if n=='mom':kw=dict(cab=(.10,.05*sin(t*4),0),R=(-.10,-.44,1.05),L=(.12,-.44,1.03),cara=car('beto',T_,1.1,'sonrie',br=-1.,bh=.5,gx=.6*sin(t*3),lag=.3))
        if n=='workeando':kw=dict(cab=(.06,.14*sin(t*3),0),R=(-.48,-.40,1.25+.06*sin(t*8)),L=(.48,-.40,1.25+.06*sin(t*8+1)),cara=car('beto',T_,.95,'chueca',br=-.9,bh=.4))
        if n=='butmom':kw=dict(cab=(.03,.10,0),R=(-.4,-.4,1.12),L=(.4,-.4,1.12),cara=car('beto',T_,1.,'x',br=-.3,bh=.4))
        if n=='como':kw=dict(cab=(.04,.16*sin(t*2.2),0),R=(-.16,-.50,1.44),mR='punta',L=(.38,-.36,1.08),cara=car('beto',T_,.85,'x',br=.2,bh=.5,gx=.4))
        if n=='fuistes':kw=dict(cab=(-.08,b,0),R=(-.50,-.22,1.62),L=(.22,-.66,1.42),mL='punta',cara=car('beto',T_,1.45,'O',br=-.7,bh=1.1));d=2.8
        if n=='maestro':q=sv(.2,1.,t);kw=dict(cab=(.20*q,.10*q,0),cad=-.05*q,R=(-.52,-.15,.85),L=(.52,-.15,.85),cara=car('beto',T_,.7,'triste',br=-1.,lag=.3,gy=.3*q));d=3.05-.25*u
        if n=='repente':kw=dict(cab=(.03,.08,.20),inc=.06,L=(.26,-.60,1.42),mL='abierta',R=(-.4,-.35,1.05),cara=car('beto',T_,1.1,'x',br=-.5,gx=.8,bh=.4))
        if n=='wait':kw=dict(cab=(-.05,b,0),R=(-.34,-.62,1.45),L=(.34,-.62,1.45),cara=car('beto',T_,1.5,'S',br=-.8,bh=1.2));d=2.8
        if n=='bro':kw=dict(cab=(.05,.06*sin(t*8),0),R=(-.47,-.24,1.62),L=(.47,-.24,1.62),cara=car('beto',T_,1.35,'x',br=-1.,bh=.9))
        if n=='cobre':L_+=['billete'];h=A['billete'];h.parent=B.r;h.location=(-.26,-.60,1.31+w);h.rotation_euler=(pi/2-.1,.08*sin(t*5),.1);h.scale=(1.35,)*3;kw=dict(cab=(.08,.08*sin(t*3),-.1),R=(-.30,-.52,1.13+w),mR='puno',L=(.42,-.40,1.2),cara=car('beto',T_,1.2,'triste',br=-1.,gx=-.5,gy=.3,bh=.6))
        if n=='sorry':kw=dict(cab=(.12,.10,0),R=(-.05,-.50,1.24),L=(.05,-.50,1.24),cara=car('beto',T_,1.05,'triste',br=-1.,bh=.5,lag=.4))
        if n=='domingo':kw=dict(cab=(-.02,-.14,0),L=(.20,-.70,1.20+.03*sin(t*10)),R=(-.42,-.2,1.05),cara=car('beto',T_,.65,'chueca',br=.4,bh=.5,gx=.3))
        if n=='ustedes':kw=dict(cab=(.03*sin(t*7),.07*sin(t*3),0),R=(-.34,-.62,1.42+.04*sin(t*8)),mR='punta',L=(.5,-.3,1.0),cara=car('beto',T_,1.05,'chueca',br=.3,bh=.4));d=3.65;l=42;mz=1.55
        ver(*L_);B.pon((x+a,y,z),.35 if n=='corren' else 0,**{'cad':w,**kw});luces('sala',(x,y,0),0)
        if n=='corren':cam((.35,-4.1,1.5),(.0,-.2,1.5),38,.05)
        else:cam((x+.1,y-d,cz),(x,y,mz),l)
    elif n in('cajagato','elegante'):
        y=-1.6
        if n=='cajagato':
            ver('sala','michi','cajagato');A['cajagato'].location=(0,y,0);A['cajagato'].rotation_euler=(0,0,pi);q=sv(.0,.22,t);p=.06*sin(t*3);michi(t,0,y,.02+.34*q-.30*sv(.68,.8,t),cab=(.05,0,.45*sin(t*7)),R=(-.45,-.1,1.),L=(.45,-.1,1.),cara=car('michi',T_,1.35,'x',bh=.8,gx=.6*sin(t*7)));luces('sala',(0,y,0),pi,.9);cam((.15,y+2.9,1.45),(0,y,.98),44)
        else:
            ver('sala','michi','baul');A['baul'].location=(0,y,0);michi(t,0,y,cab=(-.05,.10*sin(t*2),0),R=(-.10,-.44,1.18+.02*sin(t*8)),L=(.50,-.1,1.0),cara=car('michi',T_,.75 if t<1.3 else 0,'sonrie',bh=.5));luces('sala',(0,y,.25),pi,.95,.95);cam((.1,y+2.45,1.85),(0,y,1.68),46)
    elif n in('fantasmas','sale','abuelo'):
        if n=='fantasmas':
            y=-1.5;a,b=temblor(t,.014);ver('sala','chuy','lola');fant(t,.46+a,y,.35,pi+.55,cab=(b,.10,0),R=(.18,-.52,1.15),L=(.42,-.38,1.05),cara=car('chuy',T_,1.35,'E',br=-1.,bh=.9));lola(t,-.46-a,y,.35,pi-.55,cab=(-b,-.10,0),L=(-.18,-.52,1.15),R=(-.42,-.38,1.05),cara=car('lola',T_,1.35,'E',br=-1.,bh=.9));e=70
        elif n=='sale':
            y=-1.3;q=sv(.6,1.6,t);ver('sala','mama','chuy');mama(t,-.42,y+.2,0,pi+.0,cab=(.05,.04*sin(t*2),.25),R=(-.52,-.02,.98),mR='puno',L=(.52,-.02,.98),mL='puno',cara=car('mama',T_,.75,'x',br=.9,gx=-.4));fant(t,.62,y-1.1,-1.9+2.25*q,pi-.25,cab=(.05,0,0),R=(-.5,-.35,1.75),L=(.5,-.35,1.75),cara=car('chuy',T_,.9,'chueca',br=.9));e=110*q
        else:
            y=-1.4;ver('sala','mama','chuy','lola','brillitos');brillos((0,y,.2),T_,1.35,.8);bo=lambda q_:car(q_,T_,0,'sonrie',fija='feliz',bh=.5);mama(t,-.0,y+.12,0,pi,cab=(.04,.08*sin(t*3),0),R=(-.42,-.36,1.2),L=(.42,-.36,1.2),cara=car('mama',T_,0,'sonrie',fija='feliz',bh=.6,lag=.4))
            fant(t,.62,y-.25,.30,pi+.55,cab=(.04,.12,0),R=(.10,-.55,1.25),L=(.42,-.38,1.05),cara=bo('chuy'));lola(t,-.64,y-.25,.30,pi-.55,cab=(.04,-.12,0),L=(-.10,-.55,1.25),R=(-.42,-.38,1.05),cara=bo('lola'));e=90
        luces('sala',(0,y,.2),pi,.78,1.,kc='ffe9f2');SALA[3].location=(.4,y+.5,1.3);SALA[3].data.energy=e;SALA[3].data.color=rgb('b8c0ff')[:3]
        if n=='sale':cam((.05,y+3.3,1.7),(.08,y,1.62),38)
        else:cam((0,y+3.75,1.9),(0,y,1.9 if n!='abuelo' else 1.75),34 if n!='abuelo' else 32)
    # ================= SALA: Chuy
    elif n in('buu','tapa','blanket','mija'):
        x=0;y=-1.4;L_=['sala','chuy'];z=.36;d=3.2;e=60
        if n=='buu':q=sv(0,.25,t);d=3.2;z=.36+.1*q;kw=dict(cab=(.05,.05*sin(t*18),0),inc=.14*q,R=(-.52,-.45,1.75+.05*sin(t*15)),L=(.52,-.45,1.75+.05*sin(t*15+1)),cara=car('chuy',T_,1.2,'O',fija='O',br=1.));brilloC(1.6);e=150
        else:
            if n!='mija':L_+=['cobija'];h=A['cobija'];h.parent=C.B;h.location=(0,0,0)
            if n=='tapa':kw=dict(cab=(.12,.05*sin(t*2),0),R=(-.10,-.16,1.2),L=(.10,-.16,1.2),cara=car('chuy',T_,1.1,'triste',br=-.8,gx=.6*sin(t*2),bh=.4))
            if n=='blanket':kw=dict(cab=(.05,.14*sin(t*3),0),R=(-.10,-.16,1.2),L=(.10,-.16,1.2),cara=car('chuy',T_,0,'sonrie',bh=.6));d=2.7
            if n=='mija':a,b=temblor(t,.004);kw=dict(cab=(.05+b,.05*sin(t*2),0),inc=.08,R=(-.40,-.62,1.35),L=(.40,-.62,1.35),cara=car('chuy',T_,1.15,'triste',br=-1.,bh=.7,lag=.8));e=110
        ver(*L_);fant(t,x,y,z,**kw);luces('sala',(x,y,.35),pi,.75,1.,kc='cfe4ff');SALA[3].data.energy=e;cam((-.1,y+d,1.95),(x,y,2.08),45)
    # ================= SALA: mama
    elif n in('entra','dedo','que','seria','tapese','resfriar','heroe','barre','frijoles','plancha','quien','pidio','sedice','fuiste','mirada','llora','papa'):
        y=OY;L_=['sala','mama'];d=2.75;l=46;mz=1.55;cz=1.75;x=0;kw={};MA=lambda ab=1.,q='x',**k:car('mama',T_,ab,q,**k);CIN=dict(R=(-.50,.0,.98),mR='puno',L=(.50,.0,.98),mL='puno')
        if n=='entra':q=sv(0,.35,t);y=OY-1.6*(1-q);kw=dict(cab=(.04,.05*sin(t*8),0),inc=.06,**CIN,cara=MA(.85,br=1.3));d=2.75+(OY-y)+.35
        if n=='dedo':kw=dict(cab=(.06,.10*sin(t*5),0),inc=.10,R=(-.30+.12*sin(t*11),-.62,1.48),mR='punta',L=(.50,.0,.98),mL='puno',cara=MA(.7,br=1.4));d=2.4
        if n=='que':kw=dict(cab=(.10,.22*sv(0,.3,t),0),inc=.12,**CIN,cara=MA(.5,'chueca',br=.9,gx=.1));d=2.45;mz=1.6
        if n=='seria':kw=dict(cab=(.02,0,0),**CIN,cara=MA(.45,'x',br=.3));d=2.1;mz=1.6
        if n in('tapese','resfriar'):kw=dict(cab=(.02,-.08,.12*sin(t*2)),R=(-.42+.06*sin(t*9),-.55,1.36),L=(.50,.0,.98),mL='puno',cara=MA(.6,br=.5,gx=.4))
        if n=='resfriar':kw=dict(cab=(.05,.14*sin(t*5),0),R=(-.34+.13*sin(t*10),-.60,1.50),mR='punta',L=(.50,.0,.98),mL='puno',cara=MA(.7,br=.4,bh=.3))
        if n=='heroe':L_+=['escoba'];th=.12;h=A['escoba'];h.parent=O.r;h.location=(-.62,-.32,1.02);h.rotation_euler=(0,pi+.06,0);kw=dict(cab=(-.10,.06*sin(t*2),.10*sin(t*1.5)),R=(-.62,-.27,1.12),mR='puno',L=(.52,.0,1.0),mL='puno',cara=MA(.75,'sonrie',br=.6));d=3.3;cz=.85;mz=1.45
        if n=='barre':L_+=['escoba'];s_=sin(t*17);y=OY+.2;x=.35*sin(t*4.5);h=A['escoba'];h.parent=O.r;h.scale=(.76,)*3;h.location=(.10+.16*s_,-.58,.70);h.rotation_euler=(.25,-.35*s_,0);kw=dict(cab=(.22,.05*s_,0),inc=.14,R=(-.02+.10*s_,-.52,1.12),L=(.10+.18*s_,-.55,.84),mR='puno',mL='puno',cara=MA(.8,'chueca',br=.7,gy=.5));d=3.5;cz=1.6;mz=1.2
        if n=='frijoles':
            L_+=['olla'];h=A['olla'];h.parent=O.r;h.location=(0,-.66,1.16);h.rotation_euler=(.30,0,0)
            kw=dict(cab=(.10,.08*sin(t*3),0),R=(-.33,-.62,1.18),L=(.33,-.62,1.18),mR='puno',mL='puno',cara=MA(.9,'sonrie',bh=.6))
        if n=='plancha':
            L_+=['michi','baul','plancha'];A['baul'].location=(.36,OY-.1,0);michi(t,.36,OY-.1,.59,pi,cab=(.03,.08*sin(t*3),.2),R=(-.5,-.15,1.),L=(.5,-.15,1.),cara=car('michi',T_,.6,'sonrie',bh=.4));x=-.52;y=OY+.05;m_=.05*sin(t*11);h=A['plancha'];h.parent=M.r;h.location=(.02,-.38,1.05+m_);h.rotation_euler=(0,0,0)
            kw=dict(cab=(.12,-.05,-.5),L=(.35,-.52,1.15+m_*.7),R=(-.42,-.3,1.0),mL='puno',cara=MA(.75,'chueca',br=.3,gx=-.6,gy=.3));d=3.3;l=40
        if n=='quien':kw=dict(cab=(.0,.10*sin(t*2),0),R=(-.10,-.40,1.12),L=(.12,-.42,1.06),cara=MA(.62,'chueca',br=.3,bh=.5))
        if n=='pidio':L_+=['dospi'];h=A['dospi'];h.parent=O.r;h.location=(0,-.64,1.02+.25*(sv(0,.25,t)-1));h.rotation_euler=(.35,0,0);kw=dict(cab=(-.03,.12*sin(t*3),0),R=(-.33,-.60,1.0),L=(.33,-.60,1.0),cara=MA(.7,'sonrie',br=.3,bh=.5))
        if n=='sedice':kw=dict(cab=(.02,.05*sin(t*3),0),R=(-.30,-.62,1.50),mR='punta',L=(.50,.0,.98),mL='puno',cara=MA(.7,br=.6));d=2.4
        if n=='fuiste':kw=dict(cab=(.08,.0,0),inc=.12,R=(-.18,-.70,1.36),mR='punta',L=(.50,.0,.98),mL='puno',cara=MA(.85,br=.9));d=2.2
        if n=='mirada':q=sv(.35,.9,t);kw=dict(cab=(.02,.06*q,-.75*q),R=(-.45,-.3,1.0),L=(.45,-.3,1.0),cara=MA(1.+.35*q,'x',br=-.7*q,bh=.6*q,gx=.7*q))
        if n=='llora':kw=dict(cab=(.05,.08,0),R=(-.10,-.46,1.42),L=(.16,-.44,1.15),cara=MA(1.15,'triste',br=-1.,bh=.6,lag=.5));d=2.3
        if n=='papa':a,b=temblor(t,.004);kw=dict(cab=(.03+b,.06,0),R=(-.10,-.46,1.42),L=(.14,-.46,1.38),cara=MA(1.25,'triste',br=-1.,bh=.7,lag=.8));d=2.0;mz=1.62
        ver(*L_);mama(t,x,y,**kw);luces('sala',(0,OY,0),pi,.9);cam((x*.5+.1,y+d,cz) if n!='plancha' else (.05,OY+d,1.75),(x*.5,y,mz) if n!='plancha' else (-.05,OY,1.5),l)
    else:raise SystemExit('falta la toma '+n)
E1.toma=toma;cuadro=E1.cuadro
